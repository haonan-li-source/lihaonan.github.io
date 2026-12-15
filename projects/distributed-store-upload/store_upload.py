"""Local copy of the course upload workflow transcribed from its code appendix."""

import argparse
import json
import socket
import time
from pathlib import Path

import pandas as pd


HOST = "127.0.0.1"
START = b"STORE_UPLOAD"
SELECT = b"SELECT_PROTOCOL"
READY = b"READY"
FIELDS = ("store", "product_description", "price", "unit", "quantity", "supplier")
NAMED = ("prod_desc", "normal_price", "unit_dimension", "unit_number", "vendor_name")
INDEXES = {"C": (7, 10, 21, 22, 12), "D": (4, 7, 17, 6, 19)}


def repair_text(value):
    if not isinstance(value, str):
        return value
    try:
        return value.encode("gbk").decode("utf-8")
    except UnicodeError:
        return value


def prepare(store, source, output):
    if store in INDEXES:
        raw = pd.read_csv(source, header=None, encoding="utf-8")
        records = raw.iloc[:, list(INDEXES[store])].copy()
        records.columns = FIELDS[1:]
        for name in ("product_description", "unit", "supplier"):
            records[name] = records[name].map(repair_text)
    else:
        if store == "A":
            raw = pd.read_excel(source)
        else:
            try:
                raw = pd.read_csv(source, encoding="utf-8-sig")
            except UnicodeDecodeError:
                raw = pd.read_csv(source, encoding="gbk")
        records = raw.reindex(columns=NAMED).copy()
        records.columns = FIELDS[1:]
    records.insert(0, "store", store)
    records = records.dropna(subset=["product_description"])
    records = records.loc[records["product_description"] != "prod_desc"].copy()
    records["price"] = pd.to_numeric(records["price"], errors="coerce")
    records["quantity"] = pd.to_numeric(records["quantity"], errors="coerce").fillna(0)
    records.to_csv(output, index=False, encoding="utf-8-sig")
    print(f"Prepared {len(records)} records for store {store}.")


def parse_batch(messages):
    rows = []
    for message in messages:
        payload = json.loads(message)
        if not isinstance(payload, dict):
            raise ValueError("Expected a JSON record.")
        if "complete" in payload:
            if not rows or payload["complete"] != len(rows):
                raise ValueError("Batch count does not match the completion message.")
            return rows
        if set(payload) != set(FIELDS) or payload["store"] not in tuple("ABCD"):
            raise ValueError("Invalid store record.")
        if rows and payload["store"] != rows[0]["store"]:
            raise ValueError("One upload must contain records from one store.")
        rows.append(payload)
    raise ValueError("The upload ended before a completion message arrived.")


def datagrams(sock, sender):
    while True:
        packet, address = sock.recvfrom(65535)
        if address == sender:
            yield packet


def serve(workbook, log, udp_port, tcp_port, once):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp, socket.socket() as tcp:
        udp.bind((HOST, udp_port))
        tcp.bind((HOST, tcp_port))
        tcp.listen(1)
        tcp.settimeout(10)
        print("Store upload server ready.", flush=True)
        while True:
            udp.settimeout(None)
            packet, sender = udp.recvfrom(1024)
            if packet != START:
                continue
            try:
                udp.settimeout(10)
                udp.sendto(SELECT, sender)
                incoming = datagrams(udp, sender)
                mode = next(incoming)
                if mode not in (b"tcp", b"udp"):
                    raise ValueError("Expected a TCP or UDP selection.")
                udp.sendto(READY, sender)
                started = time.monotonic()
                if mode == b"tcp":
                    conn, _ = tcp.accept()
                    with conn:
                        conn.settimeout(10)
                        with conn.makefile("rb") as stream:
                            rows = parse_batch(stream)
                else:
                    rows = parse_batch(incoming)
                elapsed = time.monotonic() - started
                store = rows[0]["store"]
                options = {"mode": "a", "if_sheet_exists": "replace"} if workbook.exists() else {}
                with pd.ExcelWriter(workbook, engine="openpyxl", **options) as writer:
                    pd.DataFrame(rows, columns=FIELDS).to_excel(writer, sheet_name=store, index=False)
                message = f"Store {store} | {mode.decode()} | {len(rows)} records | {elapsed:.4f} s"
                with log.open("a", encoding="utf-8") as f:
                    f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {message}\n")
                print(message, flush=True)
                udp.sendto(b"COMPLETE", sender)
                if once:
                    return
            except (OSError, ValueError) as exc:
                udp.sendto(f"ERROR {exc}".encode(), sender)


def upload(csv, mode, udp_port, tcp_port):
    frame = pd.read_csv(csv, encoding="utf-8-sig", dtype={"store": str})
    if tuple(frame.columns) != FIELDS or frame.empty:
        raise ValueError("First prepare a nonempty CSV with the course schema.")
    rows = json.loads(frame.to_json(orient="records", force_ascii=False))
    messages = [json.dumps(row, ensure_ascii=False).encode("utf-8") for row in rows]
    messages.append(json.dumps({"complete": len(rows)}).encode())
    address = (HOST, udp_port)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as control:
        control.connect(address)
        control.settimeout(10)
        control.send(START)
        if control.recv(1024) != SELECT:
            raise ValueError("The server did not acknowledge the request.")
        control.send(mode.encode())
        if control.recv(1024) != READY:
            raise ValueError("The server did not accept the transfer mode.")
        if mode == "tcp":
            with socket.create_connection((HOST, tcp_port), timeout=10) as stream:
                for message in messages:
                    stream.sendall(message + b"\n")
        else:
            for message in messages:
                control.send(message)
                time.sleep(0.002)
        reply = control.recv(1024)
        if reply != b"COMPLETE":
            raise ValueError(reply.decode())
    print(f"Server confirmed {len(rows)} records.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_cmd = commands.add_parser("prepare")
    prepare_cmd.add_argument("store", choices=tuple("ABCD"))
    prepare_cmd.add_argument("source", type=Path)
    prepare_cmd.add_argument("output", type=Path)
    serve_cmd = commands.add_parser("serve")
    serve_cmd.add_argument("--workbook", type=Path, default=Path("service.xlsx"))
    serve_cmd.add_argument("--log", type=Path, default=Path("server_log.txt"))
    serve_cmd.add_argument("--once", action="store_true")
    upload_cmd = commands.add_parser("upload")
    upload_cmd.add_argument("csv", type=Path)
    upload_cmd.add_argument("mode", choices=("tcp", "udp"))
    for cmd in (serve_cmd, upload_cmd):
        cmd.add_argument("--udp-port", type=int, default=9999)
        cmd.add_argument("--tcp-port", type=int, default=8888)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.store, args.source, args.output)
    elif args.command == "serve":
        serve(args.workbook, args.log, args.udp_port, args.tcp_port, args.once)
    else:
        upload(args.csv, args.mode, args.udp_port, args.tcp_port)


if __name__ == "__main__":
    main()

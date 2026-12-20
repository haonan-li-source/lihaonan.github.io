[English](README.md) | [简体中文](README.zh-CN.md)

# Distributed Store Data Upload over TCP and UDP

Individual course project · Distributed Computing · 4 stores · 1,014 records

[Portfolio case study](https://haonan-li-source.github.io/lihaonan.github.io/projects/distributed-store-upload/) · [Distributed Store Upload Report (English translation, PDF)](https://haonan-li-source.github.io/lihaonan.github.io/assets/papers/distributed-store-upload-course-report-en.pdf) · [Distributed Store Upload Report (Chinese original, PDF)](https://haonan-li-source.github.io/lihaonan.github.io/assets/papers/distributed-store-upload-course-report-zh-CN.pdf)

The original course report was written in Chinese. The English translation is provided for international review.

Built an ingestion system that normalizes store files, uploads records over TCP or UDP, logs transfer times, and saves data by store.

## Project at a glance

I implemented a Python client and server for four stores that needed to send records to a central workbook. The input was a mixture of spreadsheets and CSV files with different field layouts and damaged text encoding. I built the data preparation, the protocol negotiation and transfer, and the server-side output checks.

The final course run handled **1,014 records**. The output was one workbook with a worksheet for each store, and the logs recorded the transfer duration. I tested both TCP and UDP for each of the four store batches.

![Grouped bar chart comparing reported TCP and UDP upload timings by store](../../assets/images/distributed-store-upload.png)

*Transfer times recorded in the course test environment for the two implementations. The values describe this workload and setup.*

## From four stores to one workbook

I built the complete Python client–server pipeline. The four stores supplied spreadsheets and CSVs with different layouts, so the first step was to make the fields mean the same thing across sources.

1. **Normalize inputs.** I mapped each source to six fields: store, product description, price, unit, quantity, and supplier. The preparation step repairs recoverable encoding problems and preserves missing prices. Treating a missing price as zero would make the item appear free.
2. **Choose a transport.** An initial UDP handshake negotiates which mode to use. The TCP path reuses one connection per upload, and the two paths serialize records as JSON.
3. **Store and verify.** The server buffers incoming records, writes one worksheet per store, and logs completion time and upload duration. I checked both the logs and the resulting workbook.

## The decisions behind the design

| Decision | Reason |
| --- | --- |
| Normalize records before opening the connection | Both transport modes receive the same fields and semantics. Store-specific column lookups stay out of the network and storage code. |
| Separate handshake from data transfer | Both modes begin the same way. The server prepares the receive path only after the client selects TCP or UDP. |
| Use a store-level batch for output | The server collects records from a transfer and writes them together. Each store has a defined sheet to inspect after the run. |

The source mappings had a practical consequence. One store did not provide a price field, so the output preserved that value as missing. Recoverable text encoding problems in two sources were handled before serialization, so both TCP and UDP transported normalized records rather than each having its own cleanup logic.

![Architecture showing normalization, protocol negotiation, TCP and UDP paths, and server-side storage](../../assets/images/distributed-upload-architecture.png)

*The system uses UDP for negotiation in both modes. Both payload paths converge on the same record schema, server buffer, and store-specific worksheet writer.*

## How I checked the handoff

The client sends a completion message to end a batch. The server uses the store identifier in the received records to select the worksheet, writes a fresh sheet for the batch, and logs its duration. A repeat upload updates that store’s sheet. This made it possible to check the transfer in the log and then inspect the corresponding output sheet.

## Course validation

The Windows loopback test uploaded **1,014 records** and produced a workbook with four store sheets. The timings below describe the two implementations under this test setup.

| Store | Records | TCP | UDP |
| --- | ---: | ---: | ---: |
| A | 298 | 0.76 s | 0.11 s |
| B | 120 | 0.31 s | 0.10 s |
| C | 297 | 0.76 s | 0.11 s |
| D | 299 | 0.76 s | 0.11 s |

I used pandas for preparation, Python sockets for transport, and openpyxl for workbook storage.

## How I checked the result

I inspected two kinds of evidence. The logs recorded completion and duration for each store, which let me compare the two implementations under the same local setup. The workbook checked a different part of the problem: it showed whether the records had made it into a usable downstream structure, grouped by the correct store.

The timings come from a local loopback test, so they compare this implementation and workload on one machine. The reusable part of the project is the separation between data preparation, transfer, and ingestion. A new store with a different input schema needs a new field mapping, while the shared transport and storage format can stay the same.

## Run the upload locally

[Python source](store_upload.py). The source is a runnable transcription of the course report's code appendix. It keeps the four input mappings and the TCP/UDP workflow, with explicit message framing and confirmation after the workbook is written. The host is the local loopback interface.

Install pandas and openpyxl, then prepare a store file using one of the four mappings.

~~~bash
python -m pip install pandas openpyxl
python store_upload.py prepare A A.xlsx processed_A.csv
~~~

Start the receiver in one terminal and run the upload in a second terminal.

~~~bash
python store_upload.py serve
python store_upload.py upload processed_A.csv tcp
~~~

Use `udp` as the last argument to select the other transport. The receiver writes `service.xlsx` and `server_log.txt`.

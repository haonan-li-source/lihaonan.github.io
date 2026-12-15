[English](README.md) | [简体中文](README.zh-CN.md)

# Distributed Store Data Upload over TCP and UDP

Individual course project · Distributed Computing · 4 stores · 1,014 records

[Portfolio case study](https://haonan-li-source.github.io/lihaonan.github.io/projects/distributed-store-upload/)

Built an ingestion system that normalizes store files, uploads records over TCP or UDP, logs transfer times, and saves data by store.

![Grouped bar chart comparing reported TCP and UDP upload timings by store](../../assets/images/distributed-store-upload.png)

*Transfer times recorded in the course test environment for the two implementations. The values describe this workload and setup.*

## From four stores to one workbook

I built the complete Python client–server pipeline. The four stores supplied spreadsheets and CSVs with different layouts, so the first step was to make the fields mean the same thing across sources.

1. **Normalize inputs.** I mapped each source to six fields: store, product description, price, unit, quantity, and supplier. The preparation step repairs recoverable encoding problems and preserves missing prices. Treating a missing price as zero would make the item appear free.
2. **Choose a transport.** An initial UDP handshake negotiates which mode to use. The TCP path reuses one connection per upload, and the two paths serialize records as JSON.
3. **Store and verify.** The server buffers incoming records, writes one worksheet per store, and logs completion time and upload duration. I checked both the logs and the resulting workbook.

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

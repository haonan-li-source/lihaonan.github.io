---
layout: default
title: Distributed Store Data Upload over TCP and UDP
---

[← Projects](../coursework/)

# Distributed Store Data Upload over TCP and UDP

<div class="project-meta"><strong>Format:</strong> Individual course project · Distributed Computing &nbsp; · &nbsp; 4 stores · 1,014 records</div>

<div class="project-actions"><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/distributed-store-upload">Read project README</a></div>

<figure class="project-figure"><img src="../../assets/images/distributed-store-upload.png" alt="Grouped bar chart comparing reported TCP and UDP upload timings by store"><figcaption>Transfer times recorded in the course test environment for the two implementations. The values describe this workload and setup.</figcaption></figure>

## Engineering problem

Four stores supplied inconsistent spreadsheet and CSV exports. I built a client–server pipeline that converted them to a common schema, uploaded the records over either TCP or UDP, and stored them by source in a shared workbook.

## System design

- Normalized field names, repaired recoverable encoding errors, and preserved missing fields as null values.
- Used an initial UDP handshake to select the transfer mode. The TCP path reused one connection per upload, and both paths serialized records as JSON.
- Logged client and server timings and buffered records before writing a sheet for each store.

## Validation

The course report documents 1,014 records across four stores and the resulting four-sheet workbook. In the recorded runs, TCP transfer times were 0.31–0.76 s and UDP times were 0.10–0.11 s. The timings characterize the two implementations in the course setup.

## What I built

I designed and implemented the data preparation, transport, logging, and storage components. The protocol timings and per-store workbook provided separate checks for transfer cost and successful ingestion.

<div class="tag-list"><span>Python</span><span>TCP/UDP</span><span>Data Ingestion</span></div>

---
layout: default
title: Xiangchan AI Operations Platform
---

[← Portfolio](../../)

# Xiangchan AI Operations Platform

<div class="project-meta"><strong>Role:</strong> Project lead and full-stack developer &nbsp; · &nbsp; <strong>Recognition:</strong> “Challenge Cup” Entrepreneurship Competition · Beijing First Prize</div>

<div class="project-actions"><a class="button" href="https://fengsheng.onrender.com/">Open Xiangchan AI demo</a><a class="button" href="https://github.com/haonan-li-source/xiangchan-ai-operations-platform">View code and documentation</a></div>

The demo uses the original Chinese interface. The [English interface guide](https://github.com/haonan-li-source/xiangchan-ai-operations-platform/blob/main/docs/interface-guide.md) explains how to navigate the workflow.

<figure class="project-figure"><img src="../../assets/images/xiangchan-prototype.png" alt="Xiangchan AI Operations Platform interface"><figcaption>The web interface brings product intake, draft generation, source records, human review, and export into one workflow.</figcaption></figure>

## Problem

Cooperatives, family farms, and rural businesses often lack a stable e-commerce operations team. Product facts are fragmented, promotional materials are inconsistent, and external AI services may fail or produce unsupported claims. Xiangchan turns product information into a reviewable operations package rather than a single untraceable text response. Its **One Person Company** design lets one operator complete a guided intake-to-export workflow without first assembling a full e-commerce team; the term describes an operating model, not the legal creation of a company.

## What I built

- A deployed Node.js web application with a dependency-light browser interface.
- Structured product intake with assisted natural-language parsing.
- Optional DeepSeek and Tavily integration for semantic completion and public-reference retrieval.
- Field-level source, completeness, confidence, and human-confirmation records.
- Generation of product positioning, five selling points, product-page structure, short-video scripts, a seven-day calendar, operating SOPs, and risk prompts.
- Content checks for medical claims, government endorsement, guaranteed returns, and unsupported product facts.
- JSON, Markdown, and printable-page export.
- Local templates and rule-based fallback when external services are unavailable.
- Plain-language prompts and a continuous guided workflow that reduce tool switching and lower the technical barrier for rural entrepreneurs with limited experience using advanced AI systems.

## Engineering and testing

The GitHub release contains **22 automated tests** covering API configuration, intake parsing, generation, retries, offline fallback, risk handling, and source constraints. The app can also run locally with its rule-based fallback when external services are unavailable.

The project received **First Prize** in the “Qingzhi Future” special track of the “Qingchuang Beijing” 2026 “Challenge Cup” Beijing College Student Entrepreneurship Plan Competition.

## Evaluation and conclusion

Five simulated agricultural-product cases exercised the complete intake-to-export workflow, and **all 22 release tests passed**. Processing time, output completeness, and revision counts are defined as measures for a future comparative pilot; the current archive does not claim a numerical advantage over manual work. The present evidence supports workflow completeness, traceability, and failure handling, while time savings, ease of use for real operators, sales uplift, and adoption require a field pilot with consented users.

## Challenge and solution

External models may time out, return incomplete JSON, or generate risky wording. I combined retry and provider-switching logic with local fallbacks, secondary content cleaning, confidence indicators, and explicit human confirmation. This keeps the workflow usable while making uncertain fields visible before export.

## Run locally

```bash
npm install
npm test
npm start
```

Open `http://127.0.0.1:4173`.

<div class="tag-list"><span>One Person Company</span><span>AI Workflow</span><span>Node.js</span><span>Rural E-commerce</span><span>Human in the Loop</span></div>

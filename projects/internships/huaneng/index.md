---
layout: default
title: Huaneng Investment Management Internship
---

[← Internships](../) · [← Portfolio](../../../)

# Investment Research and Data Analysis Internship at Huaneng Investment Management

<div class="project-meta"><strong>Role:</strong> R&amp;D intern, investment research and data analysis &nbsp; · &nbsp; <strong>Period:</strong> Jul–Sep 2025</div>

<div class="project-actions"><a class="button" href="../">Browse all internship case studies</a></div>

## Business context

The internship combined sector research and quantitative analysis for energy-related investment work. Assignments covered photovoltaics, grid-forming energy storage, humanoid robotics, organizational use of large language models, document retrieval, and A-share IPO pricing and return analysis.

## Three workstreams

### Sector and company research

I reviewed company disclosures and more than ten sell-side reports to organize evidence around supply and demand, technology, cost, competition, and risk. The resulting photovoltaic panel covered 13 regions, while a separate matrix compared five representative companies on a common set of operating and strategic dimensions. The objective was to turn narrative reports into comparable views that could support an investment discussion.

### Internal AI and retrieval workflow

For an internal LLM-adoption study, I validated survey skip logic, recoded scale and multiple-choice responses, grouped open-text themes, and used contingency tables, exploratory chi-square tests, and Cramér's V to examine the relationship between use frequency and perceived efficiency. Result reliability, multimodal capability, and data recency emerged as recurring barriers. I translated those findings into a feature-priority matrix and co-developed a locally deployed research assistant using Python, Haystack, Whisper, and Ollama for multi-format parsing, source-traceable retrieval, meeting-note support, and research-draft assistance.

### IPO pricing and first-day returns

I built a dataset of 472 A-share IPOs across four boards and 31 industries, calculated opening, closing, VWAP, and allotment-adjusted returns, winsorized extreme values, and compared boards with Kruskal-Wallis tests and robust regressions. The pooled board comparison was significant (`p = 0.005`), but the difference was no longer significant after controlling for year. With year, board, and industry controls, higher offer prices and allotment rates were associated with lower first-day VWAP returns (both `p < 0.01`). The analysis therefore supported a risk-aware interpretation of IPO subscription opportunities rather than treating raw board averages as stable effects.

## Scale and outputs

Three industry-research tracks, more than ten reports reviewed, a 13-region photovoltaic panel, a five-company matrix, a structured LLM-adoption analysis, a local retrieval prototype, and a 472-IPO analytical dataset.

## Decision relevance and public boundary

The work translated heterogeneous research evidence into three decision formats: comparable sector and company views, prioritized requirements for an internal research tool, and a risk-aware IPO dataset for subscription analysis. Company reports, survey responses, meeting materials, recordings, licensed databases, and internal software packages are not public. This page reports the methods, scales, and decisions without reproducing those proprietary records.

## Challenge and solution

Reports, surveys, and market records used different definitions and data structures. I standardized analytical dimensions, documented recoding rules, cross-checked sources, applied robust statistics to extreme observations, and kept retrieval outputs linked to their supporting documents.

<div class="tag-list"><span>Energy Finance</span><span>Investment Research</span><span>Statistical Analysis</span><span>RAG</span><span>Python</span></div>

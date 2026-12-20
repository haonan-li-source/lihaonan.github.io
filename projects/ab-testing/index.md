---
layout: default
title: Small-Sample A/B Testing System
---

[← Portfolio](../../)

# Small-Sample A/B Testing Allocation and Inference System

<div class="project-meta"><strong>Role:</strong> Project lead and first-named inventor &nbsp; · &nbsp; <strong>Status:</strong> Published Chinese invention patent application</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/small-sample-ab-testing-specification-en.pdf' | relative_url }}">Small-Sample A/B Testing Patent Specification (English PDF)</a><a class="button" href="{{ '/assets/papers/small-sample-ab-testing-specification-zh-CN.pdf' | relative_url }}">Small-Sample A/B Testing Patent Specification (Chinese PDF)</a><a class="button" href="https://github.com/haonan-li-source/small-sample-ab-testing-system">View GitHub repository</a><a class="button" href="https://github.com/haonan-li-source/small-sample-ab-testing-system/blob/main/docs/cnipa-publication-notice-zh-CN.png">Patent Application Publication Notice (Chinese original)</a></div>

<figure class="project-figure"><img src="../../assets/images/ab-testing-system-architecture.svg" alt="Dual-path small-sample A/B testing architecture"><figcaption>The published design separates adaptive allocation from independent randomized validation, then updates future decisions through confidence-aware learning and historical knowledge transfer.</figcaption></figure>

## Problem

Adaptive allocation can direct more traffic toward promising variants, but the allocation process changes the observed sample and can complicate later treatment-effect interpretation. This project addresses the tension between learning efficiency and inferential credibility when experiment traffic is limited, effects are noisy, or a test begins without reliable historical observations.

## System design

| Module | Function |
|---|---|
| Allocation-decision generation | Produces a model-guided primary decision and an independent validation decision for each request. A short decision queue constrains local imbalance in the validation stream. |
| Parallel analysis | Aggregates outcomes under both labels and calculates primary and baseline treatment-control differences in rolling windows and at experiment completion. |
| Evaluation and learning | Uses sample size, historical variability, and early-trend stability to estimate confidence. Weak evidence decays weights toward zero before any directional reinforcement is allowed. |
| Knowledge transfer | Maintains a dynamic feature-association graph so related historical experiments can initialize sparse or cold-start cases. |

Requests are encoded through experiment type and metric, user and request context, and experiment stage. An adaptive exploration term gives less-learned or unstable feature patterns more room to explore.

## My contribution

I led the project and contributed to the system architecture, allocation logic, confidence mechanism, historical-prior transfer design, and formalization of the invention for the patent application.

## Challenge and solution

A fully randomized design preserves comparability but may learn slowly, while a purely adaptive design can blur whether observed differences come from the strategy or the allocation process. The dual-stream architecture assigns these responsibilities separately: adaptive learning in the primary stream and cleaner effect validation in the randomized stream.

## Confidence-aware learning loop

1. Compute the treatment-control difference under both allocation paths.
2. Calibrate their agreement using current sample size, comparable historical variability, and the trend and volatility of recent windows.
3. Shrink weights toward zero when confidence is below the conservative threshold.
4. Reinforce a direction only when confidence and effect-size conditions are both met.
5. Update the feature-association graph and deploy the new weights for subsequent requests.

The ordering matters: uncertain evidence can weaken an existing preference, but it cannot immediately create a stronger one.

## Patent record

Chinese invention patent application `202511997982.0` lists Haonan Li as the first-named inventor and was published on April 3, 2026. The full English translation above includes the abstract, all ten claims, the detailed description, the original equations, and English versions of the drawings. The Chinese manuscript is the reference text.

## Design contribution

I led the design of an A/B testing framework for small-sample and cold-start experiments. It uses one traffic stream for adaptive allocation and a separate randomized stream to estimate effects. Confidence-based shrinkage limits how much weak early evidence can influence allocation. I am the first-named inventor on the published Chinese invention patent application.

## Outputs

Published patent application, system architecture, process diagrams, allocation and validation workflow, and definitions of confidence, shrinkage, and prior transfer.

<div class="tag-list"><span>A/B Testing</span><span>Adaptive Experimentation</span><span>Statistical Inference</span><span>Cold Start</span><span>Patent</span></div>

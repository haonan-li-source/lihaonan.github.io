---
layout: default
title: High-Dimensional Cancer Type Classification with RNA-Seq
---

[← Projects](../coursework/)

# High-Dimensional Cancer Type Classification with RNA-Seq

<div class="project-meta"><strong>Format:</strong> Course project · High-Dimensional Data Analysis &nbsp; · &nbsp; 801 samples · 20,531 features</div>

<div class="project-actions"><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/high-dimensional-cancer">Read project README</a></div>

<figure class="project-figure"><img src="../../assets/images/high-dimensional-cancer.png" alt="Bar chart of source dataset counts for five cancer types"><figcaption>Sample counts for the five UCI PANCAN classes, as listed by class in the course report. Counts sum to 801.</figcaption></figure>

## Research question

With over 20,000 expression measurements and only 801 samples, a classifier has many opportunities to learn accidental patterns. The project examined how supervised screening and regularization can make this setting tractable while tracking which features are repeatedly selected.

## Methods

- Designed the split so scaling and F-score screening use the training set. The screening step reduced 20,531 input features to a 1,000-feature modeling set.
- Compared ridge, lasso, elastic net, adaptive lasso, and XGBoost in the course analysis to examine the trade-off between regularization, sparsity, and model complexity.
- Used 50 training-set resamples to summarize how often each feature entered the lasso model.

## Verified data and interpretation

The UCI source documents 801 samples, 20,531 features, and five tumor-type labels. The per-class counts in the course report add to 801. This portfolio entry uses the source dataset dimensions and focuses on the analysis design. The labels identify tumor types, and the feature frequencies describe selection stability within the benchmark.

## Data source

[UCI Gene Expression Cancer RNA-Seq dataset](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq)

<div class="tag-list"><span>Feature Screening</span><span>Regularization</span><span>Stability Selection</span></div>

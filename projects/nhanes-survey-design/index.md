---
layout: default
title: Complex Survey Inference with NHANES
---

[← Projects](../coursework/)

# Complex Survey Inference with NHANES

<div class="project-meta"><strong>Format:</strong> Team course project · Survey Data Analysis &nbsp; · &nbsp; 5,520 adult BMI observations in the reanalysis</div>

<div class="project-actions"><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/nhanes-survey-design">Read project README</a><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/blob/main/projects/nhanes-survey-design/reanalyze_bmi.py">View reanalysis code</a></div>

<figure class="project-figure"><img src="../../assets/images/nhanes-survey-design.png" alt="Weighted mean BMI with design-based confidence interval"><figcaption>Portfolio reanalysis of adult BMI, using examination weights and Taylor-linearized variance. Error bar shows the 95% design-based confidence interval.</figcaption></figure>

## Research question

NHANES uses unequal selection probabilities, stratification, and clustering. This team course project studied how those design choices affect population estimates and their standard errors, using weighted summaries, domain estimates, and survey regression.

## Methods

For the portfolio reanalysis, the 2013–2014 demographics and body-measure files were joined by respondent ID. The estimate uses the Mobile Examination Center examination weight and the adult domain (age 20 or older with observed BMI). Taylor linearization aggregates weighted residual contributions by primary sampling unit within strata, retaining zero contributions from examined respondents outside the domain.

## Key results

The reanalysis included 5,520 adults with observed BMI. The examination-weighted mean was **29.16 kg/m²**, with a design-based standard error of **0.17** and a 95% confidence interval of **28.79–29.53** (15 design degrees of freedom). These figures are from the portfolio reanalysis using exam weights.

## Data and reproduction

[CDC NHANES 2013–2014 demographics](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DEMO_H.htm) · [CDC body measures](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/BMX_H.htm) · [CDC weighting guidance](https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx)

<div class="tag-list"><span>Survey Weights</span><span>Taylor Linearization</span><span>Domain Estimation</span></div>

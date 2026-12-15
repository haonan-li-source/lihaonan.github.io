---
layout: default
title: Complex Survey Inference with NHANES
---

[← Projects](../coursework/)

# Complex Survey Inference with NHANES

<div class="project-meta"><strong>Format:</strong> Team course project · Survey Data Analysis &nbsp; · &nbsp; 5,520 adult BMI observations in the reanalysis</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/nhanes-survey-course-report.pdf' | relative_url }}">Read original course report (PDF)</a><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/nhanes-survey-design">Read project README</a><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/blob/main/projects/nhanes-survey-design/reanalyze_bmi.py">View reanalysis code</a></div>

The English report records the original course analysis. The estimates below come from the examination-weighted reanalysis.

## Project at a glance

We used the public 2013–2014 National Health and Nutrition Examination Survey to estimate average adult BMI and the uncertainty around that estimate. The data come from a survey with stratification, clustering, and unequal selection probabilities. A plain sample average and a conventional standard error would answer a simpler question that ignores those design choices.

The course report explored weighted summaries, nonresponse, subgroup estimation, and survey regression. The analysis shown below revisits the BMI question with examination weights and a script that reproduces the overall result and the age-group estimates.

<figure class="project-figure"><img src="../../assets/images/nhanes-survey-design.png" alt="Weighted mean BMI with design-based confidence interval" loading="lazy" decoding="async"><figcaption>Portfolio reanalysis of adult BMI, using examination weights and Taylor-linearized variance. Error bar shows the 95% design-based confidence interval.</figcaption></figure>

## Estimating BMI and its sampling uncertainty

We joined the demographics and body-measure files by respondent ID. The analysis domain is adults aged 20 or older with recorded BMI. Since BMI is collected during the physical exam, the reanalysis uses the **Mobile Examination Center weight**.

Taylor linearization expresses sampling uncertainty through each observation’s weighted deviation from the mean. The script sums these contributions within primary sampling units before estimating variation across the two units in each of **15 strata**. Examined respondents outside the analysis domain contribute zero while remaining in the survey design used to estimate variance.

| Estimate | Result |
| --- | ---: |
| Adults with measured BMI | 5,520 |
| Examination-weighted mean BMI | 29.16 kg/m² |
| Design-based standard error | 0.17 kg/m² |
| 95% confidence interval | 28.79–29.53 kg/m² |

## Why the weight and the variance calculation both matter

The examination weight determines how much each measured respondent contributes to the population mean. A respondent sampled with a different probability can represent a different number of people in the population. The weighted mean is therefore computed as the sum of weighted BMI values divided by the sum of the weights in the analysis domain.

Weights address the mean. The sampling units and strata address the precision. People measured inside the same primary sampling unit do not supply the same amount of independent information as people sampled separately. We compute the uncertainty by summing linearized contributions within units and comparing those sums inside each stratum. Keeping the full design when filtering to an age group preserves the correct variance structure for that domain.

## A worked domain comparison

We repeated the estimate within three adult age groups using the same weights and variance method. The weighted mean was **28.62** at ages 20–39, **29.67** at ages 40–59, and **29.18** at ages 60 and above. The point estimates and intervals tell different parts of the story. The middle age group had the highest estimated mean, and the intervals show how much uncertainty remains around each estimate.

<figure class="project-figure"><img src="../../assets/images/nhanes-bmi-age-domains.png" alt="Age-group examination-weighted BMI estimates with design-based confidence intervals" loading="lazy" decoding="async"><figcaption>Dashed line marks the all-adult estimate, 29.16 kg/m². Group sample counts are unweighted. The intervals quantify uncertainty in each mean.</figcaption></figure>

## Reading the age comparison

The group sizes in the chart are counts of measured respondents. The points are population estimates after weighting, so a group’s count alone does not determine its mean or its uncertainty. The dashed line marks the overall weighted adult mean, giving each subgroup the same reference.

The age bands are descriptive. A higher estimated mean for ages 40–59 describes the weighted sample in that survey cycle. A formal comparison between two group means would use a survey contrast with the joint design-based variance of the estimates.

## Reproduce the estimate

Download the two XPT files from CDC and run the script with pandas installed.

~~~bash
python reanalyze_bmi.py DEMO_H.XPT BMX_H.XPT --by-age
~~~

[CDC demographics](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DEMO_H.htm) · [CDC body measures](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/BMX_H.htm) · [CDC weighting guide](https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx)

<div class="tag-list"><span>Survey Weights</span><span>Taylor Linearization</span><span>Domain Estimation</span></div>

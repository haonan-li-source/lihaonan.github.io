[English](README.md) | [简体中文](README.zh-CN.md)

# Complex Survey Inference with NHANES

Team course project · Survey Data Analysis · 5,520 adult BMI observations in the reanalysis

[Portfolio case study](https://haonan-li-source.github.io/lihaonan.github.io/projects/nhanes-survey-design/)

Used stratification, clustering, and examination weights to estimate mean adult BMI and its design-based uncertainty.

![Weighted mean BMI with design-based confidence interval](../../assets/images/nhanes-survey-design.png)

*Portfolio reanalysis of adult BMI, using examination weights and Taylor-linearized variance. Error bar shows the 95% design-based confidence interval.*

## Why the survey design matters

NHANES uses unequal selection probabilities, clustering, and stratification. The team course report used weighted summaries, nonresponse analysis, domain estimates, and survey regression to study how that design changes the analysis. The portfolio reanalysis isolates one question: estimating mean adult BMI from the 2013–2014 public files.

## Estimating BMI and its sampling uncertainty

We joined the demographics and body-measure files by respondent ID. The analysis domain is adults aged 20 or older with recorded BMI. Since BMI is collected during the physical exam, the reanalysis uses the **Mobile Examination Center weight**.

Taylor linearization expresses sampling uncertainty through each observation’s weighted deviation from the mean. The script sums these contributions within primary sampling units before estimating variation across the two units in each of **15 strata**. Examined respondents outside the analysis domain contribute zero while remaining in the survey design used to estimate variance.

| Estimate | Result |
| --- | ---: |
| Adults with measured BMI | 5,520 |
| Examination-weighted mean BMI | 29.16 kg/m² |
| Design-based standard error | 0.17 kg/m² |
| 95% confidence interval | 28.79–29.53 kg/m² |

## A worked domain comparison

We repeated the estimate within three adult age groups using the same weights and variance method. The weighted mean was **28.62** at ages 20–39, **29.67** at ages 40–59, and **29.18** at ages 60 and above. The point estimates and intervals tell different parts of the story. The middle age group had the highest estimated mean, and the intervals show how much uncertainty remains around each estimate.

![Age-group examination-weighted BMI estimates with design-based confidence intervals](../../assets/images/nhanes-bmi-age-domains.png)

*Dashed line marks the all-adult estimate, 29.16 kg/m². Group sample counts are unweighted. The intervals quantify uncertainty in each mean.*

## Reproduce the estimate

Download the two XPT files from CDC and run the script with pandas installed.

~~~bash
python reanalyze_bmi.py DEMO_H.XPT BMX_H.XPT --by-age
~~~

[CDC demographics](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DEMO_H.htm) · [CDC body measures](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/BMX_H.htm) · [CDC weighting guide](https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx)

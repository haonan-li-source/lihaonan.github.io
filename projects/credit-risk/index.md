---
layout: default
title: Personal Credit Default Risk Modeling
---

[← Portfolio](../../)

# Personal Credit Default Risk Modeling

<div class="project-meta"><strong>Role:</strong> Independent researcher, sole author, and corresponding author &nbsp; · &nbsp; <strong>Scale:</strong> 150,000 records</div>

<div class="project-actions"><a class="button" href="https://doi.org/10.1051/itmconf/20258001016">Published Credit Default Prediction Paper</a><a class="button" href="https://github.com/haonan-li-source/personal-credit-default-risk-modeling">View GitHub repository</a></div>

<figure class="project-figure"><img src="../../assets/images/credit-risk-model-comparison.png" alt="Recall F1 and ROC-AUC for five credit-default models"><figcaption>Common-test-set results reported in Table 1 of the published paper. Accuracy is omitted from the figure because defaults represent only 6.68% of records.</figcaption></figure>

## Research question

Only 6.68% of records in the study were defaults, so accuracy alone could hide poor detection of high-risk borrowers. I compared five classifiers on a common test set and examined how model choice changed ranking performance, minority-class recall, precision, and F1.

## Study design

- Used approximately 150,000 borrower records with ten credit features.
- Treated missing values and outliers and standardized relevant variables.
- Split training, validation, and test data before resampling.
- Applied SMOTE only to training data to prevent evaluation leakage.
- Compared logistic regression, decision tree, random forest, XGBoost, and LightGBM.
- Evaluated ROC-AUC, recall, precision, F1, and feature importance together.

## Key results

| Model | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic regression | 0.1422 | 0.6165 | 0.2310 | 0.7372 |
| Decision tree | 0.2382 | 0.5107 | 0.3249 | 0.7953 |
| Random forest | 0.2184 | **0.6858** | 0.3312 | **0.8391** |
| XGBoost | 0.2650 | 0.4863 | 0.3431 | 0.8182 |
| LightGBM | **0.2685** | 0.5267 | **0.3557** | 0.8312 |

Random forest achieved the strongest ROC-AUC and recall, while LightGBM achieved the best precision and F1. Revolving credit utilization, number of dependents, and prior delinquency behavior were among the most informative variables. These feature-importance results support interpretation of the fitted models, but they are not causal effects.

## Conclusion

No model dominated every criterion. Random forest provided the strongest ranking performance and high recall, while LightGBM produced the best reported F1 among the compared models. The appropriate production choice would therefore depend on the relative cost of missed defaults, unnecessary review, and incorrectly rejecting lower-risk borrowers—not on accuracy alone.

## Challenge and solution

Improving default detection can also increase the number of lower-risk borrowers incorrectly flagged. I addressed this by keeping resampling inside the training set and interpreting recall, precision, F1, and ROC-AUC as a joint risk-management trade-off rather than selecting a model from one score.

## Publication

Published in *ITM Web of Conferences*, volume 80 (2025), article 01016. [Read the paper via DOI 10.1051/itmconf/20258001016](https://doi.org/10.1051/itmconf/20258001016).

## Outputs

Published paper, model-comparison tables, feature-importance interpretation, preprocessing and evaluation workflow, metric definitions, and citation information.

<div class="tag-list"><span>Credit Risk</span><span>Imbalanced Learning</span><span>Model Comparison</span><span>LightGBM</span><span>Financial Analytics</span></div>

---
layout: default
title: High-Dimensional Cancer Type Classification with RNA-Seq
---

[← Projects](../coursework/)

# High-Dimensional Cancer Type Classification with RNA-Seq

<div class="project-meta"><strong>Format:</strong> Course project · High-Dimensional Data Analysis &nbsp; · &nbsp; 801 samples · 20,531 features</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/high-dimensional-cancer-course-paper-en.pdf' | relative_url }}">Cancer Classification Paper (English PDF)</a><a class="button" href="{{ '/assets/papers/high-dimensional-cancer-course-paper-zh-CN.pdf' | relative_url }}">Cancer Classification Paper (Chinese PDF)</a><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/high-dimensional-cancer">Read project README</a></div>

The original course report was written in Chinese. The English translation is provided for international review.

## Project at a glance

The input is a matrix of **801 tumor samples and 20,531 RNA-Seq features**, with one of five tumor-type labels for each sample. The statistical challenge comes before classification: with so many candidate features, a model can find patterns specific to its training sample. We combined training-set feature screening with penalized multinomial logistic regression, then used a held-out confusion matrix and model diagnostics to see what the model learned.

The data dimensions below refer to the public UCI dataset. The model results and figures here follow the course presentation, which reports the Lasso evaluation on 159 held-out samples. The written report describes a 50-resample configuration, while the presentation describes 30 subsamples. The workflow below follows the presentation so the settings and figures can be read together.

<figure class="project-figure"><img src="../../assets/images/high-dimensional-cancer.png" alt="Bar chart of source dataset counts for five cancer types" loading="lazy" decoding="async"><figcaption>Sample counts for the five UCI PANCAN classes, as listed by class in the course report. Counts sum to 801.</figcaption></figure>

## What the project tests

When expression variables vastly outnumber samples, a model can pick up features that are useful only in one split. The course project combined supervised screening with regularized classification, then examined how much variable selection changed when the training data changed.

1. **Split before screening.** The design uses a stratified train/test split. Scaling and the F-score ranking are fit on training data so test labels play no part in feature selection.
2. **Screen down to 1,000 features.** The F-score compares expression differences between tumor types with variation within each type. The screen retained about **4.9%** of the **20,531** measured features.
3. **Compare regularization choices.** Ridge shrinks coefficients, lasso can set coefficients to zero, and elastic net combines both penalties. Adaptive lasso uses an initial ridge fit to weight the penalties. A random forest is the nonlinear comparator in the presentation.
4. **Check which variables return.** The analysis refit lasso on **30** training-set subsamples for the presentation and tallied feature-selection frequencies. This checks whether a variable repeatedly enters the model as the sample changes.

## Why screen and penalize?

The two steps solve different problems. Screening reduces the number of features the model has to consider. A gene ranks highly when expression differs across the five tumor classes relative to the spread within them. Keeping the top 1,000 makes this explicit and repeatable. The analysis uses training-set standardization so a gene's expression units do not determine how strongly its coefficient is penalized.

The model comparison uses the same five-class classification problem to test different assumptions about coefficients. Ridge favors many small coefficients. Lasso makes it possible to inspect a smaller set of selected features. Elastic Net blends shrinkage with selection, which is useful when several expression measurements move together. Adaptive Lasso starts from a ridge fit and gives strongly estimated features smaller penalty weights. The presentation uses a 500-tree random forest as a nonlinear comparator and cross-validation inside the training set to choose the penalty strength for the penalized models.

## What the fitted models reveal

The presentation includes a held-out lasso confusion matrix with **158 correct classifications out of 159**. The single error was a breast tumor sample classified as lung adenocarcinoma. The matrix shows where the reported error occurred on that split, including for the smaller classes.

<figure class="project-figure"><img src="../../assets/images/cancer-lasso-confusion.png" alt="Lasso held-out confusion matrix with one BRCA-to-LUAD error" loading="lazy" decoding="async"><figcaption>Redrawn from the lasso confusion matrix and class counts in the course presentation.</figcaption></figure>

The expression heatmap gives a second view of the classification signal. Its color band identifies the tumor type for each sample, while the rows show standardized expression for selected features. The coefficient path shows how the BRCA coefficients enter or change magnitude as the lasso penalty relaxes. Together the figures connect visible differences in expression to the way a sparse model uses those differences.

<figure class="project-figure"><img src="../../assets/images/cancer-expression-heatmap.png" alt="Heatmap of selected expression features with sample tumor-type annotations" loading="lazy" decoding="async"><figcaption>Original course figure. The color strip identifies tumor type, and the rows show selected expression features.</figcaption></figure>

<figure class="project-figure"><img src="../../assets/images/cancer-coefficient-path.png" alt="Lasso regularization path for selected features in the BRCA class" loading="lazy" decoding="async"><figcaption>Original figures from the course presentation. The feature labels are the anonymized identifiers in the benchmark.</figcaption></figure>

## Dataset and interpretation

UCI lists **801 samples** across five tumor types. The public benchmark uses anonymized gene identifiers. Selection frequencies describe which features repeatedly contributed within the fitted workflow and help interpret its sparse models.

## What the figures substantiate

The confusion matrix is the direct test-set result. Its off-diagonal count locates the error, while the row totals show the unequal number of examples the model saw from each class. With 15 colon samples in that split, an additional error in that class would affect its recall more than one error among 61 breast samples. That is why the presentation also reported balanced accuracy alongside the overall score.

The heatmap shows how the selected features vary across the labeled samples. The Lasso path answers a separate modeling question: how the estimated coefficients move away from zero as the penalty weakens. The figures are useful evidence about which inputs the model uses and how the solution changes with the penalty. The test-set result is from one reported split of this benchmark.

[UCI Gene Expression Cancer RNA-Seq dataset](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq)

<div class="tag-list"><span>Feature Screening</span><span>Regularization</span><span>Stability Selection</span></div>

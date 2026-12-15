[English](README.md) | [简体中文](README.zh-CN.md)

# High-Dimensional Cancer Type Classification with RNA-Seq

Course project · High-Dimensional Data Analysis · 801 samples · 20,531 features

[Portfolio case study](https://haonan-li-source.github.io/lihaonan.github.io/projects/high-dimensional-cancer/)

Studied feature screening, penalized classification, and selection stability on a five-class RNA-Seq benchmark.

![Bar chart of source dataset counts for five cancer types](../../assets/images/high-dimensional-cancer.png)

*Sample counts for the five UCI PANCAN classes, as listed by class in the course report. Counts sum to 801.*

## What the project tests

When expression variables vastly outnumber samples, a model can pick up features that are useful only in one split. The course project combined supervised screening with regularized classification, then examined how much variable selection changed when the training data changed.

1. **Split before screening.** The design uses a stratified train/test split. Scaling and the F-score ranking are fit on training data so test labels play no part in feature selection.
2. **Screen down to 1,000 features.** The F-score compares expression differences between tumor types with variation within each type. The screen retained about **4.9%** of the **20,531** measured features.
3. **Compare regularization choices.** Ridge shrinks coefficients, lasso can set coefficients to zero, and elastic net combines both penalties. Adaptive lasso uses an initial ridge fit to weight the penalties. XGBoost is a nonlinear comparator.
4. **Check which variables return.** The analysis refit lasso on **50** training-set resamples and tallied feature-selection frequencies. This checks whether a variable repeatedly enters the model as the sample changes.

## What the fitted models reveal

The presentation includes a held-out lasso confusion matrix with **158 correct classifications out of 159**. The single error was a breast tumor sample classified as lung adenocarcinoma. The matrix shows where the reported error occurred on that split, including for the smaller classes.

![Lasso held-out confusion matrix with one BRCA-to-LUAD error](../../assets/images/cancer-lasso-confusion.png)

*Redrawn from the lasso confusion matrix and class counts in the course presentation.*

The expression heatmap gives a second view of the classification signal. Its color band identifies the tumor type for each sample, while the rows show standardized expression for selected features. The coefficient path shows how the BRCA coefficients enter or change magnitude as the lasso penalty relaxes. Together the figures connect visible differences in expression to the way a sparse model uses those differences.

![Heatmap of selected expression features with sample tumor-type annotations](../../assets/images/cancer-expression-heatmap.png)

![Lasso regularization path for selected features in the BRCA class](../../assets/images/cancer-coefficient-path.png)

*Original figures from the course presentation. The feature labels are the anonymized identifiers in the benchmark.*

## Dataset and interpretation

UCI lists **801 samples** across five tumor types. The public benchmark uses anonymized gene identifiers. Selection frequencies describe which features repeatedly contributed within the fitted workflow and help interpret its sparse models.

[UCI Gene Expression Cancer RNA-Seq dataset](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq)

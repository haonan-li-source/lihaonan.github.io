---
layout: default
title: Sleep, Stress, and Health
---

[← Portfolio](../../)

# Nonparametric Analysis of Sleep, Stress, and Lifestyle

<div class="project-meta"><strong>Format:</strong> Team course project &nbsp; · &nbsp; <strong>Sample:</strong> 374 records &nbsp; · &nbsp; <strong>Focus:</strong> distribution-free inference</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/sleep-health-course-report.pdf' | relative_url }}">Nonparametric Sleep and Lifestyle Analysis Report (PDF)</a><a class="button" href="https://github.com/haonan-li-source/nonparametric-sleep-health">View code and slides</a></div>

<figure class="project-figure"><img src="../../assets/images/sleep-stress-by-disorder.png" alt="Stress levels across sleep disorder categories"><figcaption>Stress distributions differed across participants with no diagnosed disorder, insomnia, and sleep apnea. The analysis uses rank-based inference and does not interpret the pattern as causal.</figcaption></figure>

## Research question

The project examines relationships among sleep duration, sleep disorders, stress, physical activity, and lifestyle measures. Because stress is ordinal, several variables contain many ties, and distributions depart from normality, the analysis uses rank-based and distribution-free methods.

## Methods

- Exact two-sided sign test for a median hypothesis.
- Mann-Whitney comparison with a Hodges-Lehmann location-shift estimate.
- Kruskal-Wallis test followed by Dunn comparisons with Holm adjustment.
- Spearman rank correlations and Fisher exact testing.
- Kernel density estimation and Nadaraya-Watson smoothing.
- Midranks and tie corrections for repeated ordinal values.

## Key results

- **374 complete records:** 219 without a sleep disorder, 77 with insomnia, and 78 with sleep apnea.
- Median sleep duration was **7.2 hours**; sign-test p = 0.0011.
- Stress comparison between disorder and no-disorder groups: p = 0.0025, with a **Hodges-Lehmann shift of +1 stress point**.
- Sleep-duration differences across three groups: **Kruskal-Wallis H = 248.39, p < 0.001**.
- High stress and sleep disorder: **Fisher odds ratio = 6.01, p < 0.001**.
- Sleep duration and stress: **Spearman ρ = -0.811**.

<figure class="project-figure"><img src="../../assets/images/sleep-spearman-heatmap.png" alt="Spearman rank correlation matrix for sleep and lifestyle measures"><figcaption>The rank-correlation matrix highlights the strongest observed relationship: longer sleep duration was associated with lower stress. It also makes clear that the project reports associations rather than causal effects.</figcaption></figure>

<figure class="project-figure"><img src="../../assets/images/sleep-activity-stress-smoother.png" alt="Nadaraya-Watson smoother for physical activity and stress"><figcaption>The nonparametric smoother explores a potentially nonlinear activity–stress pattern without imposing a linear functional form. It is descriptive because stress is ordinal and the study is cross-sectional.</figcaption></figure>

## Conclusion

**Shorter sleep and diagnosed sleep disorders were associated with higher stress in this observational sample, with consistent direction across group comparisons and rank correlation.** The result supports further investigation of sleep and stress together, but the cross-sectional design cannot determine whether sleep changes stress, stress changes sleep, or both reflect other factors.

## Challenge and solution

Discrete scales and tied observations made ordinary normal-theory comparisons inappropriate. The team matched each question to a rank or exact method, applied tie corrections and multiplicity adjustment, and interpreted effect direction and group medians alongside p-values.

## Deliverables and reproduction

The project includes a 17-page report, an 11-page presentation, Python analysis, JSON/CSV results, and generated figures.

```bash
python -X utf8 analysis.py
```

<div class="tag-list"><span>Nonparametric Statistics</span><span>Health Data</span><span>Python</span><span>Rank Tests</span><span>Reproducible Research</span></div>

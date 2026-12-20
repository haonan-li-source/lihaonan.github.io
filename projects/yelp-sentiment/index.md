---
layout: default
title: Tucson Yelp Sentiment Analysis
description: Review-level sentiment analysis and anonymous customer profiling on a 2,000-review Tucson course subset.
---

[← Portfolio](../../)

# Tucson Yelp Review Sentiment and Customer Profiles

<div class="project-meta"><strong>Format:</strong> Two-person course consulting project &nbsp; · &nbsp; <strong>Sample:</strong> 2,000 reviews &nbsp; · &nbsp; <strong>Focus:</strong> text analysis and privacy-aware reporting</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/tucson-yelp-course-poster.pdf' | relative_url }}">Tucson Yelp Sentiment Analysis Poster (PDF)</a><a class="button" href="https://github.com/haonan-li-source/tucson-yelp-sentiment-analysis">View GitHub repository</a></div>

<figure class="project-figure"><img src="../../assets/images/yelp-customer-clusters.png" alt="Anonymous Tucson Yelp customer clusters"><figcaption>Four anonymous customer profiles based on rating, sentiment, and engagement measures. Raw review text and user identifiers are excluded from public outputs.</figcaption></figure>

## Research question

This project examined how review language, star ratings, and engagement signals describe restaurant experiences in Tucson. The implementation focused on two questions: how review-level sentiment varies with ratings and time, and whether repeat reviewers form distinct anonymous customer profiles.

## Methods

- Scored review text with VADER and TextBlob.
- Summarized sentiment by star rating and month.
- Aggregated repeat reviewers in memory and clustered standardized rating, sentiment, and engagement features.
- Used silhouette analysis to assess the selected four-cluster solution.
- Compared an engagement-only rating model with the same model plus VADER sentiment using five-fold cross-validation.
- Published only aggregate tables, model metrics, and de-identified figures.

## Verified results

- Analyzed 2,000 reviews from the original Tucson course subset.
- Clustered 134 repeat reviewers with at least two reviews into four groups.
- The four-cluster solution had a silhouette score of 0.387.
- Mean cross-validated R² was 0.092 for engagement-only features and 0.370 after adding VADER sentiment, a descriptive difference of 0.278 on this subset.

## Conclusion

Sentiment added useful predictive information beyond engagement counts within this course subset, and repeat reviewers formed moderately separated behavioral profiles. The improvement is descriptive rather than causal or universal: it may change with a different Tucson sample, language mix, feature set, or clustering specification.

## My contribution

This was a two-person project completed collaboratively across data preparation, analysis, interpretation, and presentation. Because the course submission required a formal division, it records approximately 40% of the code and 60% of the poster writing and layout as my primary responsibility. I also participated in the shared modeling decisions, result review, visual communication, and final integration.

## Challenge and solution

Review text and user identifiers are analytically useful but should not appear in public outputs. The workflow keeps both fields in memory for scoring and aggregation, then exports only summary statistics, anonymous clusters, metrics, and de-identified figures. Word clouds and quoted “top reviews” were excluded because they could reveal individual language.

## Privacy and reproducibility

The analysis uses a 2,000-row Tucson restaurant subset derived from the Yelp Open Dataset. The code reproduces the aggregate results with the same subset; a newly sampled Tucson dataset may produce different counts and model results. Public outputs contain only aggregate statistics and de-identified figures.

<div class="tag-list"><span>Sentiment Analysis</span><span>VADER</span><span>TextBlob</span><span>Clustering</span><span>Privacy-aware Reporting</span></div>

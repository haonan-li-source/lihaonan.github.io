---
layout: default
title: Estimating Fan Vote Shares and Comparing Scoring Rules
---

[← Projects](../coursework/)

# Estimating Fan Vote Shares and Comparing Scoring Rules

<div class="project-meta"><strong>Format:</strong> Team modeling project &nbsp; · &nbsp; 34 seasons · 264 elimination weeks</div>

<div class="project-actions"><a class="button" href="{{ '/assets/papers/fan-vote-modeling-report.pdf' | relative_url }}">Fan Vote Estimation and Scoring Rules Report (PDF)</a><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/fan-vote-modeling">Read project README</a></div>

## Project at a glance

We reconstructed plausible weekly audience vote shares for a televised competition whose actual votes were private. The data recorded the judges’ scores, the active contestants, the scoring rule, and who was eliminated. We used those observations first to constrain a probability model for the hidden votes, then to examine a policy question: **how often would an alternative scoring rule have changed the result?**

The two stages answer different questions. Reconstruction estimates how the audience might have voted. Counterfactual replay holds the estimated vote shares and judges’ scores fixed and changes the way they are combined. That design makes it possible to attribute a change in the simulated result to the scoring calculation itself.

<figure class="project-figure"><img src="../../assets/images/fan-vote-modeling.png" alt="Bar chart of counterfactual reversal rates in both directions" loading="lazy" decoding="async"><figcaption>Share of elimination outcomes that changed in the team&#x27;s counterfactual replay when switching the scoring rule.</figcaption></figure>

## From eliminations to vote shares

In *Dancing with the Stars*, judges’ scores and eliminations are public. Several different splits of the hidden audience vote can yield the same elimination. We used a Dirichlet prior, which keeps each candidate split on the same 100% scale, and informed it with contestants’ age, industry, partner, region, and estimated support from the previous week.

Each week we simulated **20,000** vote splits, replayed that season’s scoring rule, and kept draws consistent with the observed elimination. The retained draws gave us an estimated vote share and a 95% credible interval for each contestant. Overlapping intervals show where the elimination alone gives little information about the ordering of fan support.

## How to read the estimates

A contestant can survive with a weak judges’ score under several different vote splits. Rejecting draws that eliminate the wrong contestant therefore narrows the possibilities without reducing them to a single answer. We summarized the retained draws with their mean and the middle 95% of the simulated values. The intervals describe uncertainty under the feature-based prior, the scoring rule, and the elimination constraint.

The original Season 5 example makes this visible. Several contestants’ curves overlap around similar vote shares, which means their precise ordering is hard to infer even after using the elimination result. We report the rule-switch results as a historical replay conditional on inferred votes. Matching an elimination used to filter the simulations is a check on reconstruction consistency.

<figure class="project-figure"><img src="../../assets/images/fan-vote-posterior.png" alt="Posterior vote-share distributions for contestants in season 5, week 5" loading="lazy" decoding="async"><figcaption>Original project figure. Each curve summarizes the retained vote-share draws for one contestant. Overlapping curves show how several voter rankings can remain consistent with the same elimination.</figcaption></figure>

### How uncertainty changes across weeks

Season 19 shows how the width of each contestant’s 95% posterior interval changed during the competition. For most contestants who continued, the intervals narrowed sharply from week 1 to week 2. Several widened again later in the season. Wider intervals indicate that a broader range of vote shares remains compatible with the model and the observed results.

<figure class="project-figure"><img src="../../assets/images/fan-vote-uncertainty-season-19.png" alt="Week-by-week widths of estimated fan vote-share intervals in season 19" loading="lazy" decoding="async"><figcaption>Original project figure. Each line tracks the width of one contestant’s 95% posterior vote-share interval across weeks.</figcaption></figure>

## What changes when the rules change?

We reused the scores and estimated votes from **264 elimination weeks across 34 seasons** and changed the scoring rule in the replay.

| Rule change | Weeks in the replay | Eliminations that changed | Reversal rate |
| --- | ---: | ---: | ---: |
| Ranking to percentage scoring | 66 | 14 | 21.21% |
| Percentage scoring to ranking | 198 | 15 | 7.58% |

Converting scores to ranks compresses the differences between contestants, while percentage scoring uses their relative margins. The reversal rates quantify how sensitive the simulated outcomes were to that design choice.

## What the rule comparison adds

The counts behind the percentages matter. The percentage-to-rank replay changed 15 outcomes, one more than the opposite switch, but it covered three times as many weeks. Reporting both the numerator and denominator shows why the direction with the larger count had the smaller reversal rate.

These are replays of different sets of historical weeks. The comparison shows how sensitive each set of outcomes was to a change in its scoring rule. The exercise holds voting behavior fixed, so it addresses the effect of applying another rule to the available scores and inferred shares.

<div class="tag-list"><span>Bayesian Inference</span><span>Monte Carlo</span><span>Counterfactual Simulation</span></div>

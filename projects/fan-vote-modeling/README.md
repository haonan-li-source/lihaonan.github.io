[English](README.md) | [简体中文](README.zh-CN.md)

# Estimating Fan Vote Shares and Comparing Scoring Rules

Team modeling project · 34 seasons · 264 elimination weeks

[Portfolio case study](https://haonan-li-source.github.io/lihaonan.github.io/projects/fan-vote-modeling/)

Reconstructed plausible fan vote shares from observed eliminations and used them to compare ranking and percentage rules.

![Bar chart of counterfactual reversal rates in both directions](../../assets/images/fan-vote-modeling.png)

*Share of elimination outcomes that changed in the team's counterfactual replay when switching the scoring rule.*

## From eliminations to vote shares

In *Dancing with the Stars*, judges’ scores and eliminations are public. Several different splits of the hidden audience vote can yield the same elimination. We used a Dirichlet prior, which keeps each candidate split on the same 100% scale, and informed it with contestants’ age, industry, partner, region, and estimated support from the previous week.

Each week we simulated **20,000** vote splits, replayed that season’s scoring rule, and kept draws consistent with the observed elimination. The retained draws gave us an estimated vote share and a 95% credible interval for each contestant. Overlapping intervals show where the elimination alone gives little information about the ordering of fan support.

![Posterior vote-share distributions for contestants in season 5, week 5](../../assets/images/fan-vote-posterior.png)

*Original project figure. Each curve summarizes the retained vote-share draws for one contestant. Overlapping curves show how several voter rankings can remain consistent with the same elimination.*

## What changes when the rules change?

We reused the scores and estimated votes from **264 elimination weeks across 34 seasons** and changed the scoring rule in the replay.

| Rule change | Weeks in the replay | Eliminations that changed | Reversal rate |
| --- | ---: | ---: | ---: |
| Ranking to percentage scoring | 66 | 14 | 21.21% |
| Percentage scoring to ranking | 198 | 15 | 7.58% |

Converting scores to ranks compresses the differences between contestants, while percentage scoring uses their relative margins. The reversal rates quantify how sensitive the simulated outcomes were to that design choice.

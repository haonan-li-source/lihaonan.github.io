---
layout: default
title: Estimating Fan Vote Shares and Comparing Scoring Rules
---

[← Projects](../coursework/)

# Estimating Fan Vote Shares and Comparing Scoring Rules

<div class="project-meta"><strong>Format:</strong> Team modeling project &nbsp; · &nbsp; 34 seasons · 264 elimination weeks</div>

<div class="project-actions"><a class="button" href="https://github.com/haonan-li-source/lihaonan.github.io/tree/main/projects/fan-vote-modeling">Read project README</a></div>

<figure class="project-figure"><img src="../../assets/images/fan-vote-modeling.png" alt="Bar chart of counterfactual reversal rates in both directions"><figcaption>Share of elimination outcomes that changed in the team's counterfactual replay when switching the scoring rule.</figcaption></figure>

## Research question

Judges’ scores and elimination outcomes are observable, while audience vote shares are hidden. The team treated reconstruction as an inverse problem and asked how strongly the scoring rule itself can alter who goes home.

## Methods

- Modeled each week’s vote shares with a Dirichlet prior informed by contestant features and recent performance.
- Drew 20,000 candidate vote vectors per week and retained draws consistent with the observed elimination. The retained draws describe a distribution of feasible vote shares.
- Replayed weeks under the alternate scoring rule and compared the sensitivity of outcomes to switching from ranks to percentages and vice versa.

## Key results

The team analyzed 264 elimination weeks across 34 seasons. In the rule-switch simulations, changing from ranks to percentages reversed 21.21% of outcomes. The reverse switch changed 7.58%. Reproducing observed eliminations is the acceptance criterion for each draw, so it measures consistency with the observed constraints.

## Design contribution

The project separates two questions: what vote shares are compatible with an observed outcome, and what the same inferred votes would imply under a different decision rule. This preserves uncertainty in the inputs when comparing the rules.

<div class="tag-list"><span>Bayesian Inference</span><span>Monte Carlo</span><span>Counterfactual Simulation</span></div>

---
layout: default
title: DNA Methylation Bayesian Structure Learning
math: true
---

[← Portfolio](../../)

# DNA Methylation Bayesian Structure Learning

<div class="project-meta"><strong>Role:</strong> Main researcher &nbsp; · &nbsp; <strong>Scale:</strong> 121 ENCODE datasets &nbsp; · &nbsp; <strong>Focus:</strong> local structure learning</div>

<div class="project-actions"><a class="button" href="https://github.com/haonan-li-source/dna-methylation-bayesian-structure-learning">View GitHub repository</a></div>

<figure class="project-figure"><img src="../../assets/images/dna-project-presentation-cover.jpg" alt="Project presentation cover combining DNA methylation, Bayesian networks, and stochastic dynamics"><figcaption>The original project presentation introduced the connection between DNA methylation, local structure learning, and stochastic dynamics.</figcaption></figure>

<figure class="project-figure"><img src="../../assets/images/dna-weighted-compatibility.png" alt="Pair-weighted structural agreement for BIC AIC and BDeu"><figcaption>BDeu produced the highest pair-weighted structural agreement across adjacent CpG windows. The repository reports both pair-weighted and equal-weight dataset summaries.</figcaption></figure>

## Research question

DNA methylation measurements can be represented as local triplets of binary CpG states. I investigated whether a Bayesian-network structure inferred from one triplet remains coherent when the genomic window moves by one CpG site. This tests whether local structure is reproducible across overlapping windows rather than being determined by one arbitrary boundary. The analysis separates local statistical compatibility from stronger claims about biological causation.

## My contribution

Under the supervision of Prof. Pearson Antony, I designed and implemented the complete workflow: data processing, quality control, exhaustive DAG scoring, adjacent-window comparison, methylation-state transition analysis, diagnostics, and visualization. I also developed a symbolic eight-state extension that connects category-level Markov dynamics with the stationary joint distribution of one fixed triplet.

## Methods

- Built a vectorized NumPy and pandas pipeline for 121 ENCODE methylation datasets.
- Applied variability and identifiability checks to binary CpG triplets.
- Exhaustively scored all 25 three-node DAGs with BIC, AIC, and BDeu.
- Grouped structures by statistical equivalence and compared adjacent overlapping triplets.
- Reported both pair-weighted agreement and equal-weight dataset averages.
- Expanded a methylation-class birth–death model to eight ordered states and derived its stationary joint distribution under a position-exchangeability assumption.
- Separately estimated an empirical two-state transition summary from adjacent positions within observed triplets.

## Key results

- Processed **650,152 input triplets** and retained **634,824 after quality control (97.64%)**.
- Evaluated approximately **15.87 million triplet–structure combinations**.
- Compared **461,271 overlapping-triplet pairs**.
- Pair-weighted agreement reached **89.35% for BDeu**, 87.65% for BIC, and 85.26% for AIC.
- The equal-weight dataset mean for BDeu was **87.60%**.
- Estimated local persistence included **$P(1\rightarrow1)=0.8369$** and stationary methylated-state probability **$\pi_1=0.7902$**.

<figure class="project-figure"><img src="../../assets/images/dna-bic-bdeu-scatter.png" alt="Dataset-level BIC and BDeu structural compatibility"><figcaption>Each point is one ENCODE dataset. Many points lie above the equality line, showing where BDeu produced higher adjacent-window compatibility than BIC while preserving cross-dataset heterogeneity.</figcaption></figure>

## Empirical local two-state summary

The data contain eight possible ordered triplet configurations. For each observed configuration $(a,b,c)$, I counted the two within-triplet transitions, $a\rightarrow b$ and $b\rightarrow c$. Row-normalizing the four aggregate transition counts produced the empirical local two-state matrix:

| From state | To 0 | To 1 |
|---|---:|---:|
| 0 | 0.3858 | 0.6142 |
| 1 | 0.1631 | 0.8369 |

Solving $\pi=\pi P$ gives $\pi=(0.2098,\ 0.7902)$. Positive cross-state probabilities make the fitted two-state chain irreducible, and positive self-transition probabilities make it aperiodic, so its stationary distribution is unique.

<figure class="project-figure"><img src="../../assets/images/dna-markov-transition-matrix.png" alt="Empirical local Markov transition matrices for all input triplets and retained triplets"><figcaption>The fitted local state process shows strong persistence in the methylated state. This is a descriptive estimate from adjacent positions within observed triplets, not proof that the entire genomic CpG sequence is a stationary first-order Markov chain.</figcaption></figure>

## Symbolic one-triplet eight-state extension

The theoretical model follows the same CpG triplet from time $t$ to $t+1$. It groups the eight configurations into four methylation-count classes: $MC_0=\lbrace000\rbrace$, $MC_1=\lbrace001,010,100\rbrace$, $MC_2=\lbrace011,101,110\rbrace$, and $MC_3=\lbrace111\rbrace$. A single step can gain one methyl group, lose one methyl group, or remain in the same class.

Under a position-exchangeability assumption, each class-level gain or loss probability is divided equally among eligible CpG positions. If $(q_0,q_1,q_2,q_3)$ is the stationary distribution over the four classes, then

$$
\pi_{000}=q_0,\qquad
\pi_{001}=\pi_{010}=\pi_{100}=\frac{q_1}{3},
$$

$$
\pi_{011}=\pi_{101}=\pi_{110}=\frac{q_2}{3},\qquad
\pi_{111}=q_3.
$$

This is a symbolic theoretical extension, not an eight-state numerical fit to the ENCODE data. The complete transition matrix and derivation are provided in the GitHub repository.

## Conclusion

**Both weighting schemes indicate that adjacent windows usually retain compatible local dependence structures, with BDeu giving the highest agreement.** The separate theoretical extension shows that position exchangeability is not the same as CpG independence. Without additional parameter restrictions, the stationary joint distribution generally supports a complete three-node graph. The observed stability therefore supports local reproducibility, not a unique sparse causal network.

## Challenge and solution

Similar-looking summaries answered different questions. Pair weighting emphasizes datasets with more comparable windows, while the dataset mean gives every dataset equal influence. I reported both and kept the spatial-window analysis separate from the symbolic within-triplet Markov model, preventing local dependence measures from being interpreted as genome-wide causal dynamics.

## Outputs

Reviewed Python scripts, aggregate tables, compatibility distributions, ranked-dataset figures, methylation-class summaries, transition analyses, and input-schema documentation.

<div class="tag-list"><span>Bayesian Networks</span><span>DNA Methylation</span><span>Structure Learning</span><span>Markov Chains</span><span>Python</span></div>

---
layout: default
title: Haonan Li | Quantitative Research Portfolio
description: A quantitative research portfolio using statistical modeling, machine learning, and reproducible engineering to turn complex data into evaluated, explainable decisions.
---

<section class="hero">
  <div class="hero-shell">
    <div class="hero-copy">
      <p class="section-kicker">Portfolio · Statistics / Data Science</p>
      <h1>Haonan Li</h1>
      <p class="hero-statement">I use statistical modeling, machine learning, and reproducible engineering to turn complex data into decisions that can be evaluated, explained, and used.</p>
      <p class="hero-lead">I study Data Science at the University of Arizona and Statistics at Capital University of Economics and Business. This portfolio opens the methods, decisions, limitations, and public artifacts behind selected work in biomedical data, finance, experimentation, and applied systems.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="#work">View selected work</a>
        <a class="button button-secondary" href="https://github.com/haonan-li-source">GitHub</a>
        <span class="hero-email">haonanli27@163.com</span>
      </div>
    </div>
    <aside class="academic-panel" aria-label="Academic profile">
      <p class="panel-label">Academic profile</p>
      <div class="academic-item">
        <span>University of Arizona</span>
        <strong>B.S. Data Science</strong>
        <small>GPA 4.00/4.00 · Ranked first in the major</small>
      </div>
      <div class="academic-item">
        <span>Capital University of Economics and Business</span>
        <strong>B.S. Statistics</strong>
        <small>GPA 4.27/5.00 · Ranked second in the major</small>
      </div>
      <div class="academic-note">
        <span>Working across</span>
        <p>Statistical inference, machine learning, biomedical analysis, financial modeling, and decision-support systems.</p>
      </div>
    </aside>
  </div>
</section>

<section class="proof-bar" aria-label="Portfolio highlights">
  <div class="proof-shell">
    <div class="proof-item proof-item-wide"><strong>60+</strong><span>honors and credentials across national, municipal, and university levels</span></div>
    <div class="proof-item"><strong>14</strong><span>selected projects</span></div>
    <div class="proof-item"><strong>4</strong><span>internships</span></div>
    <div class="proof-item"><strong>1 + 1</strong><span>published paper and published patent application</span></div>
  </div>
</section>

<section id="work" class="home-section section-white">
  <div class="section-shell">
    <div class="section-heading">
      <div><p class="section-kicker">Research and innovation</p><h2>Selected research &amp; projects</h2></div>
      <p>Six projects organized around statistical study design, machine learning and prediction, and the translation of analysis into decision-oriented data systems.</p>
    </div>

    <p class="card-hint">Select any project to open its complete case study, including methods, results, limitations, and public artifacts.</p>
    <div class="project-tracks">
      <section class="project-track track-inference" aria-labelledby="track-inference-title">
        <div class="track-heading">
          <div><p class="track-label">Statistical foundations</p><h3 id="track-inference-title">Statistical Inference, Experimentation &amp; Study Design</h3></div>
          <p>Designing defensible analyses for questions about structure, uncertainty, study design, and experimental validity.</p>
        </div>
        <div class="research-grid">
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Computational biology</span><span class="card-note">Main researcher</span></div>
            <h3><a href="./projects/dna-methylation/">DNA Methylation Bayesian Structure Learning</a></h3>
            <p class="card-metric">121 datasets · 15.87M structure scores · 461,271 window pairs</p>
            <p>BDeu gave the highest agreement between adjacent CpG windows, at 89.35% after weighting by window-pair count. I also derived the stationary distribution of an eight-state Markov model under position exchangeability.</p>
            <div class="research-tags"><span>Bayesian networks</span><span>Markov chains</span><span>Python</span></div>
          </article>
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Experimentation</span><span class="card-note">First-named inventor</span></div>
            <h3><a href="./projects/ab-testing/">Small-Sample A/B Testing System</a></h3>
            <p class="card-metric">Adaptive allocation · independent randomized validation</p>
            <p>Designed a dual-stream framework for sparse and cold-start experiments, with confidence-aware shrinkage and historical-prior transfer.</p>
            <div class="research-tags"><span>A/B testing</span><span>Statistical inference</span><span>Patent</span></div>
          </article>
        </div>
      </section>

      <section class="project-track track-risk" aria-labelledby="track-risk-title">
        <div class="track-heading">
          <div><p class="track-label">Modeling for decisions</p><h3 id="track-risk-title">Machine Learning &amp; Predictive Analytics</h3></div>
          <p>Building, validating, and interpreting machine-learning models for consequential healthcare and financial decisions.</p>
        </div>
        <div class="research-grid">
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Healthcare analytics</span><span class="card-note">Two competition awards</span></div>
            <h3><a href="./projects/chronic-care/">Chronic Care Pathway Risk Modeling</a></h3>
            <p class="card-metric">7.68M encounters · 65,705 pathways · PR-AUC 0.187</p>
            <p>Reconstructed longitudinal care pathways and evaluated a model for later acute events. Its PR-AUC was about 3.1 times the event-prevalence baseline.</p>
            <div class="research-tags"><span>Longitudinal data</span><span>LightGBM</span><span>Calibration</span></div>
          </article>
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Financial risk</span><span class="card-note">Published paper</span></div>
            <h3><a href="./projects/credit-risk/">Personal Credit Default Risk Modeling</a></h3>
            <p class="card-metric">150,000 records · five models · ROC-AUC 0.8391</p>
            <p>Completed a leakage-aware comparison under severe class imbalance and interpreted the operational trade-off between detecting defaults and incorrectly flagging lower-risk borrowers.</p>
            <div class="research-tags"><span>Imbalanced learning</span><span>Model comparison</span><span>Publication</span></div>
          </article>
        </div>
      </section>

      <section class="project-track track-systems" aria-labelledby="track-systems-title">
        <div class="track-heading">
          <div><p class="track-label">From analysis to use</p><h3 id="track-systems-title">Decision Analytics &amp; Data Systems</h3></div>
          <p>Turning analytical logic into reviewable data systems and guided workflows for real operating contexts.</p>
        </div>
        <div class="research-grid">
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Applied AI</span><span class="card-note">Beijing First Prize</span></div>
            <h3><a href="./projects/xiangchan/">Xiangchan AI Operations Platform</a></h3>
            <p class="card-metric">22 automated tests · five simulated product cases</p>
            <p>Built and deployed a web platform that helps one rural entrepreneur turn product facts into reviewable marketing materials, with source records, risk checks, and human confirmation.</p>
            <div class="research-tags"><span>Guided workflow</span><span>Traceability</span><span>Human review</span></div>
          </article>
          <article class="research-card">
            <div class="card-topline"><span class="eyebrow">Risk systems</span><span class="card-note">Outstanding completion</span></div>
            <h3><a href="./projects/safetrace/">SafeTrace Asset Security</a></h3>
            <p class="card-metric">Three application scenarios · Municipal-level Outstanding project · RMB 15,000 grant</p>
            <p>Built an explainable tracking and alert prototype for e-bikes, luggage, and high-value assets.</p>
            <div class="research-tags"><span>JavaScript</span><span>Geofencing</span><span>Decision support</span></div>
          </article>
        </div>
      </section>
    </div>
  </div>
</section>

<section id="coursework" class="home-section section-white">
  <div class="section-shell">
    <div class="section-heading compact-heading">
      <div><p class="section-kicker">Coursework and applied projects</p><h2>Methods tested on real data</h2></div>
      <p>Coursework and team studies in statistical inference, predictive modeling, and data engineering.</p>
    </div>
    <div class="course-grid">
      <article class="course-card"><p class="eyebrow">Financial NLP</p><h3><a href="./projects/sp500-sentiment/">Financial News Sentiment and the S&amp;P 500</a></h3><p>The best next-day direction model reached 51.4% balanced accuracy, close to chance.</p><a class="course-demo-link" href="{{ '/demos/sp500-sentiment/' | relative_url }}">Open interactive dashboard</a><strong>18,153 headlines · 3,506 trading days</strong></article>
      <article class="course-card"><p class="eyebrow">Econometrics</p><h3><a href="./projects/us-inflation/">U.S. Inflation and Macroeconomic Factors</a></h3><p>Inflation was persistent, and WTI oil-price growth remained positively associated with CPI inflation across model specifications.</p><strong>298 months · AR(3) · HAC inference</strong></article>
      <article class="course-card"><p class="eyebrow">Nonparametric statistics</p><h3><a href="./projects/sleep-health/">Sleep, Stress, and Lifestyle</a></h3><p>Shorter sleep was associated with higher stress in this sample (Spearman ρ = −0.811).</p><strong>374 records · rank and exact methods</strong></article>
      <article class="course-card"><p class="eyebrow">Customer analytics</p><h3><a href="./projects/yelp-sentiment/">Tucson Yelp Sentiment Analysis</a></h3><p>Identified four distinct profiles among repeat reviewers using ratings, sentiment, and engagement.</p><strong>2,000 reviews · four clusters</strong></article>
      <article class="course-card"><p class="eyebrow">Bayesian modeling</p><h3><a href="./projects/fan-vote-modeling/">Estimating Fan Vote Shares and Comparing Scoring Rules</a></h3><p>Reconstructed plausible fan vote shares from observed eliminations and used them to compare ranking and percentage rules.</p><strong>34 seasons · 264 elimination weeks</strong></article>
      <article class="course-card"><p class="eyebrow">High-dimensional statistics</p><h3><a href="./projects/high-dimensional-cancer/">High-Dimensional Cancer Type Classification with RNA-Seq</a></h3><p>Studied feature screening, penalized classification, and selection stability on a five-class RNA-Seq benchmark.</p><strong>801 samples · 20,531 features</strong></article>
      <article class="course-card"><p class="eyebrow">Survey statistics</p><h3><a href="./projects/nhanes-survey-design/">Complex Survey Inference with NHANES</a></h3><p>Used stratification, clustering, and examination weights to estimate mean adult BMI and its design-based uncertainty.</p><strong>5,520 adult BMI observations in the reanalysis</strong></article>
      <article class="course-card"><p class="eyebrow">Data engineering</p><h3><a href="./projects/distributed-store-upload/">Distributed Store Data Upload over TCP and UDP</a></h3><p>Built an ingestion system that normalizes store files, uploads records over TCP or UDP, logs transfer times, and saves data by store.</p><strong>4 stores · 1,014 records</strong></article>
    </div>
  </div>
</section>

<section id="experience" class="home-section section-tint">
  <div class="section-shell">
    <div class="section-heading">
      <div><p class="section-kicker">Internship experience</p><h2>Research and industry internships</h2></div>
      <p>Four internships across neuroscience research, investment analysis, business intelligence, and government statistics. Each record focuses on the analytical work completed and the evidence produced.</p>
    </div>
    <div class="experience-list">
      <article class="experience-card"><div class="experience-date"><strong>2026</strong><span>Aug–Oct</span></div><div><p class="experience-meta">Research internship · Neuroscience</p><h3><a href="./projects/internships/cibr/">Chinese Institute for Brain Research</a></h3><p>Linked functional imaging, three-dimensional microscopy, and EASI-FISH measurements through z-stack review, spot correction, ROI–gene matrix construction, and exploratory clustering.</p></div><span class="experience-focus">Multimodal data</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2025</strong><span>Jul–Sep</span></div><div><p class="experience-meta">Investment research and data analysis internship</p><h3><a href="./projects/internships/huaneng/">Huaneng Investment Management</a></h3><p>Combined energy-sector research, an internal LLM-adoption study, source-traceable retrieval, and robust analysis of 472 A-share IPOs across four boards.</p></div><span class="experience-focus">Research + analytics</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2025</strong><span>Feb–Mar</span></div><div><p class="experience-meta">Data analysis internship · Business intelligence</p><h3><a href="./projects/internships/trs/">TRS Information Technology</a></h3><p>Integrated sales tables with SQL, reconciled business metrics, and independently built a FineBI dashboard covering product, region, discount, and target performance.</p></div><span class="experience-focus">SQL + FineBI</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2024</strong><span>Jun–Aug</span></div><div><p class="experience-meta">Statistical analysis internship · Public sector</p><h3><a href="./projects/internships/dadong/">Dadong District Statistics Bureau</a></h3><p>Validated enterprise and fixed-asset investment records through cross-period checks, growth and contribution analysis, evidence review, and monitoring ledgers.</p></div><span class="experience-focus">Data validation</span></article>
    </div>
  </div>
</section>

<section id="recognition" class="home-section recognition-section">
  <div class="section-shell">
    <div class="recognition-summary">
      <div class="recognition-intro">
        <p class="section-kicker">Recognition and range</p>
        <strong class="recognition-total">60+</strong>
        <h2>honors and credentials during undergraduate study</h2>
        <p>Spanning academic competitions, research and innovation, leadership, community service, and athletics.</p>
        <p><strong>Selected credentials:</strong> Data Analyst Skills Certificate; National Professional Certificate in Market Research and Analysis.</p>
      </div>
      <div class="recognition-levels" aria-label="Recognition by level">
        <div><strong>11</strong><span>national or international</span></div>
        <div><strong>6</strong><span>provincial or municipal</span></div>
        <div><strong>40+</strong><span>university or college</span></div>
      </div>
    </div>

    <div class="recognition-content">
      <div class="recognition-panel">
        <p class="panel-label">Selected recognition</p>
        <ul class="recognition-list">
          <li><time>2026</time><span><strong>ASA DataFest, Best Insight Award</strong><small>Healthcare pathway modeling and risk evaluation</small></span></li>
          <li><time>2026</time><span><strong>National College Student Statistical Modeling Competition, Beijing Division Second Prize</strong><small>Chronic-care pathway and acute-event risk research</small></span></li>
          <li><time>2026</time><span><strong>“Qingchuang Beijing” “Challenge Cup” Beijing College Student Entrepreneurship Plan Competition, First Prize</strong><small>“Qingzhi Future” special track · Xiangchan AI Operations Platform</small></span></li>
          <li><time>2026</time><span><strong>Houpu Medal</strong><small>Highest honor of the CUEB School of Statistics and Data Science</small></span></li>
          <li><time>2025</time><span><strong>President’s Scholarship Nomination Award</strong><small>Highest university-level honor at CUEB</small></span></li>
          <li><time>2025</time><span><strong>China “AI Plus” Innovation and Entrepreneurship Challenge, National First Prize</strong></span></li>
          <li><time>2024</time><span><strong>16th National College Students Mathematics Competition, National Third Prize</strong><small>35th Beijing College Students Mathematics Competition, First Prize</small></span></li>
        </ul>
      </div>

      <aside class="range-panel">
        <p class="panel-label">Leadership and athletics</p>
        <div class="range-item"><h3>Executive President</h3><p>Led the CUEB School of Statistics and Data Science Student Union; organized the Fangting Forum, orientation programs, and related events reaching nearly 1,000 students; coordinated a Merit Award in the December 9 Chorus Competition; and represented students in exchanges with visiting delegations from George Mason University and the University of Alberta.</p></div>
        <div class="range-item"><h3>Basketball Team Captain</h3><p>Led the team to third place in the 2026 Faculty Cup—its best result in team history—and was selected for the university All-Star roster.</p></div>
        <div class="range-item"><h3>400 m · 56 seconds</h3><p>Runner-up at the 2024 University Sports Meet, meeting the national Level III athlete benchmark; also placed in the 400 m and 1,500 m at university meets.</p></div>
      </aside>
    </div>
  </div>
</section>

<section class="home-section toolkit-section">
  <div class="section-shell toolkit-shell">
    <div><p class="section-kicker">Working toolkit</p><h2>Methods selected for the question—not the other way around.</h2></div>
    <div class="toolkit">
      <div class="tool-group"><strong>Programming and data</strong><span>Python · R · SQL · JavaScript · C++ · Linux · Docker · Node.js · NumPy · pandas · scikit-learn · LightGBM · SQLite</span></div>
      <div class="tool-group"><strong>Statistics and evaluation</strong><span>Bayesian networks · clustering · imbalanced classification · experimentation · nonparametric inference · time series · probability calibration · bootstrap · SHAP</span></div>
      <div class="tool-group"><strong>Research and application</strong><span>Napari · Fiji · Haystack · Ollama · SPSS · FineBI · Excel · Git · LaTeX</span></div>
    </div>
  </div>
</section>

<section class="contact-section">
  <div class="section-shell contact-panel">
    <div><p class="section-kicker">Evidence behind the work</p><h2>Open the case studies for methods, results, limitations, and public artifacts.</h2></div>
    <div class="contact-actions"><a class="button button-primary" href="https://github.com/haonan-li-source">Open GitHub</a></div>
  </div>
</section>

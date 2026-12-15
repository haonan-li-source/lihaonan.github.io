---
layout: default
title: 李昊男 | 定量研究作品集
description: 运用统计建模、机器学习与可复现工程方法，将复杂数据转化为可评估、可解释并能实际使用的决策依据。
---

<section class="hero">
  <div class="hero-shell">
    <div class="hero-copy">
      <p class="section-kicker">作品集 · 统计学 / 数据科学</p>
      <h1>李昊男</h1>
      <p class="hero-statement">我运用统计建模、机器学习与可复现工程方法，将复杂数据转化为可评估、可解释并能实际使用的决策依据。</p>
      <p class="hero-lead">我在亚利桑那大学学习数据科学，同时在首都经济贸易大学学习统计学。本作品集不仅列出项目名称，而是展示代表性工作背后的方法、判断、局限与可公开成果。</p>
      <div class="hero-actions">
        <a class="button button-primary" href="#work">查看代表项目</a>
        <a class="button button-secondary" href="https://github.com/haonan-li-source">GitHub</a>
        <span class="hero-email">haonanli27@163.com</span>
      </div>
    </div>
    <aside class="academic-panel" aria-label="学业背景">
      <p class="panel-label">学业背景</p>
      <div class="academic-item">
        <span>亚利桑那大学</span>
        <strong>数据科学理学学士</strong>
        <small>GPA 4.00/4.00 · 专业排名第一</small>
      </div>
      <div class="academic-item">
        <span>首都经济贸易大学</span>
        <strong>统计学理学学士</strong>
        <small>GPA 4.27/5.00 · 专业排名第二</small>
      </div>
      <div class="academic-note"><span>主要方向</span><p>统计推断、机器学习、生物医学分析、金融建模与决策支持系统。</p></div>
    </aside>
  </div>
</section>

<section class="proof-bar" aria-label="作品集概览">
  <div class="proof-shell">
    <div class="proof-item proof-item-wide"><strong>60+</strong><span>国家级、省市级及校院级荣誉与资质</span></div>
    <div class="proof-item"><strong>14</strong><span>项代表项目</span></div>
    <div class="proof-item"><strong>4</strong><span>段实习经历</span></div>
    <div class="proof-item"><strong>1 + 1</strong><span>已发表论文与已公开专利申请</span></div>
  </div>
</section>

<section id="work" class="home-section section-white">
  <div class="section-shell">
    <div class="section-heading">
      <div><p class="section-kicker">科研与创新</p><h2>代表性研究与项目</h2></div>
      <p>六个项目围绕统计研究设计、机器学习与预测，以及将分析转化为面向决策的数据系统三类工作展开。</p>
    </div>
    <p class="card-hint">点击任意项目可查看完整记录，包括方法、结果、局限与公开材料。</p>
    <div class="project-tracks">
      <section class="project-track track-inference" aria-labelledby="zh-track-inference-title">
        <div class="track-heading"><div><p class="track-label">统计基础</p><h3 id="zh-track-inference-title">统计推断、实验与研究设计</h3></div><p>围绕结构、依赖关系、不确定性、研究设计与实验有效性，构建可检验、可辩护的分析方案。</p></div>
        <div class="research-grid">
          <article class="research-card"><div class="card-topline"><span class="eyebrow">计算生物学</span><span class="card-note">主要研究者</span></div><h3><a href="../projects/dna-methylation/">DNA 甲基化贝叶斯结构学习</a></h3><p class="card-metric">121 个数据集 · 约 1,587 万次结构评分 · 461,271 对窗口</p><p>BDeu 对相邻 CpG 窗口给出最高结构一致率，按窗口对数量加权为 89.35%。另在位置可交换假设下推导了八状态马尔可夫模型的平稳分布。</p><div class="research-tags"><span>贝叶斯网络</span><span>马尔可夫链</span><span>Python</span></div></article>
          <article class="research-card"><div class="card-topline"><span class="eyebrow">实验系统</span><span class="card-note">第一发明人</span></div><h3><a href="../projects/ab-testing/">小样本 A/B 测试系统</a></h3><p class="card-metric">自适应分流 · 独立随机验证</p><p>面向小样本与冷启动实验设计双流框架，并引入置信度收缩和历史先验迁移。</p><div class="research-tags"><span>A/B 测试</span><span>统计推断</span><span>专利</span></div></article>
        </div>
      </section>
      <section class="project-track track-risk" aria-labelledby="zh-track-risk-title">
        <div class="track-heading"><div><p class="track-label">面向决策的建模</p><h3 id="zh-track-risk-title">机器学习与预测分析</h3></div><p>面向医疗与金融决策，完成机器学习模型的构建、验证、校准、比较与结果解释。</p></div>
        <div class="research-grid">
          <article class="research-card"><div class="card-topline"><span class="eyebrow">医疗分析</span><span class="card-note">两项竞赛奖项</span></div><h3><a href="../projects/chronic-care/">慢病诊疗路径风险建模</a></h3><p class="card-metric">768 万条就诊记录 · 65,705 条路径 · PR-AUC 0.187</p><p>重构纵向诊疗路径并预测后续急性事件。模型的 PR-AUC 约为测试集中事件发生率基线的 3.1 倍。</p><div class="research-tags"><span>纵向数据</span><span>LightGBM</span><span>模型校准</span></div></article>
          <article class="research-card"><div class="card-topline"><span class="eyebrow">金融风险</span><span class="card-note">已发表论文</span></div><h3><a href="../projects/credit-risk/">个人信用违约风险建模</a></h3><p class="card-metric">约 15 万条记录 · 5 类模型 · ROC-AUC 0.8391</p><p>在严重类别不平衡下完成防止数据泄漏的统一比较，并讨论识别违约者与误判低风险借款人的实际取舍。</p><div class="research-tags"><span>不平衡学习</span><span>模型比较</span><span>论文发表</span></div></article>
        </div>
      </section>
      <section class="project-track track-systems" aria-labelledby="zh-track-systems-title">
        <div class="track-heading"><div><p class="track-label">从分析到使用</p><h3 id="zh-track-systems-title">决策分析与数据系统</h3></div><p>将分析逻辑转化为面向真实使用场景的可复核数据系统与引导式工作流程。</p></div>
        <div class="research-grid">
          <article class="research-card"><div class="card-topline"><span class="eyebrow">应用型 AI</span><span class="card-note">北京市一等奖</span></div><h3><a href="../projects/xiangchan/">乡产 AI 运营平台</a></h3><p class="card-metric">22 项自动化测试 · 5 个模拟产品案例</p><p>开发并部署网页运营平台，让一个乡村经营者就能把零散产品信息整理成可复核的推广材料。流程保留来源、风险检查与人工确认。</p><div class="research-tags"><span>引导式流程</span><span>来源追溯</span><span>人工复核</span></div></article>
          <article class="research-card"><div class="card-topline"><span class="eyebrow">风险系统</span><span class="card-note">优秀结项</span></div><h3><a href="../projects/safetrace/">SafeTrace 资产安全系统</a></h3><p class="card-metric">三类应用场景 · 市级优秀项目 · 15,000 元资助</p><p>构建了面向电动车、行李和高价值资产的可解释追踪与告警原型。</p><div class="research-tags"><span>JavaScript</span><span>电子围栏</span><span>决策支持</span></div></article>
        </div>
      </section>
    </div>
  </div>
</section>

<section id="coursework" class="home-section section-white">
  <div class="section-shell">
    <div class="section-heading compact-heading"><div><p class="section-kicker">课程与应用项目</p><h2>在真实数据上检验方法</h2></div><p>课程作业与团队研究涵盖统计推断、预测建模和数据工程。</p></div>
    <div class="course-grid">
      <article class="course-card"><p class="eyebrow">金融 NLP</p><h3><a href="../projects/sp500-sentiment/">金融新闻情绪与 S&amp;P 500</a></h3><p>次日涨跌预测的最佳平衡准确率为 51.4%，接近随机基准。</p><a class="course-demo-link" href="{{ '/demos/sp500-sentiment/' | relative_url }}">打开交互看板</a><strong>18,153 条新闻 · 3,506 个交易日</strong></article>
      <article class="course-card"><p class="eyebrow">计量经济学</p><h3><a href="../projects/us-inflation/">美国通胀与宏观因素</a></h3><p>通胀具有较强的持续性。不同模型设定下，WTI 油价增速与 CPI 通胀均呈正相关。</p><strong>298 个月度观测 · AR(3) · HAC 推断</strong></article>
      <article class="course-card"><p class="eyebrow">非参数统计</p><h3><a href="../projects/sleep-health/">睡眠、压力与生活方式</a></h3><p>样本中，睡眠时间较短的人往往压力较高（Spearman ρ = −0.811）。</p><strong>374 条记录 · 秩方法与精确方法</strong></article>
      <article class="course-card"><p class="eyebrow">客户分析</p><h3><a href="../projects/yelp-sentiment/">图森 Yelp 评论情绪分析</a></h3><p>根据评分、情绪和互动特征，在多次发表评论的用户中识别出四类匿名画像。</p><strong>2,000 条评论 · 4 个聚类</strong></article>
      <article class="course-card"><p class="eyebrow">贝叶斯建模</p><h3><a href="../projects/fan-vote-modeling/">观众得票反推与计分规则比较</a></h3><p>用评委评分和淘汰结果反推观众得票比例，并模拟比较排名制和百分比制。</p><strong>34 季 · 264 个淘汰周</strong></article>
      <article class="course-card"><p class="eyebrow">高维统计</p><h3><a href="../projects/high-dimensional-cancer/">基于 RNA-Seq 的超高维癌症类型分类</a></h3><p>在五类 RNA-Seq 数据上研究特征筛选、正则化分类与变量入选稳定性。</p><strong>801 个样本 · 20,531 个特征</strong></article>
      <article class="course-card"><p class="eyebrow">抽样统计</p><h3><a href="../projects/nhanes-survey-design/">NHANES 复杂抽样推断</a></h3><p>结合分层、整群与体检权重，估计成人平均 BMI 及其抽样误差。</p><strong>复核分析纳入 5,520 个成人 BMI 观测</strong></article>
      <article class="course-card"><p class="eyebrow">数据工程</p><h3><a href="../projects/distributed-store-upload/">分布式门店数据上传系统</a></h3><p>独立实现门店数据标准化、TCP/UDP 传输、耗时记录和分店存储。</p><strong>4 家门店 · 1,014 条记录</strong></article>
    </div>
  </div>
</section>

<section id="experience" class="home-section section-tint">
  <div class="section-shell">
    <div class="section-heading"><div><p class="section-kicker">实习经历</p><h2>科研与行业实习</h2></div><p>四段实习横跨神经科学研究、投资分析、商业智能与政府统计，重点展示具体完成的分析工作与可核验产出。</p></div>
    <div class="experience-list">
      <article class="experience-card"><div class="experience-date"><strong>2026</strong><span>08–10</span></div><div><p class="experience-meta">科研实习 · 神经科学</p><h3><a href="../projects/internships/cibr/">北京脑科学与类脑研究所</a></h3><p>连接功能成像、三维显微图像和 EASI-FISH 测量，完成 z-stack 复核、荧光点修正、ROI–gene 矩阵构建和探索性聚类。</p></div><span class="experience-focus">多模态数据</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2025</strong><span>07–09</span></div><div><p class="experience-meta">投资研究与数据分析实习</p><h3><a href="../projects/internships/huaneng/">华能投资管理有限公司</a></h3><p>完成能源行业研究、内部大模型采用研究、可追溯检索原型，以及覆盖四个板块的 472 个 A 股 IPO 分析。</p></div><span class="experience-focus">研究 + 分析</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2025</strong><span>02–03</span></div><div><p class="experience-meta">数据分析实习 · 商业智能</p><h3><a href="../projects/internships/trs/">拓尔思信息技术</a></h3><p>使用 SQL 整合销售数据、核验业务指标，并独立搭建覆盖产品、地区、折扣和目标完成率的 FineBI 看板。</p></div><span class="experience-focus">SQL + FineBI</span></article>
      <article class="experience-card"><div class="experience-date"><strong>2024</strong><span>06–08</span></div><div><p class="experience-meta">统计分析实习 · 政府统计</p><h3><a href="../projects/internships/dadong/">沈阳市大东区统计局</a></h3><p>通过跨期核验、增长与贡献分析、材料复核和监测台账，验证企业经营与固定资产投资数据。</p></div><span class="experience-focus">数据核验</span></article>
    </div>
  </div>
</section>

<section id="recognition" class="home-section recognition-section">
  <div class="section-shell">
    <div class="recognition-summary">
      <div class="recognition-intro"><p class="section-kicker">荣誉与维度</p><strong class="recognition-total">60+</strong><h2>本科期间荣誉与资质</h2><p>涵盖学术竞赛、科研创新、领导力、志愿服务与体育。</p><p><strong>代表性资质：</strong>初级数据分析师证书、全国市场调查与分析专业技能证书。</p></div>
      <div class="recognition-levels" aria-label="各级荣誉数量"><div><strong>11</strong><span>项国家级或国际级</span></div><div><strong>6</strong><span>项省市级</span></div><div><strong>40+</strong><span>项校院级</span></div></div>
    </div>
    <div class="recognition-content">
      <div class="recognition-panel"><p class="panel-label">代表性荣誉</p><ul class="recognition-list">
        <li><time>2026</time><span><strong>ASA DataFest, Best Insight Award</strong><small>慢病诊疗路径与风险评估</small></span></li>
        <li><time>2026</time><span><strong>全国大学生统计建模大赛北京赛区二等奖</strong><small>慢病诊疗路径与急性事件风险研究</small></span></li>
        <li><time>2026</time><span><strong>“青创北京”2026 年“挑战杯”首都大学生创业计划竞赛一等奖</strong><small>“青智未来”新质生产力专项赛 · 乡产 AI 运营平台</small></span></li>
        <li><time>2026</time><span><strong>厚璞奖章</strong><small>首都经济贸易大学统计与数据科学学院最高荣誉</small></span></li>
        <li><time>2025</time><span><strong>校长奖学金提名奖</strong><small>首都经济贸易大学校级最高荣誉</small></span></li>
        <li><time>2025</time><span><strong>中国“AI Plus”创新创业挑战赛全国一等奖</strong></span></li>
        <li><time>2024</time><span><strong>第十六届全国大学生数学竞赛全国三等奖</strong><small>第三十五届北京市大学生数学竞赛一等奖</small></span></li>
      </ul></div>
      <aside class="range-panel"><p class="panel-label">领导力与体育</p><div class="range-item"><h3>学生会执行主席</h3><p>领导统计与数据科学学院学生会，组织芳榳论坛、迎新等活动，累计覆盖近 1,000 名学生；统筹学院参加“一二九”合唱比赛并获优胜奖；在乔治梅森大学、阿尔伯塔大学等高校来访时作为学生代表参与交流。</p></div><div class="range-item"><h3>男子篮球队队长</h3><p>带领球队获 2026 年“学院杯”季军，创队史最佳成绩，并入选校级全明星阵容。</p></div><div class="range-item"><h3>400 米 · 56 秒</h3><p>获 2024 年校运会男子 400 米亚军，成绩达到国家三级运动员标准；另多次在校级 400 米与 1,500 米项目中获得名次。</p></div></aside>
    </div>
  </div>
</section>

<section class="home-section toolkit-section"><div class="section-shell toolkit-shell"><div><p class="section-kicker">工作工具</p><h2>根据问题选择方法，而不是反过来。</h2></div><div class="toolkit"><div class="tool-group"><strong>编程与数据</strong><span>Python · R · SQL · JavaScript · C++ · Linux · Docker · Node.js · NumPy · pandas · scikit-learn · LightGBM · SQLite</span></div><div class="tool-group"><strong>统计与评估</strong><span>贝叶斯网络 · 聚类 · 不平衡分类 · 实验设计 · 非参数推断 · 时间序列 · 概率校准 · Bootstrap · SHAP</span></div><div class="tool-group"><strong>研究与应用</strong><span>Napari · Fiji · Haystack · Ollama · SPSS · FineBI · Excel · Git · LaTeX</span></div></div></div></section>

<section class="contact-section"><div class="section-shell contact-panel"><div><p class="section-kicker">工作背后的证据</p><h2>打开完整项目页，查看方法、结果、局限与公开材料。</h2></div><div class="contact-actions"><a class="button button-primary" href="https://github.com/haonan-li-source">打开 GitHub</a></div></div></section>

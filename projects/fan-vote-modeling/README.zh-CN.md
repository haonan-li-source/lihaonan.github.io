[English](README.md) | [简体中文](README.zh-CN.md)

# 观众得票反推与计分规则比较

34 季 · 264 个淘汰周

团队把看不到的观众得票比例建模为贝叶斯反问题。每周从 Dirichlet 分布抽取 20,000 组候选票份额，根据已知淘汰结果保留可行的组合，再用这些票份额比较两套计分规则。分析覆盖 34 季的 264 个淘汰周。反事实模拟中，排名制换为百分比制时 21.21% 的结果改变，反向替换时为 7.58%。

![观众得票反推与计分规则比较](../../assets/images/fan-vote-modeling.png)

[英文项目页](https://haonan-li-source.github.io/lihaonan.github.io/projects/fan-vote-modeling/)

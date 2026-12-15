[English](README.md) | [简体中文](README.zh-CN.md)

# 基于 RNA-Seq 的超高维癌症类型分类

801 个样本 · 20,531 个特征


![基于 RNA-Seq 的超高维癌症类型分类](../../assets/images/high-dimensional-cancer.png)

[英文项目页](https://haonan-li-source.github.io/lihaonan.github.io/projects/high-dimensional-cancer/)

## 项目问题与分析流程

样本数远小于表达特征数时，模型容易选中只在一次划分中表现好的变量。这个课程项目先筛选特征，再比较不同的正则化分类模型，最后检查换一批训练样本后哪些变量仍然会被选中。

1. **先划分数据。** 分层划分训练集和测试集，标准化与 F 分数排序均在训练集上完成。
2. **筛到 1,000 个候选特征。** 用 F 分数衡量类别间的表达差异相对于类别内波动有多大，从 **20,531** 个特征中保留约 **4.9%**。
3. **比较不同惩罚方法。** Ridge 做系数收缩，Lasso 可以将部分系数压到零，Elastic Net 结合两类惩罚，Adaptive Lasso 根据初始 Ridge 估计调整惩罚权重。XGBoost 用作非线性对照。
4. **检查入选是否稳定。** 在训练集上做 **50 次**重抽样并重新拟合 Lasso，记录每个变量进入模型的次数。

## 模型在测试集中怎样区分五类样本

课程答辩展示了 Lasso 在一次留出测试集上的混淆矩阵。**159 个样本中正确分类 158 个**，唯一一例是乳腺肿瘤被分为肺腺癌。混淆矩阵能直接看出错误发生在哪一类，也能看到每个类别的测试样本量。

![Lasso 留出测试集混淆矩阵](../../assets/images/cancer-lasso-confusion.png)

*按课程答辩中的 Lasso 混淆矩阵重绘。*

表达热图展示入选特征在样本间的相对表达差异，顶部色条标出真实肿瘤类型。系数路径图以乳腺癌为例，显示惩罚逐步减弱时哪些系数开始偏离零。这两张图分别展示了表达模式和模型如何使用这些特征。

![带癌种标注的入选特征表达热图](../../assets/images/cancer-expression-heatmap.png)

![乳腺癌类别下的 Lasso 系数路径](../../assets/images/cancer-coefficient-path.png)

*两图均来自原始答辩材料。特征使用基准数据中的匿名编号。*

## 数据与结果解读

UCI 数据包含五类肿瘤的 **801 个样本**，表达特征使用匿名基因编号。入选频率反映的是变量在这套分析流程中被重复选中的程度，有助于理解稀疏模型为何选出这些特征。

[UCI RNA-Seq 基准数据](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq)

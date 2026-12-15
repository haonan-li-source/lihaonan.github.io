[English](README.md) | [简体中文](README.zh-CN.md)

# NHANES 复杂抽样推断

复核分析纳入 5,520 个成人 BMI 观测


## 项目在做什么

我们用美国国家健康与营养调查 NHANES 2013–2014 的公开资料，估计成人平均 BMI 以及估计本身有多大抽样误差。这份调查使用分层、整群和不等概率抽样，直接算样本均值会忽略每位受访者代表的人数不同这一点。

原课程报告还做了加权描述、未应答分析、分组估计和调查回归。README 里选出成人 BMI 作为完整例子，用体检权重重新计算总体和三个年龄组，并提供了可复算脚本。

![NHANES 复杂抽样推断](../../assets/images/nhanes-survey-design.png)

[英文项目页](https://haonan-li-source.github.io/lihaonan.github.io/projects/nhanes-survey-design/) · [阅读英文课程报告](https://haonan-li-source.github.io/lihaonan.github.io/assets/papers/nhanes-survey-course-report.pdf)

英文原报告保留了课程分析。这里的 BMI 结果来自后来按体检权重复算的版本。

## 平均 BMI 和抽样误差怎样算

按受访者编号合并人口学与体格测量数据，将 20 岁及以上且有 BMI 记录的人作为分析域。BMI 来自实地体检，因此估计平均值时使用**体检中心权重**。

计算标准误时，先用 Taylor 线性化取得每条记录加权离差对均值的贡献，再在初级抽样单元内汇总，最后比较 **15 个分层**内各自两个抽样单元之间的差异。分析域之外的体检样本贡献为零，仍保留在方差计算的抽样结构中。

| 指标 | 结果 |
| --- | ---: |
| 有 BMI 记录的成人 | 5,520 人 |
| 体检加权平均 BMI | 29.16 kg/m² |
| 考虑抽样设计的标准误 | 0.17 kg/m² |
| 95% 置信区间 | 28.79–29.53 kg/m² |

## 为什么既要加权，也要考虑抽样结构

体检权重决定一位受访者对全国估计有多大贡献。成人组的平均 BMI 等于 BMI 的加权总和除以这个分析域的权重之和。这样，每条记录对总体均值的贡献与它在调查中的代表性对应。

估计精度还取决于哪些人被集中抽在同一个初级抽样单元里，以及单元如何分层。对同一个抽样单元中的人，不能当作彼此独立的简单随机样本来计算标准误。这里先在抽样单元内汇总线性化贡献，再比较同一分层内的单元总量。切出年龄组时仍保留整个抽样结构，用它来估计该组的不确定性。

## 按成人年龄分组复核

用相同的体检权重和方差方法，得到三个年龄组的平均 BMI：**20–39 岁 28.62、40–59 岁 29.67、60 岁及以上 29.18**（kg/m²）。40–59 岁组的点估计最高，图中的区间同时展示了各组均值的抽样不确定性。

![三个成人年龄组的加权 BMI 均值和 95% 置信区间](../../assets/images/nhanes-bmi-age-domains.png)

*虚线是全部成人的估计均值 29.16 kg/m²，括号内样本数为未加权计数。*

## 怎样读年龄组比较

图上的样本数是实际量到 BMI 的人数，圆点是按体检权重计算的总体估计。人数相近，并不意味着各组估计的标准误相同。虚线保留了全部成人的加权均值，让三个年龄组有同一个参照点。

40–59 岁组的点估计最高，描述的是这一调查周期的加权结果。如果要检验两个年龄组的均值差异，还需要利用调查设计专门估计均值差的方差。

## 复算

从 CDC 下载两个 XPT 文件，安装 pandas 后运行。

~~~bash
python reanalyze_bmi.py DEMO_H.XPT BMX_H.XPT --by-age
~~~

[CDC 人口学数据](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DEMO_H.htm) · [CDC 体格测量数据](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/BMX_H.htm) · [CDC 权重指南](https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx)

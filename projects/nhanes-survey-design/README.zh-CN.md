[English](README.md) | [简体中文](README.zh-CN.md)

# NHANES 复杂抽样推断

复核分析纳入 5,520 个成人 BMI 观测


![NHANES 复杂抽样推断](../../assets/images/nhanes-survey-design.png)

[英文项目页](https://haonan-li-source.github.io/lihaonan.github.io/projects/nhanes-survey-design/)

## 为什么要考虑抽样设计

NHANES 的受访者抽中概率不同，抽样过程还有分层和整群结构。课程小组报告涵盖加权描述统计、项目未应答、分组估计和加权回归。作品集这里选取成人平均 BMI，用 2013–2014 年公开数据复算。

## 平均 BMI 和抽样误差怎样算

按受访者编号合并人口学与体格测量数据，将 20 岁及以上且有 BMI 记录的人作为分析域。BMI 来自实地体检，因此估计平均值时使用**体检中心权重**。

计算标准误时，先用 Taylor 线性化取得每条记录加权离差对均值的贡献，再在初级抽样单元内汇总，最后比较 **15 个分层**内各自两个抽样单元之间的差异。分析域之外的体检样本贡献为零，仍保留在方差计算的抽样结构中。

| 指标 | 结果 |
| --- | ---: |
| 有 BMI 记录的成人 | 5,520 人 |
| 体检加权平均 BMI | 29.16 kg/m² |
| 考虑抽样设计的标准误 | 0.17 kg/m² |
| 95% 置信区间 | 28.79–29.53 kg/m² |

## 按成人年龄分组复核

用相同的体检权重和方差方法，得到三个年龄组的平均 BMI：**20–39 岁 28.62、40–59 岁 29.67、60 岁及以上 29.18**（kg/m²）。40–59 岁组的点估计最高，图中的区间同时展示了各组均值的抽样不确定性。

![三个成人年龄组的加权 BMI 均值和 95% 置信区间](../../assets/images/nhanes-bmi-age-domains.png)

*虚线是全部成人的估计均值 29.16 kg/m²，括号内样本数为未加权计数。*

## 复算

从 CDC 下载两个 XPT 文件，安装 pandas 后运行。

~~~bash
python reanalyze_bmi.py DEMO_H.XPT BMX_H.XPT --by-age
~~~

[CDC 人口学数据](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/DEMO_H.htm) · [CDC 体格测量数据](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/BMX_H.htm) · [CDC 权重指南](https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx)

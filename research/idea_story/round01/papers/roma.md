# IS01-ROMA · RoMa

**RoMa: Robust Dense Feature Matching** · CVPR 2024 主会 · 参考论文。

作者：Johan Edstedt、Qiyu Sun、Georg Bökman、Mårten Wadenbäck、Michael Felsberg。核验：2026-11-21；本地运行：未运行。

## 问题与引言转折

稠密匹配通常先作粗定位，再逐步精化。粗阶段需要抵抗大幅外观变化，细阶段需要精确定位；同一个特征骨干不一定同时满足两种要求。有限三维监督还可能使粗特征过拟合。引言的转折由此形成：问题不只是特征“不够强”，也可能是不同阶段被迫承担不相容的职责。

## 方法怎样回应

用冻结 DINOv2 提供粗尺度表征，并另设精细特征。粗尺度对应存在多个候选，直接回归位置可能混合不同模式，因此预测位置候选的概率；局部精化则采用鲁棒回归。特征、输出表示和损失三者围绕同一阶段差异展开。这里并非只加一个基础模型，而是说明为何不同阶段需要不同信息和误差处理。

## 证据定位

作者版 Table 1 比较冻结特征，Table 2 逐步改变特征共享、细特征、解码器与损失；§3.2–3.4 给出设计理由。CVF 补充 §F 说明消融验证集，§I 说明采样。应同时看单像素精度与困难外观条件下的鲁棒性，避免仅凭总分为所有组件补写理由。

## 已有思想归属

问题属于稠密对应。DKM 是论文明确的直接基线，GP 匹配编码器与细化路线有继承关系；实现也明确基于 DKM。DINOv2 是上游预训练成果。**Balanced sampling 沿用 DKM，不是 RoMa 新增，更不能成为我们迁移到手术后的自动创新。**将既有采样、基础模型和鲁棒拟合组合起来，仍须另证新现象与必要改进。

## 未验证的迁移提问

内窥镜中的大致组织对应与精确几何定位是否存在类似职责冲突？可固定数据和估计器，分别检查共享与分离特征的失败分布。反光、时间不同步和跨时刻形变须分开诊断；不能说组织形变本身破坏同步标定双视图极线约束。当前没有证据表明自然场景收益会直接转移。

## 开放状态、限制与核读范围

代码 MIT，DINOv2 Apache-2.0；已确认作者权重链接，独立权重授权未完全澄清。训练依赖 MegaDepth/ScanNet 及预处理，官方例子用四进程，不是最低配置保证。已读 arXiv v2（2023-12-11）前七页、CVF 补充及匹配/模型加载代码；CVF 主文抓取失败，未将作者版冒称会议最终版。当前仓库提示与原始实验实现有差异；未运行。

## 第一手来源

- [正式会议](https://openaccess.thecvf.com/content/CVPR2024/html/Edstedt_RoMa_Robust_Dense_Feature_Matching_CVPR_2024_paper.html)
- [实际核读作者版](https://arxiv.org/pdf/2305.15404v2)
- [CVF 补充，含 §I 采样归属](https://openaccess.thecvf.com/content/CVPR2024/supplemental/Edstedt_RoMa_Robust_Dense_CVPR_2024_supplemental.pdf)
- [作者仓库](https://github.com/Parskatt/RoMa)
- [匹配实现](https://github.com/Parskatt/RoMa/blob/main/romatch/models/matcher.py)；[模型构造](https://github.com/Parskatt/RoMa/blob/main/romatch/models/model_zoo/roma_models.py)；[权重加载](https://github.com/Parskatt/RoMa/blob/main/romatch/models/model_zoo/__init__.py)

[返回总览](../README.md)

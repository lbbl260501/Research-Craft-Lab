---
id: "MIG-06"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第6专题 · 成像物理与生成式反问题

**训练重点**：正问题、可辨识性、数据一致性和概率先验。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R14**：[Diffusion Posterior Sampling for General Noisy Inverse Problems（ICLR 2023）](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)——观测一致、噪声、生成先验
- **R21**：[fastMRI official code/data entry（已归档）](https://github.com/facebookresearch/fastmri)——原始k空间、欠采样与重建
- **R22**：[SynthRAD2025 数据和挑战官网](https://synthrad2025.grand-challenge.org/data/)——MRI/CBCT→CT 配对数据及限制
- **R02**：[Generative Models for Medical Image Creation and Translation（2026）](https://www.mdpi.com/1424-8220/26/3/862)——区分生成、合成和跨模态转换

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-06-01｜统一正反问题

**题型**：数理　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

写出y=A(x)+ε，并分别指明MRI欠采样、低剂量CT投影和PET计数中x,y,A,ε的含义。哪个可能是非线性的？不要把噪声一概设成同一高斯分布。

**交付**：三模态正问题表。

<details><summary>一级提示（可选，先自行作答）</summary>

必要时结合成像物理知识补充。

</details>

### MIG-06-02｜欠采样傅里叶测量

**题型**：数理　**资源级别**：L0　**材料**：[R21](https://github.com/facebookresearch/fastmri)

给定一维四点信号及保留两个频率分量的掩膜，写出A=MF，说明为何不同x可能产生相同y；可用CPU计算一组零空间向量。

**交付**：一个明确不可辨识反例。

<details><summary>一级提示（可选，先自行作答）</summary>

4点玩具不是临床MRI模型。

</details>

### MIG-06-03｜数据拟合与生成合理性冲突

**题型**：反例/方法　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

构造两幅都满足观测近似Ax≈y但细节不同的图像；说明生成先验与采集数据各自提供什么信息，为什么逼真不等于原患者真值。

**交付**：两种解释及其边界。

<details><summary>一级提示（可选，先自行作答）</summary>

需区分“生成补全”与“可信重建”。

</details>

### MIG-06-04｜高斯与Poisson噪声

**题型**：数理　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

写出高斯负对数似然中的平方残差和Poisson计数的负对数似然（可略常数），比较低计数PET为什么不宜无条件用同样MSE。

**交付**：两种损失函数与假设。

<details><summary>一级提示（可选，先自行作答）</summary>

计数均值需为正。

</details>

### MIG-06-05｜生成先验、后验与MAP

**题型**：数理　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

从Bayes公式写出p(x|y)∝p(y|x)p(x)，比较最大后验点估计与从后验采样的解释差别；用一维多峰先验构造MAP与均值不同的例子。

**交付**：概率关系和简明图示。

<details><summary>一级提示（可选，先自行作答）</summary>

只需教学模型。

</details>

### MIG-06-06｜DPS的基本思想辨析

**题型**：历史/方法　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

阅读全文摘要及核心公式，说明生成先验采样与测量残差梯度如何在逆问题中连接；不要把论文已有的机制当成自己提出的。

**交付**：一张测量—先验流程图。

<details><summary>一级提示（可选，先自行作答）</summary>

难点公式待进一步精读后可做选做。

</details>

### MIG-06-07｜病灶“补出来”了怎么办

**题型**：医学/反例　**资源级别**：L0　**材料**：[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)、[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)

设真实CT含一处小病灶但欠采样数据不足，两个重建都能贴合采集数据，其中一个消失该病灶。拟定能检测这种风险的评价方案，并解释没有可靠真值时什么无法确认。

**交付**：必要证据清单及失败模式。

<details><summary>一级提示（可选，先自行作答）</summary>

重点是验证对象，不是新方法。

</details>

### MIG-06-08｜研究数据资源比较

**题型**：材料/规范　**资源级别**：L0　**材料**：[R21](https://github.com/facebookresearch/fastmri)、[R22](https://synthrad2025.grand-challenge.org/data/)、[R23](https://www.cancerimagingarchive.net/browse-collections/)

对fastMRI、SynthRAD2025和TCIA，辨别哪些提供原始测量、哪些主要提供影像对、哪些需要另申请访问。说明即使公开也可能受训练/评测协议限制。

**交付**：数据可得性与用途对照表。

<details><summary>一级提示（可选，先自行作答）</summary>

无需下载数据。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

---
id: "MIG-07"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第7专题 · 2D、2.5D与3D医学结构

**训练重点**：体数据、空间分辨率、切片连续性和内存。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R03**：[3D diffusion models for medical imaging（2026）](https://www.sciencedirect.com/science/article/pii/S2352914826001036)——体数据资源与任务
- **R17**：[Denoising diffusion probabilistic models for 3D medical image generation（Scientific Reports 2023）](https://www.nature.com/articles/s41598-023-34341-2)——医学3D样本、读者评价与代码
- **R19**：[MedMNIST / MedMNIST+（官方）](https://medmnist.com/)——18个2D/3D数据集与多分辨率、教学用
- **R20**：[Medical Segmentation Decathlon（官方）](https://medicaldecathlon.com/dataaws/)——体数据、医学结构标签
- **R25**：[MONAI GenerativeModels（归档于2025-02-07）](https://github.com/Project-MONAI/GenerativeModels)——2D/3D、VAE、DDPM、LDM、inpainting教学代码

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-07-01｜切片独立与体一致性

**题型**：反例/结构　**资源级别**：L0　**材料**：[R03](https://www.sciencedirect.com/science/article/pii/S2352914826001036)、[R17](https://www.nature.com/articles/s41598-023-34341-2)

构造三个连续MRI切片：每张单独看合理，但病灶质心位置交替跳变。解释2D外观好为何不等于3D解剖一致，并给出两个可计算体一致性指标。

**交付**：示意图及两项指标。

<details><summary>一级提示（可选，先自行作答）</summary>

医学体素的真实空间坐标要考虑spacing。

</details>

### MIG-07-02｜2D、2.5D、3D条件的信息差异

**题型**：方法/比较　**资源级别**：L0　**材料**：[R03](https://www.sciencedirect.com/science/article/pii/S2352914826001036)

比较每次输入一张切片、相邻五张切片和完整体数据，分别列出看到的信息、边界效应、训练成本和推理一致性。

**交付**：输入—输出依赖表。

<details><summary>一级提示（可选，先自行作答）</summary>

不能笼统说“3D一定更准确”。

</details>

### MIG-07-03｜显存容量估算

**题型**：数理/资源　**资源级别**：L0　**材料**：[R03](https://www.sciencedirect.com/science/article/pii/S2352914826001036)

对于float32张量形状[1,1,128,256,256]，求原始输入内存MiB；再讨论为什么训练峰值显存通常远大于输入张量。改变float16再计算。

**交付**：两项计算与峰值内存因素表。

<details><summary>一级提示（可选，先自行作答）</summary>

默认二进制MiB；包括中间激活与优化器。

</details>

### MIG-07-04｜各向异性spacing

**题型**：几何/数理　**资源级别**：L0　**材料**：[R03](https://www.sciencedirect.com/science/article/pii/S2352914826001036)、[R20](https://medicaldecathlon.com/dataaws/)

体素spacing=(0.5,0.5,3.0)mm。沿三轴都移动4个voxel，分别对应多少mm？如果网络的3D卷积对三个轴一视同仁，会有什么潜在问题？

**交付**：真实距离计算和一条结构推论。

<details><summary>一级提示（可选，先自行作答）</summary>

这是教学数值，不是具体患者。

</details>

### MIG-07-05｜体数据拼接的接缝问题

**题型**：方法/反例　**资源级别**：L0　**材料**：[R17](https://www.nature.com/articles/s41598-023-34341-2)

大体积用patch生成并拼接。设计overlap=0与overlap>0两个情境，说明为什么即使局部patch都合理也可能在接缝产生非连续形态。

**交付**：拼接示意与局部检查标准。

<details><summary>一级提示（可选，先自行作答）</summary>

不要求实现3D扩散。

</details>

### MIG-07-06｜三维生成中的临床结构评价

**题型**：医学/材料　**资源级别**：L0　**材料**：[R17](https://www.nature.com/articles/s41598-023-34341-2)、[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)

基于医学3D扩散原文的读者评价维度，设计影像整体真实感、解剖正确性、切片间一致性三栏评分表。为什么医生评分和数值像素指标仍可能不一致？

**交付**：评分表及不可替代的评价维度。

<details><summary>一级提示（可选，先自行作答）</summary>

非临床用途不需要真正组织医生打分。

</details>

### MIG-07-07｜轻量3D数据可教什么

**题型**：材料/数据　**资源级别**：L0　**材料**：[R19](https://medmnist.com/)、[R20](https://medicaldecathlon.com/dataaws/)

比较MedMNIST3D的28³教学体数据与MSD真实3D结构数据，讨论分别能训练哪些算法概念、不能证明哪些临床精细结构性质。

**交付**：适用与不可外推表。

<details><summary>一级提示（可选，先自行作答）</summary>

官方MedMNIST也明确非临床用途。

</details>

### MIG-07-08｜slice leakage审查

**题型**：实验/规范　**资源级别**：L0　**材料**：[R19](https://medmnist.com/)、[R17](https://www.nature.com/articles/s41598-023-34341-2)

某患者有100张切片，随机把80张用于训练、20张用于测试，另一个方案按患者划分。比较两者的信息泄漏风险与报告要求，解释为何样本数不能只报切片数。

**交付**：患者/体积/切片三层评价单位表。

<details><summary>一级提示（可选，先自行作答）</summary>

不假定现有数据具备可靠患者ID。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

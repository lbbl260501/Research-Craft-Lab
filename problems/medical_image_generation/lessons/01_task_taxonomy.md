---
id: MIG-L01
title: "医学影像生成的任务谱系"
status: ready-for-study
difficulty: introductory
gpu: none
dataset: MSD-Task05-Prostate
updated: 2026-11-24
---

# 第 1 课｜医学影像生成的任务谱系

> **学习方式**：先读指定材料，再独立完成题目。今天不下载数据、不写代码、不训练模型，也不提出论文选题。
>
> **本课交付**：一张任务分类表 + 一张数据集适用性判断表 + 一个简短解释。

## 一、本课要弄清楚什么？

医学影像生成不是单一任务，也不等同于“用某种网络生成一张看起来真实的图像”。

至少要区分两个问题：

1. **模型家族**：用什么概率模型或神经网络学习生成过程？例如 VAE、GAN、Diffusion、Flow Matching。
2. **生成任务**：给定什么信息、要生成什么对象、输出必须满足什么约束？

同一种模型家族可以服务于完全不同的任务；同一种任务也可以由不同模型家族完成。

本课先学习第二个问题。暂时不要求掌握 VAE、GAN 或 Diffusion 的内部结构。

## 二、阅读材料

不需要通读整篇综述。按下面的范围阅读即可。

### 材料 A｜医学影像生成全景综述

**Gao et al., “Medical image generation using deep learning: a systematic review”, Applied Intelligence, 2026.**

- [出版社开放全文](https://link.springer.com/article/10.1007/s10489-026-07572-9)
- [PDF 下载入口](https://link.springer.com/article/10.1007/s10489-026-07572-9)

**只读以下部分：**

1. Abstract：了解综述的范围。
2. Section 1 — Introduction：了解医学影像生成为什么发展起来，以及医学影像与自然图像生成的差异。
3. Section 2.1 — Public Medical Image Datasets for Generative Tasks：浏览数据集如何按器官、模态和任务组织。

暂时跳过模型公式和各方法的详细实验。本文将 VAE、GAN、Diffusion 和混合方法作为主要生成框架，并单独讨论数据集与评价指标。

### 材料 B｜Creation 与 Translation 的区别

**Pang et al., “Generative Models for Medical Image Creation and Translation: A Scoping Review”, Sensors, 2026.**

- [开放全文](https://www.mdpi.com/1424-8220/26/3/862)
- DOI：[10.3390/s26030862](https://doi.org/10.3390/s26030862)

**只读 Abstract。**

特别留意两个概念：

- Creation：根据随机变量或其他条件，生成新的图像样本。
- Translation：将一种图像或模态映射到另一种，同时尽量保留语义与信息内容。

这只是今天的初步区分。后续还要讨论重建、增强、缺失模态补全等任务为什么不能简单归并。

### 材料 C｜统一实操数据

**MSD Task05 Prostate**

- [数据集说明与下载入口](../../../literature/datasets/MSD_TASK05_PROSTATE.md)
- [官方 Medical Segmentation Decathlon 数据页](https://medicaldecathlon.com/dataaws/)

这套数据包含同一病例的 T2 加权 MRI、ADC 图和前列腺区域分割标签。今天只理解它包含什么，不需要下载。

## 三、先建立六类任务的基本概念

设真实医学影像为 $x$，条件信息为 $c$，观测数据为 $y$。

### 1. 无条件生成（Unconditional Generation）

没有患者特定的输入影像或结构条件，直接从学习到的分布中生成新样本：

$$
x \sim p_\theta(x).
$$

例如：从训练集学习胸片分布，再生成新的合成胸片。

核心问题：样本是否合理、多样，是否记忆或复制训练数据？

### 2. 条件生成（Conditional Generation）

给定某种条件 $c$，生成满足条件的图像：

$$
x \sim p_\theta(x\mid c).
$$

条件可以是类别、文字、分割掩膜、空间布局或其他观测。

例如：给定前列腺区域掩膜，生成相应的 MRI 外观。

注意：**条件生成是一个较大的任务范畴**。掩膜控制生成、类别控制生成和部分跨模态转换都可能属于条件生成。

### 3. 跨模态转换（Cross-modal Translation）

输入一种模态，预测另一种模态：

$$
\widehat{x}^{B}=G_\theta(x^A).
$$

例如 MRI → CT、T2 MRI → ADC。

它通常要求输出与输入保持患者层面的解剖对应，同时呈现目标模态的成像特征。配对数据是否准确对齐，会直接影响监督信号。

### 4. 生成式重建（Generative Reconstruction）

从不完整或带噪的测量中恢复原始影像。

典型观测模型：

$$
y=\mathcal A(x)+\varepsilon.
$$

其中 $\mathcal A$ 是成像或采样过程，$\varepsilon$ 是观测误差。

例如：MRI 欠采样 k-space → 完整 MRI。

它与无条件生成的关键区别是：重建结果必须受到**实际观测数据**约束。图像看起来合理，并不能证明它恢复了原患者的真实结构。

### 5. 图像增强（Enhancement / Restoration）

从低质量、带噪或退化影像中恢复更适合目标用途的影像：

$$
\widehat{x}_{\mathrm{clean}}
=G_\theta(x_{\mathrm{degraded}}).
$$

例如低剂量 CT → 标准剂量 CT，低信噪比 MRI → 增强 MRI。

核心要求不只是变得平滑或清晰，还要避免抹掉病灶、改变定量信号或制造不存在的细节。

### 6. 缺失模态补全（Missing-modality Synthesis）

已有某些模态，但缺少另一种模态：

$$
\widehat{x}_{\mathrm{miss}}
\sim p_\theta
(x_{\mathrm{miss}}\mid x_{\mathrm{obs}}).
$$

例如已有 CT，但没有同一患者的 PET，模型尝试预测 PET。

它与跨模态转换在形式上可能相似，但研究目的更强调**缺失信息的估计**。预测出来的 PET 不是实际采集到的 PET；不确定性尤其重要。

> **注意：六类任务并非互斥的分类树。** 例如，掩膜条件生成既属于条件生成，也可以用于数据增强；MRI→CT 可以被视为条件生成的一种具体形式。数据增强则更多描述生成图像的下游用途，而不是独立的生成模型家族。

## 四、典型例题 MIG-L01-01｜给任务分类，而不是背模型名称

某研究团队提出六种医学影像生成需求：

1. 从随机噪声生成一张新的胸部 X 光片。
2. 输入一张 MRI，生成同一患者对应的 CT；训练资料中有配准后的成对影像。
3. 输入欠采样 MRI 的 k-space 数据，恢复完整 MRI。
4. 输入低剂量 CT，生成对应的标准剂量 CT。
5. 输入前列腺区域分割掩膜，生成具有相应解剖布局的 MRI。
6. 已有 CT，但缺少同一患者的 PET，尝试补全 PET。

请逐项填写：

| 情境 | 主要任务类型 | 输入 | 输出 | 训练时是否可能有同患者参考 | 最重要的约束 |
|---|---|---|---|---|---|
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |
| 5 |  |  |  |  |  |
| 6 |  |  |  |  |  |

**进一步思考：**

- 哪些任务主要依赖患者特定的输入？
- 哪些任务必须强调测量数据一致性？
- 哪些任务的输出可能是合理的合成样本，却不能当作患者真实采集结果？

## 五、典型例题 MIG-L01-02｜一套数据究竟能支持什么？

现在只考虑 MSD Task05 Prostate。判断以下任务是否可以用它构造练习，并解释理由。

| 选项 | 任务 | 能否支持？ |
|---|---|---|
| A | 无条件生成 T2 MRI |  |
| B | 根据前列腺区域掩膜生成 MRI |  |
| C | T2 → ADC 配对转换 |  |
| D | 从真实欠采样 k-space 重建 MRI |  |
| E | MRI → CT 转换 |  |
| F | 比较 2D、2.5D 和 3D 生成的空间连续性 |  |

判断时请遵守三个边界：

1. 数据集提供的是前列腺区域标签，**不是肿瘤病灶标签**。
2. 同一病例具有 T2 与 ADC 通道，但实际使用前仍需核查空间信息和对齐程度。
3. 数据集没有提供真实原始 k-space，也没有 CT 或 PET。

## 六、变式题 MIG-L01-03｜模型家族和任务类型能否一一对应？

请判断下列说法是否正确，并说明理由。

1. Diffusion 只能用于无条件生成。
2. GAN 可以用于跨模态转换。
3. Flow Matching 与医学影像重建是两个完全无关的概念。
4. 使用 Diffusion 生成了一张 MRI，就说明完成了 MRI 重建。
5. 同一种模型家族可以承担不同的医学影像生成任务。

不要只回答“对”或“错”，请至少选择两个说法进行解释。

## 七、本课提交与验收

今天只需完成三项：

- [ ] MIG-L01-01：六种任务分类。
- [ ] MIG-L01-02：MSD 数据集适用性判断。
- [ ] MIG-L01-03：模型家族与任务类型辨析。

**作答方式：** 在聊天中回复题号和答案即可，不需要编辑 GitHub 文件，也不需要下载数据。

本课评价关注：

| 能力 | 验收标准 |
|---|---|
| 任务辨析 | 能区分生成、转换、重建、增强与补全 |
| 输入输出分析 | 能明确任务实际依赖什么信息 |
| 数据意识 | 不把同患者配对、掩膜标签和原始测量混为一谈 |
| 约束意识 | 能说明不同任务需要保留什么信息 |

我会根据你的答案给出批改、完整解析和下一步补充资料。若出现资料不足，我会先查原始论文；只有确实需要而无法获取时，才请你补充指定材料。

## 参考资料与核读范围

1. Gao et al. (2026), *Medical image generation using deep learning: a systematic review*. 已指定阅读 Abstract、Introduction、§2.1；不是要求全文精读。
2. Pang et al. (2026), *Generative Models for Medical Image Creation and Translation: A Scoping Review*. 本课仅指定 Abstract。
3. MSD Task05 Prostate：本课只阅读数据卡，不下载。

**本课状态：** GitHub Markdown 学习页已建立；尚未收到学习者答案，未进行本课批改，也未执行任何模型或数据实验。

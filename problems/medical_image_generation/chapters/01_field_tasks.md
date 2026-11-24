---
id: "MIG-01"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第1专题 · 医学影像生成的任务谱系

**训练重点**：研究史、医学情境与基本任务。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R01**：[Medical image generation using deep learning: a systematic review（2026-11-19）](https://link.springer.com/article/10.1007/s10489-026-07572-9)——模型分家族、数据、指标、任务分类
- **R02**：[Generative Models for Medical Image Creation and Translation（2026）](https://www.mdpi.com/1424-8220/26/3/862)——区分生成、合成和跨模态转换
- **R17**：[Denoising diffusion probabilistic models for 3D medical image generation（Scientific Reports 2023）](https://www.nature.com/articles/s41598-023-34341-2)——医学3D样本、读者评价与代码
- **R19**：[MedMNIST / MedMNIST+（官方）](https://medmnist.com/)——18个2D/3D数据集与多分辨率、教学用
- **R22**：[SynthRAD2025 数据和挑战官网](https://synthrad2025.grand-challenge.org/data/)——MRI/CBCT→CT 配对数据及限制
- **R26**：[Quality Assessment and Model Training Impact of Synthetic Images（JMIR 2026）](https://ai.jmir.org/2026/1/e81472/)——结构、有效性、偏差与下游评估

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-01-01｜给任务分类，而不是背模型名称

**题型**：历史/材料　**资源级别**：L0　**材料**：[R01](https://link.springer.com/article/10.1007/s10489-026-07572-9)、[R02](https://www.mdpi.com/1424-8220/26/3/862)

给出无条件生成胸片、MRI生成CT、MRI欠采样重建、低剂量CT增强、肿瘤掩膜生成图像、PET缺失模态补全六种情境。按照输入、输出、是否有一一对应、是否需要保留原始结构四轴制表；解释为什么不能统称为“数据增强”。

**交付**：六行四轴任务分类表。

<details><summary>一级提示（可选，先自行作答）</summary>

提示：先定义生成、转换、重建的不同观测关系。

</details>

### MIG-01-02｜同一个医学影像任务的不同目标

**题型**：地理/材料　**资源级别**：L0　**材料**：[R01](https://link.springer.com/article/10.1007/s10489-026-07572-9)、[R02](https://www.mdpi.com/1424-8220/26/3/862)

MRI→sCT用于放疗剂量计算，MRI→CT也可以只为视觉检查。比较两者对HU尺度、骨组织形状、配准误差和输出不确定性的要求，给出不能用同一平均指标概括的例子。

**交付**：两类用途及验收量对照表。

<details><summary>一级提示（可选，先自行作答）</summary>

题目不是要求设计新算法。

</details>

### MIG-01-03｜为什么医学图像与自然图像不同

**题型**：医学/综合　**资源级别**：L0　**材料**：[R02](https://www.mdpi.com/1424-8220/26/3/862)、[R03](https://www.sciencedirect.com/science/article/pii/S2352914826001036)

比较胸片、MRI、CT、PET、超声的成像物理量、灰度含义、空间尺寸、噪声及常见伪影。指出至少三种不能直接照搬自然图像生成假设的情况。

**交付**：五模态对照表与三条反例。

<details><summary>一级提示（可选，先自行作答）</summary>

参考资料只提供分类，物理细节可另查各成像原理。

</details>

### MIG-01-04｜研究史排序与动机复原

**题型**：历史　**资源级别**：L0　**材料**：[R06](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)、[R07](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)、[R08](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)、[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R12](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html)、[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

不预看年份，将GAN、pix2pix、CycleGAN、DDPM、LDM、Flow Matching按正式发表时间排序。每个节点只回答一个问题：它的直接研究动机是什么？不要写“更先进”代替动机。

**交付**：六节点时间线与动机。

<details><summary>一级提示（可选，先自行作答）</summary>

以原始论文摘要/引言核对，不臆测作者心理。

</details>

### MIG-01-05｜生成和恢复是否为同一数学问题

**题型**：数理/概念　**资源级别**：L0　**材料**：[R02](https://www.mdpi.com/1424-8220/26/3/862)、[R14](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)

比较从噪声采样x~p(x)和从观测y估计p(x|y)：写出两者已知量、未知量、是否存在测量约束。举一个可生成“合理但不对应原患者”图像的反例。

**交付**：两个概率表达与一例。

<details><summary>一级提示（可选，先自行作答）</summary>

恢复患者观测时数据一致性不能省略。

</details>

### MIG-01-06｜公开数据集的来源和约束

**题型**：信息/数据　**资源级别**：L0　**材料**：[R19](https://medmnist.com/)、[R20](https://medicaldecathlon.com/dataaws/)、[R22](https://synthrad2025.grand-challenge.org/data/)、[R23](https://www.cancerimagingarchive.net/browse-collections/)

检索MedMNIST、MSD、SynthRAD2025、TCIA四类官网，分别记录图像维度、任务、是否有标签、下载方式、访问/许可限制。不要仅凭仓库star数判断资料质量。

**交付**：数据资源索引表（注明未下载）。

<details><summary>一级提示（可选，先自行作答）</summary>

注意MedMNIST官方只经Zenodo发布数据。

</details>

### MIG-01-07｜一张生成图怎样才叫有用

**题型**：评价/材料　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)、[R26](https://ai.jmir.org/2026/1/e81472/)

给出三种例子：视觉逼真但病灶缺失；局部细节正确但外观分数一般；分布接近真实却复制训练样本。讨论“质量”是否为单个标量。

**交付**：三反例与评价维度列表。

<details><summary>一级提示（可选，先自行作答）</summary>

禁止用一项FID替代所有目标。

</details>

### MIG-01-08｜低资源地图：哪些内容能不训练学习

**题型**：规划/数理　**资源级别**：L0　**材料**：[R19](https://medmnist.com/)、[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)、[R25](https://github.com/Project-MONAI/GenerativeModels)

将本卷全部专题分成纯阅读、纸笔推导、CPU/轻GPU、小模型训练、需完整3D资源五类，按学习收益和依赖知识排列前三项。给出为什么第一轮不应自动下载全部模型的理由。

**交付**：个人练习选择表；不需要选论文方向。

<details><summary>一级提示（可选，先自行作答）</summary>

资源判断是练习难度，不是科学价值排名。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

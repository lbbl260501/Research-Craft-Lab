# 医学影像生成模型：材料型分类题库

版本：2026-11-24 · **9个专题 / 72道题** · 状态：题目已编写、未经学习者作答、没有实际实验结果。

**这是一册题目，不是一份已经选好研究方向的论文计划。** 不限疾病、模态或生成模型家族；以资料、知识、例题、反例和低资源练习建立广泛的生成模型理解。主要问题不是“现在创新什么”，而是“模型是什么、在什么条件下适用、怎样计算、怎样比较、怎样验证”。

## 九专题目录

| 编号 | 章节 | 核心特点 | 题数 |
| --- | --- | --- | ---: |
| [01 · 医学影像生成的任务谱系](chapters/01_field_tasks.md) | 研究史、医学情境与基本任务 | 8 |
| [02 · VAE、GAN与概率生成](chapters/02_vae_gan.md) | ELBO、对抗训练、条件分布与模式覆盖 | 8 |
| [03 · Diffusion公式与采样](chapters/03_ddpm_ddim.md) | 噪声日程、训练目标、参数化与效率 | 8 |
| [04 · Score、SDE与Flow Matching](chapters/04_score_flow.md) | 连续时间观点和速度场建模 | 8 |
| [05 · 条件生成与跨模态转换](chapters/05_conditional_translation.md) | 配对、空间条件、文本和解剖信息守恒 | 8 |
| [06 · 成像物理与生成式反问题](chapters/06_reconstruction.md) | 正问题、可辨识性、数据一致性和概率先验 | 8 |
| [07 · 2D、2.5D与3D医学结构](chapters/07_volume_structure.md) | 体数据、空间分辨率、切片连续性和内存 | 8 |
| [08 · 影像生成评价与可信性](chapters/08_evaluation.md) | 客观指标、局部结构、泛化、数据泄漏 | 8 |
| [09 · 低资源生成模型工程技巧](chapters/09_low_resource.md) | 算力、显存、数据、训练策略与实践审查 | 8 |

合计 **72题**。分为研究史/材料、数学与物理、方法比较、反例推理、科学实验规范、工程与资源估算等。每题附明确材料与预计交付，一级提示折叠在题干之后。

## 先选题，不必顺序学

- **先建立领域地图**：第01专题；适合暂时不选择具体模态。
- **想推导核心数学**：02→03→04；可以纯纸笔进行。
- **熟悉医学任务**：05→06→07；先分析输入输出与限制。
- **想训练研究判断**：08；主要是材料、评价和反例。
- **想用极少资源尝试实现**：09→03第8题→07第3题；优先计算量小的例子。

## 资料与代码入口

- [全局资料地图（27条出处）](../../literature/notes/20261124_medgen_resource_atlas.md)
- [分级提示与示范解析](../../solutions/medical_image_generation/STARTER_HINTS.md)
- 真实数据可选 [MedMNIST](https://medmnist.com/)、[MSD](https://medicaldecathlon.com/dataaws/)、[fastMRI](https://github.com/facebookresearch/fastmri)、[SynthRAD2025](https://synthrad2025.grand-challenge.org/data/)；**没有必须先下载的指定数据集**。
- 轻量代码可看 [Diffusers教程](https://huggingface.co/docs/diffusers/training/unconditional_training)；[旧MONAI生成范例](https://github.com/Project-MONAI/GenerativeModels)已归档，仅作教学阅读。

## 资源级别

- **L0：无GPU**：论文阅读、数学、图表、数据协议与实验规范。
- **L1：CPU/少量GPU**：玩具模拟、小量数据绘图和代码单测；完成不以GPU型号为门槛。
- 正式训练、完整3D生成与多中心数据实验是后续自选实践，**本轮不排期、不承诺可单卡复现全部论文**。

## 编写与验证范围

2026年11月24日已核查各主要官网、官方论文页和部分摘要；未系统全文精读全部27条文献，未完成各题全部参考答案与数学审稿，未运行任何训练、评价或下载数据。**本版是可以开始自学的首稿，不是出版级验收完成稿。**

本阶段不建立 research track，不选择“低资源病灶生成”等单一主题，不建立新论文项目。完整学习后再根据擅长题型、兴趣和证据决定是否转向课题。

[返回总题库](../README.md)。

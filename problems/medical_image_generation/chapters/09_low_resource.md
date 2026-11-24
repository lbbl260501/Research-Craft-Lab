---
id: "MIG-09"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第9专题 · 低资源生成模型工程技巧

**训练重点**：算力、显存、数据、训练策略与实践审查。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R12**：[High-Resolution Image Synthesis with Latent Diffusion Models（CVPR 2022）](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html)——LDM、潜空间降维与条件
- **R16**：[LoRA: Low-Rank Adaptation（2021）](https://arxiv.org/abs/2106.09685)——低秩参数化、微调成本
- **R24**：[Diffusers: Unconditional image generation training](https://huggingface.co/docs/diffusers/training/unconditional_training)——轻量UNet训练与噪声调度
- **R25**：[MONAI GenerativeModels（归档于2025-02-07）](https://github.com/Project-MONAI/GenerativeModels)——2D/3D、VAE、DDPM、LDM、inpainting教学代码
- **R19**：[MedMNIST / MedMNIST+（官方）](https://medmnist.com/)——18个2D/3D数据集与多分辨率、教学用
- **R27**：[Diffusers: Train a diffusion model](https://huggingface.co/docs/diffusers/en/tutorials/basic_training)——无条件小模型代码入门

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-09-01｜像素与潜空间的成本

**题型**：数理　**资源级别**：L0　**材料**：[R12](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html)

512×512×1图像与64×64×4潜张量相比，原始元素比是多少？此比为什么不等于计算FLOPs比或训练显存比？

**交付**：元素计算和三种隐含成本。

<details><summary>一级提示（可选，先自行作答）</summary>

注意网络特征图和采样迭代。

</details>

### MIG-09-02｜LoRA的参数公式

**题型**：数理　**资源级别**：L0　**材料**：[R16](https://arxiv.org/abs/2106.09685)

若线性层W为1024×1024，用rank 8分解增量ΔW=BA，计算新增参数数与全量矩阵参数比；改变rank 16重算。

**交付**：清晰计算与低秩限制。

<details><summary>一级提示（可选，先自行作答）</summary>

先忽略偏置和优化器状态。

</details>

### MIG-09-03｜冻结和微调的区别

**题型**：方法/比较　**资源级别**：L0　**材料**：[R16](https://arxiv.org/abs/2106.09685)、[R18](https://papers.miccai.org/miccai-2025/0539-Paper4183.html)

同一模型设冻结全部主干、只训练LoRA和全量更新三种情况，列出参数梯度、优化器状态、过拟合与域适配风险；不要假定数据少就一定LoRA胜出。

**交付**：三路线矩阵。

<details><summary>一级提示（可选，先自行作答）</summary>

LDM还需要考虑编码器训练与否。

</details>

### MIG-09-04｜混合精度与数值稳定

**题型**：规范/计算　**资源级别**：L0　**材料**：[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)

一组梯度极小/极大时，讨论FP32、FP16、BF16的数值范围及训练风险；给出loss scale、检查NaN、保存全精度master weights等可能措施并标明适用条件。

**交付**：数值风险排查表。

<details><summary>一级提示（可选，先自行作答）</summary>

具体硬件支持需运行确认。

</details>

### MIG-09-05｜数据缓存和解码

**题型**：工程/材料　**资源级别**：L0　**材料**：[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)、[R25](https://github.com/Project-MONAI/GenerativeModels)

只训练小2D模型时，分析图像解码、数据变换、磁盘IO、GPU计算的潜在瓶颈，设计逐步定位方案。为什么GPU利用率低不必然说明需要更大模型？

**交付**：性能剖析流程。

<details><summary>一级提示（可选，先自行作答）</summary>

区分吞吐测量与猜测。

</details>

### MIG-09-06｜采样步数的计算预算

**题型**：数理　**资源级别**：L0　**材料**：[R10](https://arxiv.org/abs/2010.02502)、[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

假设每次模型推理20ms、分别使用10/25/50步、每步调用模型一次且忽略额外开销。求单张理论耗时，再说明真实计时为什么可能不同。

**交付**：简单耗时表与成本定义。

<details><summary>一级提示（可选，先自行作答）</summary>

这是指定教学假设，不是实测性能。

</details>

### MIG-09-07｜如何选择玩具数据和真实数据

**题型**：材料/规划　**资源级别**：L0　**材料**：[R19](https://medmnist.com/)、[R20](https://medicaldecathlon.com/dataaws/)、[R23](https://www.cancerimagingarchive.net/browse-collections/)

把28×28 MedMNIST、MedMNIST+ 128×128、MSD一个3D任务和TCIA一组真实扫描分别用于不同练习。按知识目标、数据大小、复现性、临床保真限制进行评价，不能只按下载大小选。

**交付**：四资源学习用途表。

<details><summary>一级提示（可选，先自行作答）</summary>

选择练习材料≠锁定研究方向。

</details>

### MIG-09-08｜代码复现状态审计

**题型**：工程/规范　**资源级别**：L0　**材料**：[R21](https://github.com/facebookresearch/fastmri)、[R25](https://github.com/Project-MONAI/GenerativeModels)、[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)

对已归档的MONAI GenerativeModels和fastMRI及维护中的Diffusers，设计环境可用性审核：最后更新、许可证、依赖、权重、随机种子、运行日志、最小测试。说明README示例可用不等于全实验复现。

**交付**：最小复现审核清单。

<details><summary>一级提示（可选，先自行作答）</summary>

本题不要求真的下载训练。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

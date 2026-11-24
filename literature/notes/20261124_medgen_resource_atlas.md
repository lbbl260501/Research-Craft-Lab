# 医学影像生成模型：宽覆盖资料地图

版本：2026-11-24；状态：**资料入口与网页摘要/部分正文核查**，不是原论文全文精读库。

本资料地图服务于[医学影像生成题库](../../problems/medical_image_generation/README.md)。**先广泛学习，不预定病种、论文切口、方法创新或投稿目标。** 主要覆盖模型、任务、数据、评价、计算技巧五类对象。研究项目只在用户学完、真正选择后再建立。

## 单一默认真实影像数据

第一阶段统一练习采用[MSD Task05 Prostate](../datasets/MSD_TASK05_PROSTATE.md)（约240MB，T2+ADC双通道、32例带结构标签训练、16例测试影像）。九专题的大部分**需要真实影像**的习题共享它，其他数据集仅作特定任务的材料阅读选项；不预定一条论文课题。详细练习见[跨题组映射](../../problems/medical_image_generation/DATASET_PRACTICUM.md)。

已知无法由其真实数据支持的CT/PET、真实k-space与肿瘤病灶命题，不虚构可得真值。阅读级别只能到摘要时，按[证据补全协议](../../docs/EVIDENCE_PROTOCOL.md#当资料只能读取到摘要或局部时)自行优先找合法全文，再请求用户最小必要材料；[当前材料补全清单](../MATERIAL_REQUESTS.md)暂无立即要求。

## 资料清单（稳定编号）

| ID | 类别 | 题目与官方/原始入口 | 适合回答什么问题 |
| --- | --- | --- | --- |
| R01 | 2026全领域综述 | [Medical image generation using deep learning: a systematic review（2026-11-19）](https://link.springer.com/article/10.1007/s10489-026-07572-9) | 模型分家族、数据、指标、任务分类 |
| R02 | 生成与模态转换综述 | [Generative Models for Medical Image Creation and Translation（2026）](https://www.mdpi.com/1424-8220/26/3/862) | 区分生成、合成和跨模态转换 |
| R03 | 3D专门综述 | [3D diffusion models for medical imaging（2026）](https://www.sciencedirect.com/science/article/pii/S2352914826001036) | 体数据资源与任务 |
| R04 | 评价方法综述 | [Evaluation metrics for synthetic medical imaging（2026）](https://www.sciencedirect.com/science/article/pii/S0720048X26004729) | 真实性、保真、分布、临床价值 |
| R05 | VAE奠基 | [Auto-Encoding Variational Bayes（2013/2014）](https://arxiv.org/abs/1312.6114) | ELBO、重参数化 |
| R06 | GAN奠基 | [Generative Adversarial Nets（NeurIPS 2014）](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html) | 极小极大对抗 |
| R07 | 条件转换 | [pix2pix, Image-to-Image Translation with Conditional Adversarial Networks（CVPR 2017）](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html) | 成对翻译与条件判别 |
| R08 | 非配对转换 | [CycleGAN, Unpaired Image-To-Image Translation（ICCV 2017）](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html) | 循环一致与非配对辨识 |
| R09 | 扩散奠基 | [Denoising Diffusion Probabilistic Models（NeurIPS 2020）](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html) | DDPM前向/反向过程 |
| R10 | 高效采样 | [Denoising Diffusion Implicit Models（ICLR 2021）](https://arxiv.org/abs/2010.02502) | DDIM非马尔可夫采样、步数 |
| R11 | Score/SDE | [Score-Based Generative Modeling through SDEs（ICLR 2021）](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/) | score、反向SDE与概率流ODE |
| R12 | 潜空间扩散 | [High-Resolution Image Synthesis with Latent Diffusion Models（CVPR 2022）](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html) | LDM、潜空间降维与条件 |
| R13 | Flow Matching | [Flow Matching for Generative Modeling（ICLR 2023）](https://openreview.net/forum?id=PqvMRDCJT9t) | 条件概率路径与向量场 |
| R14 | 扩散与反问题 | [Diffusion Posterior Sampling for General Noisy Inverse Problems（ICLR 2023）](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/) | 观测一致、噪声、生成先验 |
| R15 | 空间可控生成 | [Adding Conditional Control to Text-to-Image Diffusion Models（ICCV 2023）](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html) | ControlNet与空间条件 |
| R16 | 参数高效微调 | [LoRA: Low-Rank Adaptation（2021）](https://arxiv.org/abs/2106.09685) | 低秩参数化、微调成本 |
| R17 | 医学3D案例 | [Denoising diffusion probabilistic models for 3D medical image generation（Scientific Reports 2023）](https://www.nature.com/articles/s41598-023-34341-2) | 医学3D样本、读者评价与代码 |
| R18 | 医学少样本案例 | [MedDiff-FT（MICCAI 2025）](https://papers.miccai.org/miccai-2025/0539-Paper4183.html) | 医学条件生成和少数据适配 |
| R19 | 轻量数据 | [MedMNIST / MedMNIST+（官方）](https://medmnist.com/) | 18个2D/3D数据集与多分辨率、教学用 |
| R20 | 分割与结构数据 | [Medical Segmentation Decathlon（官方）](https://medicaldecathlon.com/dataaws/) | 体数据、医学结构标签 |
| R21 | MRI采集及重建数据 | [fastMRI official code/data entry（已归档）](https://github.com/facebookresearch/fastmri) | 原始k空间、欠采样与重建 |
| R22 | 多模态合成CT数据 | [SynthRAD2025 数据和挑战官网](https://synthrad2025.grand-challenge.org/data/) | MRI/CBCT→CT 配对数据及限制 |
| R23 | 医学影像集合 | [TCIA Browse Collections](https://www.cancerimagingarchive.net/browse-collections/) | 影像模态、病种、访问权限查询 |
| R24 | 现代教程 | [Diffusers: Unconditional image generation training](https://huggingface.co/docs/diffusers/training/unconditional_training) | 轻量UNet训练与噪声调度 |
| R25 | 医学生成代码范例 | [MONAI GenerativeModels（归档于2025-02-07）](https://github.com/Project-MONAI/GenerativeModels) | 2D/3D、VAE、DDPM、LDM、inpainting教学代码 |
| R26 | 合成数据效用综述 | [Quality Assessment and Model Training Impact of Synthetic Images（JMIR 2026）](https://ai.jmir.org/2026/1/e81472/) | 结构、有效性、偏差与下游评估 |
| R27 | Diffusers基本教程 | [Diffusers: Train a diffusion model](https://huggingface.co/docs/diffusers/en/tutorials/basic_training) | 无条件小模型代码入门 |

## 实际核读级别与边界

- **R01**：网页正文及摘要可读；非逐篇参考文献核查。
- **R02**：摘要、目录与分类说明。
- **R03**：摘要。
- **R04**：摘要及高层结论。
- **R05**：摘要。
- **R06**：官方摘要。
- **R07**：官方摘要。
- **R08**：官方摘要。
- **R09**：官方摘要。
- **R10**：摘要。
- **R11**：官方摘要。
- **R12**：官方摘要。
- **R13**：正式论文摘要。
- **R14**：论文摘要。
- **R15**：官方摘要。
- **R16**：摘要。
- **R17**：正文数据/代码可用性。
- **R18**：官方论文页摘要。
- **R19**：官方说明。
- **R20**：官方目录。
- **R21**：README；GitHub自2025年起归档。
- **R22**：数据说明；部分中心有特殊许可证。
- **R23**：官方索引；数据逐集合核实。
- **R24**：官方动态文档；实现需锁版本。
- **R25**：GitHub README；只作历史教学样例。
- **R26**：摘要/结果综述。
- **R27**：官方教程。

## 资料使用优先级（按题检索而非强制通读）

- **全景与近期**：R01、R02、R03、R04、R26。2026年文献覆盖范围、发表时间和研究证据不同；综述用于建立分类，具体方法主张仍须阅读原始论文。
- **经典模型与方法**：R05–R16。按题目需要访问相关节，不必依日期全部精读。
- **医学案例**：R17、R18。用于考查从通用理论到医学成像的变化条件，不限定后续项目选择。
- **数据与工程**：R19–R25、R27。MedMNIST的28像素版本是**教学缩略数据**，不能用于评估临床级别微小结构保真。fastMRI/MONAI GenerativeModels 已只读归档；使用其代码时须检查环境依赖、仓库版本和许可证。
- **数据访问边界**：SynthRAD2025 的中心D有限授权，验证/测试集真值并非全部公开；TCIA按具体collection确定访问要求和数据许可。不要默认无门槛下载所有医学数据，更不能把患者数据提交Git。

## 第一轮学习的四种证据状态

1. **确定答案的纸笔题**：可用已知数学定义和公式给出可核对答案。
2. **材料辨析题**：必须注明正文哪一节或网页哪个表支持结论；不以综述替代原始研究的证据。
3. **代码/数据操作题**：只有实际运行才写输出、时间、显存、数值；未执行就明确标注计划。
4. **开放讨论题**：可有多个合理答案，但必须区分有资料支持、理论推断与个人假设。

## 低资源不是收缩研究视野

纸笔、阅读、绘图与CPU脚本不受单卡限制；训练任务优先toy 1D/2D、低分辨率轻量子集、冻结模型与少量推理。3D、大模型医学生成和多模态挑战**都进入题库**，但可以只做结构审查/内存估算，不要求立即运行。正式计算阶段单独设资源预算。

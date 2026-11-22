# 第二轮来源与实际核读范围

核验日期：2026-11-22（Asia/Shanghai）。本表服务于 [12 项候选问题](README.md)，不构成穷尽查新。文献事实与本项目提出的假设分别书写。未运行下列代码，未下载权重或完整数据，未验证单张 4090 的实际资源占用。正式出处与预印本身份按本次核得的页面记录。

部分 CVF 页面直接访问返回 403；该情况使用会议官方搜索结果及作者原始论文/项目页交叉核验，没有把第三方摘要当作原文。

## S01

**Zanwei Zhou 等：EndoDAV: Depth Any Video in Endoscopy with Spatiotemporal Accuracy，MICCAI 2025。**

- 来源：[官方页面](https://papers.miccai.org/miccai-2025/0288-Paper1355.html)、[论文](https://papers.miccai.org/miccai-2025/paper/1355_paper.pdf)。
- 核读：官方摘要；本轮几何研究核查方法与评价中的投影约束、片段对齐和整序列尺度对齐，衔接第一轮已记录的论文卡。
- 支持：视频一致性和片段对齐已被研究。不能据此断言它会抹掉真实形变；这恰是 SV-01 待测试的假设。

## S02

**Hao Li 等：EndoStreamDepth: Temporally Consistent Monocular Depth Estimation for Endoscopic Video Streams，MIDL 2026，PMLR 315。**

- 来源：[正式论文集](https://proceedings.mlr.press/v315/li26f.html)。
- 核读：摘要与正式书目信息。
- 支持：逐帧处理和时间模块已经存在，不能把“在线视频深度”本身作为新贡献。其论文评估的结肠镜场景与本轮组织操作场景需分别核查。

## S03

**Gerardo Loza、Mattia Magro 等：DRENDS: A Dataset for Depth in Robotic Endoscopy with Dynamic Scenarios。**

- 来源：[作者项目页](https://l0za007.github.io/DRENDS/)、[数据 DOI](https://doi.org/10.5281/zenodo.17598453)。项目页列出 2025 年 v1.0 数据记录。
- 核读：项目摘要、采集对象、数据入口与引用记录；未核读完整下载包。期刊页面直接访问受限，未冒称期刊全文已读。
- 支持：动态体模与离体猪组织双目视频、逐帧点云及标定数据，为动态几何验证提供入口。
- 待核：选中序列的参考传感器同步、滤波、遮挡有效区和实际文件可得性。参考点云不能被视作无误差的生物学真值。

## S04

**Shangjie Xue 等：Uncertainty-driven 3D Gaussian Splatting Active Mapping via Anisotropic Visibility Field（GAVIS），2026。**

- 来源：[原始论文摘要](https://arxiv.org/abs/2605.30342)。作者记录标注 Accepted to CVPR 2026。
- 核读：摘要、版本与会议归属；未完整审计方法或代码。
- 支持：以训练视角可见性构造不确定性，并进行信息增益驱动的主动建图。SV-02 借鉴观测支持程度，不把该构造登记为原创。

## S05

**Tianyi Song 等：Diff2DGS: Reliable Reconstruction of Occluded Surgical Scenes via 2D Gaussian Splatting，2026，arXiv v2。**

- 来源：[原始 HTML](https://arxiv.org/html/2602.18314v2)。
- 核读：摘要、遮挡与评价问题、实验 §III-A/III-D 及参考深度来源。
- 支持：组织补全、动态重建和图像质量与几何精度的差别均已有直接研究。EndoNeRF/StereoMIS 的相关深度评价使用 RAFT 派生参考；不能把它直接称为独立几何真值。

## S06

**Tianyi Song 等：Track2Map: Online Deformable SLAM with Motion-Aware Pose Optimization in Robotic Surgery，MICCAI 2026。**

- 来源：[官方页面](https://papers.miccai.org/miccai-2026/1083-Paper2834.html)。
- 核读：官方摘要及任务说明；更细的第一轮阅读记录见 round01。
- 支持：联合相机轨迹与可变形场景、轨迹锚定、识别静相机时期来减少运动误归因已经是已有工作。

## S07

**Ruofeng Wei 等：Enhanced Scale-aware Depth Estimation for Monocular Endoscopic Scenes with Geometric Modeling，MICCAI 2024。**

- 来源：[正式论文 PDF](https://papers.miccai.org/miccai-2024/paper/1856_paper.pdf)。
- 核读：摘要、引言与几何建模入口。
- 支持：工具边界和尖端几何用于恢复尺度；原文已指出依赖真值逐帧中位数重缩放的实际限制。SV-03 研究有限观测的时间分配，不能再声称首次解决尺度恢复。

## S08

**Britton Jordan、Jordan Thompson 等：ProbeMDE: Uncertainty-Guided Active Proprioception for Monocular Depth Estimation in Surgical Robotics，2026。**

- 来源：[作者项目页](https://brittonjordan.github.io/probe_mde/)。
- 核读：摘要、主动探测机制、实验对象和模型输入说明。
- 支持：稀疏接触深度、预测不确定性与代价敏感主动感知已有手术机器人研究。作者含实体体模实验；本项目只借信息获取思想，不声称复现其实体验证。

## S09

**Beilei Cui、Mobarakol Islam 等：EndoDAC: Efficient Adapting Foundation Model for Self-Supervised Depth Estimation from Any Endoscopic Camera，MICCAI 2024。**

- 来源：[正式论文 PDF](https://papers.miccai.org/miccai-2024/paper/0225_paper.pdf)。
- 核读：摘要与相机内参学习说明，衔接第一轮方法卡。
- 支持：适配深度基础模型并通过位姿编码器估计内参。训练期联合学习不等于推理期持续在线自校准。

## S10

**Annika Hagemann、Moritz Knorr、Christoph Stiller：Deep Geometry-Aware Camera Self-Calibration from Video（DroidCalib），ICCV 2023。**

- 来源：[作者仓库](https://github.com/boschresearch/DroidCalib)。
- 核读：README 的方法来源、内参优化开关、可观测性提示与资源说明。
- 支持：直接派生于 DROID-SLAM，扩展自校准束调整；不同相机运动可影响内参可观测性。一般自校准与冻结参数不是新思想。
- 边界：仓库已归档；资源数字属于作者说明，不能代替本地运行。

## S11

**Xinyu Yang 等：Live Interactive Training for Video Segmentation（LIT），CVPR 2026。**

- 来源：[原始 HTML v1](https://arxiv.org/html/2603.26929v1)、[作者项目页](https://youngxinyu1802.github.io/projects/LIT/)。
- 核读：摘要、方法框架、附录 B 中 predicted IoU 的触发/验收试验、附录 C 局限。
- 支持：在线 LoRA 从人工纠正中学习已经存在；文中明确讨论用户监看与质量估计的局限。它提供 SV-05/06 的动机和强对照，不证明本项目候选具有创新性。

## S12

**Zhaoyuan Yin 等：Learning To Recommend Frame for Interactive Video Object Segmentation in the Wild，CVPR 2021。**

- 来源：[会议官方页面](https://openaccess.thecvf.com/content/CVPR2021/html/Yin_Learning_To_Recommend_Frame_for_Interactive_Video_Object_Segmentation_in_CVPR_2021_paper.html)。
- 核读：官方检索返回的摘要与书目信息；直接页面访问 403。
- 支持：推荐最有价值而非单纯最差的标注帧，且避免测试期用真值选择，是既有工作。SV-05 不能把“主动选择纠正帧”当成新发现。

## S13

**Valay Bundele、Mehran Hosseinzadeh、Hendrik P. A. Lensch：ReMeDI: Refined Memory for Disambiguation of Identities with SAM3 in Surgical Segmentation，MICCAI 2026。**

- 来源：[官方页面](https://papers.miccai.org/miccai-2026/0876-Paper5016.html)。
- 核读：摘要、三个方法组件与正式出处。
- 支持：遮挡前记忆、记忆筛选、容量扩展和带时间投票的身份重识别已被研究。普通记忆增强与重识别不构成本轮的新意。

## S14

**Haofeng Liu 等：SurgSLOT: Segment Anything in Surgical Videos via Semantic Long-term Tracking。**

- 来源：[作者仓库](https://github.com/jinlab-imvr/SurgSLOT)。
- 核读：README、SAM2/SAM3 版本、语义身份锚点、长期记忆与 iSurg 任务说明。未据此推断尚未核验的正式会场。
- 支持：长期身份恢复和相似对象干扰已有直接近邻；iSurg 可作数据入口。
- 待核：各源数据的访问条件、标注频率与实例身份定义。masklet 不自动等于真实物理器械的身份真值。

## S15

**Ran El-Yaniv、Yair Wiener：On the Foundations of Noise-free Selective Classification，JMLR 2010。**

- 来源：[正式论文页](https://jmlr.org/papers/v11/el-yaniv10a.html)。
- 核读：摘要及风险—覆盖率定义。
- 支持：以减少覆盖换取更低预测风险是成熟的选择性预测问题。本文也不是拒绝判别思想的最早起源；本轮不据此宣称起源优先权。

## S16

**Pavel Tokmakov、Jie Li、Adrien Gaidon：Breaking the “Object” in Video Object Segmentation（VOST），CVPR 2023。**

- 来源：[作者数据页](https://www.vostdataset.org/)。
- 核读：数据定义、变换类型、标注频率及论文出处。
- 支持：破碎、撕裂与重塑下的对象分割早已存在。SV-08 的候选差别在目标继承意图的消歧，不能把切割或拓扑变化本身说成空白。

## S17

**Jongmin Shin 等：SurgCheck: Do Vision-Language Models Really Look at Images in Surgical VQA?，2026，arXiv v2。**

- 来源：[原始摘要与版本](https://arxiv.org/abs/2605.01911)。
- 核读：配对问题设计、指代消歧与语言捷径的摘要说明；未通读所有模型实验。
- 支持：手术 VQA 的语言捷径已有直接诊断。SV-09 的阶段统计先验不是同一输入因素；不能把 VQA 与三元组识别实验混写。

## S18

**Zuxing Deng 等：SurgZSD: Zero-Shot Surgical Action Triplet Detection via Attribute Composition and Clinical Feasibility Inference，MICCAI 2026。**

- 来源：[官方页面](https://papers.miccai.org/miccai-2026/1019-Paper3187.html)。
- 核读：摘要中的属性组合、临床可行性矩阵及联合推断说明。
- 支持：视觉分数与医学可行性先验融合已有研究。可行性约束与“某阶段通常出现什么”的频率先验不同；SV-09 只先研究后者。

## S19

**Yulei Niu 等：Counterfactual VQA: A Cause-Effect Look at Language Bias，CVPR 2021。**

- 来源：[会议官方页面](https://openaccess.thecvf.com/content/CVPR2021/html/Niu_Counterfactual_VQA_A_Cause-Effect_Look_at_Language_Bias_CVPR_2021_paper.html)。
- 核读：官方检索返回的摘要与原文引言片段。
- 支持：分离语言影响和视觉条件影响的因果诊断思路已有来源。对三元组阶段先验的应用属于思想迁移，不能宣称是原论文的直接技术延伸。

## S20

**Saurav Sharma、Didier Mutter、Nicolas Padoy：fine-CLIP: Enhancing Zero-Shot Fine-Grained Surgical Action Recognition with Vision-Language Models，2025，arXiv v1。**

- 来源：[原始摘要](https://arxiv.org/abs/2503.19670)。
- 核读：对象中心特征、三元组层级与未见组合评估的摘要说明。
- 支持：局部对象证据与层级语义已有手术识别研究。不能把加入裁剪、层级或组合泛化本身当作创新。

## S21

**Rongchang Li 等：C2C: Component-to-Composition Learning for Zero-Shot Compositional Action Recognition，ECCV 2024。**

- 来源：[正式论文 PDF](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/05552.pdf)。
- 核读：摘要、引言中的动词/对象分解与组件一致性。
- 支持：不同语义组件有不同动态/静态信息需求的思路有明确近邻；其通用视频结果不直接证明手术三元组具有同样规律。

## S22

**CAMMA：CholecT50 官方数据说明；Chinedu I. Nwoye 等，Rendezvous，Medical Image Analysis 2022。**

- 来源：[官方仓库](https://github.com/CAMMA-public/cholect50)。
- 核读：数据定义、1 fps 抽帧、三元组与阶段标签、五段视频的框标注、划分和跨数据集重叠提示。
- 支持：SV-09/10/11 有公开数据入口；1 fps 标注不能证明高频动作动态，只有部分视频具有空间框标签。Cholec80/CholecT50/Endoscapes 的手术重叠需要按官方提示排查。

## S23

**Akanksha Saran 等：Streaming Active Learning with Deep Neural Networks（VeSSAL），ICML 2023。**

- 来源：[正式论文集](https://proceedings.mlr.press/v202/saran23a.html)。
- 核读：摘要与书目。
- 支持：在流式条件下结合不确定性和多样性选择查询已有成熟实现。SV-11 不把普通流式主动学习或不确定性选样视为原创。

## S24

**Gregor Just 等：Stream-based active learning for surgical AI，IJCARS 2026。**

- 来源：[正式论文](https://link.springer.com/article/10.1007/s11548-026-03718-9)。
- 核读：摘要及其对 VeSSAL 的继承说明。
- 支持：流式主动学习已有直接手术领域工作。该论文与 VeSSAL 的关系是明确继承，不是仅因相互引用作出的推断。

## S25

**Nisarg A. Shah 等：StepAL: Step-aware Active Learning for Cataract Surgical Videos，2025。**

- 来源：[原始摘要](https://arxiv.org/abs/2507.22059)，作者记录标注 Accepted to MICCAI 2025。
- 核读：摘要中的整段视频上下文及选样单位动机。
- 支持：标注者查看上下文有共同成本；减少单帧标签数不自动等于节省专家时间。

## S26

**Jialun Pei 等：Benchmarking Endoscopic Surgical Image Restoration and Beyond（SurgClean），CVPR 2026。**

- 来源：[原始摘要 v3](https://arxiv.org/abs/2505.19161)、[作者仓库](https://github.com/PJLallen/Surgical-Image-Restoration)。
- 核读：摘要、任务范围和 README 的参考图像定义。
- 支持：去烟、去雾、去污及复原后的结构/语义评价已有基准。仓库明确相邻清晰帧为未对齐成对参考，不能当成同一时刻逐像素真值。
- 待核：许可及数据预处理范围；本轮仅保存入口，不转存或发布派生图像。

## S27

**Lorenzo Pettinari 等：End2Reg: Learning Task-Specific Segmentation for Markerless Registration in Spine Surgery，MICCAI 2026。**

- 来源：[官方页面](https://papers.miccai.org/miccai-2026/0345-Paper1921.html)。
- 核读：摘要与联合分割/配准目标；更细记录见第一轮。
- 支持：从终端任务反推中间视觉目标已有成功案例；本轮使用其问题构造方式，不把该专科扩大为项目唯一研究载体。

## S28

**Philipp Lindenberger、Paul-Edouard Sarlin、Marc Pollefeys：LightGlue: Local Feature Matching at Light Speed，ICCV 2023。**

- 来源：[原始摘要](https://arxiv.org/abs/2306.13643)、[会议官方页面](https://openaccess.thecvf.com/content/ICCV2023/html/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.html)。
- 核读：摘要及官方搜索返回的自适应深度/宽度说明，衔接第一轮已核读方法卡。
- 支持：随输入难度分配计算、早停与筛点已有实现。SV-10 只借“预算按信息需求分配”的思想，并不采用特征匹配方法解决动作识别。

## 当前证据状态

这些来源支持候选的研究背景、近邻和验证入口。它们没有证明本轮任何一个候选的预期现象已经成立，也没有证明本项目提出的方法比简单基线更好。下一轮应按选定候选补查最接近方法的全文、代码、数据与评价协议；文献筛查和实际复现分别记账。

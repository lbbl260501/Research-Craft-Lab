# Surgical Vision Idea Pool · Round 03

日期：2026-11-22  
定位：单张 RTX 4090（24 GB）、无实体机器人实验，以公开手术视频/影像数据、仿真、离线几何验证为主。  
目标：形成可以发展为一篇论文的候选问题，而不是建立一个庞大的“手术机器人视觉系统”。

> **重要说明**：以下是经过初步文献定位的研究构想，不是已证明的新颖性声明。每项必须继续追溯方法源头、最近邻和数据协议。已有技术可以正常借鉴；“已有相似模块”不是自动否决理由。真正的判断是：目标问题、假设、方法机制、实验条件和结论是否与最接近工作有实质差异。

## 0. 选题尺度与评估口径

一篇文章原则上只锁定：
- 一个明确任务和输出；
- 一类主要困难条件；
- 一个中心假设或方法机制；
- 一组能区分竞争解释的决定性实验；
- 一个公开数据主基准，最多增加一个外部验证集。

评分含义：
- **数据可行性**：现有公开数据能否支持核心结论，而不只是提供视频。
- **4090 适配**：冻结基础模型/轻量微调/离线几何计算是否可行。
- **论文潜力**：问题是否重要、机制是否能清晰表达、实验是否可闭环。
- 评分仅用于安排先导实验，不代表创新性或投稿级别。

## 1. 候选总览（24 项）

| ID | 研究空间 | 暂定论文切口 | 主要问题入口 | 公开数据/起点 | 4090 | 优先级 |
|---|---|---|---|---|---|---|
| SV03-01 | 深度与几何 | Stereo Depth at Occlusion Boundaries | 几何边界与遮挡假设 | DRENDS、StereoMIS | 高 | A |
| SV03-02 | 深度与几何 | When Photometric Consistency Lies | 光度监督的适用条件 | EndoDAV、EndoDAC | 高 | A |
| SV03-03 | 深度与几何 | Motion-Conditioned Depth Regularization | 目标冲突/时序约束 | DRENDS、StereoMIS | 高 | A |
| SV03-04 | 深度与几何 | Metric Scale from Sparse Geometric Events | 尺度可观测性 | 双目/标定序列 | 高 | B |
| SV03-05 | 重建与配准 | Task-Specific Reconstruction for Registration | 中间表示与终端任务错位 | BridgeSplat、StereoMIS | 中 | A |
| SV03-06 | 重建与配准 | Deformation-Aware CT-to-Video Correspondence | 观测域差异/部分重叠 | BridgeSplat、患者特异配准数据 | 中 | B |
| SV03-07 | 重建与配准 | When Does a Deformable Map Become Stale? | 地图有效期/状态更新 | StereoMIS、DRENDS | 中 | B |
| SV03-08 | 重建与配准 | Registration Quality from Residual Structure | 评价盲点/残差诊断 | 公开 2D/3D 配准基准 | 高 | A |
| SV03-09 | 动态场景与 SLAM | Camera Motion vs Tissue Motion under Weak Anchors | 可观测性/分解歧义 | StereoMIS、EndoNeRF | 中 | A |
| SV03-10 | 动态场景与 SLAM | Track-Guided Deformation Model Selection | 模型选择/计算预算 | StereoMIS、DRENDS | 中 | B |
| SV03-11 | 动态场景与 SLAM | Geometry-Preserving Dynamic Gaussian Pruning | 表示冗余与几何误差 | SurgicalGS、Endo4DGSLAM | 中-低 | B |
| SV03-12 | 跟踪与分割 | Tool Re-entry: Identity vs Shape Evidence | 任务拆分/身份歧义 | EndoVis 2017/2018、CholecT50 | 高 | B |
| SV03-13 | 跟踪与分割 | Topology-Aware Tracking after Tissue Separation | 拓扑变化/目标定义 | VOST、组织跟踪数据 | 高 | B |
| SV03-14 | 跟踪与分割 | Boundary-Conditioned Temporal Propagation | 边界质量与记忆传播 | CholecSeg8k、EndoVis | 高 | A |
| SV03-15 | 跟踪与分割 | Sparse Prompt Placement for Long-Horizon VOS | 交互监督设计 | EndoVis、CholecSeg8k | 高 | B |
| SV03-16 | 场景理解 | Anatomy-Conditioned Instrument Interaction | 场景关系建模 | ATLAS-120k、CholecT50 | 高 | A |
| SV03-17 | 场景理解 | Rare Surgical Action Composition | 组合泛化/长尾结构 | CholecT50、CholecTrack20 | 高 | B |
| SV03-18 | 场景理解 | Temporal Grounding of Tool-Tissue Events | 时间定位任务重构 | CholecT50、SurgSTU | 高 | B |
| SV03-19 | 场景理解 | Workflow Graphs under Procedural Variation | 结构化表示/原型学习 | CAT-SG、CholecT50 | 高 | B |
| SV03-20 | 基础模型与数据 | What Transfers: Appearance, Anatomy or Procedure? | 迁移机制拆分 | LEMON、ATLAS-120k | 中 | A |
| SV03-21 | 基础模型与数据 | Dataset Curation by Geometric Contradiction | 数据质量/自动筛选 | LEMON、SurgSTU | 高 | B |
| SV03-22 | 图像质量与几何 | Restoration That Preserves Correspondence | 下游目标与复原目标冲突 | SurgClean、EndoDAV | 高 | A |
| SV03-23 | 机器人视觉 | CAD-Conditioned Robot Pose under Partial Occlusion | 几何先验/部分观测 | 公开 dVRK 视频、合成 CAD | 中 | B |
| SV03-24 | 机器人视觉与控制 | Viewpoint Utility for Endoscope Repositioning | 任务效用/视野规划 | 视频回放+合成相机模型 | 中 | C |

---

# 2. 候选 Idea 详细卡

## A. 深度估计与几何约束

### SV03-01 · Stereo Depth at Occlusion Boundaries

**临时标题**：*Boundary Matters: Occlusion-Aware Stereo Geometry for Endoscopic Depth*

- **任务**：双目内窥镜稠密深度估计。
- **切口**：常规视差平滑/一致性约束在组织边缘、器械边缘和遮挡边界容易把前后景混在一起；这些边界恰恰是几何重建最敏感的区域。
- **问题入口**：经典立体匹配中的遮挡处理与边缘保持思想，迁移到内窥镜组织/器械边界；不是泛泛地“加边缘 loss”。
- **候选机制**：区分可匹配区域、遮挡区域和深度不连续区域；用左右视图可见性与局部几何一致性共同决定约束是否生效。
- **方法谱系**：传统 stereo occlusion reasoning → RAFT-Stereo/IGEV-Stereo 等迭代匹配 → 医学双目深度方法。需追查已有 endoscopic stereo 的遮挡处理。
- **数据**：DRENDS、StereoMIS；先检查是否有同步左右图像、深度真值和遮挡/边界可计算标签。
- **实验**：总体深度误差 + 边界带误差 + 遮挡边界误差；比较普通平滑、左右一致性、边界感知可见性。
- **4090**：冻结特征骨干，训练轻量 cost aggregation/refinement 可行。
- **风险**：若公开数据的深度真值在遮挡边界不可靠，主张无法成立；需先做真值质量分析。

### SV03-02 · When Photometric Consistency Lies

**临时标题**：*Beyond Brightness Constancy: Selective Photometric Supervision for Endoscopic Depth*

- **任务**：单目/双目自监督深度与位姿估计。
- **切口**：光度一致性将亮度变化解释为几何运动，但内窥镜照明随相机移动、镜面高光和局部饱和会破坏这一前提。
- **问题入口**：不是再做一个 illumination-aware enhancement 网络，而是研究哪些像素的 photometric residual 真正包含几何信息。
- **候选机制**：把反射/饱和、照明变化、遮挡与几何重投影误差分开建模；根据跨帧可解释性决定哪些残差参与几何优化。
- **方法谱系**：经典 brightness constancy/光流 → Monodepth2 式 auto-masking/min reprojection → EndoDAC、EndoDAV、MMIC-EndoDepth、MonoGID。
- **近邻提醒**：2026 年 MMIC-EndoDepth、MonoGID 已明确处理内窥镜照明问题；必须把差异定位到“几何监督有效性/残差可解释性”，不能再声称首次解决照明变化。
- **数据**：EndoDAV、DRENDS；可控合成高光/照明变化用于机制实验，真实序列用于外部验证。
- **决定性实验**：固定深度骨干和损失，只改变像素选择/残差解释；分层报告高光、低纹理、曝光变化。
- **4090**：高度适合。
- **风险**：可能被已有 illumination mask/uncertainty mask 覆盖；要做精确谱系检索。

### SV03-03 · Motion-Conditioned Depth Regularization

**临时标题**：*Do Not Smooth the Motion Away: Motion-Conditioned Temporal Constraints for Endoscopic Depth*

- **任务**：视频深度估计。
- **切口**：时间平滑有助于静态区域，但真实组织形变、器械接触和局部移动不能被同样平滑。
- **问题入口**：把时间一致性从“相邻帧预测相似”改为“在可解释运动条件下保持一致”。
- **候选机制**：区分相机诱导运动、组织运动和遮挡/新显露区域；对不同区域采用不同时间约束。
- **方法谱系**：视频深度/光流一致性 → EndoDAV 的时空深度 → EndoStreamDepth 等流式深度 → 动态场景流/运动分解。
- **数据**：DRENDS、StereoMIS；需有深度或点云参考，不能只用视频观感评价。
- **实验**：静态区稳定性、真实运动幅度保留、响应延迟、深度误差；与固定时间平滑强基线比较。
- **4090**：冻结深度模型、轻量 motion-conditioned gate 可行。
- **风险**：EndoDAV 和 2026 TMI 时空立体深度已是直接近邻；必须证明具体运动分解或测量目标有差异。

### SV03-04 · Metric Scale from Sparse Geometric Events

**临时标题**：*Anchoring Monocular Endoscopic Depth with Sparse Geometric Events*

- **任务**：单目内窥镜深度的尺度校准。
- **切口**：相对深度模型能恢复结构，却不一定具有稳定米制尺度；某些稀疏时刻可能存在可利用的已知几何事件（双目短时观测、已知器械尺寸、已知相机运动等）。
- **问题入口**：把“连续获得尺度”改成“稀疏尺度锚点如何约束长序列”。
- **候选方法**：稀疏尺度观测 + 滑窗尺度状态估计 / 因子图；研究锚点数量、间隔、噪声与尺度漂移关系。
- **方法谱系**：单目尺度不确定性 → SLAM scale initialization/loop closure → sparse depth anchoring。
- **数据**：有双目或相机位姿真值的 StereoMIS/DRENDS；必须确认模拟单目输入时保留的真值。
- **4090**：低计算量。
- **风险**：如果没有真实可观测的尺度锚点，问题只停留在模拟；与已有工具/接触深度尺度恢复工作需要比较。

## B. 重建、配准与导航

### SV03-05 · Task-Specific Reconstruction for Registration

**临时标题**：*Reconstruct for Alignment, Not Appearance: Task-Oriented Surgical Scene Representation*

- **任务**：术前模型与术中场景配准。
- **切口**：视觉重建通常优化图像重现/点云完整性，但导航最终需要稳定的解剖对应；高 PSNR/完整表面不必然带来低配准误差。
- **问题入口**：End2Reg 已展示 task-specific segmentation for registration；把相同思想扩展为“重建表示应服务于配准”。
- **候选机制**：在固定重建 backbone 下比较 appearance-driven 与 registration-driven 表示；用可辨识解剖区域/局部对应质量引导表示学习。
- **方法谱系**：NeRF/3DGS reconstruction → differentiable registration → End2Reg task-specific segmentation → BridgeSplat CT-coupled reconstruction。
- **数据**：BridgeSplat 公开资源、StereoMIS；真实术前 CT 对应是否可用需核验。
- **实验**：重建指标与配准指标并列；对比相同点数/预算下的 TRE 或配准误差。
- **4090**：中等；先做冻结重建和轻量任务头。
- **风险**：BridgeSplat 已做 CT 与非刚性 Gaussian 双向耦合；必须强调新任务设定/新评价，而非再做一个 CT-informed splat。

### SV03-06 · Deformation-Aware CT-to-Video Correspondence

**临时标题**：*From Visible Surface to Hidden Anatomy: Deformation-Aware Correspondence for CT-Guided Surgical Vision*

- **任务**：术前 CT 表面与术中视频重建之间的对应。
- **切口**：术中只看到部分表面，且表面形变；如何区分可直接观测的对应、不可见结构的推断与模型先验？
- **问题入口**：部分重叠 + patient-specific deformation + hidden anatomy inference。
- **候选机制**：分层表示可见表面证据、形变场和先验补全；显式标记“观测支持”与“先验推断”。
- **方法谱系**：非刚性点云配准 → patient-specific deformable registration (MICCAI 2025) → BridgeSplat (CT mesh + non-rigid Gaussians)。
- **数据**：BridgeSplat synthetic human liver + pig surgery；患者特异性注册论文公开合成/真实数据需核查。
- **4090**：中等偏高，建议先简化为点云/表面配准，不做端到端大场景。
- **风险**：与 BridgeSplat 直接重叠高；只有在可见性/不确定推断机制有明确差异时保留。

### SV03-07 · When Does a Deformable Map Become Stale?

**临时标题**：*Map Validity under Surgical Deformation: Event-Triggered Local Map Renewal*

- **任务**：动态手术场景的局部地图更新。
- **切口**：SLAM 地图通常随相机运动更新，但组织被牵拉、切割、压迫后，某些局部地图可能失去物理对应。
- **问题入口**：不是一般的动态重建，而是地图局部“有效期”和更新触发条件。
- **候选机制**：局部几何残差、点轨迹分歧、可见性和形变证据构成地图有效性判据；只更新受影响区域。
- **方法谱系**：动态 SLAM / deformation graph → Track2Map → Endo4DGSLAM；需查机器人 SLAM 中 event-triggered map update。
- **数据**：StereoMIS、DRENDS。
- **4090**：中等，局部地图而非全场景重建。
- **风险**：Track2Map、Endo4DGSLAM 已覆盖在线非刚性 SLAM/冗余减少；需要新定义的局部地图有效性任务和独立评价。

### SV03-08 · Registration Quality from Residual Structure

**临时标题**：*Beyond the Registration Score: Diagnosing Failure Modes from Spatial Residual Structure*

- **任务**：判断一次 2D/3D 或 3D/3D 配准结果是否可用。
- **切口**：同样的平均残差可能来自不同空间模式：局部聚集错误、整体偏移、某个解剖区域不匹配；单一数值难以区分。
- **问题入口**：评价盲点/质量保证。
- **候选方法**：把残差场、空间分布、局部雅可比敏感性和解剖覆盖转成可解释质量诊断；输出“可接受/需重配准/需人工检查”及原因。
- **方法谱系**：FRE/TRE 与 registration QA → uncertainty estimation → MICCAI 2026 Human-AI Collaboration for 2D/3D Registration Quality Assurance。
- **数据**：公开 2D/3D registration challenge、可控合成错配；需找到带独立 TRE 或成功/失败标签的数据。
- **4090**：高。
- **风险**：没有真实失败标签时容易变成合成指标研究；必须用独立目标误差验证。

## C. 动态场景、SLAM 与 3D 表示

### SV03-09 · Camera Motion vs Tissue Motion under Weak Anchors

**临时标题**：*Separating Camera and Tissue Motion When Static Anchors Are Scarce*

- **任务**：动态内窥镜场景中的相机位姿估计与组织运动分解。
- **切口**：相机运动和组织形变在图像运动中混合；静态锚点少、短暂或被遮挡时，二者容易互相解释。
- **问题入口**：可观测性与分解歧义。
- **候选方法**：用静态背景/器械/稳定解剖区域作软锚点，联合估计相机运动与局部形变；明确静态锚点不足时的不可辨识条件。
- **方法谱系**：visual odometry → dynamic SLAM/deformation graph → Track2Map (track-anchored deformation initialization)。
- **数据**：StereoMIS、EndoNeRF；需分层静态/动态区域。
- **4090**：中等。
- **风险**：Track2Map 已明确处理 camera/tissue motion disentanglement；只有新观测条件、可辨识性分析或不同任务有价值。

### SV03-10 · Track-Guided Deformation Model Selection

**临时标题**：*How Much Deformation Model Is Enough? Track-Guided Model Selection for Surgical Reconstruction*

- **任务**：选择局部刚性、低维形变、deformation graph 或更复杂动态表示。
- **切口**：复杂形变模型更灵活，但容易把噪声当形变；简单模型稳健但欠拟合。
- **问题入口**：模型复杂度选择。
- **候选方法**：利用点轨迹一致性、局部残差和预测稳定性选择形变模型阶数/局部自由度。
- **方法谱系**：deformation graph / ARAP / embedded deformation → dynamic NeRF/3DGS → Track2Map/Endo4DGSLAM。
- **数据**：StereoMIS、DRENDS、EndoNeRF。
- **4090**：中等。
- **风险**：若仅做模型切换规则，方法贡献可能偏弱；需要证明能减少重建误差或优化失败。

### SV03-11 · Geometry-Preserving Dynamic Gaussian Pruning

**临时标题**：*Prune Appearance Redundancy, Preserve Deformation Geometry*

- **任务**：动态手术 3DGS 的高效表示。
- **切口**：冗余 Gaussian 删除能降低计算，但外观贡献小的 Gaussian 可能承载细薄结构、运动边界或局部几何。
- **问题入口**：效率与几何保真目标冲突。
- **候选机制**：剪枝分数不仅考虑 opacity/贡献，还考虑局部形变梯度、表面曲率、跟踪支撑与下游配准敏感性。
- **方法谱系**：3DGS pruning/compact representation → SurgicalGS → Endo4DGSLAM multi-level deformable modeling and redundancy reduction。
- **数据**：SurgicalGS、EndoNeRF、StereoMIS。
- **4090**：中等偏低（单场景优化仍需资源控制）。
- **风险**：Endo4DGSLAM 2026 已直接强调 redundancy reduction；必须证明保留几何/形变的不同目标或更强评价。

## D. 跟踪、分割与交互

### SV03-12 · Tool Re-entry: Identity vs Shape Evidence

**临时标题**：*Re-identifying Surgical Instruments after Re-entry: Separating Shape from Instance Evidence*

- **任务**：器械离开视野后重新出现时的实例身份保持。
- **切口**：形状相似的器械可能重新出现；分割轮廓正确并不保证身份正确。
- **问题入口**：任务分解与证据来源。
- **候选机制**：将形状、局部外观、运动轨迹、场景关系分成不同身份证据；当证据不足时允许 abstain，而不是强制继承旧 ID。
- **方法谱系**：MOT re-identification → SAM2 memory → ReSurgSAM2/BRAIN。
- **数据**：EndoVis 2017/2018；需确认实例级 ID、长遮挡/离场重入标签。
- **4090**：高。
- **风险**：BRAIN 已直接处理器械突然消失与重现、轨迹重选和 memory pruning；若只换 re-ID 模块会重复。应寻找“身份不可辨识时何时拒绝/重新初始化”的明确协议。

### SV03-13 · Topology-Aware Tracking after Tissue Separation

**临时标题**：*What Is the Object after Cutting? Topology-Aware Surgical Tissue Tracking*

- **任务**：切割/分离导致拓扑变化后的组织目标跟踪。
- **切口**：一个初始组织区域分成多个片段后，传统单 ID 跟踪没有明确表达目标继承规则。
- **问题入口**：任务定义 + 拓扑变化。
- **候选机制**：跟踪状态由单一实例 ID 改为带 parent-child 关系的对象谱系；根据任务意图决定跟踪全部原组织、保留组织或分离标本。
- **方法谱系**：VOS → VOST / object permanence → topology-aware segmentation / lineage tracking。
- **数据**：VOST、组织操作视频；必须先找到有切割后对象身份标注的数据。
- **4090**：高。
- **风险**：标签和临床任务定义成本高；适合作为新任务/数据协议论文，不能仅在普通视频上合成切割后宣称临床有效。

### SV03-14 · Boundary-Conditioned Temporal Propagation

**临时标题**：*When Should Mask Propagation Stop at a Boundary?*

- **任务**：视频分割的跨帧传播。
- **切口**：分割错误常在目标边界、薄结构和器械接触区域传播；全局 memory confidence 无法反映局部边界是否可靠。
- **问题入口**：局部边界质量与全局记忆写入目标不一致。
- **候选机制**：分解区域内部、边界带和遮挡边界的记忆写入策略；根据边界不确定性和前后帧结构一致性控制传播。
- **方法谱系**：STM/XMem/SAM2 memory → ReSurgSAM2/BRAIN → boundary-aware segmentation。
- **数据**：CholecSeg8k、EndoVis。
- **4090**：高。
- **风险**：SAM2 surgical memory 方向拥挤；需要展示边界特定错误与普通 memory pruning 的差异。

### SV03-15 · Sparse Prompt Placement for Long-Horizon VOS

**临时标题**：*Where to Prompt? Sparse Interaction Placement for Long Surgical Videos*

- **任务**：给定有限人工提示，保持长视频目标分割。
- **切口**：提示位置的价值不仅由当前帧不确定性决定，还与后续场景变化、目标可见性和记忆更新有关。
- **问题入口**：主动学习 + 时序状态价值。
- **候选方法**：预测不同候选提示帧对未来传播误差的边际降低，比较固定间隔、uncertainty sampling、diversity sampling 与预测效用。
- **方法谱系**：active learning / value of information → interactive VOS → ReSurgSAM2/LIT。
- **数据**：EndoVis、CholecSeg8k；可模拟提示预算，但模拟反馈不能等同真实用户时间。
- **4090**：高。
- **风险**：主动提示/关键帧选择已有研究；需证明面向手术长视频的具体效用预测，而非换个采样分数。

## E. 场景理解与语义结构

### SV03-16 · Anatomy-Conditioned Instrument Interaction

**临时标题**：*Anatomy Changes the Meaning of Tool Motion: Anatomy-Conditioned Surgical Interaction Recognition*

- **任务**：识别器械—动作—解剖目标关系。
- **切口**：相同器械动作在不同解剖位置可能代表不同操作意图；只靠器械外观或动作类别不够。
- **问题入口**：关系建模/条件化表示。
- **候选方法**：构建 anatomy-tool-action 图；让动作表示显式条件化解剖上下文，并用反事实替换 anatomy node 测试模型是否真正使用上下文。
- **方法谱系**：surgical triplet recognition → scene graph → foundation anatomy recognition (ATLAS)。
- **数据**：CholecT50、CAT-SG、ATLAS-120k；标签粒度与跨数据集 ontology 需核对。
- **4090**：高，冻结视觉骨干。
- **风险**：ProtoFlow 已使用 dynamic scene graph，SurgZSD 已用 clinical feasibility；必须强调关系级视觉证据与解剖条件的具体差异。

### SV03-17 · Rare Surgical Action Composition

**临时标题**：*Compositional Generalization of Surgical Actions beyond Seen Triplets*

- **任务**：未见过的 instrument-verb-target 组合识别。
- **切口**：训练集有单个器械、动作和目标，但没有它们的新组合；模型是否能组合已知组件？
- **问题入口**：组合泛化，而非普通长尾分类。
- **候选方法**：属性/关系解耦，视觉局部证据与临床可行性约束分开建模；严格按组合划分 train/test。
- **方法谱系**：compositional zero-shot learning → action triplets → SurgZSD (MICCAI 2026)。
- **数据**：CholecT50、CholecTrack20；需构造无泄漏组合划分。
- **4090**：高，冻结 VLM/视觉 backbone。
- **风险**：SurgZSD 已直接做 zero-shot triplet detection；如果仅换 prompt/组合损失，不值得做。可考虑更严格的 compositional split、时间证据或校准，但需先证明其当前评测缺陷。

### SV03-18 · Temporal Grounding of Tool-Tissue Events

**临时标题**：*From Action Labels to Event Boundaries: Fine-Grained Temporal Grounding of Surgical Interactions*

- **任务**：定位一个具体器械—组织交互事件发生的起止时间。
- **切口**：整段动作分类无法回答动作何时真正开始、何时完成；phase/verb label 的时间粒度可能不够。
- **问题入口**：任务定义与评价粒度。
- **候选方法**：把 tool-tissue contact、motion onset、release 等事件作为层级时间片段；结合视频特征与关系变化定位边界。
- **方法谱系**：temporal action localization → surgical phase/action recognition → Surgical Video Temporal Grounding (MICCAI 2026)。
- **数据**：SurgSTU、CholecT50；需要核对事件边界标注是否真实存在，不能把自动生成 QA 当精确时序真值。
- **4090**：高。
- **风险**：MICCAI 2026 已有同名 Temporal Grounding 工作；需读全文确定是否已覆盖 tool-tissue event onset/offset，不能只凭标题立项。

### SV03-19 · Workflow Graphs under Procedural Variation

**临时标题**：*Separating Surgical Workflow Structure from Procedure-Specific Appearance*

- **任务**：跨术者/跨病例的流程理解。
- **切口**：同一手术阶段可能有不同视觉外观和局部操作顺序；单纯时序分类容易学习数据集偏好。
- **问题入口**：结构表示与外观捷径的分离。
- **候选方法**：动态 scene graph prototypes；对节点外观、关系结构和事件顺序分别扰动，测量流程预测依赖。
- **方法谱系**：HMM/temporal models → scene graph workflow → ProtoFlow (IJCARS 2026)。
- **数据**：CAT-SG、CholecT50；CAT-SG 更贴近 scene graph，跨数据集 ontology 映射需人工核查。
- **4090**：高。
- **风险**：ProtoFlow 已提出 prototype-based dynamic scene graph workflow；应从跨流程变化、结构不变性或反事实诊断入手。

## F. 基础模型、数据与视觉质量

### SV03-20 · What Transfers: Appearance, Anatomy or Procedure?

**临时标题**：*Disentangling Appearance, Anatomy and Procedure Knowledge in Surgical Foundation Model Transfer*

- **任务**：跨手术类型/数据集的表示迁移。
- **切口**：基础模型在新手术上性能下降时，不知道是外观域差异、解剖结构变化还是程序语义变化。
- **问题入口**：迁移机制拆分，而不是单纯再训练一个 foundation model。
- **候选方法**：冻结 LEMON/通用视觉编码器；分别控制外观风格、解剖标签和 procedure context；用线性探针、adapter 和条件屏蔽测量知识来源。
- **方法谱系**：domain adaptation / disentangled representation → surgical foundation models → LEMON (CVPR 2026)、ATLAS-120k (MICCAI 2026)。
- **数据**：LEMON、ATLAS-120k、Cholec80/CholecT50。
- **4090**：高（冻结编码器 + 小 adapter）。
- **风险**：需要避免把简单 ablation 写成新方法；最好形成新的迁移诊断协议和一个有必要性的适配机制。

### SV03-21 · Dataset Curation by Geometric Contradiction

**临时标题**：*Finding the Frames That Break Geometry: Geometry-Aware Surgical Video Curation*

- **任务**：从大规模手术视频中筛选对几何模型训练/验证最有价值的片段。
- **切口**：传统数据筛选按模糊度、场景多样性或语义类别；几何模型失败往往来自视差不足、反射、遮挡、运动模糊或结构退化。
- **问题入口**：数据选择目标重新定义。
- **候选方法**：以多模型几何分歧、重投影残差、深度不确定性和观测退化构建片段价值分数；评估在固定标注预算下是否更快发现模型失败。
- **方法谱系**：active dataset curation / coreset selection → geometry degeneracy detection → LEMON (大规模手术视频)。
- **数据**：LEMON 可用于视频候选池；StereoMIS/DRENDS 用于几何验证。
- **4090**：高（预提特征 + CPU 几何）。
- **风险**：LEMON 数据来源和授权/下载协议要核对；筛选收益需在固定训练预算和独立测试上验证。

### SV03-22 · Restoration That Preserves Correspondence

**临时标题**：*Restore for Seeing, Preserve for Matching: Geometry-Aware Endoscopic Image Restoration*

- **任务**：高光/烟雾/模糊内窥镜图像复原。
- **切口**：视觉观感更清晰，不一定让局部特征、深度或对应关系更准确；生成式复原可能创造不存在的纹理。
- **问题入口**：复原目标与下游几何目标不一致。
- **候选方法**：联合评估 perceptual restoration 与 feature/geometry preservation；用原始图像的多视角/时间一致性作为保真约束，而不是只追求清晰度。
- **方法谱系**：image restoration → task-driven restoration → surgical restoration benchmarks (SurgClean)。
- **数据**：SurgClean、EndoNeRF、DRENDS；需要核对清晰参考是否对齐、是否可用于几何监督。
- **4090**：高，轻量复原网络或冻结模型。
- **风险**：SurgClean 已有图像复原评价；新贡献必须证明下游几何质量与感知指标之间的明确差异。

## G. 机器人本体视觉与视野控制

### SV03-23 · CAD-Conditioned Robot Pose under Partial Occlusion

**临时标题**：*Part-Aware CAD Rendering for Occlusion-Robust Surgical Robot Pose Estimation*

- **任务**：从 RGB/双目图像估计手术机器人本体/器械 6D pose。
- **切口**：关键点方法容易被遮挡破坏；CAD render-and-compare 利用完整几何，但部分可见时不同位姿可能投影相似。
- **问题入口**：部分观测下的几何可辨识性。
- **候选方法**：CAD 部件级可见性建模、轮廓/边界的多假设匹配和位姿不确定性；比较 keypoint-PnP、FoundationPose、differentiable rendering。
- **方法谱系**：PnP/keypoint → ICP/CAD registration → FoundationPose → roboreg → 2026 stereo-differentiable rendering robot tracking。
- **数据**：公开 dVRK/robot video 若有真实 pose；否则合成 CAD 数据只用于预训练/可控实验，必须有真实公开测试集。
- **4090**：中等。
- **风险**：2025 IROS differentiable rendering pose、2026 IJCARS 实时 markerless robot tracking 已是直接近邻；需缩小到具体的遮挡几何退化或姿态歧义。

### SV03-24 · Viewpoint Utility for Endoscope Repositioning

**临时标题**：*Choosing the Next View: Task-Utility-Aware Endoscopic Viewpoint Recommendation*

- **任务**：给定当前画面和待观察目标，推荐下一视角/相机运动方向。
- **切口**：视觉跟踪或识别置信度高，不代表视野对后续任务有用；相机视角选择应考虑目标可见性、遮挡、视差和操作安全。
- **问题入口**：从感知指标转向任务效用。
- **候选方法**：在离线视频/合成相机轨迹上计算候选视角的预期信息增益、目标可见性和运动代价；用排序/规划而非直接机器人控制。
- **方法谱系**：active vision / next-best-view → visual servoing → surgical camera guidance / endoscope control。
- **数据**：公开内窥镜视频可作离线可见性分析；若没有相机动作和机器人状态，不得声称已验证控制策略。
- **4090**：中等。
- **风险**：没有真实动作轨迹时只能做 viewpoint recommendation/trajectory replay，不能包装成 autonomous control 论文。

---

# 3. 初步优先级：不是选题结论

## A 组：建议先做一周到两周的可行性检查

| ID | 推荐理由 | 第一项决定性检查 |
|---|---|---|
| SV03-01 | 明确几何任务、指标成熟、单卡可行 | DRENDS 中遮挡边界是否有可信深度真值 |
| SV03-02 | 经典光度假设 + 手术成像条件，方法空间丰富 | 现有 MMIC/MonoGID 是否已覆盖相同残差筛选机制 |
| SV03-05 | 任务导向表示，容易形成清楚论文故事 | 是否能得到重建和配准的成对评价 |
| SV03-08 | 论文规模小、数学清楚、可无实物 | 是否存在独立注册质量标签/目标误差 |
| SV03-09 | 机器人视觉核心问题 | Track2Map 的设定与实验是否已经充分覆盖 |
| SV03-14 | 任务与算法均明确，轻量可行 | 局部边界错误是否主导长时传播失败 |
| SV03-16 | 语义结构和基础模型可借鉴 | ATLAS-120k 是否有适用的解剖/器械标签 |
| SV03-20 | 可用新大规模资源、适合 4090 | 是否能构造无泄漏跨 procedure split |
| SV03-22 | 常规复原技术 + 下游几何目标，故事直观 | 复原前后几何对应质量是否确有系统差异 |

## B 组：有潜力，但数据/近邻/标注风险较高

SV03-04、06、07、10、11、12、13、15、17、18、19、21、23。

## C 组：需要额外机器人轨迹/仿真条件

SV03-24。

---

# 4. 每个候选必须经过的四步筛选

### G0 数据是否支持问题
- 标签/真值是否存在？
- 数据是否真正覆盖所述困难？
- train/test 是否能按患者、手术、视频或场景正确隔离？
- 4090 是否能在可接受时间完成基线？

### G1 近邻方法谱系
- 追到原始思想/数学方法；
- 阅读直接前驱和最近两年同任务工作；
- 比较任务定义、输入、假设、监督、损失、推理和指标；
- 标出可直接复用的组件，不将其列为贡献。

### G2 机制是否有必要
- 能否明确写出旧方法的假设？
- 新场景里哪个条件改变？
- 改变后会产生什么可观测后果？
- 简单基线是否已能解决？
- 是否存在一个最小的新机制？

### G3 决定性实验
- 一个主基线；
- 一个最强近邻；
- 单因素消融；
- 一个反事实/控制变量实验；
- 一个失败与边界分析；
- 若无实验结果支持核心机制，则停止该 Idea。

---

# 5. 本轮优先建议

不建议立即在 24 个候选中定唯一题目。先选择三个技术跨度不同的候选做小实验：

1. **SV03-02（光度残差可解释性）**：偏数学建模与自监督深度，研究经典假设如何在内窥镜成像条件下失效。
2. **SV03-05（面向配准的重建）**：偏机器人与几何，研究中间重建目标与导航终端目标如何耦合。
3. **SV03-22（几何保真的图像复原）**：偏计算机视觉，研究视觉增强与下游几何匹配的目标冲突。

这三个候选共享部分数据和几何工具，但论文问题不同；可以低成本并行摸底，随后只保留证据最充分的一项。

---

# 6. 核心文献入口（初步，不等于完整谱系）

## 2025–2026 手术视觉与机器人

- [MICCAI 2025 全部论文分类](https://papers.miccai.org/miccai-2025/categories/)
- [MICCAI 2026 全部论文分类](https://papers.miccai.org/miccai-2026/categories/)
- [EndoDAV: Depth Any Video in Endoscopy (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0288-Paper1355.html)
- [LiteTracker: Temporal Causality for Low-latency Tissue Tracking (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0502-Paper2578.html)
- [BridgeSplat (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0119-Paper4699.html)
- [SurgicalGS (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0883-Paper4585.html)
- [Patient-Specific Deformable Registration (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0943-Paper3372.html)
- [ReSurgSAM2 (MICCAI 2025)](https://papers.miccai.org/miccai-2025/0774-Paper0617.html)
- [Track2Map (MICCAI 2026)](https://papers.miccai.org/miccai-2026/1083-Paper2834.html)
- [EndoDA3 (MICCAI 2026)](https://papers.miccai.org/miccai-2026/0346-Paper1638.html)
- [ESRT (MICCAI 2026)](https://papers.miccai.org/miccai-2026/0353-Paper4268.html)
- [BRAIN (MICCAI 2026)](https://papers.miccai.org/miccai-2026/0116-Paper5179.html)
- [SurgZSD (MICCAI 2026)](https://papers.miccai.org/miccai-2026/1019-Paper3187.html)
- [ProtoFlow (IJCARS 2026)](https://link.springer.com/article/10.1007/s11548-026-03697-x)
- [Markerless Surgical Robot Tracking (IJCARS 2026)](https://link.springer.com/article/10.1007/s11548-026-03730-z)
- [LEMON (CVPR 2026)](https://openaccess.thecvf.com/content/CVPR2026/html/Che_LEMON_A_Large_Endoscopic_Monocular_Dataset_and_Foundation_Model_for_Perception_in_Surgical_Settings_CVPR_2026_paper.html)
- [SurgSTU (CVPRW 2026)](https://openaccess.thecvf.com/content/CVPR2026W/DataCV/html/Maack_An_Approach_to_Enriching_Surgical_Video_Datasets_for_Fine-Grained_Spatial-Temporal_CVPRW_2026_paper.html)

## 数据入口

- [DRENDS](https://www.nature.com/articles/s41597-026-07775-2)
- [StereoMIS](https://github.com/)
- [EndoNeRF](https://github.com/med-air/EndoNeRF)
- [EndoVis challenges](https://endovis.grand-challenge.org/)
- [CholecT50](https://github.com/CAMMA-public/cholect50)
- [CholecSeg8k](https://github.com/uwm-bigdata/cholecseg8k)
- [VOST](https://www.vostdataset.org/)
- [ATLAS-120k](https://github.com/TimJaspers0801/ATLAS)
- [LEMON](https://github.com/visurg-ai/LEMON)

> 数据入口需逐项确认访问许可、版本、标签内容和下载状态；链接存在不代表已下载或已核验。

## 最终原则

这 24 项不要求全部避开已有技术。我们允许：
- 把成熟方法迁移到新的、确有价值的手术任务；
- 用机器人、几何、优化、拓扑、图模型、基础模型等成熟技术共同解决一个明确问题；
- 重新设计中间任务、监督信号、损失、评价或计算分配；
- 在相同模型和数据上提出更合理的机制与证据。

但每篇论文必须说清：**我们继承了什么，原方法解决了什么，新场景改变了什么，新增设计改变了什么，哪组实验能证明这一改变确实必要。**

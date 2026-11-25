---
id: SV-003
title: "相机在动，组织也在动：内窥镜视频中的运动究竟来自哪里？"
domain: "手术视觉 / 动态三维重建"
problem_family: ["非刚性场景", "相机运动与组织形变分离", "动态SLAM", "4D重建"]
thinking_style: ["几何建模", "机制分析", "方法比较", "数据证据审查", "实验设计"]
difficulty: "基础—进阶"
gpu: "无需GPU"
status: "material-based-open-question"
updated: 2026-11-25
---

# SV-003｜相机在动，组织也在动：内窥镜视频中的运动究竟来自哪里？

**领域**：手术视觉 · 动态场景理解、非刚性三维重建与动态 SLAM  
**承接**：SV-001讨论光度残差与几何误差；SV-002讨论深度、相机运动和内参的可辨识性。本题进一步放松一个常被默认的条件：**场景本身不一定静止。**  
**作答方式**：材料型简答与开放论述。可以使用公式、示意图和文字推理，直接在 ChatGPT 对话中作答；不设置选择题、填空表、交互控件或必须提交的代码。

## 背景材料

在传统多视图几何和视觉 SLAM 中，一个重要假设是：相机在运动，但被观察的场景在世界坐标系中保持静止。这样，连续帧之间的像素变化主要由相机运动和投影几何解释。

手术场景并不满足这一假设。内窥镜可能移动、旋转或推进；组织会因呼吸、心跳、牵拉、按压、切割而发生非刚性形变；器械本身也在运动，并可能遮挡组织。于是，同一像素位置的变化可能来自相机运动、组织材料点自身的三维位移、器械独立运动、遮挡与显露，或者光照与反射变化。

这些因素在图像中混合出现。一个局部区域的光流很大，不代表相机移动很大；一个区域的光流很小，也不代表组织没有发生形变。更重要的是：**对于相机位姿估计，运动组织可能是需要抑制的动态干扰；对于组织重建和导航，组织形变本身却是必须恢复的目标信息。**

因此，动态手术视觉不能只问“哪些像素不可靠”，还必须问：哪些运动应被解释为相机运动，哪些运动属于组织形变，哪些区域只是被器械遮挡，以及不同任务究竟需要保留哪一部分信息。

## 参考资料

### 资料 A｜不依赖深度监督的可变形组织重建

Li et al., “EndoSelf: Self-Supervised Monocular 3D Scene Reconstruction of Deformable Tissues with Neural Radiance Fields on Endoscopic Videos,” MICCAI 2024.

- [MICCAI 开放论文页](https://papers.miccai.org/miccai-2024/276-Paper1656.html)
- [论文 PDF](https://papers.miccai.org/miccai-2024/paper/1656_paper.pdf)
- [作者代码](https://github.com/MoriLabNU/EndoSelf)

建议阅读：§1 Introduction、§2.1 Preliminaries、§2.2 Self-Supervised Learning with Depth Consistency、§2.3 Optimization、§4 Conclusions。重点关注 NeRF、SfM 几何、相邻视角深度一致性和 looped loss 各自承担什么作用；论文使用的相机位姿和数据条件又限制了哪些结论？

### 资料 B｜动态单目视频中的在线深度与位姿

Guo et al., “Endo3R: Unified Online Reconstruction from Dynamic Monocular Endoscopic Video,” MICCAI 2025.

- [MICCAI 开放论文页](https://papers.miccai.org/miccai-2025/0285-Paper0780.html)
- [论文 PDF](https://papers.miccai.org/miccai-2025/paper/0780_paper.pdf)
- [作者代码](https://github.com/wrld/Endo3R)

建议阅读：Abstract、§1 Introduction、方法中 dual-memory mechanism、Sampson-distance uncertainty、dynamics-aware flow loss，以及实验部分关于在线推理和跨数据集评价的内容。重点关注：模型如何同时保留短期动态信息和长期空间一致性？为什么它不是简单地把所有运动区域都删除？光流监督在低纹理、高光和快速形变区域又会带来什么风险？

### 资料 C｜利用基础模型与置信度处理动态区域

Tan et al., “EndoDA3: Unified Depth and Pose Estimation for Endoscopic Video,” MICCAI 2026.

- [MICCAI 开放论文页](https://papers.miccai.org/miccai-2026/0346-Paper1638.html)
- [论文 PDF](https://papers.miccai.org/miccai-2026/paper/1638_paper.pdf)
- [作者代码](https://github.com/Tanj-9102/EndoDA3)

建议阅读：§1 Introduction、§2.1 EndoDA3 Framework、§2.2 DVM-LoRA、§2.3 Uncertainty-aware Projection Loss、§3.1 Datasets and Evaluation、§4 Conclusion。重点关注：模型为什么预测像素级 confidence？损失如何降低器械运动和组织形变对跨帧几何一致性的干扰？这种“降低动态区域权重”的策略主要改善了什么任务，又可能舍弃什么组织运动信息？

### 资料 D｜大幅相机运动下的单目 4D 手术重建

Shan et al., “4D Monocular Surgical Reconstruction under Arbitrary Camera Motions,” *Medical Image Analysis*, 2026, 110:103989（Local-EndoGS）。

- [arXiv 开放全文](https://arxiv.org/abs/2602.17473)
- [DOI 与期刊信息](https://doi.org/10.1016/j.media.2026.103989)

建议阅读：§1 Introduction、§2 Related Work、§3.2 Progressive Window-based Global Scene Representation、§3.3 Local Deformable Scene Representation、§3.4 Local Canonical Space Initialization、§3.5 Optimization、§5 Experimental Results。重点关注：为什么一个固定的 canonical space 难以处理长序列中的大幅相机运动？局部窗口、局部形变场、长程二维轨迹和物理运动先验分别解决什么问题？局部窗口之间又怎样传递空间信息？

### 资料 E｜动态组织深度数据：DRENDS

Loza-Galindo et al., “A Dataset for Depth in Robotic Endoscopy with Dynamic Scenarios (DRENDS),” *Scientific Data*, 2026.

- [开放全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13458812/)
- [Nature 论文页](https://www.nature.com/articles/s41597-026-07775-2)
- [数据集项目页](https://l0za007.github.io/DRENDS/)
- [Zenodo 数据记录](https://doi.org/10.5281/zenodo.17598453)

建议阅读：Background & Summary、Methods 中 setup / calibration / acquisition protocol、Data Records、Technical Validation、Usage Notes。

需要核对的事实：DRENDS 使用同步 ToF 相机采集点云，并提供立体内窥镜图像、逐帧点云及标定信息；包含人体体模与离体猪组织，在不同器官和三种照明条件下记录组织操作和非刚性形变，连续视频为 16 FPS。它比静态体模更接近动态操作，但仍不是活体人体临床视频。

### 资料 F｜动态软组织的 4D 几何数据：D4D

Docea et al., “The Dresden Dataset for 4D Reconstruction of Non-Rigid Abdominal Surgical Scenes,” *Scientific Data*, 2026.

- [arXiv 开放全文](https://arxiv.org/abs/2603.02985)
- [Nature 论文页](https://www.nature.com/articles/s41597-026-08289-7)
- [数据集项目页与下载入口](https://reubendocea.github.io/d4d/)
- [数据存储 DOI](https://doi.org/10.25532/OPARA-1033)

建议阅读：Background & Summary、Data Collection、Data Records、Technical Validation、Usage Notes。

需要特别区分：D4D 包含 whole deformation、incremental deformation 和 moved-camera 三类场景；提供逐帧立体影像、器械掩膜、立体深度、相机位姿与内参，以及形变开始/结束状态的结构光点云。它有利于评价形变前后的几何变化和遮挡区域，但**不能把每一帧的立体深度都等同于独立的结构光逐帧真值**。数据来自猪尸体实验，不是活体人体手术。

## 需要回答的问题

### 第 1 题｜图像中的运动究竟来自相机，还是来自组织？

考虑一个组织材料点在参考时刻的三维位置为 \(\mathbf X_0\)，其随时间发生形变，可用变形映射 \(\Phi_t\) 表示；相机在时刻 \(t\) 的世界到相机坐标变换为 \(T_{cw,t}\)，内参为 \(K_t\)。其图像位置可以写成：

\[
\mathbf p_t=\pi\!\left(K_t T_{cw,t}\Phi_t(\mathbf X_0)\right).
\]

请结合这个表达式解释：图像中的二维运动同时依赖相机位姿和组织形变，为什么仅凭一个像素的光流大小，不能直接判断相机运动或组织形变的大小？

进一步讨论：

- 在什么条件下可以近似认为 \(\Phi_t(\mathbf X_0)=\mathbf X_0\)，从而使用静态场景几何？
- 如果相机固定而组织被牵拉，图像变化主要来自什么？如果组织不动而相机移动呢？
- 如果相机与组织同时运动，哪些额外观测或假设有助于区分二者？例如静态背景、器械运动学、双目深度、相机位姿先验或长期点轨迹。
- 为什么“先估计相机光流，再从总光流中简单相减”未必能得到真实组织运动？请考虑深度差异、投影非线性、遮挡和对应关系改变。

### 第 2 题｜动态区域应该被删除，还是应该被建模？

在相机位姿估计中，运动器械和非刚性组织可能破坏静态场景假设；一种做法是将这些区域作为动态外点剔除或降低权重。但在组织三维重建中，形变恰恰是需要恢复的信息。

请比较三种处理思路：

1. **剔除或掩膜**：不让动态像素参与相机位姿或静态地图优化。
2. **置信度加权**：根据像素或轨迹的不确定性，降低不可靠观测对几何约束的影响。
3. **显式形变建模**：建立 canonical space 与时间相关的变形映射，或者用局部动态表示描述组织的运动。

请结合具体场景说明每种方法何时合理、会损失什么信息、又可能引入什么新的歧义。

特别回答：如果算法把所有发生运动的组织区域都当作 outlier，它可能得到更稳定的相机位姿，却是否同时失去了手术导航真正关心的组织表面更新？器械运动、器械遮挡和组织形变是否应该使用同一种处理方式？

### 第 3 题｜从“处理动态外点”到“表示动态场景”，研究方法发生了什么变化？

结合 EndoSelf、Endo3R、EndoDA3 和 Local-EndoGS，比较它们处理动态手术场景的不同方式。

请围绕以下问题展开，而不是逐篇复述摘要：

- EndoSelf 如何利用 NeRF、跨视角深度一致性和 looped loss，在没有先验深度监督时重建可变形组织？
- Endo3R 的双记忆机制分别试图保留什么时间尺度的信息？Sampson distance 不确定性和 dynamics-aware flow loss 各自承担什么作用？
- EndoDA3 为什么在跨帧几何一致性中引入 confidence map？它将动态区域降权，主要是为了改善深度与相机位姿估计，还是直接恢复组织形变场？
- Local-EndoGS 为什么将长序列分为多个局部窗口？canonical space、局部 deformation field、长程二维轨迹和物理运动先验如何配合？

最后请给出一个综合判断：这些工作是在解决同一个问题的不同实现，还是它们的**输出对象和任务目标本身就有所不同**？例如，连续深度/位姿估计、场景外观重建、组织形变恢复和全局 4D 几何建图，不能仅凭都使用“3D reconstruction”一词就视为等价。

### 第 4 题｜DRENDS 与 D4D 分别能证明什么？

请比较这两个数据集的采集设计、几何真值来源和动态场景覆盖范围。

重点讨论：

- DRENDS 的同步 ToF 点云为何适合研究逐帧深度误差？三种照明条件和不同组织操作能帮助区分哪些因素？
- D4D 的 whole deformation、incremental deformation、moved-camera 三类 session 分别能够检验什么能力？
- D4D 的开始/结束结构光点云、逐帧立体深度和相机位姿分别提供什么信息？为什么不能将它们混称为“逐帧高精度结构光真值”？
- 两套数据均为体模或离体组织，哪些组织形变、灌注、呼吸、出血、液体和活体生理运动仍未被充分覆盖？
- 如果用它们验证一个 4D 重建方法，应该怎样区分图像渲染质量、逐帧深度准确性、形变恢复准确性和跨时间空间一致性？

### 第 5 题｜怎样设计实验，证明模型真正理解了相机运动与组织形变？

假设你要比较刚性场景模型、动态区域剔除/置信度加权模型，以及显式形变模型。请基于 DRENDS 和 D4D 设计一套能够区分它们能力的评价方案。

实验至少需要考虑以下情况：

- 组织基本不动、相机移动；
- 相机基本固定、组织发生形变；
- 相机和组织同时运动；
- 器械进入、离开并遮挡组织；
- 不同形变幅度、不同照明与组织区域。

请说明：

- 如何判断相机位姿估计是否稳定？
- 如何评价组织表面在形变前后的几何恢复？
- 如何评价已经离开视野的区域是否被合理更新，而不是简单保持旧位置？
- 如何区分时间平滑与真实形变跟踪？一个过度平滑、却没有跟上组织运动的模型，是否可能在某些指标上看起来很好？
- 统计时为什么应以 session、specimen 或视频片段作为重要分组单位，而不能把大量相关像素直接视为独立样本？

最后讨论：如果目标是术中导航，系统应当优先稳定相机位姿、准确恢复当前组织表面，还是同时维护一个随时间更新的组织地图？这几项目标在什么条件下会发生冲突？

## 本题希望建立的认识

完成本题后，应当能够：

- 从投影模型中区分相机运动和物体运动，而不是把所有光流都归因于相机；
- 理解静态场景假设在手术环境中的适用边界；
- 区分动态外点剔除、置信度加权和显式形变建模的目标差异；
- 看懂 NeRF、3D Gaussian Splatting、在线深度/位姿模型如何表示动态手术场景；
- 审查数据集是否真正提供了逐帧几何真值，以及真值如何产生；
- 设计能够区分空间精度、时间一致性和形变恢复能力的实验。

**本题是领域理解与科研能力训练，不是论文选题或研究计划。** 不要求下载 DRENDS/D4D，不要求训练模型，也不预设需要提出新方法。若后续确实需要运行实验，再根据具体问题选择最小数据子集。

[上一组：SV-002｜单目视频究竟能恢复什么：深度、相机运动与内参的可辨识性](SV-002-depth-pose-intrinsics-identifiability.md)  
[返回科研题库](../README.md)。

# Round 03 · Source Map and Initial Novelty Boundaries

检索日期：2026-11-22。这里列出候选构思直接相关的已核实来源；不是穷尽式系统综述，也不等于全部全文已核读。

## 1. 近期领域地图

- [MICCAI 2025 surgical papers](https://papers.miccai.org/miccai-2025/categories/)：深度/重建、配准、跟踪、场景理解、机器人导航等分类入口。
- [MICCAI 2026 surgical papers](https://papers.miccai.org/miccai-2026/categories/)：包含 EndoDA3、ESRT、Track2Map、BRAIN、SurgZSD、Temporal Grounding 等新工作。
- [CVPR 2026 LEMON](https://openaccess.thecvf.com/content/CVPR2026/html/Che_LEMON_A_Large_Endoscopic_Monocular_Dataset_and_Foundation_Model_for_Perception_in_Surgical_Settings_CVPR_2026_paper.html)：4K+ 手术视频、938 小时、85M 帧，提供单目手术视频基础模型与下游任务。
- [CVPR 2026 SurgClean benchmark](https://openaccess.thecvf.com/content/CVPR2026/html/Pei_Benchmarking_Endoscopic_Surgical_Image_Restoration_and_Beyond_CVPR_2026_paper.html)：3113 张图像、desmoking/defogging/desplashing，强调图像复原评测。

## 2. 深度、重建、配准与动态几何

- [EndoDAV, MICCAI 2025](https://papers.miccai.org/miccai-2025/0288-Paper1355.html)：视频深度、时空一致性、深度与相机位姿联合自监督；直接近邻 SV03-02/03。
- [Unsupervised Structure-Geometric Consistency for Monocular Endoscopic Depth Overestimation, MICCAI 2025](https://papers.miccai.org/miccai-2025/0988-Paper4981.html)：已处理单目深度过估计、弱纹理和结构几何一致性；SV03-02 必须区别。
- [BridgeSplat, MICCAI 2025](https://papers.miccai.org/miccai-2025/0119-Paper4699.html)：CT mesh 与非刚性 Gaussian 双向耦合；SV03-05/06 的强近邻。
- [SurgicalGS, MICCAI 2025](https://papers.miccai.org/miccai-2025/0883-Paper4585.html)：动态手术场景 3DGS，论文指出 inverse-depth loss 会压缩深度变化；SV03-11 需精确对照其几何改进。
- [Towards Patient-Specific Deformable Registration in Laparoscopic Surgery, MICCAI 2025](https://papers.miccai.org/miccai-2025/0943-Paper3372.html)：同一患者解剖的 patient-specific non-rigid point-cloud registration；SV03-06 的直接近邻。
- [EndoFlow-SLAM, MICCAI 2025](https://link.springer.com/book/10.1007/978-3-032-05114-1)：流约束 Gaussian Splatting 内窥镜 SLAM，需查全文核验具体机制。
- [Track2Map, MICCAI 2026](https://papers.miccai.org/miccai-2026/1083-Paper2834.html)：dense point tracks 引导形变初始化，并用轨迹统计区分相机运动与组织形变；SV03-07/09/10 的强近邻。
- [Endo4DGSLAM, Medical Image Analysis, Nov 2026](https://www.sciencedirect.com/science/article/pii/S1361841526003397)：多层非刚性建模与冗余降低；SV03-11 的直接近邻。
- [EndoDA3, MICCAI 2026](https://papers.miccai.org/miccai-2026/0346-Paper1638.html)：统一深度与位姿估计；SV03-02/03 的直接近邻。
- [ESRT, MICCAI 2026](https://papers.miccai.org/miccai-2026/0353-Paper4268.html)：内窥镜立体重建 Transformer；SV03-01 的基线候选。
- [DRENDS, Scientific Data 2026](https://www.nature.com/articles/s41597-026-07775-2)：同步双目、动态组织、逐帧深度点云和标定；54 个文件夹，覆盖 phantom/ex-vivo、不同器官和照明条件；CC BY 4.0。项目页 https://l0za007.github.io/DRENDS/ ，代码 https://github.com/L0za007/DRENDS。
- [StereoMIS, Zenodo](https://zenodo.org/records/7727692)：da Vinci Xi 采集的 11 段体内猪手术序列，含双目视频、camera forward kinematics、工具 mask；用于 SLAM/动态场景。需遵守原论文引用要求。
- [C3VD](https://durrlab.github.io/C3VD/)：结肠镜视频与 CT/三维模型资源，可支持内镜—CT几何相关研究；核实许可和配对定义。

## 3. 跟踪、分割与交互

- [LiteTracker, MICCAI 2025](https://papers.miccai.org/miccai-2025/0502-Paper2578.html)：低延迟组织跟踪、时间记忆缓冲、运动初始化和遮挡预测；SV03-12/14 的近邻。
- [ReSurgSAM2, MICCAI 2025](https://papers.miccai.org/miccai-2025/0774-Paper0617.html)：文本指代、可信初始化帧和多样化长时记忆；评审也指出目标改变后的适应性尚不清楚。
- [BRAIN, MICCAI 2026](https://papers.miccai.org/miccai-2026/0116-Paper5179.html)：器械突然消失/重现、双向运动推理和记忆剪枝；SV03-12/14 必须避免重复。
- [Sparsely Supervised Surgical Video Segmentation with Reliable Asymmetric Dual Memory, MICCAI 2026](https://papers.miccai.org/miccai-2026/0978-Paper5645.html)：DINOv3、自监督表示、瞬时与长期双记忆；SV03-14/15 的直接近邻。
- [VOST](https://www.vostdataset.org/)：形变、切割、撕裂和重塑场景的视频对象分割；SV03-13 需要确认是否存在适用的目标身份标注。

## 4. 场景理解、语义关系和基础模型

- [CAT-SG, MICCAI 2025](https://papers.miccai.org/miccai-2025/0133-Paper1687.html)：白内障手术动态 scene graph；代码/标注 https://github.com/felixholm/CAT-SG。50 个视频、约 164k 标注帧、29 类对象和 9 类关系；原始 CATARACTS 视频需单独申请/遵守许可。
- [ProtoFlow, IJCARS 2026](https://link.springer.com/article/10.1007/s11548-026-03697-x)：动态 scene graph prototypes、少样本流程建模和偏离分析；SV03-16/19 的直接近邻。
- [ATLAS-120k / Anatomy Recognition with Context Learning, MICCAI 2026](https://papers.miccai.org/miccai-2026/1012-Paper3502.html)：多术式解剖标注和上下文视频分割；数据/代码 https://github.com/TimJaspers0801/ATLAS。SV03-16/20 的关键资源。
- [SurgZSD, MICCAI 2026](https://papers.miccai.org/miccai-2026/1019-Paper3187.html)：属性组合和临床可行性约束下的 zero-shot action triplet detection；SV03-17 的直接近邻。其 review 还指出了与 CoCoS 等组合泛化研究的关系。
- [Surgical Video Temporal Grounding, MICCAI 2026](https://papers.miccai.org/miccai-2026/1013-Paper4572.html)：SV03-18 的同任务直接近邻，需读全文判断是否还有细粒度事件定位空间。
- [SurgSTU, CVPRW 2026](https://openaccess.thecvf.com/content/CVPR2026W/DataCV/html/Maack_An_Approach_to_Enriching_Surgical_Video_Datasets_for_Fine-Grained_Spatial-Temporal_CVPRW_2026_paper.html)：时空空间关系数据扩展；6,711 clips / 150k QA，适合 VLM 评测与数据研究。
- [LEMON, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Che_LEMON_A_Large_Endoscopic_Monocular_Dataset_and_Foundation_Model_for_Perception_in_Surgical_Settings_CVPR_2026_paper.html)：单目大规模手术视频基础模型，SV03-20/21 的主要资源。
- [SurgZSD review 页面](https://papers.miccai.org/miccai-2026/1019-Paper3187.html)：不仅看方法，也要读审稿人提出的组合泛化、时间信息和公平比较问题。

## 5. 图像质量与机器人本体视觉

- [SurgClean, CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Pei_Benchmarking_Endoscopic_Surgical_Image_Restoration_and_Beyond_CVPR_2026_paper.html)：复原基准，3113 张图像，来自两个医疗中心，标签是相邻清晰帧而非严格同一时刻配准参考。其数据许可 CC BY-NC-ND 4.0，禁止未经授权的商业使用、再分发和公开修改版本；SV03-22 需要遵守。
- [SurgClean GitHub](https://github.com/PJLallen/Surgical-Image-Restoration)：包含数据结构与许可说明。
- [Markerless surgical robot tracking via stereo-differentiable rendering, IJCARS 2026](https://link.springer.com/article/10.1007/s11548-026-03730-z)：30 FPS 1080p markerless robot tracking、CAD render/compare、sequential optimisation；SV03-23 强近邻。
- [Differentiable Rendering-based Pose Estimation for Surgical Robotic Instruments, IROS 2025](https://ieeexplore.ieee.org/abstract/document/11245870)：几何 primitive 和 differentiable rendering 的器械位姿估计，SV03-23 必须阅读。
- [Autonomous RCM-less endoscope control, Scientific Reports 2026](https://www.nature.com/articles/s41598-026-54550-9)：真实 UR3e + force sensor 实物实验；SV03-24 的直接近邻，但用户无实体条件下不能复现其控制验证。

## 6. 重要的研究边界

1. **数据不是同质的**：DRENDS 有逐帧深度点云；StereoMIS 有相机 forward kinematics，但不是所有组织表面都有密集真值；CAT-SG 有图关系标注，但视频访问许可需另核；SurgClean 的参考帧并非严格配准。
2. **论文题目相似不代表同一问题**：需比较输入、监督、输出、假设、方法、数据和评价。
3. **不能把 synthetic intervention 当真实临床观察**：合成退化用于因果控制，真实公开数据用于外部有效性。
4. **单卡可行性不等于完整研究可行性**：数据预处理、视频解码、标注和跨域评测可能比训练更耗时。
5. **本轮没有确认任何 idea 的新颖性**：这是候选池，后续逐条完成方法谱系卡和 G0–G3 检验。

# 内窥镜视觉：专题覆盖地图（待建设）

版本：2026-11-24。范围是内窥镜光学视觉及其与手术空间感知、语义理解、导航的接口。普通医学诊断、机器人控制与组织力学有独立专题；需要时链接，不重复完整讲授。开放式手术、显微镜、X-ray、超声等载体不合并为内窥镜知识。

## 知识依赖与主讲位置

下表是待核验的专题课程框架，不是已完成的覆盖声明。后续依高质量综述、教材和一手研究修订。

| 模块 | 核心对象与知识 | 主要方法族与比较 | 状态 |
| --- | --- | --- | --- |
| 01 观测与成像 | 相机、投影、射线、镜头、照明、反射、标定、采样与可见性 | 针孔、广角模型、几何与光度标定 | 已重写综合正文；专题覆盖仍待审查 |
| 02 对应与匹配 | 特征、描述子、相似度、对应、极线约束、遮挡 | 局部特征、学习匹配、立体匹配、鲁棒估计 | 待建设 |
| 03 深度与三维推断 | 深度、视差、尺度、三角化、几何退化、监督 | 双目、多视角、主动深度、单目学习、光度推断、监督与自监督 | 待建设 |
| 04 位姿与静态地图 | 变换、相机轨迹、三维结构、状态和地图 | PnP、ICP、VO、SfM、BA、SLAM、重定位 | 待建设 |
| 05 运动与非刚性几何 | 光流、材料点、场景流、形变、时间对应 | 光流、长期点跟踪、形变图、运动分解、动态配准 | 待建设 |
| 06 场景表示与重建 | 表面、体、辐射场、Gaussian、时间变化 | 点云、Mesh、TSDF、NeRF、3DGS、4D表示及比较 | 待建设 |
| 07 对象与关系 | 解剖、器械、实例、交互、动作、步骤 | 检测、分割、跟踪、图模型、VLM、时空定位 | 待建设 |
| 08 跨域与学习机制 | 表示迁移、监督、数据分布与在线状态 | 基础模型、自监督、弱监督、域适应、记忆与适配 | 待建设 |
| 09 空间导航接口 | 患者与机器人坐标、位姿、配准与导航目标 | 手眼标定、跨模态配准、状态估计、视觉伺服接口 | 待建设 |
| 10 可靠性、数据与验证 | 可辨识性、不确定性、评价协议、实时性 | 误差传播、失败检测、主动观测、数据与仿真验证 | 待建设；独立理论链接 |

不追求每篇包含全部知识；专题总体应有递进深度和明确的覆盖边界。每个模块可由若干完整知识正文组成。从 [观测模型与几何可辨识性](01_endoscopic_imaging_foundations.md) 深化，再进入匹配和深度；一般性的反问题理论见 [已有反问题单元](../../math_physical/inverse_problems/01_forward_inverse_identifiability.md)。

## 综合示例：深度从何处获得信息？

不是按 Stereo、SfM、Monocular Depth、Self-Supervision 四个名字重复讲解相机模型。共同对象是空间点沿反投影射线的位置、成像参数和观测条件。

理想标定针孔相机的单像素确定方向而非深度。对于投影函数 u=f_x X/Z+c_x、v=f_y Y/Z+c_y，局部雅可比作用于沿射线方向的扰动 (X,Y,Z) 得到零。这说明增加网络容量本身不能消除投影的尺度不变性；学习先验可以缩小可能解空间，但不是新增独立物理测量。

增加观测有多条路径：

| 信息来源 | 提供的约束 | 必须保留的条件与差异 |
| --- | --- | --- |
| 双目 | 已知基线的第二条射线 | 同时刻、正确对应、稳定标定；小视差误差放大 |
| 单目多视图 | 跨帧视差 | 静态对应、非退化运动；未知平移尺度时存在全局尺度歧义 |
| 近场照明 | 距离、反射和表面朝向对亮度的影响 | 材料、光源、曝光与法向可能混淆深度；需模型或额外信息 |
| 深度学习 | 训练分布中的形状与外观先验 | 可提升预测能力，不自动保证物理尺度或跨域可辨识性 |
| 自监督学习 | 跨视图一致性形成训练目标 | 是获取监督的方式而非独立传感器；依赖有效的对应、可见性、运动及成像假设 |

这一框架同时连接几何、光学、统计估计和机器学习。Monodepth2 (ICCV 2019) 的 minimum reprojection 和 auto-masking 旨在改善遮挡及运动假设不满足时的训练；Paruchuri et al. (ECCV 2024) 则利用近场明暗线索改善内窥镜深度。二者不是同一种“光度一致性改进”：一个筛选跨视图训练证据，另一个利用成像物理中的额外线索。EndoMapper (Scientific Data 2023) 对几何和光度分别标定，为检验相关模型提供真实临床数据；EndoDAV (MICCAI 2025) 强调视频深度空间精度和时间一致性，代表时间信息对预测的作用。现有证据不能证明任何方法在所有内窥镜条件下可靠。

此处是综合组织示例，尚未完成各方法的全文、公式和代码谱系审查，也没有覆盖全部深度知识。正式正文仍需要逐项补齐原始定义、推导、条件、方法比较和评价协议。

来源：
- Godard et al., Digging Into Self-Supervised Monocular Depth Estimation, ICCV 2019：[原论文摘要](https://openaccess.thecvf.com/content_ICCV_2019/html/Godard_Digging_Into_Self-Supervised_Monocular_Depth_Estimation_ICCV_2019_paper.html)。
- Paruchuri et al., Leveraging Near-Field Lighting for Monocular Depth Estimation from Endoscopy Videos, ECCV 2024：[官方摘要](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/4784_ECCV_2024_paper.php)。
- Azagra et al., Endomapper dataset of complete calibrated endoscopy procedures, Scientific Data 2023：[原文](https://www.nature.com/articles/s41597-023-02564-7)，核对 Calibration、Geometric calibration 和 Photometric calibration 可见段落及公式。
- EndoDAV, MICCAI 2025：[官方摘要](https://papers.miccai.org/miccai-2025/0288-Paper1355.html)。

下一步：建立 01–03 的细化概念清单和原始来源矩阵；按实际核读范围补齐正文。暂不需要用户批量下载资料。用户可重点评价知识密度、递进性和能否据此理解未读论文。

## 跨论文综合索引：第一批示范

依据 [统一编写规范 §7](../../../docs/RESEARCH_SYNTHESIS_STANDARD.md)。这是五篇代表性研究的初步机制归并，不是整个手术视觉领域的覆盖结论；表中归类属于本项目教学重构，不能视为作者的真实私人构思或文献完整谱系。

| 论文 | 命题主线 | 解题机制 | 验证组织线索 | 主要知识落点 |
| --- | --- | --- | --- | --- |
| Monodepth2, ICCV 2019 | P-INFO-VALID：已有监督何时可信 | S-OBS-SELECT：选择/屏蔽重投影证据 | V-COMP：分别评估新增设计；KITTI 任务评价 | 03 深度；10 评价 |
| LightDepth, ICCV 2023 | P-INFO-NEW：从特殊成像获得额外约束 | S-PHYS-SUP：光照衰减构造单视图监督 | 对比深度监督方式与估计表现；细节待查 | 01 成像；03 深度 |
| PPSNet, ECCV 2024 | P-INFO-NEW：利用内窥镜光度先验 | S-PHYS-SUP；S-REP-REFINE：同一物理表示用于训练与细化 | V-COMP：监督、细化和迁移拆解；体模定量与临床定性分开 | 01 成像；03 深度；08 迁移 |
| End2Reg, MICCAI 2026 | P-TASK-ALIGN：中间表示服务最终任务 | S-TASK-OBJ：直接以配准目标引导分割 | 终端误差和端到端消融；独立协议待查 | 09 空间导航 |
| LightGlue, ICCV 2023 | P-RESOURCE：计算投入匹配样本难度 | S-ADAPT-COMP：自适应计算 | 速度—准确率比较；细节待查 | 02 对应；10 效率 |

**跨论文范式条目（首批非穷尽，状态按实际来源更新）：**

| ID | 共通思想 | 条件与变体 | 主讲位置/状态 |
| --- | --- | --- | --- |
| P-INFO-NEW | 将领域特殊性中尚未利用的信息变成有效约束 | LightDepth / PPSNet：近场照明；并非所有照明变化都有可辨识的几何解释 | 01/03：主讲 03；两篇来源定位 |
| S-PHYS-SUP | 从可计算的正向成像模型构造监督或一致性 | 可在图像、物理中间表示或特征上施加；必须检查干扰参数、可见性、尺度和先验 | 03；两个以上实例定位，进一步方法比较待完成 |
| S-OBS-SELECT | 当残差受无效观测污染时，按有效性选择约束 | Monodepth2 的重投影与自动掩膜；与鲁棒权重/可见性推断等并行机制待对照 | 03；候选 |
| P-TASK-ALIGN / S-TASK-OBJ | 中间表示的最优性取决于最终任务 | End2Reg 为分割与配准的实例；需补其他代表工作和失效边界 | 09；候选 |
| P-RESOURCE / S-ADAPT-COMP | 根据样本或状态的需求分配有限计算 | LightGlue 为特征匹配实例；需要对照其他计算分配机制 | 02；候选 |
| V-COMP | 组合方案的增益需要分解为各项干预和交互 | Monodepth2/PPSNet 的组件比较；消融并不自动排除替代机制 | 10/科学论证；例子已定位 |

这些 ID 是示范性分类标签；不同轴不必一一对应。共同数学理论在已有反问题、优化、几何和机器学习单元完整建立，不在每个医学案例重复推导。

### 编写样例：从成像模型到学习监督

深度估计的困难不仅在于缺少标签，更在于单目投影本身不能提供独立的深度约束。设待估计状态为 x，干扰参数为 eta，观测为 y，则可以写作 y=H(x,eta)+epsilon。若有可利用的成像模型，就能够根据预测状态生成预期观测，并将其与实际观测比较。关键不是一定采用光度损失，而是这个比较能否在给定条件下约束目标变量。

跨帧重投影主要利用场景运动与相机视角之间的几何关系。在部分像素不可见或运动假设失效时，可以通过有效性选择降低不可靠监督的影响；Monodepth2 的最小重投影与自动掩膜属于这一类设计。近场照明则利用另一种信息：在给定反射率、表面朝向、光源和相机响应条件下，距离影响亮度。LightDepth 将这一关系用于单视图自监督；PPSNet 又将逐像素明暗表示用于监督、预测细化与迁移。因此，同一成像规律可进入学习系统的不同位置，但监督来源与实现方式不可混为同一个分类维度。

这一共同结构启发两类不同的研究问题：已有观测中还有什么信息没有被利用？已被利用的观测在什么条件下不再能提供有效约束？前者可能要求新的观测表示，后者可能要求选择性监督或更恰当的成像模型。两种问题既可各自成立，也可结合。验证时不能只看总深度误差；应区分信息是否有效、监督设计是否必要、对照是否控制了骨干与数据，以及结果能否扩展到新分布。普通消融是必要证据之一，不是机制证明的充分条件。

本样例只使用可追溯的共同原理和已定位方法，未声明完成自监督深度估计全部方法谱系、数学推导或实验审查。

来源与本轮核读范围：
- [Monodepth2](https://openaccess.thecvf.com/content_ICCV_2019/html/Godard_Digging_Into_Self-Supervised_Monocular_Depth_Estimation_ICCV_2019_paper.html)：官方摘要，含三项改进与分项验证说明。
- [LightDepth](https://openaccess.thecvf.com/content/ICCV2023/html/Rodriguez-Puigvert_LightDepth_Single-View_Depth_Self-Supervision_from_Illumination_Decline_ICCV_2023_paper.html)：官方摘要。
- [PPSNet](https://pmc.ncbi.nlm.nih.gov/articles/PMC12994385/)：摘要与可见贡献段落；既有三题研习示范保留之前核读记录。
- [End2Reg](https://papers.miccai.org/miccai-2026/0345-Paper1921.html)：官方摘要。
- [LightGlue](https://openaccess.thecvf.com/content/ICCV2023/html/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.html)：官方摘要。


本轮全文重写与叙事、方法、证据归并见 [来源与后台编研记录](../../../literature/notes/20261124_endoscopic_imaging_foundations.md)。覆盖状态不因正文完成而自动提升。

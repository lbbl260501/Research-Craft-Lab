# 主张与证据定位

本表记录作者的核心机制与原文证据位置，支持层级为“来源已核查，未独立复现”。对本项目的医学迁移没有实验支持，均见各卡中的待验证提问。不存在本地结果、临床效果或新颖性结论。

| 来源ID | 需要核查的解释 | 原文证据位置 | 原文边界 |
| --- | --- | --- | --- |
| [IS01-ENDODAC](papers/endodac.md) | 在少数据和未知内参条件下，以参数高效适配保留通用深度知识，并联合学习深度、位姿和内参。 | [实际核读正文](https://papers.miccai.org/miccai-2024/paper/0225_paper.pdf)：Table 1比较给定/估计内参与零样本/微调基础模型；Table 2检查适配模块。 | 逐帧median scaling不证明绝对尺度可靠；Any Camera不代表覆盖所有设备术式；根许可未核实。 |
| [IS01-ENDODAV](papers/endodav.md) | 将单帧深度适配推进为序列一致性问题，结合投影约束和重叠片段深度对齐。 | [实际核读正文](https://papers.miccai.org/miccai-2025/paper/1355_paper.pdf)：Table 2的投影损失×推理对齐四组合消融；§3.1整段统一尺度/偏移对齐的评价协议。 | 不能将表中重训的EndoDAC结果与其原文直接横比；Hamlyn缺少TAE；文档薄弱且未本地运行。 |
| [IS01-ENDOSURF](papers/endosurf.md) | 分离形变、SDF几何与外观，将实体表面目标写入表示和优化。 | [实际核读作者版](https://arxiv.org/html/2307.11307v2)：Table 1同时评价图像、深度和点云距离；Figs.3–4展示外观与表面质量并非等价。 | 把深度、掩膜和投影矩阵视为已提供；单场景拟合不是跨病例泛化；嵌套代码读取受限，未实现审计。 |
| [IS01-DEFORM3DGS](papers/deform3dgs.md) | 以可学习局部时间基函数兼顾形变表达和计算，并用运动感知点融合改善初始化。 | [实际核读作者版](https://arxiv.org/html/2405.17835v1)：§3.3保持流程不变替换FDM为Fourier/Polynomial或HexPlane，配合等训练时间和初始化消融。 | 固定视角短片及已知深度/掩膜/相机前提；渲染指标不证明毫米级几何；训练计时不等于端到端成本；研究用途限制许可。 |
| [IS01-TRACK2MAP](papers/track2map.md) | 利用跟踪锚点初始化形变，并按运动证据门控位姿更新，避免组织运动被错误吸收为相机漂移。 | [实际核读正文](https://papers.miccai.org/miccai-2026/paper/2834_paper.pdf)：Table 3在轻/重先验噪声下去掉门控；Tables 1–2补充不同先验条件的重建和ATE/RPE。 | 约6秒/帧非实时；主要一个数据集；门控可能在轴向运动、整体组织运动、遮挡、弱纹理与跟踪失败时失效；许可待核。 |
| [IS01-END2REG](papers/end2reg.md) | 由最终配准目标学习中间分割，让中间任务服从终端任务需求。 | [实际核读作者版](https://arxiv.org/html/2512.13402v2)：§3.2：同架构联合与分步训练消融；Tables 1–2 分别看配准和任务相关分割。 | 无分割标签不等于无配准监督；SpineAlign 的粗真值不支持临床导航精度结论。 |
| [IS01-LIGHTGLUE](papers/lightglue.md) | 把固定计算改为随输入难度自适应的计算：中间层预测稳定后提前结束，并移除高置信不可匹配点。 | [实际核读正文](https://openaccess.thecvf.com/content/ICCV2023/papers/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.pdf)：原文§3.3、§3.5及Table 6将图像对难度、停止层数与速度联系起来，并配合精度—延迟分析。 | 低纹理与反光下的错误自信可能损害提前退出；匹配稳定度不能解释成几何真值置信度或临床安全概率；医学迁移未验证。 |
| [IS01-ROMA](papers/roma.md) | 把粗匹配的鲁棒性与细定位的精度需求分开：冻结DINOv2粗特征、专门细特征、粗尺度候选概率与局部鲁棒回归。 | [实际核读作者版](https://arxiv.org/pdf/2305.15404v2)：作者版Table 1比较冻结特征，Table 2逐步消融特征共享、细特征、解码器与损失；CVF补充§I明确采样继承。 | 自然场景收益不证明手术迁移有效；反光、同步误差与跨时刻形变需分开诊断，组织形变本身不破坏同步标定双视图的瞬时极线约束。 |
| [IS01-TAPIR](papers/tapir.md) | 用逐帧全局匹配恢复候选，再以局部时空信息精化轨迹和特征，结合不确定性估计处理全局恢复与局部定位的互补失败。 | [实际核读作者版](https://arxiv.org/pdf/2306.08637v2)：§5.3 Table 5设置Chain-Free PIPs和Simple Combination，Table 6逐一移除组件，检验收益是否超出直接拼接。 | 切割造成表面点身份或拓扑变化不等于普通遮挡；在线试验不能借用未来帧；模型不确定性未建立临床安全含义，医学迁移未验证。 |
| [IS01-DUST3R](papers/dust3r.md) | 直接预测两图像在共同参考系中的点图，再由该表示恢复相机、深度与对应等量，改变串联求解的前置依赖。 | [实际核读作者版](https://arxiv.org/html/2312.14132v3)：§3.1明确共同参考系点图；同一模型检验多类几何任务，§4.6消融预训练/分辨率，§4.5同时报告与专用已知相机MVS的精度边界。 | 无输入标定不等于标定无价值；尺度、动态、反光及医学域外先验仍需验证，视觉上平滑的点云不是毫米级真值。 |
| [IS01-MONST3R](papers/monst3r.md) | 保留DUSt3R点图但赋予逐时刻含义，以动态数据微调解码器和头，再以视频全局优化整合几何。 | [实际核读正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/ce1710ff5b66f89b0d707bf1ec2850bf-Paper-Conference.pdf)：Fig.2及§3.1检查静态模型与真值动态掩码补救，Table 5分别改变数据、微调范围和优化损失，形成比只换网络更直接的对照。 | 长遮挡、域外输入与动态内参仍有限制；自然/驾驶动态数据不验证组织力学，也不能直接支持实时手术导航有效性。 |
| [IS01-DPVO](papers/dpvo.md) | 用保留局部上下文的稀疏图像块、循环时序更新和可微束调整，重新分配对应计算预算。 | [实际核读正文](https://papers.neurips.cc/paper_files/paper/2023/file/7ac484b0f1a1719ad5be9aa8c8455fbb-Paper-Conference.pdf)：Fig. 6 分别比较点/块、更新算子组件及采样策略，并结合 Fig. 7 检查效率；避免仅依赖最终 ATE。 | 静态几何和单目尺度需与组织形变区别；当前仓库还含 2024 DPV-SLAM，需锁定 commit 和功能。医学采样迁移未验证，最近邻与朴素强基线待查。 |
| [IS01-BUNDLESDF](papers/bundlesdf.md) | 在线位姿图与神经对象场借历史帧池互相修正，以紧凑视角记忆和混合 SDF 处理观测不可靠性。 | [实际核读作者版](https://arxiv.org/html/2303.14158v1)：Table 4 的对象场替换、紧凑记忆池及混合 SDF 消融，有助于区别机制收益与额外计算；位姿和重建指标分开评价。 | 要求刚体和有效深度；多种干扰叠加、对称性和深度失效可导致失败。不能直接用于软组织；XMem 集成有缺口。迁移提问尚未验证。 |
| [IS01-ANY6D](papers/any6d.md) | 以完整生成形状补充低重叠观测，再联合修正尺度、轴向和位姿，将生成表示接入渲染比较。 | [实际核读正文](https://openaccess.thecvf.com/content/CVPR2025/papers/Lee_Any6D_Model-free_6D_Pose_Estimation_of_Novel_Objects_CVPR_2025_paper.pdf)：Fig. 2 与 Table 6 对应粗尺度、细化、轴向对齐及形状对照；应与 Sec. 4.3 的真值 masks 设置一起解读。 | 初始生成形状错误且未更新形状；真值掩码实验不代表完整系统可靠。医学迁移限于有独立实测验证的刚体研究，最近邻和强基线仍待查。 |

每篇实际核读范围和版本记录在论文卡及 [索引](papers.json)。证据位置相对于所读版本；作者修订版不自动等同于会议最终版。

进一步将机制写成自己的论文贡献前，遵守 [方法谱系审查](../../../docs/METHOD_GENEALOGY_PROTOCOL.md)，并补齐目标领域最近邻及能区分竞争解释的实测对照。

[返回总览](README.md)

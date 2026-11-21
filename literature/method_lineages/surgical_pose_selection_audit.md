# iMED 手术相对位姿：方法谱系与候选选题负面审查

日期：2026-11-21；状态：初步文献查新/可行性预审，**不是创新性结论或已运行实验**。来源为会议官方论文摘要、正式论文页面及部分补充材料；未宣称通读全部方法代码。

## 现象描述必须收紧

iMED（Bonilla 等，arXiv 2026-11-03）比较了不同匹配和位姿估计模型。不同模型的匹配数量、旋转误差与时间漂移排序不完全一致。但 RoMa、GIM+LightGlue 同时在网络、匹配分布、置信度和采样策略上不同；**不能从跨模型结果推出“更多匹配点本身导致更大位姿抖动”**。

可发表问题目前尚不存在。真正需做的是同一匹配器、同等数量、同估计器下的控制实验，验证几何覆盖率、时间相关性、标定与同步是否解释了失效。

官方来源：[iMED arXiv](https://arxiv.org/abs/2611.04755)；[iMED Challenge](https://imed-challenge.github.io/)。

## 方法谱系（重要：哪些早就有人做过）

| 源头/节点 | 原始思想或明确已发表方法 | 对候选工作的限制 |
| --- | --- | --- |
| [SuperGlue, CVPR 2020](https://openaccess.thecvf.com/content_CVPR_2020/html/Sarlin_SuperGlue_Learning_Feature_Matching_With_Graph_Neural_Networks_CVPR_2020_paper.html) | GNN + 注意力 + 可微最优传输匹配局部特征 | 学习匹配/可拒匹配点不新 |
| [LightGlue, ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.html) | 重新设计 SuperGlue 的匹配过程，随难度自适应计算 | 用 LightGlue 只是一个继承来的强基线 |
| [DKM, CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Edstedt_DKM_Dense_Kernelized_Feature_Matching_for_Geometry_Estimation_CVPR_2023_paper.html) | 稠密匹配、置信度与 **balanced sampling** | 空间/概率均衡抽点已有先例 |
| [RoMa, CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Edstedt_RoMa_Robust_Dense_Feature_Matching_CVPR_2024_paper.html) | DINOv2 粗特征 + CNN 精特征与匹配器；[官方补充材料 §I](https://openaccess.thecvf.com/content/CVPR2024/supplemental/Edstedt_RoMa_Robust_Dense_CVPR_2024_supplemental.pdf) 明确沿袭 DKM balanced sampling | 不能把其已有采样包装成我们的创新 |
| [RANSAC, 1981](https://doi.org/10.1145/358669.358692) | 在大量离群值中做稳健模型拟合 | 共识采样是经典原理 |
| [MAGSAC, CVPR 2019](https://openaccess.thecvf.com/content_CVPR_2019/html/Barath_MAGSAC_Marginalizing_Sample_Consensus_CVPR_2019_paper.html) | 边缘化噪声尺度而非依赖固定阈值 | 稳健拟合的尺度处理已有 |
| [MAGSAC++, CVPR 2020](https://openaccess.thecvf.com/content_CVPR_2020/html/Barath_MAGSAC_a_Fast_Reliable_and_Accurate_Robust_Estimator_CVPR_2020_paper.html) | 噪声尺度边缘化的重加权模型优化、P-NAPSAC | 选点+鲁棒优化组合不天然有新意 |
| [Good Feature Selection, IROS 2018](https://doi.org/10.1109/IROS.2018.8593641) | Max-logDet 引导 VO/VSLAM 特征选择 | Fisher/log-det 选点并不新 |
| [Good Feature Matching, T-RO 2020](https://doi.org/10.1109/TRO.2020.2964138) | Max-logDet 与匹配延迟、精度的综合优化 | 精度与计算预算的权衡已有 |
| [Balancing the Budget, RA-L 2022](https://ora.ox.ac.uk/objects/uuid:9a902291-4cd2-4a16-a0fc-75ccc3c6b368) | 多相机 VIO 的跨相机特征跟踪与子矩阵选择 | 多相机预算分配也有先例 |
| [DyEndoVO, IJCARS 2025/2026](https://doi.org/10.1007/s11548-025-03549-0) | 手术动态区域感知 + 加权位姿优化 | 不能声称“手术动态权重”未研究 |
| [RVO-MIS, MIDL 2026](https://proceedings.mlr.press/v315/wang26b.html) | SIFT+LightGlue + MSAC 的手术视觉里程计 | 强近邻，虽然不等同于双内窥镜相对位姿 |

## 拟引入的方法：只取思想，不盲目拼装

- **可借鉴思想 A：** 匹配的几何互补性可能比数量更重要。现有 DKM/RoMa 与机器人 VO 已有相近技术，因此首先作为强基线，而不是新方法。
- **可借鉴思想 B：** 用状态估计的观测信息量分析最重要的任务参数。log-det、Fisher 信息与 Schur 补是通用已有工具；若要构成贡献，须找到手术观察条件中特定的干扰变量和可验证失效。
- **可借鉴思想 C：** 通过动态/时间证据筛除错误匹配并做估计。DyEndoVO、RVO-MIS 已涉足相近任务；必须对比它们的实际输入、相机运动模型与评价对象。

**几何边界：** 同步标定双相机对同一时刻组织点的极线约束依然成立，即使组织正在变形。不能将“软组织变形”本身写为同步两视图极线不成立的理由。跨时刻对应、时间不同步、动态外参、镜面反射或错误匹配应独立诊断。

## 下一轮：必须先做的四组否定性实验

| 机制假设 | 必须控制 | 应比较 | 若什么情况发生就否定 |
| --- | --- | --- | --- |
| 匹配冗余引起抖动 | 同一个匹配器、同 K、同估计器、同真值协议 | 随机采样 vs DKM/RoMa 原采样 vs 简单空间均匀采样 | 统一这些变量后现象不再存在 |
| 信息分布比数量重要 | 同 K 和内点率，校准/噪声一致 | 空间覆盖、信息矩阵与旋转误差关联 | 控制混杂后信息指标不解释误差 |
| 帧间共识有额外价值 | 同窗口长度、计算预算、外参不变条件 | 单帧 vs 均衡多帧 vs 已有时序处理 | 优势仅来自更多样本或后验平滑 |
| 同步或标定问题主导 | 同匹配器与基线，真实参考真值可信 | 时间戳、标定、相机运动与错误分层 | 失效与声称的几何机制无关 |

如果某组实验解释为已有技术足以解决问题，则**放弃原创方法叙事**，记录结论并另找现象。不预设一定做信息矩阵新损失函数。

## 阶段结论

现有证据只支持“有值得调查的跨模型表现差异”。**不能**支持“匹配越多导致不稳定”的因果结论，也不能支持“均衡采样 + D-opt + MAGSAC++”具有算法创新性。下一步先复核原论文表与样本，再判断是否值得选择该题。
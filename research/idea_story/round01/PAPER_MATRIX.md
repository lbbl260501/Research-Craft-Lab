# 第一轮论文总表

核验：2026-11-21。共14篇主会论文，源码均有实际实现；7篇主仓库代码为MIT/Apache-2.0，5篇含非商业等限制，2篇许可待核。权重、依赖与数据分别核查。全部未运行。

研究切口是本项目对论文的概括；具体原文证据、阅读版本与边界见各卡。阅读优先不代表已经验证低成本可复现。

## 医学与手术视觉

| 论文与会场 | 研究切口 | 作者代码及开放层 | 阅读角色 |
| --- | --- | --- | --- |
| [EndoDAC](papers/endodac.md) · [MICCAI 2024](https://papers.miccai.org/miccai-2024/272-Paper0225.html) | 在少数据和未知内参条件下，以参数高效适配保留通用深度知识，并联合学习深度、位姿和内参。 | [代码](https://github.com/BeileiCui/EndoDAC) · 许可待核观察项 | 优先 |
| [EndoDAV](papers/endodav.md) · [MICCAI 2025](https://papers.miccai.org/miccai-2025/0288-Paper1355.html) | 将单帧深度适配推进为序列一致性问题，结合投影约束和重叠片段深度对齐。 | [代码](https://github.com/Zanue/EndoDAV) · 开源核心 | 优先 |
| [EndoSurf](papers/endosurf.md) · [MICCAI 2023](https://conferences.miccai.org/2023/files/downloads/MICCAI2023-Program-Book.pdf) | 分离形变、SDF几何与外观，将实体表面目标写入表示和优化。 | [代码](https://github.com/Ruyi-Zha/endosurf) · 开源核心 | 参照 |
| [Deform3DGS](papers/deform3dgs.md) · [MICCAI 2024](https://papers.miccai.org/miccai-2024/206-Paper3887.html) | 以可学习局部时间基函数兼顾形变表达和计算，并用运动感知点融合改善初始化。 | [代码](https://github.com/jinlab-imvr/Deform3DGS) · 受限源码参照 | 优先 |
| [Track2Map](papers/track2map.md) · [MICCAI 2026](https://papers.miccai.org/miccai-2026/1083-Paper2834.html) | 利用跟踪锚点初始化形变，并按运动证据门控位姿更新，避免组织运动被错误吸收为相机漂移。 | [代码](https://github.com/styufo/Track2Map) · 许可待核观察项 | 优先 |
| [End2Reg](papers/end2reg.md) · [MICCAI 2026](https://papers.miccai.org/miccai-2026/0345-Paper1921.html) | 由最终配准目标学习中间分割，让中间任务服从终端任务需求。 | [代码](https://github.com/lorenzopettinari/End2Reg) · 开源核心 | 优先 |

## 通用视觉方法

| 论文与会场 | 研究切口 | 作者代码及开放层 | 阅读角色 |
| --- | --- | --- | --- |
| [LightGlue](papers/lightglue.md) · [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Lindenberger_LightGlue_Local_Feature_Matching_at_Light_Speed_ICCV_2023_paper.html) | 把固定计算改为随输入难度自适应的计算：中间层预测稳定后提前结束，并移除高置信不可匹配点。 | [代码](https://github.com/cvg/LightGlue) · 开源核心 | 优先 |
| [RoMa](papers/roma.md) · [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Edstedt_RoMa_Robust_Dense_Feature_Matching_CVPR_2024_paper.html) | 把粗匹配的鲁棒性与细定位的精度需求分开：冻结DINOv2粗特征、专门细特征、粗尺度候选概率与局部鲁棒回归。 | [代码](https://github.com/Parskatt/RoMa) · 开源核心 | 参照 |
| [TAPIR](papers/tapir.md) · [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Doersch_TAPIR_Tracking_Any_Point_with_Per-Frame_Initialization_and_Temporal_Refinement_ICCV_2023_paper.html) | 用逐帧全局匹配恢复候选，再以局部时空信息精化轨迹和特征，结合不确定性估计处理全局恢复与局部定位的互补失败。 | [代码](https://github.com/google-deepmind/tapnet) · 开源核心 | 参照 |
| [DUSt3R](papers/dust3r.md) · [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_DUSt3R_Geometric_3D_Vision_Made_Easy_CVPR_2024_paper.html) | 直接预测两图像在共同参考系中的点图，再由该表示恢复相机、深度与对应等量，改变串联求解的前置依赖。 | [代码](https://github.com/naver/dust3r) · 受限源码参照 | 参照 |
| [MonST3R](papers/monst3r.md) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ce1710ff5b66f89b0d707bf1ec2850bf-Abstract-Conference.html) | 保留DUSt3R点图但赋予逐时刻含义，以动态数据微调解码器和头，再以视频全局优化整合几何。 | [代码](https://github.com/Junyi42/monst3r) · 受限源码参照 | 参照 |

## 几何与机器人方法

| 论文与会场 | 研究切口 | 作者代码及开放层 | 阅读角色 |
| --- | --- | --- | --- |
| [DPVO](papers/dpvo.md) · [NeurIPS 2023](https://papers.neurips.cc/paper_files/paper/2023/hash/7ac484b0f1a1719ad5be9aa8c8455fbb-Abstract-Conference.html) | 用保留局部上下文的稀疏图像块、循环时序更新和可微束调整，重新分配对应计算预算。 | [代码](https://github.com/princeton-vl/DPVO) · 开源核心 | 优先 |
| [BundleSDF](papers/bundlesdf.md) · [CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Wen_BundleSDF_Neural_6-DoF_Tracking_and_3D_Reconstruction_of_Unknown_Objects_CVPR_2023_paper.html) | 在线位姿图与神经对象场借历史帧池互相修正，以紧凑视角记忆和混合 SDF 处理观测不可靠性。 | [代码](https://github.com/NVlabs/BundleSDF) · 受限源码参照 | 参照 |
| [Any6D](papers/any6d.md) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Lee_Any6D_Model-free_6D_Pose_Estimation_of_Novel_Objects_CVPR_2025_paper.html) | 以完整生成形状补充低重叠观测，再联合修正尺度、轴向和位姿，将生成表示接入渲染比较。 | [代码](https://github.com/taeyeopl/Any6D) · 受限源码参照 | 参照 |

## 复用前必须看清的前提

| 论文 | 权重与数据状态 | 资源与边界 |
| --- | --- | --- |
| EndoDAC | README提供Depth Anything预训练与结果权重链接；未下载验证。 SCARED训练、Hamlyn外部验证；需按官方条件取得数据并沿参考流程准备，非仓库内即用数据。 | 论文报告RTX 3090、20 epochs，DepthNet约1.6M可训练参数；该数值不是总显存或端到端资源需求。 |
| EndoDAV | README声明已发布代码和模型权重，仓库有ckpts目录；未下载或校验全部权重。 SCARED按24/3/8视频序列划分；Hamlyn21序列验证，后者无位姿标注而未报告TAE；数据需另行取得。 | 论文报告RTX 3090、ViT-S、16帧训练序列、20 epochs，约0.19M可训练参数；README提示代码仍在整理。 |
| EndoSurf | README给出模型权重入口及下载说明；未下载校验。 ENDONERF和SCARED；需要预先提供深度、前景/器械掩膜和投影矩阵，数据按各自规则申请准备。 | 作者正文报告单RTX 3090、每场景100K迭代约9小时；适合小规模几何参照而非最快启动实验。 |
| Deform3DGS | 场景级优化方法；本轮未确认独立发布的场景检查点，未运行训练。 论文用EndoNeRF六片段和StereoMIS三段4–5秒短片；README为两个EndoNeRF示例给入口，完整六段获取性待核；需深度、掩膜和相机参数，StereoMIS转换脚本仅支持固定视角。 | 论文报告单RTX A5000、3000 iterations、特定EndoNeRF设置约64秒训练；不含本轮核验的端到端预处理成本。 |
| Track2Map | 复用CoTracker3在线权重与FoundationStereo权重，README给下载或依赖入口；未验证全部链接可下载。 主要在StereoMIS验证；README给StereoMIS Tracking入口，主设置需双目、立体深度及相关标定和掩膜。 | 论文报告Tesla V100，当前约6秒/帧；online并非实时，依赖整合和逐帧优化负担需计入。 |
| End2Reg | 未确认可直接下载的预训练检查点；未下载或运行。 官方指向 SpineDepth / SpineAlign；SpineAlign 仅粗对齐，完整下载与使用条件尚未逐项验证。 | 作者 arXiv v2 §3.1 报告 RTX 5090 32 GB；最低硬件和总训练时长未核实。当前仓库优化实现与论文计时不能混用。 |
| LightGlue | 作者仓库公开LightGlue预训练权重与加载入口；本轮未下载、校验或实际加载。 完整训练包括合成单应预训练和MegaDepth微调，官方训练入口指向Glue Factory；数据须另行取得并核对条款。 | 可先复用权重比较固定与自适应计算；原文说明用检查点和混合精度在24GB GPU容纳32图像对，不等于完整训练总成本或本地最低配置已验证。 |
| RoMa | 直接读取作者model_zoo/__init__.py，确认roma_outdoor.pth、roma_indoor.pth及DINOv2公开下载入口；未下载或测试加载。 完整训练依赖MegaDepth、ScanNet及DKM预处理说明；本轮未取得或检查数据包。 | 作者训练示例使用四进程torchrun，这不是最低硬件保证；冻结DINOv2降低适配负担，但依赖其上游训练。仓库明确当前实现与原始实验代码有差异，复现需固定版本。 |
| TAPIR | 作者仓库提供TAPIR的JAX/PyTorch权重与配置入口；须与后续BootsTAPIR、TAPNext分开；本轮未下载或运行。 官方训练基于Kubric及移动相机版本；TAP-Vid用于评价。官方JAX训练与第三方PyTorch训练实现须区分，数据未下载。 | 原文实验训练使用64 TPU-v3 cores；复用公开权重适合第一轮，完整重训不能称作低成本。标准全视频与在线模型的未来帧条件不同。 |
| DUSt3R | 作者提供224/512分辨率及不同预测头的三类预训练检查点和Hugging Face加载入口；本轮未下载或加载。 完整训练涉及多个公共数据集，用户须各自下载、同意条款并预处理；本轮只记录入口。 | 公开检查点使用ViT-L编码器与ViT-B解码器；依赖CroCo预训练和多数据集训练，第一轮适合复用权重与分析表示，不承诺从零训练。 |
| MonST3R | 作者提供Google Drive与Hugging Face微调权重；Hugging Face模型卡许可已核对；本轮未下载、加载或运行。 论文微调使用具深度和相机位姿的PointOdyssey、TartanAir、Spring、Waymo；各自获取和使用条款需核对，未下载数据。 | 正式论文报告25轮、每轮20000图像对的微调，用2×RTX6000 48GB约一天；这是已有DUSt3R后的适配成本，不是从零成本。 |
| DPVO | 官方 README 和下载脚本提供预训练模型入口；本轮未下载或校验权重。 论文使用 TartanAir 监督训练；仓库有多数据集评估入口。全部训练数据的体积、获取和许可未独立审计。 | 论文 Sec. 3.2 报告单 RTX 3090、240k 步、约 3.5 天；未复现。README 约 2 GB 是模型与示例包，非全部训练数据。 |
| BundleSDF | README 提供 LoFTR 和分割模型权重入口；未下载验证。XMem 在线分割未随库集成，须另行接入。 对象场针对当前 RGB-D 视频在线优化；公开说明提供 HO3D 和示例数据入口。LoFTR/XMem 上游训练数据未全面审计。 | 作者附录 B 报告 i9-10980XE 与单 RTX 3090，在线线程约 10.2 Hz，后台对象场另行迭代；本轮未运行或测量。 |
| Any6D | 官方 README 提供 FoundationPose、SAM2、InstantMesh 权重和预处理 anchor 结果入口；未下载或校验。 官方仓库有 HO3D anchor/query 路径。论文多个数据集使用真值 masks；基础模型原始训练数据未全面审计。 | 适合从已发布权重检查尺寸/位姿接口；峰值显存、anchor 初始化和 query 延迟待测，不能据此推断上游模型重训成本。 |

上述硬件和耗时来自作者报告或仓库说明，非本轮实测，也不是最低配置承诺。许可分类只对应主仓库代码；例如RoMa代码MIT并不解决其权重独立授权问题。

默认分支在核验日的提交已经记录在 [papers.json](papers.json)，方便追踪后续变化；这些提交未被当作已复现的论文版本。

[重点案例](CASEBOOK.md) · [证据定位](EVIDENCE_MAP.md) · [BibTeX](references.bib) · [返回总览](README.md)

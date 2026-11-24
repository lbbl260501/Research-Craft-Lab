# 当前状态

更新：2026-11-24（Asia/Shanghai）。阶段：v3.2，题目驱动规范已确立，沿用既有四知识域与研究候选。

## 2026-11-24：材料型简答与开放题规则及示范题

- 根据用户反馈，将默认作答模式明确为**材料型简答题/开放题**：背景情境 + 精确资料 + 3–5道递进问题；不再默认设计选择题、表格填空、复选框或网页交互。学习者在聊天中作答，助手批改与追问；GitHub保存静态Markdown题面。
- 新增示范题[SV-001｜光度残差能否可靠反映几何误差？](../problems/surgical_vision/SV-001-photometric-residual-reliability.md)。优化了原题的关键概念：区分多视图光度重投影残差与LightDepth单视图光度渲染残差；加入EndoMapper光度模型、C3VDv2真值来源及debris视频标签边界。
- 网页核查确认：EndoMapper为真实人体内窥镜视频与光度/几何标定资料，但无稠密逐像素几何真值；C3VDv2只有169段刚性体模视频提供逐像素GT，15段形变和8段模拟筛查视频无逐像素GT；v3 debris视频的GT继承自clean版本，不包含新增debris的几何变化。实验题必须处理这些边界。
- SV-001仅为教学题型示范，未建立正式研究项目、未下载数据、未运行实验，也不预设论文切口或新方法。医学影像生成的广覆盖学习材料仍然保留。

## 2026-11-24：正式学习页面与GitHub渲染

- 新增[第1课《医学影像生成的任务谱系》](../problems/medical_image_generation/lessons/01_task_taxonomy.md)，包含两份指定阅读材料、统一数据集卡、任务概念、3道递进练习与提交验收要求。
- 正式课程现在保存为仓库Markdown，由GitHub文件页直接渲染；课程目录已链接。聊天作为答疑、批改与补充材料入口，不再代替正式学习页面。
- 仓库为私有仓库，未启用或发布GitHub Pages。Quarto仍为骨架，尚未运行渲染。这样避免为阅读方便而意外公开私有内容。
- 当前学习者尚未提交第1课答案；没有数据下载、代码运行或模型实验。

## 2026-11-24：单一主数据集与按需材料补全

- 将医学影像生成题库的默认实操数据明确为[MSD Task05 Prostate](../literature/datasets/MSD_TASK05_PROSTATE.md)：约240MB公开包、48个3D多参数MRI（32带训练区域标签、16无公开测试标签）、T2与ADC双通道，按MSD数据许可CC BY-SA 4.0使用。已核查官方资料但**尚未下载、核对原始dataset.json、运行数据或训练模型**。
- [九专题统一练习映射](../problems/medical_image_generation/DATASET_PRACTICUM.md)：一套数据覆盖大部分需要真实影像的题型，CT/PET真实成像、病灶真值、真实k-space等仍需文献或玩具数据，不能以本数据冒充。
- 按用户授权新增[材料不足时的请求协议](EVIDENCE_PROTOCOL.md#当资料只能读取到摘要或局部时)和[材料补全清单](../literature/MATERIAL_REQUESTS.md)。先合法检索可用论文全文，确需方法/公式/附录时可请求用户提供有权使用的指定章节或截图；当前不要求批量提交资料。
- 本轮只做默认数据、题组映射和协作规则，不改变原72题广度，不创建研究track或决定论文切口，也没有新实验结果。

## 2026-11-24：医学影像生成广覆盖材料题库（新执行优先级）

- 按用户最新要求，**先广泛材料和题目，不提前锁定论文切口**：新增[九专题72道分类题](../problems/medical_image_generation/README.md)，涵盖生成任务史、VAE/GAN、Diffusion、Flow Matching、条件生成与模态转换、生成式重建、2D/3D、评价与低资源技巧。
- 新增[27条资料地图](../literature/notes/20261124_medgen_resource_atlas.md)和[8题示范解答](../solutions/medical_image_generation/STARTER_HINTS.md)，资料以原始论文、2026综述、官方数据集与教学代码为主。绝大多数任务可先无GPU作答；没有强制下载的指定数据集。
- 题组目前**已编写但未作答、未做完整数学审稿、未执行代码与实验**；资料核查层级以页面与摘要为主，不能说27篇都已全文精读。
- 不新建医学影像生成研究track、实验规格、Idea、论文或基金任务。旧项目资产保留但不反向限制当前广泛学习。
- 下一阶段：先试做跨专题的基础与材料题，依据实际答题体验增补分级提示、完整解和必要知识卡，而不是先做大规模研究计划。

## 2026-11-24：工作模式修订（规则落地，不等于题库建成）

- 将 [题目驱动学习与研究产出协议](PROBLEM_DRIVEN_LEARNING.md) 作为新增教研工作的默认规则：真实材料与具体题目优先，教材/论文/数据按需参考；分级提示与答案分离；保留前置知识和方法族索引。
- 允许分类题组及连续科研主线同时建设。论文后台可拆“命题—解题—论证”三题，再跨论文综合整理；前台采用研究史、科学命题、数理方法、实验验证、语言叙事和规范审查等差异化题型。
- 新增 [题库入口](../problems/README.md)、[连续研究轨道入口](../tracks/README.md)、[分级解答入口](../solutions/README.md) 以及两份 [题组](../templates/problem_set.md)、[科研主线](../templates/research_track.md) 模板。
- **尚未新增已验收题目、未执行实验、未得到新的论文结果；不宣称网站/PDF 已构建验收。** 旧讲义、第一至三轮科研 Idea 与历史计划继续保留。
- 下一步优先将现有 [RQ-2026-001](../research/questions/RQ-2026-001-observation-information.md) 和 [EXP-2026-001](../research/experiments/EXP-2026-001-observation-design.md) 改编为小型材料题组，随后围绕 [内窥镜成像基础](../knowledge/biomedical_engineering/surgical_vision/01_endoscopic_imaging_foundations.md) 设计第二个题组。先完成材料来源核验、参考解与评价量规，不预设研究创新或输出数值。
- 原“下一次具体任务”和 [六周期讲义计划](NEXT_PHASE_PLAN.md) 是历史安排，不再作为新默认优先级。未来根据题组表现按需补写奇异值、几何推断等知识卡/讲义。

## 当前执行入口

当前手术视觉研究入口为 [第二轮 12 项候选](../research/idea_story/round02/README.md)。优先准备 SV-01（动态深度保真）、SV-05（有限外部核查）和 SV-09（阶段先验与视觉证据）的最小判别实验；SV-02（动态几何证据有效性）为偏几何的替代优先项。尚未选择正式新课题或执行模型实验。

先读 [下一阶段计划](NEXT_PHASE_PLAN.md)，再按正文与研究问题中的链接接续。本轮采用“从对象与观测到可信解释”作为学习主题，正式新课题尚未选定；不能把研究设计训练当作已经确定的项目或已有实验成果。

## 已完成

- 项目身份与四知识域保持 v3.0 总纲：以论文、基金与个人成长为目标，医学影像与生物医学工程为领域载体。
- 写出两篇原创讲义初稿：[正问题、反问题与可辨识性](../knowledge/math_physical/inverse_problems/01_forward_inverse_identifiability.md)；[浓度不等于通量](../knowledge/life_medicine/biochemistry/01_concentration_flux_observation.md)。两篇均含必要推导、适用条件、练习与实际核读范围。
- 写出 [RQ-2026-001](../research/questions/RQ-2026-001-observation-information.md) 与 [EXP-2026-001](../research/experiments/EXP-2026-001-observation-design.md)：比较重复观测、改变观测方向与先验作用，明确同等预算和分方向评价。
- 建立 [专题核读与证据记录](../literature/notes/20261121_observation_and_mechanism.md)，新增 8 条来源索引与 BibTeX 记录；核读层级保留为相应章节/段落或摘要。
- 更新阅读入口、记号约定与六周期推进安排，给出下一次网页版讨论和本地 Codex 的接续任务。

## 本轮检查与边界

- 完成两篇正文的内部交叉审读，复核解析例子、量纲、练习和同预算信息取舍；修正重复降噪的条件、“绝对通量”的单位范围，以及 Fisher 信息推导所需的高斯假设。
- 已运行仓库检查，检查 UTF-8、必要入口、本地链接与来源索引；BibTeX 已经 Pandoc 解析，8 个键不重复；数值例子另作直接计算核对。
- 没有执行蒙特卡洛、体模或医学实验；没有产生真实前期结果、新颖性结论或投稿完成声明。
- 交付为 Markdown 源稿。Quarto 阅读网站仍是骨架，本轮未完成网站/PDF 渲染排版验收，也未对外部署。
- 未将三本上传教材冒称为全文已读或全文已转写；Lehninger 与扫描版反问题教材的指定章节仍待按需精读。

## 下一次具体任务

1. 推进第二周期，编写《奇异值如何揭示难以观测的方向》：从二维例子进入零空间、小奇异值、误差放大及正则化的取舍；补齐数学核查和来源范围。
2. 生化线继续定位上传 Lehninger 中酶动力学与生物能学的相关原页，先建立电子页/印刷页映射，再形成下一知识单元。
3. 对 Guppy 等动力学通量论文精读方法与关键图表，形成最近邻比较；不把已知主题直接写为研究空白。
4. 已有 BMVC、基金与旧配准讲义保留为可迁入材料。实际采用时先核对源文件、版本和引用，不让当前项目改变长期知识边界。

## 用户当前参与

没有必须补交的资料，也无需现在运行实验。可任选正文一道练习，指出哪个推理步骤仍不清楚，作为后续深度与叙述的反馈；编写工作可继续进行。

## 已有工程与存储状态

2026-11-20 已建立私有仓库、模板、编审规范、检查脚本和 Quarto 骨架；初始化验证见 [SETUP_REPORT](SETUP_REPORT.md)。

存储工具已于 PR #1 合并，包括本地去重、SHA-256、PDF 分卷/恢复、文本诊断与有限页段提取。历史验收：四项本地单元测试通过；94.285 MiB PDF 字节分卷恢复后 SHA-256 一致；51.518 MiB 扫描 PDF 的页分卷通过页数与哈希核对。本轮没有改动或重复验收这些工具。

此前 [Fung §1.6 的知识条目](../knowledge/biomedical_engineering/biomechanics/fung_01_model_experiment.md) 已入库。三本教材的书目与文件质量状态见 [catalog](../literature/books/catalog.md)。

Google Drive 资料根目录及 Sources / Research Attachments / Release Archives 已建立；本轮没有迁移原始教材或新增云账户。Git LFS、Cloudflare R2、Backblaze B2 仍未配置，不能把方案文件当成已开通容量。

旧 ZIP、旧配准讲义与 BMVC/基金文件尚未完成内容迁入审查；[MIGRATION](MIGRATION.md) 保留历史清单。已有文件标识可用于后续取回，不默认要求用户重新上传。

## 2026-11-21：方法谱系与创新性前置审查

- 新增 [方法谱系审查协议](METHOD_GENEALOGY_PROTOCOL.md)、[手术视觉位姿候选负面审查](../literature/method_lineages/surgical_pose_selection_audit.md)、[谱系卡模板](../templates/method_genealogy.md)。
- 查得 DKM/RoMa 已采用 balanced sampling，机器人视觉里 IROS 2018 / T-RO 2020 已使用 log-det 选点；DyEndoVO、RVO-MIS 属直接手术位姿近邻。因此早前提出的 D-opt + 均衡采样 + MAGSAC++ 组合**尚无新颖性依据**。
- iMED 的跨模型表格只能说明性能差异，不足以作匹配数量引起抖动的因果结论。下一步先控制匹配器、K、采样、估计器、相机参考姿态与时间同步，观察现象是否保留。尚未开展上述实验。
- 新科研问题引入任何外部方法前，必须完成 G0 现象复现 / G1 技术源头 / G2 目标领域近邻 / G3 决定性实验四项门槛。现有六周期知识学习路线保持不变，手术视觉为当前研究候选，不反向收缩长期学科边界。

## 2026-11-21：第一轮顶会论文与科研问题底座

- 新增独立入口：[Idea & Story 第一轮](../research/idea_story/round01/README.md)。共14篇主会论文：6篇直接医学/手术视觉、5篇通用视觉、3篇几何/机器人方法；按主仓库代码许可分为7篇开源核心、5篇受限源码参照、2篇许可待核观察项。
- 已形成14张问题叙述卡、五个重点案例、机器可读索引、最小BibTeX书目、主张—证据定位与后续候选。正式出处、源码实体、部分正文/实现和核读版本分别记录；作者仓库当日提交可追溯。
- 本轮是阅读和研究设计资产，没有运行论文代码、下载权重/完整数据、产生医学迁移结果或完成新颖性判断。原始论文PDF、数据和权重没有进入仓库。
- 下一项为EndoDAC→EndoDAV的评价协议对照与问题备忘录，先对齐尺度校正、初始化和视频划分。无需用户现在补交资料。
- 接续已有方法谱系与证据规范，保留此前全部学习与研究分支进度；本案例库不替代具体课题的数据、假设和实验管理。


- 本轮文档检查：仓库现有检查脚本通过（UTF-8、必要入口、本地链接、全局来源索引）；本专题14个稳定ID及卡片路径已核对。完成医学案例交叉审读，收紧领域偏移表述并将证据链接对应到实际阅读版本。检查不包含模型复现或科学结论的独立验证。

## 2026-11-21：手术视觉 Idea 重构（候选，待验证）

- 新增 [IDEA-2026-002：When Inliers Are Not Independent](../research/questions/IDEA-2026-002-correlated-geometric-evidence.md) 和一页式 [Idea Card](../research/questions/IDEA-2026-002-card.md)。
- 将原“匹配点越多越不稳定”修正为谨慎观察：iMED 不同匹配器的 inlier count / ratio 与 temporal drift 排序不一致；跨模型表格不能证明因果。
- 新 Idea：检验 dense correspondences 是否因局部空间/时间相关性而高估独立几何证据；若成立，研究空间块相关残差、block bootstrap 帧级位姿不确定性与序列级共享外参融合。
- 方法谱系明确排除 DKM/RoMa 已有 balanced sampling、CVPR 2023 DNLS-Covs 已有单对应点协方差、MAGSAC++ 已有鲁棒离群处理、IROS/T-RO 已有 log-det 信息选点。拟议新意只可能在“手术动态组织下跨对应相关误差及其对序列级外参估计/不确定性校准的影响”，尚未查新完毕。
- iMED 参考外参来源为 ArUco/PnP/多帧优化，须检查参考不确定度与机械松动；同步双相机下组织形变不自动破坏瞬时极线约束。
- 下一步优先 E0–E3：真值/协议核查、逐帧现象复现、控制 matcher/K/estimator、检验空间块残差相关性。若机制不成立即停止，不训练新网络。

## 2026-11-22：多入口的手术视觉候选池

- 按用户要求，将反常发现放回多种问题生成方式之一，新增 [多入口问题生成协议](IDEA_DISCOVERY_PROTOCOL.md)，修订方法谱系协议的通用路线和 G0，允许从用途、假设、可辨识性、预算、目标冲突与新能力提出可检验候选。
- 实际阅读第一轮案例库与论文总表，结合本轮原始文献检索，写出 [第二轮候选池](../research/idea_story/round02/README.md)：12 项独立问题、近邻、候选假设、最小实验、简单基线、方法来源、数据边界与三条优先叙事。
- 新增 [28 项来源及核读范围](../research/idea_story/round02/SOURCES.md)。近期近邻包括 EndoStreamDepth、GAVIS、Diff2DGS、LIT、ReMeDI、SurgSLOT、SurgCheck、SurgZSD 和直接手术主动学习工作；没有将其已做过的时间一致性、遮挡记忆、重识别、在线纠错或常规主动学习包装为原创。
- 当前科研判断：优先判别 SV-01、SV-05、SV-09；若偏几何与数学可用 SV-02 替换 SV-09。优先级代表首轮验证价值，不代表新颖性或效果已成立。原 IDEA-2026-002 保留为独立候选。
- 本轮只作研究设计，没有运行模型、下载完整视频/权重、产生性能数字、验证单卡吞吐或开展实体实验；不需要用户现在批量下载或补交材料。
- 文档验证：仓库现有检查已通过（UTF-8、入口、本地链接及全局来源索引）；候选章节的 12 个稳定 ID 与专题来源锚点单独核对。该检查不替代科学机制、实验结果或穷尽查新的验证。

## 2026-11-22：手术视觉第三轮候选池（24 项）

- 新增 [24 项手术视觉论文级候选](../research/idea_story/round03/SURGICAL_VISION_IDEA_POOL.md)，覆盖深度/几何、重建/配准、动态场景/SLAM、跟踪/分割、场景理解/基础模型、图像质量、机器人本体视觉。
- 新增 [来源与近邻文献图谱](../research/idea_story/round03/SOURCES_AND_NEAR_NEIGHBORS.md) 与 [首轮筛选板](../research/idea_story/round03/SELECTION_BOARD.md)。
- 本轮调整：不再以“避开已用模块”为选题原则。允许常规技术迁移、成熟组件融合和经典理论重新建模；必须明确新增问题条件/机制/目标/证据，不把组合本身当创新。
- 初步建议并行摸底 SV03-02（光度残差可解释性）、SV03-05（面向配准的重建）、SV03-22（几何保真的图像复原）；同时保留 SV03-01、08、16 等不同风格候选。
- 关键近邻：EndoDAV / EndoDA3 / MMIC-EndoDepth；BridgeSplat / End2Reg；Track2Map / Endo4DGSLAM；BRAIN / LiteTracker / ReSurgSAM2；SurgZSD / ProtoFlow / CAT-SG；SurgClean / LEMON / ATLAS-120k；2026 markerless surgical robot tracking。
- 研究状态：所有候选均为 desk-research idea，尚未运行数据实验，未完成逐项方法谱系全文审查，不代表新颖性已确认。
- 下一步：选择 3 个不同技术风格的候选，各完成最接近工作对照表、数据协议审查和一张可行性实验图；只保留最有证据的一项进入方法设计。

## 2026-11-24：内窥镜视觉知识正文第一单元

- 按 `AGENTS.md`、`MASTER_PLAN.md`、`BOOK_DISTILLATION.md`、`NOTATION_REGISTRY.md` 和 `IDEA_DISCOVERY_PROTOCOL.md` 编写 [《内窥镜视觉的成像基础：从空间投影到可校准观测》](../knowledge/biomedical_engineering/surgical_vision/01_endoscopic_imaging_foundations.md)。
- 正文按对象与观测系统 → 针孔投影 → 单像素反投影射线 → 坐标变换 → 镜头畸变 → 光照/反射/相机响应 → 几何与光度标定 → 后续任务依赖递进；包含推导动机、变量单位、坐标方向、适用条件、三个练习及核对答案。
- 新增 [来源与证据记录](../literature/notes/20261124_endoscopic_imaging_foundations.md)，并更新 source_index.csv、references.bib 和生医工知识入口。网页核读包括 Modrzejewski 2020 光度标定摘要、EndoMapper 光度标定小节与模型式、Melo 2012 内窥镜畸变标定摘要、斜视内窥镜标定研究的摘要/方法说明，以及 2024/2026 两篇综述摘要。未将摘要核读写成全文精读。
- 本文的针孔投影、坐标变换、畸变形式与简化反射模型为经典理论的原创教学推导；明确区分理想模型与内窥镜真实成像条件。公式已作符号、维度和单位检查。
- 未执行设备标定、数据集下载、模型训练或医学实验；未完成图示制作、Quarto/PDF 渲染和最终排版验收。当前状态为 source-checked-draft。
- 下一篇按递进关系写《内窥镜视觉中的几何推断》：从反投影射线开始，推导双目视差、极线约束、三角化，再引入PnP与Bundle Adjustment；不提前罗列网络。

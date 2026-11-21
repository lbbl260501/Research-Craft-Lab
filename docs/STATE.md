# 当前状态

更新：2026-11-21（Asia/Shanghai）。阶段：v3.1，开始连续正文与研究设计建设。

## 当前执行入口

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

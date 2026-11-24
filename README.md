# Research Craft Lab

面向生物医学工程研究者的长期科研成长与科研产出体系。

**问题与材料 → 主动求解与验证 → 科研判断 → 论文、基金与个人成长。**

## 当前默认工作流：题目驱动（2026-11-24）

新工作以**材料题组为主体**：给出可追溯的论文、教材章节、数据或实验现象，再用基础、方法、材料综合与开放科研题驱动学习；通过分级提示和可核查产物逐步推进项目。不再要求先编写完整连续教材。已有知识讲义、文献卡、研究问题与实验规格全部保留。

- [核心协议：题目驱动的科研学习与研究产出](docs/PROBLEM_DRIVEN_LEARNING.md)
- [材料题库入口](problems/README.md) · [分级解答](solutions/README.md) · [连续科研主线](tracks/README.md)
- [题组模板](templates/problem_set.md) · [研究主线模板](templates/research_track.md)
- [首批学习材料：医学影像生成模型 · 9专题72题](problems/medical_image_generation/README.md)，[27条参考资料](literature/notes/20261124_medgen_resource_atlas.md)。
- [统一主数据集：MSD Task05 Prostate，约240MB](literature/datasets/MSD_TASK05_PROSTATE.md)；[一套数据贯穿九专题的练习映射](problems/medical_image_generation/DATASET_PRACTICUM.md)。遇到只可读摘要且确有需要的论文材料，允许[按需请求用户补充](literature/MATERIAL_REQUESTS.md)。
- **当前阶段**：先广泛读材料和分类刷题，暂不筛选论文切口或启动正式研究主线；题目编成不等于已经作答或完成实验。

## 历史进展：正文与研究设计（2026-11-21）

[下一阶段计划](docs/NEXT_PHASE_PLAN.md) 已连接两篇知识正文、来源记录与一个研究设计练习。

- [从测量到解释：正问题、反问题与可辨识性](knowledge/math_physical/inverse_problems/01_forward_inverse_identifiability.md)
- [浓度不等于通量：从生化过程到可观测信号](knowledge/life_medicine/biochemistry/01_concentration_flux_observation.md)
- [研究问题简报](research/questions/RQ-2026-001-observation-information.md) 与 [未执行的实验规格](research/experiments/EXP-2026-001-observation-design.md)

## 从这里开始

1. 阅读 [建设总纲](docs/MASTER_PLAN.md)、[题目驱动协议](docs/PROBLEM_DRIVEN_LEARNING.md) 与 [当前状态](docs/STATE.md)。
2. 按 [知识版图](docs/KNOWLEDGE_SCOPE.md) 保存知识，按 [科研流程](docs/RESEARCH_PIPELINE.md) 推进具体研究。
3. 使用 [模板目录](templates/README.md) 创建问题、文献、实验、论文或基金记录。
4. 修改后运行 `python scripts/check_repo.py`，更新状态并提交 Git。

## 内容入口

| 路径 | 用途 |
| --- | --- |
| [problems](problems/README.md) | 默认前台：材料、分类题组和综合问题 |
| [solutions](solutions/README.md) | 分级提示、参考答案、评分与反馈 |
| [tracks](tracks/README.md) | 贯通多个题组的科研项目训练 |
| [knowledge](knowledge/README.md) | 数学与物质科学、生命科学与医学、计算与智能方法、医学影像与生医工 |
| [literature](literature/README.md) | 书目、实际核读范围、原文位置与证据 |
| [research](research/README.md) | 科学问题、实验设计与真实结果、论文、基金 |
| [publications](publications/README.md) | 从成熟研究资产形成文章与著作 |
| [docs](docs/MASTER_PLAN.md) | 总纲、编审、证据、记号和存储规范 |
| [site](site/README.md) | Quarto 阅读入口；不自动部署 |

## 长期协作

网页版 ChatGPT 用于研究讨论和内容审查；本地 Codex 用于文件维护与工程执行；GitHub 保存版本化研究资产；Google Drive 保存授权原始资料和大型附件。具体连接见 [存储索引](docs/STORAGE_AND_RELEASE.md)。

新聊天可直接使用：

> 阅读 AGENTS.md、docs/STATE.md 和相关专题资料。先检查已有文献与知识资产，再推进当前任务；核验修改，更新 STATE.md，留下下一次可继续的工作。

## 本次初始化范围

2026-11-20 按最近聊天《审查科研教辅体系》v3.0 总纲重建。建立目录、规范、模板、检查脚本和 Quarto 网站骨架。聊天中旧 ZIP、旧讲义及其引用尚未迁入；不把历史聊天中的成果声明作为本次已核验结果。详见 [迁入清单](docs/MIGRATION.md)。

检查：`python scripts/check_repo.py`。

本地预览（需另行安装 Quarto）：`quarto preview site`。

本仓库用于私有科研积累；对外分享前单独审阅要发布的内容。

## 长期资料扩容与书本知识提炼（2026-11-20）

- [多层存储与容量策略](docs/STORAGE_ARCHITECTURE.md)：GitHub/Drive/LFS/对象存储及权限边界。
- [教材高保真知识提炼协议](docs/BOOK_DISTILLATION.md)：原始文件、临时提取、原创知识和科研证据分层。
- [本地 PDF/资产工具](storage/README.md)：SHA-256 去重、48 MiB PDF 分卷、无损校验与页段提取。
- [三本已收到教材的书目与质量状态](literature/books/catalog.md)：仅来源记录，原始 PDF 不入 Git。

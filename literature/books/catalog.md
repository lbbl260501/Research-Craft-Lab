# 已收到教材：书目与提炼状态

更新：2026-11-20。这里只是**来源识别与文本层抽样**，不表示已精读整个教材。原始文件来源授权状态尚未核验，扫描/电子书原文不纳入 Git。

| ID | 教材、版本 | 当前 PDF 页数 | 文件大小 | SHA-256（前16位） | 文字层与状态 |
| --- | --- | ---: | ---: | --- | --- |
| B-LEHNINGER-8 | David L. Nelson, Michael M. Cox, Aaron A. Hoskins, *Lehninger Principles of Biochemistry*, 8th edition (2021) | 6429 | 94.285 MiB | `96442d3ec2ea06fc` | 混合页面；需建立真实书页对应关系与章节索引 |
| B-FUNG-2 | Y. C. Fung, *Biomechanics: Mechanical Properties of Living Tissues*, 2nd edition (1993) | 600 | 28.267 MiB | `9a86d3f6dc33ec9e` | 抽样具有可提取文字；公式和图表仍需校对 |
| B-INVERSE-CN | Jari Kaipio, Erkki Somersalo, *Statistical and Computational Inverse Problems*，中文译本《统计与计算反问题》 | 310 | 51.518 MiB | `34da1d8cb6047288` | 样页无可选文字；扫描件，需按需校读 |

**重点更正：**中文《统计与计算反问题》的实际 PDF 为 310 页，不是 150 页。此前 150 页来自不完整的提取视图，不能用于判断整书完整性。

**使用限制：**上传到会话不表示已授权复制、镜像或公开。来源 ID 表示“用户提供的资料目前可作为个人学习的来源线索”，不表示已同步到 Google Drive、Git LFS 或 R2。后续只提交依据核读建立的**原创、带页码和限制的知识说明**。

先做的知识地图：
- `B-LEHNINGER-8`：化学基础→生物大分子与酶→代谢与能量→信息流和调控（需在原书目录核对）。
- `B-FUNG-2`：组织的连续介质表示→本构方程→血液/细胞/生物软组织→肌肉和骨/软骨力学（需在原书目录核对）。
- `B-INVERSE-CN`：不适定问题→经典正则化→贝叶斯反演→动态/非稳态反演→模型与估计检验（需在原书目录核对）。
## 已建立的原创知识示例

- [Fung §1.6：为什么组织力学不能只从求解微分方程开始？](../../knowledge/biomedical_engineering/biomechanics/fung_01_model_experiment.md)：PDF pp.33–34（书内 pp.11–12），以原文方法链为来源、用原创表述重构研究动机和数学关系。

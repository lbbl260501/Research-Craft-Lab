# 观测与机制专题：核读、推导与证据记录

更新：2026-11-21。关联 [阶段安排](../../docs/NEXT_PHASE_PLAN.md)、[反问题正文](../../knowledge/math_physical/inverse_problems/01_forward_inverse_identifiability.md)、[生化正文](../../knowledge/life_medicine/biochemistry/01_concentration_flux_observation.md)。

## 1. 本次阅读做到了哪里

本轮按具体主张阅读下列资料。部分论文有全文入口，不代表已核读全文。来源记录采用北京时间日期；原始教材没有新增复制到 Git。

| 来源 ID | 题录与正式入口 | 实际核读范围 | 本轮用途与限制 |
| --- | --- | --- | --- |
| L-HANSEN-DIP-CH12 | P. C. Hansen, Discrete Inverse Problems 配套课程：[Chapter 1 and 2](https://www2.imm.dtu.dk/~pcha/DIP/chap12.pdf) | PDF pp.7–11 的残差、病态与适定性说明；作者课程资料，未据页面推定发布日期 | 核对概念；不把课程题目中的概括作为所有反问题的普遍定理 |
| L-HANSEN-DIP-CH4 | 同课程：[Chapter 4](https://www2.imm.dtu.dk/~pcha/DIP/chap4.pdf) | PDF pp.12–13、16–18；p.13 公式图像核对 | Tikhonov 定义与权重约定；正文使用权重 λ，课件使用 λ² |
| P-STUART-2010 | Stuart AM. Inverse problems: A Bayesian perspective. Acta Numerica 19:451–559. [DOI](https://doi.org/10.1017/S0962492910000061)；[公开教学存档](https://web.stanford.edu/class/ee378a/REFS/stuart.pdf) | §2.2 式(2.1)–(2.4)；§2.3 式(2.16)–(2.17)与欠定问题相关段落，书内 pp.457–458、464–466 | 有限维高斯后验公式；不直接外推无限维结论 |
| P-ANTUN-2020 | Antun V et al. On instabilities of deep learning in image reconstruction and the potential costs of AI. PNAS 117:30088–30095. [DOI](https://doi.org/10.1073/pnas.1907377117)；[刊发版](https://pmc.ncbi.nlm.nih.gov/articles/PMC7720232/) | 写作时读 arXiv:1902.05300v1 的 PDF pp.1–3；整合时核对刊发版摘要、引言与 The Instability Test 中微小扰动、局部结构变化说明 | 支持特定测试下的稳定性/结构保真问题；未复现、未核读补充材料，不代表当前全部方法或临床发生率 |
| B-ALBERTS-2002-CATALYSIS | Alberts B, Johnson A, Lewis J, et al. Molecular Biology of the Cell, 4e. [Catalysis and the Use of Energy by Cells](https://www.ncbi.nlm.nih.gov/sites/books/NBK26838/) | 酶降低能垒、自由能变化、浓度影响自由能与平衡点相关小节 | 区分热力学驱动力与动力学；未核读全书 |
| P-YUAN-2008-KFP | Yuan J, Bennett BD, Rabinowitz JD. Kinetic flux profiling for quantitation of cellular metabolic fluxes. Nature Protocols 3:1328–1340. [DOI](https://doi.org/10.1038/nprot.2008.131)；[作者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC2710581/) | Abstract、Introduction、Fig.1 说明、Experimental design；整合时检查 Application and limitations 中 gross/net flux 与上游周转限制 | 支持示踪动态与池大小结合的基本方法；未逐项复核实验操作，不把复杂可逆网络化成单一净通量 |
| P-GUPPY-2025-KFP | Guppy B, Mitchell C, Taylor EB. Parameter Estimation and Identifiability in Kinetic Flux Profiling Models of Metabolism. Bulletin of Mathematical Biology 87:7 (2025); 在线 2024-11-27. [DOI与出版社全文](https://doi.org/10.1007/s11538-024-01386-x) | 题录、摘要、Introduction 与 §1.1；§5 Discussion 和 §4.3.2 相关说明 | 明确动态通量的辨识性与时间尺度已有研究；未完成全方法、全部图表或补充材料的复核 |
| P-PHELPS-1979-FDG | Phelps ME et al. Tomographic measurement of local cerebral glucose metabolic rate in humans with (F-18)2-fluoro-2-deoxy-D-glucose: validation of method. Ann Neurol 6:371–388. [DOI](https://doi.org/10.1002/ana.410060502)；[PubMed](https://pubmed.ncbi.nlm.nih.gov/117743/) | 题录与摘要 | 只支持方法包含区室模型与动力学验证；不据摘要讨论定量参数或当前临床结论 |

来源索引见 [source_index.csv](../source_index.csv)，书目条目见 [references.bib](../references.bib)。可访问的作者资料和正式页面用于核验，不以搜索摘要数量作为知识质量指标。

## 2. 需要保留的来源差异

**数学例子是原创教学组织。** 求和零空间、近重合测量的误差传播、正则化练习、两种预算设计的特征值以及生化单池数值均可在文内推导；没有借用文献中的实验数字作为本项目结果。

**生化知识不能由影像类比替代。** 总浓度、标记比例、周转系数和按体积归一化的通量是不同的量；稳态与热力学平衡也不同。Yuan 的方法在更复杂情况下涉及多条流路，文献所称 gross flux 不能自动当作净通路通量。

**研究问题需要继续缩小。** Guppy 等已有直接相关工作，所以本轮的问题卡是训练材料。最近邻文献查证尚不足以支持新的领域贡献，也没有把作者讨论中的开放方向直接认领为本项目空白。

**教材阅读状态不升级。** 已收到的 Lehninger、Fung 和《统计与计算反问题》保持各自真实的来源状态。本轮没有把书目存在、文本可提取或扫描页数改写为全书已读。Fung 现有 §1.6 提炼条目作为相关入口，原始核读范围不变。

## 3. 推导审查记录

本次内部交叉审查覆盖了两篇正文的模型、符号、条件、量纲、解析解与练习，也检查了问题简报和实验规格的对应关系。这属于内容审查，不是外部同行评议。

| 检查对象 | 已核对内容 | 剩余边界 |
| --- | --- | --- |
| 观测缺失 | 求和矩阵零空间与相同观测分布 | 对象域或可靠约束变化时需重新判断 |
| 噪声放大 | 误差差值除以 δ；独立同方差下 2σ²/δ² | 非独立或异方差时方差表达需改写 |
| 正则与后验 | 惩罚例子的(2,2)解；有限维高斯后验精度与协方差 | 相关先验可间接更新其他方向，不绝对化零空间结论 |
| 观测预算 | R/D 的信息方向、归一化约定和方差取舍 | 两者行范数相同不等于真实仪器成本相同 |
| 生化单池 | u/k 对称性、指数解、半时刻、敏感度极值 | 固定体积、单池、恒定通量、标记输入等假设必要 |
| 数字 | q(0.5)约0.393与0.918；练习中k约0.347，j约1.04 | 教学数字，未运行研究实验 |

审查后补充：重复降噪的噪声条件；固定预算下不同方向的精度取舍；“绝对通量”在本稿中按池体积归一化，若换成物质的量/时间还需体积或总池量。

## 4. 仍待完成

- 后续单元继续核读教材实际章节，特别是扫描版反问题教材的数学符号。
- 对 Guppy 文献开展全文与关键图表精读后，才能进行更细的最近邻比较。
- 若进入实证，先确定具体对象、可用观测、真值及成本，再执行实验规格。
- 本轮交付为 Markdown 源稿；尚未完成 Quarto 网站或 PDF 的渲染排版验收。

以下台账把重要主张与证据类型逐项对应。


两表中的文献编号分别对应各自知识正文的参考资料；来源稳定 ID 见上表。

## 反问题正文的中心主张


| 中心主张 | 本篇支持 | 适用限制 |
|---|---|---|
| 零残差不必然确定对象 | 求和例子的零空间推导 | 依赖指定模型与允许的对象集合 |
| 唯一解可能严重放大观测误差 | 双观测例子的解析误差及方差 | 固定已知 $\delta$；方差式另需独立同方差噪声 |
| 正则化唯一性不同于观测辨识性 | 最小范数解与惩罚例子 | 有可靠额外约束时，可改变可辨识范围 |
| 后验同时依赖观测与先验 | 线性高斯配方、[2] | 协方差已知正定、独立性与模型正确性均是条件 |
| 新观测可区分旧观测的等价解释 | 和与差的精确求解 | 是解析教学例子，未证明真实采集可实施 |
| 学习重建须检查扰动与结构保真 | [3] 的指定测试 | 不代表全部网络、当前技术水平或临床风险统计 |

## 生化正文的中心主张


| 核心主张 | 依据 | 适用条件与限制 |
| --- | --- | --- |
| 浓度的净变化不唯一决定输入和输出 | 本文物料平衡与原创数值反例 | 固定体积、均匀池；复杂系统需扩充平衡方程 |
| 稳态浓度相同可以对应不同周转速度 | 本文 $u/k$ 不变性的解析证明 | 一阶流出教学模型；无真实实验结果 |
| 酶催化影响速率但不改变同一反应的平衡常数 | 文献 2 的指定小节 | 不等于开放系统的稳态浓度不受酶调控影响 |
| 标记动态与池大小可共同用于估计通量 | 文献 1 的基本方法；本文单池推导 | 唯一充分标记输入、充分混合、代谢稳态等假设；无复杂原子映射 |
| 归一化曲线先约束 $j/C_*$，缺少池大小时不能确定绝对通量 | 本文方程中的参数组合 | 已知标记输入且无额外未知参数的最小模型 |
| 采样时间影响速率参数可辨识性 | 本文解析敏感度；文献 3 证明已有相关研究 | 局部敏感度不等于完整最优实验设计，不宣称创新 |
| FDG 信号到代谢解释需要具体模型 | 文献 4 摘要 | 未核读全文，不引申为单一图像指标的机制诊断能力 |

公式与数值检查：已核对量纲、$u/k$ 对称性、指数解与练习结果；本文不包含未经执行的实验结果。若将此稿发展为出版正文，仍需完成统一术语、跨章重复内容和独立学术审读。

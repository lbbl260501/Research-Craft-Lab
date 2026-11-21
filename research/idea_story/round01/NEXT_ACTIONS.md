# 后续候选与下一步

核验日期：2026-11-21。第一轮范围固定为 14 篇，继续建设优先补证据深度。下列候选不计入第一轮条目数，暂缓并不表示质量差或没有公开代码。

## 保留的候选

| 候选 | 已确认与未确认 | 暂缓原因 |
| --- | --- | --- |
| [Free-SurGS，MICCAI 2024](https://papers.miccai.org/miccai-2024/341-Paper1818.html) · [代码](https://github.com/wrld/Free-SurGS) | 正式条目、作者方法/消融、实际代码与 MIT 许可已核验 | 优质备用；先控制位姿/GS重建案例数量。离线重建与实时渲染需分清。 |
| [Endo-FASt3r，MICCAI 2025](https://papers.miccai.org/miccai-2025/0289-Paper4574.html) · [代码](https://github.com/Mona-ShZeinoddin/Endo_FASt3r) | 主会条目与源码存在性已核验；方法证据尚未充分核读 | 适合下一轮衔接通用几何与内镜；先补原文和决定性对照。 |
| [MMIC-EndoDepth，MICCAI 2026](https://papers.miccai.org/miccai-2026/0663-Paper3564.html) | 主会条目与摘要已查到；所指代码链接读取失败 | 不能因此断言没有代码；等待真实实现核验后再纳入。 |
| [SurgicalGaussian，MICCAI 2024](https://papers.miccai.org/miccai-2024/745-Paper3077.html) | 主会条目与项目地址可见，尚未完成源码核验 | 与现有重建案例接近，当前不扩张同类数量。 |
| [SurgicalGS，MICCAI 2025](https://papers.miccai.org/miccai-2025/0883-Paper4585.html) | 摘要有代码指针，页面专门代码字段为 N/A | 字段不一致不等于未开源；尚未继续核查实现。 |
| [AnyLoc](https://github.com/AnyLoc/AnyLoc) | 官方仓库标为 RA-L 2023 | 不把期刊论文记成 ICRA 主会；后续可进入期刊方法库。 |

本轮暂不独立扩展基础模型论文群。DUSt3R/MonST3R、TAPIR 及 Any6D 的依赖，用于学习方法与读取公开权重；其预训练资源不应被计作免费或小规模完整重训。

## 下一项具体工作：深度评价协议对照

围绕 EndoDAC → EndoDAV，先完成一份短研究备忘录：

1. 对齐输入、训练数据划分、基础模型初始化、尺度/偏移校正和时序评价条件。
2. 用概念例子解释逐帧与整段对齐分别容许什么变化；例子若是构造的，明确标为教学示例。
3. 写出三种竞争解释：单帧精度不足、跨帧尺度漂移、推理片段衔接不当。
4. 为每种解释各列一个最小对照，并给出“出现何种结果就放弃该解释”。

验收产物是协议表、问题卡和一段引言逻辑草稿，不提前宣称产生新颖性或实验证据。这一项不需要用户上传新资料。

## 进入代码验证时再做的事

从用户可用数据和设备选择一个入口。通用匹配可从 LightGlue 开始，视觉里程计可从 DPVO 开始；直接内镜视频线可先审 EndoDAV。运行前固定代码提交、权重来源、数据划分和评价口径，尤其区分 DPVO 与当前仓库后加入的 DPV-SLAM、TAPIR 与同库后续模型。

首次验证只需证明环境、输入和指标链能工作，再判断是否复现原论文核心现象。出现失败要保留日志；未解决数据/标定/参考真值问题时，不扩展网络。若涉及实际医学迁移，再由对应课题分支管理数据及实验，避免本案例库代替课题决策。

## 可直接给本地 Codex 的接续指令

> 先读根目录 AGENTS.md、docs/STATE.md、docs/METHOD_GENEALOGY_PROTOCOL.md 和 research/idea_story/round01/README.md。按 NEXT_ACTIONS 的“深度评价协议对照”形成研究备忘录，保留论文版本和证据位置。暂不安装全部14个仓库，不把作者结果写成我们的结果。所有改变放在本案例目录，若需要改公共入口先核对最新主分支并追加。

[返回总览](README.md)

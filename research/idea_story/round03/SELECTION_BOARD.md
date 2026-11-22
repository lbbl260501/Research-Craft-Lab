# Round 03 · Selection Board

## 推荐首轮并行摸底（非最终选题）

| Idea | 为什么保留 | 最小先导实验 | 可能的论文贡献 |
|---|---|---|---|
| SV03-02 光度残差可解释性 | 经典假设 + 内窥镜成像特点，数学切口清楚 | 冻结深度模型，按高光/曝光/低纹理分层分析重投影残差与深度误差 | 条件化几何监督/残差可用性 |
| SV03-05 面向配准的重建 | 任务目标重构，最像一个完整方法论文故事 | 同一重建结果分别评价 novel-view、表面几何与配准误差 | registration-aware representation/objective |
| SV03-22 几何保真的图像复原 | 常规视觉技术可借鉴，明确下游任务 | SurgClean 复原前后在未参与训练的匹配/深度任务上的变化 | task-preserving restoration/evaluation |
| SV03-01 遮挡边界双目深度 | 经典几何问题，单卡可行 | DRENDS 遮挡/边界带误差审计 | occlusion-aware stereo constraint |
| SV03-16 解剖条件交互识别 | 有新 ATLAS 数据，语义与几何联系 | 用 CAT-SG/CholecT50 做 anatomy node counterfactual ablation | anatomy-conditioned relation representation |
| SV03-08 配准质量诊断 | 低计算、易形成可解释评价文章 | 在公开注册数据中分析残差场与独立目标误差 | failure-mode-aware registration QA |

## 选题决策

- 若希望偏几何/数学：优先 SV03-02、05、08。
- 若希望偏通用计算机视觉：优先 SV03-01、14、22。
- 若希望偏多模态/基础模型：优先 SV03-16、17、20。
- 若希望偏机器人本体与空间感知：优先 SV03-09、23，但注意 Track2Map 和 markerless robot tracking 的近邻。

## 首轮不做什么
- 不下载全部 24 个方向的数据。
- 不从头训练视频基础模型。
- 不先搭建一个大一统 surgical world model。
- 不把“模块组合”直接写成贡献。
- 不因有相似论文就自动删除方向。

---
id: "MIG-08"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第8专题 · 影像生成评价与可信性

**训练重点**：客观指标、局部结构、泛化、数据泄漏。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R04**：[Evaluation metrics for synthetic medical imaging（2026）](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)——真实性、保真、分布、临床价值
- **R26**：[Quality Assessment and Model Training Impact of Synthetic Images（JMIR 2026）](https://ai.jmir.org/2026/1/e81472/)——结构、有效性、偏差与下游评估
- **R01**：[Medical image generation using deep learning: a systematic review（2026-11-19）](https://link.springer.com/article/10.1007/s10489-026-07572-9)——模型分家族、数据、指标、任务分类
- **R19**：[MedMNIST / MedMNIST+（官方）](https://medmnist.com/)——18个2D/3D数据集与多分辨率、教学用

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-08-01｜PSNR与强度尺度

**题型**：数理　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)

给定参考4像素[0,0,1,1]，预测[0,0.2,0.8,1]，求MSE与峰值=1时PSNR；如果两图强度整体改标为[0,255]且峰值同步改变，PSNR是否改变？

**交付**：计算过程和尺度解释。

<details><summary>一级提示（可选，先自行作答）</summary>

注明log底数、峰值和MSE定义。

</details>

### MIG-08-02｜SSIM高是否保证病灶保存

**题型**：反例　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)

比较大面积背景完全一致、1%小病灶消失的图像，与背景轻微全局变亮但病灶保留的图像，讨论何种评价更适合目标。

**交付**：指标可能冲突的材料解读。

<details><summary>一级提示（可选，先自行作答）</summary>

无需计算精确SSIM。

</details>

### MIG-08-03｜FID究竟比较什么

**题型**：数理/材料　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)、[R26](https://ai.jmir.org/2026/1/e81472/)

说明FID比较何种特征分布及均值协方差近似；为什么换医学域特征提取器、样本量与resize方式可能改变结论？

**交付**：FID适用条件表。

<details><summary>一级提示（可选，先自行作答）</summary>

不把通用ImageNet特征默认当临床语义。

</details>

### MIG-08-04｜类内质量与类间分布

**题型**：数理/图表　**资源级别**：L0　**材料**：[R26](https://ai.jmir.org/2026/1/e81472/)

一个医学数据集90%正常、10%病灶；生成器1000张全为正常图。若只比较大类外观，为什么可能高估生成质量？如何增加分类/病灶条件的分层报告？

**交付**：分布误导反例和分层指标。

<details><summary>一级提示（可选，先自行作答）</summary>

保证评价与给定类别比例对应。

</details>

### MIG-08-05｜生成样本是否记住训练集

**题型**：材料/规范　**资源级别**：L0　**材料**：[R26](https://ai.jmir.org/2026/1/e81472/)

给定生成样本与最近邻训练图极其相似，但并非字节完全相同。区分精确复制、近复制和合理同分布相似，设计两阶段审查并说明误报来源。

**交付**：去重/近邻审查规则。

<details><summary>一级提示（可选，先自行作答）</summary>

隐私风险不能单凭一项距离分数证实。

</details>

### MIG-08-06｜真实下游任务是否提升

**题型**：实验/材料　**资源级别**：L0　**材料**：[R26](https://ai.jmir.org/2026/1/e81472/)

比较①只用真实数据、②真实+传统增强、③真实+合成数据、④只用合成数据，解释公平性要求和为何同一真实测试集不可参与生成/筛选。

**交付**：四组公平实验表。

<details><summary>一级提示（可选，先自行作答）</summary>

本题只要求设计，不做论文创新判断。

</details>

### MIG-08-07｜数据单位与置信区间

**题型**：数理/统计　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)、[R26](https://ai.jmir.org/2026/1/e81472/)

某测试集有10名患者、每人100张图。比较把1000张图当独立观测与按患者聚合后的不确定度估计。设计可执行的患者级bootstrap纲要。

**交付**：统计单位说明与伪代码。

<details><summary>一级提示（可选，先自行作答）</summary>

不需要实际运行；关注相关样本。

</details>

### MIG-08-08｜主张与证据匹配

**题型**：综合/阅读　**资源级别**：L0　**材料**：[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)、[R26](https://ai.jmir.org/2026/1/e81472/)

阅读两篇2026评价综述的摘要，分别说明“图像真实”“解剖可靠”“隐私安全”“可用于临床”各需要什么层次的证据。判断PSNR/SSIM/FID是否单独足够。

**交付**：主张—证据范围对照表。

<details><summary>一级提示（可选，先自行作答）</summary>

不给任何未验证影像作医疗用途声明。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

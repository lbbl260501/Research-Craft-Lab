---
id: "MIG-04"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第4专题 · Score、SDE与Flow Matching

**训练重点**：连续时间观点和速度场建模。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R11**：[Score-Based Generative Modeling through SDEs（ICLR 2021）](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)——score、反向SDE与概率流ODE
- **R13**：[Flow Matching for Generative Modeling（ICLR 2023）](https://openreview.net/forum?id=PqvMRDCJT9t)——条件概率路径与向量场
- **R09**：[Denoising Diffusion Probabilistic Models（NeurIPS 2020）](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)——DDPM前向/反向过程
- **R14**：[Diffusion Posterior Sampling for General Noisy Inverse Problems（ICLR 2023）](https://mlanthology.org/iclr/2023/chung2023iclr-diffusion/)——观测一致、噪声、生成先验

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-04-01｜score是什么梯度

**题型**：数理　**资源级别**：L0　**材料**：[R11](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)

对一维N(μ,σ²)求∇_x log p(x)，画出score随x变化的方向，解释score为何指向密度更大的区域。

**交付**：导数与示意图。

<details><summary>一级提示（可选，先自行作答）</summary>

不能混淆x梯度和模型参数梯度。

</details>

### MIG-04-02｜离散扩散与连续SDE

**题型**：历史/数理　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R11](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)

比较DDPM的时间步与SDE的连续t，查明哪一步引入了布朗运动与反向时间。说明“把步长变小”并非完整的SDE推导。

**交付**：连续/离散对照表。

<details><summary>一级提示（可选，先自行作答）</summary>

根据原始SDE论文限定说法。

</details>

### MIG-04-03｜反向SDE与概率流ODE

**题型**：数理/材料　**资源级别**：L0　**材料**：[R11](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)

解释两种采样方式在随机性、动力系统形式和数值求解方面的区别；为什么相同边缘分布不保证逐条样本轨迹相同？

**交付**：三列差异表与解释。

<details><summary>一级提示（可选，先自行作答）</summary>

只需理解公式含义，不必完整测度论证明。

</details>

### MIG-04-04｜线性条件路径的速度

**题型**：数理　**资源级别**：L0　**材料**：[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

令z~N(0,I)、x为数据样本、x_t=(1−t)z+t x（t∈[0,1]）。求dx_t/dt；指出为什么该目标速度可在不求解ODE时构造训练样本。

**交付**：速度公式和训练样本生成伪代码。

<details><summary>一级提示（可选，先自行作答）</summary>

速度为x−z；别混淆条件速度与边缘速度。

</details>

### MIG-04-05｜从插值到Flow Matching损失

**题型**：数理　**资源级别**：L0　**材料**：[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

对于随机z,x,t，写出最简单的条件Flow Matching平方损失，标明模型的输入x_t,t和目标速度x−z。解释为何训练中无需先数值积分完整轨迹。

**交付**：符号完整的目标函数。

<details><summary>一级提示（可选，先自行作答）</summary>

条件路径是教学特例。

</details>

### MIG-04-06｜Diffusion与Flow Matching是一回事吗

**题型**：方法比较　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R11](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)、[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

分别归纳扩散噪声预测、score预测与Flow Matching速度预测的学习对象。指出哪些联系是数学可变换关系、哪些依赖概率路径选择。

**交付**：预测量/路径/采样器对照表。

<details><summary>一级提示（可选，先自行作答）</summary>

不允许一句“FM更先进”作结。

</details>

### MIG-04-07｜ODE步数与数值误差

**题型**：数理/计算　**资源级别**：L0　**材料**：[R13](https://openreview.net/forum?id=PqvMRDCJT9t)

对dx/dt=−x用欧拉法从t=0积分到1，分别取1、2、4步，计算x(1)近似并与e^(−1)比较。结合生成模型解释NFE与误差之间的取舍。

**交付**：三次数值值、误差表、解释。

<details><summary>一级提示（可选，先自行作答）</summary>

CPU手算即可，示范数值误差不是网络生成质量。

</details>

### MIG-04-08｜3种路径选择的思维实验

**题型**：综合/数学　**资源级别**：L0　**材料**：[R13](https://openreview.net/forum?id=PqvMRDCJT9t)、[R11](https://research.google/pubs/score-based-generative-modeling-through-stochastic-differential-equations/)

比较线性插值、先大幅加噪后去噪以及形状弯曲的示意路径，解释为什么路径设计可能影响速度场拟合难度和积分成本；画图并明确哪些只是猜想。

**交付**：三张路径示意与条件。

<details><summary>一级提示（可选，先自行作答）</summary>

不需要发明新路径或提出论文Idea。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

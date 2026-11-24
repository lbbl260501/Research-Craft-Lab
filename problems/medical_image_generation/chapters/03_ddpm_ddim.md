---
id: "MIG-03"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第3专题 · Diffusion公式与采样

**训练重点**：噪声日程、训练目标、参数化与效率。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R09**：[Denoising Diffusion Probabilistic Models（NeurIPS 2020）](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)——DDPM前向/反向过程
- **R10**：[Denoising Diffusion Implicit Models（ICLR 2021）](https://arxiv.org/abs/2010.02502)——DDIM非马尔可夫采样、步数
- **R12**：[High-Resolution Image Synthesis with Latent Diffusion Models（CVPR 2022）](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html)——LDM、潜空间降维与条件
- **R24**：[Diffusers: Unconditional image generation training](https://huggingface.co/docs/diffusers/training/unconditional_training)——轻量UNet训练与噪声调度

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-03-01｜一步前向加噪

**题型**：数理　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)

给定q(x_t|x_{t-1})=N(√(1−β_t)x_{t−1},β_tI)，写出α_t、ᾱ_t的含义，比较β_t趋近0和趋近1的形式。

**交付**：正确的概率定义与极端情况。

<details><summary>一级提示（可选，先自行作答）</summary>

说明时间下标范围及条件。

</details>

### MIG-03-02｜任意时刻的闭式采样

**题型**：数理　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)

从独立高斯叠加推导x_t=√ᾱ_t x_0+√(1−ᾱ_t)ε。写明所需独立性假设，并说明为何能不按顺序采样中间所有时间步。

**交付**：从递推到闭式的推导。

<details><summary>一级提示（可选，先自行作答）</summary>

区别x_0的固定值与数据分布。

</details>

### MIG-03-03｜噪声预测和x0预测之间的换算

**题型**：数理　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)

已知x_t和ε̂θ(x_t,t)，由闭式前向式推导x̂_0；讨论当ᾱ_t很小时数值放大的风险。

**交付**：两个参数化的换算公式。

<details><summary>一级提示（可选，先自行作答）</summary>

注意平方根系数位置。

</details>

### MIG-03-04｜噪声预测损失究竟控制什么

**题型**：材料/反例　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R04](https://www.sciencedirect.com/science/article/pii/S0720048X26004729)

为什么训练MSE(ε,ε̂)更低不能直接证明CT里的细微骨折纹理真实？给出采样、量化和训练分布三个因素解释。

**交付**：三条独立解释及证据要求。

<details><summary>一级提示（可选，先自行作答）</summary>

不得将诊断性能当成已测结果。

</details>

### MIG-03-05｜DDPM与DDIM比较

**题型**：方法/历史　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R10](https://arxiv.org/abs/2010.02502)

基于原文梳理Markov反向链和非Markov隐式采样的差异，区分训练目标、推理轨迹、步数与随机性。指出为何采样少步不保证无损。

**交付**：对比表及一条反例。

<details><summary>一级提示（可选，先自行作答）</summary>

DDIM是方法族，不是唯一固定采样器。

</details>

### MIG-03-06｜同一随机种子的采样策略

**题型**：实验设计　**资源级别**：L1　**材料**：[R10](https://arxiv.org/abs/2010.02502)、[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)

固定模型、初始噪声和输入，比较不同采样步数/调度器时什么必须相同，什么不一定可比。设计一个不超过16张结果的图版协议（无需运行）。

**交付**：实验矩阵及图版结构。

<details><summary>一级提示（可选，先自行作答）</summary>

不要把可比的seed误当完全相同的采样路径。

</details>

### MIG-03-07｜噪声日程与不同组织纹理

**题型**：材料/数理　**资源级别**：L0　**材料**：[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)、[R12](https://openaccess.thecvf.com/content/CVPR2022/html/Rombach_High-Resolution_Image_Synthesis_With_Latent_Diffusion_Models_CVPR_2022_paper.html)

假设CT的窗宽窗位预处理把HU截断到[0,1]，比较对输入加高斯噪声与原始HU空间加噪的差别。为什么输出灰度可视化不能单独评价医学量纲？

**交付**：数值尺度例子和风险说明。

<details><summary>一级提示（可选，先自行作答）</summary>

区分预处理与真实采集噪声。

</details>

### MIG-03-08｜扩散小模型训练流程审计

**题型**：规范/代码阅读　**资源级别**：L0　**材料**：[R24](https://huggingface.co/docs/diffusers/training/unconditional_training)

从Diffusers官方无条件训练示例中找出数据读取、t采样、噪声生成、模型预测、反向传播、checkpoint保存六环节。说明各环节可在日志里记录什么。

**交付**：六步流程图及最低运行记录模板。

<details><summary>一级提示（可选，先自行作答）</summary>

仅代码阅读，不要求训练。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

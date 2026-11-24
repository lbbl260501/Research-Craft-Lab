---
id: "MIG-02"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第2专题 · VAE、GAN与概率生成

**训练重点**：ELBO、对抗训练、条件分布与模式覆盖。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R05**：[Auto-Encoding Variational Bayes（2013/2014）](https://arxiv.org/abs/1312.6114)——ELBO、重参数化
- **R06**：[Generative Adversarial Nets（NeurIPS 2014）](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)——极小极大对抗
- **R07**：[pix2pix, Image-to-Image Translation with Conditional Adversarial Networks（CVPR 2017）](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)——成对翻译与条件判别
- **R08**：[CycleGAN, Unpaired Image-To-Image Translation（ICCV 2017）](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)——循环一致与非配对辨识
- **R01**：[Medical image generation using deep learning: a systematic review（2026-11-19）](https://link.springer.com/article/10.1007/s10489-026-07572-9)——模型分家族、数据、指标、任务分类

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-02-01｜推导ELBO而不是只记定义

**题型**：数理　**资源级别**：L0　**材料**：[R05](https://arxiv.org/abs/1312.6114)

从log pθ(x)=log∫pθ(x,z)dz出发，引入qφ(z|x)，用Jensen不等式建立ELBO；标明每项的估计对象及优化方向。

**交付**：一页推导，说明变分近似角色。

<details><summary>一级提示（可选，先自行作答）</summary>

先写出重要概率分布的定义。

</details>

### MIG-02-02｜重参数化为什么能传梯度

**题型**：数理　**资源级别**：L0　**材料**：[R05](https://arxiv.org/abs/1312.6114)

令qφ(z|x)=N(μφ(x),diag σ²φ(x))，说明直接采样与z=μ+σ⊙ε、ε~N(0,I)在梯度传播上的差异。画出梯度路径。

**交付**：计算图和两句解释。

<details><summary>一级提示（可选，先自行作答）</summary>

ε与φ无关是关键条件。

</details>

### MIG-02-03｜VAE的均值化重建现象

**题型**：数理/反例　**资源级别**：L0　**材料**：[R05](https://arxiv.org/abs/1312.6114)

假设同一条件下真实目标有+1和−1两个等概率数值，用平方误差预测单个值。求最优预测并解释它对多模态细节重建的启示。

**交付**：闭式最优值与反例。

<details><summary>一级提示（可选，先自行作答）</summary>

模型/损失不等于真实分布；此题是教学简化。

</details>

### MIG-02-04｜GAN的极小极大结构

**题型**：数理　**资源级别**：L0　**材料**：[R06](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)

写出原始GAN min_G max_D 的目标，解释在固定G时理想判别器的职责；为什么生成器训练不等于直接拟合MSE？

**交付**：公式与对抗目标解释。

<details><summary>一级提示（可选，先自行作答）</summary>

勿用f-divergence结论替代基本直觉。

</details>

### MIG-02-05｜GAN模式崩塌诊断

**题型**：实验/反例　**资源级别**：L1　**材料**：[R06](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)

二维数据由三个相互分离的高斯簇组成。若生成100个样本只覆盖其中一簇，指出平均判别分数为何可能仍偏高、应如何评价覆盖率。可选用CPU绘制三簇散点。

**交付**：示意图/覆盖率定义。

<details><summary>一级提示（可选，先自行作答）</summary>

不要报虚构采样结果。

</details>

### MIG-02-06｜pix2pix的两个损失为何要组合

**题型**：数理/方法　**资源级别**：L0　**材料**：[R07](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)

给定配对MRI-CT样本，分别写出像素L1损失和条件对抗损失，解释单独优化各项的可能缺陷；不能假设MRI与CT已经精确配准。

**交付**：损失函数、条件与失败模式表。

<details><summary>一级提示（可选，先自行作答）</summary>

对比空间错位和生成细节不足。

</details>

### MIG-02-07｜CycleGAN是否保证病灶不变

**题型**：反例/数学　**资源级别**：L0　**材料**：[R08](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)

构造两个互逆映射G与F，其中G修改影像中的小病灶，F仍可恢复输入，分析F(G(x))≈x能否证明病灶在G(x)中保留。

**交付**：严格反例或概念论证。

<details><summary>一级提示（可选，先自行作答）</summary>

循环可逆性不等于临床信息守恒。

</details>

### MIG-02-08｜同一任务选择VAE、GAN或Diffusion

**题型**：综合　**资源级别**：L0　**材料**：[R01](https://link.springer.com/article/10.1007/s10489-026-07572-9)、[R02](https://www.mdpi.com/1424-8220/26/3/862)、[R05](https://arxiv.org/abs/1312.6114)、[R06](https://proceedings.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)、[R09](https://proceedings.neurips.cc/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)

针对快速生成28×28影像、需要多样性、需要精细结构、训练数据少四种情境，比较模型的典型优势、局限和验证成本。不能只凭综述的SOTA标签选择。

**交付**：多约束选型矩阵。

<details><summary>一级提示（可选，先自行作答）</summary>

答案可以多解，但要说明依据。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

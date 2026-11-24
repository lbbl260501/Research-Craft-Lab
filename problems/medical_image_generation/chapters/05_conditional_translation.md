---
id: "MIG-05"
status: material-questions-ready
scope: broad-learning-only
updated: 2026-11-24
---

# 第5专题 · 条件生成与跨模态转换

**训练重点**：配对、空间条件、文本和解剖信息守恒。共8道材料题。**不要求提出新论文、选择病种或训练大型模型**。

## 本专题参考资料

- **R02**：[Generative Models for Medical Image Creation and Translation（2026）](https://www.mdpi.com/1424-8220/26/3/862)——区分生成、合成和跨模态转换
- **R07**：[pix2pix, Image-to-Image Translation with Conditional Adversarial Networks（CVPR 2017）](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)——成对翻译与条件判别
- **R08**：[CycleGAN, Unpaired Image-To-Image Translation（ICCV 2017）](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)——循环一致与非配对辨识
- **R15**：[Adding Conditional Control to Text-to-Image Diffusion Models（ICCV 2023）](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)——ControlNet与空间条件
- **R18**：[MedDiff-FT（MICCAI 2025）](https://papers.miccai.org/miccai-2025/0539-Paper4183.html)——医学条件生成和少数据适配
- **R22**：[SynthRAD2025 数据和挑战官网](https://synthrad2025.grand-challenge.org/data/)——MRI/CBCT→CT 配对数据及限制

资料来源与实际核读层次见[总资料地图](../../../literature/notes/20261124_medgen_resource_atlas.md)。阅读先以题目需要为限，遇到推导再深入原文。

## 分类题组

### MIG-05-01｜条件变量是什么

**题型**：概念　**资源级别**：L0　**材料**：[R07](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)、[R15](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)

给定类标签、肿瘤mask、文字描述、另一模态图像、测量k空间五种条件，区分全局、像素对齐、结构化和物理观测条件，并写出p(x|c)。

**交付**：五类条件与预期约束表。

<details><summary>一级提示（可选，先自行作答）</summary>

不同条件的信息量不同。

</details>

### MIG-05-02｜成对与不成对训练问题

**题型**：材料/方法　**资源级别**：L0　**材料**：[R07](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)、[R08](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)

设计两个数据卡：同一患者MRI/CT经过配准的配对集，与来自不同医院的MRI/CT两个非配对集。说明哪些损失可直接用、哪些配对指标无定义。

**交付**：配对/非配对的可计算损失表。

<details><summary>一级提示（可选，先自行作答）</summary>

“同一患者”不自动代表像素完美对齐。

</details>

### MIG-05-03｜CycleGAN细结构破坏的反例

**题型**：数理/反例　**资源级别**：L0　**材料**：[R08](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)

设G把图像中一处小肿瘤信号转移到另一位置，F又移回。讨论循环一致性满足时，真实位置是否仍被保留；提出两个无需训练的新验证指标。

**交付**：反例与两个验证对象。

<details><summary>一级提示（可选，先自行作答）</summary>

假设是教学构造，不是某论文已证失败。

</details>

### MIG-05-04｜掩膜条件究竟保证什么

**题型**：方法/形态　**资源级别**：L0　**材料**：[R15](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)、[R18](https://papers.miccai.org/miccai-2025/0539-Paper4183.html)

条件掩膜M要求病灶位置，但生成图像内的病灶边缘不一定与M吻合。区分输入条件遵守、视觉合理、真实组织结构三种含义。

**交付**：三层评价条件。

<details><summary>一级提示（可选，先自行作答）</summary>

不能把分割器输出当真值。

</details>

### MIG-05-05｜ControlNet的迁移问题

**题型**：历史/方法　**资源级别**：L0　**材料**：[R15](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)

阅读ControlNet官方方法描述，画出冻结主干、可训练分支和条件输入路径；说明将自然图像的边缘条件换成MRI病灶mask时，哪里只是技术迁移而哪里需要重新检验。

**交付**：条件路径结构图。

<details><summary>一级提示（可选，先自行作答）</summary>

不需要微调或声明创新。

</details>

### MIG-05-06｜文本条件为何可能更不确定

**题型**：材料/语言　**资源级别**：L0　**材料**：[R01](https://link.springer.com/article/10.1007/s10489-026-07572-9)、[R15](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)

比较“右肾3cm病灶”的文字条件与精确体素掩膜条件；二者各能确定什么，不能确定什么？讨论文字生成的图像与精确解剖位置之间的歧义。

**交付**：两套条件的可辨识信息表。

<details><summary>一级提示（可选，先自行作答）</summary>

涉及患者信息时仅使用合成教学描述。

</details>

### MIG-05-07｜多模态数据配准造成什么混杂

**题型**：实验/数据　**资源级别**：L0　**材料**：[R02](https://www.mdpi.com/1424-8220/26/3/862)、[R22](https://synthrad2025.grand-challenge.org/data/)

对MRI→sCT的两张真实成对影像，若配准还有2mm误差，说明L1损失、结构指标和假想的“生成病灶偏移”解释可能如何被混淆。

**交付**：对照误差来源图。

<details><summary>一级提示（可选，先自行作答）</summary>

来源仅给问题背景；2mm为教学假设。

</details>

### MIG-05-08｜多任务条件对照

**题型**：综合/规划　**资源级别**：L1　**材料**：[R07](https://openaccess.thecvf.com/content_cvpr_2017/html/Isola_Image-To-Image_Translation_With_CVPR_2017_paper.html)、[R08](https://openaccess.thecvf.com/content_iccv_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html)、[R15](https://openaccess.thecvf.com/content/ICCV2023/html/Zhang_Adding_Conditional_Control_to_Text-to-Image_Diffusion_Models_ICCV_2023_paper.html)、[R22](https://synthrad2025.grand-challenge.org/data/)

任选超声、CT、MRI中的一个不需大量下载的示例，分别讨论无条件、类别条件、掩膜条件、成对另一模态条件能够回答什么问题。只设计材料和测试样例，不强制训练。

**交付**：四类条件卡及评价方式。

<details><summary>一级提示（可选，先自行作答）</summary>

允许选不同模态；不锁定研究方向。

</details>

## 本专题完成标准

- 对确定性推导题：变量、条件、关键步骤和结论可复核。
- 对论文材料题：每项事实定位到原论文/数据官网，区别所读范围与推断。
- 对实验设计与工程题：保存协议与可检验的输出格式；**未运行只报告设计**。
- 不把做题产物包装为新颖性判断或投稿成果，允许在同一领域横向跳题。

[返回医学影像生成题库](../README.md) · [分级提示与示例解析](../../../solutions/medical_image_generation/STARTER_HINTS.md)

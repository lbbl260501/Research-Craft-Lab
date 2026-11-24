# 统一练习数据集：MSD Task05 Prostate

更新：2026-11-24；状态：**官方资料与数据结构已核查，尚未下载、逐例核验或运行模型。**

> 核心决策：医学影像生成第一阶段采用 **一套小型、公开、具有两种MRI对比度与结构标注的主数据集**。它是贯穿课程的实操材料，不是选定的论文课题、创新点或单一病种研究方向。

## 数据事实与出处

| 字段 | 内容 |
| --- | --- |
| 数据标识 | Medical Segmentation Decathlon (MSD), **Task05_Prostate** |
| 官方主页 | https://medicaldecathlon.com/ |
| 下载目录 | https://medicaldecathlon.com/dataaws/ |
| 开放数据登记 | https://registry.opendata.aws/msd/ |
| 直接归档入口 | https://msd-for-monai.s3-us-west-2.amazonaws.com/Task05_Prostate.tar |
| 任务原用途 | 前列腺区域三维**分割**，不是数据发布方的医学生成竞赛基准 |
| 体量 | 约**240 MB** TAR；实际解压体积、每例尺寸需下载后读取 |
| 病例 | 48例3D多参数MRI；**32例带分割标签训练、16例官方测试影像（无公开测试标签）** |
| 图像 | 同一病例两个通道：T2加权MRI、ADC图（来自扩散MRI，已映射到共同图像网格）；4D NIfTI表示多通道3D体 |
| 标签 | 训练部分的两个前列腺区域（周边区、中央腺体/过渡区；需按实际dataset.json和标注定义核实）；不要将其冒充肿瘤标签 |
| 许可 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；注明来源、遵循署名与相同方式共享要求，下载时核对原始档案dataset.json |
| 官方出处 | [MSD说明](https://medicaldecathlon.com/) · [开放数据登记](https://registry.opendata.aws/msd/) · [MSD正式论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9287542/) |
| 工程参考 | [MONAI Task05 官方教程](https://github.com/Project-MONAI/tutorials/blob/main/auto3dseg/tasks/msd/Task05_Prostate/README.md) |

**本页数值为来源描述，不是作者在当前仓库亲自下载测得的数据。** 尤其不要将不同原始数据、第三方重采样版本或新旧前列腺标注直接混用。

## 为什么适合作为一套统一练习资料

| 可以直接用于哪些练习 | 教学用途与边界 |
| --- | --- |
| 2D、2.5D、3D生成 | 从同一3D体切片、取相邻切片、取小体积patch；完整3D训练并非本阶段要求 |
| VAE、GAN、DDPM、Score、Flow Matching | 基础采样、条件、损失函数、低资源小模型练习共享同一影像分布；原始论文公式题并不要求用这套数据跑模型 |
| MRI T2↔ADC转换 | 同例两个通道可作为配对条件素材；ADC为不同物理对比/分辨率，不是CT，不保证完美真实物理对应 |
| 掩膜条件生成/修复 | 使用前列腺区域标签控制生成、测结构匹配；**没有真正肿瘤病灶标签** |
| 生成评价 | 图像重建、局部结构、两通道一致性、患者级数据划分、FID/SSIM局限 |
| 资源优化 | 小子集训练、切片采样、缓存、混合精度、潜空间与采样步数对照 |

**覆盖范围**：上述数据足以成为九个专题中**大多数需要真实影像的练习的共同材料**；数学推导、历史材料题本身不要求数据集。少数题不能由这一套数据回答：真实MRI原始k-space物理重建、CT/PET测量统计、MRI→CT和真实肿瘤病灶保真；这些题保留为纸笔模拟或文献材料练习，未来才按需选用第二数据集。绝不把由T2生成的合成FFT数据描述成真实k-space测量。

## 下载和使用（可选，当前不要求用户执行）

官方命令（需已安装AWS CLI）：

```bash
aws s3 cp --no-sign-request s3://msd-for-monai/Task05_Prostate.tar .
tar -xf Task05_Prostate.tar
```

或者从[MSD官方AWS下载目录](https://medicaldecathlon.com/dataaws/)进入。不要将数据包、拆出的患者影像或大体积预训练权重推送至本项目Git仓库。

参考原始数据目录结构：

```text
Task05_Prostate/
├── dataset.json
├── imagesTr/     # 32个多通道3D训练影像
├── labelsTr/     # 训练影像的区域mask
└── imagesTs/     # 16个测试影像，无公开测试mask
```

以上为预期结构，实际下载后须核对文件数、维度、体素间距、通道顺序、归档许可及异常样本。

## 小资源练习层级

- **D0（不下载）**：读官网和论文、公式推导、数据协议题、设计split/指标，不需要GPU。
- **D1（数据审计）**：读取1–3个病例，核对NIfTI affine/spacing、双通道范围、mask覆盖、切片形态；CPU即可。
- **D2（轻量生成）**：在训练分区按患者选数例，取中心裁剪128×128的2D切片，训练一个小生成器或只运行已有模型的最小推理；真实显存与时间以本地测量为准。
- **D3（渐进深度）**：一小部分病例的相邻切片2.5D和小3D patch，视资源再启动，勿把完整3D训练定为入门门槛。

### 实践数据划分（教学建议，不是MSD官方基准结果）

只从32例带标签的官方训练病例构建**固定患者级**教学split（例如24训练 / 4验证 / 4测试），用固定随机种子保存病例ID；同一病例的不同切片、双通道和patch必须留在同一分区。官方16例无标注测试影像不参与需要mask真值的练习。这个小样本划分用于训练技能，不能未经多次划分和独立外部数据验证就声称方法普适优越。

## 问题如何衔接

- [医学影像生成72题总入口](../../problems/medical_image_generation/README.md)
- [统一数据集练习映射](../../problems/medical_image_generation/DATASET_PRACTICUM.md)
- [论文/教材资料地图](../notes/20261124_medgen_resource_atlas.md)
- [资料不足时的补全协作](../../docs/EVIDENCE_PROTOCOL.md#当资料只能读取到摘要或局部时)

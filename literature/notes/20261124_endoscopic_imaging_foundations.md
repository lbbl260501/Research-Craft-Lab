# 内窥镜视觉成像基础：来源与证据记录

更新：2026-11-24。关联正文：[内窥镜视觉的成像基础](../../knowledge/biomedical_engineering/surgical_vision/01_endoscopic_imaging_foundations.md)。

## 核读范围

针孔投影、齐次坐标、刚体变换、Brown–Conrady 畸变形式和简化 Lambertian/点光源关系属于经典理论的原创教学推导；不是从某一篇内窥镜论文逐式转录。医学领域来源用于确认内窥镜设备特点、标定实践与研究边界。

| Source ID | 来源 | 实际核读范围 | 支持内容 | 未完成内容 |
|---|---|---|---|---|
| P-MODRZEJEWSKI-2020-LIGHT | Modrzejewski et al., Light modelling and calibration in laparoscopy, IJCARS 2020. DOI 10.1007/s11548-020-02161-8 | PubMed 摘要及作者稿摘要 | 光度模型涉及照明、组织反射、相机响应；统一标定与评价的研究目标 | 未核读全文方法、全部实验与补充材料 |
| P-ENDOMAPPER-2023 | EndoMapper dataset of complete calibrated endoscopy procedures, Scientific Data 2023 | 可访问文本中 Photometric calibration 小节与模型式 | Spot Light Source 近似、光束扩散和渐晕估计 | 未核读全文数据协议与附录 |
| P-MELO-2012-ENDOCAL | Melo et al., camera calibration and real-time distortion correction in medical endoscopy, IEEE TBME 2012. DOI 10.1109/TBME.2011.2177268 | PubMed 摘要 | 径向畸变影响深度感知和形态测量；实时校正的研究动机 | 未核读全文算法细节与误差分析 |
| P-TAMURA-OBLIQUE | Tamura et al., geometric and photometric calibration for oblique-viewing endoscopes. DOI 10.3109/10929081003718758 | 摘要及可访问方法说明 | 斜视镜筒旋转使外参随旋转角变化 | 未核读全文实验与完整模型 |
| R-ENDODEPTH-SURVEY-2026 | Endoscopic depth estimation based on deep learning: A survey, Neurocomputing 2026 | 摘要与章节概述 | 近期深度估计的临床干扰因素与研究分类 | 未逐篇核读综述所引论文 |
| R-ENDO3D-SURVEY-2024 | 3D reconstruction from endoscopy images: A survey, Computers in Biology and Medicine 2024 | 摘要 | 单目/双目方法与几何/学习方法分类 | 未核读综述全文 |

## 公式与推导检查

| 项目 | 检查 |
|---|---|
| 针孔投影 | 由相似三角形得到 x=fX/Z、y=fY/Z；再由像素尺度与主点得到内参矩阵 |
| 单像素反投影 | 固定 (u,v) 后，三维点仍含自由深度 Z，是一条射线 |
| 坐标变换 | 明确 T_CW 表示 world-to-camera，列向量左乘；逆变换使用 R^T 与 -R^T t |
| Brown–Conrady | 明确径向与切向项；说明属于常用模型而非所有镜头的普遍真模型 |
| Lambertian | 假设漫反射，亮度含反射率、光照强度与余弦项；不适用于直接解释高光 |
| 点光源 | 反平方关系为简化近似；实际内窥镜还需方向性、光束扩散、遮挡和相机响应 |
| 单位 | 内参焦距为 pixel；三维坐标单位由世界坐标系决定；归一化坐标无量纲 |

## 主张—证据边界

1. **几何标定与光度标定是不同问题。** 依据 Modrzejewski 2020 摘要及 EndoMapper 光度标定说明。正文给出教学性区别，不宣称它们在所有设备上完全独立。
2. **内窥镜径向畸变会影响几何测量。** 依据 Melo 2012 摘要；未据此声称所有内窥镜都必须使用同一种畸变模型。
3. **斜视镜筒旋转可能改变外参关系。** 依据 Tamura 等可访问摘要/方法说明；适用对象是具有旋转斜视机构的设备，不泛化到所有内窥镜。
4. **近场照明需要实际光度建模。** 依据 Modrzejewski 2020 摘要与 EndoMapper 模型说明。正文反平方公式是点光源教学近似，不是 EndoMapper 模型的完整复现。
5. **近期内窥镜深度研究仍面临多种成像干扰。** 依据 2026 深度估计综述摘要/章节概述；未完成综述全文核读。

## 当前状态

- 已完成原创教学正文与公式自检。
- 已完成网页来源初步核查；核读层级如表，不冒称全文阅读。
- 未执行相机标定、重建、数据集下载或模型实验。
- 未完成插图制作、Quarto 渲染和 PDF 排版验收。
- 下一篇从反投影射线出发，推导双目视差、多视图对应与三角化；再进入极线几何、PnP 和 Bundle Adjustment。

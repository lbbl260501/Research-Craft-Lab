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

## 2026-11-24：全文重写与前后台分离

修订对象：[内窥镜视觉研究导论（一）：观测模型与几何可辨识性](../../knowledge/biomedical_engineering/surgical_vision/01_endoscopic_imaging_foundations.md)。原始正文及此前核读说明保留于 Git 历史；当前版本替换文章内容而不改变稳定知识单元 ID。

### 编辑决策与覆盖

- 正文按观测与反问题、投影与坐标、标定、视差与尺度、光度模型、间接监督、方法演进、证据边界递进。删除元话语、机械总结、练习和工作状态；文献核读说明、分类及覆盖记录留在本文件。
- 前台保留自然科研叙事：近场照明既可能破坏原有跨视图约束，也可能提供可利用的物理线索。沿这两种研究问题讨论条件、数学机制、方法与验证，不把“命题范式”标签机械插入正文。
- 覆盖为成像、几何可辨识性和学习监督基础，非完整深度估计/匹配/SLAM综述。主动测量仅定位；复杂 BRDF、辐射标定、立体匹配算法、PnP/BA、动态表示、网络完整谱系留待后续。不同模块只在引入新知识时重访同一观测模型。
- 原练习不再强制插入正文；需要训练时可从此前版本回取并编入独立教辅。用户目前不需提供数据或运行实验。

### 新增与复核来源（不把摘要等同于全文）

| 来源 | 题录/正式入口 | 本轮实际核读范围 |
| --- | --- | --- |
| B-HZ-2004-MVG | [Hartley, Richard (2004)](https://www.robots.ox.ac.uk/~vgg/hzbook/hzbook2/HZfigures.html) | 第二版章节地图与此前几何理论核对；未通读全书 |
| B-SZELISKI-2022-CV | [Szeliski, Richard (2022)](https://szeliski.org/Book/) | 第二版目录与此前方法定位；未通读全书 |
| P-KANNALA-BRANDT-2006 | [Kannala, Juho (2006)](https://doi.org/10.1109/TPAMI.2006.153) | PubMed/IEEE 摘要；本文径向映射为经典模型归纳 |
| P-ZHANG-2000-CALIB | [Zhang, Zhengyou (2000)](https://doi.org/10.1109/34.888718) | IEEE 与微软研究院摘要 |
| P-ZHOU-2017-SFMLEARNER | [Zhou, Tinghui (2017)](https://openaccess.thecvf.com/content_cvpr_2017/html/Zhou_Unsupervised_Learning_of_CVPR_2017_paper.html) | 官方摘要 |
| P-ENGEL-2018-DSO | [Engel, Jakob (2018)](https://doi.org/10.1109/TPAMI.2017.2658577) | PubMed 摘要 |
| P-GODARD-2019-MONODEPTH2 | [Godard, Clement (2019)](https://openaccess.thecvf.com/content_ICCV_2019/html/Godard_Digging_Into_Self-Supervised_Monocular_Depth_Estimation_ICCV_2019_paper.html) | 官方摘要 |
| P-WANG-2025-MONOPCC | [Wang, Zhiwei (2025)](https://doi.org/10.1016/j.media.2025.103534) | 出版商摘要/Highlights 及 PubMed 题录 |
| P-OU-2026-DELIGHTMONO | [Ou, M. (2026)](https://doi.org/10.1609/aaai.v40i10.37766) | AAAI 官方摘要 |
| P-LU-2026-DECL | [Lu, Dawei (2026)](https://doi.org/10.1109/JBHI.2026.3729759) | IEEE/PubMed 摘要；未核对全文推导及代码 |
| P-LIGHTDEPTH-2023 | [Rodríguez-Puigvert, Javier (2023)](https://openaccess.thecvf.com/content/ICCV2023/html/Rodriguez-Puigvert_LightDepth_Single-View_Depth_Self-Supervision_from_Illumination_Decline_ICCV_2023_paper.html) | 官方摘要及先前定位的引言/图1；未核验完整算法与实验 |
| P-LICHY-2022-NFPS | [Lichy, Daniel (2022)](https://doi.org/10.1109/CVPR52688.2022.01228) | 作者项目页/IEEE 摘要；PPSNet §3.1 明确继承 PPL 表示 |
| P-PPSNET-2024 | [Paruchuri, Akshay (2024)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/4784_ECCV_2024_paper.php) | 正文文本 §1–3.4；式2–4；§4.2 Table 2–5 与局限；PDF 截图请求失败 |
| P-DEPTHANYTHINGV2-2024 | [Yang, Lihe (2024)](https://papers.nips.cc/paper_files/paper/2024/hash/26cfdcd8fe6fd75cc53e92963a656c58-Abstract-Conference.html) | 官方摘要及项目页 |
| P-ENDODAV-2025 | [Zhou, Zanwei (2025)](https://papers.miccai.org/miccai-2025/0288-Paper1355.html) | 官方摘要；未重新核验完整训练方案 |
| D-C3VDV2-2026 | [Golhar, Mayank V. (2026)](https://doi.org/10.1038/s41597-026-07471-1) | 数据论文 Abstract/Data Records/Usage Notes；污染物和形变子集真值限制 |
| D-DRENDS-2026 | [Loza-Galindo, Gerardo (2026)](https://doi.org/10.1038/s41597-026-07775-2) | 数据论文 Abstract/Methods/Data processing/Data Records；时空滤波与坐标补偿 |
| P-ENDOMAPPER-2023 | [Azagra et al. (2023)](https://doi.org/10.1038/s41597-023-02564-7) | Calibration、Geometric calibration、Photometric calibration 相关可见段落及角度多项式、相对增益说明；更正早先作者归属 |
| P-MODRZEJEWSKI-2020-LIGHT | [Modrzejewski et al. (2020)](https://doi.org/10.1007/s11548-020-02161-8) | 沿用前次摘要核读，不增加全文结论 |

### 公式与主张核对

| 对象 | 本轮核对与边界 |
| --- | --- |
| 透视投影与零空间 | 归一化反投影向量第三分量为1而非单位范数；Z 是光轴深度；正焦距、Z>0 时雅可比秩二；全局射线不变性来自显式投影公式，不由一般局部秩亏推断 |
| 坐标变换 | T_AB 表示 B→A，列向量左乘；逆变换 R^T 与 -R^T t；刚体作用使用明确的 T·X |
| 双目 | 共同水平主点、校正双目、固定已知基线、正确同步对应；Z=f_xB/d，深度误差为 Z²/(f_xB) 乘视差误差的一阶近似；例中 40 mm 与 80 mm 的标准差分别为 0.2 mm 与 0.8 mm |
| 光照 | 理想各向同性点光源、线性响应、Lambertian 等限制；距离—反射率补偿在固定表面方向及反射率合法范围内成立 |
| 光度残差 | 链式法则；纯旋转无平移视差、弱纹理和梯度正交为约束敏感性问题；模型失配可能导致偏差；平方损失 Hessian 含二阶残差项；高斯观测信息矩阵有已知正定、状态无关协方差等条件 |
| PPS | §3.1–3.2 明确同位光源与各向同性模型、式(2) 的 PPS、式(4) 的相关性监督。正文的整体尺度不变性推论明确以 Pearson 相关函数、有效集合不变与非零方差为条件；未查看补充材料，不能将特定相关系数实现视为已核实。完整教师/学生还使用深度监督/伪监督 |
| PPSNet Table 2 | 仅 PPS 监督的 AbsRel=0.0518；教师完整组合=0.0529；RMSE 2.21 与 2.15。论文 §4.2 的体模评价与临床定性展示分开；PDF 文本表格已核读、页面截图失败。正文不复刻整表，不扩张结论 |
| 数据参考 | C3VDv2 污染物子集的参考几何来自清洁模型；形变视频无逐像素参考；DRENDS 参考含时空滤波与坐标补偿；不能由参考的存在保证高频形变保真 |
| 研究方案 | 深度扰动与损失响应是拟议实验和教学推导，未运行；DECL 已直接研究光度损失不敏感性，不声称该诊断概念为原创 |

### 跨论文思想与叙事归并（后台）

| 范式 | 对照实例与差异 | 对应叙事和验证要求 |
| --- | --- | --- |
| 观测条件重构 | Zhang 的平面标定改变观测条件；Kannala–Brandt 改变投影模型，不是同一求解机制 | 现有设备或模型限制→必要观测关系→新构造；需证明独立参数约束及测量精度 |
| 监督有效性选择 | Monodepth2 的最小重投影及自动掩膜；MonoPCC 的光度不变循环约束；DeLightMono 的成像因素分解 | 旧监督的适用条件→领域成像变化→处理机制；需分条件验证，区分约束选择与模型修正 |
| P-INFO-NEW / S-PHYS-SUP | LightDepth 利用单图渲染一致性；Lichy 的 PPL 来自近场光度立体；PPSNet 在单目深度中改造表示并用于监督和细化 | 特殊物理信息→可计算表示→新监督；需要验证额外信息的贡献、尺度歧义与反射条件 |
| 预测校准与知识迁移 | DECL 直接建模预测波动和残差；Depth Anything V2 扩充训练先验；EndoDAV 适配视频基础模型 | 不同任务限制决定改进位置；效率、泛化、动态几何准确性分别评价 |
| V-COMP | PPSNet 的分项消融与 Table 2 指标差异 | 组件增益不能代替机制证据；临床定性展示不能代替定量几何验证 |

叙事训练使用两个备选故事：从亮度恒常的适用条件与失效出发，或从近场光照携带空间信息出发。两者不是同一引言模板，也不意味着作者确实按照该顺序发现问题；属于文献支持的教学重构。正文将对应推理直接用于说明方法与证据要求，分类与段落功能留在后台。

### 验收范围

完成全文重写、数学一致性自查、文献来源范围记录及前台元话语检查；未复现实验、未通读全部教材及方法谱系、未完成专题全面覆盖，也未进行实际网站构建与手机渲染验收。网站草稿同步记录见状态文件。既有引用原文定位仍保留；本轮未制作新插图。

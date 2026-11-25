# 科研材料题与分类题组

这里是新增工作的默认前台入口：围绕真实材料设置基础题、方法题、材料综合题和开放科研题，通过分级提示推进学习，而非预先写完整本教材。

- 规范：[题目驱动协议](../docs/PROBLEM_DRIVEN_LEARNING.md)
- 模板：[材料题组](../templates/problem_set.md)
- 答案与分级提示：[solutions](../solutions/README.md)
- 连续科研项目：[tracks](../tracks/README.md)
- 参考资料与核读位置：复用 [literature](../literature/README.md) 及 [knowledge](../knowledge/README.md)

## 材料型开放题示范

- [SV-001｜光度残差能否可靠反映几何误差？](surgical_vision/SV-001-photometric-residual-reliability.md)：以 EndoMapper、LightDepth、C3VDv2 为材料，训练成像建模、文献分析、竞争解释和实验设计。
- [SV-002｜单目视频究竟能恢复什么：深度、相机运动与内参的可辨识性](surgical_vision/SV-002-depth-pose-intrinsics-identifiability.md)：从单目尺度歧义推进到运动退化、尺度一致性、未知内参及真实数据的度量尺度来源。
- [SV-003｜相机在动，组织也在动：内窥镜视频中的运动究竟来自哪里？](surgical_vision/SV-003-camera-motion-and-tissue-deformation.md)：从静态场景假设推进到相机运动、组织形变、动态外点处理、4D重建及动态几何数据的证据边界。**SV-001 → SV-002 → SV-003 是连续的领域学习链，不代表已经建立论文项目。**

## 首期材料题库

- [医学影像生成模型：九专题、72道分类题](medical_image_generation/README.md)，含概率生成、VAE/GAN、Diffusion、Flow Matching、医学转换、成像反问题、三维结构、评价与低资源技巧。
- [现在开始：第1课《医学影像生成的任务谱系》](medical_image_generation/lessons/01_task_taxonomy.md)，GitHub Markdown 正式学习页。
- [27条原始论文、综述、数据与工程资料](../literature/notes/20261124_medgen_resource_atlas.md)，每题均有材料和可核查的作答目标。

**当前状态**：题目与资源索引已编写；尚未实际训练、作答或产生新论文成果。第一阶段只求广泛学习与方法熟练，不预先指定论文切口。实际影像练习优先复用[同一套约240MB的MSD Task05 Prostate数据](../literature/datasets/MSD_TASK05_PROSTATE.md)，而不是一次下载多套数据。

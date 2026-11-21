# IDEA CARD · Correlated Geometric Evidence

- **现象**：iMED 静态相机—动态组织序列中，不同匹配器的内点数量/比例与 temporal drift 排序不一致。
- **不能说**：匹配越多导致位姿越抖；组织形变直接破坏同步双目极线几何。
- **朴素假设**：内点数≈独立几何证据数。
- **竞争解释**：匹配器时间传播、采样策略、局部相关误差、估计器差异、标定参考噪声。
- **核心假设**：局部空间/时间相关的对应残差使名义内点数高估有效证据，并导致位姿不确定性失准。
- **目标任务**：固定双内窥镜相对外参在动态组织序列中的帧级估计与序列级融合。
- **候选方法**：空间块 bootstrap / 相关协方差 → 帧级 pose uncertainty → SO(3) 鲁棒共享外参融合。
- **源头**：GLS / cluster-robust covariance / block bootstrap（成熟统计）；DNLS-Covs CVPR 2023（单对应不确定性）；RoMa/DKM（dense match & balanced sampling）；MAGSAC++（outlier robustness）。
- **最强反证**：控制 matcher/K/estimator 后，相关性不再解释误差；普通 rotation averaging 已经足够；iMED reference uncertainty 淹没效果。
- **状态**：仅候选 Idea；尚未复现数据或核验完整方法谱系。

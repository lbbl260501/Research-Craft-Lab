---
id: K-BME-SV-0001
title: "内窥镜视觉研究导论（一）：观测模型与几何可辨识性"
domain: biomedical_engineering/surgical_vision
status: revised-source-checked-draft
updated: 2026-11-24
prerequisites: 三维解析几何、线性代数、微积分与基础光学
reading_scope: 详见 literature/notes/20261124_endoscopic_imaging_foundations.md
formula_reviewed: true
figures_reviewed: false
latest_research_checked_on: 2026-11-24
---

# 内窥镜视觉研究导论（一）：观测模型与几何可辨识性

*Endoscopic Vision I: Observation Models and Geometric Identifiability*

内窥镜能够清楚地显示组织表面的血管、纹理和边界，却不能直接给出这些结构的空间位置。即使在一幅分辨率很高的图像中，一个像素所对应的组织点究竟距离镜头二十毫米还是四十毫米，也未必能够由其图像坐标确定。当观察对象由静止的组织表面变为受到器械牵拉的软组织时，问题又多出一层困难：相机自身的运动与组织的运动同时改变图像，而两者在图像中的表现并不总能区分。

因此，内窥镜视觉首先是一个由不完整观测恢复空间状态的逆问题。深度估计、相机定位和三维重建分别以深度、相机位姿和场景结构为待估计量；其共同的数学基础，是描述这些变量如何产生观测，并确定观测能够约束哪些未知量。

## 1. 观测、状态与反问题

设 $\mathbf{x}\in\mathbb R^n$ 为待估计状态，$\boldsymbol\eta$ 为其他影响成像的参数，$\mathbf y\in\mathbb R^m$ 为观测。一般成像关系可表示为

$$
\mathbf y=\mathcal H(\mathbf x,\boldsymbol\eta)+\boldsymbol\epsilon,
$$

其中 $\mathcal H$ 是观测算子，$\boldsymbol\epsilon$ 表示测量噪声及未建模误差。已知状态及成像条件而计算图像，是正问题；根据图像恢复未知状态，是逆问题。

对于时刻 $t$ 的内窥镜图像 $I_t$，观测算子至少涉及场景几何 $G_t$、相机位姿 $\mathbf T_{C_tW}$、镜头参数 $\boldsymbol\kappa$、照明条件 $L_t$、组织反射属性 $M_t$ 和可见性 $V_t$。在几何标定、相机定位、组织跟踪等任务中，这些量分别扮演不同角色。例如，定位相机时，已经确定的场景结构提供空间参考；估计组织运动时，相机位姿则是需要已知或同时估计的变量。若两者均未知，又没有其他约束，相机运动与组织运动就可能相互补偿。

在干扰参数已知或得到适当处理时，一类常用的估计准则为

$$
\widehat{\mathbf x}
=\arg\min_{\mathbf x}
\left\{
\mathcal D\big(\mathbf y,\mathcal H(\mathbf x,\boldsymbol\eta)\big)
+\lambda\mathcal R(\mathbf x)
\right\}.
$$

$\mathcal D$ 度量预测观测与实际观测的差异，$\mathcal R$ 引入关于待估计状态的先验或正则化约束，$\lambda\geq0$ 为权重。前者要求估计结果与已有观测一致，后者限制合理解的范围。二者的作用并不等同：正则化可以使原本不唯一的逆问题得到唯一数值解，但这个解的唯一性未必来自测量本身。

设无噪声观测为 $\mathbf y_0$。若两个不同状态 $\mathbf x_1,\mathbf x_2$ 在给定条件下均满足

$$
\mathcal H(\mathbf x_1,\boldsymbol\eta)
=\mathcal H(\mathbf x_2,\boldsymbol\eta)
=\mathbf y_0,
$$

则这两种状态不能由该观测区分。进一步说，即使观测足以区分它们，若所产生的观测差异小于测量噪声的量级，实际估计仍可能不稳定。因此，几何可辨识性与估计稳定性应分别讨论：前者关注不同状态是否具有不同观测，后者关注观测中的微小扰动会引起多大的状态误差。[1,2]

## 2. 中心投影与不可辨识的深度

令相机坐标系 $C$ 的原点位于投影中心，$Z$ 轴沿光轴指向场景。空间点 $\mathbf X_C=(X,Y,Z)^{\mathsf T}$ 的坐标采用毫米等一致长度单位，且 $Z>0$。取位于光心前方、距离为 $f$ 的正立虚拟像平面，光心、空间点和像点共线。由相似三角形得到

$$
x=f\frac{X}{Z},\qquad y=f\frac{Y}{Z}.
$$

焦距 $f$ 和像平面物理坐标 $x,y$ 使用相同长度单位。若传感器像素间距为 $s_x,s_y$，令 $f_x=f/s_x,\ f_y=f/s_y$，并以 $(c_x,c_y)$ 表示主点在像素坐标系中的位置。在像素轴正交、无斜切的模型下，

$$
u=f_x\frac XZ+c_x,\qquad
v=f_y\frac YZ+c_y.
$$

$f_x,f_y,c_x,c_y$ 均以 pixel 计量。定义内参矩阵 $\mathbf K$ 和齐次像素坐标 $\widetilde{\mathbf p}$：

$$
\mathbf K=
\begin{bmatrix}
f_x&0&c_x\\
0&f_y&c_y\\
0&0&1
\end{bmatrix},\qquad
\widetilde{\mathbf p}=
\begin{bmatrix}u\\v\\1\end{bmatrix}.
$$

则投影方程可写成 $Z\widetilde{\mathbf p}=\mathbf K\mathbf X_C$。当相机已经标定时，从像素位置能够恢复的空间信息为

$$
\mathbf X_C=Z\mathbf K^{-1}\widetilde{\mathbf p}.
\tag{1}
$$

$\mathbf K^{-1}\widetilde{\mathbf p}$ 是无量纲的归一化方向向量，其第三分量为 $1$，并非单位向量。式中的 $Z$ 为光轴方向的深度，而非到光心的欧氏距离；后者等于 $Z\|\mathbf K^{-1}\widetilde{\mathbf p}\|_2$。

由式（1），一个像素对应一条反投影射线。对于任意 $\alpha>0$，空间点 $\mathbf X_C$ 与 $\alpha\mathbf X_C$ 的投影完全相同。图像中保留下来的是横向坐标与深度的比值，而非独立的长度信息。

这一性质还可以从微分形式得到。令 $\pi:\mathbb R^3\to\mathbb R^2$ 为上述透视投影函数，对其空间坐标求导：

$$
\mathbf J_\pi(\mathbf X_C)=
\begin{bmatrix}
f_x/Z&0&-f_xX/Z^2\\
0&f_y/Z&-f_yY/Z^2
\end{bmatrix}.
$$

当 $f_x,f_y\ne0$ 且 $Z>0$ 时，$\mathbf J_\pi$ 的秩为二，并满足

$$
\mathbf J_\pi(\mathbf X_C)\mathbf X_C=\mathbf 0.
\tag{2}
$$

其零空间恰好由射线方向张成。沿该方向移动空间点，像素坐标不仅在一阶近似下不变，而且由投影公式可知其精确值也不变。这就是单个标定针孔相机对孤立空间点缺少独立深度约束的几何原因。

单目深度网络并不违背这一性质。它可以利用训练数据中积累的形状、尺度和外观先验预测深度，却不能改变透视投影的零空间。因此，预测所得的距离是否具有物理尺度、在未见过的组织和设备上是否仍然准确，不能仅由网络的表达能力判断。

### 多个坐标系中的同一空间点

透视投影使用相机坐标，而手术导航通常还需要患者、机器人基座与三维地图等参考坐标系。采用列向量左乘约定，记 $\mathbf T_{AB}$ 为将坐标系 $B$ 中的坐标表达转换到坐标系 $A$ 的刚体变换：

$$
\mathbf T_{AB}=
\begin{bmatrix}
\mathbf R_{AB}&\mathbf t_{AB}\\
\mathbf 0^{\mathsf T}&1
\end{bmatrix}\in SE(3),
$$

其中 $\mathbf R_{AB}\in SO(3)$，$\mathbf t_{AB}\in\mathbb R^3$ 为以坐标系 $A$ 表达的平移量。旋转矩阵满足 $\mathbf R_{AB}^{\mathsf T}\mathbf R_{AB}=\mathbf I_3$、$\det\mathbf R_{AB}=1$。对世界坐标系 $W$ 中的静态空间点 $\mathbf X_W$，

$$
\mathbf X_C=\mathbf R_{CW}\mathbf X_W+\mathbf t_{CW}.
$$

于是完整的透视关系为

$$
Z\widetilde{\mathbf p}
=
\mathbf K
\begin{bmatrix}\mathbf R_{CW}&\mathbf t_{CW}\end{bmatrix}
\begin{bmatrix}\mathbf X_W\\1\end{bmatrix}.
\tag{3}
$$

变换可按源、目标坐标系复合，即 $\mathbf T_{AC}=\mathbf T_{AB}\mathbf T_{BC}$。逆变换的旋转和平移分别为 $\mathbf R_{AB}^{\mathsf T}$ 与 $-\mathbf R_{AB}^{\mathsf T}\mathbf t_{AB}$；不能简单地将平移向量取负号而保持其坐标表达不变。

式（3）表明，像点变化可能源于场景点位置变化，也可能源于相机位姿变化。当需要从多帧图像恢复组织运动时，首先应明确所求运动是相对于相机、患者还是某个局部组织参考系。

## 3. 相机模型的选择与几何标定

理想针孔模型并不能充分描述所有内窥镜镜头。对一般镜头，常在归一化像平面上引入畸变映射。设 $(x_n,y_n)=(X/Z,Y/Z)$，$r_n^2=x_n^2+y_n^2$。Brown–Conrady 型模型用径向多项式

$$
a(r_n)=1+k_1r_n^2+k_2r_n^4+k_3r_n^6
$$

及切向畸变项描述实际像点偏移：

$$
\begin{aligned}
x_d&=x_na(r_n)+2p_1x_ny_n+p_2(r_n^2+2x_n^2),\\
y_d&=y_na(r_n)+p_1(r_n^2+2y_n^2)+2p_2x_ny_n.
\end{aligned}
$$

$k_1,k_2,k_3,p_1,p_2$ 是无量纲的模型参数，畸变后的归一化坐标经内参矩阵映射到像素平面。这里的校正目标不是让画面看起来更平整，而是使像素所对应的空间射线符合实际光路。否则，图像边缘的系统性偏差将进一步传入三角化、相机定位和空间配准。

当视场很大时，仅在透视模型上叠加畸变修正可能不够合适。对径向对称的中心投影模型，设光线与光轴夹角为 $\theta$，方位角为 $\phi$，可以建立更一般的投影关系：

$$
u=c_x+f_xg(\theta)\cos\phi,\qquad
v=c_y+f_yg(\theta)\sin\phi.
$$

在这一表达中，模型差异主要来自角度到归一化像面半径的映射 $g$。

| 投影模型 | 径向映射 $g(\theta)$ |
| --- | --- |
| 透视 | $\tan\theta$ |
| 等距 | $\theta$ |
| 等立体角 | $2\sin(\theta/2)$ |
| 正交型鱼眼 | $\sin\theta$ |

当 $\theta$ 较小时，四种映射均有 $g(\theta)\approx\theta$；接近广视场边缘时，差异逐渐增大。特别是透视映射在 $\theta\to\pi/2$ 时趋于无穷，无法在有限像面上直接覆盖整个前方半球。Kannala 和 Brandt 于 2006 年提出适用于常规、广角和鱼眼镜头的通用模型及标定方法。[3] EndoMapper 的实际内窥镜标定采用了这一模型族，以角度多项式拟合径向映射。[4] 因此，对于广角内窥镜，改变基础投影模型有时比不断增加传统畸变参数更为恰当。

相机标定通过已知空间几何确定这些未知参数。设第 $j$ 个标定点在标定板坐标系 $B$ 中的位置为 $\mathbf X_{B,j}$，第 $i$ 次采集的外参为 $\mathbf T_{CB,i}$，观测像素为 $\mathbf p_{ij}$，则可通过重投影误差估计内参与畸变参数 $\boldsymbol\kappa$：

$$
\min_{\boldsymbol\kappa,\{\mathbf T_{CB,i}\}}
\sum_{i,j}
\left\|
\mathbf p_{ij}
-\pi_{\boldsymbol\kappa}(\mathbf T_{CB,i}\cdot\mathbf X_{B,j})
\right\|_2^2.
\tag{4}
$$

其中 $\mathbf T\cdot\mathbf X$ 表示刚体变换对三维点的作用。

张正友标定法将不同姿态下的平面图案观测用于相机参数估计，先得到闭式初值，再进行非线性细化。[5] 平面目标之所以能够替代复杂的三维标定装置，在于多个姿态提供的几何关系可以共同约束相机参数。这也解释了为什么增加标定图像数量并不必然改善标定质量：若大量图像来自近乎相同的距离、方向和视野区域，它们可能重复提供相似的约束。

对于内窥镜，标定还须考虑实际工作距离、光学视场、焦点、设备状态与图像裁切。较低的平均重投影误差不保证全部视场内的空间测量准确；独立标定图像、已知尺寸物体的重建误差，以及误差随视野位置和距离变化的分布，更能说明模型是否满足特定的测量用途。

## 4. 从单条射线到空间测量

单个像点无法确定深度，但两个位置不同的相机可以从不同方向观察同一空间点。设相机光心在同一参考坐标系中的位置为 $\mathbf C_1,\mathbf C_2$，对应的单位射线方向为 $\mathbf d_1,\mathbf d_2$，则理想对应满足

$$
\mathbf C_1+\ell_1\mathbf d_1
=\mathbf C_2+\ell_2\mathbf d_2.
$$

$\ell_1,\ell_2$ 为沿单位射线的距离。当两条射线不平行、对应正确且相机变换已知时，其交点提供空间点的估计。真实观测中，射线一般不会严格相交，可以通过最小化重投影误差进行三角化。该估计的稳定性取决于两条射线的夹角，而不仅取决于是否有两个观测。

标准水平双目模型是这一关系的特殊情形。假设左右相机完成立体校正，具有相同的水平主点和像素焦距 $f_x$，右相机光心相对于左相机沿水平方向平移基线 $B$（mm）。对同一时刻观察到的组织点，有

$$
u_L=f_x\frac XZ+c_x,\qquad
u_R=f_x\frac{X-B}{Z}+c_x.
$$

两式相减，定义视差 $d=u_L-u_R$（pixel），得到

$$
Z=\frac{f_xB}{d}.
\tag{5}
$$

由式（5）求导，在焦距和基线已知且固定的条件下，小视差扰动 $\delta d$ 导致的深度扰动为

$$
\delta Z\approx-\frac{Z^2}{f_xB}\delta d.
\tag{6}
$$

如果视差误差的标准差为 $\sigma_d$，则一阶近似下 $\sigma_Z\approx Z^2\sigma_d/(f_xB)$。以 $f_x=800$ pixel、$B=5$ mm、$\sigma_d=0.5$ pixel 为例，深度由 $40$ mm 增加到 $80$ mm 时，深度标准差的近似值由 $0.2$ mm 增至 $0.8$ mm。相同的像素误差对应四倍的空间误差。因而，比较两种立体匹配方法时，平均视差误差与下游三维测量精度并不具有固定比例关系。

同步双目与单目视频虽然共享三角测量的原理，但对场景运动的要求不同。同步双目观察正在变形的组织时，只要两幅图像对应同一瞬时空间点、相机标定有效，组织形变本身并不破坏该时刻的双视图几何。单目跨帧观测则必须额外考虑组织点在两次观察之间的位移。

如果相机运动的真实平移尺度未知，单目多视图重建还存在整体尺度歧义。将式（3）中的场景长度和全部平移量同时乘以 $\alpha>0$，而保持旋转不变，图像投影不会改变。在非退化、标定有效且静态对应正确等条件下，纯图像几何通常只能确定相似变换意义下的结构。已知的双目基线、机器人运动学、器械尺寸及其他物理测距信息，都可以用于补充尺度约束。

单目学习、双目匹配和主动深度测量的根本差异，正在于它们所利用的信息：双目和多视图以观察位置的差异约束空间点；主动测量引入已知投射信号或传播时间；学习式预测则使用训练分布中的统计先验。自监督学习属于训练机制，可以利用前述任何合适的正向观测关系构造目标，但自身并不是一种新的物理传感方式。

## 5. 亮度中的几何信息

几何投影决定像素位置，却不能解释像素强度。内窥镜光源通常靠近组织并随相机运动，光源与表面之间的距离以及入射方向均随观察条件改变。在普通远场照明近似下常被忽略的距离衰减，在这一场景中可能成为影响图像的重要因素。

设一个理想点光源位于 $\mathbf S$，表面点位于 $\mathbf X$，光源和表面点间的距离为 $r=\|\mathbf S-\mathbf X\|_2$，表面指向光源的单位向量为 $\mathbf l=(\mathbf S-\mathbf X)/r$。设表面单位法向为 $\mathbf n$，漫反射率为 $\rho$，$P$ 为吸收辐射尺度与比例常数后的光源强度参数。在各向同性点光源、无阴影、理想 Lambertian 漫反射与线性成像等条件下，记录的强度近似满足

$$
I(\mathbf X)=
\frac{\rho P}{r^2}\max(0,\mathbf n^{\mathsf T}\mathbf l).
\tag{7}
$$

反平方项来自光能在随距离平方增长的球面上的分布；余弦项反映入射光在表面上的投影。因此，即使材料反射率不变，距离和表面朝向的变化也会改变亮度。式（7）不是所有组织与设备的通用辐射模型。

实际组织表面还存在镜面反射。镜面高光的形成与观察方向、入射方向、表面法向和粗糙度有关；当传感器达到饱和时，超过记录范围的强度信息会丢失。对于使用高光附近特征进行匹配的算法，降低亮度或插值填充并不等于恢复真实纹理。此外，光源方向性、镜头渐晕、曝光、自动增益和非线性响应都会改变所记录的像素值。概念上，可以将传感器响应表示为

$$
I_t(\mathbf p)
=g_t\!\left(a_t v(\mathbf p)
[L_{\mathrm d}(\mathbf p)+L_{\mathrm s}(\mathbf p)]\right)
+\epsilon_t,
$$

其中 $L_{\mathrm d},L_{\mathrm s}$ 分别为到达成像系统的漫反射与镜面反射贡献，$v$ 为镜头空间响应，$a_t$ 为曝光和增益相关尺度，$g_t$ 为相机响应及处理过程的简化映射。对于自动曝光发生变化的视频，两个像素值之差不再能直接解释为入射光强之差。

这使几何标定与光度标定成为两个相联系但不同的问题。前者确定空间点投影到哪里，后者确定给定光源与表面条件如何产生亮度。Modrzejewski 等（2020）比较了腹腔镜光照模型及其标定方法；EndoMapper（2023）进一步在实际标定数据中考虑聚光灯照明、光束分布、渐晕与相对增益。[4,6] 对存在自动增益的内窥镜，绝对光照尺度甚至可能不能由当前标定观测单独确定。光度建模的复杂程度应由设备特性、可用标定数据与所需精度共同决定。

### 照明与深度的耦合

近场照明既是跨视图匹配的干扰，又包含与空间距离有关的物理线索。不过，这一线索不是无条件的绝对深度测量。若暂时固定表面朝向及已知光源参数，将式（7）写成 $I=c\rho/r^2$，则变换

$$
r'=\alpha r,\qquad \rho'=\alpha^2\rho
$$

在 $\rho'$ 仍处于允许的物理范围时，使 $I$ 保持不变。因此，单个强度观测不能一般性地区分反射率与距离的变化。已知光源、材料反射先验、表面法向或其他几何信息有助于限制可能的解释，但约束的有效性仍取决于具体的观测条件。

这类耦合不限于光照与深度。相机运动与组织运动、三维结构与焦距、材料参数与外部载荷都可能在观测中形成补偿。能否将这些未知因素分别估计，取决于观测算子对它们的响应是否具有足够的独立性，而不是联合优化的变量越多越好。

## 6. 从几何约束到学习监督

真实临床内窥镜视频中，逐像素、独立测量的深度标签往往难以获取。直接的监督式学习要求预测深度与参考深度进行比较；缺少这种参考时，可以利用几何关系或光度成像模型构造间接监督。

2017 年，Zhou 等利用单目视频中的跨视图重建联合训练深度与相机运动模型。[7] 其几何基础与传统多视图推断相同。设当前图像为 $I_t$，源图像为 $I_s$，当前像素为 $\mathbf p$，对应预测深度为 $D_t(\mathbf p)$；从当前相机坐标到源相机坐标的相对变换为 $(\mathbf R_{st},\mathbf t_{st})$，则对应的源图像位置为

$$
\mathbf q_s(D_t)
=\pi_s\!\left(
\mathbf R_{st}D_t(\mathbf p)\mathbf K_t^{-1}
\widetilde{\mathbf p}+\mathbf t_{st}
\right).
\tag{8}
$$

$\pi_s$ 包含源相机的投影参数，$\mathbf q_s$ 以像素计量。对满足可见性和成像条件的像素，在源图像中对 $\mathbf q_s$ 处的强度进行插值，构造

$$
\mathcal L_{\mathrm{photo}}=
\sum_{\mathbf p\in\Omega_{\mathrm{valid}}}
\psi\!\left[I_t(\mathbf p)-I_s(\mathbf q_s)\right],
\tag{9}
$$

其中 $\Omega_{\mathrm{valid}}$ 是有效观测区域，$\psi$ 是残差惩罚函数。损失的作用是要求预测几何能够解释真实观测，而非要求每个深度值直接接近标签。

传统直接法视觉里程计同样使用光度一致性。例如 Direct Sparse Odometry（DSO）联合估计相机运动和逆深度，并考虑曝光、镜头渐晕与非线性相机响应。[8] 二者的关键区别在于优化对象：直接法主要估计当前序列的几何与运动，自监督深度学习主要估计可以在新图像上进行预测的网络参数。神经场景重建也使用渲染误差，但其优化对象通常是场景的几何和外观表示。这些方法共享正向观测一致性的估计思想，不能因此忽略它们不同的变量、模型与推理条件。

### 损失的敏感性与正确性

设单通道光度残差为 $e(Z)=I_t(\mathbf p)-I_s(\mathbf q_s(Z))$，暂时固定相机位姿与其他像素深度，在可微插值和局部可见性不变的条件下，由链式法则得到

$$
\frac{\partial e}{\partial Z}
=-\nabla I_s(\mathbf q_s)^{\mathsf T}
\frac{\partial\mathbf q_s}{\partial Z}.
\tag{10}
$$

其中 $\nabla I_s\in\mathbb R^2$ 为图像强度对像素坐标的局部梯度，$\partial\mathbf q_s/\partial Z\in\mathbb R^2$ 为像素位置对深度的变化率。前者描述图像是否提供可以辨别的局部信号，后者描述相机运动是否将深度变化转化为像素位移。

若相机仅发生旋转，即 $\mathbf t_{st}=\mathbf 0$，则在理想中心投影模型下 $\pi_s(Z\mathbf R_{st}\mathbf d)=\pi_s(\mathbf R_{st}\mathbf d)$，其中 $\mathbf d=\mathbf K_t^{-1}\widetilde{\mathbf p}$。于是 $\partial\mathbf q_s/\partial Z=\mathbf0$，光度重投影无法由旋转获得深度约束。若图像局部缺少纹理，或投影变化恰好沿局部等亮度方向发生，即使相机存在平移，式（10）也可能接近零。由此可见，非零视差并不保证每个像素都能获得有效监督。

若取局部平方损失 $\mathcal L(Z)=e(Z)^2/2$，其二阶导数为

$$
\mathcal L''(Z)=[e'(Z)]^2+e(Z)e''(Z).
$$

Gauss–Newton 近似仅保留第一项。更一般地，对于协方差 $\boldsymbol\Sigma$ 已知、正定且与状态无关的加性高斯观测噪声，观测均值函数的雅可比为 $\mathbf J$，相应 Fisher 信息矩阵为

$$
\mathbf H=\mathbf J^{\mathsf T}\boldsymbol\Sigma^{-1}\mathbf J.
\tag{11}
$$

小特征值对应局部约束较弱的参数方向；若矩阵在某方向上存在零空间，说明线性化观测在该方向缺少一阶信息。分析实际问题时还需处理尺度自由度、参数耦合、相关误差及先验的影响。非线性模型中的局部秩不足也不能在一般情形下单独证明全局不可辨识。

与弱敏感性不同，光照变化、镜面反射、遮挡和非刚性运动可能使观测模型产生系统性错误。即使某一损失对深度变化非常敏感，其最小值仍可能偏离真实深度。若记参考深度为 $Z^*$，预测深度为 $Z$，以光度损失对深度作小步长梯度下降时，平方深度误差在一阶近似下减小的条件为

$$
(Z-Z^*)\frac{\partial\mathcal L_{\mathrm{photo}}}{\partial Z}>0.
$$

这是一项固定其他变量的局部诊断条件，不是神经网络联合训练的充分收敛条件。由此区分两类困难：观测缺少约束能力，或者观测具有约束能力却受到模型失配影响。第一类困难通常需要增加独立观测或先验，第二类则需要重新处理成像因素、对应关系或残差模型。

## 7. 内窥镜深度方法中的两条光度路线

光度监督的成立需要正确对应、可见性和适当的成像模型。Monodepth2（ICCV 2019）采用最小重投影损失与自动掩膜，减少部分遮挡和运动假设不满足的像素对训练的影响。[9] 这类策略试图从现有观测中筛选有效约束；在内窥镜视频中，还必须考虑相机光源运动带来的外观变化。若所有可见视角都存在相似的光度偏差，仅在多个源帧之间选择较小残差，并不能保证正确深度获得较小损失。

沿着修正观测模型的方向，MonoPCC（MedIA 2025）通过光度不变的循环约束处理亮度波动；DeLightMono（AAAI 2026）则建立照明、反射与深度的分解模型，并对这些分量进行联合优化。[10,11] 两者分别从一致性关系和潜在变量建模入手，而非单纯增加同一种光度损失的权重。针对光度损失的弱敏感性，DECL（IEEE JBHI 2026）研究预测方差抑制及残差校准：通过多个深度假设的方差约束减少预测波动，再利用条件扩散模型细化深度先验。[12] 这种研究与照明补偿的区别在于，其直接对象是深度预测误差，而不仅是图像亮度的变化。

另一条路线并不试图完全消除近场照明的影响，而是直接利用这种影响推断空间结构。LightDepth（ICCV 2023）从单张内窥镜图像预测深度与反射率，由深度估计表面法向，再根据光照衰减合成图像，以实际观测与合成图像之间的差异形成自监督。[13] 其特点是在不依赖跨帧重投影的情况下，利用同一幅图像中的照明信息构造物理一致性。

Lichy 等（CVPR 2022）在近场光度立体研究中以当前深度计算逐像素的光照方向和衰减，将其用于下一尺度的表面法向估计。[14] PPSNet（ECCV 2024）继承这一照明表示，将其构造成逐像素明暗场，并用于监督、深度细化与教师—学生迁移。[15] 两者的观测条件不同：前者研究多幅不同照明条件下的图像，后者主要针对内窥镜单目深度预测。 这使物理知识不再局限于损失函数，而可以参与中间表示及推断过程。相同的物理规律可以用于构造特征、约束表示、生成学习信号或细化预测；其具体价值应由它能够补充的约束以及它与其他信息来源的关系决定。

考虑其中相关性监督的一个数学性质。在光源与光心完全同位的理想点光源模型中，若全部深度乘以常数 $\alpha>0$、表面法向不变，则逐像素明暗场 $S(D)$ 的整体缩放关系为

$$
S(\alpha D)=\alpha^{-2}S(D).
$$

在有效像素集合不变且两个变量的方差非零时，若将文献中的相关性函数具体取为 Pearson 相关系数，则它对正比例缩放不变，所以

$$
\operatorname{corr}(I,S(\alpha D))
=\operatorname{corr}(I,S(D)).
$$

在这些简化条件下，单独的相关性损失不能消除整体深度尺度歧义。这是由相关系数的数学性质得到的推论，而非对 PPSNet 完整系统的性能结论；完整方法还利用深度监督、教师预测和其他先验。[15] 如果光源位置与相机中心存在不可忽略的偏移，或可见性与有效像素集合随缩放改变，上述不变性也需要重新分析。

基础模型的引入为这些研究增加了另一种信息来源：大规模训练所得的统计先验。Depth Anything V2 利用合成数据、教师模型与真实图像伪标签扩大单目深度学习的训练基础，并可进一步适配米制深度预测。[16] EndoDAV 则针对内窥镜视频中深度的时空一致性进行迁移与适配。[17] 统计先验能够补足弱观测条件下的预测能力，但并不自动保证物理尺度、跨设备稳定性和动态测量准确性；这些性质必须分别验证。

由此可形成一个具体的研究问题：当光度监督受到成像干扰时，究竟应当修正原有观测模型、降低无效观测的影响，还是利用照明所包含的额外信息？这些方向并不互斥，也不要求所有算法组件从未出现。不同设计对应不同的观测假设和证据要求，其适用性应在相同任务条件下比较。

## 8. 如何检验观测约束的有效性

一种能够区分监督失效机制的实验，是固定独立参考相机位姿及可见性条件，对具有参考深度 $D^*$ 的图像构造一族受控扰动：

$$
D_\alpha=D^*+\alpha\Delta D,\qquad D_\alpha>0.
$$

这里 $\Delta D$ 是预先指定的空间扰动，$\alpha$ 控制其幅度。逐项计算光度损失 $\mathcal L_{\mathrm{photo}}(D_\alpha)$，可以检查损失曲线的局部斜率、曲率及最优点位置。若损失曲线在真实深度附近近乎平坦，可能说明观测约束较弱；若曲线具有显著变化而最低点偏离真实深度，则应考虑光度模型失配、位姿误差或对应错误。不同扰动方向的响应还可能不同，因此不宜只使用一种全局深度缩放便推断全部几何自由度的监督性质。

这是一个可以由式（10）和式（11）导出的诊断实验设计，而非已完成的实测研究。实际实验需要控制曝光、有效像素集合、相机参考位姿和深度参考误差；对于局部扰动导致的遮挡改变，还须区分观测本身的变化与损失计算协议的变化。

上述分析也决定了论文应当组织何种证据。若研究主张是光照条件破坏了已有监督，首先需要显示条件改变如何影响损失响应，再比较相应的校正机制；若主张是照明信息可以提高深度估计，则需要在控制骨干、训练数据和模型容量的条件下说明该信息的额外价值。二者的研究对象相近，但前者强调估计前提的失效，后者强调可利用信息的增加。仅凭最终深度误差下降，不能同时证明两种机制。

PPSNet 的实验区分了明暗监督、预测细化和迁移等设计，这种分项比较可以检验各组件是否带来收益。不过其 Table 2 中仅加入监督损失的配置在 AbsRel 上略优于完整教师配置，而完整配置的 RMSE 更低。[15] 这说明不同误差指标可能体现不同性质的改进，组合方法不应被描述成在所有指标上均具有单调收益。若要进一步解释物理线索为何产生效果，则需要考察其在不同照明、纹理和几何条件下的作用，而不仅是比较是否启用了某个组件。

数据本身也限定了这些主张可以得到怎样的支持。EndoMapper 提供真实临床流程及标定资料，但真实视频不能自动提供独立的逐像素深度参考。[4] C3VDv2 通过已知几何的硅胶结肠体模建立丰富的定量参考；其加入污染物的序列仍采用清洁模型生成参考几何，非刚性形变序列没有逐像素深度真值。[18] 因此，在污染物表面或真实组织变形的评价中，必须先确认待测对象与参考数据的定义是否一致。DRENDS 则提供动态体模及离体组织的同步立体视频与 ToF 点云，其参考深度处理包含时空滤波和视角变换。[19] 对快速、小幅组织运动的研究，应将滤波可能造成的响应变化纳入验证，而不能直接把处理后的参考序列当作无限精度的瞬时测量。

空间重建、动态感知与导航的共同基础，是在明确的成像条件下建立可靠的观测对应。针孔几何限定了单次投影能够提供的信息，光度模型揭示了像素强度所包含的其他线索，而多视角约束、学习先验和主动观测则以不同方式补充这些信息。对于一个新的视觉任务，真正需要确定的是目标变量、可获得的独立约束及其误差边界。其余方法选择建立在这一认识之上。

## 参考文献

[1] Hartley, R., Zisserman, A. *Multiple View Geometry in Computer Vision*. 2nd ed., 2004. [作者提供的章节资料](https://www.robots.ox.ac.uk/~vgg/hzbook/hzbook2/HZfigures.html)。

[2] Szeliski, R. *Computer Vision: Algorithms and Applications*. 2nd ed., 2022. [教材](https://szeliski.org/Book/)。

[3] Kannala, J., Brandt, S. S. A generic camera model and calibration method for conventional, wide-angle, and fish-eye lenses. *IEEE TPAMI*, 2006. [DOI](https://doi.org/10.1109/TPAMI.2006.153)。

[4] Azagra, P., et al. Endomapper dataset of complete calibrated endoscopy procedures. *Scientific Data*, 10, 671, 2023. [DOI](https://doi.org/10.1038/s41597-023-02564-7)。

[5] Zhang, Z. A flexible new technique for camera calibration. *IEEE TPAMI*, 2000. [DOI](https://doi.org/10.1109/34.888718)。

[6] Modrzejewski, R., et al. Light modelling and calibration in laparoscopy. *IJCARS*, 2020. [DOI](https://doi.org/10.1007/s11548-020-02161-8)。

[7] Zhou, T., et al. Unsupervised learning of depth and ego-motion from video. CVPR, 2017. [论文](https://openaccess.thecvf.com/content_cvpr_2017/html/Zhou_Unsupervised_Learning_of_CVPR_2017_paper.html)。

[8] Engel, J., Koltun, V., Cremers, D. Direct sparse odometry. *IEEE TPAMI*, 2018. [DOI](https://doi.org/10.1109/TPAMI.2017.2658577)。

[9] Godard, C., et al. Digging into self-supervised monocular depth estimation. ICCV, 2019. [论文](https://openaccess.thecvf.com/content_ICCV_2019/html/Godard_Digging_Into_Self-Supervised_Monocular_Depth_Estimation_ICCV_2019_paper.html)。

[10] Wang, Z., et al. MonoPCC: Photometric-invariant cycle constraint for monocular depth estimation of endoscopic images. *Medical Image Analysis*, 102, 103534, 2025. [DOI](https://doi.org/10.1016/j.media.2025.103534)。

[11] Ou, M., et al. DeLightMono: Enhancing self-supervised monocular depth estimation in endoscopy by decoupling uneven illumination. AAAI, 2026. [DOI](https://doi.org/10.1609/aaai.v40i10.37766)。

[12] Lu, D., et al. Beyond photometric consistency: Addressing loss insensitivity to depth noise in endoscopic estimation via error calibration. *IEEE JBHI*, early access, 2026. [DOI](https://doi.org/10.1109/JBHI.2026.3729759)。

[13] Rodríguez-Puigvert, J., et al. LightDepth: Single-view depth self-supervision from illumination decline. ICCV, 2023. [论文](https://openaccess.thecvf.com/content/ICCV2023/html/Rodriguez-Puigvert_LightDepth_Single-View_Depth_Self-Supervision_from_Illumination_Decline_ICCV_2023_paper.html)。

[14] Lichy, D., Sengupta, S., Jacobs, D. W. Fast light-weight near-field photometric stereo. CVPR, 2022. [DOI](https://doi.org/10.1109/CVPR52688.2022.01228)。

[15] Paruchuri, A., et al. Leveraging near-field lighting for monocular depth estimation from endoscopy videos. ECCV, 2024. [论文](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/4784_ECCV_2024_paper.php)。

[16] Yang, L., et al. Depth Anything V2. NeurIPS, 2024. [项目](https://depth-anything-v2.github.io/)。

[17] Zhou, Z., et al. EndoDAV: Depth Any Video in Endoscopy with Spatiotemporal Accuracy. MICCAI, 2025. [论文](https://papers.miccai.org/miccai-2025/0288-Paper1355.html)。

[18] Golhar, M. V., et al. C3VDv2 - Colonoscopy 3D video dataset with enhanced realism. *Scientific Data*, 2026. [DOI](https://doi.org/10.1038/s41597-026-07471-1)。

[19] Loza-Galindo, G., et al. A dataset for depth in robotic endoscopy with dynamic scenarios (DRENDS). *Scientific Data*, 2026. [DOI](https://doi.org/10.1038/s41597-026-07775-2)。

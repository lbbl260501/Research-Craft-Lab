---
id: K-BME-MECH-0001
source_id: B-FUNG-2
source_edition: "Biomechanics: Mechanical Properties of Living Tissues, 2nd ed., 1993"
source_sha256: "9a86d3f6dc33ec9e61a47c3e0643c20a482f061506ba62e06c56c3ed140dc2fe"
source_pages: "PDF pp.33–34; printed pp.11–12; Chapter 1, §1.6"
reading_scope: "§1.6 and relevant transition paragraph; not whole-book reading"
formula_reviewed: false
figures_reviewed: false
status: "original synthesis; source section checked"
---

# 为什么组织力学不能只从求解微分方程开始？

**研究对象。** 活体组织的运动、形变与受力既受基本物理规律约束，也取决于组织的材料属性、微观结构和实际工作环境。仅给出一个看似合理的微分方程，并不足以构成可靠的生物力学模型。

## 从真实组织到可检验模型

Fung 在第二版第 1 章 §1.6 给出一条逐层构造研究问题的路径，可以重组为以下四个必要环节：

| 环节 | 真正要决定的事 | 常见困难 |
| --- | --- | --- |
| 对象识别 | 组织、器官的形态、解剖和微观结构 | 单一观测尺度难以描述全部结构 |
| 模型形成 | 材料性质、本构关系、守恒规律和边界条件 | 组织非线性、历史依赖、样本难以保持原位状态 |
| 问题求解 | 将模型转成可以求解的边值问题 | 复杂几何、非线性和参数未知 |
| 独立检验 | 与生理实验比较，修正假设并估计参数 | 实验测量与模型变量未必一一对应 |

作者特别指出，生物组织的本构关系既是模型求解的前提，又常常依赖实验才能辨识。因此，“先把材料模型写出来再求解”并不一定能形成封闭的研究链：必须检查材料规律是否被实际数据支持。

## 一个教学性的数学重构（不是原书公式转录）

在连续介质描述中，可把动力学与材料规律分开：

\[
\nabla\!\cdot\boldsymbol{\sigma}+\mathbf b=\rho\mathbf a,
\qquad
\boldsymbol{\sigma}=\mathcal C(\boldsymbol{\varepsilon};\boldsymbol\theta).
\]

这里，\(\boldsymbol\sigma\) 为应力，\(\mathbf b\) 为体力密度，\(\rho\) 为密度，\(\mathbf a\) 为加速度；\(\mathcal C\) 表示候选本构模型，\(\boldsymbol\varepsilon\) 为应变描述，\(\boldsymbol\theta\) 是未知材料参数。若组织存在粘弹性或加载历史效应，\(\mathcal C\) 还必须包含相应的时间变量或内部状态。这只是帮助理解两类方程职责的概括写法，非对任意大变形组织的完整模型。

由此产生两类不同问题：**前向问题**是在已知材料规律、初边值条件后预测组织响应；**反向问题**是通过观测响应推断未知参数或材料机制。反向推断是否唯一，不能仅凭前向数值求解能够收敛来判断。

## 对科研设计的启示（本稿综合）

Fung 的路径能够帮助区分三个经常混为一谈的问题：**模型是否表达了恰当物理机制、参数是否能被观测辨识、数值方法是否能正确求解。** 它们需要不同的理论或实验依据。因此，对计算医学模型的评价不宜只报告预测误差，还应说明模型假设、实验测量与独立验证条件。

**来源与核验边界：** Fung, *Biomechanics: Mechanical Properties of Living Tissues*, 2nd ed. (1993), Chapter 1 §1.6, PDF pp.33–34（书内 pp.11–12）。上述四阶段表格和数学表达是 Research Craft Lab 的原创教学重构；不是作者原文的逐句翻译，也不表示全书已经核读。原版图表、公式与后续章节仍待按需精读。
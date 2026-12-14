# solved-jepa

<div align="center">

**Tracking the "solved JEPA" story and the JEPA representation-collapse frontier**

2026-12-13 / 2026-12-14 · 浙江大学博士生 Junhan Sun（孙俊涵，[@DavidSunok47](https://x.com/DavidSunok47)）X 帖文事件 · 论文 / 代码 / 主图 / 时间线

![Status](https://img.shields.io/badge/status-tracking-2ea44f?style=flat-square)
![Updated](https://img.shields.io/badge/updated-2026--12--14-blue?style=flat-square)
![Topic](https://img.shields.io/badge/topic-JEPA%20%C2%B7%20collapse%20%C2%B7%20world%20models-8b5cf6?style=flat-square)

</div>

> **一句话摘要（截至 2026-12-14）**
> 2026 年 12 月 13 日晚，浙江大学计算机学院一年级博士生孙俊涵（Junhan Sun）在 X 发文称“已经彻底解决 JEPA”，并预告多模态时代与开源；Yann LeCun 在该帖下回复了一个表情。截至 12 月 14 日，与该声明对应的新论文、新代码与新权重尚未公开；目前可核验、可运行的公开成果是 **INTACT**（arXiv:2607.26056）、**SADL**（arXiv:2611.21596）及评测套件 **CLEAR-LeWM**。本仓库以中立方式归档事件时间线、帖文与截图、相关论文、官方主图、核心结果和持续追踪入口，不对任何个人作评价，也不将声明本身视为已验证结论。

---

## 目录

- [1. 最新动态：2026-12-13 “solved JEPA” 声明](#1-最新动态2026-12-13-solved-jepa-声明)
  - [1.1 X 原帖与回应](#11-x-原帖与回应)
  - [1.2 两张讨论截图](#12-两张讨论截图)
  - [1.3 截至 12-14 的公开状态](#13-截至-12-14-的公开状态)
- [2. 已有公开工作（可运行、可复现）](#2-已有公开工作可运行可复现)
  - [2.1 INTACT：无搜索的意图到动作 JEPA](#21-intact无搜索的意图到动作-jepa)
  - [2.2 SADL：从供需几何直接约束编码器](#22-sadl从供需几何直接约束编码器)
  - [2.3 CLEAR-LeWM：可审计的 JEPA 世界模型评测套件](#23-clear-lewm可审计的-jepa-世界模型评测套件)
- [3. 技术脉络：JEPA 为什么会坍缩，社区如何一步步处理](#3-技术脉络jepa-为什么会坍缩社区如何一步步处理)
- [4. 最新 arXiv 论文追踪](#4-最新-arxiv-论文追踪)
- [5. 如何核验与持续追踪](#5-如何核验与持续追踪)
- [6. 引用](#6-引用)
- [7. 来源与免责声明](#7-来源与免责声明)

---

## 1. 最新动态：2026-12-13 “solved JEPA” 声明

### 1.1 X 原帖与回应

| 时间（北京时间） | 平台 | 内容（归档） |
| --- | --- | --- |
| 2026-12-13 晚 | X [@DavidSunok47](https://x.com/DavidSunok47) | 原帖为三行英文：**“I've completely solved JEPA. A new era—the multimodal era—is coming. I will open-source it.”**（中文大意：“我已经彻底解决了 JEPA。一个新时代——多模态时代——即将到来。我会将其开源。”） |
| 原帖发布约 40 分钟后 | X 评论区 | 据媒体记录，作者补充表示“真正的 AI 革命要来了，大语言模型确实走错了路”。 |
| 原帖发布约 6 小时后 | X 评论区 | Yann LeCun（JEPA 架构提出者）在该帖下回复了一个表情。该表情仅代表其个人互动，不构成对声明技术内容的验证或背书。 |
| 2026-12-14 | 中文科技媒体、ToolAI 等 | 多家媒体跟进报道；ToolAI 核对公开主页后指出，当时尚无与该声明对应的新仓库、论文或权重；媒体亦提及作者将新论文暂命名为《真正的智能》，并称下周会有预告（该名称与时间表来自媒体转述，未经独立核实）。 |

**声明涉及的技术方向（据截图与媒体转述）**：先把 JEPA 训练稳定、消除表征坍缩（collapse），再扩展到多模态与更多 benchmark，并主张在多个 benchmark 上达到 SOTA。上述均为帖文或社区讨论中的表述，尚待论文、代码与独立复现验证。

### 1.2 两张讨论截图

以下两张截图由分享者提供，用于记录 2026-12-13/14 前后围绕该声明的社区讨论背景。**截图中的文字（包括其中可能的个人表述与互动）仅作信息归档，本仓库不对任何个人作评价，也不将截图内容视为技术结论。**

<table>
<tr>
<td align="center" width="38%">
<a href="assets/screenshots/discussion-1-wechat.jpg"><img src="assets/screenshots/discussion-1-wechat.jpg" width="100%" alt="讨论截图 1：聊天记录"></a>
<br><sub><b>截图 1</b>：围绕“JEPA 是否已被解决”的聊天讨论记录</sub>
</td>
<td align="center" width="62%">
<a href="assets/screenshots/discussion-2-moments.jpg"><img src="assets/screenshots/discussion-2-moments.jpg" width="100%" alt="讨论截图 2：朋友圈动态"></a>
<br><sub><b>截图 2</b>：同一话题下的一条朋友圈动态（转述了截图 1 及研究背景）</sub>
</td>
</tr>
</table>

**截图 1 中的技术性信息摘要（中立转述）**：

- 社区猜测其路线是：**先把 JEPA 训练得非常稳定、不再 collapse，然后扩展到更多任务与多模态**；
- 截图中的回复表示该方向判断正确，并称结果较多、在多个 benchmark 上达到 SOTA；
- 同时提到外界关心的问题：**是否与 LeCun 本人交流、他如何评价**。此类信息在论文与代码公开前无法独立核验。

**截图 2 的背景信息**：内容与研究指导、论文传播及上述技术判断相关；其中主观评价性语句本仓库不予摘录、引用或评价。

### 1.3 截至 12-14 的公开状态

| 类别 | 状态（2026-12-14 核对） | 证据 / 链接 |
| --- | --- | --- |
| 12-13 声明对应的新论文 | 尚未检索到 | arXiv、个人主页与媒体核对均未见 |
| 12-13 声明对应的新代码仓库 | 尚未公开 | GitHub [DavidSunok](https://github.com/DavidSunok) 最近更新为 `CLEAR-LeWM`（2026-12-04） |
| 12-13 声明对应的模型权重 / 数据集 | 尚未公开 | Hugging Face [DavidSunok](https://huggingface.co/DavidSunok) 仅有 `DavidSunok/SADL` |
| 已公开、可运行的 JEPA 代码 | 可获取 | [zju3dv/INTACT-JEPA](https://github.com/zju3dv/INTACT-JEPA) · [zju3dv/SADL](https://github.com/zju3dv/SADL) · [zju3dv/CLEAR-LeWM](https://github.com/zju3dv/CLEAR-LeWM) |
| 现有公开成果覆盖范围 | 四个视觉控制任务 + 图像分类基准 | PushT / Cube / Reacher / TwoRoom，ImageNet-100、ImageNet-LT、Galaxy10、Imagenette 等 |
| “多模态 / 通用能力”声明 | **待论文与代码公开后验证** | 见 [5. 如何核验](#5-如何核验与持续追踪) |

**已有公开结果的量化摘要**（来自论文摘要与官方仓库）：

| 指标 | 数值 | 来源 |
| --- | --- | --- |
| SADL 十随机种子坍缩率 | **50% → 0%** | SADL arXiv:2611.21596 |
| SADL 训练 1 epoch 后编码器有效秩 | 基线的 **3.4–6.4×** | SADL arXiv:2611.21596 |
| SADL 潜空间预测误差 | 降至基线的 **1/20–1/303** | SADL arXiv:2611.21596 |
| INTACT 单 epoch 无搜索 Direct 宏平均成功率 | **95.61 ± 0.59%** | INTACT arXiv:2607.26056v2 / 官方仓库 |
| INTACT 可选局部验证（Guarded A，384 候选） | **96.58 ± 0.44%** | INTACT 官方仓库 |
| 规划侧延迟 | 相对 CEM **约 300×** 降低（约 1.48 s → 3.9–4.8 ms） | INTACT 论文主图与摘要 |
| INTACT + SADL（四任务、1 epoch、3 seeds） | 平均 Direct 成功率 **28.2% → 95.6%** | SADL / INTACT 官方仓库 |
| 仿真训练、零样本真机场景（ClickBell） | **60%** 成功率 | INTACT 论文摘要 |

> 以上数字仅适用于其各自论文设定的任务、协议与评测口径；它们是否能推出“彻底解决 JEPA / 多模态时代到来”的结论，需要等待新工作公开并接受独立复现。

---

## 2. 已有公开工作（可运行、可复现）

### 2.1 INTACT：无搜索的意图到动作 JEPA

> **INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models**
> Junhan Sun, Qizhao Geng, Jiawei Du, Haoyan Xu, Yuchen Wang, Mingzhe Liu, … Hao Zhao<sup>†</sup>, Guofeng Zhang<sup>†</sup> 等
> 浙江大学 CAD&CG 全国重点实验室 · 清华大学 AIR · RoboParty Lab · InSpatio 等
> arXiv: [2607.26056](https://arxiv.org/abs/2607.26056)（v1 2026-07-28，v2 2026-12-03） · 项目页：[zju3dv.github.io/INTACT-JEPA](https://zju3dv.github.io/INTACT-JEPA/) · 代码：[zju3dv/INTACT-JEPA](https://github.com/zju3dv/INTACT-JEPA)（MIT）

![INTACT 主图](assets/figures/intact_teaser.png)

<sub>**图 1**：INTACT 主图（arXiv:2607.26056v2 Fig. 1）。左：与 LeWM + CEM（300×30，9,000 候选）的配对对比；中：共享的 intent-to-action 算子（无需 CEM、无需额外训练阶段）；右：仅 1 epoch、1/10 训练预算、约 1/300 规划延迟，以及表征质量（kNN 与成功率）的线性相关诊断。图片版权归论文作者。</sub>

**核心思路**：潜在世界模型通常需要“给定当前状态和动作，预测下一状态”；部署时需要反向求解——采样大量候选动作、预测结果、再搜索（如 CEM / MPPI）。INTACT 把反向问题放进世界模型训练中：每条专家轨迹提供两种意图——物理意图（真实下一步潜变量之差 $z_{t+1}-z_t$）与部署意图（目标潜变量减去当前状态）；一个**共享的 intent-to-action 算子**同时学习二者，使目标条件控制可以直接从视觉目标映射到动作计划（Direct 模式），局部逆动力学监督则塑造对动作有用的表征。

**主要结果**（论文摘要与官方仓库）：

- 四个视觉控制任务（PushT、Cube、Reacher、TwoRoom）仅 1 epoch 端到端训练，无搜索 Direct 控制宏平均成功率 **95.61%**；
- 规划器延迟相对 CEM 降低约 **300×**（约 1.48 s → 3.9–4.8 ms）；
- 可选局部验证（Guarded A）使用 **384** 个候选（而非 9,000）即可达到 **96.58%**；
- 消融显示只做局部监督或只做目标监督都达不到共享构造的效果；表征诊断（kNN / CKA 等）与控制成功率强相关；
- 仿真训练后不做真机微调，在未见过的真实机器人场景 ClickBell 上达到 **60%** 成功率。

<table>
<tr>
<td align="center" width="48%">
<img src="assets/figures/intact_tsne.png" width="100%" alt="INTACT shared representation evolution">
<br><sub><b>图 2</b>：共享表征从 E1 到 E5 的演化（2D / 3D t-SNE；颜色对应四个任务），E1 rank 19.5 / SR 30.8% → E5 rank 107.1 / SR 91.7%（arXiv:2607.26056v2 Fig. 6）。</sub>
</td>
<td align="center" width="52%">
<img src="assets/figures/intact_clickbell.png" width="100%" alt="INTACT ClickBell real robot">
<br><sub><b>图 3</b>：ClickBell 真机定性结果。LeWM 出现任务精度低、选错手臂、漏掉目标等失败，INTACT 仿真训练后直接部署成功（arXiv:2607.26056v2 Fig. 8）。</sub>
</td>
</tr>
</table>

> **时间线（官方仓库 README）**：2026-07-28 论文 / 项目页 / 影片发布 → 2026-08-06 开源训练与评测代码 → 2026-09-14 修正评测协议，任务特定 E1 INTACT 达到 95.61% / Guarded 96.58% → 2026-12-01 增加与 SADL 联动的训练入口（四任务 1 epoch 平均 Direct 成功率 28.2% → 95.6%，3 seeds）。

---

### 2.2 SADL：从供需几何直接约束编码器

> **SADL: On the Demand-Supply Geometry of Representation Collapse**
> Junhan Sun, Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han, Hanru Bai, Yanzhao Zhang, Hao Zhao<sup>†</sup>, Guofeng Zhang<sup>†</sup>
> 浙江大学 CAD&CG 全国重点实验室 · RoboParty Lab · 阿里巴巴集团 · 清华大学 AIR · InSpatio
> arXiv: [2611.21596](https://arxiv.org/abs/2611.21596)（2026-11-16，49 页） · 项目页：[zju3dv.github.io/SADL](https://zju3dv.github.io/SADL/) · 代码：[zju3dv/SADL](https://github.com/zju3dv/SADL)（MIT） · 权重/数据：[DavidSunok/SADL](https://huggingface.co/DavidSunok/SADL)

![SADL 总览](assets/figures/sadl_overview.png)

<sub>**图 4**：SADL 总览（arXiv:2611.21596v1 Fig. 1）。左：编码器输出 $H$ 经投影器得到 $Z$，预测器预测下一时刻潜变量；右：SADL 在原目标之外加入一项按需启用的供给正则 $\mathcal{L}_{\text{SADL}}=\lambda_D\mathcal{D}(Z)+\lambda_S\mathcal{S}(H,\operatorname{sg}(Z))$。需求 $q=\sqrt{q_{\text{reg}}q_{\text{exc}}}$ 由 $Z$ 决定，供给 $k=\min(k_{\text{exc}},k_{\text{tr}})$ 由“激发”和“传输”两项中较弱者决定，仅当 $k<q$ 时直接约束编码器 $H$。图片版权归论文作者。</sub>

**问题诊断**：在 JEPA 中，即使投影器输出 $Z$ 被很好地约束，也不能阻止表征坍缩。作者发现，从初始化开始，编码器表征 $H$ 就被不同输入**共享的分量**主导；带 BatchNorm 的投影器会减去这一共享分量，因此只在投影器之后施加的正则无法纠正它。结果，表征之间的差异不断缩小直至坍缩。

**方法要点**：

- **需求（Demand）** $q=\sqrt{q_{\text{reg}}q_{\text{exc}}}$：从当前 $Z$（stop-gradient）计算，包含正则项满足程度与样本差异两部分的几何平均；
- **供给（Supply）** $k=\min(k_{\text{exc}},k_{\text{tr}})$：$k_{\text{exc}}$ 衡量 $H$ 中有多少变化来自不同样本、分布在多少方向上；$k_{\text{tr}}$ 根据 $H$ 与 $Z$ 的线性关联，估计 $H$ 的差异有多少能传到投影输出；
- **按需约束**：仅当供给低于需求时，额外纠正信号直接作用于编码器 $H$；两者匹配后惩罚归零；
- **不增加**辅助网络、额外可训练参数或架构改动，可作为插件与不同 Demand Regularizer（SIGReg、VISReg、QQWorld、Energy-Gaussian、VIC、Student-t、GMM-Ring 等）配合。

**主要结果**：

- 单任务与四任务联合训练的 LeWM / INTACT 实验中，十个随机种子的**坍缩率从 50% 降到 0%**；
- 训练 1 epoch 后，编码器有效秩是未加 SADL 基线的 **3.4–6.4 倍**，潜空间预测误差降至基线的 **1/20–1/303**；
- 无需额外调参，损失权重跨数量级变化仍保持稳健；配合多种 Demand Regularizer，INTACT 平均无搜索控制成功率超过 **95%**；
- 与 INTACT 联用（四任务、1 epoch、3 seeds）：平均 Direct 成功率 **28.2% → 95.6%**；
- 在四个图像数据集上（ImageNet-100、ImageNet-LT、Galaxy10、Imagenette 等）一致提升准确率与跨随机种子稳定性。

<table>
<tr>
<td align="center" width="50%">
<img src="assets/figures/sadl_representation_geometry.png" width="100%" alt="SADL representation geometry">
<br><sub><b>图 5</b>：INTACT+SADL 在 Epoch 1 的真实表征分布（3D PCA，四任务颜色编码；不同 Demand Regularizer 对应不同 SR）。底部展示由真实潜变量构成的 2D glyph “J / E / P / A”（arXiv:2611.21596v1 Fig. 5）。</sub>
</td>
<td align="center" width="50%">
<img src="assets/figures/sadl_image_classification.png" width="100%" alt="SADL image classification results">
<br><sub><b>图 6</b>：ImageNet-LT 与 Galaxy10 上的注意力图、共享三维特征几何以及在线验证曲线对比；基线更易出现表征退化，SADL 收敛更快、更稳定（arXiv:2611.21596v1 Fig. 3）。</sub>
</td>
</tr>
</table>

> 据媒体记录，SADL 发布后曾获 LeCun 转发并回复“Nice”；INTACT 发布时也曾获其点赞。此类互动属于社区反馈，不替代独立复现。

---

### 2.3 CLEAR-LeWM：可审计的 JEPA 世界模型评测套件

> **CLEAR-LeWM** — An auditable and reproducible evaluation suite for LeWM-compatible latent world models
> Junhan Sun, Guofeng Zhang<sup>†</sup>, Hao Zhao<sup>†</sup>（浙江大学 CAD&CG · 清华大学）
> 代码：[zju3dv/CLEAR-LeWM](https://github.com/zju3dv/CLEAR-LeWM)（MIT，v0.3.0） · 站点：[davidsunok.github.io/CLEAR-LeWM](https://davidsunok.github.io/CLEAR-LeWM/)

- 独立社区评测项目（非 LeWM 官方发布）；冻结可比目标、修复任务语义、审计随机基线，并记录可复现的评测溯源；
- 覆盖四个任务（PushT、Cube、Reacher、TwoRoom），提供 `official`（历史兼容）、`moderate`、`strict` 等显式版本化的判分口径（SADL / INTACT 论文中使用 CLEAR-LeWM v0.8 作为评测协议之一）；
- 提供 FAST 训练 I/O：四任务几何平均加载加速 **17.87×**（PushT 5.79×、Cube 37.72×、Reacher 30.77×、TwoRoom 15.15×），并有源等价性审计。

---

## 3. 技术脉络：JEPA 为什么会坍缩，社区如何一步步处理

**什么是表征坍缩（representation collapse）**：JEPA（Joint-Embedding Predictive Architecture）在抽象表征空间而非像素/词元空间做预测——编码器把观测映射到潜变量，预测器根据上下文和目标预测另一视图/未来时刻的潜变量。若没有防坍缩机制，编码器可能“偷懒”把所有输入映射成同一个向量：预测误差趋近于零，但模型什么也没学到。

| 时间 | 工作 | 防坍缩 / 稳定化机制 | 关键进展 |
| --- | --- | --- | --- |
| 2023 | [I-JEPA](https://arxiv.org/abs/2301.08243) | EMA 目标编码器 + 停止梯度 | 图像表征的 JEPA 奠基作 |
| 2024–2025 | V-JEPA / [V-JEPA 2](https://arxiv.org/abs/2506.09985) | 大规模视频预训练 + EMA 等 | 视频表征与机器人规划 |
| 2025-11 | **[LeJEPA](https://arxiv.org/abs/2511.08544)** | **SIGReg**：把嵌入约束为各向同性高斯；无 EMA / teacher-student / stop-grad | 单一超参数、线性复杂度、约 50 行代码；ViT-H/14 线性探测 79% |
| 2026-03 | **[LeWM](https://arxiv.org/abs/2603.19312)** | 下一嵌入预测损失 + 高斯潜变量正则（SIGReg）；两项损失、一个超参数 | 约 15M 参数，单 GPU 数小时；从像素端到端稳定训练；规划最高快 48× |
| 2026-07 | **[INTACT](https://arxiv.org/abs/2607.26056)** | 共享 intent-to-action 算子；意图空间与动作空间对齐 | 无搜索控制 95.61%，规划延迟约降 300×；与 SADL 联用显著提升早期稳定性 |
| 2026-10 | **[Drive vs. Decay](https://arxiv.org/abs/2610.02344)** | 训练动力学理论：驱动力 $\gamma$ 与衰减 $\sigma$ 的谱竞争 $\mu_i=\gamma_i/\sigma_i$；提出 ResidualPred | 统一解释预测器尺度、掩码率、EMA 等启发式；800+ Tabular-JEPA 验证；NeurIPS 2026 |
| 2026-11 | **[SADL](https://arxiv.org/abs/2611.21596)** | 需求–供给几何：只当编码器供给 $k$ 小于投影输出需求 $q$ 时直接约束 $H$ | 坍缩率 50% → 0%，有效秩 3.4–6.4×，预测误差降至 1/20–1/303；无额外参数 |
| 2026-11 | **[Platonic Reasoning](https://arxiv.org/abs/2611.41696)** | 用纯文本训练 **Platonic JEPA** 对齐冻结多模态编码器（anchor） | 109M 文本 JEPA 与 DINOv2 对齐优于至多 284B 的语言模型；10 对样本即可对物理仿真做开放问题推理 |
| 2026-12 | LeVJEPA Scaling Laws（[2612.06223](https://arxiv.org/abs/2612.06223)） | 端到端视频 JEPA 缩放律 | 5.5M–1.01B 编码器、约 17 万小时视频；测试损失与下游任务表现强相关 |

### 3.1 LeJEPA：SIGReg 与各向同性高斯

![LeJEPA SIGReg](assets/figures/lejepa_sigreg_1.png)

<sub>**图 7**：Sketched Isotropic Gaussian Regularization（SIGReg）示意（arXiv:2511.08544v3 Fig. 2 右侧：沿随机一维投影优化正态性统计量）。SIGReg 约束嵌入分布逼近各向同性高斯，是 LeJEPA / LeWM 以及后续多项工作的防坍缩基石。图片版权归论文作者。</sub>

- 论文：**LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics**（Randall Balestriero, Yann LeCun；arXiv:2511.08544，2025-11-11）；
- 贡献：给出 JEPA 的综合理论，指出各向同性高斯是使下游预测风险最小化的最优嵌入分布；提出 SIGReg；单一权衡超参数、线性时间与内存、无需 stop-gradient / teacher-student / 超参数调度器，约 50 行代码即可实现；
- 结果示例：ImageNet-1K 预训练 + 冻结骨干线性评估，ViT-H/14 达到 **79%**。

### 3.2 LeWorldModel（LeWM）：两项损失、单卡可训

![LeWM pipeline](assets/figures/lewm_pipeline.png)

<sub>**图 8**：LeWorldModel 训练流程（arXiv:2603.19312v3 Fig. 1）。编码器把帧观测映射为低维潜变量，预测器根据动作预测下一嵌入；训练目标仅包含下一嵌入预测损失与 SIGReg 正则。图片版权归论文作者。</sub>

![LeWM PushT rollout](assets/figures/lewm_pusht_rollout.png)

<sub>**图 9**：LeWM 在 PushT 上的潜空间规划 rollout 可视化（论文补充材料中的 strip 图）。LeWM 约 15M 参数、单张 GPU 数小时可训、可调损失超参数从 6 个减到 1 个，规划速度最高提升 48×。图片版权归论文作者。</sub>

- 论文：**LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels**（Lucas Maes, Quentin Le Lidec, Damien Scieur, Yann LeCun, Randall Balestriero；arXiv:2603.19312，2026-03-13）；
- 意义：LeWM 是此前 SADL / INTACT 实验的主要基础模型之一，SADL 的坍缩诊断与修复实验即以 LeWM 与 INTACT 为载体。

### 3.3 Drive vs. Decay：JEPA 早期训练稳定性的理论

![Drive vs Decay phase](assets/figures/drive_decay_phase.png)

<sub>**图 10**：驱动–衰减框架预测的 Tabular-JEPA 经验相图（arXiv:2610.02344v1 Fig. 4）。横轴为预测器尺度 $\log_{10}(\alpha)$，纵轴为上下文掩码比例，颜色为 probe score；红线附近对应学习（$\mu=\gamma/\sigma>1$）与坍缩（$\mu<1$）的相边界。图片版权归论文作者。</sub>

- 论文：**Drive vs. Decay: On the Training Dynamics of Joint-Embedding Predictive Architectures**（José Lucas De Melo Costa, Seong Woo Ahn, Fabrice Popineau, Arpad Rimmel, Bich-Liên Doan；arXiv:2610.02344，2026-10-01；NeurIPS 2026 Main Track）；
- 贡献：在平凡不动点附近线性化 JEPA 梯度流，得到驱动力 $\gamma$ 与衰减 $\sigma$ 的竞争；每模稳定比 $\mu_i=\gamma_i/\sigma_i$ 分解为数据侧与预测器侧两项，不稳定模的数量对应可出现的表征秩；提出 **ResidualPred**（初始化时注意力偏向恒等映射的 Transformer 预测器），在表格基准与 I-JEPA（CIFAR-10/100、STL-10、ImageNet）上提升有效秩与下游准确率。

### 3.4 Platonic Reasoning：用纯文本训练 JEPA 去理解多模态科学数据

![Platonic Reasoning ceiling](assets/figures/platonic_ceiling.png)

<sub>**图 11**：Anchor 设定对齐上限（arXiv:2611.41696v1 Fig. 3）。同一个世界 $z\sim p$ 可由文本以措辞 $\nu_1$ 渲染、由图像以颜色 $\nu_2$ 渲染；(b) 好的 anchor（如 DINOv2）只编码世界 $z$，文本 JEPA 可在旋转意义下与其对齐；(c) 差 anchor 同时编码干扰 $\nu_2$，任何文本编码器都无法恢复颜色，产生错配下界。图片版权归论文作者。</sub>

![Platonic Reasoning simulation modalities](assets/figures/platonic_teaser_sim.png)

<sub>**图 12**：论文使用的 The Well 物理仿真多模态输入示例（浮力 buoyancy、压力 pressure、速度 x/y 场）。Platonic Reasoning 仅用 10 对样本，即可让语言模型对这类无配对文本的科学模态回答盲测开放问题，表现超过在同批样本上微调的 Qwen3.8 与 Gemma 4 等开源 VLM。图片版权归论文作者。</sub>

- 论文：**Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data**（Randall Balestriero, Yann LeCun；arXiv:2611.41696，2026-11-30）；
- 四个要素：模态的冻结编码器（anchor）、关于该模态的**无配对文本**、通用语言模型、少量配对样本（实验中仅 10 对）；
- **Platonic View Search（PVS）** 自动寻找好的文本视图：109M 参数的 Platonic JEPA 仅用 Wikipedia 训练，与 DINOv2 的对齐效果优于参数量最高达 284B 的语言模型；一个线性映射即可连接 anchor 与 Platonic JEPA，并把对齐转化为两种推理配方（纯文本微调解码器，或免训练上下文检索）。

### 3.5 防坍缩路径对照表

| 方法 | 约束位置 | 约束信号 | 额外组件 / 参数 | 超参数复杂度 |
| --- | --- | --- | --- | --- |
| EMA / stop-gradient（I-JEPA、V-JEPA 等） | 目标编码器 / 预测路径 | 非对称架构防坍缩 | 目标编码器、停止梯度 | 多（EMA 动量、调度等） |
| **LeJEPA / LeWM（SIGReg）** | 投影输出 $Z$ | 各向同性高斯嵌入分布 | 无 EMA / teacher-student | 少（LeWM 仅 1 个损失超参数） |
| **Drive vs. Decay（ResidualPred）** | 预测器初始化 | 理论预测的相边界与稳定比 $\mu$ | 改变预测器结构 | 由理论指导 |
| **SADL** | 编码器 $H$（按需） | 需求 $q$ 与供给 $k=\min(k_{\text{exc}},k_{\text{tr}})$ 的缺口 | **无**额外网络 / 参数 / 架构改动 | 1 个（对量级跨度鲁棒） |
| **Platonic Reasoning** | 文本侧 JEPA | 纯文本视图对齐冻结 anchor | 文本 JEPA + 线性映射 | 少量配对样本（10 对） |

---

## 4. 最新 arXiv 论文追踪

完整快照见 **[docs/latest-arxiv.md](docs/latest-arxiv.md)**（由脚本自动生成，按提交时间倒序，包含标题、作者与链接）。

重新生成最新列表：

```bash
python scripts/fetch_latest_jepa.py --max 30
```

脚本使用 arXiv 官方 API（`export.arxiv.org/api/query`，查询 `all:JEPA`），零第三方依赖，仅需 Python 3。

**2026 年 12 月上旬值得关注的 JEPA 相关新作（节选，均来自 arXiv API 实时检索）**：

| 日期 | arXiv | 标题 | 备注 |
| --- | --- | --- | --- |
| 12-11 | [2612.18975](https://arxiv.org/abs/2612.18975) | Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2 | V-JEPA 2 表征几何与可控性 |
| 12-10 | [2612.16728](https://arxiv.org/abs/2612.16728) | Mitigating Feature Suppression in JEPA through Temporal Discrimination and Difficulty Prediction | JEPA 特征抑制缓解 |
| 12-07 | [2612.11606](https://arxiv.org/abs/2612.11606) | Short Hops, Long Plans: Training-Free Long-Horizon Planning with JEPA World Models | 免训练长程规划 |
| 12-06 | [2612.09657](https://arxiv.org/abs/2612.09657) | Zero-Shot Control from Latent World Models via Compiled Transition Memory | 潜世界模型零样本控制 |
| 12-04 | [2612.07779](https://arxiv.org/abs/2612.07779) | Invariance Is Not Enough: Action-Grounding for Distractor-Robust Planning with JEPA World Models | 动作锚定与抗干扰规划 |
| 12-03 | [2612.06223](https://arxiv.org/abs/2612.06223) | Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning | 端到端视频 JEPA 缩放律 |
| 12-02 | [2612.03235](https://arxiv.org/abs/2612.03235) | Mid-JEPA: Learning Representations and Control through Multiscale Goal Decomposition | 多尺度目标分解 |
| 12-01 | [2612.01242](https://arxiv.org/abs/2612.01242) | Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics | 世界模型生成瓶颈分析 |

> 以上仅按标题与元数据归类，不代表对论文结论的验证或评价；更多条目见快照文件。

---

## 5. 如何核验与持续追踪

### 5.1 等待新成果公开时重点核对

- [ ] **新论文**：是否出现在 arXiv（作者列表、机构、日期、实验章节与限制说明）；
- [ ] **新代码**：是否出现独立仓库，是否包含完整训练 / 评测脚本与可复现配置；
- [ ] **新权重与数据**：Hugging Face 是否出现对应模型与数据集；
- [ ] **“多模态”覆盖**：是否真正包含跨模态任务与基准，而非仅在单域控制 / 图像分类上评测；
- [ ] **对比与口径**：是否与 LeJEPA、LeWM、V-JEPA 2、SADL、INTACT 等基线在统一协议下对比；
- [ ] **独立复现**：第三方是否复现出关键数字与稳定性结论。

### 5.2 追踪入口

| 入口 | 链接 |
| --- | --- |
| X（作者） | [@DavidSunok47](https://x.com/DavidSunok47) |
| GitHub（作者） | [github.com/DavidSunok](https://github.com/DavidSunok) |
| Hugging Face（作者） | [huggingface.co/DavidSunok](https://huggingface.co/DavidSunok) |
| INTACT | [arXiv:2607.26056](https://arxiv.org/abs/2607.26056) · [代码](https://github.com/zju3dv/INTACT-JEPA) · [项目页](https://zju3dv.github.io/INTACT-JEPA/) |
| SADL | [arXiv:2611.21596](https://arxiv.org/abs/2611.21596) · [代码](https://github.com/zju3dv/SADL) · [项目页](https://zju3dv.github.io/SADL/) |
| CLEAR-LeWM | [代码](https://github.com/zju3dv/CLEAR-LeWM) · [站点](https://davidsunok.github.io/CLEAR-LeWM/) |
| arXiv 检索 | [arxiv.org/list/cs.LG/recent](https://arxiv.org/list/cs.LG/recent) · [arXiv API 查询 `all:JEPA`](https://export.arxiv.org/api/query?search_query=all:JEPA&sortBy=submittedDate&sortOrder=descending&max_results=30) |
| 论文追踪社区 | [Hugging Face Daily Papers](https://huggingface.co/papers) · [Papers with Code](https://paperswithcode.co/) |

---

## 6. 引用

```bibtex
@article{sun2026sadl,
  title   = {SADL: On the Demand-Supply Geometry of Representation Collapse},
  author  = {Sun, Junhan and Feng, Yigui and Liu, Mingzhe and Xu, Haoyan and Ye, Lei and Han, Ziqi and Bai, Hanru and Zhang, Yanzhao and Zhao, Hao and Zhang, Guofeng},
  journal = {arXiv preprint arXiv:2611.21596},
  year    = {2026}
}

@article{sun2026intact,
  title   = {INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models},
  author  = {Sun, Junhan and Geng, Qizhao and Du, Jiawei and Xu, Haoyan and Wang, Yuchen and Liu, Mingzhe and Zhao, Hao and Zhang, Guofeng and others},
  journal = {arXiv preprint arXiv:2607.26056},
  year    = {2026}
}

@article{balestriero2025lejepa,
  title   = {LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics},
  author  = {Balestriero, Randall and LeCun, Yann},
  journal = {arXiv preprint arXiv:2511.08544},
  year    = {2025}
}

@article{maes2026leworldmodel,
  title   = {LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels},
  author  = {Maes, Lucas and Le Lidec, Quentin and Scieur, Damien and LeCun, Yann and Balestriero, Randall},
  journal = {arXiv preprint arXiv:2603.19312},
  year    = {2026}
}
```

---

## 7. 来源与免责声明

### 论文与官方仓库

- INTACT — arXiv:2607.26056 · https://github.com/zju3dv/INTACT-JEPA · https://zju3dv.github.io/INTACT-JEPA/
- SADL — arXiv:2611.21596 · https://github.com/zju3dv/SADL · https://zju3dv.github.io/SADL/
- CLEAR-LeWM — https://github.com/zju3dv/CLEAR-LeWM · https://davidsunok.github.io/CLEAR-LeWM/
- LeJEPA — arXiv:2511.08544
- LeWorldModel — arXiv:2603.19312 · https://github.com/lucas-maes/le-wm · https://le-wm.github.io/
- Drive vs. Decay — arXiv:2610.02344
- Platonic Reasoning — arXiv:2611.41696
- LeVJEPA Scaling Laws — arXiv:2612.06223

### 媒体与社区报道（用于核对时间线与转述，非技术结论来源）

- 浙大博一学生称彻底攻克 JEPA！Yann LeCun 回应 — https://m.toutiao.com/article/7719151830130803235/
- 浙大博一宣称彻底解决 JEPA 引 LeCun 围观 — https://m.toutiao.com/article/7719128074578706984/
- 浙大博一学生说彻底解决了 JEPA，他真做出来的只有一段 — https://m.toutiao.com/article/7719153620440138281/
- 浙江大学博士生宣称彻底解决了 JEPA — https://m.toutiao.com/article/7719117618301157924/
- ToolAI: No New Code Yet After Viral “Solved JEPA” Open-Source Post — https://www.toolai.io/info/5784
- 和 SADL 作者孙俊涵聊聊：JEPA 的表征塌缩从哪里开始？ — https://ai.42how.com/article/sadl-jepa-representation-collapse-interview
- 杨立昆点赞！浙大孙俊涵、清华赵昊等提出 INTACT — https://m.sohu.com/a/1057264635_122178203
- 杨立昆团队新作：柏拉图式推理 — https://m.sohu.com/a/1110020076_122014422/

### 免责声明

1. 本仓库是**社区信息归档与前沿追踪**，不是任何论文作者、机构或平台的官方发布；
2. 对 2026-12-13 “solved JEPA” 声明，本仓库仅记录公开帖文、截图与媒体报道，**不评价任何个人，也不对声明真实性作判断**；在论文、代码、权重公开并经过独立复现前，应将其视为待验证主张；
3. 仓库中论文图片均截取自对应 arXiv 论文页面，**版权归原论文作者所有**，此处用于研究、总结与评论目的并标注出处；如原作者或权利人要求调整或移除，请提交 Issue；
4. 两张讨论截图由分享者提供，仅作背景记录；截图中的观点属于截图发布者，不代表本仓库立场；
5. 数据与事实截至 **2026-12-14**，热点进展迅速，请以原始论文、官方仓库与作者主页的最新信息为准。

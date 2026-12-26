<a id="top"></a>

# Awesome VLM Spatial Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

[![论文](https://img.shields.io/badge/Papers-@@all@@-164766)](docs/all.md)
[![基准](https://img.shields.io/badge/Benchmarks-@@benchmarks@@-00796B)](docs/benchmarks.md)
[![方法](https://img.shields.io/badge/Methods-@@methods@@-335BA5)](docs/methods.md)
[![代码](https://img.shields.io/badge/With_code-@@code@@-82448D)](docs/code.md)
[![更新](https://img.shields.io/badge/Updated-2026--12--26-455A64)](docs/scope.md)

**[English](README.md) · 简体中文**　|　[全部论文倒序](docs/all.md) · [代码](docs/code.md) · [会议](docs/venues.md) · [CSV](data/papers.csv) · [BibTeX](data/papers.bib) · [离线检索](index.html)

**视觉语言模型空间推理文献库**。从单图估距、跨视角定位，到视频记忆、三维建图和具身交互，按研究问题查论文、找实现、选评测。

**2024 年 6 月 26 日至 2026 年 12 月 26 日**，收录 @@core@@ 篇核心论文和 @@related@@ 篇相关工作。[评测论文 @@benchmarks@@ 篇](docs/benchmarks.md)与[方法论文 @@methods@@ 篇](docs/methods.md)有 @@both@@ 篇重合。另设[综述与分析 @@analysis@@ 篇](docs/analysis.md)和[窗口前基础文献 @@old@@ 篇](docs/foundations.md)。

**从综述入门**　[大模型的空间理解](https://aclanthology.org/2026.aacl-long.67/) · [空间推理训练数据](https://arxiv.org/abs/2610.19108) · [任务、基准与方法](https://arxiv.org/abs/2511.15722) · [全部综述](#topic-reviews)

## 目录

| 选方法与任务 | 跟进研究进展 | 查数据与题录 |
|---|---|---|
| [带代码的方法](#methods) | [近期论文](#latest) | [数据集与规模](#datasets) |
| [推荐评测基准](#benchmarks) | [按会议浏览](#venues) | [@@families@@ 个方向的全部论文](#topics) |
| [专题对读](#reading) | [方法分类树](#tree) · [时间线](#timeline) | [引用与补录](#contribute) |

<a id="methods"></a>

## 带代码的方法

点**方法名**读原文，点**代码**看实现。按首次公开月份倒序排列。Stars 显示对应公开仓库的收藏数。各方法的输入、训练监督和推理开销不同。

@@METHODS@@

[全部 @@code@@ 篇带代码论文](docs/code.md) · [@@mg@@ 个方法的机制与依赖](docs/method-guide.md) · [全部方法论文](docs/methods.md) · [↑ 目录](#top)

<a id="benchmarks"></a>

## 推荐评测基准

从要验证的空间能力出发选基准。点名称读论文，也可以先[对照数据规模和统计单位](#datasets)。

@@BENCHMARKS@@

[全部 @@benchmarks@@ 篇评测论文](docs/benchmarks.md) · [@@bg@@ 个基准详解](docs/benchmark-guide.md) · [↑ 目录](#top)

<a id="latest"></a>

## 近期论文

2026 年 12 月选读。 `B` 评测　`M` 方法　`B+M` 两者兼有　`A` 分析　`S` 综述

@@LATEST@@

[本月全部论文](docs/all.md#2026-12) · [2025 年](docs/all.md#2025-12) · [2024 年](docs/all.md#2024-12)

<a id="venues"></a>

## 按会议浏览

[共匹配 @@matched@@ 篇论文的发表信息](docs/venues.md)。括号内是本库收录篇数。† 表示仅有作者接收声明，共 @@reported@@ 篇。Findings 和附属会场单列。下方各会议精选保留论文的首次公开月份，点击篇数查看该会完整收录列表。

@@VENUES@@

[↑ 目录](#top)

<a id="tree"></a>

## 方法分类树

![空间推理四条主线、十二种机制和二十四篇代表作](assets/paper-tree.zh-CN.svg)

[图中 24 篇论文的原文链接](docs/atlas.md#paper-tree) · [所有研究方向](#topics)

<a id="timeline"></a>

## 时间线

![按半年梳理空间评测、方法与诊断研究的代表作](assets/timeline.zh-CN.svg)

[图中 15 篇论文的原文链接](docs/atlas.md#timeline) · [按月倒序](docs/all.md) · [早期基础论文](docs/foundations.md)

<a id="reading"></a>

## 专题对读

**看过多少画面才能回答？** 从 [VSI-Bench](https://arxiv.org/abs/2412.14171) 的室内漫游出发，读 [ReVSI](https://arxiv.org/abs/2604.24300) 如何检验抽到的帧是否含有证据，再读 [ProSpace-Bench](https://arxiv.org/abs/2611.25865) 如何定义流式视频中最早可作答的时刻。对照结果时，同时核对题目分母、解码源帧数和视觉 token 预算。

**不同视角能否拼成同一间屋子？** [MMSI-Bench](https://arxiv.org/abs/2505.23764) 考察多图对应。[Disjoint-3DQA](https://arxiv.org/abs/2505.24257) 将证据分置于不同观察中。[MindCube](https://arxiv.org/abs/2506.21458) 进一步追问，移动到想象中的位置后会看到什么。

**记忆保存在哪里？** 把 [Cambrian-S](https://arxiv.org/abs/2511.04670) 的事件记忆、[VLM²](https://arxiv.org/abs/2511.20644) 的工作与情景记忆、[Spatial-TTT](https://arxiv.org/abs/2603.12255) 的快速权重放在一起读，关注每种机制如何写入、读取和重置。

<details>
<summary>展开更多对读组合与观察要点</summary>

| 问题 | 推荐对读 | 比较时看什么 |
|---|---|---|
| 什么时候有足够证据回答？ | [BeyondSight](https://arxiv.org/abs/2612.38762) · [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | 主动选择观察位置和被动接收视频流的区别 |
| 能认出属性，就能同时满足多个条件吗？ | [SpaReCo-Bench](https://arxiv.org/abs/2612.00896) · [SpatialCF-Bench](https://arxiv.org/abs/2611.38120) | 同图多问是否相容，场景改变后答案是否更新 |
| 压缩后省掉了哪一段计算？ | [Spatial-VCD](https://arxiv.org/abs/2612.19776) · [SMVP](https://arxiv.org/abs/2612.06846) | 解码源帧数、视觉编码器、几何支路、送入语言模型的 token 数 |
| 答案和坐标系能否复核？ | [ReSTI](https://arxiv.org/abs/2609.24727) · [ReVSI](https://arxiv.org/abs/2604.24300) | 真值来源、时间戳、坐标轴、可见性和题目分母 |
| 记忆保存在哪里？ | [Spatial-TTT](https://arxiv.org/abs/2603.12255) · [VLM²](https://arxiv.org/abs/2511.20644) · [Cambrian-S](https://arxiv.org/abs/2511.04670) | 快速权重、显式情景记录或事件边界 |
| 在不同帧看到的物体如何定位？ | [MindCube](https://arxiv.org/abs/2506.21458) · [Disjoint-3DQA](https://arxiv.org/abs/2505.24257) · [VSI-Bench](https://arxiv.org/abs/2412.14171) | 同一帧能否直接比较、物体能否跨视角对应、参照系是否切换 |
| 单张图能支撑什么判断？ | [3DSRBench](https://arxiv.org/abs/2412.07825) · [Q-Spatial](https://arxiv.org/abs/2409.09788) | 相对方向、深度顺序、真实距离的证据不同 |

</details>

<a id="datasets"></a>

## 数据集与规模

@@bg@@ 个基准按首次公开年份分组。点击**规模**查看原始出处。计量单位包括问题、场景、回合和任务等，部分数字仅对应测试集。数据链接可能只提供标注或样例，原始图像可能需要单独申请。

@@SETS@@

[全部评测论文](docs/benchmarks.md) · [↑ 目录](#top)

<a id="topics"></a>

## 按研究方向浏览全部论文

@@all@@ 篇论文各按一个主要方向归档。每个方向先列核心论文，再将相关工作折叠，两组分别按时间倒序。跨方向查找可用[多标签索引](docs/all.md)。

`B` 评测　`M` 方法　`B+M` 两者兼有　`A` 分析　`S` 综述　† 作者声明的发表信息

@@TOC@@

@@TOPICS@@

<a id="contribute"></a>

## 引用与补录

- **引用原论文**　将 [papers.bib](data/papers.bib) 导入文献管理器。条目对应收录版本，多数是 arXiv 预印本。正式投稿前请核对出版版本。
- **离线检索**　将 [index.html](index.html) 保存到本地并用浏览器打开。按作者、方向、会议、代码、年份、主题和论文类型组合检索。
- **补录与纠错**　请按[贡献指南](CONTRIBUTING.md)提供论文原文和空间任务说明。检索范围见[收录口径](docs/scope.md)与[检索式](docs/queries.md)。最新收录的 arXiv 首版日期为 2026 年 12 月 24 日。索引延迟、改名重投、会议覆盖不全和辅助分类都可能导致遗漏或误分。

页面编排参考 [Awesome Industrial Anomaly Detection](https://github.com/m-3lab/awesome-industrial-anomaly-detection)。相关资源还包括 [Awesome Visual Spatial Reasoning](https://github.com/SIBench/Awesome-Visual-Spatial-Reasoning)、[Awesome Spatial VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs)、[Awesome 3D Spatial Reasoning](https://github.com/wufeim/awesome-3d-spatial-reasoning) 和 [Awesome Spatial Reasoning](https://github.com/arijitray1993/awesome-spatial-reasoning)。

[↑ 目录](#top)

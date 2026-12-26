# 视觉语言模型空间推理文献库

**[English](README.md) · [基准导读](docs/benchmark-guide.md) · [方法导读](docs/method-guide.md) · [全部论文](docs/all.md) · [表格数据](data/papers.csv)**

收录窗口为 **2024 年 6 月 26 日至 2026 年 12 月 26 日**。共 @@all@@ 篇论文，其中 @@core@@ 篇直接研究空间推理，@@related@@ 篇覆盖三维指代、具身问答、导航、图示等相邻任务。除早期基础文献外，目录均按日期倒序排列。

| 需求 | 入口 |
|---|---|
| 选基准，找代码和数据 | [@@bg@@ 个基准的输入与任务说明](docs/benchmark-guide.md) · [@@benchmarks@@ 篇评测相关论文](docs/benchmarks.md) |
| 找方法，核对训练和推理依赖 | [@@mg@@ 种方法解读](docs/method-guide.md) · [@@methods@@ 篇方法相关论文](docs/methods.md) |
| 审查结论，追溯前人工作 | [@@analysis@@ 篇分析和综述](docs/analysis.md) · [@@old@@ 篇窗口前基础论文](docs/foundations.md) |
| 检索作者、年份、主题 | 下载 [单文件检索页](index.html) 到本地后用浏览器打开，或用 [CSV](data/papers.csv) |

其中 @@both@@ 篇同时进入评测和方法目录。篇数按论文统计，一篇论文可能包含多个基准或多个方法。题录和导读保留英文，便于按原名检索。

## 带着问题读

| 问题 | 推荐对读 | 比较时看什么 |
|---|---|---|
| 什么时候有足够证据回答？ | [BeyondSight](https://arxiv.org/abs/2612.38762) · [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | 主动选择观察位置和被动接收视频流的区别 |
| 能认出属性，就能同时满足多个条件吗？ | [SpaReCo-Bench](https://arxiv.org/abs/2612.00896) · [SpatialCF-Bench](https://arxiv.org/abs/2611.38120) | 同图多问是否相容，场景改变后答案是否更新 |
| 压缩后省掉了哪一段计算？ | [Spatial-VCD](https://arxiv.org/abs/2612.19776) · [SMVP](https://arxiv.org/abs/2612.06846) | 解码源帧数、视觉编码器、几何支路、送入语言模型的 token 数 |
| 答案和坐标系能否复核？ | [ReSTI](https://arxiv.org/abs/2609.24727) · [ReVSI](https://arxiv.org/abs/2604.24300) | 真值来源、时间戳、坐标轴、可见性和题目分母 |
| 记忆保存在哪里？ | [Spatial-TTT](https://arxiv.org/abs/2603.12255) · [VLM²](https://arxiv.org/abs/2511.20644) · [Cambrian-S](https://arxiv.org/abs/2511.04670) | 快速权重、显式情景记录或事件边界 |
| 在不同帧看到的物体如何定位？ | [MindCube](https://arxiv.org/abs/2506.21458) · [Disjoint-3DQA](https://arxiv.org/abs/2505.24257) · [VSI-Bench](https://arxiv.org/abs/2412.14171) | 同一帧能否直接比较、物体能否跨视角对应、参照系是否切换 |
| 单张图能支撑什么判断？ | [3DSRBench](https://arxiv.org/abs/2412.07825) · [Q-Spatial](https://arxiv.org/abs/2409.09788) | 相对方向、深度顺序、真实距离的证据不同 |

## 使用边界

最新收录的预印本首版日期为 2026 年 12 月 24 日。日期一般采用 arXiv v1，若更早的会议记录可核实则使用会议月份。索引延迟、改题重投、未被检索到的论文集和自动标签都可能造成遗漏或误分。详见[检索范围与字段](docs/scope.md)和[纠错方式](CONTRIBUTING.md)。

# 综述与分析

[Home](../README.md) · [中文](../README.zh-CN.md) · [导读](all.md) · [Search](../index.html)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [Where Do Spatial Answers Come From? Tracing Utility Across the Visual Scene](https://arxiv.org/abs/2612.28669)<br>
  干预目标、墙面与地板的特征，追踪哪些区域实际影响视频空间答案。
- [Beyond Object-Centric Explanations: A Mechanistic View of Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.27517)<br>
  分区改动位置编码和注意力，分辨目标与背景对空间推断的贡献。
- [Spatial Context Sensitivity after RLVR in Small Vision-Language Models](https://arxiv.org/abs/2612.32788)<br>
  加入正确或冲突的辅助关系，比较强化学习前后的深度和远近判断。
- [Mental Chronometry for Vision-Language Models: Claims of Spatial Simulation Need Controlled Cost Curves](https://arxiv.org/abs/2612.10529) · [Project](https://mental-chronometry.github.io)<br>
  按旋转角度比较推理成本，区分逐步空间模拟与重复尝试。

### 2026-11

- [HeightProg: Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images](https://arxiv.org/abs/2611.38730) · [GitHub](https://github.com/Avalon-S/HeightProg) · [Project](https://avalon-s.github.io/HeightProg)<br>
  单独给视觉语言模型补充高度测量值，分辨高度估算与计算错误。
- [Seeing Right, Writing Wrong: Where Short Chain-of-Thought Breaks Spatial VQA](https://arxiv.org/abs/2611.28665) · [GitHub](https://github.com/MING-ZCH/seeing-right-writing-wrong) · [Project](https://ming-zch.github.io/seeing-right-writing-wrong)<br>
  让模型先写出空间关系，再检查错误描述是否压过原图证据。
- [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/abs/2611.14060) · [GitHub](https://github.com/chen4study-hub/where-vlms-get-left-right)<br>
  单独镜像不同模块的位置编码，追查模型判断左右的依据。
- [Co-Occurrence Priors Override Visual Spatial Evidence: Understanding False Alarms in Vision-Language Models for Construction Struck-By Hazard Detection](https://arxiv.org/abs/2611.04112)<br>
  改变工人与挖掘机的间距，检验共现偏见是否引发碰撞风险误报。
- [Spatial Reasoning in Multimodal Foundation Models: A Survey of Spatial Understanding in LLMs and VLMs](https://aclanthology.org/2026.aacl-long.67/)<br>
  按几何、拓扑和空间关系梳理多模态模型的任务与方法。

### 2026-10

- [Towards a Data-Centric Understanding of Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2610.19108)<br>
  从训练数据的来源、标注和构造方式梳理空间推理方法。
- [What Makes a Good Visual Representation for Spatial Understanding in MLLMs?](https://arxiv.org/abs/2610.17844)<br>
  对照几何特征融合和蒸馏，比较两者对静态与动态空间问答的作用。
- [A Decade of PhotoMappers: A Longitudinal Study of Crowdsourced Disaster Photos Geolocalization with Vision-Language Models and Geospatial Reasoning](https://arxiv.org/abs/2610.15403) · [GitHub](https://github.com/bobleegogogo/PhotoMappers-VLM)<br>
  对照灾害照片、街景与遥感图，区分整体布局和局部地标对定位的作用。
- [S-Space: Exploring Spatial Workspace in Multimodal Language Models](https://arxiv.org/abs/2610.13527)<br>
  分开探测物体位置的内部表征与切换视角时的空间变换。
- [Agentic AI with Structured CoT for Enhancing AI's Spatial Intelligence: Visualization and Reasoning of Rotation](https://arxiv.org/abs/2610.04188)<br>
  用立体旋转题比较不同的分步提示对视觉语言模型的影响。

### 2026-09

- [Who Is Left of Whom? Tracing Spatial Evidence and Role Binding in Relative-Position Reasoning](https://arxiv.org/abs/2609.35486)<br>
  追踪位置线索和问题中两个物体的角色，检验左右关系为何颠倒。

### 2026-08

- [Grounding Isn't Knowing: Do VLMs Need Object Localization for Spatial Reasoning?](https://arxiv.org/abs/2608.23074)<br>
  干预定位相关的视觉特征，观察物体关系判断是否随之改变。
- [Can Vision-Language Models Assess Proxemic Risk from Egocentric Robot Images?](https://arxiv.org/abs/2608.12515)<br>
  从机器人第一人称画面判断人与机器人的间距是否带来风险。
- [Spatial intelligence in vision-language models: a comprehensive survey](https://link.springer.com/article/10.1007/s10462-026-11671-x) · [GitHub](https://github.com/vulab-AI/Awesome-Spatial-VLMs)<br>
  梳理视觉语言模型的空间任务、常见错误与改进方法。
- [When Memory Lies: An Empirical Study of Spatial Memory Staleness in VLM Agents](https://arxiv.org/abs/2608.04574)<br>
  动态改变网格环境，检查模型能否识别过期的空间记忆并调整路线。

### 2026-07

- [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/abs/2607.27069) · [GitHub](https://github.com/SouthWinter/VCA)<br>
  对照有图与无图的二选一回答，区分猜对和依靠图像作出的判断。

### 2026-06

- [Decodable Is Not Grounded: A Vision-Ablation Arbiter for VLM Spatial Reasoning](https://arxiv.org/abs/2606.31257)<br>
  用灰图替换原图，区分内部空间信号来自视觉证据还是既有偏见。
- [SpaCE: Rethinking Spatial Capacity and Generalization in Multi-Frame Multimodal Large Language Models](https://arxiv.org/abs/2606.23717)<br>
  从理论上分析多帧输入条件下的空间推理能力、样本需求与泛化。
- [Mechanistic Diagnostics of Spatial Lexical Bias in Multimodal Large Language Model Spatial Reasoning](https://arxiv.org/abs/2606.01914)<br>
  在空间二选一问题中增加干扰选项，定位语言模块的方位词偏好。

### 2026-04

- [Chain-of-Thought Degrades Visual Spatial Reasoning Capabilities of Multimodal LLMs](https://arxiv.org/abs/2604.16060)<br>
  在十三个空间基准上比较直接作答和先用文字逐步推理的结果。
- [Semantic Richness or Geometric Reasoning? The Fragility of VLM's Visual Invariance](https://arxiv.org/abs/2604.01848)<br>
  旋转和缩放目标，检验模型能否在几何变换后认出同一物体。

### 2026-03

- [The Dual Mechanisms of Spatial Variable Binding in Vision-Language Models](https://arxiv.org/abs/2603.22278)<br>
  分别追踪视觉编码器中的物体布局和语言模块中的抽象空间关系。
- [CREG: Compass Relational Evidence Graph for Characterizing Directional Structure in VLM Spatial-Reasoning Attribution](https://arxiv.org/abs/2603.20475)<br>
  对照物体间的实际方向，检查归因热图是否保留了相对方位。
- [Evaluating VLMs' Spatial Reasoning Over Robot Motion: A Step Towards Robot Planning with Motion Preferences](https://arxiv.org/abs/2603.13100)<br>
  从机器人运动轨迹判断与物体的间距和路径形态是否符合用户要求。
- [Visuospatial Perspective Taking in Multimodal Language Models](https://arxiv.org/abs/2603.23510)<br>
  代入画面中另一名观察者的视角，推断对方所见的场景。

### 2026-02

- [When More Is Less: A Systematic Analysis of Spatial and Commonsense Information for Visual Spatial Reasoning](https://arxiv.org/abs/2602.21619)<br>
  分别补充空间线索和常识，检查哪些提示反而干扰位置关系判断。
- [Can Vision-Language Models See Squares? Text-Recognition Mediates Spatial Reasoning Across Three Model Families](https://arxiv.org/abs/2602.15950)<br>
  对照文字和实心方格两种标记，检验网格定位有多依赖文字识别。
- [Towards Understanding Multimodal Fine-Tuning: Spatial Features](https://arxiv.org/abs/2602.08713)<br>
  对比多模态微调前后的内部特征，找出编码空间关系的部分。

### 2026-01

- [Left-Right Symmetry Breaking in CLIP-style Vision-Language Models Trained on Synthetic Spatial-Relation Data](https://arxiv.org/abs/2601.12809)<br>
  在一维图像上拆解位置编码与注意力对左右关系判断的作用。
- [Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models](https://arxiv.org/abs/2601.12626) · [GitHub](https://github.com/Raphoo/linear-mech-vlms)<br>
  追踪物体坐标如何编码到文字表征中，并用于后续时空推断。
- [The Spatial Blindspot of Vision-Language Models](https://arxiv.org/abs/2601.09954) · [Version](https://arxiv.org/abs/2603.12545)<br>
  在同一模型中替换视觉编码器和位置编码，比较相对位置与布局判断。

## 2025

### 2025-11

- [Solving Spatial Supersensing Without Spatial Supersensing](https://arxiv.org/abs/2511.16655) · [GitHub](https://github.com/bethgelab/supersanity)<br>
  让视频重复经过同一房间，检查跨场景回忆与累计计数是否可靠。
- [Spatial Reasoning in Multimodal Large Language Models: A Survey of Tasks, Benchmarks and Methods](https://arxiv.org/abs/2511.15722)<br>
  对照多模态大模型空间推理的任务定义、数据和评测方法。

### 2025-10

- [Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks](https://arxiv.org/abs/2510.25760) · [Project](https://github.com/zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning)<br>
  串联二维关系判断、场景布局推断与三维空间操作。

### 2025-09

- [Visual serial processing deficits explain divergences in human and VLM reasoning](https://arxiv.org/abs/2509.25142)<br>
  改变图形推理、计数和心理旋转需要的观察步骤，对照人类与模型表现。

### 2025-08

- [How Well Do Vision--Language Models Understand Cities? A Comparative Study on Spatial Reasoning from Street-View Images](https://arxiv.org/abs/2508.21565)<br>
  从城市街景推断物体间的空间关系，比较否定和反事实提问的难度。

### 2025-07

- [Testing Spatial Intuitions of Humans and Large Language and Multimodal Models in Analogies](https://aclanthology.org/2025.analogyangle-1.9/)<br>
  对比人、语言模型和视觉语言模型对空间类比的生成与理解。

### 2025-04

- [Scaling and Beyond: Advancing Spatial Reasoning in MLLMs Requires New Recipes](https://arxiv.org/abs/2504.15037)<br>
  对照不同规模模型的空间推理表现，分析扩大模型规模的局限。
- [How to Enable LLM with 3D Capacity? A Survey of Spatial Reasoning in LLM](https://arxiv.org/abs/2504.05786)<br>
  对照单图、多视图与点云输入，梳理多模态模型的三维空间推理。

### 2025-03

- [Beyond Semantics: Rediscovering Spatial Awareness in Vision-Language Models](https://arxiv.org/abs/2503.17349)<br>
  改变视觉标记的排列，追踪位置信息在模型内部如何传递。
- [Decoupling the components of geometric understanding in Vision Language Models](https://arxiv.org/abs/2503.03840)<br>
  对照人类和模型对基础几何概念的理解，检验心像旋转带来的影响。

### 2025-02

- [Exploring Spatial Language Grounding Through Referring Expressions](https://arxiv.org/abs/2502.04359) · [Version](https://arxiv.org/abs/2511.06146)<br>
  用含否定和多重空间关系的指代表达，区分方向、邻近与拓扑推断。

## 2024

### 2024-09

- [Failures in Perspective-taking of Multimodal AI Systems](https://arxiv.org/abs/2409.13929)<br>
  借用发展心理学的换位实验，检查模型能否推断另一观察者所见。

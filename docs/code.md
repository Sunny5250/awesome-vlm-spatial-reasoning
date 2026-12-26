# Code and data repositories

[Home](../README.md) · [中文](../README.zh-CN.md) · [Venues](venues.md) · [All papers](all.md)

338 paper records link to an inspected implementation or evaluation script. Multiple papers can share a repository. We checked the contents at collection time. We did not execute the code or validate reported results.

[Surveys (2)](#code-reviews) · [Shortcuts and reliability (23)](#code-diagnostics) · [General spatial benchmarks (17)](#code-ability) · [Grounding and relations (22)](#code-grounding) · [Metric and 3D geometry (49)](#code-geometry) · [Pose and viewpoint changes (40)](#code-views) · [Cognitive maps and world models (10)](#code-maps) · [Diagrams, maps and puzzles (17)](#code-diagrams) · [Motion and temporal reasoning (17)](#code-video) · [Streaming and spatial memory (18)](#code-memory) · [Navigation and driving (28)](#code-navigation) · [Manipulation and interaction (18)](#code-robotics) · [Training data and supervision (18)](#code-learning) · [Reinforcement learning (17)](#code-reward) · [Distillation (5)](#code-distillation) · [Prompting, search and tools (25)](#code-tools) · [Token and frame efficiency (12)](#code-compression) · [Other releases](#other)

<a id="code-reviews"></a>

## Surveys · 综述

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-09-04 | [An overview of 3D Vision-Language Models](https://arxiv.org/abs/2609.05583) | arXiv | [usmarcv/Tutorial-3DVLMs](https://github.com/usmarcv/Tutorial-3DVLMs) |
| 2026-08-11 | [Spatial intelligence in vision-language models: a comprehensive survey](https://link.springer.com/article/10.1007/s10462-026-11671-x) | Artificial Intelligence Review | [vulab-AI/Awesome-Spatial-VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs) |

<a id="code-diagnostics"></a>

## Shortcuts and reliability · 捷径与可靠性

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-21 | [Seeing Right, Writing Wrong: Where Short Chain-of-Thought Breaks Spatial VQA](https://arxiv.org/abs/2611.28665) | arXiv | [MING-ZCH/seeing-right-writing-wrong](https://github.com/MING-ZCH/seeing-right-writing-wrong) |
| 2026-11-10 | [Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2611.14838) | [NeurIPS 2026](https://openreview.net/forum?id=OL7Mvsjyzg) | [zgazak/sophon](https://github.com/zgazak/sophon) |
| 2026-11-10 | [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/abs/2611.14060) | arXiv | [chen4study-hub/where-vlms-get-left-right](https://github.com/chen4study-hub/where-vlms-get-left-right) |
| 2026-11-03 | [Discarded or Unreachable? Diagnosing and Repairing Spatial Relation Failure in Vision--Language Similarity](https://arxiv.org/abs/2611.05565) | arXiv | [mahdims/vl-spatial-moment](https://github.com/mahdims/vl-spatial-moment) |
| 2026-10-29 | [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639) | arXiv | [leduckhai/BedBench](https://github.com/leduckhai/BedBench) |
| 2026-10-05 | [SpatialChain: A Benchmark for Auditing Spatial Reasoning Faithfulness in VLMs](https://arxiv.org/abs/2610.06413) | arXiv | [spatialchain/SpatialChainBenchmark](https://github.com/spatialchain/SpatialChainBenchmark) |
| 2026-09-28 | [WM-VLM: Probing Internal World Models for Interleaved Visual-Textual Reasoning](https://arxiv.org/abs/2609.34826) | arXiv | [yuh-zha/WM-VLM](https://github.com/yuh-zha/WM-VLM) |
| 2026-08-04 | [RECAP: Relation Evidence Calibration for Detecting Spatial Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2609.26093) | arXiv | [SouthWinter/RECAP](https://github.com/SouthWinter/RECAP) |
| 2026-07-29 | [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/abs/2607.27069) | arXiv | [SouthWinter/VCA](https://github.com/SouthWinter/VCA) |
| 2026-06-25 | [From Hallucination to Grounding: Diagnosing Visual Spatial Intelligence via CRISP](https://arxiv.org/abs/2606.26535) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2755.pdf) | [iiyamayuki/CRISP-Bench](https://github.com/iiyamayuki/CRISP-Bench) |
| 2026-05-28 | [Seeing Isn't Knowing: Do VLMs Know When Not to Answer Spatial Questions (and Why)?](https://arxiv.org/abs/2605.30557) | arXiv | [zhangyuejoslin/SpatialUncertain_code](https://github.com/zhangyuejoslin/SpatialUncertain_code) |
| 2026-05-27 | [Which Pretraining Paradigm Better Serves Spatial Intelligence? An Empirical Comparison of Vision-Language and Video Generation Models](https://arxiv.org/abs/2605.28132) | arXiv | [om-ai-lab/Probing-VLM-VGM](https://github.com/om-ai-lab/Probing-VLM-VGM) |
| 2026-05-08 | [Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models](https://arxiv.org/abs/2605.07148) | [NeurIPS 2026](https://openreview.net/forum?id=wSSsA6iviw) | [pittisl/vlm-latent-shaping](https://github.com/pittisl/vlm-latent-shaping) |
| 2026-04-27 | [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) | [ICML 2026](https://openreview.net/forum?id=FTC7najzZT) | [3dlg-hcvc/revsi](https://github.com/3dlg-hcvc/revsi) |
| 2026-01-18 | [Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models](https://arxiv.org/abs/2601.12626) | [ICLR 2026](https://openreview.net/forum?id=2zXRGiorSu) | [Raphoo/linear-mech-vlms](https://github.com/Raphoo/linear-mech-vlms) |
| 2025-12-09 | [Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference](https://arxiv.org/abs/2512.08860) | arXiv | [Amiton7/Tri-Bench](https://github.com/Amiton7/Tri-Bench) |
| 2025-11-20 | [Solving Spatial Supersensing Without Spatial Supersensing](https://arxiv.org/abs/2511.16655) | arXiv | [bethgelab/supersanity](https://github.com/bethgelab/supersanity) |
| 2025-11-06 | [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) | arXiv | [vision-x-nyu/test-set-training](https://github.com/vision-x-nyu/test-set-training) |
| 2025-03-03 | [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://arxiv.org/abs/2503.01773) | [ICML 2025](https://openreview.net/forum?id=k7vcuqLK4X) | [shiqichen17/AdaptVis](https://github.com/shiqichen17/AdaptVis) |
| 2025-02-12 | [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models](https://arxiv.org/abs/2502.08636) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Spatial457_A_Diagnostic_Benchmark_for_6D_Spatial_Reasoning_of_Large_CVPR_2025_paper.html) | [XingruiWang/Spatial457](https://github.com/XingruiWang/Spatial457) |
| 2025-02-12 | [Revisiting 3D LLM Benchmarks: Are We Really Testing 3D Capabilities?](https://arxiv.org/abs/2502.08503) | [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1222/) | [LLM-class-group/Revisiting-3D-LLM-Benchmarks](https://github.com/LLM-class-group/Revisiting-3D-LLM-Benchmarks) |
| 2024-09-05 | [Lexicon3D: Probing Visual Foundation Models for Complex 3D Scene Understanding](https://arxiv.org/abs/2409.03757) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8c67fc501a50977947c5bebbc39ca8f6-Abstract-Conference.html) | [YunzeMan/Lexicon3D](https://github.com/YunzeMan/Lexicon3D) |
| 2024-08 | [Exploring Spatial Schema Intuitions in Large Language and Vision Models](https://aclanthology.org/2024.findings-acl.365/) | ACL Findings 2024 | [PhilWicke/Image-Schemas-in-LLMs](https://github.com/PhilWicke/Image-Schemas-in-LLMs) |

<a id="code-ability"></a>

## General spatial benchmarks · 综合空间能力评测

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-23 | [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) | [NeurIPS 2026](https://openreview.net/forum?id=lLZbYegc4T) | [VITA-Group/VeriWorld](https://github.com/VITA-Group/VeriWorld) |
| 2025-12-23 | [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) | arXiv | [ByteDance-Seed/SpatialTree](https://github.com/ByteDance-Seed/SpatialTree) |
| 2025-11-26 | [SpatialBench: Benchmarking Multimodal Large Language Models for Spatial Cognition](https://arxiv.org/abs/2511.21471) | arXiv | [XPR2004/SpatialBench](https://github.com/XPR2004/SpatialBench) |
| 2025-10-15 | [Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.13394) | [ICLR 2026](https://openreview.net/forum?id=bMINsPQpME) | [shinmohuang/SpatialDise](https://github.com/shinmohuang/SpatialDise) |
| 2025-10-10 | [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) | [ICML 2026](https://openreview.net/forum?id=4i4K7wVYUW) | [PeiwenSun2000/SpaceVista](https://github.com/PeiwenSun2000/SpaceVista) |
| 2025-09-23 | [How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective](https://arxiv.org/abs/2509.18905) | arXiv | [song2yu/SIBench-VSR](https://github.com/song2yu/SIBench-VSR) |
| 2025-09-02 | [Understanding Space Is Rocket Science -- Only Top Reasoning Models Can Solve Spatial Understanding Tasks](https://arxiv.org/abs/2509.02175) | arXiv | [nilshoehing/rocketscience](https://github.com/nilshoehing/rocketscience) |
| 2025-08-19 | [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) | arXiv | [alibaba-damo-academy/RynnEC](https://github.com/alibaba-damo-academy/RynnEC) |
| 2025-08-18 | [Holistic Evaluation of Multimodal LLMs on Spatial Intelligence](https://arxiv.org/abs/2508.13142) | arXiv | [EvolvingLMMs-Lab/EASI](https://github.com/EvolvingLMMs-Lab/EASI) |
| 2025-06-05 | [Unfolding Spatial Cognition: Evaluating Multimodal Models on Visual Simulations](https://arxiv.org/abs/2506.04633) | [ICLR 2026](https://openreview.net/forum?id=fbGmSV6tUw) | [STARE-bench/STARE](https://github.com/STARE-bench/STARE) |
| 2025-06-03 | [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) | [ICLR 2026](https://openreview.net/forum?id=6nZKT2rL0H) | [qizekun/OmniSpatial](https://github.com/qizekun/OmniSpatial) |
| 2025-05-22 | [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SpatialScore_Towards_Comprehensive_Evaluation_for_Spatial_Intelligence_CVPR_2026_paper.html) | [haoningwu3639/SpatialScore](https://github.com/haoningwu3639/SpatialScore) |
| 2025-05-08 | [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2422) | [wenqi-wang20/SITE-Bench](https://github.com/wenqi-wang20/SITE-Bench) |
| 2025-03-25 | [Mind the Gap: Benchmarking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19707) | arXiv | [stogiannidis/srbench](https://github.com/stogiannidis/srbench) |
| 2025-02-17 | [Defining and Evaluating Visual Language Models' Basic Spatial Abilities: A Perspective from Psychometrics](https://arxiv.org/abs/2502.11859) | [ACL 2025](https://aclanthology.org/2025.acl-long.567/) | [EmbodiedCity/BasicSpatialAbility.code](https://github.com/EmbodiedCity/BasicSpatialAbility.code) |
| 2024-12-17 | [SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation](https://arxiv.org/abs/2412.12693) | [ACL 2025](https://aclanthology.org/2025.acl-long.568/) | [zwenyu/SPHERE-VLM](https://github.com/zwenyu/SPHERE-VLM) |
| 2024-10-09 | [Does Spatial Cognition Emerge in Frontier Models?](https://arxiv.org/abs/2410.06468) | [ICLR 2025](https://openreview.net/forum?id=WK6K1FMEQ1) | [apple-aiml-research/ml-space-benchmark](https://github.com/apple-aiml-research/ml-space-benchmark) |

<a id="code-grounding"></a>

## Grounding and relations · 指代定位与空间关系

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-07 | [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) | arXiv | [PolyU-VCLab/WorldGround3D](https://github.com/PolyU-VCLab/WorldGround3D) |
| 2026-12-02 | [QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs](https://arxiv.org/abs/2612.03339) | [NeurIPS 2026](https://openreview.net/forum?id=CbyT2otOb4) | [fereenwong/QGround](https://github.com/fereenwong/QGround) |
| 2026-11-19 | [DACA: Dual-Anchor Collaborative Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2611.25722) | arXiv | [liujia99/DACA](https://github.com/liujia99/DACA) |
| 2026-11-08 | [PhysMoE: Fast Spatial Grounding with Single-Token Coordinate Representation in Modality-Decoupled VLMs](https://arxiv.org/abs/2611.13000) | arXiv | [lrm20011/ps_moe_open](https://github.com/lrm20011/ps_moe_open) |
| 2026-10-09 | [OccludeBench: Can VLMs Find What's Missing?](https://arxiv.org/abs/2610.13790) | arXiv | [addisonwu05/OccludeBench](https://github.com/addisonwu05/OccludeBench) |
| 2026-08-04 | [SEER: A Self-Grounded Evidence Interface for Controlled Spatial Relation Classification](https://arxiv.org/abs/2608.03631) | arXiv | [SouthWinter/SEER](https://github.com/SouthWinter/SEER) |
| 2026-06-16 | [RT-Counter: Real-Time Text-Guided Open-Vocabulary Object Counting](https://arxiv.org/abs/2606.17561) | arXiv | [Jason-Mar1/RT-Counter](https://github.com/Jason-Mar1/RT-Counter) |
| 2026-03-19 | [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12101.pdf) | [youngwanLEE/multihopspatial](https://github.com/youngwanLEE/multihopspatial) |
| 2026-03-18 | [Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models](https://arxiv.org/abs/2603.18002) | arXiv | [kevinqu7/Loc3R-VLM](https://github.com/kevinqu7/Loc3R-VLM) |
| 2026-03-06 | [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) | [ICLR 2026](https://openreview.net/forum?id=3vlMiJwo8b) | [xianzhengma/Real-3DQA](https://github.com/xianzhengma/Real-3DQA) |
| 2026-02-24 | [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_SpatiaLQA_A_Benchmark_for_Evaluating_Spatial_Logical_Reasoning_in_Vision-Language_CVPR_2026_paper.html) | [xieyc99/SpatiaLQA](https://github.com/xieyc99/SpatiaLQA) |
| 2026-02-03 | [Z3D: Zero-Shot 3D Visual Grounding from Images](https://arxiv.org/abs/2602.03361) | [ACL 2026](https://aclanthology.org/2026.acl-short.13/) | [col14m/z3d](https://github.com/col14m/z3d) |
| 2026-01-19 | [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) | [NeurIPS 2026](https://openreview.net/forum?id=xHoB89Oc4p) | [CausalSpatial/CausalSpatial](https://github.com/CausalSpatial/CausalSpatial) |
| 2025-12-28 | [OpenGround: Planning-based Online Perception for Open-World 3D Visual Grounding](https://arxiv.org/abs/2512.23020) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1639.pdf) | [why-102/openground](https://github.com/why-102/openground) |
| 2025-11-18 | [Error-Driven Scene Editing for 3D Grounding in Large Language Models](https://arxiv.org/abs/2511.14086) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13545.pdf) | [zhangyuejoslin/Deer-3D](https://github.com/zhangyuejoslin/Deer-3D) |
| 2025-06-29 | [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2563) | [snskysk/GeoProg3D](https://github.com/snskysk/GeoProg3D) |
| 2025-04-21 | [CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting](https://arxiv.org/abs/2504.15485) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1508) | [atinpothiraj/CAPTURe](https://github.com/atinpothiraj/CAPTURe) |
| 2025-04-06 | [The Point, the Vision and the Text: Does Point Cloud Boost Spatial Reasoning of Large Language Models? A Bias-Controlled Study](https://arxiv.org/abs/2504.04540) | arXiv | [EmbodiedCity/ScanReQA.code](https://github.com/EmbodiedCity/ScanReQA.code) |
| 2024-10-17 | [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2410.13860) | arXiv | [Sage-PhysicalAI/VLM-Grounder](https://github.com/Sage-PhysicalAI/VLM-Grounder) |
| 2024-10-16 | [MC-Bench: A Benchmark for Multi-Context Visual Grounding in the Era of MLLMs](https://arxiv.org/abs/2410.12332) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2162) | [XuYunqiu/MC-Bench](https://github.com/XuYunqiu/MC-Bench) |
| 2024-07-25 | [RefMask3D: Language-Guided Transformer for 3D Referring Segmentation](https://arxiv.org/abs/2407.18244) | [ACM MM 2024](https://doi.org/10.1145/3664647.3680998) | [heshuting555/RefMask3D](https://github.com/heshuting555/RefMask3D) |
| 2024-07-01 | [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01267.pdf) | [ZCMax/ScanReason](https://github.com/ZCMax/ScanReason) |

<a id="code-geometry"></a>

## Metric and 3D geometry · 尺度估计与三维几何

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-17 | [SpatialMind: Adaptive Multi-Level Geometric Fusion for Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2611.22415) | arXiv | [zhaosb-star/SpatialMind](https://github.com/zhaosb-star/SpatialMind) |
| 2026-10-30 | [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/abs/2610.41651) | [NeurIPS 2026](https://openreview.net/forum?id=SD4Gs6UDWS) | [EvaYin-cloud/MIRA-Bench](https://github.com/EvaYin-cloud/MIRA-Bench) |
| 2026-10-26 | [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) | arXiv | [hku-sail/GeoUG](https://github.com/hku-sail/GeoUG) |
| 2026-10-21 | [Think-Capture: Active 3D Geometry Acquisition for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.29232) | arXiv | [819346675/Think-Capture](https://github.com/819346675/Think-Capture) |
| 2026-10-15 | [DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.22356) | arXiv | [sumuru789/DK-VLM](https://github.com/sumuru789/DK-VLM) |
| 2026-10-13 | [GeoReader: Learning Latent Geometry for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.18694) | arXiv | [iris0329/GeoReader](https://github.com/iris0329/GeoReader) |
| 2026-10-01 | [Octrees as an Explicit 3D Language](https://arxiv.org/abs/2610.02388) | arXiv | [octree-nn/octllm](https://github.com/octree-nn/octllm) |
| 2026-09-30 | [Soft Spatial Reasoning](https://arxiv.org/abs/2609.38717) | arXiv | [rafiibnsultan/Soft_Spatial_Reasoning](https://github.com/rafiibnsultan/Soft_Spatial_Reasoning) |
| 2026-09-27 | [SceneScaffold: Active Scene-State Construction for Unified 3D Scene Understanding](https://arxiv.org/abs/2609.33518) | [NeurIPS 2026](https://openreview.net/forum?id=B3wsHZckwI) | [lixiangqi707/SceneScaffold](https://github.com/lixiangqi707/SceneScaffold) |
| 2026-07-23 | [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/abs/2607.21595) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/446.pdf) | [Vegetebird/VLM-IE3D](https://github.com/Vegetebird/VLM-IE3D) |
| 2026-07-15 | [Towards Enhancing 3D Spatial Reasoning in Medical Multimodal Large Language Models](https://arxiv.org/abs/2607.13860) | arXiv | [2020420145009/hounsfield](https://github.com/2020420145009/hounsfield) |
| 2026-06-17 | [OneCanvas: 3D Scene Understanding via Panoramic Reprojection](https://arxiv.org/abs/2606.19253) | [NeurIPS 2026](https://openreview.net/forum?id=z9GVQGjnKg) | [baranowskibrt/onecanvas](https://github.com/baranowskibrt/onecanvas) |
| 2026-06-07 | [Language as a Sensor: Calibrated Spatial Belief Estimation in 3D Scenes from Natural Language](https://arxiv.org/abs/2606.08666) | arXiv | [MIT-SPARK/Language-As-A-Sensor](https://github.com/MIT-SPARK/Language-As-A-Sensor) |
| 2026-04-02 | [RGB-Pointmap Pretraining for Unified 3D Scene Understanding](https://arxiv.org/abs/2604.02546) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4286.pdf) | [Yebulabula/UniScene3D](https://github.com/Yebulabula/UniScene3D) |
| 2026-03-27 | [Make Geometry Matter for Spatial Reasoning](https://arxiv.org/abs/2603.26639) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/482.pdf) | [SuhZhang/GeoSR](https://github.com/SuhZhang/GeoSR) |
| 2026-03-26 | [HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models](https://arxiv.org/abs/2603.25411) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_HiSpatial_Taming_Hierarchical_3D_Spatial_Understanding_in_Vision-Language_Models_CVPR_2026_paper.html) | [microsoft/HiSpatial](https://github.com/microsoft/HiSpatial) |
| 2026-03-24 | [3DCity-LLM: Empowering Multi-modality Large Language Models for 3D City-scale Perception and Understanding](https://arxiv.org/abs/2603.23447) | arXiv | [SYSU-3DSTAILab/3D-City-LLM](https://github.com/SYSU-3DSTAILab/3D-City-LLM) |
| 2026-02-08 | [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) | [ICML 2026](https://openreview.net/forum?id=1YJiPH8UFQ) | [PIER-Lab/SSI-Bench](https://github.com/PIER-Lab/SSI-Bench) |
| 2026-02-05 | [Thinking with Geometry: Active Geometry Integration for Spatial Reasoning](https://arxiv.org/abs/2602.06037) | [ICML 2026](https://openreview.net/forum?id=2mEC3bPBlS) | [Li-Hao-yuan/GeoThinker](https://github.com/Li-Hao-yuan/GeoThinker) |
| 2026-01-29 | [MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources](https://arxiv.org/abs/2601.22054) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7476.pdf) | [metric-anything/metric-anything](https://github.com/metric-anything/metric-anything) |
| 2026-01-10 | [3D CoCa v2: Contrastive Learners with Test-Time Search for Generalizable Spatial Intelligence](https://arxiv.org/abs/2601.06496) | arXiv | [AIGeeksGroup/3DCoCav2](https://github.com/AIGeeksGroup/3DCoCav2) |
| 2025-12-02 | [Masking Matters: Unlocking the Spatial Reasoning Capabilities of LLMs for 3D Scene-Language Understanding](https://arxiv.org/abs/2512.02487) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeon_Masking_Matters_Unlocking_the_Spatial_Reasoning_Capabilities_of_LLMs_for_CVPR_2026_paper.html) | [Jyerim/3D-SLIM](https://github.com/Jyerim/3D-SLIM) |
| 2025-11-26 | [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_G2VLM_Geometry_Grounded_Vision_Language_Model_with_Unified_3D_Reconstruction_CVPR_2026_paper.html) | [Sage-PhysicalAI/G2VLM](https://github.com/Sage-PhysicalAI/G2VLM) |
| 2025-11-21 | [SpatialGeo:Boosting Spatial Reasoning in Multimodal LLMs via Geometry-Semantics Fusion](https://arxiv.org/abs/2511.17308) | arXiv | [Ricky-PLUS/SpatialGeo](https://github.com/Ricky-PLUS/SpatialGeo) |
| 2025-10-18 | [REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting](https://arxiv.org/abs/2510.16410) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_REALM_An_MLLM-Agent_Framework_for_Open_World_3D_Reasoning_Segmentation_CVPR_2026_paper.html) | [ChangyueShi/REALM-Code](https://github.com/ChangyueShi/REALM-Code) |
| 2025-09-22 | [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) | [NeurIPS 2025](https://openreview.net/forum?id=PRCizVyL1K) | [cpystan/SD-VLM](https://github.com/cpystan/SD-VLM) |
| 2025-09-18 | [SmolRGPT: Efficient Spatial Reasoning for Warehouse Environments with 600M Parameters](https://arxiv.org/abs/2509.15490) | arXiv | [abtraore/SmolRGPT](https://github.com/abtraore/SmolRGPT) |
| 2025-07-10 | [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781) | [NeurIPS 2025](https://openreview.net/forum?id=JaOcuRbglz) | [liziwennba/SURPRISE3D](https://github.com/liziwennba/SURPRISE3D) |
| 2025-07-02 | [HCNQA: Enhancing 3D VQA with Hierarchical Concentration Narrowing Supervision](https://arxiv.org/abs/2507.01800) | arXiv | [JianuoZhu/HCNQA](https://github.com/JianuoZhu/HCNQA) |
| 2025-06-04 | [Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs](https://arxiv.org/abs/2506.04220) | [NeurIPS 2025](https://openreview.net/forum?id=rbIlWjTFKj) | [neu-3dvi/struct2d](https://github.com/neu-3dvi/struct2d) |
| 2025-06-02 | [3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding](https://arxiv.org/abs/2506.01946) | [NeurIPS 2025](https://openreview.net/forum?id=KQuVaVUPL6) | [Visual-AI/3DRS](https://github.com/Visual-AI/3DRS) |
| 2025-05-29 | [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) | [NeurIPS 2025](https://openreview.net/forum?id=RnXS7aK4rK) | [THU-SI/Spatial-MLLM](https://github.com/THU-SI/Spatial-MLLM) |
| 2025-05-26 | [CCL-LGS: Contrastive Codebook Learning for 3D Language Gaussian Splatting](https://arxiv.org/abs/2505.20469) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/290) | [epsilontl/CCL-LGS](https://github.com/epsilontl/CCL-LGS) |
| 2025-05-26 | [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_VLM-3R_Vision-Language_Models_Augmented_with_Instruction-Aligned_3D_Reconstruction_CVPR_2026_paper.html) | [VITA-Group/VLM-3R](https://github.com/VITA-Group/VLM-3R) |
| 2025-05-19 | [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) | [NeurIPS 2025](https://openreview.net/forum?id=uHGG3s0XyZ) | [YaoChengTang/3D-Visual-Illusion-Depth-Estimation](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation) |
| 2025-05-18 | [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) | [NeurIPS 2025](https://openreview.net/forum?id=SOc0tHCewe) | [yliu-cs/SSR](https://github.com/yliu-cs/SSR) |
| 2025-04-28 | [SpatialReasoner: Towards Explicit and Generalizable 3D Spatial Reasoning](https://arxiv.org/abs/2504.20024) | [NeurIPS 2025](https://openreview.net/forum?id=hFaXVjRFHI) | [johnson111788/SpatialReasoner](https://github.com/johnson111788/SpatialReasoner) |
| 2025-03-21 | [ExCap3D: Expressive 3D Scene Understanding via Object Captioning with Varying Detail](https://arxiv.org/abs/2503.17044) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1623) | [cy94/ExCap3D](https://github.com/cy94/ExCap3D) |
| 2025-03-20 | [Cross-Modal and Uncertainty-Aware Agglomeration for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2503.16707) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_Cross-Modal_and_Uncertainty-Aware_Agglomeration_for_Open-Vocabulary_3D_Scene_Understanding_CVPR_2025_paper.html) | [TyroneLi/CUA_O3D](https://github.com/TyroneLi/CUA_O3D) |
| 2025-03-14 | [Open3D-VQA: A Benchmark for Comprehensive Spatial Reasoning with Multimodal Large Language Model in Open Space](https://arxiv.org/abs/2503.11094) | arXiv | [EmbodiedCity/Open3D-VQA.code](https://github.com/EmbodiedCity/Open3D-VQA.code) |
| 2025-03-05 | [DSPNet: Dual-vision Scene Perception for Robust 3D Question Answering](https://arxiv.org/abs/2503.03190) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Luo_DSPNet_Dual-vision_Scene_Perception_for_Robust_3D_Question_Answering_CVPR_2025_paper.html) | [LZ-CH/DSPNet](https://github.com/LZ-CH/DSPNet) |
| 2025-02-17 | [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.414/) | [ml-postech/GeoDANO](https://github.com/ml-postech/GeoDANO) |
| 2024-12-30 | [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036) | [ICML 2026](https://openreview.net/forum?id=NMn3qzg6hQ) | [Changhao-Xiang/GePBench](https://github.com/Changhao-Xiang/GePBench) |
| 2024-12-24 | [3DGraphLLM: Combining Semantic Graphs and Large Language Models for 3D Scene Understanding](https://arxiv.org/abs/2412.18450) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2415) | [CognitiveAISystems/3DGraphLLM](https://github.com/CognitiveAISystems/3DGraphLLM) |
| 2024-11-30 | [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://arxiv.org/abs/2412.00493) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zheng_Video-3D_LLM_Learning_Position-Aware_Video_Representation_for_3D_Scene_Understanding_CVPR_2025_paper.html) | [LaVi-Lab/Video-3D-LLM](https://github.com/LaVi-Lab/Video-3D-LLM) |
| 2024-11-29 | [PerLA: Perceptive 3D Language Assistant](https://arxiv.org/abs/2411.19774) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mei_PerLA_Perceptive_3D_Language_Assistant_CVPR_2025_paper.html) | [gfmei/PerLA](https://github.com/gfmei/PerLA) |
| 2024-11-25 | [Open-Vocabulary Octree-Graph for 3D Scene Understanding](https://arxiv.org/abs/2411.16253) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2021) | [yifeisu/OV-Octree-Graph](https://github.com/yifeisu/OV-Octree-Graph) |
| 2024-11-24 | [ROOT: VLM based System for Indoor Scene Understanding and Beyond](https://arxiv.org/abs/2411.15714) | arXiv | [harrytea/ROOT](https://github.com/harrytea/ROOT) |
| 2024-09-26 | [LLaVA-3D: A Simple yet Effective Pathway to Empowering LMMs with 3D-awareness](https://arxiv.org/abs/2409.18125) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1603) | [ZCMax/LLaVA-3D](https://github.com/ZCMax/LLaVA-3D) |

<a id="code-views"></a>

## Pose and viewpoint changes · 位姿与视角变换

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-18 | [I-CVA: Identity-Initialized Cross-View Adaptation for Compact Multimodal Models](https://arxiv.org/abs/2612.30038) | arXiv | [tejas1794/icva](https://github.com/tejas1794/icva) |
| 2026-12-17 | [CrossViewReasoner: Spatial Reasoning for Active Perception](https://arxiv.org/abs/2612.28172) | arXiv | [ZhongyaoTuo/CrossViewReasoner](https://github.com/ZhongyaoTuo/CrossViewReasoner) |
| 2026-12-15 | [Fuse-to-Imagination: Geometrically Grounded Progressive Spatial Reasoning](https://arxiv.org/abs/2612.23932) | arXiv | [LittttleRed/fuse-to-imagination-code](https://github.com/LittttleRed/fuse-to-imagination-code) |
| 2026-11-07 | [They Can See It but Not Say It: Iterative Self Knowledge Re-expression in Visual Reasoning Relative Pose Identification](https://arxiv.org/abs/2611.10483) | [NeurIPS 2026](https://openreview.net/forum?id=b4HCV0e0V8) | [astudentuser/Codes_of_SKR-ID](https://github.com/astudentuser/Codes_of_SKR-ID) |
| 2026-10-25 | [Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?](https://arxiv.org/abs/2610.34149) | arXiv | [gtc-gh/SATE-Bench](https://github.com/gtc-gh/SATE-Bench) |
| 2026-10-04 | [Render to Reason: Novel-View Semantic Prediction Improves Spatial Understanding in VLMs](https://arxiv.org/abs/2610.05417) | arXiv | [yuqunw/R2R](https://github.com/yuqunw/R2R) |
| 2026-09-08 | [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835525) | [JHang2020/SPACE-Eval](https://github.com/JHang2020/SPACE-Eval) |
| 2026-09-07 | [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](https://arxiv.org/abs/2609.07258) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12480.pdf) | [co1dspring/MV-STRIDE](https://github.com/co1dspring/MV-STRIDE) |
| 2026-09-07 | [Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.06880) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.2083/) | [mimo-owl/povbench-eval](https://github.com/mimo-owl/povbench-eval) |
| 2026-07-16 | [Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding](https://arxiv.org/abs/2607.15054) | [NeurIPS 2026](https://openreview.net/forum?id=iy3I2l9nX3) | [Visual-AI/ViPS](https://github.com/Visual-AI/ViPS) |
| 2026-07-16 | [Reinforcing Egocentric Spatial Perception in Multimodal Large Language Models via Ego Scene Augmentation](https://arxiv.org/abs/2607.14497) | arXiv | [Chikit-WONG/spatialGraph](https://github.com/Chikit-WONG/spatialGraph) |
| 2026-06-02 | [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_Eliciting_Complex_Spatial_Reasoning_in_MLLMs_through_Wide-Baseline_Matching_CVPR_2026_paper.html) | [aim-uofa/ReasonMatch](https://github.com/aim-uofa/ReasonMatch) |
| 2026-06-01 | [SCOPE: Real-Time Natural Language Camera Agent at the Edge](https://arxiv.org/abs/2606.02951) | [HRI 2026](https://doi.org/10.1145/3757279.3785641) | [HindsboNikolaj/SCOPE](https://github.com/HindsboNikolaj/SCOPE) |
| 2026-05-31 | [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) | arXiv | [aim-uofa/TVRBench](https://github.com/aim-uofa/TVRBench) |
| 2026-05-26 | [How and What to Imagine? Visual Thinking in Unified Multimodal Models for Cross-View Spatial Reasoning](https://arxiv.org/abs/2605.27310) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1404/) | [MyLittleChange/VDrop](https://github.com/MyLittleChange/VDrop) |
| 2026-05-19 | [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) | arXiv | [hsiangwei0903/CaMo](https://github.com/hsiangwei0903/CaMo) |
| 2026-05-18 | [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) | arXiv | [Thinkirin/Crossview-Suite](https://github.com/Thinkirin/Crossview-Suite) |
| 2026-05-13 | [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) | [NeurIPS 2026](https://openreview.net/forum?id=hgAZq94Mbr) | [wcpcp/PanoWorld](https://github.com/wcpcp/PanoWorld) |
| 2026-05-12 | [Beyond Localization: A Comprehensive Benchmark of Perspective-Conditioned Spatial Reasoning in MLLMs from Omnidirectional Images](https://arxiv.org/abs/2605.12413) | [ACM MM 2026](https://doi.org/10.1145/3767308.3836277) | [Caleb-ychen/PCSR-Benchmark](https://github.com/Caleb-ychen/PCSR-Benchmark) |
| 2026-04-23 | [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.838/) | [GUYYYUG/EgoPoint](https://github.com/GUYYYUG/EgoPoint) |
| 2026-04-22 | [Exploring Spatial Intelligence from a Generative Perspective](https://arxiv.org/abs/2604.20570) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_Exploring_Spatial_Intelligence_from_a_Generative_Perspective_CVPR_2026_paper.html) | [aim-uofa/GSI-Bench](https://github.com/aim-uofa/GSI-Bench) |
| 2026-03-28 | [Communicating about Space: Language-Mediated Spatial Integration Across Partial Views](https://arxiv.org/abs/2603.27183) | arXiv | [ankursikarwar/Cosmic](https://github.com/ankursikarwar/Cosmic) |
| 2026-03-15 | [AgroOmni: A Large-Scale Multi-view Agricultural Dataset for Cross-Scale Multimodal Reasoning](https://arxiv.org/abs/2603.14342) | [NeurIPS 2026](https://openreview.net/forum?id=SGObw0CXzN) | [Jrookie2005/AgroOmni](https://github.com/Jrookie2005/AgroOmni) |
| 2026-03-08 | [3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models](https://arxiv.org/abs/2603.07751) | [ICML 2026](https://openreview.net/forum?id=Hm8OEDKpiO) | [Jasaxion/3ViewSense](https://github.com/Jasaxion/3ViewSense) |
| 2026-02-15 | [EgoSound: Benchmarking Sound Understanding in Egocentric Videos](https://arxiv.org/abs/2602.14122) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_EgoSound_Benchmarking_Sound_Understanding_in_Egocentric_Videos_CVPR_2026_paper.html) | [groolegend/EgoSound](https://github.com/groolegend/EgoSound) |
| 2025-12-29 | [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) | arXiv | [Kanghee-Lee/SpatialMosaic-project](https://github.com/Kanghee-Lee/SpatialMosaic-project) |
| 2025-12-04 | [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) | arXiv | [WangYipu2002/CrossPoint](https://github.com/WangYipu2002/CrossPoint) |
| 2025-12-02 | [Reasoning Path and Latent State Analysis for Multi-view Visual Spatial Reasoning: A Cognitive Science Perspective](https://arxiv.org/abs/2512.02340) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6483.pdf) | [pittisl/ReMindView-Bench](https://github.com/pittisl/ReMindView-Bench) |
| 2025-10-09 | [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) | [ICLR 2026](https://openreview.net/forum?id=5THcDkGGjt) | [KangLiao929/Puffin](https://github.com/KangLiao929/Puffin) |
| 2025-09-29 | [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) | [ICLR 2026](https://openreview.net/forum?id=r7rUDgGYC4) | [ZhangYuyou-10/SpinBench](https://github.com/ZhangYuyou-10/SpinBench) |
| 2025-09-08 | [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) | [ICLR 2026](https://openreview.net/forum?id=fqehqG4WvL) | [vbdi/Ego3D-Bench](https://github.com/vbdi/Ego3D-Bench) |
| 2025-08-28 | [SeqVLM: Proposal-Guided Multi-View Sequences Reasoning via VLM for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2508.20758) | [ACM MM 2025](https://doi.org/10.1145/3746027.3754985) | [JiawLin/SeqVLM](https://github.com/JiawLin/SeqVLM) |
| 2025-08-19 | [RotBench: Evaluating Multimodal Large Language Models on Identifying Image Rotation](https://arxiv.org/abs/2508.13968) | [EACL 2026](https://aclanthology.org/2026.eacl-long.259/) | [tianyiniu/RotBench](https://github.com/tianyiniu/RotBench) |
| 2025-08-14 | [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) | [ACM MM 2025](https://doi.org/10.1145/3746027.3758244) | [matthewdm0816/MVScanQA](https://github.com/matthewdm0816/MVScanQA) |
| 2025-05-29 | [MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence](https://arxiv.org/abs/2505.23764) | [ICLR 2026](https://openreview.net/forum?id=gHRoX4vXm3) | [Sage-PhysicalAI/MMSI-Bench](https://github.com/Sage-PhysicalAI/MMSI-Bench) |
| 2025-05-27 | [ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models](https://arxiv.org/abs/2505.21500) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/172.pdf) | [ZJU-REAL/ViewSpatial-Bench](https://github.com/ZJU-REAL/ViewSpatial-Bench) |
| 2025-04-21 | [Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs](https://arxiv.org/abs/2504.15280) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i14.38188) | [Chenyu-Wang567/All-Angles-Bench](https://github.com/Chenyu-Wang567/All-Angles-Bench) |
| 2025-03-19 | [EgoDTM: Towards 3D-Aware Egocentric Video-Language Pretraining](https://arxiv.org/abs/2503.15470) | [NeurIPS 2025](https://openreview.net/forum?id=r2GebY4MnU) | [xuboshen/EgoDTM](https://github.com/xuboshen/EgoDTM) |
| 2024-11-24 | [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_Is_Right_Right_Enhancing_Object_Orientation_Understanding_in_Multimodal_Large_CVPR_2025_paper.html) | [jhCOR/EgoOrientBench](https://github.com/jhCOR/EgoOrientBench) |
| 2024-07-19 | [I Know About "Up"! Enhancing Spatial Reasoning in Visual Language Models Through 3D Reconstruction](https://arxiv.org/abs/2407.14133) | arXiv | [zhouhao028/Iknow_up](https://github.com/zhouhao028/Iknow_up) |

<a id="code-maps"></a>

## Cognitive maps and world models · 认知地图与世界模型

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-08-16 | [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) | arXiv | [CKL9001/AlloEgo-VLM](https://github.com/CKL9001/AlloEgo-VLM) |
| 2026-07-07 | [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) | [NeurIPS 2026](https://openreview.net/forum?id=Xcm4VFn0nR) | [OceansDepp/CAIRN](https://github.com/OceansDepp/CAIRN) |
| 2026-06-30 | [Think While You Map: Asynchronous Vision-Language Agents for Incremental 3D Scene Graphs](https://arxiv.org/abs/2606.31471) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9724.pdf) | [denizbickici/ThinkGraphs](https://github.com/denizbickici/ThinkGraphs) |
| 2026-05-07 | [R$^3$L: Reasoning 3D Layouts from Relative Spatial Relations](https://arxiv.org/abs/2605.06758) | [ICML 2026](https://openreview.net/forum?id=LxqIJW626c) | [Neal2020GitHub/R3L](https://github.com/Neal2020GitHub/R3L) |
| 2026-04-01 | [EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs](https://arxiv.org/abs/2604.03318) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_EgoMind_Activating_Spatial_Cognition_through_Linguistic_Reasoning_in_MLLMs_CVPR_2026_paper.html) | [Hyggge/EgoMind](https://github.com/Hyggge/EgoMind) |
| 2025-10-21 | [Think with 3D: Geometric Imagination Grounded Spatial Reasoning from Limited Views](https://arxiv.org/abs/2510.18632) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Think_with_3D_Geometric_Imagination_Grounded_Spatial_Reasoning_from_Limited_CVPR_2026_paper.html) | [zhangquanchen/3DThinker](https://github.com/zhangquanchen/3DThinker) |
| 2025-06-26 | [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) | [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) | [mll-lab-nu/MindCube](https://github.com/mll-lab-nu/MindCube) |
| 2025-06-21 | [CLiViS: Unleashing Cognitive Map through Linguistic-Visual Synergy for Embodied Visual Reasoning](https://arxiv.org/abs/2506.17629) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_CLiViS_Unleashing_Cognitive_Map_through_Linguistic-Visual_Synergy_for_Embodied_Visual_CVPR_2026_paper.html) | [Teacher-Tom/CLiViS](https://github.com/Teacher-Tom/CLiViS) |
| 2024-12-18 | [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.html) | [vision-x-nyu/thinking-in-space](https://github.com/vision-x-nyu/thinking-in-space) |
| 2024-12-09 | [LLaVA-SpaceSGG: Visual Instruct Tuning for Open-vocabulary Scene Graph Generation with Enhanced Spatial Relations](https://arxiv.org/abs/2412.06322) | [WACV 2025](https://openaccess.thecvf.com/content/WACV2025/papers/Xu_LLaVA-SpaceSGG_Visual_Instruct_Tuning_for_Open-Vocabulary_Scene_Graph_Generation_with_WACV_2025_paper.pdf) | [Endlinc/LLaVA-SpaceSGG](https://github.com/Endlinc/LLaVA-SpaceSGG) |

<a id="code-diagrams"></a>

## Diagrams, maps and puzzles · 图表、地图与谜题

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-26 | [GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351) | arXiv | [AllSpark-Research/GameAtlas](https://github.com/AllSpark-Research/GameAtlas) |
| 2026-10-13 | [Game2Real-Bench: Do Toy Games Reveal and Transfer to Real-World Visual Reasoning?](https://arxiv.org/abs/2610.18834) | arXiv | [QingAnLiu/Game2Real-Bench](https://github.com/QingAnLiu/Game2Real-Bench) |
| 2026-10-11 | [A Decade of PhotoMappers: A Longitudinal Study of Crowdsourced Disaster Photos Geolocalization with Vision-Language Models and Geospatial Reasoning](https://arxiv.org/abs/2610.15403) | arXiv | [bobleegogogo/PhotoMappers-VLM](https://github.com/bobleegogogo/PhotoMappers-VLM) |
| 2026-08-22 | [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2620/) | [Abrar2652/gui-primitives](https://github.com/Abrar2652/gui-primitives) |
| 2026-06-21 | [MapReason-OSM: Can Vision-Language Models Make Graph-Verifiable Mobility Decisions from Street Maps ?](https://arxiv.org/abs/2606.22597) | arXiv | [Vi-Sri/mapreason-osm](https://github.com/Vi-Sri/mapreason-osm) |
| 2026-04-10 | [Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym](https://arxiv.org/abs/2604.09338) | arXiv | [lkaesberg/Spatial-Gym](https://github.com/lkaesberg/Spatial-Gym) |
| 2026-03-27 | [From Pixels to BFS: High Maze Accuracy Does Not Imply Visual Planning](https://arxiv.org/abs/2603.26839) | arXiv | [alrod97/LLMs_mazes](https://github.com/alrod97/LLMs_mazes) |
| 2025-12-23 | [Cube Bench: A Benchmark for Spatial Visual Reasoning in MLLMs](https://arxiv.org/abs/2512.20595) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1259/) | [dana-23/cube-bench](https://github.com/dana-23/cube-bench) |
| 2025-12-22 | [GamiBench: Evaluating Spatial Reasoning and 2D-to-3D Planning Capabilities of MLLMs with Origami Folding Tasks](https://arxiv.org/abs/2512.22207) | arXiv | [stvngo/GamiBench](https://github.com/stvngo/GamiBench) |
| 2025-12-03 | [CartoMapQA: A Fundamental Benchmark Dataset Evaluating Vision-Language Models on Cartographic Map Understanding](https://arxiv.org/abs/2512.03558) | SIGSPATIAL 2025† | [ungquanghuy-kddi/CartoMapQA](https://github.com/ungquanghuy-kddi/CartoMapQA) |
| 2025-10-25 | [DynaSolidGeo: A Dynamic Benchmark for Genuine Spatial Mathematical Reasoning of VLMs in Solid Geometry](https://arxiv.org/abs/2510.22340) | arXiv | [ChangtiWu/DynaSolidGeo](https://github.com/ChangtiWu/DynaSolidGeo) |
| 2025-10-10 | [CapGeo-Bench: Decoupling Visual Perception from Reasoning and Evaluating Geometric Understanding](https://arxiv.org/abs/2510.09302) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1062/) | [YuYingLi0/CapGeo](https://github.com/YuYingLi0/CapGeo) |
| 2025-04-21 | [VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2504.15279) | [ICLR 2026](https://openreview.net/forum?id=mXuzDDVXxi) | [VisuLogic-Benchmark/VisuLogic-Eval](https://github.com/VisuLogic-Benchmark/VisuLogic-Eval) |
| 2025-03-18 | [Can Large Vision Language Models Read Maps Like a Human?](https://arxiv.org/abs/2503.14607) | arXiv | [taco-group/MapBench](https://github.com/taco-group/MapBench) |
| 2025-02-05 | [iVISPAR -- An Interactive Visual-Spatial Reasoning Benchmark for VLMs](https://arxiv.org/abs/2502.03214) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1359/) | [SharkyBamboozle/iVISPAR](https://github.com/SharkyBamboozle/iVISPAR) |
| 2024-11-28 | [GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks](https://arxiv.org/abs/2411.19325) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/733) | [The-AI-Alliance/GEO-Bench-VLM](https://github.com/The-AI-Alliance/GEO-Bench-VLM) |
| 2024-07-02 | [VSP: Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs](https://arxiv.org/abs/2407.01863) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/42) | [UCSB-NLP-Chang/Visual-Spatial-Planning](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning) |

<a id="code-video"></a>

## Motion and temporal reasoning · 运动与时空推理

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-02 | [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) | arXiv | [liuyifan22/FlowBench](https://github.com/liuyifan22/FlowBench) |
| 2026-10-08 | [SpaceCast-Bench: Evaluating Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12402) | arXiv | [ZJU-REAL/SpaceCast-Bench](https://github.com/ZJU-REAL/SpaceCast-Bench) |
| 2026-09-01 | [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) | arXiv | [InkMindSpace/Dyn-3D](https://github.com/InkMindSpace/Dyn-3D) |
| 2026-08-28 | [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1518/) | [ASU-Suo-Lab/Inter-3D-VQA](https://github.com/ASU-Suo-Lab/Inter-3D-VQA) |
| 2026-05-21 | [VGenST-Bench: A Benchmark for Spatio-Temporal Reasoning via Active Video Synthesis](https://arxiv.org/abs/2605.22570) | arXiv | [zinosii/VGenST-Bench](https://github.com/zinosii/VGenST-Bench) |
| 2026-05-07 | [4DThinker: Thinking with 4D Imagery for Dynamic Spatial Understanding](https://arxiv.org/abs/2605.05997) | arXiv | [zhangquanchen/4DThinker](https://github.com/zhangquanchen/4DThinker) |
| 2026-04-10 | [PinpointQA: A Benchmark for Small Object-Centric Spatial Understanding in Indoor Videos](https://arxiv.org/abs/2604.08991) | arXiv | [rainchowz/PinpointQA](https://github.com/rainchowz/PinpointQA) |
| 2026-03-08 | [Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence](https://arxiv.org/abs/2603.07660) | [ICML 2026](https://openreview.net/forum?id=UGAP2F6FfV) | [Visionary-Laboratory/Holi-Spatial](https://github.com/Visionary-Laboratory/Holi-Spatial) |
| 2026-03-05 | [Thinking with Spatial Code for Physical-World Video Reasoning](https://arxiv.org/abs/2603.05591) | arXiv | [Beckschen/spatialcode](https://github.com/Beckschen/spatialcode) |
| 2025-12-11 | [FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos](https://arxiv.org/abs/2512.10927) | arXiv | [Wolfv0/FoundationMotion](https://github.com/Wolfv0/FoundationMotion) |
| 2025-12-11 | [MMSI-Video-Bench: A Holistic Benchmark for Video-Based Spatial Intelligence](https://arxiv.org/abs/2512.10863) | arXiv | [Sage-PhysicalAI/MMSI-Video-Bench](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) |
| 2025-11-21 | [R-AVST: Empowering Video-LLMs with Fine-Grained Spatio-Temporal Reasoning in Complex Audio-Visual Scenarios](https://arxiv.org/abs/2511.16901) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i9.37704) | [zhlllau/R-AVST](https://github.com/zhlllau/R-AVST) |
| 2025-10-28 | [STAR-Bench: Probing Deep Spatio-Temporal Reasoning as Audio 4D Intelligence](https://arxiv.org/abs/2510.24693) | [ICLR 2026](https://openreview.net/forum?id=Ts6j3GoZDE) | [InternLM/StarBench](https://github.com/InternLM/StarBench) |
| 2025-06-04 | [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) | [NeurIPS 2025](https://neurips.cc/virtual/2025/oral/130272) | [shlizee/savvy](https://github.com/shlizee/savvy) |
| 2025-03-31 | [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/350) | [MINT-SJTU/STI-Bench](https://github.com/MINT-SJTU/STI-Bench) |
| 2024-12-10 | [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) | [COLM 2025](https://openreview.net/pdf?id=DW8U8ZWa1U) | [arijitray1993/SAT](https://github.com/arijitray1993/SAT) |
| 2024-09-30 | [VideoINSTA: Zero-shot Long Video Understanding via Informative Spatial-Temporal Reasoning with LLMs](https://arxiv.org/abs/2409.20365) | [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.384/) | [mayhugotong/VideoINSTA](https://github.com/mayhugotong/VideoINSTA) |

<a id="code-memory"></a>

## Streaming and spatial memory · 流式视频与空间记忆

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-24 | [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) | arXiv | [H-EmbodVis/Uspace](https://github.com/H-EmbodVis/Uspace) |
| 2026-12-23 | [Memor: Scaling Flexible Memory Decoding for Spatial Intelligence](https://arxiv.org/abs/2612.38632) | arXiv | [facebookresearch/memor](https://github.com/facebookresearch/memor) |
| 2026-11-30 | [AuditMap: Self-Auditing Spatial Video Agents with Persistent Map](https://arxiv.org/abs/2612.00260) | arXiv | [weixingW/AuditMap](https://github.com/weixingW/AuditMap) |
| 2026-11-23 | [SuperNav-1.5: Structured Spatial Memory for Agentic Navigation Systems](https://arxiv.org/abs/2611.29912) | arXiv | [zju3dv/SuperNav](https://github.com/zju3dv/SuperNav) |
| 2026-11-19 | [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) | arXiv | [shamanneo/prospace](https://github.com/shamanneo/prospace) |
| 2026-09-30 | [EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations](https://arxiv.org/abs/2612.08017) | arXiv | [3dlg-hcvc/EgoRecall](https://github.com/3dlg-hcvc/EgoRecall) |
| 2026-09-04 | [Linguistic Trajectory Encoding for Efficient Long-Horizon Spatial Memory in Embodied Agents](https://arxiv.org/abs/2609.04802) | [NeurIPS 2026](https://openreview.net/forum?id=UwaYppr2E8) | [Sealical/st-mem](https://github.com/Sealical/st-mem) |
| 2026-07-13 | [Parse, Search, and Confirmation: Training-Free Aerial Vision-and-Dialog Navigation with Chain-of-Thought Reasoning and Structured Spatial Memory](https://arxiv.org/abs/2607.11529) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Qi_Parse_Search_and_Confirmation_Training-Free_Aerial_Vision-and-Dialog_Navigation_with_Chain-of-Thought_CVPR_2026_paper.html) | [QY6616/PSC-AVDN](https://github.com/QY6616/PSC-AVDN) |
| 2026-06-13 | [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) | [ICML 2026](https://openreview.net/forum?id=UfVYPA9VnD) | [cocowy1/UCS-Bench](https://github.com/cocowy1/UCS-Bench) |
| 2026-06-05 | [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1896.pdf) | [hanxunyu/Stream3D-VLM](https://github.com/hanxunyu/Stream3D-VLM) |
| 2026-06-02 | [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2374/) | [InternLM/OVO-S-Bench](https://github.com/InternLM/OVO-S-Bench) |
| 2026-05-18 | [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) | arXiv | [RuipingL/EgoExoMem](https://github.com/RuipingL/EgoExoMem) |
| 2026-03-13 | [SVCBench: A Streaming Video Counting Benchmark for Spatial-Temporal State Maintenance](https://arxiv.org/abs/2603.12703) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1279.pdf) | [buaa-colalab/SVCBench](https://github.com/buaa-colalab/SVCBench) |
| 2026-03-12 | [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10554.pdf) | [THU-SI/Spatial-TTT](https://github.com/THU-SI/Spatial-TTT) |
| 2025-11-25 | [Vision-Language Memory for Spatial Reasoning](https://arxiv.org/abs/2511.20644) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4761.pdf) | [sair-lab/VLM2](https://github.com/sair-lab/VLM2) |
| 2025-11-06 | [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) | [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) | [cambrian-mllm/cambrian-s](https://github.com/cambrian-mllm/cambrian-s) |
| 2025-09-26 | [JanusVLN: Decoupling Semantics and Spatiality with Dual Implicit Memory for Vision-Language Navigation](https://arxiv.org/abs/2509.22548) | [ICLR 2026](https://openreview.net/forum?id=RnuB0Nlbd5) | [MIV-XJTU/JanusVLN](https://github.com/MIV-XJTU/JanusVLN) |
| 2025-03-20 | [M3: 3D-Spatial MultiModal Memory](https://arxiv.org/abs/2503.16413) | [ICLR 2025](https://openreview.net/forum?id=XYdstv3ySl) | [MaureenZOU/m3-spatial](https://github.com/MaureenZOU/m3-spatial) |

<a id="code-navigation"></a>

## Navigation and driving · 导航与驾驶

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-24 | [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) | [NeurIPS 2026](https://openreview.net/forum?id=lU1kNLfVEL) | [dyfcalid/Lost-on-Campus](https://github.com/dyfcalid/Lost-on-Campus) |
| 2026-11-24 | [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143) | arXiv | [rxjfighting/ROAM-Bench](https://github.com/rxjfighting/ROAM-Bench) |
| 2026-10-19 | [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659) | arXiv | [JesseZZZZZ/SpatialScout](https://github.com/JesseZZZZZ/SpatialScout) |
| 2026-10-16 | [STRIDE: Evaluating Spatiotemporal Reasoning in Driving Edge Cases](https://arxiv.org/abs/2610.22795) | arXiv | [PlusLabNLP/STRIDE](https://github.com/PlusLabNLP/STRIDE) |
| 2026-09-24 | [Beyond Spatial Benchmarks: From Spatial Reasoning to Navigation](https://arxiv.org/abs/2609.29934) | arXiv | [ylwhxht/Spatial-Nav](https://github.com/ylwhxht/Spatial-Nav) |
| 2026-09-20 | [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) | arXiv | [PKU-VaLuE-Lab/OmniEcho](https://github.com/PKU-VaLuE-Lab/OmniEcho) |
| 2026-09-16 | [AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation](https://arxiv.org/abs/2609.18789) | arXiv | [humanoidAdaGeoVLN/adageovln](https://github.com/humanoidAdaGeoVLN/adageovln) |
| 2026-08-27 | [UrbanGround: From Local Perception to Spatial Agency in a Real-Scale City](https://arxiv.org/abs/2608.27456) | arXiv | [UrbanGround/UrbanGround](https://github.com/UrbanGround/UrbanGround) |
| 2026-07-14 | [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835635) | [IntelliSensing/Self-in-Space](https://github.com/IntelliSensing/Self-in-Space) |
| 2026-06-26 | [SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion](https://arxiv.org/abs/2606.27876) | arXiv | [Hyu-Zhang/SpatialUAV](https://github.com/Hyu-Zhang/SpatialUAV) |
| 2026-05-25 | [Sentinel: Embodied Cooperative Spatial Reasoning and Planning](https://arxiv.org/abs/2605.26239) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8238.pdf) | [UMass-Embodied-AGI/Sentinel](https://github.com/UMass-Embodied-AGI/Sentinel) |
| 2026-02-24 | [UDVideoQA: A Traffic Video Question Answering Dataset for Multi-Object Spatio-Temporal Reasoning in Urban Dynamics](https://arxiv.org/abs/2602.21137) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40695) | [UDVideoQA/UDVideoQA-finetune](https://github.com/UDVideoQA/UDVideoQA-finetune) |
| 2026-01-04 | [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) | arXiv | [VisionXLab/AirSpatialBot](https://github.com/VisionXLab/AirSpatialBot) |
| 2025-12-11 | [SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving](https://arxiv.org/abs/2512.10719) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) | [zhenghao2519/SpaceDrive](https://github.com/zhenghao2519/SpaceDrive) |
| 2025-12-09 | [Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning](https://arxiv.org/abs/2512.08639) | arXiv | [return-sleep/AeroAct](https://github.com/return-sleep/AeroAct) |
| 2025-12-08 | [Geo3DVQA: Evaluating Vision-Language Models for 3D Geospatial Reasoning from Aerial Imagery](https://arxiv.org/abs/2512.07276) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/244) | [mm1129/Geo3DVQA](https://github.com/mm1129/Geo3DVQA) |
| 2025-11-24 | [Prune-Then-Plan: Step-Level Calibration for Stable Frontier Exploration in Embodied Question Answering](https://arxiv.org/abs/2511.19768) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40817) | [NoahFrahm/Prune-Then-Plan](https://github.com/NoahFrahm/Prune-Then-Plan) |
| 2025-11-22 | [RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios](https://arxiv.org/abs/2511.18011) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10203.pdf) | [tsinghua-fib-lab/RoadBench](https://github.com/tsinghua-fib-lab/RoadBench) |
| 2025-11-17 | [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html) | [linglingxiansen/SpatialSKy](https://github.com/linglingxiansen/SpatialSKy) |
| 2025-09-17 | [FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph](https://arxiv.org/abs/2509.13733) | arXiv | [HorizonRobotics/HoloAgent](https://github.com/HorizonRobotics/HoloAgent) |
| 2025-08-14 | [STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes](https://arxiv.org/abs/2508.10427) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i7.37441) | [turingmotors/STRIDE-QA-Dataset](https://github.com/turingmotors/STRIDE-QA-Dataset) |
| 2025-06-29 | [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/247) | [tsinghua-fib-lab/UrbanLLaVA](https://github.com/tsinghua-fib-lab/UrbanLLaVA) |
| 2025-05-19 | [SpatialLLM: From Multi-modality Data to Urban Spatial Intelligence](https://arxiv.org/abs/2505.12703) | arXiv | [WHU-USI3DV/SpatialLLM](https://github.com/WHU-USI3DV/SpatialLLM) |
| 2025-03-16 | [Logic-RAG: Augmenting Large Multimodal Models with Visual-Spatial Knowledge for Road Scene Understanding](https://arxiv.org/abs/2503.12663) | arXiv | [Imran2205/LogicRAG](https://github.com/Imran2205/LogicRAG) |
| 2025-03-11 | [Talk2PC: Enhancing 3D Visual Grounding through LiDAR and Radar Point Clouds Fusion for Autonomous Driving](https://arxiv.org/abs/2503.08336) | arXiv | [GuanRunwei/TPCNet](https://github.com/GuanRunwei/TPCNet) |
| 2024-12-19 | [GraphEQA: Using 3D Semantic Scene Graphs for Real-time Embodied Question Answering](https://arxiv.org/abs/2412.14480) | arXiv | [SaumyaSaxena/graph_eqa](https://github.com/SaumyaSaxena/graph_eqa) |
| 2024-11-20 | [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) | [NeurIPS 2025](https://openreview.net/forum?id=A9Jfrc1ouy) | [XiandaGuo/Drive-MLLM](https://github.com/XiandaGuo/Drive-MLLM) |
| 2024-11-08 | [End-to-End Navigation with Vision Language Models: Transforming Spatial Reasoning into Question-Answering](https://arxiv.org/abs/2411.05755) | arXiv | [Jirl-upenn/VLMnav](https://github.com/Jirl-upenn/VLMnav) |

<a id="code-robotics"></a>

## Manipulation and interaction · 机器人操作与交互

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-07 | [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) | arXiv | [blinleaf/SpaVLA](https://github.com/blinleaf/SpaVLA) |
| 2026-11-28 | [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) | arXiv | [MingchaoQi/Robo3D-VLM](https://github.com/MingchaoQi/Robo3D-VLM) |
| 2026-11-23 | [Ground, Guide, Act: Improving VLA Spatial Generalization with Multimodal Foundation Models](https://arxiv.org/abs/2611.31452) | arXiv | [Tom-zgt/MFM-VLA](https://github.com/Tom-zgt/MFM-VLA) |
| 2026-11-05 | [SLA: Scaling Spatial-Language-Action Model via Continual Pre-training](https://arxiv.org/abs/2611.08373) | arXiv | [OpenHelix-Team/Spatial-Forcing](https://github.com/OpenHelix-Team/Spatial-Forcing) |
| 2026-11-03 | [MESA: An Evaluation Framework for Compositional, Semantic, and Spatial Generalization in Robotics](https://arxiv.org/abs/2611.05567) | arXiv | [pairlab/mesa-env](https://github.com/pairlab/mesa-env) |
| 2026-07 | [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) | [ICML 2026](https://proceedings.mlr.press/v306/wu26bi.html) | [xiaomi-research/spatio-lm](https://github.com/xiaomi-research/spatio-lm) |
| 2026-05-29 | [SpatialAct: Probing Spatial Reasoning-to-Action Capabilities of VLM Agents in 3D Scenes](https://arxiv.org/abs/2605.31148) | arXiv | [tsinghua-fib-lab/SpatialAct](https://github.com/tsinghua-fib-lab/SpatialAct) |
| 2026-05-16 | [EPIC-Bench: A Perception-Centric Benchmark for Fine-Grained Embodied Visual Grounding in Vision-Language Models](https://arxiv.org/abs/2605.17070) | arXiv | [rxc205/EPIC-Bench-Eval](https://github.com/rxc205/EPIC-Bench-Eval) |
| 2026-03-27 | [HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models](https://arxiv.org/abs/2603.26362) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sayem_HandVQA_Diagnosing_and_Improving_Fine-Grained_Spatial_Reasoning_about_Hands_in_CVPR_2026_paper.html) | [kcsayem/handvqa](https://github.com/kcsayem/handvqa) |
| 2026-03-01 | [ArtLLM: Generating Articulated Assets via 3D LLM](https://arxiv.org/abs/2603.01142) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_ArtLLM_Generating_Articulated_Assets_via_3D_LLM_CVPR_2026_paper.html) | [AuthorityWang/ArtLLM](https://github.com/AuthorityWang/ArtLLM) |
| 2026-02-20 | [ROCKET: Residual-Oriented Multi-Layer Alignment for Spatially-Aware Vision-Language-Action Models](https://arxiv.org/abs/2602.17951) | [NeurIPS 2026](https://openreview.net/forum?id=XvSZyjKLY8) | [CASE-Lab-UMD/ROCKET-VLA](https://github.com/CASE-Lab-UMD/ROCKET-VLA) |
| 2025-12-15 | [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1304.pdf) | [Zhoues/RoboTracer](https://github.com/Zhoues/RoboTracer) |
| 2025-10-22 | [Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes](https://arxiv.org/abs/2510.19400) | [ICLR 2026](https://openreview.net/forum?id=jXDZJAfRZB) | [microsoft/MV-RoboBench](https://github.com/microsoft/MV-RoboBench) |
| 2025-06-04 | [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) | [NeurIPS 2025](https://openreview.net/forum?id=OGxalNUHbJ) | [Zhoues/RoboRefer](https://github.com/Zhoues/RoboRefer) |
| 2025-03-16 | [VISO-Grasp: Vision-Language Informed Spatial Object-centric 6-DoF Active View Planning and Grasping in Clutter and Invisibility](https://arxiv.org/abs/2503.12609) | IROS 2025† | [YitianShi/vMF-Contact](https://github.com/YitianShi/vMF-Contact) |
| 2025-02-11 | [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) | arXiv | [byungokhan/Space-awareVLM](https://github.com/byungokhan/Space-awareVLM) |
| 2024-11-25 | [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) | [NVlabs/RoboSpatial](https://github.com/NVlabs/RoboSpatial) |
| 2024-09-03 | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) | arXiv | [huangwl18/ReKep](https://github.com/huangwl18/ReKep) |

<a id="code-learning"></a>

## Training data and supervision · 训练数据与监督

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-09-23 | [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2273/) | [Shreyansh262/Small-Yet-Assistive](https://github.com/Shreyansh262/Small-Yet-Assistive) |
| 2026-09-07 | [SpatialBlock: Enhancing Spatial Intelligence in LVLMs via Synthetic Block-Stacking Problem](https://arxiv.org/abs/2609.07064) | arXiv | [rsoohyun/SpatialBlock](https://github.com/rsoohyun/SpatialBlock) |
| 2026-05-05 | [JoyAI-Image: Awaking Spatial Intelligence in Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2605.04128) | arXiv | [jd-opensource/JoyAI-Image](https://github.com/jd-opensource/JoyAI-Image) |
| 2026-04-08 | [OpenSpatial: A Principled Data Engine for Empowering Spatial Intelligence](https://arxiv.org/abs/2604.07296) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6992.pdf) | [VINHYU/OpenSpatial](https://github.com/VINHYU/OpenSpatial) |
| 2025-11-17 | [Scaling Spatial Intelligence with Multimodal Foundation Models](https://arxiv.org/abs/2511.13719) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cai_Scaling_Spatial_Intelligence_with_Multimodal_Foundation_Models_CVPR_2026_paper.html) | [OpenSenseNova/SenseNova-SI](https://github.com/OpenSenseNova/SenseNova-SI) |
| 2025-10-25 | [GRAID: Enhancing Spatial Reasoning of VLMs Through High-Fidelity Data Generation](https://arxiv.org/abs/2510.22118) | arXiv | [KE7/graid](https://github.com/KE7/graid) |
| 2025-10-09 | [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) | [ICLR 2026](https://openreview.net/forum?id=KtrFXlvgrK) | [ZJU-REAL/SpatialLadder](https://github.com/ZJU-REAL/SpatialLadder) |
| 2025-09-29 | [Visual Jigsaw Post-Training Improves MLLMs](https://arxiv.org/abs/2509.25190) | [ICLR 2026](https://openreview.net/forum?id=tBf2SUzfZw) | [penghao-wu/visual_jigsaw](https://github.com/penghao-wu/visual_jigsaw) |
| 2025-07 | [FORG3D: Flexible Object Rendering for Generating Vision-Language Spatial Reasoning Data from 3D Scenes](https://aclanthology.org/2025.acl-demo.36/) | ACL Demo 2025 | [compling-wat/FORG3D](https://github.com/compling-wat/FORG3D) |
| 2025-05-28 | [Spatial Knowledge Graph-Guided Multimodal Synthesis](https://arxiv.org/abs/2505.22633) | arXiv | [zjunlp/Knowledge2Data](https://github.com/zjunlp/Knowledge2Data) |
| 2025-05-21 | [DC-Scene: Data-Centric Learning for 3D Scene Understanding](https://arxiv.org/abs/2505.15232) | arXiv | [AIGeeksGroup/DC-Scene](https://github.com/AIGeeksGroup/DC-Scene) |
| 2025-05-16 | [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) | arXiv | [dktpt44/ChatMap](https://github.com/dktpt44/ChatMap) |
| 2025-03-29 | [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) | [NeurIPS 2025](https://openreview.net/forum?id=GzgPleFl8f) | [LogosIntelligenceLab/SPAR](https://github.com/LogosIntelligenceLab/SPAR) |
| 2024-12-09 | [ProVision: Programmatically Scaling Vision-centric Instruction Data for Multimodal Language Models](https://arxiv.org/abs/2412.07012) | arXiv | [JieyuZ2/ProVision](https://github.com/JieyuZ2/ProVision) |
| 2024-11-20 | [Learning to Reason Iteratively and Parallelly for Complex Visual Reasoning Scenarios](https://arxiv.org/abs/2411.13754) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f9668d223e713943634dce9c66e8f2c1-Abstract-Conference.html) | [shantanuj/IPRM_Iterative_and_Parallel_Reasoning_Mechanism](https://github.com/shantanuj/IPRM_Iterative_and_Parallel_Reasoning_Mechanism) |
| 2024-11-05 | [VLA-3D: A Dataset for 3D Semantic Scene Understanding and Navigation](https://arxiv.org/abs/2411.03540) | arXiv | [HaochenZ11/VLA-3D](https://github.com/HaochenZ11/VLA-3D) |
| 2024-10-21 | [Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning](https://arxiv.org/abs/2410.16162) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.217/) | [YihongT/Sparkle](https://github.com/YihongT/Sparkle) |
| 2024-07-09 | [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1072/) | [zwq2018/Multi-modal-Self-instruct](https://github.com/zwq2018/Multi-modal-Self-instruct) |

<a id="code-reward"></a>

## Reinforcement learning · 强化学习与奖励

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-11-23 | [Spatial-Zero: Self-Evolving Spatial Reasoning in Vision-Language Models from Zero Data](https://arxiv.org/abs/2611.30424) | arXiv | [YutongLi2024/Spatial-Zero](https://github.com/YutongLi2024/Spatial-Zero) |
| 2026-11-07 | [Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER](https://arxiv.org/abs/2611.10552) | [NeurIPS 2026](https://openreview.net/forum?id=Ux4SAiuLgN) | [minhngh/Tiger](https://github.com/minhngh/Tiger) |
| 2026-09-30 | [SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision--Language Models](https://arxiv.org/abs/2609.38716) | arXiv | [rafiibnsultan/SpatialCORE](https://github.com/rafiibnsultan/SpatialCORE) |
| 2026-05-18 | [Leveraging Latent Visual Reasoning in Silence](https://arxiv.org/abs/2605.18641) | [NeurIPS 2026](https://openreview.net/forum?id=UWAxka38jg) | [ddydyd32/silent-lvr](https://github.com/ddydyd32/silent-lvr) |
| 2025-12-03 | [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://arxiv.org/abs/2512.04069) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_SpaceTools_Tool-Augmented_Spatial_Reasoning_via_Double_Interactive_RL_CVPR_2026_paper.html) | [spacetools/SpaceTools](https://github.com/spacetools/SpaceTools) |
| 2025-10-31 | [Spatial-SSRL: Enhancing Spatial Understanding via Self-Supervised Reinforcement Learning](https://arxiv.org/abs/2510.27606) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Spatial-SSRL_Enhancing_Spatial_Understanding_via_Self-Supervised_Reinforcement_Learning_CVPR_2026_paper.html) | [InternLM/Spatial-SSRL](https://github.com/InternLM/Spatial-SSRL) |
| 2025-10-16 | [Spatial Preference Rewarding for MLLMs Spatial Understanding](https://arxiv.org/abs/2510.14374) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1662) | [hanqiu-hq/SPR](https://github.com/hanqiu-hq/SPR) |
| 2025-10-02 | [RewardMap: Tackling Sparse Rewards in Fine-grained Visual Reasoning via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2510.02240) | [ICLR 2026](https://openreview.net/forum?id=iRVbPxHNrX) | [fscdc/RewardMap](https://github.com/fscdc/RewardMap) |
| 2025-09-29 | [VideoAnchor: Reinforcing Subspace-Structured Visual Cues for Coherent Visual-Spatial Reasoning](https://arxiv.org/abs/2509.25151) | [ICLR 2026](https://openreview.net/forum?id=2JLPQbHABc) | [feufhd/VideoAnchor](https://github.com/feufhd/VideoAnchor) |
| 2025-08-08 | [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i25.39178) | [bytedance/SIFThinker](https://github.com/bytedance/SIFThinker) |
| 2025-07-31 | [3D-R1: Enhancing Reasoning in 3D VLMs for Unified Scene Understanding](https://arxiv.org/abs/2507.23478) | arXiv | [AIGeeksGroup/3D-R1](https://github.com/AIGeeksGroup/3D-R1) |
| 2025-07-06 | [Enhancing Spatial Reasoning in Vision-Language Models via Chain-of-Thought Prompting and Reinforcement Learning](https://arxiv.org/abs/2507.13362) | arXiv | [Yvonne511/spatial-vlm-investigator](https://github.com/Yvonne511/spatial-vlm-investigator) |
| 2025-06-21 | [Scene-R1: Video-Grounded Large Language Models for 3D Scene Reasoning with Lightweight Annotations](https://arxiv.org/abs/2506.17545) | arXiv | [819346675/Scene-R1](https://github.com/819346675/Scene-R1) |
| 2025-04-02 | [SpaceR: Reinforcing MLLMs in Video Spatial Reasoning](https://arxiv.org/abs/2504.01805) | arXiv | [OuyangKun10/SpaceR](https://github.com/OuyangKun10/SpaceR) |
| 2025-03-27 | [Video-R1: Reinforcing Video Reasoning in MLLMs](https://arxiv.org/abs/2503.21776) | [NeurIPS 2025](https://openreview.net/forum?id=a2JTVVvcEl) | [tulerfeng/Video-R1](https://github.com/tulerfeng/Video-R1) |
| 2025-03-24 | [MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse](https://arxiv.org/abs/2503.18470) | [ICLR 2026](https://openreview.net/forum?id=EdQzLC0Zra) | [PzySeere/MetaSpatial](https://github.com/PzySeere/MetaSpatial) |
| 2025-03-16 | [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/792) | [WPR001/Ego-ST](https://github.com/WPR001/Ego-ST) |

<a id="code-distillation"></a>

## Distillation · 知识蒸馏

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-10-08 | [Distilling Routed 3D Privilege for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12355) | arXiv | [ZJU-REAL/GPD](https://github.com/ZJU-REAL/GPD) |
| 2026-09-29 | [Spatial-OPSD: Self-Improving Spatial Reasoning via Label-Free Self-Distillation](https://arxiv.org/abs/2609.37055) | arXiv | [vermouth599/Spatial-OPSD](https://github.com/vermouth599/Spatial-OPSD) |
| 2026-08-11 | [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) | [NeurIPS 2026](https://openreview.net/forum?id=VZx7BlptSD) | [kietngt00/MVRD](https://github.com/kietngt00/MVRD) |
| 2026-05-31 | [Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs](https://arxiv.org/abs/2606.01215) | [ICML 2026](https://openreview.net/forum?id=Q3M37WtXsW) | [oceanflowlab/APEIRIA](https://github.com/oceanflowlab/APEIRIA) |
| 2026-04-29 | [World2VLM: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning](https://arxiv.org/abs/2604.26934) | arXiv | [WanyueZhang-ai/World2VLM](https://github.com/WanyueZhang-ai/World2VLM) |

<a id="code-tools"></a>

## Prompting, search and tools · 提示、搜索与工具

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-13 | [CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent](https://arxiv.org/abs/2612.20859) | arXiv | [fhfjsd1/CogSpace](https://github.com/fhfjsd1/CogSpace) |
| 2026-12-04 | [Hit or Miss? Synthetic In-Context Demonstrations for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.07901) | arXiv | [lavi-unibg/synthetic-in-context-learning](https://github.com/lavi-unibg/synthetic-in-context-learning) |
| 2026-12-01 | [SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents](https://arxiv.org/abs/2612.02447) | arXiv | [cvlab-kaist/SpatialPaw](https://github.com/cvlab-kaist/SpatialPaw) |
| 2026-11-28 | [HeightProg: Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images](https://arxiv.org/abs/2611.38730) | arXiv | [Avalon-S/HeightProg](https://github.com/Avalon-S/HeightProg) |
| 2026-11-23 | [Parsing Visual Latents for Multimodal Spatial Reasoning](https://arxiv.org/abs/2611.31021) | arXiv | [Harvard-AI-and-Robotics-Lab/LatentParse](https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse) |
| 2026-11-08 | [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) | [NeurIPS 2026](https://openreview.net/forum?id=L6id31iRwA) | [tmlr-group/Spatial-Harness](https://github.com/tmlr-group/Spatial-Harness) |
| 2026-10-15 | [MJev-Spatial: System One Spatial Intelligence via Native Attention Matching](https://arxiv.org/abs/2610.22276) | arXiv | [Fr0zenCrane/MJev-Spatial](https://github.com/Fr0zenCrane/MJev-Spatial) |
| 2026-10-13 | [Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes](https://arxiv.org/abs/2610.18356) | [NeurIPS 2026](https://openreview.net/forum?id=ls2ORqqsqZ) | [AMAP-ML/Urbex](https://github.com/AMAP-ML/Urbex) |
| 2026-09-28 | [SpatialSkill: Self-Evolving Skills for Cross-View Spatial Reasoning](https://arxiv.org/abs/2609.34124) | arXiv | [vindahi/SpatialSkill](https://github.com/vindahi/SpatialSkill) |
| 2026-09-14 | [Reasoning with Image Generation](https://arxiv.org/abs/2609.16409) | COLM 2026† | [multimodal-ai-lab/reimagin](https://github.com/multimodal-ai-lab/reimagin) |
| 2026-06-30 | [Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning](https://arxiv.org/abs/2606.31645) | arXiv | [YuxiangXie2003/RoboSpatialBrain](https://github.com/YuxiangXie2003/RoboSpatialBrain) |
| 2026-04-23 | [SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning](https://arxiv.org/abs/2604.21190) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9786.pdf) | [CY-H1329/SpatiO](https://github.com/CY-H1329/SpatiO) |
| 2026-01-19 | [Think3D: Thinking with Space for Spatial Reasoning](https://arxiv.org/abs/2601.13029) | arXiv | [zhangzaibin/spagent](https://github.com/zhangzaibin/spagent) |
| 2026-01-14 | [OpenVoxel: Training-Free Grouping and Captioning Voxels for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2601.09575) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_OpenVoxel_Training-Free_Grouping_and_Captioning_Voxels_for_Open-Vocabulary_3D_Scene_CVPR_2026_paper.html) | [NVlabs/OpenVoxel](https://github.com/NVlabs/OpenVoxel) |
| 2026-01-08 | [CoV: Chain-of-View Prompting for Spatial Reasoning](https://arxiv.org/abs/2601.05172) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1623/) | [ziplab/CoV](https://github.com/ziplab/CoV) |
| 2025-12-24 | [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934) | [ICLR 2026](https://openreview.net/forum?id=XCW1l9qcxy) | [transductive-visualprogram/tvp](https://github.com/transductive-visualprogram/tvp) |
| 2025-12-11 | [Tool-Augmented Spatiotemporal Reasoning for Streamlining Video Question Answering Task](https://arxiv.org/abs/2512.10359) | [NeurIPS 2025](https://openreview.net/forum?id=OFz4VDn0SO) | [fansunqi/VideoTool](https://github.com/fansunqi/VideoTool) |
| 2025-12-05 | [Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling](https://arxiv.org/abs/2512.05809) | arXiv | [chandar-lab/visa-for-mindjourney](https://github.com/chandar-lab/visa-for-mindjourney) |
| 2025-11-19 | [Adapt-As-You-Walk Through the Clouds: Training-Free Online Test-Time Adaptation of 3D Vision-Language Foundation Models](https://arxiv.org/abs/2511.15311) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i11.37888) | [Mehran-TAM/Uni-Adapter](https://github.com/Mehran-TAM/Uni-Adapter) |
| 2025-10-28 | [Enhancing Vision-Language Models for Autonomous Driving through Task-Specific Prompting and Spatial Reasoning](https://arxiv.org/abs/2510.24152) | arXiv | [wuaodi/UCAS-CSU-phase2](https://github.com/wuaodi/UCAS-CSU-phase2) |
| 2025-07-16 | [MindJourney: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2507.12508) | [NeurIPS 2025](https://openreview.net/forum?id=L2W4wQsNkY) | [UMass-Embodied-AGI/MindJourney](https://github.com/UMass-Embodied-AGI/MindJourney) |
| 2025-07-14 | [Warehouse Spatial Question Answering with LLM Agent](https://arxiv.org/abs/2507.10778) | arXiv | [hsiangwei0903/SpatialAgent](https://github.com/hsiangwei0903/SpatialAgent) |
| 2025-02-10 | [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Marsili_Visual_Agentic_AI_for_Spatial_Reasoning_with_a_Dynamic_API_CVPR_2025_paper.html) | [damianomarsili/VADAR](https://github.com/damianomarsili/VADAR) |
| 2024-12-16 | [Emma-X: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/abs/2412.11974) | [ACL 2025](https://aclanthology.org/2025.acl-long.695/) | [declare-lab/Emma-X](https://github.com/declare-lab/Emma-X) |
| 2024-09-15 | [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.947/) | [andrewliao11/Q-Spatial-Bench-code](https://github.com/andrewliao11/Q-Spatial-Bench-code) |

<a id="code-compression"></a>

## Token and frame efficiency · 视觉标记与帧压缩

| Date | Paper | Venue | Repository |
|---|---|---|---|
| 2026-12-11 | [From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs](https://arxiv.org/abs/2612.18487) | arXiv | [qiaomu0516/Q3DPress](https://github.com/qiaomu0516/Q3DPress) |
| 2026-10-09 | [GeoGR: Spatial-Semantic Token Compression and Group Routing for Efficient 3D VLMs](https://arxiv.org/abs/2610.13035) | arXiv | [EIT-NLP/GeoGR](https://github.com/EIT-NLP/GeoGR) |
| 2026-08-13 | [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/abs/2608.13226) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9631.pdf) | [Brucess/CoverPrune](https://github.com/Brucess/CoverPrune) |
| 2026-08-05 | [HiSC: Hierarchical Spatial Clustering Token Compression for Efficient 3D Scene Understanding](https://arxiv.org/abs/2608.04610) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835801) | [elecreak/HiSC](https://github.com/elecreak/HiSC) |
| 2026-08-02 | [3DZip: Spatial-Aware Feature Diversity-Guided Token Compression for 3D Question Answering](https://arxiv.org/abs/2608.01185) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10383.pdf) | [cvsp-lab/3DZip](https://github.com/cvsp-lab/3DZip) |
| 2026-06-30 | [PruneGround: Plug-and-play Spatial Pruning for 3D Visual Grounding](https://arxiv.org/abs/2606.31148) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1578/) | [leduckhai/PruneGround](https://github.com/leduckhai/PruneGround) |
| 2026-05-19 | [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) | [NeurIPS 2026](https://openreview.net/forum?id=XyYCbuAP7m) | [Ma-Potter/EventPrune](https://github.com/Ma-Potter/EventPrune) |
| 2026-04-21 | [CAPruner: Conceptual-Adjacent Scene Graph Pruner for Enhancing 3D Spatial Reasoning of Large Language Models](https://arxiv.org/abs/2606.07529) | [ACL 2026](https://aclanthology.org/2026.acl-long.23/) | [fz-zsl/CAPruner](https://github.com/fz-zsl/CAPruner) |
| 2026-04-03 | [Efficient3D: A Unified Framework for Adaptive and Debiased Token Reduction in 3D MLLMs](https://arxiv.org/abs/2604.02689) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41382) | [sol924/Efficient3D](https://github.com/sol924/Efficient3D) |
| 2025-10-19 | [Pursuing Minimal Sufficiency in Spatial Reasoning](https://arxiv.org/abs/2510.16688) | [ICLR 2026](https://openreview.net/forum?id=bZAKJwyn1n) | [gyj155/mssr](https://github.com/gyj155/mssr) |
| 2025-07-12 | [Fast3D: Accelerating 3D Multi-modal Large Language Models for Efficient 3D Scene Understanding](https://arxiv.org/abs/2507.09334) | [ACM MM 2025](https://doi.org/10.1145/3746027.3755119) | [wencan25/Fast3D](https://github.com/wencan25/Fast3D) |
| 2025-02-07 | [DCFormer: Efficient 3D Vision-Language Modeling with Decomposed Convolutions](https://arxiv.org/abs/2502.05091) | arXiv | [mirthAI/DCFormer](https://github.com/mirthAI/DCFormer) |

<a id="other"></a>

## Data and project pages

These entries had data or project information at inspection time. They do not count toward the code total.

| Date | Paper | Type | Repository |
|---|---|---|---|
| 2026-12-23 | [OpenXNav: A Generalist Physical Agent for Any Open-World Navigation](https://arxiv.org/abs/2612.39195) | project | [ZYT-AIM/OpenXNav](https://github.com/ZYT-AIM/OpenXNav) |
| 2026-12-16 | [SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos](https://arxiv.org/abs/2612.26210) | project | [Visionary-Laboratory/SceneCompiler](https://github.com/Visionary-Laboratory/SceneCompiler) |
| 2026-12-11 | [LiveSpace: Online Spatial Memory and Real-Time Reasoning for Streaming Spatial Intelligence](https://arxiv.org/abs/2612.18693) | project | [YoungbeomYoo/LiveSpace](https://github.com/YoungbeomYoo/LiveSpace) |
| 2026-12-05 | [SpaDAG: Planning and Learning with Checkable Task Graphs for Spatial Reasoning](https://arxiv.org/abs/2612.09018) | project | [W-Ted/SpaDAG](https://github.com/W-Ted/SpaDAG) |
| 2026-12-04 | [SMVP: Multi-View Visual Token Pruning for Accelerating Vision-Language Spatial Understanding](https://arxiv.org/abs/2612.06846) | project | [fanyunfeng-bit/SMVP](https://github.com/fanyunfeng-bit/SMVP) |
| 2026-12-02 | [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349) | project | [cvlab-kaist/Quartet4D](https://github.com/cvlab-kaist/Quartet4D) |
| 2026-12-01 | [Resolving Set-Valued 3D Visual Grounding in 2D with One Vision-Language Model Call](https://arxiv.org/abs/2612.02382) | project | [yathAg/set-valued-3dvg](https://github.com/yathAg/set-valued-3dvg) |
| 2026-12-01 | [Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding](https://arxiv.org/abs/2612.02015) | project | [zhouzjj/CoSpatial-Bench](https://github.com/zhouzjj/CoSpatial-Bench) |
| 2026-11-29 | [SpatialProbe: Diagnosing Internal 3D Representations of Vision-Language Models for Fine-Grained Spatial Reasoning](https://arxiv.org/abs/2611.39740) | project | [Bi8bo001/SpatialProbe](https://github.com/Bi8bo001/SpatialProbe) |
| 2026-11-26 | [RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation](https://arxiv.org/abs/2611.35950) | project | [YilinJ10/RevolveVLN](https://github.com/YilinJ10/RevolveVLN) |
| 2026-11-24 | [PAVE: Preference-Aligned Visual Egocentric Learning for the Blind and Low-Vision Users](https://arxiv.org/abs/2611.32996) | project | [shawnliang420/PAVE](https://github.com/shawnliang420/PAVE) |
| 2026-11-19 | [EgoWitness: Benchmarking Instance-Level Spatial Memory and Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2611.25849) | project | [egowitness/EgoWitness](https://github.com/egowitness/EgoWitness) |
| 2026-11-01 | [Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models](https://arxiv.org/abs/2611.02026) | project | [Hyperwjf/ReconSpatial](https://github.com/Hyperwjf/ReconSpatial) |
| 2026-10-31 | [QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding](https://arxiv.org/abs/2611.01084) | project | [jwliao1209/QVR3D](https://github.com/jwliao1209/QVR3D) |
| 2026-10-26 | [TP-JSCC: Efficient Token Pruning and Joint Source-Channel Coding for LVLMs-based 3D-VQA in Cloud-Edge Collaboration](https://arxiv.org/abs/2610.35489) | project | [yuanhui0325/TP-JSCC](https://github.com/yuanhui0325/TP-JSCC) |
| 2026-10-23 | [Beyond Pattern Matching in 3D MLLMs: Part-Level Functional Reasoning for Generalizable Recognition](https://arxiv.org/abs/2610.32262) | project | [this233/pfir-3d](https://github.com/this233/pfir-3d) |
| 2026-10-12 | [Geospatial Vector Geometry as a Native Spatial Modality for Vision-Language Models](https://arxiv.org/abs/2610.16769) | project | [TXFR/GeoVector-VLM](https://github.com/TXFR/GeoVector-VLM) |
| 2026-10-02 | [From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.04139) | project | [Brack-Wang/spatialmind](https://github.com/Brack-Wang/spatialmind) |
| 2026-09-29 | [Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering](https://arxiv.org/abs/2609.38177) | project | [cvlab-kaist/Imagine3D-LLM](https://github.com/cvlab-kaist/Imagine3D-LLM) |
| 2026-09-27 | [SpatialSpeak: QA-Native Reconstruction with Local and Global Context for Spatial Chain-of-Thought Reasoning](https://arxiv.org/abs/2609.33616) | project | [yangcaoai/SpatialSpeak-VLM](https://github.com/yangcaoai/SpatialSpeak-VLM) |
| 2026-09-26 | [EyeVQA: Benchmarking Ophthalmic Vision-Language Models from Recognition to Spatial Grounding](https://arxiv.org/abs/2609.32352) | data | [PKUTHM/EyeVQA](https://github.com/PKUTHM/EyeVQA) |
| 2026-09-21 | [ReSTI: A Source-Grounded Audit and Repair of STI-Bench](https://arxiv.org/abs/2609.24727) | data | [pengzhansun/ReSTI](https://github.com/pengzhansun/ReSTI) |
| 2026-09-08 | [CoVeR: Coverage-Based Token Pruning for Multi-View 3D Reasoning in VLMs](https://arxiv.org/abs/2609.08345) | project | [humansensinglab/CoVeR](https://github.com/humansensinglab/CoVeR) |
| 2026-08-18 | [Memory Tree Guided Key Frame Querying for Efficient 3D Question Answering](https://arxiv.org/abs/2608.18009) | project | [hsiangwei0903/MemTree3D](https://github.com/hsiangwei0903/MemTree3D) |
| 2026-08-08 | [Advantage-Guided Gate: Reshaping Open-Ended Reasoning for Vision-Based Spatial Intelligence](https://arxiv.org/abs/2608.07987) | project | [LingLin-ll/Advantage-Guided-Gate](https://github.com/LingLin-ll/Advantage-Guided-Gate) |
| 2026-08-05 | [SmartMage: Dynamic Modality Orchestration for 3D Scene Understanding](https://arxiv.org/abs/2608.05137) | project | [YueCheong/SmartMage](https://github.com/YueCheong/SmartMage) |
| 2026-07-07 | [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420) | project | [MM-MVR/HoloCount](https://github.com/MM-MVR/HoloCount) |
| 2026-06-18 | [Scaling Diverse Language Generation for 3D Visual Grounding](https://arxiv.org/abs/2606.20946) | project | [3dlg-hcvc/vigil3dpp](https://github.com/3dlg-hcvc/vigil3dpp) |
| 2026-06-18 | [S-Agent: Spatial Tool-Use Elicits Reasoning for Spatial Intelligence](https://arxiv.org/abs/2606.20515) | project | [Ropedia/S-Agent](https://github.com/Ropedia/S-Agent) |
| 2026-06-15 | [Semantic Flip: Synthetic OOD Generation for Robust Refusal in Embodied Question Answering and Spatial Localization](https://arxiv.org/abs/2606.16898) | project | [ndb796/SemanticFlip](https://github.com/ndb796/SemanticFlip) |
| 2026-06-04 | [Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators](https://arxiv.org/abs/2606.06476) | project | [ZCMax/Thinking-With-Imagination](https://github.com/ZCMax/Thinking-With-Imagination) |
| 2026-05-28 | [Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning](https://arxiv.org/abs/2605.30231) | project | [danielchyeh/GASP](https://github.com/danielchyeh/GASP) |
| 2026-05-21 | [Learning Spatiotemporal Sensitivity in Video LLMs via Counterfactual Reinforcement Learning](https://arxiv.org/abs/2605.21988) | project | [ddz16/crpo.github.io](https://github.com/ddz16/crpo.github.io) |
| 2026-04-22 | [SurgCoT: Advancing Spatiotemporal Reasoning in Surgical Videos through a Chain-of-Thought Benchmark](https://arxiv.org/abs/2604.20319) | project | [CVI-SZU/SurgCoT](https://github.com/CVI-SZU/SurgCoT) |
| 2026-03-22 | [CVT-Bench: Probing Spatial-State Integrity through Counterfactual Viewpoint Transformations](https://arxiv.org/abs/2603.21114) | project | [shanmukha-here/CVT-Bench](https://github.com/shanmukha-here/CVT-Bench) |
| 2026-03-19 | [GSMem: 3D Gaussian Splatting as Persistent Spatial Memory for Zero-Shot Embodied Exploration and Reasoning](https://arxiv.org/abs/2603.19137) | project | [vulab-AI/GSMem](https://github.com/vulab-AI/GSMem) |
| 2026-03-03 | [ACE-Brain-0: Spatial Intelligence as a Shared Scaffold for Universal Embodiments](https://arxiv.org/abs/2603.03198) | project | [DAXIAORobotics/ACE-Brain-0](https://github.com/DAXIAORobotics/ACE-Brain-0) |
| 2026-02-12 | [Do MLLMs Really Understand Space? A Mathematical Reasoning Evaluation](https://arxiv.org/abs/2602.11635) | project | [shuolucs/MathSpatial](https://github.com/shuolucs/MathSpatial) |
| 2026-02-03 | [SpatiaLab: Can Vision-Language Models Perform Spatial Reasoning in the Wild?](https://arxiv.org/abs/2602.03916) | project | [SpatiaLab-Reasoning/SpatiaLab](https://github.com/SpatiaLab-Reasoning/SpatiaLab) |
| 2025-10-29 | [Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks](https://arxiv.org/abs/2510.25760) | project | [zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning](https://github.com/zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning) |
| 2025-10-16 | [SUM-AgriVLN: Spatial Understanding Memory for Agricultural Vision-and-Language Navigation](https://arxiv.org/abs/2510.14357) | project | [AlexTraveling/SUM-AgriVLN](https://github.com/AlexTraveling/SUM-AgriVLN) |
| 2025-07-28 | [Reconstructing 4D Spatial Intelligence: A Survey](https://arxiv.org/abs/2507.21045) | project | [yukangcao/Awesome-4D-Spatial-Intelligence](https://github.com/yukangcao/Awesome-4D-Spatial-Intelligence) |
| 2025-07-22 | [Spatial 3D-LLM: Exploring Spatial Awareness in 3D Vision-Language Models](https://arxiv.org/abs/2507.16524) | project | [bjshuyuan/Spatial-3D-LLM](https://github.com/bjshuyuan/Spatial-3D-LLM) |
| 2025-07-21 | [BenchDepth: Are We on the Right Way to Evaluate Depth Foundation Models?](https://arxiv.org/abs/2507.15321) | project | [zhyever/BenchDepth](https://github.com/zhyever/BenchDepth) |
| 2025-07-07 | [Learn 3D VQA Better with Active Selection and Reannotation](https://arxiv.org/abs/2507.04630) | project | [fz-zsl/AQuA](https://github.com/fz-zsl/AQuA) |
| 2025-05-22 | [Bridging the Dynamic Perception Gap: Training-Free Draft Chain-of-Thought for Dynamic Multimodal Spatial Reasoning](https://arxiv.org/abs/2505.16579) | data | [Cratileo/D2R](https://github.com/Cratileo/D2R) |
| 2025-05-21 | [STAR-R1: Spatial TrAnsformation Reasoning by Reinforcing Multimodal LLMs](https://arxiv.org/abs/2505.15804) | project | [zongzhao23/STAR-R1](https://github.com/zongzhao23/STAR-R1) |
| 2025-05-01 | [SpatialLLM: A Compound 3D-Informed Design towards Spatially-Intelligent Large Multimodal Models](https://arxiv.org/abs/2505.00788) | project | [3d-spatial-reasoning/spatial-llm](https://github.com/3d-spatial-reasoning/spatial-llm) |
| 2025-04-11 | [DSM: Constructing a Diverse Semantic Map for 3D Visual Grounding](https://arxiv.org/abs/2504.08307) | project | [binicey/DSM](https://github.com/binicey/DSM) |
| 2025-01-28 | [3D-MoE: Towards Spatial Intelligence with Mixture-of-Experts for 3D Reasoning and Action Generation](https://arxiv.org/abs/2501.16698) | project | [yueen-ma/3D-MoE](https://github.com/yueen-ma/3D-MoE) |
| 2024-12-24 | [Expand VSR Benchmark for VLLM to Expertize in Spatial Rules](https://arxiv.org/abs/2412.18224) | data | [peijin360/vsre](https://github.com/peijin360/vsre) |
| 2024-11-09 | [An Empirical Analysis on Spatial Reasoning Capabilities of Large Multimodal Models](https://arxiv.org/abs/2411.06048) | data | [FatemehShiri/Spatial-MM](https://github.com/FatemehShiri/Spatial-MM) |
| 2024-10-26 | [EfficientEQA: An Efficient Approach to Open-Vocabulary Embodied Question Answering](https://arxiv.org/abs/2410.20263) | project | [chengkaiAcademyCity/EfficientEQA](https://github.com/chengkaiAcademyCity/EfficientEQA) |
| 2024-09-25 | [Can Vision Language Models Learn from Visual Demonstrations of Ambiguous Spatial Reasoning?](https://arxiv.org/abs/2409.17080) | project | [groundlight/vlm-visual-demonstrations](https://github.com/groundlight/vlm-visual-demonstrations) |
| 2024-08-30 | [MAPWise: Evaluating Vision-Language Models for Advanced Map Queries](https://arxiv.org/abs/2409.00255) | data | [map-wise/mapwise-dataset](https://github.com/map-wise/mapwise-dataset) |

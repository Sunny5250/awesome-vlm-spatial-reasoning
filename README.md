# Awesome VLM Spatial Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

<a id="index"></a>

**English** · [简体中文](README.zh-CN.md)

**[2026](#2026)**　[Benchmarks](#benchmarks-2026)　·　[Methods](#methods-2026)<br>
**[2025](#2025)**　[Benchmarks](#benchmarks-2025)　·　[Methods](#methods-2025)<br>
**[2024](#2024)**　[Benchmarks](#benchmarks-2024)　·　[Methods](#methods-2024)

<details>
<summary><strong>Browse by research area</strong></summary>

| Research Area | Benchmarks | Methods |
|---|---|---|
| `01` General Spatial Reasoning | [2026](#benchmarks-2026-ability) · [2025](#benchmarks-2025-ability) | — |
| `02` Spatial Relations & Grounding | [2026](#benchmarks-2026-grounding) · [2025](#benchmarks-2025-grounding) · [2024](#benchmarks-2024-grounding) | [2026](#methods-2026-grounding) · [2025](#methods-2025-grounding) · [2024](#methods-2024-grounding) |
| `03` Metric Reasoning & 3D Geometry | [2026](#benchmarks-2026-geometry) · [2025](#benchmarks-2025-geometry) · [2024](#benchmarks-2024-geometry) | [2026](#methods-2026-geometry) · [2025](#methods-2025-geometry) · [2024](#methods-2024-geometry) |
| `04` Perspective Taking & Multi-View Reasoning | [2026](#benchmarks-2026-views) · [2025](#benchmarks-2025-views) · [2024](#benchmarks-2024-views) | [2026](#methods-2026-views) · [2025](#methods-2025-views) · [2024](#methods-2024-views) |
| `05` Cognitive Maps & Scene Layouts | [2026](#benchmarks-2026-maps) · [2025](#benchmarks-2025-maps) | [2026](#methods-2026-maps) · [2025](#methods-2025-maps) |
| `06` Spatial Memory & Streaming Video | [2026](#benchmarks-2026-memory) · [2025](#benchmarks-2025-memory) | [2026](#methods-2026-memory) · [2025](#methods-2025-memory) |
| `07` Motion & Spatiotemporal Reasoning | [2026](#benchmarks-2026-video) · [2025](#benchmarks-2025-video) | [2026](#methods-2026-video) · [2025](#methods-2025-video) |
| `08` Navigation & Driving | [2026](#benchmarks-2026-navigation) · [2025](#benchmarks-2025-navigation) · [2024](#benchmarks-2024-navigation) | [2026](#methods-2026-navigation) · [2025](#methods-2025-navigation) · [2024](#methods-2024-navigation) |
| `09` Manipulation & Physical Interaction | [2026](#benchmarks-2026-robotics) · [2025](#benchmarks-2025-robotics) | [2026](#methods-2026-robotics) · [2025](#methods-2025-robotics) · [2024](#methods-2024-robotics) |
| `10` Diagrams, Puzzles & Mental Rotation | [2026](#benchmarks-2026-diagrams) · [2025](#benchmarks-2025-diagrams) · [2024](#benchmarks-2024-diagrams) | [2026](#methods-2026-diagrams) · [2025](#methods-2025-diagrams) · [2024](#methods-2024-diagrams) |
| `11` Maps & Geospatial Reasoning | [2026](#benchmarks-2026-cartography) · [2025](#benchmarks-2025-cartography) · [2024](#benchmarks-2024-cartography) | [2026](#methods-2026-cartography) · [2025](#methods-2025-cartography) · [2024](#methods-2024-cartography) |
| `12` Bias & Robustness | [2026](#benchmarks-2026-diagnostics) · [2025](#benchmarks-2025-diagnostics) | — |
| `13` Prompting, Programs & Tool Use | — | [2026](#methods-2026-tools) · [2025](#methods-2025-tools) · [2024](#methods-2024-tools) |
| `14` Training Data & Supervision | — | [2026](#methods-2026-learning) · [2025](#methods-2025-learning) · [2024](#methods-2024-learning) |
| `15` Reinforcement Learning & Preference Optimization | — | [2026](#methods-2026-reward) · [2025](#methods-2025-reward) |
| `16` Knowledge Distillation | — | [2026](#methods-2026-distillation) · [2025](#methods-2025-distillation) |
| `17` Frame Selection & Token Compression | — | [2026](#methods-2026-compression) |

</details>

## 2026

<a id="benchmarks-2026"></a>

### <img src="assets/benchmarks.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Benchmarks

<a id="benchmarks-2026-ability"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`01` &nbsp;General Spatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| FrontierSpatial | [FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models](https://arxiv.org/abs/2612.33522) | arXiv 2026 | — |
| ChainSpace-Bench | [ChainSpace: A Chained-Reasoning Paradigm for Spatial Intelligence](https://arxiv.org/abs/2608.15788) | [NeurIPS 2026](https://openreview.net/forum?id=kcBg1aX6Gx) | — |
| SpatialCLI-Bench | [SpatialCLI: Learning to Reason With Spatial Tools, Then Without Them](https://arxiv.org/abs/2607.27703) | arXiv 2026 | — |
|  | [ReScene: Structured Indoor Scene Reconstruction from Multi-View Captures](https://arxiv.org/abs/2606.28060) | arXiv 2026 | — |
| SpatiaLab | [SpatiaLab: Can Vision-Language Models Perform Spatial Reasoning in the Wild?](https://arxiv.org/abs/2602.03916) | [ICLR 2026](https://openreview.net/forum?id=fWWUPOb0CT) | — |
| OpenBench | [From Indoor to Open World: Revealing the Spatial Reasoning Gap in MLLMs](https://arxiv.org/abs/2512.19683) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_From_Indoor_to_Open_World_Revealing_the_Spatial_Reasoning_Gap_CVPR_2026_paper.html) | — |
| DevCV Toolbox | [BabyVLM-V2: Toward Developmentally Grounded Pretraining and Benchmarking of Vision Foundation Models](https://arxiv.org/abs/2512.10932) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_BabyVLM-V2_Toward_Developmentally_Grounded_Pretraining_and_Benchmarking_of_Vision_Foundation_CVPR_2026_paper.html) | — |
| InfiniBench | [InfiniBench: Infinite Benchmarking for Visual Spatial Reasoning with Customizable Scene Complexity](https://arxiv.org/abs/2511.18200) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InfiniBench_Infinite_Benchmarking_for_Visual_Spatial_Reasoning_with_Customizable_Scene_CVPR_2026_paper.html) | — |
| Spatial-DISE | [Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.13394) | [ICLR 2026](https://openreview.net/forum?id=bMINsPQpME) | [GitHub](https://github.com/shinmohuang/SpatialDise) |
| Inf-Bench | [Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models](https://arxiv.org/abs/2507.02978) | [ACL 2026](https://aclanthology.org/2026.acl-long.1119/) | — |
| InternSpatial-Bench | [InternSpatial: A Comprehensive Dataset for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2506.18385) | [ICLR 2026](https://openreview.net/forum?id=L6bEitSMeu) | — |
| STARE | [Unfolding Spatial Cognition: Evaluating Multimodal Models on Visual Simulations](https://arxiv.org/abs/2506.04633) | [ICLR 2026](https://openreview.net/forum?id=fbGmSV6tUw) | [GitHub](https://github.com/STARE-bench/STARE) |
| OmniSpatial | [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) | [ICLR 2026](https://openreview.net/forum?id=6nZKT2rL0H) | [GitHub](https://github.com/qizekun/OmniSpatial) |
| SpatialScore | [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SpatialScore_Towards_Comprehensive_Evaluation_for_Spatial_Intelligence_CVPR_2026_paper.html) | [GitHub](https://github.com/haoningwu3639/SpatialScore) |

<a id="benchmarks-2026-grounding"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
| LR-Bench | [LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding](https://arxiv.org/abs/2612.30357) | arXiv 2026 | — |
| PersianClevr | [From Scenes to Semantics: PersianClevr for Bilingual 3D Visual Reasoning](https://arxiv.org/abs/2612.19511) | arXiv 2026 | — |
| WorldGround3D-Bench | [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) | arXiv 2026 | [GitHub](https://github.com/PolyU-VCLab/WorldGround3D) |
| OccReason-KITTI-Clean | [OccReason-KITTI: A Benchmark for 3D Occlusion Reasoning](https://arxiv.org/abs/2612.05038) | arXiv 2026 | — |
| CoSpatial-Bench | [Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding](https://arxiv.org/abs/2612.02015) | arXiv 2026 | — |
| MammoGPS | [MammoGPS: A Benchmark for Visual Grounding, Perception, and Spatial Reasoning in Mammography](https://openreview.net/forum?id=rur6yVHoR5) | NeurIPS 2026 | — |
| CST-Bench | [CST-Bench: Benchmarking Counterfactual Spatial Transition Reasoning with Causal Transition On-Policy Self-Distillation](https://arxiv.org/abs/2611.07541) | arXiv 2026 | — |
| USI-Bench | [USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling](https://arxiv.org/abs/2611.06040) | arXiv 2026 | — |
| Bio-VQA | [How Finely Can Vision-Language Models See Biology? Bio-VQA: A Benchmark for Taxonomic, Morphological, Spatial and Individual Reasoning](https://arxiv.org/abs/2611.05559) | arXiv 2026 | — |
| HLR-AVSceneQA | [Hear, Localize, and Reason: Spatially Aware Scene Understanding for Audio-Visual LLMs](https://arxiv.org/abs/2610.21588) | [NeurIPS 2026](https://openreview.net/forum?id=AK3Ucj8EpF) | — |
| OccludeBench | [OccludeBench: Can VLMs Find What's Missing?](https://arxiv.org/abs/2610.13790) | arXiv 2026 | [GitHub](https://github.com/addisonwu05/OccludeBench) |
| SpatialLiDAR-QA | [Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding](https://arxiv.org/abs/2609.29835) | arXiv 2026 | — |
| UniSpatial-80K | [Object-Uni: A Unified Model for Object-Centric Spatial Understanding and Controllable Generation](https://arxiv.org/abs/2608.22757) | [NeurIPS 2026](https://openreview.net/forum?id=GDwGbEZvpN) | — |
|  | [Evaluation of Multilingual Ability to Use Spatial Deictic Expressions in Vision-Language Models](https://arxiv.org/abs/2607.07251) | [ACL SRW 2026](https://aclanthology.org/2026.acl-srw.106/) | — |
| HoloCount | [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420) | arXiv 2026 | — |
| Ground3D-ScanNet / Ground3D-ScanNet++ | [Ground3D-LMM: Fine-Grained 3D Point Grounding and Spatial Reasoning with LMM](https://arxiv.org/abs/2607.05493) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5032.pdf) | — |
| SpatialBabel | [3D Primitives are a Spatial Language for VLMs](https://arxiv.org/abs/2605.12586) | arXiv 2026 | — |
| SFI-Bench | [From Where Things Are to What They Are For: Benchmarking Spatial-Functional Intelligence in Multimodal LLMs](https://arxiv.org/abs/2605.02130) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_From_Where_Things_Are_to_What_They_Are_For_Benchmarking_CVPR_2026_paper.html) | — |
| TerraScope-Bench | [TerraScope: Pixel-Grounded Visual Reasoning for Earth Observation](https://arxiv.org/abs/2603.19039) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shu_TerraScope_Pixel-Grounded_Visual_Reasoning_for_Earth_Observation_CVPR_2026_paper.html) | — |
| MultihopSpatial | [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12101.pdf) | [GitHub](https://github.com/youngwanLEE/multihopspatial) |
| SpatialPoint-Bench | [SpatialPoint: Spatial-aware Point Prediction for Embodied Localization](https://arxiv.org/abs/2603.26690) | arXiv 2026 | — |
| Real-3DQA | [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) | [ICLR 2026](https://openreview.net/forum?id=3vlMiJwo8b) | [GitHub](https://github.com/xianzhengma/Real-3DQA) |
| SpatiaLQA | [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_SpatiaLQA_A_Benchmark_for_Evaluating_Spatial_Logical_Reasoning_in_Vision-Language_CVPR_2026_paper.html) | [GitHub](https://github.com/xieyc99/SpatiaLQA) |
| CausalSpatial | [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) | [NeurIPS 2026](https://openreview.net/forum?id=xHoB89Oc4p) | [GitHub](https://github.com/CausalSpatial/CausalSpatial) |
| GroundingME | [GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation](https://arxiv.org/abs/2512.17495) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_GroundingME_Exposing_the_Visual_Grounding_Gap_in_MLLMs_through_Multi-Dimensional_CVPR_2026_paper.html) | — |
| SpaCE-10 | [SpaCE-10: A Comprehensive Benchmark for Multimodal Large Language Models in Compositional Spatial Intelligence](https://arxiv.org/abs/2506.07966) | [ICLR 2026](https://openreview.net/forum?id=Df7UjwEgIx) | — |

<a id="benchmarks-2026-geometry"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| Spatial Coding First Exam | [Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space](https://arxiv.org/abs/2612.39846) | arXiv 2026 | — |
| Caliper-3D | [Measure, Don't Memorize: Scale-Equivariant Metric Grounding for 3D Large Language Models](https://arxiv.org/abs/2612.26381) | arXiv 2026 | — |
| BEEP-Bench | [Follow the BEEP: Belief over Entities for Embodied Spatial Perception](https://arxiv.org/abs/2612.14252) | arXiv 2026 | — |
| SpaBench | [Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry](https://arxiv.org/abs/2612.09691) | [NeurIPS 2026](https://openreview.net/forum?id=7OtFTKPxC5) | — |
| Clinical3D-Bench | [Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments](https://arxiv.org/abs/2611.32094) | arXiv 2026 | — |
| SpatialCast | [SpatialCast: Reading the 3D World via Cast Shadows](https://arxiv.org/abs/2611.22657) | arXiv 2026 | — |
| MIRA-Bench | [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/abs/2610.41651) | [NeurIPS 2026](https://openreview.net/forum?id=SD4Gs6UDWS) | [GitHub](https://github.com/EvaYin-cloud/MIRA-Bench) |
| 3DCueBench | [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) | arXiv 2026 | [GitHub](https://github.com/hku-sail/GeoUG) |
| RoTA-Bench | [RoTA-Bench: Evaluating 3D Spatial Reasoning through Interactive Projection Alignment](https://arxiv.org/abs/2610.17665) | arXiv 2026 | — |
| Depth-VQA | [DepthEvidence: Unifying Metric Depth Prediction and Geometric Reasoning in Multimodal Language Models](https://arxiv.org/abs/2609.31103) | arXiv 2026 | — |
| Metric-Bench | [Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes](https://arxiv.org/abs/2609.25841) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5753.pdf) | — |
| SceneBench | [SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes](https://arxiv.org/abs/2609.16233) | arXiv 2026 | — |
| StateSight | [StateSight: Benchmarking Latent Spatial-State Reconstruction in Vision-Language Models](https://arxiv.org/abs/2608.20414) | arXiv 2026 | — |
| SpatialQuery-1M | [SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2608.01709) | arXiv 2026 | — |
| Embodied3DBench | [Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models](https://arxiv.org/abs/2605.29074) | [ACM MM 2026](https://doi.org/10.1145/3767308.3836261) | — |
| SpaceNum | [SPACENUM: Revisiting Spatial Numerical Understanding in VLMs](https://arxiv.org/abs/2605.23898) | arXiv 2026 | — |
| DepthVLM-Bench | [DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs](https://arxiv.org/abs/2605.15876) | arXiv 2026 | — |
| Compose3D | [Flame3D: Zero-shot Compositional Reasoning of 3D Scenes with Agentic Language Models](https://arxiv.org/abs/2605.09218) | arXiv 2026 | — |
| CT-SpatialVQA | [Lost in Volume: The CT-SpatialVQA Benchmark for Evaluating Semantic-Spatial Understanding of 3D Medical Vision-Language Models](https://arxiv.org/abs/2605.08787) | arXiv 2026 | — |
| SGMRI-VQA | [Beyond a Single Frame: Multi-Frame Spatially Grounded Reasoning Across Volumetric MRI](https://arxiv.org/abs/2604.15808) | arXiv 2026 | — |
| Depth Template Benchmark | [DeepSight: Bridging Depth Maps and Language with a Depth-Driven Multimodal Model](https://arxiv.org/abs/2603.06090) | arXiv 2026 | — |
| Point-Reason-Instruct | [PointCoT: A Multi-modal Benchmark for Explicit 3D Geometric Reasoning](https://arxiv.org/abs/2602.23945) | arXiv 2026 | — |
| SSI-Bench | [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) | [ICML 2026](https://openreview.net/forum?id=1YJiPH8UFQ) | [GitHub](https://github.com/PIER-Lab/SSI-Bench) |
| SQuID | [SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery](https://arxiv.org/abs/2601.13401) | arXiv 2026 | — |
| MiSI-Bench | [From Macro to Micro: Benchmarking Microscopic Spatial Intelligence on Molecules via Vision-Language Models](https://arxiv.org/abs/2512.10867) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9414.pdf) | — |
| Geo3DVQA | [Geo3DVQA: Evaluating Vision-Language Models for 3D Geospatial Reasoning from Aerial Imagery](https://arxiv.org/abs/2512.07276) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/244) | [GitHub](https://github.com/mm1129/Geo3DVQA) |
| SpaceVista-Bench | [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) | [ICML 2026](https://openreview.net/forum?id=4i4K7wVYUW) | [GitHub](https://github.com/PeiwenSun2000/SpaceVista) |
| GIQ | [GIQ: Benchmarking 3D Geometric Reasoning of Vision Foundation Models with Simulated and Real Polyhedra](https://arxiv.org/abs/2506.08194) | [ICLR 2026](https://openreview.net/forum?id=Uf8X57bQIr) | — |
| VSTI-Bench | [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_VLM-3R_Vision-Language_Models_Augmented_with_Instruction-Aligned_3D_Reconstruction_CVPR_2026_paper.html) | [GitHub](https://github.com/VITA-Group/VLM-3R) |

<a id="benchmarks-2026-views"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| SpecuSpace | [SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections](https://arxiv.org/abs/2612.33040) | arXiv 2026 | — |
| 3DCoordBench | [Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action](https://arxiv.org/abs/2612.24106) | arXiv 2026 | — |
| ORBIT-3D | [Do VLMs See Space Beyond Their Own Viewpoint?](https://arxiv.org/abs/2612.16701) | arXiv 2026 | — |
| RefS-Bench | [HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2612.13006) | arXiv 2026 | — |
| Retrace | [Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs](https://arxiv.org/abs/2611.40471) | arXiv 2026 | — |
| SpatialToM | [SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence](https://arxiv.org/abs/2611.36849) | arXiv 2026 | — |
|  | [Bridging Blind Spots With Words: Decentralized Multi-View Spatial Reasoning via Language-Constrained Communication](https://arxiv.org/abs/2611.29112) | arXiv 2026 | — |
| Stereo3D-Bench | [StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning](https://arxiv.org/abs/2611.27915) | arXiv 2026 | — |
| SATE-Bench | [Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?](https://arxiv.org/abs/2610.34149) | arXiv 2026 | [GitHub](https://github.com/gtc-gh/SATE-Bench) |
| Frame Evidence | [Frame Evidence:A Benchmark for Reference Frames and Visual Evidence in Multi-Image Spatial Reasoning](https://arxiv.org/abs/2610.19564) | arXiv 2026 | — |
| SSoN | [Same Space or Not: Benchmarking Spatial Intelligence Through Cross-View Contradictions](https://arxiv.org/abs/2610.23959) | arXiv 2026 | — |
| OR-Bench | [Rotated, but How Far? Diagnosing and Improving Object-Rotation Reasoning in VLMs](https://arxiv.org/abs/2610.05715) | arXiv 2026 | — |
| ReferOri | [Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models](https://arxiv.org/abs/2609.33109) | arXiv 2026 | — |
| SPACE | [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835525) | [GitHub](https://github.com/JHang2020/SPACE-Eval) |
| POVBench | [Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.06880) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.2083/) | [GitHub](https://github.com/mimo-owl/povbench-eval) |
| WalkerBench | [Stand Up and Move: Benchmarking Interactive Spatial Intelligence in WalkerBench](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11135.pdf) | ECCV 2026 | — |
| SEERBench | [SEERBench: A Spatial Ego-Exo Reasoning Benchmark for MLLMs with a Simple Yet Effective Baseline](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8883.pdf) | ECCV 2026 | — |
| CrossProjection | [CrossProjection: Benchmarking Spatial Grounding across Projection and Section Views](https://arxiv.org/abs/2608.00473) | arXiv 2026 | — |
| MultiView-Bench | [MultiView-Bench: A Diagnostic Benchmark for World-Centric Multi-View Integration in VLMs](https://arxiv.org/abs/2607.08970) | arXiv 2026 | — |
| R3D-Bench | [R3D: Quantitative 3D Spatial Reasoning for Egocentric Wearables](https://arxiv.org/abs/2607.02921) | arXiv 2026 | — |
| MindEdit-Bench | [MindEdit-Bench: Benchmarking Object-Level Counterfactual Spatial Reasoning in VLMs from In-the-Wild Photos](https://arxiv.org/abs/2607.00491) | arXiv 2026 | — |
| 3D FORCE | [SATURN: Symbolic Spatial Reasoning for Multi-Perspective Grounding](https://arxiv.org/abs/2606.22694) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2475/) | — |
| PET / PT / MVC | [Imaginative Perception Tokens Enhance Spatial Reasoning in Multimodal Language Models](https://arxiv.org/abs/2606.03988) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1776.pdf) | — |
| ReasonMatch-Bench | [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_Eliciting_Complex_Spatial_Reasoning_in_MLLMs_through_Wide-Baseline_Matching_CVPR_2026_paper.html) | [GitHub](https://github.com/aim-uofa/ReasonMatch) |
| TVRBench | [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) | arXiv 2026 | [GitHub](https://github.com/aim-uofa/TVRBench) |
| EgoProx | [EgoProx: Evaluating MLLMs on Egocentric 3D Proximity Reasoning Across a Cognitive Hierarchy](https://arxiv.org/abs/2605.24456) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_EgoProx_Evaluating_MLLMs_on_Egocentric_3D_Proximity_Reasoning_Across_a_CVPR_2026_paper.html) | — |
| CrossViewBench | [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) | arXiv 2026 | [GitHub](https://github.com/Thinkirin/Crossview-Suite) |
| PanoSpace-Bench | [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) | [NeurIPS 2026](https://openreview.net/forum?id=hgAZq94Mbr) | [GitHub](https://github.com/wcpcp/PanoWorld) |
| PCSR-Bench | [Beyond Localization: A Comprehensive Benchmark of Perspective-Conditioned Spatial Reasoning in MLLMs from Omnidirectional Images](https://arxiv.org/abs/2605.12413) | [ACM MM 2026](https://doi.org/10.1145/3767308.3836277) | [GitHub](https://github.com/Caleb-ychen/PCSR-Benchmark) |
| EgoPoint-Bench | [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.838/) | [GitHub](https://github.com/GUYYYUG/EgoPoint) |
| GSI-Bench | [Exploring Spatial Intelligence from a Generative Perspective](https://arxiv.org/abs/2604.20570) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_Exploring_Spatial_Intelligence_from_a_Generative_Perspective_CVPR_2026_paper.html) | [GitHub](https://github.com/aim-uofa/GSI-Bench) |
| ViewBench | [Token Warping Helps MLLMs Look from Nearby Viewpoints](https://arxiv.org/abs/2604.02870) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Token_Warping_Helps_MLLMs_Look_from_Nearby_Viewpoints_CVPR_2026_paper.html) | — |
| LinkS²Bench | [Are VLMs Lost Between Sky and Space? LinkS$^2$Bench for UAV-Satellite Dynamic Cross-View Spatial Intelligence](https://arxiv.org/abs/2604.02020) | arXiv 2026 | — |
| COSMIC | [Communicating about Space: Language-Mediated Spatial Integration Across Partial Views](https://arxiv.org/abs/2603.27183) | arXiv 2026 | [GitHub](https://github.com/ankursikarwar/Cosmic) |
| E2W | [Ego to World: Collaborative Spatial Reasoning in Embodied Systems via Reinforcement Learning](https://arxiv.org/abs/2603.14811) | arXiv 2026 | — |
| PanoEnv | [PanoEnv: Exploring 3D Spatial Intelligence in Panoramic Environments with Reinforcement Learning](https://arxiv.org/abs/2602.21992) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_PanoEnv_Exploring_3D_Spatial_Intelligence_in_Panoramic_Environments_with_Reinforcement_CVPR_2026_paper.html) | — |
| VRRPI-Bench | [Lost in Space? Vision-Language Models Struggle with Relative Camera Pose Estimation](https://arxiv.org/abs/2601.22228) | arXiv 2026 | — |
| CityCube | [CityCube: Benchmarking Cross-view Spatial Reasoning on Vision-Language Models in Urban Environments](https://arxiv.org/abs/2601.14339) | [ACL 2026](https://aclanthology.org/2026.acl-long.416/) | — |
| ReMindView-Bench | [Reasoning Path and Latent State Analysis for Multi-view Visual Spatial Reasoning: A Cognitive Science Perspective](https://arxiv.org/abs/2512.02340) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6483.pdf) | [GitHub](https://github.com/pittisl/ReMindView-Bench) |
|  | [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) | [ICLR 2026](https://openreview.net/forum?id=5THcDkGGjt) | [GitHub](https://github.com/KangLiao929/Puffin) |
| SpinBench | [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) | [ICLR 2026](https://openreview.net/forum?id=r7rUDgGYC4) | [GitHub](https://github.com/ZhangYuyou-10/SpinBench) |
| Ego3D-Bench | [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) | [ICLR 2026](https://openreview.net/forum?id=fqehqG4WvL) | [GitHub](https://github.com/vbdi/Ego3D-Bench) |
| RotBench | [RotBench: Evaluating Multimodal Large Language Models on Identifying Image Rotation](https://arxiv.org/abs/2508.13968) | [EACL 2026](https://aclanthology.org/2026.eacl-long.259/) | [GitHub](https://github.com/tianyiniu/RotBench) |
| MMSI-Bench | [MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence](https://arxiv.org/abs/2505.23764) | [ICLR 2026](https://openreview.net/forum?id=gHRoX4vXm3) | [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Bench) |
| DORI | [Seeing Isn't Orienting: A Cognitively Informed Hierarchical Benchmark for Object Orientation in MLLMs](https://arxiv.org/abs/2505.21649) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11372.pdf) | — |
| ViewSpatial-Bench | [ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models](https://arxiv.org/abs/2505.21500) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/172.pdf) | [GitHub](https://github.com/ZJU-REAL/ViewSpatial-Bench) |
| MultiSPA | [Multi-SpatialMLLM: Multi-Frame Spatial Understanding with Multi-Modal Large Language Models](https://arxiv.org/abs/2505.17015) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_Multi-SpatialMLLM_Multi-Frame_Spatial_Understanding_with_Multi-Modal_Large_Language_Models_CVPR_2026_paper.html) | — |
| OSR-Bench | [Are Multimodal Large Language Models Ready for Omnidirectional Spatial Reasoning?](https://arxiv.org/abs/2505.11907) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41460) | — |
|  | [Beyond Recognition: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2505.03821) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40682) | — |
| All-Angles Bench | [Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs](https://arxiv.org/abs/2504.15280) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i14.38188) | [GitHub](https://github.com/Chenyu-Wang567/All-Angles-Bench) |

<a id="benchmarks-2026-maps"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`05` &nbsp;Cognitive Maps & Scene Layouts

| Name | Title | Venue | Code |
|---|---|---|---|
| EgoLayout-Bench | [EgoLayout: Towards a Structured Human-Understandable Scene Representation from Egocentric Views](https://arxiv.org/abs/2612.08858) | arXiv 2026 | — |
| MURIS-Bench | [MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning](https://arxiv.org/abs/2611.41423) | arXiv 2026 | — |
| ReconSpatial | [Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models](https://arxiv.org/abs/2611.02026) | arXiv 2026 | — |
| ImagiRep | [Representing the Unseen: Rethinking Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2610.37437) | arXiv 2026 | — |
| SpaThor | [AIVE: Active Imagined View Exploration for Visual Spatial Reasoning](https://aclanthology.org/2026.emnlp-main.967/) | EMNLP 2026 | — |
| KilometerVision | [KilometerVision: A New Frontier for Large-Scale Spatial Intelligence in VLMs](https://arxiv.org/abs/2609.39588) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/14470.pdf) | — |
| 4MT-VLM | [4MT-VLM: How Coarse Is a VLMs Cognitive Map?](https://arxiv.org/abs/2609.39238) | arXiv 2026 | — |
| CabinSI | [CabinSI: Omni-Cabin Spatial Reasoning through Explicit Visual Cognitive Maps](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/916.pdf) | ECCV 2026 | — |
| AlloEgo-View | [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) | arXiv 2026 | [GitHub](https://github.com/CKL9001/AlloEgo-VLM) |
| CAIRN-MR | [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) | [NeurIPS 2026](https://openreview.net/forum?id=Xcm4VFn0nR) | [GitHub](https://github.com/OceansDepp/CAIRN) |
| ArchSIBench | [ArchSIBench: Benchmarking the Architectural Spatial Intelligence of Vision-Language Models](https://arxiv.org/abs/2605.20837) | arXiv 2026 | — |
| Video2Mental | [Mind over Space: Can Multimodal Large Language Models Mentally Navigate?](https://arxiv.org/abs/2603.21577) | arXiv 2026 | — |
| MindCube | [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) | [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) | [GitHub](https://github.com/mll-lab-nu/MindCube) |

<a id="benchmarks-2026-memory"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`06` &nbsp;Spatial Memory & Streaming Video

| Name | Title | Venue | Code |
|---|---|---|---|
| MetricBench | [SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory](https://arxiv.org/abs/2611.25925) | arXiv 2026 | — |
| ProSpace-Bench | [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) | arXiv 2026 | [GitHub](https://github.com/shamanneo/prospace) |
| EgoWitness | [EgoWitness: Benchmarking Instance-Level Spatial Memory and Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2611.25849) | arXiv 2026 | — |
| ReSpaceBench | [Lost in the Hallway: Benchmarking Persistent Spatial Memory Across Revisits](https://arxiv.org/abs/2611.21485) | arXiv 2026 | — |
| MemAct-Bench | [MemAct: Recalling the Past and Acquiring the Future for Streaming Spatial Understanding](https://arxiv.org/abs/2610.17640) | arXiv 2026 | — |
| StreamVSTI-Bench / StreamVSI-Bench | [SpaTime: Streaming Vision-Language Models for Spatio-temporal Reasoning](https://arxiv.org/abs/2610.08713) | arXiv 2026 | — |
| Ego-SpaCR | [Have I Scene This Before? Spatially Grounded Conversational Memory for Complex Queries in Egocentric Assistants](https://arxiv.org/abs/2610.05526) | arXiv 2026 | — |
| EgoRecall | [EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations](https://arxiv.org/abs/2612.08017) | arXiv 2026 | [GitHub](https://github.com/3dlg-hcvc/EgoRecall) |
| StreamSpatialBench | [StreamSpatial: A Benchmark and Framework for Streaming 3D Visual-Spatial Reasoning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4616.pdf) | ECCV 2026 | — |
| EgoMonth | [EgoMonth: A Month-Level Egocentric Video Benchmark for Long-Term Spatiotemporal Memory](https://arxiv.org/abs/2608.13113) | arXiv 2026 | — |
| VSI-Super-Wild | [Towards Spatial Supersensing in the Wild](https://arxiv.org/abs/2607.13681) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3259.pdf) | — |
| UCS-Bench | [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) | [ICML 2026](https://openreview.net/forum?id=UfVYPA9VnD) | [GitHub](https://github.com/cocowy1/UCS-Bench) |
| Stream3D-Bench | [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1896.pdf) | [GitHub](https://github.com/hanxunyu/Stream3D-VLM) |
| LongSpace-Bench | [LongSpace: Exploring Long-Horizon Spatial Memory from Perception to Recall in Video](https://arxiv.org/abs/2606.05677) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.227/) | — |
| OVO-S-Bench | [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2374/) | [GitHub](https://github.com/InternLM/OVO-S-Bench) |
| EgoExoMem | [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) | arXiv 2026 | [GitHub](https://github.com/RuipingL/EgoExoMem) |
| SpaMEM | [SpaMEM: Benchmarking Dynamic Spatial Reasoning via Perception-Memory Integration in Embodied Environments](https://arxiv.org/abs/2604.22409) | arXiv 2026 | — |
| S3-Bench | [See, Remember, Explore: A Benchmark and Baselines for Streaming Spatial Reasoning](https://arxiv.org/abs/2603.23864) | arXiv 2026 | — |
| VSI-SUPER | [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) | [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) | [GitHub](https://github.com/cambrian-mllm/cambrian-s) |

<a id="benchmarks-2026-video"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`07` &nbsp;Motion & Spatiotemporal Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| CameraShortcut | [Turn or Move? Vision-Language Models Cannot Tell When the Camera Does Both](https://arxiv.org/abs/2612.29751) | arXiv 2026 | — |
| T4D-Bench | [T4D: Comprehending the Dynamic World with MLLMs](https://arxiv.org/abs/2612.07012) | arXiv 2026 | — |
| HiSpace | [Humans in Space: Benchmarking Dynamic Human-Grounded Spatial Reasoning](https://arxiv.org/abs/2612.00948) | arXiv 2026 | — |
| QK-Bench | [QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence](https://arxiv.org/abs/2611.33991) | arXiv 2026 | — |
| Pros4D-Bench | [Pros4D: Modeling Evolving 4D Worlds in Latent Space for Dynamic Spatial Reasoning](https://arxiv.org/abs/2611.19803) | arXiv 2026 | — |
| AtariBench | [AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay](https://arxiv.org/abs/2611.08755) | [NeurIPS 2026](https://openreview.net/forum?id=DxBsMki9Zo) | — |
| FlowBench | [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) | arXiv 2026 | [GitHub](https://github.com/liuyifan22/FlowBench) |
| Trace4D-Bench | [Trace4D: Grounded Spatiotemporal Reasoning via 4D State Sequences](https://arxiv.org/abs/2611.02759) | arXiv 2026 | — |
| SpaceCast-Bench | [SpaceCast-Bench: Evaluating Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12402) | arXiv 2026 | [GitHub](https://github.com/ZJU-REAL/SpaceCast-Bench) |
| KilometerVision | [Perception Test 2026: Challenge Summary and Extension to City-scale Audio-Visual Reasoning](https://arxiv.org/abs/2610.12081) | arXiv 2026 | — |
| SpatialMind-2K | [From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.04139) | arXiv 2026 | — |
| MentalGrid | [From Perception to Simulation: Unveiling and Empowering Mental Spatial Dynamics in MLLMs](https://arxiv.org/abs/2611.22541) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1497/) | — |
| Beyond3D | [Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos](https://arxiv.org/abs/2609.34630) | arXiv 2026 | — |
| SpatialLogic-Bench | [EgoTSR++: Egocentric Spatiotemporal Reasoning for Task Progress Understanding](https://arxiv.org/abs/2609.31751) | arXiv 2026 | — |
| Dyn-3D | [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) | arXiv 2026 | [GitHub](https://github.com/InkMindSpace/Dyn-3D) |
| Inter-3D VQA | [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1518/) | [GitHub](https://github.com/ASU-Suo-Lab/Inter-3D-VQA) |
| HSR-Bench | [StateTrace: An Object-Centric Framework for Hidden-State Spatiotemporal Reasoning in Long Videos](https://arxiv.org/abs/2608.18532) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835004) | — |
| GST-Bench | [GST-Bench: Can VLMs Develop Global Spatial Awareness from Video?](https://arxiv.org/abs/2608.05747) | arXiv 2026 | — |
| 4DP-QA-Bench | [4DP-QA: Scalable QA for 4D Perception in Vision Language Models](https://arxiv.org/abs/2606.11568) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cho_4DP-QA_Scalable_QA_for_4D_Perception_in_Vision_Language_Models_CVPR_2026_paper.html) | — |
| VGenST-Bench | [VGenST-Bench: A Benchmark for Spatio-Temporal Reasoning via Active Video Synthesis](https://arxiv.org/abs/2605.22570) | arXiv 2026 | [GitHub](https://github.com/zinosii/VGenST-Bench) |
| DyBench | [Learning Spatiotemporal Sensitivity in Video LLMs via Counterfactual Reinforcement Learning](https://arxiv.org/abs/2605.21988) | arXiv 2026 | — |
| SNS | [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) | arXiv 2026 | [GitHub](https://github.com/hsiangwei0903/CaMo) |
| ESR-Real | [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) | [NeurIPS 2026](https://openreview.net/forum?id=XyYCbuAP7m) | [GitHub](https://github.com/Ma-Potter/EventPrune) |
| ESI-Bench | [ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop](https://arxiv.org/abs/2605.18746) | arXiv 2026 | — |
| VSI-Bench-Extra | [ViSRA: A Video-based Spatial Reasoning Agent for Multi-modal Large Language Models](https://arxiv.org/abs/2605.10106) | arXiv 2026 | — |
| PinpointQA | [PinpointQA: A Benchmark for Small Object-Centric Spatial Understanding in Indoor Videos](https://arxiv.org/abs/2604.08991) | arXiv 2026 | [GitHub](https://github.com/rainchowz/PinpointQA) |
| CameraMotionVQA | [Geometry-Guided Camera Motion Understanding in VideoLLMs](https://arxiv.org/abs/2603.13119) | arXiv 2026 | — |
| VAEX-BENCH | [Reasoning over Video: Evaluating How MLLMs Extract, Integrate, and Reconstruct Spatiotemporal Evidence](https://arxiv.org/abs/2603.13091) | arXiv 2026 | — |
| CourtSI-Bench | [Stepping VLMs onto the Court: Benchmarking Spatial Intelligence in Sports](https://arxiv.org/abs/2603.09896) | arXiv 2026 | — |
| SCP-Bench | [SCP: Spatial Causal Prediction in Video](https://arxiv.org/abs/2603.03944) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41206) | — |
| EgoSound | [EgoSound: Benchmarking Sound Understanding in Egocentric Videos](https://arxiv.org/abs/2602.14122) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_EgoSound_Benchmarking_Sound_Understanding_in_Egocentric_Videos_CVPR_2026_paper.html) | [GitHub](https://github.com/groolegend/EgoSound) |
| Sanpo-D | [Spatial-Conditioned Reasoning in Long-Egocentric Videos](https://arxiv.org/abs/2601.18100) | arXiv 2026 | — |
|  | [Assessing Situational and Spatial Awareness of VLMs with Synthetically Generated Video](https://arxiv.org/abs/2601.15780) | arXiv 2026 | — |
| Video-MSR | [Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs](https://arxiv.org/abs/2601.09430) | arXiv 2026 | — |
| DSR-Bench | [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_Learning_to_Reason_in_4D_Dynamic_Spatial_Understanding_for_Vision_CVPR_2026_paper.html) | — |
| Ego-ST Bench | [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/792) | [GitHub](https://github.com/WPR001/Ego-ST) |

<a id="benchmarks-2026-navigation"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| BeyondSight | [Active Spatial Reasoning Beyond Local Perception](https://arxiv.org/abs/2612.38762) | arXiv 2026 | — |
| Lost on Campus | [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) | [NeurIPS 2026](https://openreview.net/forum?id=lU1kNLfVEL) | [GitHub](https://github.com/dyfcalid/Lost-on-Campus) |
| ROAM-Bench | [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143) | arXiv 2026 | [GitHub](https://github.com/rxjfighting/ROAM-Bench) |
| ActSpace-Bench | [Seeking in Space: Benchmarking Purposeful Active Exploration of Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2611.31215) | arXiv 2026 | — |
| SpatialScout-V2 | [SpatialScout-V2: Can VLM Agents Actively Explore Real-World 3D Scenes and Localize Objects?](https://arxiv.org/abs/2611.26177) | arXiv 2026 | — |
| SpatialScout | [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659) | arXiv 2026 | [GitHub](https://github.com/JesseZZZZZ/SpatialScout) |
| STRIDE | [STRIDE: Evaluating Spatiotemporal Reasoning in Driving Edge Cases](https://arxiv.org/abs/2610.22795) | arXiv 2026 | [GitHub](https://github.com/PlusLabNLP/STRIDE) |
| VCN-Bench | [VCN-Bench: A Video-Contextualized Navigation Benchmark for Spatial Reasoning over Prior Visual Experience](https://arxiv.org/abs/2609.34687) | arXiv 2026 | — |
| OmniEchoBench | [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) | arXiv 2026 | [GitHub](https://github.com/PKU-VaLuE-Lab/OmniEcho) |
| EgoPathBench | [EgoPathBench: Evaluating Zero-Shot Egocentric Waypoint Decision-Making in Vision-Language Models](https://arxiv.org/abs/2609.16610) | arXiv 2026 | — |
| UrbanGround | [UrbanGround: From Local Perception to Spatial Agency in a Real-Scale City](https://arxiv.org/abs/2608.27456) | arXiv 2026 | [GitHub](https://github.com/UrbanGround/UrbanGround) |
| MetaSpace | [MetaSpace: Metamorphic Testing for Spatial Cognition in Embodied Agents](https://arxiv.org/abs/2608.07533) | arXiv 2026 | — |
| SafeRelBench | [SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents](https://arxiv.org/abs/2607.14543) | arXiv 2026 | — |
| SIS-Bench | [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835635) | [GitHub](https://github.com/IntelliSensing/Self-in-Space) |
| ActiveFly-Bench | [ActiveFly-Bench: Aligning Embodied Question Answering with Vision-Language-Action for Aerial Embodied Perception](https://arxiv.org/abs/2607.10180) | arXiv 2026 | — |
| SatAgent-SR130K | [AeroVerse-SatAgent: UAV-Satellite Collaborative Spatial Reasoning Inspired by the Dual Visual Pathway Theory of Cognitive Neuroscience](https://arxiv.org/abs/2606.31467) | arXiv 2026 | — |
| SpatialUAV | [SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion](https://arxiv.org/abs/2606.27876) | arXiv 2026 | [GitHub](https://github.com/Hyu-Zhang/SpatialUAV) |
| SpatialWorld | [SpatialWorld: Benchmarking Interactive Spatial Reasoning of Multimodal Agents in Real-World Tasks](https://arxiv.org/abs/2606.09669) | arXiv 2026 | — |
| EQA-Decision | [Extending Embodied Question Answering from Perception to Decision](https://arxiv.org/abs/2605.25813) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Gong_Extending_Embodied_Question_Answering_from_Perception_to_Decision_CVPR_2026_paper.html) | — |
| UDVideoQA | [UDVideoQA: A Traffic Video Question Answering Dataset for Multi-Object Spatio-Temporal Reasoning in Urban Dynamics](https://arxiv.org/abs/2602.21137) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40695) | [GitHub](https://github.com/UDVideoQA/UDVideoQA-finetune) |
| CyclingVQA | [From Steering to Pedalling: Do Autonomous Driving VLMs Generalize to Cyclist-Assistive Spatial Perception and Planning?](https://arxiv.org/abs/2602.10771) | arXiv 2026 | — |
| UGBench | [UrbanGraphEmbeddings: Learning and Evaluating Spatially Grounded Multimodal Embeddings for Urban Science](https://arxiv.org/abs/2602.08342) | arXiv 2026 | — |
| AirSpatial | [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) | arXiv 2026 | [GitHub](https://github.com/VisionXLab/AirSpatialBot) |
| MonoSR | [MonoSR: Open-Vocabulary Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2511.19119) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5232.pdf) | — |
| RoadBench | [RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios](https://arxiv.org/abs/2511.18011) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10203.pdf) | [GitHub](https://github.com/tsinghua-fib-lab/RoadBench) |
| SpatialSky-Bench | [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html) | [GitHub](https://github.com/linglingxiansen/SpatialSKy) |
| STRIDE-QA | [STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes](https://arxiv.org/abs/2508.10427) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i7.37441) | [GitHub](https://github.com/turingmotors/STRIDE-QA-Dataset) |

<a id="benchmarks-2026-robotics"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`09` &nbsp;Manipulation & Physical Interaction

| Name | Title | Venue | Code |
|---|---|---|---|
| SimplerEnv-Spatial | [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) | arXiv 2026 | [GitHub](https://github.com/blinleaf/SpaVLA) |
| Robo3DSG | [Robo3DSG: Benchmarking Spatial Understanding in Vision-Language-Action Models](https://arxiv.org/abs/2612.09378) | arXiv 2026 | — |
| Robo3D-Bench | [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) | arXiv 2026 | [GitHub](https://github.com/MingchaoQi/Robo3D-VLM) |
| SofaSpace | [SofaSpace: A Benchmark for Executable Visual Spatial Reasoning in Continuous Motion and Environment Construction](https://arxiv.org/abs/2611.32285) | arXiv 2026 | — |
| VeriWorld | [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) | [NeurIPS 2026](https://openreview.net/forum?id=lLZbYegc4T) | [GitHub](https://github.com/VITA-Group/VeriWorld) |
| BEHAVIOR-Spatial | [BEHAVIOR-Spatial Benchmark: Evaluating Spatial Understanding for Robotics](https://arxiv.org/abs/2610.34051) | arXiv 2026 | — |
| VoxProg-Bench | [VoxProg: 3D Spatial Reasoning through Voxel Programming](https://arxiv.org/abs/2610.30127) | arXiv 2026 | — |
| LIBERO-Probing | [Relational Spatial Alignment for Vision-Language-Action Models](https://arxiv.org/abs/2610.24705) | arXiv 2026 | — |
| Spa-Bench | [Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models](https://arxiv.org/abs/2610.12696) | arXiv 2026 | — |
| VA-Bench | [VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control](https://arxiv.org/abs/2609.19554) | arXiv 2026 | — |
| Spatial Amsan | [Spatial Amsan: A Benchmark for Perception-Grounded Spatial Reasoning and Action Evaluation in Egocentric Manipulation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/967.pdf) | ECCV 2026 | — |
| OmniCAD | [OmniCAD: A Large-Scale Benchmark for 3D Spatial Reasoning in Robotics Assemblies](https://arxiv.org/abs/2608.22637) | arXiv 2026 | — |
| SpatialAct | [SpatialAct: Probing Spatial Reasoning-to-Action Capabilities of VLM Agents in 3D Scenes](https://arxiv.org/abs/2605.31148) | arXiv 2026 | [GitHub](https://github.com/tsinghua-fib-lab/SpatialAct) |
| CoopSR | [Seeing Together: Multi-Robot Cooperative Egocentric Spatial Reasoning with Multimodal Large Language Models](https://arxiv.org/abs/2605.18431) | [NeurIPS 2026](https://openreview.net/forum?id=9LAZdtxn3n) | — |
| EPIC-Bench | [EPIC-Bench: A Perception-Centric Benchmark for Fine-Grained Embodied Visual Grounding in Vision-Language Models](https://arxiv.org/abs/2605.17070) | arXiv 2026 | [GitHub](https://github.com/rxc205/EPIC-Bench-Eval) |
| AssemBench | [AssemLM: A Spatial Reasoning Multimodal Large Language Model for Robotic Assembly](https://arxiv.org/abs/2604.08983) | arXiv 2026 | — |
| HandVQA | [HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models](https://arxiv.org/abs/2603.26362) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sayem_HandVQA_Diagnosing_and_Improving_Fine-Grained_Spatial_Reasoning_about_Hands_in_CVPR_2026_paper.html) | [GitHub](https://github.com/kcsayem/handvqa) |
| RADAR | [RADAR: Benchmarking Vision-Language-Action Generalization via Real-World Dynamics, Spatial-Physical Intelligence, and Autonomous Evaluation](https://arxiv.org/abs/2602.10980) | arXiv 2026 | — |
| TraceSpatial-Bench | [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1304.pdf) | [GitHub](https://github.com/Zhoues/RoboTracer) |
| MV-RoboBench | [Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes](https://arxiv.org/abs/2510.19400) | [ICLR 2026](https://openreview.net/forum?id=jXDZJAfRZB) | [GitHub](https://github.com/microsoft/MV-RoboBench) |

<a id="benchmarks-2026-diagrams"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| WebSpatialBench | [WebSpatial: A Benchmarking Framework of Spatial Intelligence via Web-based Runtime Environments](https://openreview.net/forum?id=0nPfx2aDes) | NeurIPS 2026 | — |
| GameAtlas | [GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351) | arXiv 2026 | [GitHub](https://github.com/AllSpark-Research/GameAtlas) |
| TuringSpace | [TuringSpace: Grounding Spatial Intelligence in Action with Interactive CAPTCHAs](https://arxiv.org/abs/2611.25387) | arXiv 2026 | — |
| Game2Real-Bench | [Game2Real-Bench: Do Toy Games Reveal and Transfer to Real-World Visual Reasoning?](https://arxiv.org/abs/2610.18834) | arXiv 2026 | [GitHub](https://github.com/QingAnLiu/Game2Real-Bench) |
| GeoSpatialBench | [Mind the Spatial Gap: A Benchmark for Geospatial Reasoning and Constrained Spatial Editing](https://arxiv.org/abs/2610.12881) | arXiv 2026 | — |
| PuzzleMate | [PuzzleMate: Benchmarking MLLMs for Egocentric Puzzle Assistance](https://arxiv.org/abs/2609.14473) | arXiv 2026 | — |
| MindBlock | [MindBlock: Probing Spatial Assembly and Structure in Unified Multimodal Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6769.pdf) | ECCV 2026 | — |
| GUI-Primitives | [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2620/) | [GitHub](https://github.com/Abrar2652/gui-primitives) |
| PolyComp | [PolyComp: A Polycube-based Benchmark for Compositional 3D Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2608.14741) | arXiv 2026 | — |
| OmniRouting | [OmniRouting: A Semantic-Coupled Multimodal Benchmark for Constraint-Aware Spatial Reasoning in PCB Routing](https://arxiv.org/abs/2608.04434) | arXiv 2026 | — |
| Spatial-IQ | [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/abs/2607.22864) | [NeurIPS 2026](https://openreview.net/forum?id=YQbS1ro7SL) | — |
| SpatialQA | [Answering Cross-Dimensional Geometric Visual Questions by Multi-constraint Spatial Reasoning](https://aclanthology.org/2026.findings-acl.1656/) | ACL Findings 2026 | — |
| Spatial-Gym | [Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym](https://arxiv.org/abs/2604.09338) | arXiv 2026 | [GitHub](https://github.com/lkaesberg/Spatial-Gym) |
| MazeBench | [From Pixels to BFS: High Maze Accuracy Does Not Imply Visual Planning](https://arxiv.org/abs/2603.26839) | arXiv 2026 | [GitHub](https://github.com/alrod97/LLMs_mazes) |
| GeoAux | [LatentGeo: Learnable Auxiliary Constructions in Latent Space for Multimodal Geometric Reasoning](https://arxiv.org/abs/2603.12166) | arXiv 2026 | — |
| TickTockVQA | [It's Time to Get It Right: Improving Analog Clock Reading and Clock-Hand Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2603.08011) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41436) | — |
| MathSpatial-Bench | [Do MLLMs Really Understand Space? A Mathematical Reasoning Evaluation](https://arxiv.org/abs/2602.11635) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1292/) | — |
| TangramPuzzle | [TangramPuzzle: Evaluating Multimodal Large Language Models with Compositional Spatial Reasoning](https://arxiv.org/abs/2601.16520) | arXiv 2026 | — |
| Cube Bench | [Cube Bench: A Benchmark for Spatial Visual Reasoning in MLLMs](https://arxiv.org/abs/2512.20595) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1259/) | [GitHub](https://github.com/dana-23/cube-bench) |
| CapGeo-Bench | [CapGeo-Bench: Decoupling Visual Perception from Reasoning and Evaluating Geometric Understanding](https://arxiv.org/abs/2510.09302) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1062/) | [GitHub](https://github.com/YuYingLi0/CapGeo) |
| CAPTCHA-X | [Reasoning under Vision: Understanding Visual-Spatial Cognition in Vision-Language Models for CAPTCHA](https://arxiv.org/abs/2510.06067) | [AACL Findings 2026](https://aclanthology.org/2026.findings-aacl.43/) | — |
| Spatial-CAPTCHA-Bench | [Spatial CAPTCHA: Generatively Benchmarking Spatial Reasoning for Human-Machine Differentiation](https://arxiv.org/abs/2510.03863) | [ICLR 2026](https://openreview.net/forum?id=8LAc5kzjhz) | — |
| MARBLE | [MARBLE: An Agentic Benchmark for Spatial Reasoning and Visual Abstraction](https://arxiv.org/abs/2506.22992) | [NeurIPS 2026](https://openreview.net/forum?id=Ke4tOr2Cva) | — |
| VisuLogic | [VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2504.15279) | [ICLR 2026](https://openreview.net/forum?id=mXuzDDVXxi) | [GitHub](https://github.com/VisuLogic-Benchmark/VisuLogic-Eval) |
| Compositional-ARC | [Compositional-ARC: Assessing Systematic Generalization in Abstract Spatial Reasoning](https://arxiv.org/abs/2504.01445) | [ICLR 2026](https://openreview.net/forum?id=h497VpgFKd) | — |
| MatheMetric | [Math Blind: Failures in Diagram Understanding Undermine Reasoning in MLLMs](https://arxiv.org/abs/2503.20745) | [ICLR 2026](https://openreview.net/forum?id=RtvmTxdQV9) | — |
| LEGO-Puzzles | [LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?](https://arxiv.org/abs/2503.19990) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11707.pdf) | — |
| GePBench | [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036) | [ICML 2026](https://openreview.net/forum?id=NMn3qzg6hQ) | [GitHub](https://github.com/Changhao-Xiang/GePBench) |

<a id="benchmarks-2026-cartography"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| MapCogBench | [MapVLM: Hierarchical Map Understanding from Spatial Perception to Route-Level Reasoning](https://arxiv.org/abs/2612.10468) | arXiv 2026 | — |
| UrbanAgentBench | [UrbanAgentBench : Evaluating Multimodal Agents for Real-world Urban Task Solving in Fragmented Spatial Environments](https://arxiv.org/abs/2612.07105) | arXiv 2026 | — |
| RSLiveBench-UAV | [RSLiveBench-UAV: A Continually Evolving Vision-Language Benchmark for Aerial Spatial Intelligence](https://arxiv.org/abs/2611.14953) | arXiv 2026 | — |
| PhotoMappers | [Decoding the Disaster: Multi-Task Geospatial Reasoning with Vision-Language Models and Crowdsourced Imagery for Disaster Mapping](https://arxiv.org/abs/2610.00302) | arXiv 2026 | — |
|  | [Toward AI-Friendly Cartography: Understanding How Color Design Influences Foundation Model Spatial Reasoning on Sequential Choropleth Maps](https://arxiv.org/abs/2608.15736) | arXiv 2026 | — |
| MapReason-OSM | [MapReason-OSM: Can Vision-Language Models Make Graph-Verifiable Mobility Decisions from Street Maps ?](https://arxiv.org/abs/2606.22597) | arXiv 2026 | [GitHub](https://github.com/Vi-Sri/mapreason-osm) |
| CVSBench | [CVSBench: A Comprehensive Benchmark for Cross-view Spatial Reasoning and Dreaming](https://arxiv.org/abs/2606.22476) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1285.pdf) | — |
| PlanBench-V | [PlanBench-V: A Spatial Planning Map Benchmark for Vision-Language Models](https://arxiv.org/abs/2606.05744) | arXiv 2026 | — |
| EarthSpatialBench | [EarthSpatialBench: Benchmarking Spatial Reasoning Capabilities of Multimodal LLMs on Earth Imagery](https://arxiv.org/abs/2602.15918) | arXiv 2026 | — |
| MapVerse | [MapVerse: A Benchmark for Geospatial Question Answering on Diverse Real-World Maps](https://arxiv.org/abs/2602.10518) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/607) | — |
| m2sv | [m2sv: A Scalable Benchmark for Map-to-Street-View Spatial Reasoning](https://arxiv.org/abs/2601.19099) | arXiv 2026 | — |

<a id="benchmarks-2026-diagnostics"></a>

#### <a href="#benchmarks-2026"><img align="right" alt="2026 Benchmarks" src="assets/benchmarks-2026-en.svg" height="22"></a>`12` &nbsp;Bias & Robustness

| Name | Title | Venue | Code |
|---|---|---|---|
| SIGHT-Bench | [SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2612.24114) | arXiv 2026 | — |
| SQA3D-C | [Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration](https://arxiv.org/abs/2612.16572) | arXiv 2026 | — |
| SpaReCo-Bench | [Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.00896) | arXiv 2026 | — |
| SpatialProbe-Bench | [SpatialProbe: Diagnosing Internal 3D Representations of Vision-Language Models for Fine-Grained Spatial Reasoning](https://arxiv.org/abs/2611.39740) | arXiv 2026 | — |
| SpatialCF-Bench | [Seeing or Guessing? An Empirical Study of Biases in Spatial Reasoning for Vision-Language Models via Counterfactuals](https://arxiv.org/abs/2611.38120) | arXiv 2026 | — |
| CueClash | [CueClash: Frontier Vision-Language Models Judge 3-D Relations Close to the Picture Plane](https://arxiv.org/abs/2611.22180) | arXiv 2026 | — |
| Sophon | [Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2611.14838) | [NeurIPS 2026](https://openreview.net/forum?id=OL7Mvsjyzg) | [GitHub](https://github.com/zgazak/sophon) |
| BedBench | [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639) | arXiv 2026 | [GitHub](https://github.com/leduckhai/BedBench) |
| UNICORNS | [Do 3D Large Language Models Really Use 3D Evidence?](https://arxiv.org/abs/2610.24447) | arXiv 2026 | — |
| SpatialChain | [SpatialChain: A Benchmark for Auditing Spatial Reasoning Faithfulness in VLMs](https://arxiv.org/abs/2610.06413) | arXiv 2026 | [GitHub](https://github.com/spatialchain/SpatialChainBenchmark) |
| SpaceConflict | [Seeing, Saying, but Not Using: From Reportable Spatial Facts to Usable States in Multimodal Large Language Models](https://arxiv.org/abs/2610.02876) | arXiv 2026 | — |
| ReSTI | [ReSTI: A Source-Grounded Audit and Repair of STI-Bench](https://arxiv.org/abs/2609.24727) | arXiv 2026 | — |
| ConVBench | [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/abs/2607.21722) | arXiv 2026 | — |
| SciReC | [SciReC: Diagnostic Evaluation of Multimodal, Multi-Turn Relational Reasoning with Adaptive Interaction](https://arxiv.org/abs/2608.27461) | arXiv 2026 | — |
| SCOPE | [Diagnosing Spatial Consistency across Perspectives and Viewpoints in Large Vision-Language Models](https://aclanthology.org/2026.acl-long.1514/) | ACL 2026 | — |
| CRISP-Bench | [From Hallucination to Grounding: Diagnosing Visual Spatial Intelligence via CRISP](https://arxiv.org/abs/2606.26535) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2755.pdf) | [GitHub](https://github.com/iiyamayuki/CRISP-Bench) |
| ViewDiag | [Consistent Yet Wrong: Evidence Insensitivity in Spatial Vision-Language Models](https://arxiv.org/abs/2606.02742) | arXiv 2026 | — |
| SpatialUncertain | [Seeing Isn't Knowing: Do VLMs Know When Not to Answer Spatial Questions (and Why)?](https://arxiv.org/abs/2605.30557) | arXiv 2026 | [GitHub](https://github.com/zhangyuejoslin/SpatialUncertain_code) |
| SpatialTunnel | [Why Far Looks Up: Probing Spatial Representation in Vision-Language Models](https://arxiv.org/abs/2605.30161) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10791.pdf) | — |
| SpaceDG-Bench | [SpaceDG: Benchmarking Spatial Intelligence under Visual Degradation](https://arxiv.org/abs/2605.22536) | arXiv 2026 | — |
|  | [Do Vision-Language Models Understand 3D Scenes or Just Catalogue Objects?](https://arxiv.org/abs/2605.20448) | arXiv 2026 | — |
| ReVSI | [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) | [ICML 2026](https://openreview.net/forum?id=FTC7najzZT) | [GitHub](https://github.com/3dlg-hcvc/revsi) |
|  | [Multimodal Language Models Cannot Spot Spatial Inconsistencies](https://arxiv.org/abs/2604.00799) | arXiv 2026 | — |
| CVT-Bench | [CVT-Bench: Probing Spatial-State Integrity through Counterfactual Viewpoint Transformations](https://arxiv.org/abs/2603.21114) | arXiv 2026 | — |
| CogVSR | [Attention in Space: Functional Roles of VLM Heads for Spatial Reasoning](https://arxiv.org/abs/2603.20662) | arXiv 2026 | — |
| ESPIRE | [ESPIRE: A Diagnostic Benchmark for Embodied Spatial Reasoning of Vision-Language Models](https://arxiv.org/abs/2603.13033) | arXiv 2026 | — |
| FlipSet | [Egocentric Bias in Vision-Language Models](https://arxiv.org/abs/2602.15892) | CogSci 2026 | — |

[↑ Back to index](#index)

<a id="methods-2026"></a>

### <img src="assets/methods.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Methods

<a id="methods-2026-grounding"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
| SLP | [LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding](https://arxiv.org/abs/2612.30357) | arXiv 2026 | — |
| ARMA | [Measure, Don't Memorize: Scale-Equivariant Metric Grounding for 3D Large Language Models](https://arxiv.org/abs/2612.26381) | arXiv 2026 | — |
| WorldGround3D | [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) | arXiv 2026 | [GitHub](https://github.com/PolyU-VCLab/WorldGround3D) |
| Dual-Head QG-3DGC | [OccReason-KITTI: A Benchmark for 3D Occlusion Reasoning](https://arxiv.org/abs/2612.05038) | arXiv 2026 | — |
| PEFC | [Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding](https://arxiv.org/abs/2612.02015) | arXiv 2026 | — |
|  | [Discarded or Unreachable? Diagnosing and Repairing Spatial Relation Failure in Vision--Language Similarity](https://arxiv.org/abs/2611.05565) | arXiv 2026 | [GitHub](https://github.com/mahdims/vl-spatial-moment) |
| HORN | [Do 3D Large Language Models Really Use 3D Evidence?](https://arxiv.org/abs/2610.24447) | arXiv 2026 | — |
| MJev-Spatial | [MJev-Spatial: System One Spatial Intelligence via Native Attention Matching](https://arxiv.org/abs/2610.22276) | arXiv 2026 | [GitHub](https://github.com/Fr0zenCrane/MJev-Spatial) |
| HLR-LLM | [Hear, Localize, and Reason: Spatially Aware Scene Understanding for Audio-Visual LLMs](https://arxiv.org/abs/2610.21588) | [NeurIPS 2026](https://openreview.net/forum?id=AK3Ucj8EpF) | — |
| ADR | [Readout Blindness: VLM Scores Miss the Spatial Direction Their Frozen Encoders Retain](https://arxiv.org/abs/2610.06324) | arXiv 2026 | — |
| SpatialLiDAR-LM | [Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding](https://arxiv.org/abs/2609.29835) | arXiv 2026 | — |
| Smol-VL-BLV | [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2273/) | [GitHub](https://github.com/Shreyansh262/Small-Yet-Assistive) |
| INTCORT | [INTCORT: Training-Free Spatial Reasoning Enhancement for Vision-Language Models via Input Transformations and Confidence Routing](https://arxiv.org/abs/2609.24813) | arXiv 2026 | — |
| Object-Uni | [Object-Uni: A Unified Model for Object-Centric Spatial Understanding and Controllable Generation](https://arxiv.org/abs/2608.22757) | [NeurIPS 2026](https://openreview.net/forum?id=GDwGbEZvpN) | — |
| RelCheck | [RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction](https://arxiv.org/abs/2609.27890) | arXiv 2026 | — |
| Space Tokens | [Chain-of-Spatial-Thoughts: Architecture-Agnostic Spatial Grounding for Vision Language Models](https://arxiv.org/abs/2608.10278) | arXiv 2026 | — |
| RECAP | [RECAP: Relation Evidence Calibration for Detecting Spatial Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2609.26093) | arXiv 2026 | [GitHub](https://github.com/SouthWinter/RECAP) |
| SEER | [SEER: A Self-Grounded Evidence Interface for Controlled Spatial Relation Classification](https://arxiv.org/abs/2608.03631) | arXiv 2026 | [GitHub](https://github.com/SouthWinter/SEER) |
| GeoAnchor | [GeoAnchor: Collaborative Reasoning via Latent Decomposition for 3D Spatial Understanding](https://arxiv.org/abs/2607.13454) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835036) | — |
| Ground3D-LMM | [Ground3D-LMM: Fine-Grained 3D Point Grounding and Spatial Reasoning with LMM](https://arxiv.org/abs/2607.05493) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5032.pdf) | — |
| SSR3D-LLM | [SSR3D-LLM: Structured Spatial Reasoning via Latent Steps for Fine-Grained Grounding in Unified 3D-LLMs](https://arxiv.org/abs/2605.28490) | [NeurIPS 2026](https://openreview.net/forum?id=OUChPEe6IJ) | — |
| SceneGraphGrounder | [SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching](https://arxiv.org/abs/2605.21788) | arXiv 2026 | — |
| Code-CoT | [3D Primitives are a Spatial Language for VLMs](https://arxiv.org/abs/2605.12586) | arXiv 2026 | — |
| TerraScope | [TerraScope: Pixel-Grounded Visual Reasoning for Earth Observation](https://arxiv.org/abs/2603.19039) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shu_TerraScope_Pixel-Grounded_Visual_Reasoning_for_Earth_Observation_CVPR_2026_paper.html) | — |
| MultihopSpatial-Train | [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12101.pdf) | [GitHub](https://github.com/youngwanLEE/multihopspatial) |
| Loc3R-VLM | [Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models](https://arxiv.org/abs/2603.18002) | arXiv 2026 | [GitHub](https://github.com/kevinqu7/Loc3R-VLM) |
| SpatialPoint | [SpatialPoint: Spatial-aware Point Prediction for Embodied Localization](https://arxiv.org/abs/2603.26690) | arXiv 2026 | — |
| 3D-aware Reweighted Fine-tuning | [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) | [ICLR 2026](https://openreview.net/forum?id=3vlMiJwo8b) | [GitHub](https://github.com/xianzhengma/Real-3DQA) |
| GoM | [Graph-of-Mark: Promote Spatial Reasoning in Multimodal Language Models with Graph-Based Visual Prompting](https://arxiv.org/abs/2603.06663) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40329) | — |
| SoPE | [SoPE: Spherical Coordinate-Based Positional Embedding for Enhancing Spatial Perception of 3D LVLMs](https://arxiv.org/abs/2602.22716) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yip_SoPE_Spherical_Coordinate-Based_Positional_Embedding_for_Enhancing_Spatial_Perception_of_CVPR_2026_paper.html) | — |
| RSGAR | [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_SpatiaLQA_A_Benchmark_for_Evaluating_Spatial_Logical_Reasoning_in_Vision-Language_CVPR_2026_paper.html) | [GitHub](https://github.com/xieyc99/SpatiaLQA) |
| COW | [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) | [NeurIPS 2026](https://openreview.net/forum?id=xHoB89Oc4p) | [GitHub](https://github.com/CausalSpatial/CausalSpatial) |
|  | [Predicting When to Trust Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2601.11644) | arXiv 2026 | — |
| VoG | [View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs](https://arxiv.org/abs/2512.09215) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i9.37677) | — |
| DEER-3D | [Error-Driven Scene Editing for 3D Grounding in Large Language Models](https://arxiv.org/abs/2511.14086) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13545.pdf) | [GitHub](https://github.com/zhangyuejoslin/Deer-3D) |
| SR-3D | [3D Aware Region Prompted Vision Language Model](https://arxiv.org/abs/2509.13317) | [ICLR 2026](https://openreview.net/forum?id=GTpf2NuwtR) | — |

<a id="methods-2026-geometry"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| SpaceNeXt | [SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency](https://arxiv.org/abs/2612.30876) | arXiv 2026 | — |
| GeoAnchor | [Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration](https://arxiv.org/abs/2612.16572) | arXiv 2026 | — |
| MoVE-MLLM | [Adaptive Spatial Reasoning with Evolving Visual Expert Selection](https://arxiv.org/abs/2612.15172) | arXiv 2026 | — |
| Despa | [Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry](https://arxiv.org/abs/2612.09691) | [NeurIPS 2026](https://openreview.net/forum?id=7OtFTKPxC5) | — |
| TinkerCube | [Reason the Scene, Reconstruct the Space, Render the Unseen: TinkerCube for Spatial Intelligence](https://arxiv.org/abs/2612.06016) | arXiv 2026 | — |
| CORO-V | [CORO-V: Consistent Orientations of Multiple Objects in Video](https://arxiv.org/abs/2612.04204) | arXiv 2026 | — |
|  | [Structured 3D Scene Representations Improve VLM Spatial Reasoning](https://arxiv.org/abs/2611.38360) | arXiv 2026 | — |
| GeoJeV | [Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments](https://arxiv.org/abs/2611.32094) | arXiv 2026 | — |
| SpatialDuet | [SpatialDuet: Bayesian task routing between a metric expert and a geometry expert for spatial intelligence](https://arxiv.org/abs/2611.29168) | arXiv 2026 | — |
| SpatialCast | [SpatialCast: Reading the 3D World via Cast Shadows](https://arxiv.org/abs/2611.22657) | arXiv 2026 | — |
| SpatialMind | [SpatialMind: Adaptive Multi-Level Geometric Fusion for Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2611.22415) | arXiv 2026 | [GitHub](https://github.com/zhaosb-star/SpatialMind) |
| DiFuse | [DiFuse: Fusing Native Diffusion Representations for Spatial Reasoning in Unified Multimodal Models](https://arxiv.org/abs/2610.39609) | arXiv 2026 | — |
| Zhengrong-Spatial-Aware 1.0 | [Zhengrong-Spatial-Aware 1.0: Advancing 3D Multimodal Intelligence](https://arxiv.org/abs/2610.37216) | arXiv 2026 | — |
| GeoUG | [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) | arXiv 2026 | [GitHub](https://github.com/hku-sail/GeoUG) |
| Think-Capture | [Think-Capture: Active 3D Geometry Acquisition for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.29232) | arXiv 2026 | [GitHub](https://github.com/819346675/Think-Capture) |
| P³-VLM | [P$^3$-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models](https://arxiv.org/abs/2610.28018) | [NeurIPS 2026](https://openreview.net/forum?id=XlVqVpPeMI) | — |
| DK-VLM | [DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.22356) | arXiv 2026 | [GitHub](https://github.com/sumuru789/DK-VLM) |
| GeoReader | [GeoReader: Learning Latent Geometry for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.18694) | arXiv 2026 | [GitHub](https://github.com/iris0329/GeoReader) |
| GeoLatent | [GeoLatent: Geometry-Guided Latent Structuring with Routed Optimization for 3D Reasoning](https://arxiv.org/abs/2610.02091) | arXiv 2026 | — |
| AdaptSoft | [Soft Spatial Reasoning](https://arxiv.org/abs/2609.38717) | arXiv 2026 | [GitHub](https://github.com/rafiibnsultan/Soft_Spatial_Reasoning) |
| GaugeVLM | [GaugeVLM: Structuring Spatial Supervision with Measured Geometric Interventions](https://arxiv.org/abs/2609.38285) | arXiv 2026 | — |
| Geometric Code | [Geometric Encoding for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.34148) | arXiv 2026 | — |
| SceneScaffold | [SceneScaffold: Active Scene-State Construction for Unified 3D Scene Understanding](https://arxiv.org/abs/2609.33518) | [NeurIPS 2026](https://openreview.net/forum?id=B3wsHZckwI) | [GitHub](https://github.com/lixiangqi707/SceneScaffold) |
| DepthEvidence | [DepthEvidence: Unifying Metric Depth Prediction and Geometric Reasoning in Multimodal Language Models](https://arxiv.org/abs/2609.31103) | arXiv 2026 | — |
| MetricReasoner | [Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes](https://arxiv.org/abs/2609.25841) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5753.pdf) | — |
| TTL-SR | [Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning](https://arxiv.org/abs/2609.06004) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835932) | — |
| SpatialQuery | [SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2608.01709) | arXiv 2026 | — |
| ViewMind3D | [ViewMind3D: Modular View-Aware Inference for Training-Free 3D-QA](https://arxiv.org/abs/2607.28442) | arXiv 2026 | — |
| VLM-IE3D | [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/abs/2607.21595) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/446.pdf) | [GitHub](https://github.com/Vegetebird/VLM-IE3D) |
| Geo3R | [Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models](https://arxiv.org/abs/2607.21085) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835914) | — |
| Hounsfield-3D | [Towards Enhancing 3D Spatial Reasoning in Medical Multimodal Large Language Models](https://arxiv.org/abs/2607.13860) | arXiv 2026 | [GitHub](https://github.com/2020420145009/hounsfield) |
| DOP | [When Depth Is Better Told Than Shown: Depth-Ordinal Prompting for Vision-Language Spatial Reasoning](https://arxiv.org/abs/2607.11173) | arXiv 2026 | — |
| GRASP | [GRASP: Awakening Latent Spatial Reasoning in LVLMs via Training-free Geometric Rectification](https://openreview.net/forum?id=U7ZEioVmGC) | ICML 2026 | — |
| AffIn-Space | [AffIn-Space: Learning Affine-Invariant Representations for 3D Spatial Understanding with MLLMs](https://openreview.net/forum?id=ZRymA5ujIZ) | ICML 2026 | — |
|  | [Answering Cross-Dimensional Geometric Visual Questions by Multi-constraint Spatial Reasoning](https://aclanthology.org/2026.findings-acl.1656/) | ACL Findings 2026 | — |
| SpatioLM | [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) | [ICML 2026](https://proceedings.mlr.press/v306/wu26bi.html) | [GitHub](https://github.com/xiaomi-research/spatio-lm) |
| SpatialSV | [SpatialSV: Internalizing Interpretable 3D Spatial Awareness in MLLMs via Task-Oriented Visual Supervision](https://arxiv.org/abs/2606.19915) | [IJCAI 2026](https://ijcai.org/proceedings/2026/188) | — |
| OneCanvas | [OneCanvas: 3D Scene Understanding via Panoramic Reprojection](https://arxiv.org/abs/2606.19253) | [NeurIPS 2026](https://openreview.net/forum?id=z9GVQGjnKg) | [GitHub](https://github.com/baranowskibrt/onecanvas) |
| MASER | [MASER: Modality-Adaptive Specialist Routing for Embodied 3D Spatial Intelligence](https://arxiv.org/abs/2606.02463) | arXiv 2026 | — |
|  | [Multi-Turn Multi-Agent Dialogue for Collaborative Reconstruction Improves VLM Performance on Spatial Reasoning, But Only Barely](https://arxiv.org/abs/2605.31387) | arXiv 2026 | — |
| GR3D | [Grounded 3D-Aware Spatial Vision-Language Modeling](https://arxiv.org/abs/2605.30307) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_Grounded_3D-Aware_Spatial_Vision-Language_Modeling_CVPR_2026_paper.html) | — |
| GASP | [Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning](https://arxiv.org/abs/2605.30231) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yeh_Beyond_3D_VQAs_Injecting_3D_Spatial_Priors_into_Vision-Language_Models_CVPR_2026_paper.html) | — |
| GAMSI | [Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence](https://arxiv.org/abs/2605.25334) | arXiv 2026 | — |
| GeoWorld-VLM | [GeoWorld-VLM: Geometry from World Models for Vision-Language Models](https://arxiv.org/abs/2605.16713) | arXiv 2026 | — |
| DepthVLM | [DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs](https://arxiv.org/abs/2605.15876) | arXiv 2026 | — |
| SpatialForge | [SpatialForge: Bootstrapping 3D-Aware Spatial Reasoning from Open-World 2D Images](https://arxiv.org/abs/2605.11462) | arXiv 2026 | — |
| GeoAlign | [GeoAlign: Geometric Feature Realignment for MLLM Spatial Reasoning](https://arxiv.org/abs/2604.12630) | arXiv 2026 | — |
| MAG-3D | [MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding](https://arxiv.org/abs/2604.09167) | arXiv 2026 | — |
| GUIDE | [Let Geometry GUIDE: Layer-wise Unrolling of Geometric Priors in Multimodal LLMs](https://arxiv.org/abs/2604.05695) | arXiv 2026 | — |
| SpatialStack | [SpatialStack: Layered Geometry-Language Fusion for 3D VLM Spatial Reasoning](https://arxiv.org/abs/2603.27437) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_SpatialStack_Layered_Geometry-Language_Fusion_for_3D_VLM_Spatial_Reasoning_CVPR_2026_paper.html) | — |
| GeoSR | [Make Geometry Matter for Spatial Reasoning](https://arxiv.org/abs/2603.26639) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/482.pdf) | [GitHub](https://github.com/SuhZhang/GeoSR) |
| HiSpatial | [HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models](https://arxiv.org/abs/2603.25411) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_HiSpatial_Taming_Hierarchical_3D_Spatial_Understanding_in_Vision-Language_Models_CVPR_2026_paper.html) | [GitHub](https://github.com/microsoft/HiSpatial) |
| 3DCity-LLM | [3DCity-LLM: Empowering Multi-modality Large Language Models for 3D City-scale Perception and Understanding](https://arxiv.org/abs/2603.23447) | arXiv 2026 | [GitHub](https://github.com/SYSU-3DSTAILab/3D-City-LLM) |
| Perceptio | [Perceptio: Perception Enhanced Vision Language Models via Spatial Token Generation](https://arxiv.org/abs/2603.18795) | arXiv 2026 | — |
| LatentGeo | [LatentGeo: Learnable Auxiliary Constructions in Latent Space for Multimodal Geometric Reasoning](https://arxiv.org/abs/2603.12166) | arXiv 2026 | — |
| GR3D | [Boosting MLLM Spatial Reasoning with Geometrically Referenced 3D Scene Representations](https://arxiv.org/abs/2603.08592) | arXiv 2026 | — |
| DeepSight | [DeepSight: Bridging Depth Maps and Language with a Depth-Driven Multimodal Model](https://arxiv.org/abs/2603.06090) | arXiv 2026 | — |
| Camera-Aware MLLM | [On the Generalization Capacities of MLLMs for Spatial Intelligence](https://arxiv.org/abs/2603.06704) | [ICLR 2026](https://openreview.net/forum?id=2026-Oral--3694-ec81b336) | — |
| PointCoT | [PointCoT: A Multi-modal Benchmark for Explicit 3D Geometric Reasoning](https://arxiv.org/abs/2602.23945) | arXiv 2026 | — |
| GeoThinker | [Thinking with Geometry: Active Geometry Integration for Spatial Reasoning](https://arxiv.org/abs/2602.06037) | [ICML 2026](https://openreview.net/forum?id=2mEC3bPBlS) | [GitHub](https://github.com/Li-Hao-yuan/GeoThinker) |
| QASR | [SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery](https://arxiv.org/abs/2601.13401) | arXiv 2026 | — |
| SLIM | [Masking Matters: Unlocking the Spatial Reasoning Capabilities of LLMs for 3D Scene-Language Understanding](https://arxiv.org/abs/2512.02487) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeon_Masking_Matters_Unlocking_the_Spatial_Reasoning_Capabilities_of_LLMs_for_CVPR_2026_paper.html) | [GitHub](https://github.com/Jyerim/3D-SLIM) |
| GCA | [Geometrically-Constrained Agent for Spatial Reasoning](https://arxiv.org/abs/2511.22659) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Geometrically-Constrained_Agent_for_Spatial_Reasoning_CVPR_2026_paper.html) | — |
| G²VLM | [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_G2VLM_Geometry_Grounded_Vision_Language_Model_with_Unified_3D_Reconstruction_CVPR_2026_paper.html) | [GitHub](https://github.com/Sage-PhysicalAI/G2VLM) |
| SandboxVLM | [Abstract 3D Perception for Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2511.10946) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Abstract_3D_Perception_for_Spatial_Intelligence_in_Vision-Language_Models_CVPR_2026_paper.html) | — |
| SpaceVista-7B | [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) | [ICML 2026](https://openreview.net/forum?id=4i4K7wVYUW) | [GitHub](https://github.com/PeiwenSun2000/SpaceVista) |
| Euclid30K | [Euclid's Gift: Enhancing Spatial Perception and Reasoning in Vision-Language Models via Geometric Surrogate Tasks](https://arxiv.org/abs/2509.24473) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41466) | — |
| UniUGG | [UniUGG: Unified 3D Understanding and Generation via Geometric-Semantic Encoding](https://arxiv.org/abs/2508.11952) | [ICLR 2026](https://openreview.net/forum?id=XbMp83tvK7) | — |
| VLM-3R | [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_VLM-3R_Vision-Language_Models_Augmented_with_Instruction-Aligned_3D_Reconstruction_CVPR_2026_paper.html) | [GitHub](https://github.com/VITA-Group/VLM-3R) |

<a id="methods-2026-views"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| I-CVA | [I-CVA: Identity-Initialized Cross-View Adaptation for Compact Multimodal Models](https://arxiv.org/abs/2612.30038) | arXiv 2026 | [GitHub](https://github.com/tejas1794/icva) |
| CrossViewReasoner | [CrossViewReasoner: Spatial Reasoning for Active Perception](https://arxiv.org/abs/2612.28172) | arXiv 2026 | [GitHub](https://github.com/ZhongyaoTuo/CrossViewReasoner) |
|  | [Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action](https://arxiv.org/abs/2612.24106) | arXiv 2026 | — |
| Fuse-to-Imagination | [Fuse-to-Imagination: Geometrically Grounded Progressive Spatial Reasoning](https://arxiv.org/abs/2612.23932) | arXiv 2026 | [GitHub](https://github.com/LittttleRed/fuse-to-imagination-code) |
| GeoCompass | [GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning](https://arxiv.org/abs/2612.13697) | arXiv 2026 | — |
| HS-CVR | [HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2612.13006) | arXiv 2026 | — |
| Quartet4D | [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349) | arXiv 2026 | — |
| RevealBelief | [RevealBelief: Calibrated Spatial Reasoning from Revealing Views](https://arxiv.org/abs/2611.40517) | arXiv 2026 | — |
| Tracer | [Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs](https://arxiv.org/abs/2611.40471) | arXiv 2026 | — |
| LatentParse | [Parsing Visual Latents for Multimodal Spatial Reasoning](https://arxiv.org/abs/2611.31021) | arXiv 2026 | [GitHub](https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse) |
|  | [Bridging Blind Spots With Words: Decentralized Multi-View Spatial Reasoning via Language-Constrained Communication](https://arxiv.org/abs/2611.29112) | arXiv 2026 | — |
| S-Mind | [S-Mind: Internalizing Multi-View Geometry for Spatial Intelligence](https://arxiv.org/abs/2611.28649) | arXiv 2026 | — |
| StereoVLM | [StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning](https://arxiv.org/abs/2611.27915) | arXiv 2026 | — |
| SKR-ID | [They Can See It but Not Say It: Iterative Self Knowledge Re-expression in Visual Reasoning Relative Pose Identification](https://arxiv.org/abs/2611.10483) | [NeurIPS 2026](https://openreview.net/forum?id=b4HCV0e0V8) | [GitHub](https://github.com/astudentuser/Codes_of_SKR-ID) |
| WorldMind | [WorldMind: Test-Time Scaling for Visual Spatial Reasoning through Latent World Simulation](https://arxiv.org/abs/2611.10151) | arXiv 2026 | — |
| LieVLM | [Lie Routing Vision Language Models for View-Robust 3D Understanding](https://arxiv.org/abs/2611.02306) | [NeurIPS 2026](https://openreview.net/forum?id=sBOq6IiZpM) | — |
| Spatial-TRM | [Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction](https://arxiv.org/abs/2610.23302) | arXiv 2026 | — |
| EgoP²C | [EgoP$^{2}$C: Internalizing Plan-Perceive-Compose for Spatial Reasoning in Egocentric Video](https://arxiv.org/abs/2610.22681) | arXiv 2026 | — |
| EgoAlign | [EgoAlign: Situated 3D Understanding without Situation Descriptions](https://arxiv.org/abs/2610.16176) | arXiv 2026 | — |
| SpatialASM | [SpatialASM: Internalizing Active Mentalization for Spatial Reasoning](https://arxiv.org/abs/2610.13832) | arXiv 2026 | — |
| Vantage | [Seek-and-View Reasoning for Multi-View Spatial Understanding](https://arxiv.org/abs/2610.11810) | arXiv 2026 | — |
| RotationCue | [Rotated, but How Far? Diagnosing and Improving Object-Rotation Reasoning in VLMs](https://arxiv.org/abs/2610.05715) | arXiv 2026 | — |
| R2R | [Render to Reason: Novel-View Semantic Prediction Improves Spatial Understanding in VLMs](https://arxiv.org/abs/2610.05417) | arXiv 2026 | [GitHub](https://github.com/yuqunw/R2R) |
|  | [Fine-Tuning VLM for Enhancing AI's Spatial Intelligence: Understanding 3D and 2D Rotations](https://arxiv.org/abs/2610.04206) | arXiv 2026 | — |
| PCD | [Improving Allocentric Spatial Reasoning of VLMs via Perspective-conditional Prompt-based Contrastive Decoding](https://aclanthology.org/2026.findings-emnlp.1037/) | EMNLP Findings 2026 | — |
| LeRF | [LeRF: Learning Reference Coordinate Frames for Perspective Taking Reasoning](https://arxiv.org/abs/2609.36219) | arXiv 2026 | — |
| WM-VLM | [WM-VLM: Probing Internal World Models for Interleaved Visual-Textual Reasoning](https://arxiv.org/abs/2609.34826) | arXiv 2026 | [GitHub](https://github.com/yuh-zha/WM-VLM) |
| SpatialSkill | [SpatialSkill: Self-Evolving Skills for Cross-View Spatial Reasoning](https://arxiv.org/abs/2609.34124) | arXiv 2026 | [GitHub](https://github.com/vindahi/SpatialSkill) |
| SpatialSpeak | [SpatialSpeak: QA-Native Reconstruction with Local and Global Context for Spatial Chain-of-Thought Reasoning](https://arxiv.org/abs/2609.33616) | arXiv 2026 | — |
| SphMind | [SphMind: Towards Robust, Training-Free VLM-based Spatial Reasoning with a 360 Camera](https://arxiv.org/abs/2609.33462) | [NeurIPS 2026](https://openreview.net/forum?id=85idnnCtik) | — |
| OG-VLM | [Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models](https://arxiv.org/abs/2609.33109) | arXiv 2026 | — |
| ReImaGin | [Reasoning with Image Generation](https://arxiv.org/abs/2609.16409) | COLM 2026 | [GitHub](https://github.com/multimodal-ai-lab/reimagin) |
| H-SPACE-GRPO | [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835525) | [GitHub](https://github.com/JHang2020/SPACE-Eval) |
| MV-STRIDE | [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](https://arxiv.org/abs/2609.07258) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12480.pdf) | [GitHub](https://github.com/co1dspring/MV-STRIDE) |
| Spatial-IDE | [Stand Up and Move: Benchmarking Interactive Spatial Intelligence in WalkerBench](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11135.pdf) | ECCV 2026 | — |
| SEER-Map | [SEERBench: A Spatial Ego-Exo Reasoning Benchmark for MLLMs with a Simple Yet Effective Baseline](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8883.pdf) | ECCV 2026 | — |
| SPARGen | [SPARGen: Unifying Spatial Perception and Reasoning through Native Multimodal Generation](https://arxiv.org/abs/2608.14138) | arXiv 2026 | — |
| Advantage-Guided Gate | [Advantage-Guided Gate: Reshaping Open-Ended Reasoning for Vision-Based Spatial Intelligence](https://arxiv.org/abs/2608.07987) | arXiv 2026 | — |
| GuideGround | [GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding](https://arxiv.org/abs/2608.00518) | arXiv 2026 | — |
| OrientSAM | [OrientSAM: Mitigating Camera-Centric Shortcut in Multimodal Spatial Reasoning via Orientation-Aware Spatial Alignment](https://arxiv.org/abs/2607.17657) | arXiv 2026 | — |
| ViPS | [Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding](https://arxiv.org/abs/2607.15054) | [NeurIPS 2026](https://openreview.net/forum?id=iy3I2l9nX3) | [GitHub](https://github.com/Visual-AI/ViPS) |
| ViewNavigator | [MultiView-Bench: A Diagnostic Benchmark for World-Centric Multi-View Integration in VLMs](https://arxiv.org/abs/2607.08970) | arXiv 2026 | — |
| SpaR3D-MoE | [SpaR3D-MoE: Adaptive 3D Spatial Reasoning from Sparse Views Meets Geometry-Inductive Mixture-of-Experts](https://arxiv.org/abs/2607.06620) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9690.pdf) | — |
| R3D | [R3D: Quantitative 3D Spatial Reasoning for Egocentric Wearables](https://arxiv.org/abs/2607.02921) | arXiv 2026 | — |
| ReScene | [ReScene: Structured Indoor Scene Reconstruction from Multi-View Captures](https://arxiv.org/abs/2606.28060) | arXiv 2026 | — |
| ReRe | [Reason, Then Re-reason: Cross-view Revisiting Improves Spatial Reasoning](https://arxiv.org/abs/2606.11683) | [ICML 2026](https://openreview.net/forum?id=WikPLZyyrT) | — |
| Astra | [Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators](https://arxiv.org/abs/2606.06476) | [NeurIPS 2026](https://openreview.net/forum?id=wYAS2pbniI) | — |
| IPT | [Imaginative Perception Tokens Enhance Spatial Reasoning in Multimodal Language Models](https://arxiv.org/abs/2606.03988) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1776.pdf) | — |
| DCRL | [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_Eliciting_Complex_Spatial_Reasoning_in_MLLMs_through_Wide-Baseline_Matching_CVPR_2026_paper.html) | [GitHub](https://github.com/aim-uofa/ReasonMatch) |
| VA-SFT + Multi-turn GRPO | [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) | arXiv 2026 | [GitHub](https://github.com/aim-uofa/TVRBench) |
| VDrop | [How and What to Imagine? Visual Thinking in Unified Multimodal Models for Cross-View Spatial Reasoning](https://arxiv.org/abs/2605.27310) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1404/) | [GitHub](https://github.com/MyLittleChange/VDrop) |
| Cambrian-P | [Cambrian-P: Pose-Grounded Video Understanding](https://arxiv.org/abs/2605.22819) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4404.pdf) | — |
| CaMo | [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) | arXiv 2026 | [GitHub](https://github.com/hsiangwei0903/CaMo) |
| CrossViewer | [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) | arXiv 2026 | [GitHub](https://github.com/Thinkirin/Crossview-Suite) |
| PanoWorld | [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) | [NeurIPS 2026](https://openreview.net/forum?id=hgAZq94Mbr) | [GitHub](https://github.com/wcpcp/PanoWorld) |
| TwNV | [Thinking with Novel Views: A Systematic Analysis of Generative-Augmented Spatial Intelligence](https://arxiv.org/abs/2605.10588) | arXiv 2026 | — |
|  | [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.838/) | [GitHub](https://github.com/GUYYYUG/EgoPoint) |
|  | [Enhancing MLLM Spatial Understanding via Active 3D Scene Exploration for Multi-Perspective Reasoning](https://arxiv.org/abs/2604.06725) | arXiv 2026 | — |
| Token Warping | [Token Warping Helps MLLMs Look from Nearby Viewpoints](https://arxiv.org/abs/2604.02870) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Token_Warping_Helps_MLLMs_Look_from_Nearby_Viewpoints_CVPR_2026_paper.html) | — |
| Cross-View Alignment Adapter | [Are VLMs Lost Between Sky and Space? LinkS$^2$Bench for UAV-Satellite Dynamic Cross-View Spatial Intelligence](https://arxiv.org/abs/2604.02020) | arXiv 2026 | — |
| XVR | [Learning Multi-View Spatial Reasoning from Cross-View Relations](https://arxiv.org/abs/2603.27967) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_Learning_Multi-View_Spatial_Reasoning_from_Cross-View_Relations_CVPR_2026_paper.html) | — |
| Motion-MLLM | [Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding](https://arxiv.org/abs/2603.17980) | arXiv 2026 | — |
|  | [Geometry-Guided Camera Motion Understanding in VideoLLMs](https://arxiv.org/abs/2603.13119) | arXiv 2026 | — |
| 3ViewSense | [3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models](https://arxiv.org/abs/2603.07751) | [ICML 2026](https://openreview.net/forum?id=Hm8OEDKpiO) | [GitHub](https://github.com/Jasaxion/3ViewSense) |
| ViewFusion | [ViewFusion: Structured Spatial Thinking Chains for Multi-View Reasoning](https://arxiv.org/abs/2603.06024) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7822.pdf) | — |
| SymPL | [Keep it SymPL: Symbolic Projective Layout for Allocentric Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.19117) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jang_Keep_it_SymPL_Symbolic_Projective_Layout_for_Allocentric_Spatial_Reasoning_CVPR_2026_paper.html) | — |
| HATCH | [From Correspondence to Actions: Human-Like Multi-Image Spatial Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2602.08735) | [ICML 2026](https://openreview.net/forum?id=wCQEvBldlz) | — |
| AVIC | [When and How Much to Imagine: Adaptive Test-Time Scaling with World Models for Visual Spatial Reasoning](https://arxiv.org/abs/2602.08236) | [NeurIPS 2026](https://openreview.net/forum?id=2lkBbc7J7q) | — |
| CAMCUE | [Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning](https://arxiv.org/abs/2602.06041) | arXiv 2026 | — |
| Perspective Tokens | [Cognitively-Inspired Tokens Overcome Egocentric Bias in Multimodal Models](https://arxiv.org/abs/2601.16378) | arXiv 2026 | — |
| CoV | [CoV: Chain-of-View Prompting for Spatial Reasoning](https://arxiv.org/abs/2601.05172) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1623/) | [GitHub](https://github.com/ziplab/CoV) |
| SpaceMind | [SpaceMind: Camera-Guided Modality Fusion for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2511.23075) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_SpaceMind_Camera-Guided_Modality_Fusion_for_Spatial_Reasoning_in_Vision-Language_Models_CVPR_2026_paper.html) | — |
| Puffin | [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) | [ICLR 2026](https://openreview.net/forum?id=5THcDkGGjt) | [GitHub](https://github.com/KangLiao929/Puffin) |
| Ego3D-VLM | [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) | [ICLR 2026](https://openreview.net/forum?id=fqehqG4WvL) | [GitHub](https://github.com/vbdi/Ego3D-Bench) |
| Multi-SpatialMLLM | [Multi-SpatialMLLM: Multi-Frame Spatial Understanding with Multi-Modal Large Language Models](https://arxiv.org/abs/2505.17015) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_Multi-SpatialMLLM_Multi-Frame_Spatial_Understanding_with_Multi-Modal_Large_Language_Models_CVPR_2026_paper.html) | — |

<a id="methods-2026-maps"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`05` &nbsp;Cognitive Maps & Scene Layouts

| Name | Title | Venue | Code |
|---|---|---|---|
| CogSpace | [CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent](https://arxiv.org/abs/2612.20859) | arXiv 2026 | [GitHub](https://github.com/fhfjsd1/CogSpace) |
| EgoLayout | [EgoLayout: Towards a Structured Human-Understandable Scene Representation from Egocentric Views](https://arxiv.org/abs/2612.08858) | arXiv 2026 | — |
| MURIS | [MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning](https://arxiv.org/abs/2611.41423) | arXiv 2026 | — |
| Palimpsest | [Palimpsest: Spatial Belief Improvement through Self-Evolving Agents](https://arxiv.org/abs/2611.40627) | arXiv 2026 | — |
| WRAP | [World As a Program: Programmable Spatial Reasoning for Multimodal LLMs](https://arxiv.org/abs/2611.40532) | arXiv 2026 | — |
| GEARS | [Representing the Unseen: Rethinking Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2610.37437) | arXiv 2026 | — |
| GeoLift | [GeoLift: Grounding Video Spatial Reasoning in Explicit 3D Maps](https://arxiv.org/abs/2610.33558) | arXiv 2026 | — |
| GeoThinker-F | [GeoThinker-$F$: Endogenous Predictive World Representations for Fast Spatial Intelligence](https://arxiv.org/abs/2610.20592) | arXiv 2026 | — |
| SCoRE | [Spatial Reasoning in Large Vision-Language Models via Egocentric-to-Allocentric Transformation](https://aclanthology.org/2026.findings-emnlp.1782/) | EMNLP Findings 2026 | — |
| AIVE | [AIVE: Active Imagined View Exploration for Visual Spatial Reasoning](https://aclanthology.org/2026.emnlp-main.967/) | EMNLP 2026 | — |
| Imagine3D-LLM | [Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering](https://arxiv.org/abs/2609.38177) | [NeurIPS 2026](https://openreview.net/forum?id=masWIidGAx) | — |
| InsightMap | [InsightMap: Structured Spatial Modeling for Embodied Multimodal Reasoning](https://arxiv.org/abs/2609.37187) | arXiv 2026 | — |
| GraFT | [GraFT: A Training-Free Framework for Spatial Reasoning in Multimodal Large Language Models via 3D Scene Graphs](https://arxiv.org/abs/2609.03892) | arXiv 2026 | — |
|  | [CabinSI: Omni-Cabin Spatial Reasoning through Explicit Visual Cognitive Maps](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/916.pdf) | ECCV 2026 | — |
| AlloEgo-VLM | [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) | arXiv 2026 | [GitHub](https://github.com/CKL9001/AlloEgo-VLM) |
| CAIRN | [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) | [NeurIPS 2026](https://openreview.net/forum?id=Xcm4VFn0nR) | [GitHub](https://github.com/OceansDepp/CAIRN) |
| EgoSG | [Graph it first! Enabling Reasoning on Long-form Egocentric Videos through Scene Graphs](https://arxiv.org/abs/2606.25842) | arXiv 2026 | — |
| CoCoSI | [CoCoSI: Collaborative Cognitive Map Construction for Spatial Intelligence](https://arxiv.org/abs/2606.10401) | arXiv 2026 | — |
| AlloSpatial | [AlloSpatial: Agentic Harness Framework for Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2606.08952) | [NeurIPS 2026](https://openreview.net/forum?id=Gu9oMaNyKv) | — |
| LASAR | [LASAR: Towards Spatio-temporal Reasoning with Latent Cognitive Map](https://arxiv.org/abs/2605.16899) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tang_LASAR_Towards_Spatio-temporal_Reasoning_with_Latent_Cognitive_Map_CVPR_2026_paper.html) | — |
| SpaceMind++ | [SpaceMind++: Toward Allocentric Cognitive Maps for Spatially Grounded Video MLLMs](https://arxiv.org/abs/2605.09449) | arXiv 2026 | — |
| Dirichlet-Energy Regularization | [Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models](https://arxiv.org/abs/2605.07148) | [NeurIPS 2026](https://openreview.net/forum?id=wSSsA6iviw) | [GitHub](https://github.com/pittisl/vlm-latent-shaping) |
| SpatialImaginer | [SpatialImaginer: Towards Adaptive Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2604.17385) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835048) | — |
| EgoMind | [EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs](https://arxiv.org/abs/2604.03318) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_EgoMind_Activating_Spatial_Cognition_through_Linguistic_Reasoning_in_MLLMs_CVPR_2026_paper.html) | [GitHub](https://github.com/Hyggge/EgoMind) |
| Cog3DMap | [Cog3DMap: Multi-View Vision-Language Reasoning with 3D Cognitive Maps](https://arxiv.org/abs/2603.23023) | arXiv 2026 | — |
| NavMind | [Mind over Space: Can Multimodal Large Language Models Mentally Navigate?](https://arxiv.org/abs/2603.21577) | arXiv 2026 | — |
| World2Mind | [World2Mind: Cognition Toolkit for Allocentric Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2603.09774) | arXiv 2026 | — |
| PARSE | [PARSE: Part-Aware Relational Spatial Modeling](https://arxiv.org/abs/2603.07704) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Bai_PARSE_Part-Aware_Relational_Spatial_Modeling_CVPR_2026_paper.html) | — |
| SSR | [SSR: Pushing the Limit of Spatial Intelligence with Structured Scene Reasoning](https://arxiv.org/abs/2603.00409) | arXiv 2026 | — |
| MosaicThinker | [MosaicThinker: On-Device Visual Spatial Reasoning for Embodied AI via Iterative Construction of Space Representation](https://arxiv.org/abs/2602.07082) | arXiv 2026 | — |
| Allocentric Perceiver | [Allocentric Perceiver: Disentangling Allocentric Reasoning from Egocentric Visual Priors via Frame Instantiation](https://arxiv.org/abs/2602.05789) | [NeurIPS 2026](https://openreview.net/forum?id=IchiIZiHVH) | — |
| Map2Thought | [Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps](https://arxiv.org/abs/2601.11442) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41205) | — |
|  | [Thinking with Blueprints: Assisting Vision-Language Models in Spatial Reasoning via Structured Object Representation](https://arxiv.org/abs/2601.01984) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41380) | — |
| EagleVision | [EagleVision: A Dual-Stage Framework with BEV-grounding-based Chain-of-Thought for Spatial Intelligence](https://arxiv.org/abs/2512.15160) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wan_EagleVision_A_Dual-Stage_Framework_with_BEV-grounding-based_Chain-of-Thought_for_Spatial_Intelligence_CVPR_2026_paper.html) | — |
| SpatialDreamer | [SpatialDreamer: Incentivizing Spatial Reasoning via Active Mental Imagery](https://arxiv.org/abs/2512.07733) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41207) | — |
| 3DThinker | [Think with 3D: Geometric Imagination Grounded Spatial Reasoning from Limited Views](https://arxiv.org/abs/2510.18632) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Think_with_3D_Geometric_Imagination_Grounded_Spatial_Reasoning_from_Limited_CVPR_2026_paper.html) | [GitHub](https://github.com/zhangquanchen/3DThinker) |
| CGMap | [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) | [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) | [GitHub](https://github.com/mll-lab-nu/MindCube) |
| CLiViS | [CLiViS: Unleashing Cognitive Map through Linguistic-Visual Synergy for Embodied Visual Reasoning](https://arxiv.org/abs/2506.17629) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_CLiViS_Unleashing_Cognitive_Map_through_Linguistic-Visual_Synergy_for_Embodied_Visual_CVPR_2026_paper.html) | [GitHub](https://github.com/Teacher-Tom/CLiViS) |

<a id="methods-2026-memory"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`06` &nbsp;Spatial Memory & Streaming Video

| Name | Title | Venue | Code |
|---|---|---|---|
| Uspace | [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) | arXiv 2026 | [GitHub](https://github.com/H-EmbodVis/Uspace) |
| LSM-VLM | [LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning](https://arxiv.org/abs/2612.30223) | arXiv 2026 | — |
| StreamReason | [StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory](https://arxiv.org/abs/2612.26331) | arXiv 2026 | — |
| LiveSpace | [LiveSpace: Online Spatial Memory and Real-Time Reasoning for Streaming Spatial Intelligence](https://arxiv.org/abs/2612.18693) | arXiv 2026 | — |
| BEEP | [Follow the BEEP: Belief over Entities for Embodied Spatial Perception](https://arxiv.org/abs/2612.14252) | arXiv 2026 | — |
| SpatialMem | [SpatialMem: Object-Level 3D Memory Boosts Spatial Understanding from Monocular Videos](https://arxiv.org/abs/2612.07511) | arXiv 2026 | — |
| AuditMap | [AuditMap: Self-Auditing Spatial Video Agents with Persistent Map](https://arxiv.org/abs/2612.00260) | arXiv 2026 | [GitHub](https://github.com/weixingW/AuditMap) |
| GeoRecall | [GeoRecall: Streaming Spatial Reasoning through Cross-Level Geometry and Historical Evidence Re-reading](https://arxiv.org/abs/2611.40597) | arXiv 2026 | — |
| RevolveVLN | [RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation](https://arxiv.org/abs/2611.35950) | arXiv 2026 | — |
| SpatialMem | [SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory](https://arxiv.org/abs/2611.25925) | arXiv 2026 | — |
| ProSpace-VLM | [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) | arXiv 2026 | [GitHub](https://github.com/shamanneo/prospace) |
| EgoClue | [EgoWitness: Benchmarking Instance-Level Spatial Memory and Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2611.25849) | arXiv 2026 | — |
| ChronoReplay | [ChronoReplay: One Answer Interface Is Not Enough for Streaming Spatial Intelligence](https://arxiv.org/abs/2610.34283) | arXiv 2026 | — |
| SpatialBrain | [SpatialBrain: Spatial Intelligence Growing from Experience](https://arxiv.org/abs/2610.29317) | arXiv 2026 | — |
| MemAct | [MemAct: Recalling the Past and Acquiring the Future for Streaming Spatial Understanding](https://arxiv.org/abs/2610.17640) | arXiv 2026 | — |
| SpaTime | [SpaTime: Streaming Vision-Language Models for Spatio-temporal Reasoning](https://arxiv.org/abs/2610.08713) | arXiv 2026 | — |
| SpaC-MEM | [Have I Scene This Before? Spatially Grounded Conversational Memory for Complex Queries in Egocentric Assistants](https://arxiv.org/abs/2610.05526) | arXiv 2026 | — |
| OCC4M | [OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation](https://arxiv.org/abs/2609.28798) | arXiv 2026 | — |
|  | [Assisted Spatial Cognition Through Vision-Language Models](https://arxiv.org/abs/2609.12747) | arXiv 2026 | — |
| Stream3D-Mem | [StreamSpatial: A Benchmark and Framework for Streaming 3D Visual-Spatial Reasoning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4616.pdf) | ECCV 2026 | — |
| SMA | [Spatial Memory Agent: Experience-Grounded Procedural Memory for Spatial Intelligence](https://arxiv.org/abs/2608.12743) | arXiv 2026 | — |
| FARM | [FARM: Find Anything using Relational Spatial Memory](https://arxiv.org/abs/2606.15476) | arXiv 2026 | — |
| DirectMe | [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) | [ICML 2026](https://openreview.net/forum?id=UfVYPA9VnD) | [GitHub](https://github.com/cocowy1/UCS-Bench) |
| SpaceVLN | [SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning](https://arxiv.org/abs/2606.08992) | arXiv 2026 | — |
| Stream3D-VLM | [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1896.pdf) | [GitHub](https://github.com/hanxunyu/Stream3D-VLM) |
| LongSpace | [LongSpace: Exploring Long-Horizon Spatial Memory from Perception to Recall in Video](https://arxiv.org/abs/2606.05677) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.227/) | — |
| Reasmory | [Reasmory: 3D Reconstruction as Explicit Memory for VLMs Spatial Reasoning](https://arxiv.org/abs/2606.00963) | arXiv 2026 | — |
| Q-GeoMem | [Q-GeoMem: Question-Guided Geometric Memory for Video Spatial Reasoning](https://arxiv.org/abs/2605.27318) | arXiv 2026 | — |
| E²-Select | [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) | arXiv 2026 | [GitHub](https://github.com/RuipingL/EgoExoMem) |
| AMF-VLM | [See, Remember, Explore: A Benchmark and Baselines for Streaming Spatial Reasoning](https://arxiv.org/abs/2603.23864) | arXiv 2026 | — |
| RenderMem | [RenderMem: Rendering as a Spatial Memory Read](https://arxiv.org/abs/2603.14669) | arXiv 2026 | — |
| RoboStream | [RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3192.pdf) | — |
| Spatial-TTT | [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10554.pdf) | [GitHub](https://github.com/THU-SI/Spatial-TTT) |
| SpatialMem | [SpatialMem: Metric-Aligned Long-Horizon Video Memory for Language Grounding and QA](https://arxiv.org/abs/2601.14895) | arXiv 2026 | — |
| VLM² | [Vision-Language Memory for Spatial Reasoning](https://arxiv.org/abs/2511.20644) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4761.pdf) | [GitHub](https://github.com/sair-lab/VLM2) |
| Cambrian-S | [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) | [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) | [GitHub](https://github.com/cambrian-mllm/cambrian-s) |

<a id="methods-2026-video"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`07` &nbsp;Motion & Spatiotemporal Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| Thinking with Spatial Evidence | [Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding](https://arxiv.org/abs/2612.17323) | arXiv 2026 | — |
| T4D | [T4D: Comprehending the Dynamic World with MLLMs](https://arxiv.org/abs/2612.07012) | arXiv 2026 | — |
| Pros4D | [Pros4D: Modeling Evolving 4D Worlds in Latent Space for Dynamic Spatial Reasoning](https://arxiv.org/abs/2611.19803) | arXiv 2026 | — |
| BEV3SR | [BEV3SR: Evidence-Aware 3D Spatial Reasoning from Video](https://arxiv.org/abs/2611.09816) | arXiv 2026 | — |
| FlowBench-Sim-Train | [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) | arXiv 2026 | [GitHub](https://github.com/liuyifan22/FlowBench) |
| Trace4D | [Trace4D: Grounded Spatiotemporal Reasoning via 4D State Sequences](https://arxiv.org/abs/2611.02759) | arXiv 2026 | — |
| GenDSR | [GenDSR: Transferring Representations from Video Generation Models for Dynamic Spatial Reasoning](https://arxiv.org/abs/2610.41314) | arXiv 2026 | — |
|  | [Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video](https://arxiv.org/abs/2610.37619) | arXiv 2026 | — |
| DynThinker | [DynThinker: Unifying Static 3D and Dynamic 4D Spatial Reasoning](https://arxiv.org/abs/2610.20598) | arXiv 2026 | — |
| ReTAC | [ReTAC: Residual Test-Time Agentic Computation for Video Spatial Reasoning](https://arxiv.org/abs/2610.16315) | arXiv 2026 | — |
| SpatialMind | [From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.04139) | arXiv 2026 | — |
| CROSS | [From Reasoning Failures to Composable Video Spatial Intelligence](https://arxiv.org/abs/2610.01999) | arXiv 2026 | — |
| SpatialWalker | [From Perception to Simulation: Unveiling and Empowering Mental Spatial Dynamics in MLLMs](https://arxiv.org/abs/2611.22541) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1497/) | — |
| EgoTSR | [EgoTSR++: Egocentric Spatiotemporal Reasoning for Task Progress Understanding](https://arxiv.org/abs/2609.31751) | arXiv 2026 | — |
| Spatial-Interactor | [Spatial-Interactor: Learning Spatial Reasoning through Interaction with the Observable Physical World](https://arxiv.org/abs/2609.23038) | arXiv 2026 | — |
| TempoVista | [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) | arXiv 2026 | [GitHub](https://github.com/InkMindSpace/Dyn-3D) |
| VoxAnchor | [VoxAnchor: Explicit Voxel-Semantic Grounding for Spatial Understanding in Videos](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7697.pdf) | ECCV 2026 | — |
| Inter-Geo | [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1518/) | [GitHub](https://github.com/ASU-Suo-Lab/Inter-3D-VQA) |
| Structured Video Prompting | [Improving Spatial-Temporal Reasoning in Video-Language Models with Structured Video Prompting](https://arxiv.org/abs/2608.28666) | arXiv 2026 | — |
| StateTrace | [StateTrace: An Object-Centric Framework for Hidden-State Spatiotemporal Reasoning in Long Videos](https://arxiv.org/abs/2608.18532) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835004) | — |
| ConsiSpace | [ConsiSpace: Learning Geometric Consistency Matters for Video Spatial Reasoning](https://arxiv.org/abs/2607.17599) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6027.pdf) | — |
| DynTrace | [DynTrace: Tracking Dynamic Object Evidence for 4D Spatio-Temporal Reasoning in MLLMs](https://arxiv.org/abs/2607.12503) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835179) | — |
| SpaceEra++ | [SpaceEra++: A Unified Framework Towards 3D Spatial Reasoning in Video](https://arxiv.org/abs/2607.01784) | arXiv 2026 | — |
| GeoVR | [Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models](https://arxiv.org/abs/2606.05833) | arXiv 2026 | — |
| ViSRA | [ViSRA: A Video-based Spatial Reasoning Agent for Multi-modal Large Language Models](https://arxiv.org/abs/2605.10106) | arXiv 2026 | — |
| 4DThinker | [4DThinker: Thinking with 4D Imagery for Dynamic Spatial Understanding](https://arxiv.org/abs/2605.05997) | arXiv 2026 | [GitHub](https://github.com/zhangquanchen/4DThinker) |
| EgoTSR | [From Perception to Planning: Evolving Ego-Centric Task-Oriented Spatiotemporal Reasoning via Curriculum Learning](https://arxiv.org/abs/2604.10517) | [ICML 2026](https://openreview.net/forum?id=QHKJhiz88q) | — |
| Holi-Spatial | [Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence](https://arxiv.org/abs/2603.07660) | [ICML 2026](https://openreview.net/forum?id=UGAP2F6FfV) | [GitHub](https://github.com/Visionary-Laboratory/Holi-Spatial) |
| Thinking with Spatial Code | [Thinking with Spatial Code for Physical-World Video Reasoning](https://arxiv.org/abs/2603.05591) | arXiv 2026 | [GitHub](https://github.com/Beckschen/spatialcode) |
| Spa3R | [Spa3R: Predictive Spatial Field Modeling for 3D Visual Reasoning](https://arxiv.org/abs/2602.21186) | arXiv 2026 | — |
| GSM | [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_Learning_to_Reason_in_4D_Dynamic_Spatial_Understanding_for_Vision_CVPR_2026_paper.html) | — |
| OCR | [Video Spatial Reasoning with Object-Centric 3D Rollout](https://arxiv.org/abs/2511.13190) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i11.37899) | — |
| PointGraph / SpatialCoT | [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) | [ICLR 2026](https://openreview.net/forum?id=6nZKT2rL0H) | [GitHub](https://github.com/qizekun/OmniSpatial) |
| GPT4Scene | [GPT4Scene: Understand 3D Scenes from Videos with Vision-Language Models](https://arxiv.org/abs/2501.01428) | [ICLR 2026](https://openreview.net/forum?id=0fib2BYc0L) | — |

<a id="methods-2026-navigation"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| OrbitVLN | [OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation](https://arxiv.org/abs/2612.34840) | arXiv 2026 | — |
| UrbanAtlas | [UrbanAtlas: An Agentic Vision-Language Model for Spatio-Temporal Reasoning in Dynamic Urban Sensing](https://arxiv.org/abs/2612.07530) | arXiv 2026 | — |
| SpatioSight | [SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.04110) | arXiv 2026 | — |
| FaT | [Frontier-as-Token: Structured Spatial Reasoning for Zero-shot Object Navigation](https://arxiv.org/abs/2611.40343) | [IROS 2026](https://doi.org/10.1109/IROS61738.2026.11777566) | — |
| FeaXDrive2 | [FeaXDrive2: Body-Scene Spatial Grounding for Feasibility-Aware Generative Driving](https://arxiv.org/abs/2611.34658) | arXiv 2026 | — |
| V2W | [From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models](https://arxiv.org/abs/2610.24676) | [NeurIPS 2026](https://openreview.net/forum?id=pCouEwaa1S) | — |
| AffordDrive3D | [AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding](https://arxiv.org/abs/2610.11060) | arXiv 2026 | — |
| AeroVerifier | [AeroVerifier: A Typed Spatial Verifier for Frozen Vision-Language Models in Aerial Visual Question Answering](https://aclanthology.org/2026.findings-emnlp.1125/) | EMNLP Findings 2026 | — |
| MV-DualVLN | [VCN-Bench: A Video-Contextualized Navigation Benchmark for Spatial Reasoning over Prior Visual Experience](https://arxiv.org/abs/2609.34687) | arXiv 2026 | — |
| Spatial-NPD | [Beyond Spatial Benchmarks: From Spatial Reasoning to Navigation](https://arxiv.org/abs/2609.29934) | arXiv 2026 | [GitHub](https://github.com/ylwhxht/Spatial-Nav) |
| HFLEX-EQA | [Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering](https://arxiv.org/abs/2609.26360) | arXiv 2026 | — |
| OmniEcho | [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) | arXiv 2026 | [GitHub](https://github.com/PKU-VaLuE-Lab/OmniEcho) |
| EgoSIS | [EgoSIS: From Factorized Visual Ego-Transitions to Motion-Canonical Spatial Evidence for UAV Reasoning](https://arxiv.org/abs/2609.08938) | arXiv 2026 | — |
| AirForesight | [AirForesight: Current-to-Future Spatial Map Imagination with Cross-Space Planning Consistency for UAV-VLN](https://arxiv.org/abs/2608.12835) | [ACM MM 2026](https://doi.org/10.1145/3767308.3836065) | — |
| SIS-Motion | [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) | [ACM MM 2026](https://doi.org/10.1145/3767308.3835635) | [GitHub](https://github.com/IntelliSensing/Self-in-Space) |
| DM-KG | [DM-KG: A Novel Method for Boosting Spatial Cognition of Vision-Language Models in Street View Imagery](https://arxiv.org/abs/2607.12319) | arXiv 2026 | — |
| SatAgent | [AeroVerse-SatAgent: UAV-Satellite Collaborative Spatial Reasoning Inspired by the Dual Visual Pathway Theory of Cognitive Neuroscience](https://arxiv.org/abs/2606.31467) | arXiv 2026 | — |
| OmniSpace | [OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs](https://arxiv.org/abs/2606.22617) | [NeurIPS 2026](https://openreview.net/forum?id=XICFVurCWx) | — |
| RoboDecision | [Extending Embodied Question Answering from Perception to Decision](https://arxiv.org/abs/2605.25813) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Gong_Extending_Embodied_Question_Answering_from_Perception_to_Decision_CVPR_2026_paper.html) | — |
| SEDualVLN | [SEDualVLN: A Spatially-Enhanced Dual-System Framework for Vision-Language Navigation](https://arxiv.org/abs/2605.17249) | arXiv 2026 | — |
| BEACON | [BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion](https://arxiv.org/abs/2603.09961) | arXiv 2026 | — |
| ViSA | [ViSA-Enhanced Aerial VLN: A Visual-Spatial Reasoning Enhanced Framework for Aerial Vision-Language Navigation](https://arxiv.org/abs/2603.08007) | arXiv 2026 | — |
| UGE | [UrbanGraphEmbeddings: Learning and Evaluating Spatially Grounded Multimodal Embeddings for Urban Science](https://arxiv.org/abs/2602.08342) | arXiv 2026 | — |
| MMP-A\* | [MMP-A\*: Multimodal Perception Enhanced Incremental Heuristic Search on Path Planning](https://arxiv.org/abs/2601.01910) | arXiv 2026 | — |
| AirSpatialBot | [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) | arXiv 2026 | [GitHub](https://github.com/VisionXLab/AirSpatialBot) |
| Sky-VLM | [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html) | [GitHub](https://github.com/linglingxiansen/SpatialSKy) |

<a id="methods-2026-robotics"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`09` &nbsp;Manipulation & Physical Interaction

| Name | Title | Venue | Code |
|---|---|---|---|
| SpaVLA | [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) | arXiv 2026 | [GitHub](https://github.com/blinleaf/SpaVLA) |
|  | [Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception](https://arxiv.org/abs/2612.04919) | arXiv 2026 | — |
| Robo3D-VLM | [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) | arXiv 2026 | [GitHub](https://github.com/MingchaoQi/Robo3D-VLM) |
| RIGID | [Relational Spatial Alignment for Vision-Language-Action Models](https://arxiv.org/abs/2610.24705) | arXiv 2026 | — |
| CosFly-VLA | [CosFly-VLA: A Spatially Aware Vision-Language-Action Model for UAV Tracking](https://arxiv.org/abs/2607.15004) | arXiv 2026 | — |
| ActiveFly | [ActiveFly-Bench: Aligning Embodied Question Answering with Vision-Language-Action for Aerial Embodied Perception](https://arxiv.org/abs/2607.10180) | arXiv 2026 | — |
| RoboSpatialBrain | [Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning](https://arxiv.org/abs/2606.31645) | arXiv 2026 | [GitHub](https://github.com/YuxiangXie2003/RoboSpatialBrain) |
| VeriSpace | [VeriSpace: Spatially Grounded Action Verification for Vision-Language-Action Models](https://arxiv.org/abs/2606.10568) | arXiv 2026 | — |
| SG-CoR | [Seeing Together: Multi-Robot Cooperative Egocentric Spatial Reasoning with Multimodal Large Language Models](https://arxiv.org/abs/2605.18431) | [NeurIPS 2026](https://openreview.net/forum?id=9LAZdtxn3n) | — |
| AssemLM | [AssemLM: A Spatial Reasoning Multimodal Large Language Model for Robotic Assembly](https://arxiv.org/abs/2604.08983) | arXiv 2026 | — |
|  | [HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models](https://arxiv.org/abs/2603.26362) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sayem_HandVQA_Diagnosing_and_Improving_Fine-Grained_Spatial_Reasoning_about_Hands_in_CVPR_2026_paper.html) | [GitHub](https://github.com/kcsayem/handvqa) |
| ArtLLM | [ArtLLM: Generating Articulated Assets via 3D LLM](https://arxiv.org/abs/2603.01142) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_ArtLLM_Generating_Articulated_Assets_via_3D_LLM_CVPR_2026_paper.html) | [GitHub](https://github.com/AuthorityWang/ArtLLM) |
| RoboTracer | [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1304.pdf) | [GitHub](https://github.com/Zhoues/RoboTracer) |

<a id="methods-2026-diagrams"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| TuringSpace | [TuringSpace: Grounding Spatial Intelligence in Action with Interactive CAPTCHAs](https://arxiv.org/abs/2611.25387) | arXiv 2026 | — |
| SpatialBlock | [SpatialBlock: Enhancing Spatial Intelligence in LVLMs via Synthetic Block-Stacking Problem](https://arxiv.org/abs/2609.07064) | arXiv 2026 | [GitHub](https://github.com/rsoohyun/SpatialBlock) |
|  | [Is Visual Prompting All You Need? Studying VLM Spatial Reasoning under Progressive Visual Scaffolds](https://arxiv.org/abs/2608.21170) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.2397/) | — |
| Swap-DPO | [It's Time to Get It Right: Improving Analog Clock Reading and Clock-Hand Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2603.08011) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41436) | — |
| CVP | [CVP: Central-Peripheral Vision-Inspired Multimodal Model for Spatial Reasoning](https://arxiv.org/abs/2512.08135) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/601) | — |
|  | [Reasoning under Vision: Understanding Visual-Spatial Cognition in Vision-Language Models for CAPTCHA](https://arxiv.org/abs/2510.06067) | [AACL Findings 2026](https://aclanthology.org/2026.findings-aacl.43/) | — |
| Visual Jigsaw | [Visual Jigsaw Post-Training Improves MLLMs](https://arxiv.org/abs/2509.25190) | [ICLR 2026](https://openreview.net/forum?id=tBf2SUzfZw) | [GitHub](https://github.com/penghao-wu/visual_jigsaw) |
| GUI-Cursor | [Learning GUI Grounding with Spatial Reasoning from Visual Feedback](https://arxiv.org/abs/2509.21552) | [ICML 2026](https://openreview.net/forum?id=dqmt0Yd4rc) | — |
| GeoMetric | [Math Blind: Failures in Diagram Understanding Undermine Reasoning in MLLMs](https://arxiv.org/abs/2503.20745) | [ICLR 2026](https://openreview.net/forum?id=RtvmTxdQV9) | — |

<a id="methods-2026-cartography"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| MapVLM | [MapVLM: Hierarchical Map Understanding from Spatial Perception to Route-Level Reasoning](https://arxiv.org/abs/2612.10468) | arXiv 2026 | — |
| GeoVec-VLM | [Geospatial Vector Geometry as a Native Spatial Modality for Vision-Language Models](https://arxiv.org/abs/2610.16769) | arXiv 2026 | — |
| GRDisaster | [Decoding the Disaster: Multi-Task Geospatial Reasoning with Vision-Language Models and Crowdsourced Imagery for Disaster Mapping](https://arxiv.org/abs/2610.00302) | arXiv 2026 | — |

<a id="methods-2026-tools"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`13` &nbsp;Prompting, Programs & Tool Use

| Name | Title | Venue | Code |
|---|---|---|---|
| Re3D | [Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos](https://arxiv.org/abs/2612.39166) | arXiv 2026 | — |
| RayCode | [RayCode: Thinking with Rays for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2612.37097) | arXiv 2026 | — |
| SpaDAG | [SpaDAG: Planning and Learning with Checkable Task Graphs for Spatial Reasoning](https://arxiv.org/abs/2612.09018) | arXiv 2026 | — |
| SCoRE | [Hit or Miss? Synthetic In-Context Demonstrations for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.07901) | arXiv 2026 | [GitHub](https://github.com/lavi-unibg/synthetic-in-context-learning) |
| SpatialDarwin | [SpatialDarwin: Harness Evolution for Spatial Reasoning](https://arxiv.org/abs/2612.04338) | arXiv 2026 | — |
| SpatialPaw | [SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents](https://arxiv.org/abs/2612.02447) | arXiv 2026 | [GitHub](https://github.com/cvlab-kaist/SpatialPaw) |
| SpatialCraft | [SpatialCraft: Evolving Procedural Intelligence from Experience and Skills for Spatial Reasoning Agents](https://arxiv.org/abs/2611.31475) | arXiv 2026 | — |
| Space-X | [Space-X: Self-Evolving Spatial Agents Weaving Clues into Evidence Chains](https://arxiv.org/abs/2611.24004) | arXiv 2026 | — |
| SpaceMCP | [SpaceMCP: Vision Language Model Spatial Reasoning via Model Context Protocol](https://arxiv.org/abs/2611.15680) | arXiv 2026 | — |
| Spatial Harness | [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) | [NeurIPS 2026](https://openreview.net/forum?id=L6id31iRwA) | [GitHub](https://github.com/tmlr-group/Spatial-Harness) |
| PEPS | [Parse Before You Execute: Efficient Tool-Integrated Spatial Reasoning Agents with Executable Primitives](https://arxiv.org/abs/2610.41389) | arXiv 2026 | — |
| VoxProg | [VoxProg: 3D Spatial Reasoning through Voxel Programming](https://arxiv.org/abs/2610.30127) | arXiv 2026 | — |
| S-Agent 2.0 | [S-Agent 2.0: Spatial Reasoning with a General Coding Agent](https://arxiv.org/abs/2610.28354) | arXiv 2026 | — |
| DeSpatial | [DeSpatial: The devil of Agentic Spatial Reasoning Lies in 3D Itself](https://arxiv.org/abs/2610.20990) | arXiv 2026 | — |
| HiMeco | [Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence](https://arxiv.org/abs/2610.20312) | arXiv 2026 | — |
| EvoSpatial | [EvoSpatial: Experience-Driven Skill and Tool Evolution for Spatial Reasoning Agents](https://arxiv.org/abs/2610.16679) | arXiv 2026 | — |
| CityToolVQA | [CityToolVQA: Tool-Augmented Visual Question Answering for 3D Spatial Cognition in Urban Low-Altitude Environments](https://arxiv.org/abs/2609.32427) | arXiv 2026 | — |
|  | [Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models](https://arxiv.org/abs/2609.29073) | arXiv 2026 | — |
| NeSy-Spatial | [Self-Evolving Neuro-Symbolic Skills for Tool-Augmented Spatial Reasoning](https://arxiv.org/abs/2608.07955) | arXiv 2026 | — |
| SEG + SERA | [Trace, Verify, and Correct: A Training-Free Framework for Spatial Reasoning in Multimodal LLMs](https://arxiv.org/abs/2608.04759) | arXiv 2026 | — |
| SpatialCLI | [SpatialCLI: Learning to Reason With Spatial Tools, Then Without Them](https://arxiv.org/abs/2607.27703) | arXiv 2026 | — |
| SATURN | [SATURN: Symbolic Spatial Reasoning for Multi-Perspective Grounding](https://arxiv.org/abs/2606.22694) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2475/) | — |
| S-Agent | [S-Agent: Spatial Tool-Use Elicits Reasoning for Spatial Intelligence](https://arxiv.org/abs/2606.20515) | arXiv 2026 | — |
| SpatialClaw | [SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning](https://arxiv.org/abs/2606.13673) | [NeurIPS 2026](https://openreview.net/forum?id=tHCYfFr3sR) | — |
| PERIA | [Perceive, Interact, Reason: Building Tool-Augmented Visual Agents for Spatial Reasoning](https://arxiv.org/abs/2606.12830) | [NeurIPS 2026](https://openreview.net/forum?id=BlPie2QVxk) | — |
| Skill-3D | [Skill-3D: Evolving Scene-Aware Skills for Agentic 3D Spatial Reasoning](https://arxiv.org/abs/2606.07436) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.203/) | — |
| SpatioRoute | [SPATIOROUTE: Dynamic Prompt Routing for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2605.18209) | arXiv 2026 | — |
| Flame3D | [Flame3D: Zero-shot Compositional Reasoning of 3D Scenes with Agentic Language Models](https://arxiv.org/abs/2605.09218) | arXiv 2026 | — |
| SpatiO | [SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning](https://arxiv.org/abs/2604.21190) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9786.pdf) | [GitHub](https://github.com/CY-H1329/SpatiO) |
| LAST | [LAST: Leveraging Tools as Hints to Enhance Spatial Reasoning for Multimodal Large Language Models](https://arxiv.org/abs/2604.09712) | arXiv 2026 | — |
| TRACE | [Unleashing Spatial Reasoning in Multimodal Large Language Models via Textual Representation Guided Reasoning](https://arxiv.org/abs/2603.23404) | [ACL 2026](https://aclanthology.org/2026.acl-long.620/) | — |
| pySpatial | [pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2603.00905) | [ICLR 2026](https://openreview.net/forum?id=yv15C8ql24) | — |
| SCoT | [Spatial Chain-of-Thought: Bridging Understanding and Generation Models for Spatial Reasoning Generation](https://arxiv.org/abs/2602.11980) | arXiv 2026 | — |
| Think3D | [Think3D: Thinking with Space for Spatial Reasoning](https://arxiv.org/abs/2601.13029) | arXiv 2026 | [GitHub](https://github.com/zhangzaibin/spagent) |
| TVP | [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934) | [ICLR 2026](https://openreview.net/forum?id=XCW1l9qcxy) | [GitHub](https://github.com/transductive-visualprogram/tvp) |
| SpatialVTS | [Enhancing Spatial Reasoning through Visual and Textual Thinking](https://arxiv.org/abs/2507.20529) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i28.39514) | — |
| SpatialAgent | [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SpatialScore_Towards_Comprehensive_Evaluation_for_Spatial_Intelligence_CVPR_2026_paper.html) | [GitHub](https://github.com/haoningwu3639/SpatialScore) |

<a id="methods-2026-learning"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`14` &nbsp;Training Data & Supervision

| Name | Title | Venue | Code |
|---|---|---|---|
|  | [Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention](https://arxiv.org/abs/2612.08398) | arXiv 2026 | — |
| Diffusion Thinking | [Diffusion Thinking for Fast Long-Form Spatial Reasoning in Vision--Language Models](https://openreview.net/forum?id=lBRcoVJDrO) | NeurIPS 2026 | — |
| USI-Brain | [USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling](https://arxiv.org/abs/2611.06040) | arXiv 2026 | — |
| OSS | [Seeing, Saying, but Not Using: From Reportable Spatial Facts to Usable States in Multimodal Large Language Models](https://arxiv.org/abs/2610.02876) | arXiv 2026 | — |
| Uruqi | [Uruqi: Learning Spatial Cognition from Visual Experience](https://arxiv.org/abs/2609.39195) | arXiv 2026 | — |
| ChainSpace | [ChainSpace: A Chained-Reasoning Paradigm for Spatial Intelligence](https://arxiv.org/abs/2608.15788) | [NeurIPS 2026](https://openreview.net/forum?id=kcBg1aX6Gx) | — |
| ConVLM | [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/abs/2607.21722) | arXiv 2026 | — |
| ScAle | [ScAle: Attention Head Scaling as a Minimal Adapter for Spatial Reasoning in Vision Language Models](https://arxiv.org/abs/2606.29579) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8221.pdf) | — |
| Ouroboros-Spatial | [Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning](https://arxiv.org/abs/2606.11719) | arXiv 2026 | — |
| JoyAI-Image | [JoyAI-Image: Awaking Spatial Intelligence in Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2605.04128) | arXiv 2026 | [GitHub](https://github.com/jd-opensource/JoyAI-Image) |
| OpenSpatial | [OpenSpatial: A Principled Data Engine for Empowering Spatial Intelligence](https://arxiv.org/abs/2604.07296) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6992.pdf) | [GitHub](https://github.com/VINHYU/OpenSpatial) |
| SceneVerse++ | [Lifting Unlabeled Internet-level Data for 3D Scene Understanding](https://arxiv.org/abs/2604.01907) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Lifting_Unlabeled_Internet-level_Data_for_3D_Scene_Understanding_CVPR_2026_paper.html) | — |
| SHA | [Attention in Space: Functional Roles of VLM Heads for Spatial Reasoning](https://arxiv.org/abs/2603.20662) | arXiv 2026 | — |
| MetricAnything | [MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources](https://arxiv.org/abs/2601.22054) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7476.pdf) | [GitHub](https://github.com/metric-anything/metric-anything) |
| SPRITE | [Scaling Spatial Reasoning in MLLMs through Programmatic Data Synthesis](https://arxiv.org/abs/2512.16237) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41410) | — |
| BabyVLM-V2 | [BabyVLM-V2: Toward Developmentally Grounded Pretraining and Benchmarking of Vision Foundation Models](https://arxiv.org/abs/2512.10932) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_BabyVLM-V2_Toward_Developmentally_Grounded_Pretraining_and_Benchmarking_of_Vision_Foundation_CVPR_2026_paper.html) | — |
| COOPER | [COOPER: A Unified Model for Cooperative Perception and Reasoning in Spatial Intelligence](https://arxiv.org/abs/2512.04563) | [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41394) | — |
| SenseNova-SI | [Scaling Spatial Intelligence with Multimodal Foundation Models](https://arxiv.org/abs/2511.13719) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cai_Scaling_Spatial_Intelligence_with_Multimodal_Foundation_Models_CVPR_2026_paper.html) | [GitHub](https://github.com/OpenSenseNova/SenseNova-SI) |
| VST | [Visual Spatial Tuning](https://arxiv.org/abs/2511.05491) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7020.pdf) | — |
| SpatialLadder | [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) | [ICLR 2026](https://openreview.net/forum?id=KtrFXlvgrK) | [GitHub](https://github.com/ZJU-REAL/SpatialLadder) |
| InternSpatial | [InternSpatial: A Comprehensive Dataset for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2506.18385) | [ICLR 2026](https://openreview.net/forum?id=L6bEitSMeu) | — |

<a id="methods-2026-reward"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`15` &nbsp;Reinforcement Learning & Preference Optimization

| Name | Title | Venue | Code |
|---|---|---|---|
| SPARK | [SPARK: Path-Aware Experiential Self-Evolution for VLMs Spatiotemporal Reasoning](https://arxiv.org/abs/2612.03226) | [NeurIPS 2026](https://openreview.net/forum?id=dTAuerzEJF) | — |
| MASIR | [From Space to Math: Teaching MLLMs to Abstract Spatial Reasoning as Mathematics](https://arxiv.org/abs/2611.37699) | arXiv 2026 | — |
| Spatial-Zero | [Spatial-Zero: Self-Evolving Spatial Reasoning in Vision-Language Models from Zero Data](https://arxiv.org/abs/2611.30424) | arXiv 2026 | [GitHub](https://github.com/YutongLi2024/Spatial-Zero) |
| FARON | [Spatial Query Execution as Verifiable Rewards for Multi-step Spatial Reasoning](https://arxiv.org/abs/2611.26787) | arXiv 2026 | — |
| MGCA | [Depth as Verifiable Geometric Feedback: Enhancing Spatial Reasoning in Multimodal Large Language Models](https://aclanthology.org/2026.findings-emnlp.2206/) | EMNLP Findings 2026 | — |
| SpatialCORE | [SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision--Language Models](https://arxiv.org/abs/2609.38716) | arXiv 2026 | [GitHub](https://github.com/rafiibnsultan/SpatialCORE) |
| FactoSR | [Unfold The World: Factorize 4D Properties in Reinforcing Spatial Reasoning](https://arxiv.org/abs/2609.03729) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/73.pdf) | — |
| SCOUT | [SCOUT: Unlocking Enhanced Spatial Reasoning via Structured Chain-of-Thought and Multi-Objective Process Reward](https://arxiv.org/abs/2608.12220) | arXiv 2026 | — |
|  | [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/abs/2607.22864) | [NeurIPS 2026](https://openreview.net/forum?id=YQbS1ro7SL) | — |
| LenGuard-GPC | [LenGuard-GPC: Length Guarding with Guided-Prompt Consistency for Spatial Reasoning Reinforcement Learning](https://arxiv.org/abs/2607.17243) | arXiv 2026 | — |
| MentalThink | [MentalThink: Shaping Thoughts in Mental SVG World](https://arxiv.org/abs/2607.03530) | arXiv 2026 | — |
| OmniView-Space | [OmniView-Space: Reinforcing Spatial Reasoning via Multi-Perspective Spatial Mapping](https://arxiv.org/abs/2607.00881) | arXiv 2026 | — |
| E-ViC | [E-ViC: Reasoning Beyond Text via Embodied Visual Chain for Spatial Intelligence](https://aclanthology.org/2026.acl-long.1870/) | ACL 2026 | — |
| DR-MV3D | [Dense Reward for Multi-View 3D Reasoning with Global Maps and Local Views](https://arxiv.org/abs/2606.23557) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9504.pdf) | — |
| SR-REAL | [Reinforcing Dual-Path Reasoning in Spatial Vision Language Models](https://arxiv.org/abs/2606.17539) | arXiv 2026 | — |
| SVoT | [SVoT: State-aware Visualization-of-Thought for Spatial Reasoning via Reinforcement Learning](https://arxiv.org/abs/2606.11770) | [NeurIPS 2026](https://openreview.net/forum?id=iEEi07lQqo) | — |
| SAC | [Active Exploring like a Pigeon: Reinforcing Spatial Reasoning via Agentic Vision-Language Models](https://arxiv.org/abs/2606.02459) | [ICML 2026](https://openreview.net/forum?id=pxN9ZXdBhV) | — |
| ProSR | [ProSR: Process-Shaped Spatial Reasoning for Reliable Chain-of-Thought in VLMs](https://arxiv.org/abs/2605.25524) | arXiv 2026 | — |
| CRPO | [Learning Spatiotemporal Sensitivity in Video LLMs via Counterfactual Reinforcement Learning](https://arxiv.org/abs/2605.21988) | arXiv 2026 | — |
| SAGE | [Self-Evolving Spatial Reasoning in Vision Language Models via Geometric Logic Consistency](https://arxiv.org/abs/2605.18162) | arXiv 2026 | — |
| SpatialEvo | [SpatialEvo: Self-Evolving Spatial Intelligence via Deterministic Geometric Environments](https://arxiv.org/abs/2604.14144) | arXiv 2026 | — |
| FGRPO | [Faithful GRPO: Improving Visual Spatial Reasoning in Multimodal Language Models via Constrained Policy Optimization](https://arxiv.org/abs/2604.08476) | arXiv 2026 | — |
| CoRL | [Ego to World: Collaborative Spatial Reasoning in Embodied Systems via Reinforcement Learning](https://arxiv.org/abs/2603.14811) | arXiv 2026 | — |
| MM-CoT | [Perception-Aware Multimodal Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2603.06985) | arXiv 2026 | — |
| 3D-RFT | [3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding](https://arxiv.org/abs/2603.04976) | [ICML 2026](https://openreview.net/forum?id=t6h8LhOupF) | — |
| ACE-Brain-0 | [ACE-Brain-0: Spatial Intelligence as a Shared Scaffold for Universal Embodiments](https://arxiv.org/abs/2603.03198) | arXiv 2026 | — |
| GRPO-Balanced | [PanoEnv: Exploring 3D Spatial Intelligence in Panoramic Environments with Reinforcement Learning](https://arxiv.org/abs/2602.21992) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_PanoEnv_Exploring_3D_Spatial_Intelligence_in_Panoramic_Environments_with_Reinforcement_CVPR_2026_paper.html) | — |
| RL-RIG | [RL-RIG: A Generative Spatial Reasoner via Intrinsic Reflection](https://arxiv.org/abs/2602.19974) | arXiv 2026 | — |
| CamReasoner | [CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning](https://arxiv.org/abs/2602.00181) | arXiv 2026 | — |
| AP-GRPO | [Smooth Operator: Smooth Verifiable Reward Activates Spatial Reasoning Ability of Vision-Language Model](https://arxiv.org/abs/2601.07695) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1660/) | — |
| SpaceTools | [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://arxiv.org/abs/2512.04069) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_SpaceTools_Tool-Augmented_Spatial_Reasoning_via_Double_Interactive_RL_CVPR_2026_paper.html) | [GitHub](https://github.com/spacetools/SpaceTools) |
| Spatial-SSRL | [Spatial-SSRL: Enhancing Spatial Understanding via Self-Supervised Reinforcement Learning](https://arxiv.org/abs/2510.27606) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Spatial-SSRL_Enhancing_Spatial_Understanding_via_Self-Supervised_Reinforcement_Learning_CVPR_2026_paper.html) | [GitHub](https://github.com/InternLM/Spatial-SSRL) |
| RewardMap | [RewardMap: Tackling Sparse Rewards in Fine-grained Visual Reasoning via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2510.02240) | [ICLR 2026](https://openreview.net/forum?id=iRVbPxHNrX) | [GitHub](https://github.com/fscdc/RewardMap) |
| VideoAnchor | [VideoAnchor: Reinforcing Subspace-Structured Visual Cues for Coherent Visual-Spatial Reasoning](https://arxiv.org/abs/2509.25151) | [ICLR 2026](https://openreview.net/forum?id=2JLPQbHABc) | [GitHub](https://github.com/feufhd/VideoAnchor) |
| SIFThinker | [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259) | [AAAI 2026](https://doi.org/10.1609/aaai.v40i25.39178) | [GitHub](https://github.com/bytedance/SIFThinker) |
| MetaSpatial | [MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse](https://arxiv.org/abs/2503.18470) | [ICLR 2026](https://openreview.net/forum?id=EdQzLC0Zra) | [GitHub](https://github.com/PzySeere/MetaSpatial) |
| ST-R1 | [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) | [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/792) | [GitHub](https://github.com/WPR001/Ego-ST) |

<a id="methods-2026-distillation"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`16` &nbsp;Knowledge Distillation

| Name | Title | Venue | Code |
|---|---|---|---|
| GenesisPi | [GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning](https://arxiv.org/abs/2612.05871) | arXiv 2026 | — |
| LSR | [Latent Spatial Reasoning: Building Innate 3D Awareness via Latent-Space Distillation](https://openreview.net/forum?id=GYKRmOVktq) | NeurIPS 2026 | — |
| CT-OPSD | [CST-Bench: Benchmarking Counterfactual Spatial Transition Reasoning with Causal Transition On-Policy Self-Distillation](https://arxiv.org/abs/2611.07541) | arXiv 2026 | — |
| GPD | [Distilling Routed 3D Privilege for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12355) | arXiv 2026 | [GitHub](https://github.com/ZJU-REAL/GPD) |
| SpatialOPSD | [SpatialOPSD: Self-Distilling Spatial Intelligence from Verified Coding Agent Traces](https://arxiv.org/abs/2610.11366) | arXiv 2026 | — |
| Spatial-OPSD | [Spatial-OPSD: Self-Improving Spatial Reasoning via Label-Free Self-Distillation](https://arxiv.org/abs/2609.37055) | arXiv 2026 | [GitHub](https://github.com/vermouth599/Spatial-OPSD) |
| MVRD | [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) | [NeurIPS 2026](https://openreview.net/forum?id=VZx7BlptSD) | [GitHub](https://github.com/kietngt00/MVRD) |
|  | [Distill What RGB Can Recover: Privileged 3D Evidence for RGB-Only Vision-Language Models](https://arxiv.org/abs/2608.00110) | arXiv 2026 | — |
| PseudoGD | [PseudoGD: Enhancing Spatial Reasoning in Vision-Language Models through Pseudo Geometric Knowledge Distillation](https://aclanthology.org/2026.findings-acl.1539/) | ACL Findings 2026 | — |
| APEIRIA | [Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs](https://arxiv.org/abs/2606.01215) | [ICML 2026](https://openreview.net/forum?id=Q3M37WtXsW) | [GitHub](https://github.com/oceanflowlab/APEIRIA) |
| Hidden CoT | [Distilling 3D Spatial Reasoning into a Lightweight Vision-Language Model with CoT](https://arxiv.org/abs/2605.09719) | arXiv 2026 | — |
| World2VLM | [World2VLM: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning](https://arxiv.org/abs/2604.26934) | arXiv 2026 | [GitHub](https://github.com/WanyueZhang-ai/World2VLM) |

<a id="methods-2026-compression"></a>

#### <a href="#methods-2026"><img align="right" alt="2026 Methods" src="assets/methods-2026-en.svg" height="22"></a>`17` &nbsp;Frame Selection & Token Compression

| Name | Title | Venue | Code |
|---|---|---|---|
| PlanePruner | [PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning](https://arxiv.org/abs/2612.40503) | arXiv 2026 | — |
| SceneCompiler | [SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos](https://arxiv.org/abs/2612.26210) | arXiv 2026 | — |
| Spatial-VCD | [Smart Laziness Makes Efficient Spatial Intelligence: Exploring View Compensation for Spatial MLLMs](https://arxiv.org/abs/2612.19776) | arXiv 2026 | — |
| Q3DPress | [From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs](https://arxiv.org/abs/2612.18487) | arXiv 2026 | [GitHub](https://github.com/qiaomu0516/Q3DPress) |
| GeoZip | [Latent Geometry Compression for Spatially Intelligent Multimodal LLMs](https://arxiv.org/abs/2612.15037) | arXiv 2026 | — |
| SMVP | [SMVP: Multi-View Visual Token Pruning for Accelerating Vision-Language Spatial Understanding](https://arxiv.org/abs/2612.06846) | arXiv 2026 | — |
| Cambrian-BEV | [Thinking from Above: Efficient Spatial Reasoning with Bird's-Eye-View Visual Tokens](https://arxiv.org/abs/2610.22700) | arXiv 2026 | — |
| CoverPrune | [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/abs/2608.13226) | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9631.pdf) | [GitHub](https://github.com/Brucess/CoverPrune) |
| ByDeWay-V2 | [Explainable and Resource-Efficient Spatial Reasoning in Multimodal LLMs for Decision-Critical Applications](https://arxiv.org/abs/2607.27145) | arXiv 2026 | — |
|  | [Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering](https://arxiv.org/abs/2607.04079) | arXiv 2026 | — |
| KeyVT | [Zero-Shot 3D Question Answering via Hierarchical View-to-Token Transportation](https://arxiv.org/abs/2606.03100) | [ICML 2026](https://openreview.net/forum?id=Tg9q3RHCdM) | — |
| EventPrune (ECP) | [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) | [NeurIPS 2026](https://openreview.net/forum?id=XyYCbuAP7m) | [GitHub](https://github.com/Ma-Potter/EventPrune) |
| CAPruner | [CAPruner: Conceptual-Adjacent Scene Graph Pruner for Enhancing 3D Spatial Reasoning of Large Language Models](https://arxiv.org/abs/2606.07529) | [ACL 2026](https://aclanthology.org/2026.acl-long.23/) | [GitHub](https://github.com/fz-zsl/CAPruner) |
| DARE | [Efficient Multimodal Spatial Reasoning via Dynamic and Asymmetric Routing](https://openreview.net/forum?id=BQASoLmREU) | ICLR 2026 | — |
| MSSR | [Pursuing Minimal Sufficiency in Spatial Reasoning](https://arxiv.org/abs/2510.16688) | [ICLR 2026](https://openreview.net/forum?id=bZAKJwyn1n) | [GitHub](https://github.com/gyj155/mssr) |

[↑ Back to index](#index)

## 2025

<a id="benchmarks-2025"></a>

### <img src="assets/benchmarks.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Benchmarks

<a id="benchmarks-2025-ability"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`01` &nbsp;General Spatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialTree-Bench | [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) | arXiv 2025 | [GitHub](https://github.com/ByteDance-Seed/SpatialTree) |
| SIBench | [How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective](https://arxiv.org/abs/2509.18905) | arXiv 2025 | [GitHub](https://github.com/song2yu/SIBench-VSR) |
| RocketScience | [Understanding Space Is Rocket Science -- Only Top Reasoning Models Can Solve Spatial Understanding Tasks](https://arxiv.org/abs/2509.02175) | arXiv 2025 | [GitHub](https://github.com/nilshoehing/rocketscience) |
| EASI | [Holistic Evaluation of Multimodal LLMs on Spatial Intelligence](https://arxiv.org/abs/2508.13142) | arXiv 2025 | [GitHub](https://github.com/EvolvingLMMs-Lab/EASI) |
| MIRAGE | [MIRAGE: A Multi-modal Benchmark for Spatial Perception, Reasoning, and Intelligence](https://arxiv.org/abs/2505.10604) | arXiv 2025 | — |
| SITE | [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2422) | [GitHub](https://github.com/wenqi-wang20/SITE-Bench) |
| SPAR-Bench | [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) | [NeurIPS 2025](https://openreview.net/forum?id=GzgPleFl8f) | [GitHub](https://github.com/LogosIntelligenceLab/SPAR) |
| SRBench | [Mind the Gap: Benchmarking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19707) | arXiv 2025 | [GitHub](https://github.com/stogiannidis/srbench) |
| BSA | [Defining and Evaluating Visual Language Models' Basic Spatial Abilities: A Perspective from Psychometrics](https://arxiv.org/abs/2502.11859) | [ACL 2025](https://aclanthology.org/2025.acl-long.567/) | [GitHub](https://github.com/EmbodiedCity/BasicSpatialAbility.code) |
| PhysBench | [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411) | [ICLR 2025](https://openreview.net/forum?id=2025-Oral--3-e73f2549) | — |
| SPHERE | [SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation](https://arxiv.org/abs/2412.12693) | [ACL 2025](https://aclanthology.org/2025.acl-long.568/) | [GitHub](https://github.com/zwenyu/SPHERE-VLM) |

<a id="benchmarks-2025-grounding"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
|  | [C2F-Space: Coarse-to-Fine Space Grounding for Spatial Instructions using Vision-Language Models](https://arxiv.org/abs/2511.15333) | arXiv 2025 | — |
|  | [Spatial Reasoning in Foundation Models: Benchmarking Object-Centric Spatial Understanding](https://arxiv.org/abs/2509.21922) | arXiv 2025 | — |
| RynnEC-Bench | [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) | arXiv 2025 | [GitHub](https://github.com/alibaba-damo-academy/RynnEC) |
| O-Bench | [Beyond the Visible: Benchmarking and Improving Occlusion Perception in Multimodal Large Language Models](https://arxiv.org/abs/2508.04059) | arXiv 2025 | — |
| LRR-Bench | [LRR-Bench: Left, Right or Rotate? Vision-Language models Still Struggle With Spatial Understanding Tasks](https://arxiv.org/abs/2507.20174) | arXiv 2025 | — |
| GeoEval3D | [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2563) | [GitHub](https://github.com/snskysk/GeoProg3D) |
| 3D ReasonSeg | [Enhancing Spatial Reasoning in Multimodal Large Language Models through Reasoning-based Segmentation](https://arxiv.org/abs/2506.23120) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2398) | — |
| Anywhere3D-Bench | [From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes](https://arxiv.org/abs/2506.04897) | [NeurIPS 2025](https://openreview.net/forum?id=Kzj3nBorD8) | — |
| SpatialMQA | [Can Multimodal Large Language Models Understand Spatial Relations?](https://arxiv.org/abs/2505.19015) | [ACL 2025](https://aclanthology.org/2025.acl-long.31/) | — |
| CAPTURe | [CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting](https://arxiv.org/abs/2504.15485) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1508) | [GitHub](https://github.com/atinpothiraj/CAPTURe) |
| ScanReQA | [The Point, the Vision and the Text: Does Point Cloud Boost Spatial Reasoning of Large Language Models? A Bias-Controlled Study](https://arxiv.org/abs/2504.04540) | arXiv 2025 | [GitHub](https://github.com/EmbodiedCity/ScanReQA.code) |
| VSR (Test-G / Test-S) | [Expand VSR Benchmark for VLLM to Expertize in Spatial Rules](https://arxiv.org/abs/2412.18224) | [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32945) | — |

<a id="benchmarks-2025-geometry"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| H²U3D | [Think, Then Look: Active Spatial Reasoning for House-Scale 3D Scene Understanding](https://arxiv.org/abs/2512.03284) | arXiv 2025 | — |
| MSMU-Bench | [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) | [NeurIPS 2025](https://openreview.net/forum?id=PRCizVyL1K) | [GitHub](https://github.com/cpystan/SD-VLM) |
| GeoPQA | [GeoPQA: Bridging the Visual Perception Gap in MLLMs for Geometric Reasoning](https://arxiv.org/abs/2509.17437) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.1400/) | — |
| MODEL | [Spatial 3D-LLM: Exploring Spatial Awareness in 3D Vision-Language Models](https://arxiv.org/abs/2507.16524) | ICME 2025 | — |
| SURPRISE3D | [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781) | [NeurIPS 2025](https://openreview.net/forum?id=JaOcuRbglz) | [GitHub](https://github.com/liziwennba/SURPRISE3D) |
| 3D-Visual-Illusion | [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) | [NeurIPS 2025](https://openreview.net/forum?id=uHGG3s0XyZ) | [GitHub](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation) |
| SSRBench | [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) | [NeurIPS 2025](https://openreview.net/forum?id=SOc0tHCewe) | [GitHub](https://github.com/yliu-cs/SSR) |
| LVSQA | [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) | arXiv 2025 | [GitHub](https://github.com/dktpt44/ChatMap) |
| CA-VQA | [MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs](https://arxiv.org/abs/2503.13111) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2320) | — |
| Open3D-VQA | [Open3D-VQA: A Benchmark for Comprehensive Spatial Reasoning with Multimodal Large Language Model in Open Space](https://arxiv.org/abs/2503.11094) | arXiv 2025 | [GitHub](https://github.com/EmbodiedCity/Open3D-VQA.code) |
| Omni3D-Bench | [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Marsili_Visual_Agentic_AI_for_Spatial_Reasoning_with_a_Dynamic_API_CVPR_2025_paper.html) | [GitHub](https://github.com/damianomarsili/VADAR) |
| 3DSRBench | [3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark](https://arxiv.org/abs/2412.07825) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1723) | — |
| XR-Scene | [LSceneLLM: Enhancing Large 3D Scene Understanding Using Adaptive Visual Preferences](https://arxiv.org/abs/2412.01292) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhi_LSceneLLM_Enhancing_Large_3D_Scene_Understanding_Using_Adaptive_Visual_Preferences_CVPR_2025_paper.html) | — |

<a id="benchmarks-2025-views"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialMosaic-Bench | [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) | arXiv 2025 | [GitHub](https://github.com/Kanghee-Lee/SpatialMosaic-project) |
| CrossPoint-Bench | [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) | arXiv 2025 | [GitHub](https://github.com/WangYipu2002/CrossPoint) |
| REM | [REM: Evaluating LLM Embodied Spatial Reasoning through Multi-Frame Trajectories](https://arxiv.org/abs/2512.00736) | [COLM 2025](https://openreview.net/pdf/f0632dcb2d7ef41f07f0cf67492a41d5a8622c95.pdf) | — |
| MV-ScanQA | [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) | [ACM MM 2025](https://doi.org/10.1145/3746027.3758244) | [GitHub](https://github.com/matthewdm0816/MVScanQA) |
| Disjoint-3DQA | [Out of Sight, Not Out of Context? Egocentric Spatial Reasoning in VLMs Across Disjoint Frames](https://arxiv.org/abs/2505.24257) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.816/) | — |
| MMPerspective | [MMPerspective: Do MLLMs Understand Perspective? A Comprehensive Benchmark for Perspective Perception, Reasoning, and Robustness](https://arxiv.org/abs/2505.20426) | [NeurIPS 2025](https://openreview.net/forum?id=VkuNZHv1fe) | — |
| CoSpace | [CoSpace: Benchmarking Continuous Space Perception Ability for Vision-Language Models](https://arxiv.org/abs/2503.14161) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_CoSpace_Benchmarking_Continuous_Space_Perception_Ability_for_Vision-Language_Models_CVPR_2025_paper.html) | — |
| EgoOrientBench | [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_Is_Right_Right_Enhancing_Object_Orientation_Understanding_in_Multimodal_Large_CVPR_2025_paper.html) | [GitHub](https://github.com/jhCOR/EgoOrientBench) |
| Spartun3D | [SPARTUN3D: Situated Spatial Understanding of 3D World in Large Language Models](https://arxiv.org/abs/2410.03878) | [ICLR 2025](https://openreview.net/forum?id=FGMkSL8NR0) | — |

<a id="benchmarks-2025-maps"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`05` &nbsp;Cognitive Maps & Scene Layouts

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatiaLite | [Imagine in Space: Exploring the Frontier of Spatial Intelligence and Reasoning Efficiency in Vision Language Models](https://arxiv.org/abs/2511.13782) | arXiv 2025 | — |
| Blueprint-Bench | [Blueprint-Bench: Comparing spatial intelligence of LLMs, agents and image models](https://arxiv.org/abs/2509.25229) | arXiv 2025 | — |
| CFpano | [Omnidirectional Spatial Modeling from Correlated Panoramas](https://arxiv.org/abs/2509.02164) | arXiv 2025 | — |
| VSI-Bench | [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.html) | [GitHub](https://github.com/vision-x-nyu/thinking-in-space) |

<a id="benchmarks-2025-memory"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`06` &nbsp;Spatial Memory & Streaming Video

| Name | Title | Venue | Code |
|---|---|---|---|
| EOC-Bench | [EOC-Bench: Can MLLMs Identify, Recall, and Forecast Objects in an Egocentric World?](https://arxiv.org/abs/2506.05287) | [NeurIPS 2025](https://openreview.net/forum?id=Sm7RXgRx29) | — |
| 3DMem-Bench | [3DLLM-Mem: Long-Term Spatial-Temporal Memory for Embodied 3D Large Language Model](https://arxiv.org/abs/2505.22657) | [NeurIPS 2025](https://openreview.net/forum?id=q5QaTQcUbS) | — |

<a id="benchmarks-2025-video"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`07` &nbsp;Motion & Spatiotemporal Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| Spatial4D-Bench | [Spatial4D-Bench: A Versatile 4D Spatial Intelligence Benchmark](https://arxiv.org/abs/2601.00092) | arXiv 2025 | — |
| MMSI-Video-Bench | [MMSI-Video-Bench: A Holistic Benchmark for Video-Based Spatial Intelligence](https://arxiv.org/abs/2512.10863) | arXiv 2025 | [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) |
| SpatialBench | [SpatialBench: Benchmarking Multimodal Large Language Models for Spatial Cognition](https://arxiv.org/abs/2511.21471) | arXiv 2025 | [GitHub](https://github.com/XPR2004/SpatialBench) |
| DSI-Bench | [DSI-Bench: A Benchmark for Dynamic Spatial Intelligence](https://arxiv.org/abs/2510.18873) | arXiv 2025 | — |
| VLM4D | [VLM4D: Towards Spatiotemporal Awareness in Vision Language Models](https://arxiv.org/abs/2508.02095) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1307) | — |
| SAVVY-Bench | [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) | [NeurIPS 2025](https://neurips.cc/virtual/2025/oral/130272) | [GitHub](https://github.com/shlizee/savvy) |
| GRASSLAND | [Bridging the Dynamic Perception Gap: Training-Free Draft Chain-of-Thought for Dynamic Multimodal Spatial Reasoning](https://arxiv.org/abs/2505.16579) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.349/) | — |
| STI-Bench | [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/350) | [GitHub](https://github.com/MINT-SJTU/STI-Bench) |
| STKit-Bench | [ST-VLM: Kinematic Instruction Tuning for Spatio-Temporal Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19355) | arXiv 2025 | — |
| eSpatial-Benchmark | [EmbodiedVSR: Dynamic Scene Graph-Guided Chain-of-Thought Reasoning for Visual Spatial Tasks](https://arxiv.org/abs/2503.11089) | arXiv 2025 | — |
| SAT Real | [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) | [COLM 2025](https://openreview.net/pdf?id=DW8U8ZWa1U) | [GitHub](https://github.com/arijitray1993/SAT) |

<a id="benchmarks-2025-navigation"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| GroundedAR-Bench | [Words into World: A Task-Adaptive Agent for Language-Guided Spatial Retrieval in AR](https://arxiv.org/abs/2512.00294) | arXiv 2025 | — |
| ProcWorld | [ProcWorld: Benchmarking Large Model Planning in Reachability-Constrained Environments](https://aclanthology.org/2025.emnlp-main.635/) | EMNLP 2025 | — |
| SIGBench | [Towards Physics-informed Spatial Intelligence with Human Priors: An Autonomous Driving Pilot Study](https://arxiv.org/abs/2510.21160) | [NeurIPS 2025](https://openreview.net/forum?id=pEUBqS8nTk) | — |
| NavSpace | [NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions](https://arxiv.org/abs/2510.08173) | arXiv 2025 | — |
|  | [Assessing the Value of Visual Input: A Benchmark of Multimodal Large Language Models for Robotic Path Planning](https://arxiv.org/abs/2507.12391) | arXiv 2025 | — |
| NuScenes-SpatialQA | [NuScenes-SpatialQA: A Spatial Understanding and Reasoning Benchmark for Vision-Language Models in Autonomous Driving](https://arxiv.org/abs/2504.03164) | arXiv 2025 | — |
| SA-Bench | [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) | arXiv 2025 | [GitHub](https://github.com/byungokhan/Space-awareVLM) |
| SURDS | [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) | [NeurIPS 2025](https://openreview.net/forum?id=A9Jfrc1ouy) | [GitHub](https://github.com/XiandaGuo/Drive-MLLM) |

<a id="benchmarks-2025-robotics"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`09` &nbsp;Manipulation & Physical Interaction

| Name | Title | Venue | Code |
|---|---|---|---|
| RefSpatial-Bench | [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) | [NeurIPS 2025](https://openreview.net/forum?id=OGxalNUHbJ) | [GitHub](https://github.com/Zhoues/RoboRefer) |
| EQA-phys | [PhysVLM: Enabling Visual Language Models to Understand Robotic Physical Reachability](https://arxiv.org/abs/2503.08481) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_PhysVLM_Enabling_Visual_Language_Models_to_Understand_Robotic_Physical_Reachability_CVPR_2025_paper.html) | — |
| Open6DOR V2 / 6-DoF SpatialBench | [SoFar: Language-Grounded Orientation Bridges Spatial Reasoning and Object Manipulation](https://arxiv.org/abs/2502.13143) | [NeurIPS 2025](https://openreview.net/forum?id=kmv7yg6QXv) | — |
| RoboSpatial-Home | [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) | [GitHub](https://github.com/NVlabs/RoboSpatial) |

<a id="benchmarks-2025-diagrams"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| GamiBench | [GamiBench: Evaluating Spatial Reasoning and 2D-to-3D Planning Capabilities of MLLMs with Origami Folding Tasks](https://arxiv.org/abs/2512.22207) | arXiv 2025 | [GitHub](https://github.com/stvngo/GamiBench) |
| ORIGAMISPACE | [ORIGAMISPACE: Benchmarking Multimodal LLMs in Multi-Step Spatial Reasoning with Mathematical Constraints](https://arxiv.org/abs/2511.18450) | [NeurIPS 2025](https://openreview.net/forum?id=y7ahj9RoXQ) | — |
| VR-Bench | [Reasoning via Video: The First Evaluation of Video Models' Reasoning Abilities through Maze-Solving Tasks](https://arxiv.org/abs/2511.15065) | arXiv 2025 | — |
| DynaSolidGeo | [DynaSolidGeo: A Dynamic Benchmark for Genuine Spatial Mathematical Reasoning of VLMs in Solid Geometry](https://arxiv.org/abs/2510.22340) | arXiv 2025 | [GitHub](https://github.com/ChangtiWu/DynaSolidGeo) |
| 11Plus-Bench | [11Plus-Bench: Demystifying Multimodal LLM Spatial Reasoning with Cognitive-Inspired Analysis](https://arxiv.org/abs/2508.20068) | arXiv 2025 | — |
| MaRVL-QA | [MaRVL-QA: A Benchmark for Mathematical Reasoning over Visual Landscapes](https://arxiv.org/abs/2508.17180) | arXiv 2025 | — |
| SIRI-Bench | [SIRI-Bench: Challenging VLMs' Spatial Intelligence through Complex Reasoning Tasks](https://arxiv.org/abs/2506.14512) | arXiv 2025 | — |
| SOLIDGEO | [SOLIDGEO: Measuring Multimodal Spatial Math Reasoning in Solid Geometry](https://arxiv.org/abs/2505.21177) | [NeurIPS 2025](https://openreview.net/forum?id=nQq4bMcP7L) | — |
| Jigsaw-Puzzles | [Jigsaw-Puzzles: From Seeing to Understanding to Reasoning in Vision-Language Models](https://arxiv.org/abs/2505.20728) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1320/) | — |
| MineAnyBuild | [MineAnyBuild: Benchmarking Spatial Planning for Open-world AI Agents](https://arxiv.org/abs/2505.20148) | [NeurIPS 2025](https://openreview.net/forum?id=UlwaJPzLs2) | — |
| RSMMVP | [A Vision Centric Remote Sensing Benchmark](https://arxiv.org/abs/2503.15816) | arXiv 2025 | — |
| MapBench | [Can Large Vision Language Models Read Maps Like a Human?](https://arxiv.org/abs/2503.14607) | arXiv 2025 | [GitHub](https://github.com/taco-group/MapBench) |
|  | [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.414/) | [GitHub](https://github.com/ml-postech/GeoDANO) |
| iVISPAR | [iVISPAR -- An Interactive Visual-Spatial Reasoning Benchmark for VLMs](https://arxiv.org/abs/2502.03214) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1359/) | [GitHub](https://github.com/SharkyBamboozle/iVISPAR) |
| VSP | [VSP: Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs](https://arxiv.org/abs/2407.01863) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/42) | [GitHub](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning) |

<a id="benchmarks-2025-cartography"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| CartoMapQA | [CartoMapQA: A Fundamental Benchmark Dataset Evaluating Vision-Language Models on Cartographic Map Understanding](https://arxiv.org/abs/2512.03558) | SIGSPATIAL 2025 | [GitHub](https://github.com/ungquanghuy-kddi/CartoMapQA) |
| UBench | [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/247) | [GitHub](https://github.com/tsinghua-fib-lab/UrbanLLaVA) |
| MapEval | [MapEval: A Map-Based Evaluation of Geo-Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2501.00316) | [ICML 2025](https://openreview.net/forum?id=hS2Ed5XYRq) | — |
| GEOBench-VLM | [GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks](https://arxiv.org/abs/2411.19325) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/733) | [GitHub](https://github.com/The-AI-Alliance/GEO-Bench-VLM) |
| MAPWise | [MAPWise: Evaluating Vision-Language Models for Advanced Map Queries](https://arxiv.org/abs/2409.00255) | [NAACL 2025](https://aclanthology.org/2025.naacl-long.473/) | — |

<a id="benchmarks-2025-diagnostics"></a>

#### <a href="#benchmarks-2025"><img align="right" alt="2025 Benchmarks" src="assets/benchmarks-2025-en.svg" height="22"></a>`12` &nbsp;Bias & Robustness

| Name | Title | Venue | Code |
|---|---|---|---|
| Tri-Bench | [Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference](https://arxiv.org/abs/2512.08860) | arXiv 2025 | [GitHub](https://github.com/Amiton7/Tri-Bench) |
| VSI-Bench-Debiased | [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) | arXiv 2025 | [GitHub](https://github.com/vision-x-nyu/test-set-training) |
| MulSeT | [Why Do MLLMs Struggle with Spatial Understanding? A Systematic Analysis from Data to Architecture](https://arxiv.org/abs/2509.02359) | arXiv 2025 | — |
| TableTest | [Vision language models are unreliable at trivial spatial cognition](https://arxiv.org/abs/2504.16061) | arXiv 2025 | — |
| Spatial457 | [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models](https://arxiv.org/abs/2502.08636) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Spatial457_A_Diagnostic_Benchmark_for_6D_Spatial_Reasoning_of_Large_CVPR_2025_paper.html) | [GitHub](https://github.com/XingruiWang/Spatial457) |
| COMFORT | [Do Vision-Language Models Represent Space and How? Evaluating Spatial Frame of Reference Under Ambiguities](https://arxiv.org/abs/2410.17385) | [ICLR 2025](https://openreview.net/forum?id=84pDoCD4lH) | — |
| SPACE | [Does Spatial Cognition Emerge in Frontier Models?](https://arxiv.org/abs/2410.06468) | [ICLR 2025](https://openreview.net/forum?id=WK6K1FMEQ1) | [GitHub](https://github.com/apple-aiml-research/ml-space-benchmark) |

[↑ Back to index](#index)

<a id="methods-2025"></a>

### <img src="assets/methods.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Methods

<a id="methods-2025-grounding"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
| N3D-VLM | [N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2512.16561) | arXiv 2025 | — |
| C2F-Space | [C2F-Space: Coarse-to-Fine Space Grounding for Spatial Instructions using Vision-Language Models](https://arxiv.org/abs/2511.15333) | arXiv 2025 | — |
| RelateSeg | [Neuro-Symbolic Spatial Reasoning in Segmentation](https://arxiv.org/abs/2510.15841) | arXiv 2025 | — |
| RynnEC | [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) | arXiv 2025 | [GitHub](https://github.com/alibaba-damo-academy/RynnEC) |
|  | [Beyond the Visible: Benchmarking and Improving Occlusion Perception in Multimodal Large Language Models](https://arxiv.org/abs/2508.04059) | arXiv 2025 | — |
| GeoProg3D | [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2563) | [GitHub](https://github.com/snskysk/GeoProg3D) |
| R²S | [Enhancing Spatial Reasoning in Multimodal Large Language Models through Reasoning-based Segmentation](https://arxiv.org/abs/2506.23120) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2398) | — |
| VISER | [Visual Structures Helps Visual Reasoning: Addressing the Binding Problem in VLMs](https://arxiv.org/abs/2506.22146) | [NeurIPS 2025](https://openreview.net/forum?id=T52hZeT7rn) | — |
| Spatial-LLaVA | [Spatial-LLaVA: Enhancing Large Language Models with Spatial Referring Expressions for Visual Understanding](https://arxiv.org/abs/2505.12194) | arXiv 2025 | — |
| AdaptVis | [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://arxiv.org/abs/2503.01773) | [ICML 2025](https://openreview.net/forum?id=k7vcuqLK4X) | [GitHub](https://github.com/shiqichen17/AdaptVis) |
| Constraint-Aware Prompting | [Mitigating Hallucinations in Multimodal Spatial Relations through Constraint-Aware Prompting](https://arxiv.org/abs/2502.08317) | [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.192/) | — |
| SpatialCoT | [SpatialCoT: Advancing Spatial Reasoning through Coordinate Alignment and Chain-of-Thought for Embodied Task Planning](https://arxiv.org/abs/2501.10074) | arXiv 2025 | — |
| VSRE | [Expand VSR Benchmark for VLLM to Expertize in Spatial Rules](https://arxiv.org/abs/2412.18224) | [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32945) | — |

<a id="methods-2025-geometry"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| Lemon | [Lemon: A Unified and Scalable 3D Multimodal Model for Universal Spatial Understanding](https://arxiv.org/abs/2512.12822) | arXiv 2025 | — |
| SpatialReasoner | [Think, Then Look: Active Spatial Reasoning for House-Scale 3D Scene Understanding](https://arxiv.org/abs/2512.03284) | arXiv 2025 | — |
| SpatialGeo | [SpatialGeo:Boosting Spatial Reasoning in Multimodal LLMs via Geometry-Semantics Fusion](https://arxiv.org/abs/2511.17308) | arXiv 2025 | [GitHub](https://github.com/Ricky-PLUS/SpatialGeo) |
| GEODE | [Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression](https://arxiv.org/abs/2511.11239) | arXiv 2025 | — |
|  | [Prompt-Guided Spatial Understanding with RGB-D Transformers for Fine-Grained Object Relation Reasoning](https://arxiv.org/abs/2510.11996) | [ICCVW 2025](https://openaccess.thecvf.com/content/ICCV2025W/AICity/papers/Muturi_Prompt-Guided_Spatial_Understanding_with_RGB-D_Transformers_for_Fine-Grained_Object_Relation_ICCVW_2025_paper.pdf) | — |
| Mamba-3VL | [Mamba-3VL: Taming State Space Model for 3D Vision Language Learning](https://iccv.thecvf.com/virtual/2025/poster/2351) | ICCV 2025 | — |
| SD-VLM | [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) | [NeurIPS 2025](https://openreview.net/forum?id=PRCizVyL1K) | [GitHub](https://github.com/cpystan/SD-VLM) |
|  | [GeoPQA: Bridging the Visual Perception Gap in MLLMs for Geometric Reasoning](https://arxiv.org/abs/2509.17437) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.1400/) | — |
| SmolRGPT | [SmolRGPT: Efficient Spatial Reasoning for Warehouse Environments with 600M Parameters](https://arxiv.org/abs/2509.15490) | arXiv 2025 | [GitHub](https://github.com/abtraore/SmolRGPT) |
| Spatial 3D-LLM | [Spatial 3D-LLM: Exploring Spatial Awareness in 3D Vision-Language Models](https://arxiv.org/abs/2507.16524) | ICME 2025 | — |
| Struct2D | [Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs](https://arxiv.org/abs/2506.04220) | [NeurIPS 2025](https://openreview.net/forum?id=rbIlWjTFKj) | [GitHub](https://github.com/neu-3dvi/struct2d) |
| 3DRS | [3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding](https://arxiv.org/abs/2506.01946) | [NeurIPS 2025](https://openreview.net/forum?id=KQuVaVUPL6) | [GitHub](https://github.com/Visual-AI/3DRS) |
| Spatial-MLLM | [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) | [NeurIPS 2025](https://openreview.net/forum?id=RnXS7aK4rK) | [GitHub](https://github.com/THU-SI/Spatial-MLLM) |
|  | [Agentic 3D Scene Generation with Spatially Contextualized VLMs](https://arxiv.org/abs/2505.20129) | arXiv 2025 | — |
|  | [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) | [NeurIPS 2025](https://openreview.net/forum?id=uHGG3s0XyZ) | [GitHub](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation) |
| SSR | [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) | [NeurIPS 2025](https://openreview.net/forum?id=SOc0tHCewe) | [GitHub](https://github.com/yliu-cs/SSR) |
| SpatialLLM | [SpatialLLM: A Compound 3D-Informed Design towards Spatially-Intelligent Large Multimodal Models](https://arxiv.org/abs/2505.00788) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_SpatialLLM_A_Compound_3D-Informed_Design_towards_Spatially-Intelligent_Large_Multimodal_Models_CVPR_2025_paper.html) | — |
| SpatialReasoner | [SpatialReasoner: Towards Explicit and Generalizable 3D Spatial Reasoning](https://arxiv.org/abs/2504.20024) | [NeurIPS 2025](https://openreview.net/forum?id=hFaXVjRFHI) | [GitHub](https://github.com/johnson111788/SpatialReasoner) |
| 3DAxisPrompt | [3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o](https://arxiv.org/abs/2503.13185) | arXiv 2025 | — |
| MM-Spatial | [MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs](https://arxiv.org/abs/2503.13111) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2320) | — |
| GeoDANO | [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.414/) | [GitHub](https://github.com/ml-postech/GeoDANO) |
| CAD-GPT | [CAD-GPT: Synthesising CAD Construction Sequence with Spatial Reasoning-Enhanced Multimodal LLMs](https://arxiv.org/abs/2412.19663) | [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32849) | — |
| LSceneLLM | [LSceneLLM: Enhancing Large 3D Scene Understanding Using Adaptive Visual Preferences](https://arxiv.org/abs/2412.01292) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhi_LSceneLLM_Enhancing_Large_3D_Scene_Understanding_Using_Adaptive_Visual_Preferences_CVPR_2025_paper.html) | — |

<a id="methods-2025-views"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialMosaic | [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) | arXiv 2025 | [GitHub](https://github.com/Kanghee-Lee/SpatialMosaic-project) |
| ViSA | [Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling](https://arxiv.org/abs/2512.05809) | arXiv 2025 | [GitHub](https://github.com/chandar-lab/visa-for-mindjourney) |
| CroPond | [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) | arXiv 2025 | [GitHub](https://github.com/WangYipu2002/CrossPoint) |
| LEGO | [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) | [ACM MM 2025](https://doi.org/10.1145/3746027.3758244) | [GitHub](https://github.com/matthewdm0816/MVScanQA) |
| MindJourney | [MindJourney: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2507.12508) | [NeurIPS 2025](https://openreview.net/forum?id=L2W4wQsNkY) | [GitHub](https://github.com/UMass-Embodied-AGI/MindJourney) |
| SG | [Empowering Large Language Models with 3D Situation Awareness](https://arxiv.org/abs/2503.23024) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yuan_Empowering_Large_Language_Models_with_3D_Situation_Awareness_CVPR_2025_paper.html) | — |
| Egocentric Instruction Tuning | [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_Is_Right_Right_Enhancing_Object_Orientation_Understanding_in_Multimodal_Large_CVPR_2025_paper.html) | [GitHub](https://github.com/jhCOR/EgoOrientBench) |
| Spartun3D-LLM | [SPARTUN3D: Situated Spatial Understanding of 3D World in Large Language Models](https://arxiv.org/abs/2410.03878) | [ICLR 2025](https://openreview.net/forum?id=FGMkSL8NR0) | — |
| Coarse Correspondences | [Coarse Correspondences Boost Spatial-Temporal Reasoning in Multimodal Language Model](https://arxiv.org/abs/2408.00754) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Coarse_Correspondences_Boost_Spatial-Temporal_Reasoning_in_Multimodal_Language_Model_CVPR_2025_paper.html) | — |

<a id="methods-2025-maps"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`05` &nbsp;Cognitive Maps & Scene Layouts

| Name | Title | Venue | Code |
|---|---|---|---|
| MILO | [Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling](https://arxiv.org/abs/2512.01821) | arXiv 2025 | — |
| Video2Layout | [Video2Layout: Recall and Reconstruct Metric-Grounded Cognitive Map for Spatial Reasoning](https://arxiv.org/abs/2511.16160) | arXiv 2025 | — |
| IDF | [Imagine in Space: Exploring the Frontier of Spatial Intelligence and Reasoning Efficiency in Vision Language Models](https://arxiv.org/abs/2511.13782) | arXiv 2025 | — |
| Pano-R1 | [Omnidirectional Spatial Modeling from Correlated Panoramas](https://arxiv.org/abs/2509.02164) | arXiv 2025 | — |
| BSC-Nav | [From reactive to cognitive: brain-inspired spatial intelligence for embodied agents](https://arxiv.org/abs/2508.17198) | arXiv 2025 | — |
| ViCA2 | [Towards Visuospatial Cognition via Hierarchical Fusion of Visual Experts](https://arxiv.org/abs/2505.12363) | arXiv 2025 | — |
| APC | [Perspective-Aware Reasoning in Vision-Language Models via Mental Imagery Simulation](https://arxiv.org/abs/2504.17207) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/449) | — |
| MVoT | [Imagine while Reasoning in Space: Multimodal Visualization-of-Thought](https://arxiv.org/abs/2501.07542) | [ICML 2025](https://openreview.net/forum?id=6vk6Xg24ZC) | — |
| LLaVA-SpaceSGG | [LLaVA-SpaceSGG: Visual Instruct Tuning for Open-vocabulary Scene Graph Generation with Enhanced Spatial Relations](https://arxiv.org/abs/2412.06322) | [WACV 2025](https://openaccess.thecvf.com/content/WACV2025/papers/Xu_LLaVA-SpaceSGG_Visual_Instruct_Tuning_for_Open-Vocabulary_Scene_Graph_Generation_with_WACV_2025_paper.pdf) | [GitHub](https://github.com/Endlinc/LLaVA-SpaceSGG) |
| LayoutVLM | [LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models](https://arxiv.org/abs/2412.02193) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.html) | — |

<a id="methods-2025-memory"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`06` &nbsp;Spatial Memory & Streaming Video

| Name | Title | Venue | Code |
|---|---|---|---|
| 3DLLM-Mem | [3DLLM-Mem: Long-Term Spatial-Temporal Memory for Embodied 3D Large Language Model](https://arxiv.org/abs/2505.22657) | [NeurIPS 2025](https://openreview.net/forum?id=q5QaTQcUbS) | — |
| Embodied VideoAgent | [Embodied VideoAgent: Persistent Memory from Egocentric Videos and Embodied Sensors Enables Dynamic Scene Understanding](https://arxiv.org/abs/2501.00358) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/103) | — |

<a id="methods-2025-video"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`07` &nbsp;Motion & Spatiotemporal Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| FoundationMotion | [FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos](https://arxiv.org/abs/2512.10927) | arXiv 2025 | [GitHub](https://github.com/Wolfv0/FoundationMotion) |
| LAST | [LAST: LeArning to Think in Space and Time for Generalist Vision-Language Models](https://arxiv.org/abs/2511.19261) | arXiv 2025 | — |
| See&amp;Trek | [See&amp;Trek: Training-Free Spatial Prompting for Multimodal Large Language Model](https://arxiv.org/abs/2509.16087) | [NeurIPS 2025](https://openreview.net/forum?id=2exr4mlbx1) | — |
| VEME | [Beyond Pixels: Introducing Geometric-Semantic World Priors for Video-based Embodied Models via Spatio-temporal Alignment](https://arxiv.org/abs/2509.00210) | arXiv 2025 | — |
| SAVVY | [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) | [NeurIPS 2025](https://neurips.cc/virtual/2025/oral/130272) | [GitHub](https://github.com/shlizee/savvy) |
| VG LLM | [Learning from Videos for 3D World: Enhancing MLLMs with 3D Vision Geometry Priors](https://arxiv.org/abs/2505.24625) | [NeurIPS 2025](https://openreview.net/forum?id=oUYmk8WaG0) | — |
| D2R | [Bridging the Dynamic Perception Gap: Training-Free Draft Chain-of-Thought for Dynamic Multimodal Spatial Reasoning](https://arxiv.org/abs/2505.16579) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.349/) | — |
| ST-VLM | [ST-VLM: Kinematic Instruction Tuning for Spatio-Temporal Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19355) | arXiv 2025 | — |
| EmbodiedVSR | [EmbodiedVSR: Dynamic Scene Graph-Guided Chain-of-Thought Reasoning for Visual Spatial Tasks](https://arxiv.org/abs/2503.11089) | arXiv 2025 | — |
| SAT | [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) | [COLM 2025](https://openreview.net/pdf?id=DW8U8ZWa1U) | [GitHub](https://github.com/arijitray1993/SAT) |

<a id="methods-2025-navigation"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| LVLDrive | [Spatial-aware Vision Language Model for Autonomous Driving](https://arxiv.org/abs/2512.24331) | arXiv 2025 | — |
| AeroAct | [Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning](https://arxiv.org/abs/2512.08639) | arXiv 2025 | [GitHub](https://github.com/return-sleep/AeroAct) |
|  | [Words into World: A Task-Adaptive Agent for Language-Guided Spatial Retrieval in AR](https://arxiv.org/abs/2512.00294) | arXiv 2025 | — |
|  | [Enhancing Vision-Language Models for Autonomous Driving through Task-Specific Prompting and Spatial Reasoning](https://arxiv.org/abs/2510.24152) | arXiv 2025 | [GitHub](https://github.com/wuaodi/UCAS-CSU-phase2) |
| SIG | [Towards Physics-informed Spatial Intelligence with Human Priors: An Autonomous Driving Pilot Study](https://arxiv.org/abs/2510.21160) | [NeurIPS 2025](https://openreview.net/forum?id=pEUBqS8nTk) | — |
| DIV-Nav | [DIV-Nav: Open-Vocabulary Spatial Relationships for Multi-Object Navigation](https://arxiv.org/abs/2510.16518) | arXiv 2025 | — |
| SNav | [NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions](https://arxiv.org/abs/2510.08173) | arXiv 2025 | — |
| GeoNav | [GeoNav: Empowering MLLMs with dual-scale geospatial reasoning for language-goal aerial navigation](https://arxiv.org/abs/2504.09587) | arXiv 2025 | — |
| BrainNav | [Endowing Embodied Agents with Spatial Reasoning Capabilities for Vision-and-Language Navigation](https://arxiv.org/abs/2504.08806) | arXiv 2025 | — |
| MPDrive | [MPDrive: Improving Spatial Understanding with Marker-Based Prompt Learning for Autonomous Driving](https://arxiv.org/abs/2504.00379) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_MPDrive_Improving_Spatial_Understanding_with_Marker-Based_Prompt_Learning_for_Autonomous_CVPR_2025_paper.html) | — |
| Logic-RAG | [Logic-RAG: Augmenting Large Multimodal Models with Visual-Spatial Knowledge for Road Scene Understanding](https://arxiv.org/abs/2503.12663) | arXiv 2025 | [GitHub](https://github.com/Imran2205/LogicRAG) |
| AutoSpatial | [AutoSpatial: Visual-Language Reasoning for Social Robot Navigation through Efficient Spatial Reasoning Learning](https://arxiv.org/abs/2503.07557) | arXiv 2025 | — |
| SAIT | [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) | arXiv 2025 | [GitHub](https://github.com/byungokhan/Space-awareVLM) |
|  | [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) | [NeurIPS 2025](https://openreview.net/forum?id=A9Jfrc1ouy) | [GitHub](https://github.com/XiandaGuo/Drive-MLLM) |

<a id="methods-2025-robotics"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`09` &nbsp;Manipulation & Physical Interaction

| Name | Title | Venue | Code |
|---|---|---|---|
| AffordBot | [AffordBot: 3D Fine-grained Embodied Reasoning via Multimodal Large Language Models](https://arxiv.org/abs/2511.10017) | [NeurIPS 2025](https://openreview.net/forum?id=N5vXT7AGuo) | — |
| OGRG | [Attribute-based Object Grounding and Robot Grasp Detection with Spatial Reasoning](https://arxiv.org/abs/2509.08126) | arXiv 2025 | — |
| RoboBrain 2.0 | [RoboBrain 2.0 Technical Report](https://arxiv.org/abs/2507.02029) | arXiv 2025 | — |
| RoboRefer | [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) | [NeurIPS 2025](https://openreview.net/forum?id=OGxalNUHbJ) | [GitHub](https://github.com/Zhoues/RoboRefer) |
| InSpire | [InSpire: Vision-Language-Action Models with Intrinsic Spatial Reasoning](https://arxiv.org/abs/2505.13888) | arXiv 2025 | — |
| Gemini Robotics-ER | [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020) | arXiv 2025 | — |
| VISO-Grasp | [VISO-Grasp: Vision-Language Informed Spatial Object-centric 6-DoF Active View Planning and Grasping in Clutter and Invisibility](https://arxiv.org/abs/2503.12609) | IROS 2025 | [GitHub](https://github.com/YitianShi/vMF-Contact) |
| PhysVLM | [PhysVLM: Enabling Visual Language Models to Understand Robotic Physical Reachability](https://arxiv.org/abs/2503.08481) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_PhysVLM_Enabling_Visual_Language_Models_to_Understand_Robotic_Physical_Reachability_CVPR_2025_paper.html) | — |
| SoFar | [SoFar: Language-Grounded Orientation Bridges Spatial Reasoning and Object Manipulation](https://arxiv.org/abs/2502.13143) | [NeurIPS 2025](https://openreview.net/forum?id=kmv7yg6QXv) | — |
| PhysAgent | [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411) | [ICLR 2025](https://openreview.net/forum?id=2025-Oral--3-e73f2549) | — |
| Emma-X | [Emma-X: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/abs/2412.11974) | [ACL 2025](https://aclanthology.org/2025.acl-long.695/) | [GitHub](https://github.com/declare-lab/Emma-X) |
| CaM | [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://arxiv.org/abs/2412.04455) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_Code-as-Monitor_Constraint-aware_Visual_Programming_for_Reactive_and_Proactive_Robotic_Failure_CVPR_2025_paper.html) | — |
| RoboSpatial | [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) | [GitHub](https://github.com/NVlabs/RoboSpatial) |

<a id="methods-2025-diagrams"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| INOT | [Intelligence of Things: A Spatial Context-Aware Control System for Smart Devices](https://arxiv.org/abs/2504.13942) | arXiv 2025 | — |

<a id="methods-2025-cartography"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| UrbanLLaVA | [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/247) | [GitHub](https://github.com/tsinghua-fib-lab/UrbanLLaVA) |

<a id="methods-2025-tools"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`13` &nbsp;Prompting, Programs & Tool Use

| Name | Title | Venue | Code |
|---|---|---|---|
|  | [A Multi-Modal Neuro-Symbolic Approach for Spatial Reasoning-Based Visual Grounding in Robotics](https://arxiv.org/abs/2510.27033) | arXiv 2025 | — |
| SpatialMind | [Spatial Understanding from Videos: Structured Prompts Meet Simulation Data](https://arxiv.org/abs/2506.03642) | [NeurIPS 2025](https://openreview.net/forum?id=SBYCu5uJJf) | — |
| SpatialPrompting | [SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models](https://arxiv.org/abs/2505.04911) | arXiv 2025 | — |
| VADAR | [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Marsili_Visual_Agentic_AI_for_Spatial_Reasoning_with_a_Dynamic_API_CVPR_2025_paper.html) | [GitHub](https://github.com/damianomarsili/VADAR) |

<a id="methods-2025-learning"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`14` &nbsp;Training Data & Supervision

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialTree | [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) | arXiv 2025 | [GitHub](https://github.com/ByteDance-Seed/SpatialTree) |
| SiTe | [Stitch and Tell: A Structured Multimodal Data Augmentation Method for Spatial Understanding](https://arxiv.org/abs/2512.06769) | [NeurIPS 2025](https://openreview.net/forum?id=GkztRjE4P4) | — |
| SIMS-V | [SIMS-V: Simulated Instruction-Tuning for Spatial Video Understanding](https://arxiv.org/abs/2511.04668) | arXiv 2025 | — |
| TsT | [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) | arXiv 2025 | [GitHub](https://github.com/vision-x-nyu/test-set-training) |
| GRAID | [GRAID: Enhancing Spatial Reasoning of VLMs Through High-Fidelity Data Generation](https://arxiv.org/abs/2510.22118) | arXiv 2025 | [GitHub](https://github.com/KE7/graid) |
| Spatial-ViLT | [Spatial-ViLT: Enhancing Visual Spatial Reasoning through Multi-Task Learning](https://arxiv.org/abs/2510.03441) | arXiv 2025 | — |
| TinyGiantVLM | [TinyGiantVLM: A Lightweight Vision-Language Architecture for Spatial Reasoning under Resource Constraints](https://arxiv.org/abs/2508.17595) | arXiv 2025 | — |
| SKG2DATA | [Spatial Knowledge Graph-Guided Multimodal Synthesis](https://arxiv.org/abs/2505.22633) | arXiv 2025 | [GitHub](https://github.com/zjunlp/Knowledge2Data) |
| ViCA | [Visuospatial Cognitive Assistant](https://arxiv.org/abs/2505.12312) | arXiv 2025 | — |
| LVS-LLaVA | [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) | arXiv 2025 | [GitHub](https://github.com/dktpt44/ChatMap) |
| SpaRE | [SpaRE: Enhancing Spatial Reasoning in Vision-Language Models with Synthetic Data](https://arxiv.org/abs/2504.20648) | [ACL 2025](https://aclanthology.org/2025.acl-long.387/) | — |
| SPAR | [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) | [NeurIPS 2025](https://openreview.net/forum?id=GzgPleFl8f) | [GitHub](https://github.com/LogosIntelligenceLab/SPAR) |
| Sparkle | [Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning](https://arxiv.org/abs/2410.16162) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.217/) | [GitHub](https://github.com/YihongT/Sparkle) |

<a id="methods-2025-reward"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`15` &nbsp;Reinforcement Learning & Preference Optimization

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialThinker | [SpatialThinker: Reinforcing Scene Graph-Grounded Spatial Reasoning via Dense Rewards](https://arxiv.org/abs/2511.07403) | arXiv 2025 | — |
| Actial | [Actial: Activate Spatial Reasoning Ability of Multimodal Large Language Models](https://arxiv.org/abs/2511.01618) | [NeurIPS 2025](https://openreview.net/forum?id=jquTBzt3Av) | — |
| SPR | [Spatial Preference Rewarding for MLLMs Spatial Understanding](https://arxiv.org/abs/2510.14374) | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1662) | [GitHub](https://github.com/hanqiu-hq/SPR) |
| Video-STR | [Video-STR: Reinforcing MLLMs in Video Spatio-Temporal Reasoning with Relation Graph](https://arxiv.org/abs/2510.10976) | arXiv 2025 | — |
| M2-Reasoning | [M2-Reasoning: Empowering MLLMs with Unified General and Spatial Reasoning](https://arxiv.org/abs/2507.08306) | arXiv 2025 | — |
| SG CoT | [Enhancing Spatial Reasoning in Vision-Language Models via Chain-of-Thought Prompting and Reinforcement Learning](https://arxiv.org/abs/2507.13362) | arXiv 2025 | [GitHub](https://github.com/Yvonne511/spatial-vlm-investigator) |
| SpatialReasoner-R1 | [Fine-Grained Preference Optimization Improves Spatial Reasoning in VLMs](https://arxiv.org/abs/2506.21656) | [NeurIPS 2025](https://openreview.net/forum?id=L9vV3wVC72) | — |
| VILASR | [Reinforcing Spatial Reasoning in Vision-Language Models with Interwoven Thinking and Visual Drawing](https://arxiv.org/abs/2506.09965) | [NeurIPS 2025](https://openreview.net/forum?id=yyWeSAsOhs) | — |
| SVQA-R1 | [SVQA-R1: Reinforcing Spatial Reasoning in MLLMs via View-Consistent Reward Optimization](https://arxiv.org/abs/2506.01371) | arXiv 2025 | — |
| ViGoRL | [Grounded Reinforcement Learning for Visual Reasoning](https://arxiv.org/abs/2505.23678) | [NeurIPS 2025](https://openreview.net/forum?id=1amnhVRQ3l) | — |
| STAR-R1 | [STAR-R1: Spatial TrAnsformation Reasoning by Reinforcing Multimodal LLMs](https://arxiv.org/abs/2505.15804) | arXiv 2025 | — |
| Embodied-R | [Embodied-R: Collaborative Framework for Activating Embodied Spatial Reasoning in Foundation Models via Reinforcement Learning](https://arxiv.org/abs/2504.12680) | [ACM MM 2025](https://doi.org/10.1145/3746027.3755703) | — |
| SpaceR | [SpaceR: Reinforcing MLLMs in Video Spatial Reasoning](https://arxiv.org/abs/2504.01805) | arXiv 2025 | [GitHub](https://github.com/OuyangKun10/SpaceR) |
| vsGRPO | [Improved Visual-Spatial Reasoning via R1-Zero-Like Training](https://arxiv.org/abs/2504.00883) | arXiv 2025 | — |
| RLS3 | [RLS3: RL-Based Synthetic Sample Selection to Enhance Spatial Reasoning in Vision-Language Models for Indoor Autonomous Perception](https://arxiv.org/abs/2501.18880) | arXiv 2025 | — |

<a id="methods-2025-distillation"></a>

#### <a href="#methods-2025"><img align="right" alt="2025 Methods" src="assets/methods-2025-en.svg" height="22"></a>`16` &nbsp;Knowledge Distillation

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialTraceGen | [SpatialTraceGen: High-Fidelity Traces for Efficient VLM Spatial Reasoning Distillation](https://arxiv.org/abs/2511.00054) | arXiv 2025 | — |
| Geometric Distillation | [3D-Aware Vision-Language Models Fine-Tuning with Geometric Distillation](https://arxiv.org/abs/2506.09883) | [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.562/) | — |

[↑ Back to index](#index)

## 2024

<a id="benchmarks-2024"></a>

### <img src="assets/benchmarks.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Benchmarks

<a id="benchmarks-2024-grounding"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
| AVD-Spatial | [Structured Spatial Reasoning with Open Vocabulary Object Detectors](https://arxiv.org/abs/2410.07394) | arXiv 2024 | — |
| RevQA | [REVISION: Rendering Tools Enable Spatial Fidelity in Vision-Language Models](https://arxiv.org/abs/2408.02231) | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/04416.pdf) | — |
| VisMin | [VisMin: Visual Minimal-Change Understanding](https://arxiv.org/abs/2407.16772) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3070c3388552a08a3326f0d28dc2af9-Abstract-Conference.html) | — |
| ScanReason | [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01267.pdf) | [GitHub](https://github.com/ZCMax/ScanReason) |

<a id="benchmarks-2024-geometry"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| Q-Spatial Bench | [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.947/) | [GitHub](https://github.com/andrewliao11/Q-Spatial-Bench-code) |
| Space3D-Bench | [Space3D-Bench: Spatial 3D Question Answering Benchmark](https://arxiv.org/abs/2408.16662) | arXiv 2024 | — |
| GeoMeter | [Understanding Depth and Height Perception in Large Visual-Language Models](https://arxiv.org/abs/2408.11748) | arXiv 2024 | — |

<a id="benchmarks-2024-views"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| CDR | [Do Multimodal Language Models Really Understand Direction? A Benchmark for Compass Direction Reasoning](https://arxiv.org/abs/2412.16599) | arXiv 2024 | — |
| Spatial-MM | [An Empirical Analysis on Spatial Reasoning Capabilities of Large Multimodal Models](https://arxiv.org/abs/2411.06048) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1195/) | — |
| Isle-Bricks / Isle-Dots | [Seeing Through Their Eyes: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2409.12969) | arXiv 2024 | — |

<a id="benchmarks-2024-navigation"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| MSQA / MSNN | [Multi-modal Situated Reasoning in 3D Scenes](https://arxiv.org/abs/2409.02389) | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/feaeec8ec2d3cb131fe18517ff14ec1f-Abstract-Datasets_and_Benchmarks_Track.html) | — |

<a id="benchmarks-2024-diagrams"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| SVAT | [Can Vision Language Models Learn from Visual Demonstrations of Ambiguous Spatial Reasoning?](https://arxiv.org/abs/2409.17080) | arXiv 2024 | — |

<a id="benchmarks-2024-cartography"></a>

#### <a href="#benchmarks-2024"><img align="right" alt="2024 Benchmarks" src="assets/benchmarks-2024-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
|  | [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1072/) | [GitHub](https://github.com/zwq2018/Multi-modal-Self-instruct) |

[↑ Back to index](#index)

<a id="methods-2024"></a>

### <img src="assets/methods.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Methods

<a id="methods-2024-grounding"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`02` &nbsp;Spatial Relations & Grounding

| Name | Title | Venue | Code |
|---|---|---|---|
| ReGround3D | [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01267.pdf) | [GitHub](https://github.com/ZCMax/ScanReason) |

<a id="methods-2024-geometry"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`03` &nbsp;Metric Reasoning & 3D Geometry

| Name | Title | Venue | Code |
|---|---|---|---|
| ROOT | [ROOT: VLM based System for Indoor Scene Understanding and Beyond](https://arxiv.org/abs/2411.15714) | arXiv 2024 | [GitHub](https://github.com/harrytea/ROOT) |
| RAG3D-Chat | [Space3D-Bench: Spatial 3D Question Answering Benchmark](https://arxiv.org/abs/2408.16662) | arXiv 2024 | — |

<a id="methods-2024-views"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`04` &nbsp;Perspective Taking & Multi-View Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| LLaVA-VSD | [LLaVA-VSD: Large Language-and-Vision Assistant for Visual Spatial Description](https://arxiv.org/abs/2408.04957) | [ACM MM 2024](https://doi.org/10.1145/3664647.3688992) | — |
| ZeroVLM | [I Know About "Up"! Enhancing Spatial Reasoning in Visual Language Models Through 3D Reconstruction](https://arxiv.org/abs/2407.14133) | arXiv 2024 | [GitHub](https://github.com/zhouhao028/Iknow_up) |

<a id="methods-2024-navigation"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`08` &nbsp;Navigation & Driving

| Name | Title | Venue | Code |
|---|---|---|---|
| TopV-Nav | [TopV-Nav: Unlocking the Top-View Spatial Reasoning Potential of MLLM for Zero-shot Object Navigation](https://arxiv.org/abs/2411.16425) | arXiv 2024 | — |

<a id="methods-2024-robotics"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`09` &nbsp;Manipulation & Physical Interaction

| Name | Title | Venue | Code |
|---|---|---|---|
|  | [Task-oriented Robotic Manipulation with Vision Language Models](https://arxiv.org/abs/2410.15863) | arXiv 2024 | — |
| ReKep | [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) | arXiv 2024 | [GitHub](https://github.com/huangwl18/ReKep) |

<a id="methods-2024-diagrams"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`10` &nbsp;Diagrams, Puzzles & Mental Rotation

| Name | Title | Venue | Code |
|---|---|---|---|
| DFE-GPS | [Diagram Formalization Enhanced Multi-Modal Geometry Problem Solver](https://arxiv.org/abs/2409.04214) | arXiv 2024 | — |

<a id="methods-2024-cartography"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`11` &nbsp;Maps & Geospatial Reasoning

| Name | Title | Venue | Code |
|---|---|---|---|
| Multimodal Self-Instruct | [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1072/) | [GitHub](https://github.com/zwq2018/Multi-modal-Self-instruct) |

<a id="methods-2024-tools"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`13` &nbsp;Prompting, Programs & Tool Use

| Name | Title | Venue | Code |
|---|---|---|---|
| SpatialPrompt | [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.947/) | [GitHub](https://github.com/andrewliao11/Q-Spatial-Bench-code) |

<a id="methods-2024-learning"></a>

#### <a href="#methods-2024"><img align="right" alt="2024 Methods" src="assets/methods-2024-en.svg" height="22"></a>`14` &nbsp;Training Data & Supervision

| Name | Title | Venue | Code |
|---|---|---|---|
| REVISION | [REVISION: Rendering Tools Enable Spatial Fidelity in Vision-Language Models](https://arxiv.org/abs/2408.02231) | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/04416.pdf) | — |

[↑ Back to index](#index)

[Reading notes](docs/all.md) · [Surveys &amp; analyses](docs/analysis.md) · [Atlas](docs/atlas.md) · [Offline search](index.html) · [Related work](docs/related.md) · [Scope](docs/scope.md) · [CSV](data/papers.csv) · [BibTeX](data/papers.bib) · [Contribute](CONTRIBUTING.md)

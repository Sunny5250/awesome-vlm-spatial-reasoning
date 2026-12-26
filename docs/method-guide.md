# Method guide

[Home](../README.md) · [中文](../README.zh-CN.md) · [Venues](venues.md) · [Code](code.md) · [All papers](all.md) · [Benchmarks](benchmarks.md) · [Methods](methods.md) · [Reviews and analyses](analysis.md) · [Scope](scope.md)

**32 selected papers.** Look for the stage at which geometry enters a method. A training teacher, an inference-time encoder and ground-truth poses imply different costs. Implementation links indicate visible source files, which may cover only part of the pipeline.


## 2026-12

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-12-24 | [Uspace](https://arxiv.org/abs/2612.41456) | Joint streaming reconstruction and reasoning | StreamLink connects incoming patches to earlier frames, and shared hidden states support depth, camera pose, answer timing and question answering. | [Code](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace) |
| 2026-12-24 | [PlanePruner](https://arxiv.org/abs/2612.40503) | Visual token pooling by fitted plane | The VSI-Bench pipeline estimates depth and camera parameters with LingBot-Map, learns geometry-aware feature updates and pools patches on shared planes. | — |
| 2026-12-18 | [LSM-VLM](https://arxiv.org/abs/2612.30223) | Scene graph and local map for view retrieval | The system retrieves an observed view when available and calls a world model to generate missing viewpoints along a planned route. | [Project](https://lsm-vlm.github.io/demo) |
| 2026-12-12 | [Spatial-VCD](https://arxiv.org/abs/2612.19776) | Keyframes and motion-compensated geometry tokens | In the reported ScanNet profile, VGGT processes all 32 frames while the VLM vision encoder processes four keyframes and the language model receives compact updates for the other 28. | — |
| 2026-12-04 | [SMVP](https://arxiv.org/abs/2612.06846) | Training-free pruning across views | The method preserves distinctive cross-view matches and removes repeated content without camera poses or an external geometry model. | [GitHub](https://github.com/fanyunfeng-bit/SMVP) |

## 2026-10

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-10-08 | [GPD](https://arxiv.org/abs/2610.12355) | Question-dependent geometric supervision | The teacher gets routed depth, semantic or overhead cues and the reference answer, while only incorrect trajectories receive the extra distillation loss. | [Code](https://github.com/ZJU-REAL/GPD) |

## 2026-09

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-09-29 | [Spatial-OPSD](https://arxiv.org/abs/2609.37055) | Label-free on-policy self-distillation | A teacher with geometry from perception and reconstruction tools supervises student-generated tokens during training without answer labels. | [Code](https://github.com/vermouth599/Spatial-OPSD) |

## 2026-08

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-08-11 | [MVRD](https://arxiv.org/abs/2608.10864) | Distillation of cross-view patch relations | The student learns pairwise patch similarities from a geometry teacher and can run without the teacher at inference. | [Code](https://github.com/kietngt00/MVRD) |

## 2026-06

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-06-05 | [Stream3D-VLM](https://arxiv.org/abs/2606.06891) | Incremental geometry and voxel compression | The model fuses incoming geometric features with video tokens, compresses them by voxel and learns when to answer during a stream. | [Code](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/) |

## 2026-03

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-03-12 | [Spatial-TTT](https://arxiv.org/abs/2603.12255) | Test-time updates to fast weights | The model learns from dense 3D descriptions and updates a subset of weights over video chunks alongside sliding-window attention. | [Code](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/) |

## 2026-01

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2026-01-19 | [Think3D](https://arxiv.org/abs/2601.13029) | Interactive exploration of reconstructed point clouds | The agent manipulates a reconstructed scene using camera poses as anchors, and Think3D-RL learns tool use from final-answer rewards. | [Code](https://github.com/zhangzaibin/spagent) |

## 2025-11

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-11-26 | [G²VLM](https://arxiv.org/abs/2511.21688) | Joint geometric and semantic experts | The model first trains a geometry expert with 3D annotations and then jointly trains both experts with shared attention. | [Code](https://github.com/Sage-PhysicalAI/G2VLM) |
| 2025-11-25 | [VLM²](https://arxiv.org/abs/2511.20644) | Working and episodic memory | A sliding window retains recent observations while a fixed-capacity bank consolidates 3D-aware features for later retrieval. | [Code](https://github.com/sair-lab/VLM2) |
| 2025-11-06 | [Cambrian-S](https://arxiv.org/abs/2511.04670) | Spatial instruction tuning and predictive memory | The study trains on VSI-590K and separately tests a memory system that uses prediction errors to identify event boundaries. | [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) |

## 2025-10

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-10-31 | [Spatial-SSRL](https://arxiv.org/abs/2510.27606) | Self-supervised spatial rewards | Patch transformations, depth ordering and relative 3D positions supply automatically verifiable answers from RGB or RGB-D inputs. | [Code](https://github.com/InternLM/Spatial-SSRL) |
| 2025-10-09 | [SpatialLadder](https://arxiv.org/abs/2510.08531) | Progressive training from localization to reasoning | The curriculum starts with object localization, adds spatial tasks across images and video, and ends with reinforcement learning from verifiable rewards. | [Code](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder) |

## 2025-06

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-06-26 | [MindCube](https://arxiv.org/abs/2506.21458) | Map generation before reasoning | Joint training teaches the model to construct a cognitive map from limited views and use it to answer questions about unseen space. | [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) |

## 2025-05

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-05-29 | [Spatial-MLLM](https://arxiv.org/abs/2505.23747) | Dual semantic and geometric encoders | A VGGT backbone supplies structural features alongside a 2D visual encoder, and geometry also guides frame selection at inference. | [Code](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/) |
| 2025-05-26 | [VLM-3R](https://arxiv.org/abs/2505.20279) | Reconstruction features aligned with instructions | A CUT3R encoder supplies geometry tokens from monocular video for fusion with visual features during spatial instruction tuning. | [Code](https://github.com/VITA-Group/VLM-3R) · [Project](https://vlm-3r.github.io/) |
| 2025-05-01 | [SpatialLLM](https://arxiv.org/abs/2505.00788) | 3D location and orientation supervision | Training pairs questions about object positions and orientations with conversations about more complex 3D relationships. | [GitHub](https://github.com/3d-spatial-reasoning/spatial-llm) |

## 2025-04

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-04-28 | [SpatialReasoner](https://arxiv.org/abs/2504.20024) | Explicit intermediate 3D vectors | The model predicts object locations and orientations, computes distances or angles, and uses these intermediate values to answer questions. | [Code](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/) |
| 2025-04-02 | [SpaceR](https://arxiv.org/abs/2504.01805) | Map imagination with verifiable rewards | The training procedure extends GRPO to encourage layout inference on video questions and mixes in general multimodal examples. | [Code](https://github.com/OuyangKun10/SpaceR) |

## 2025-03

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-03-29 | [SPAR](https://arxiv.org/abs/2503.22976) | Image supervision from 3D scene annotations | The authors derive spatial questions from 3D ground truth and train on image inputs for single-view and multi-view reasoning. | [Code](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/) |
| 2025-03-16 | [ST-Think / ST-R1](https://arxiv.org/abs/2503.12542) | Reinforcement learning over egocentric video | Long reasoning traces initialize the model before a GRPO stage that incorporates reverse reasoning on spatial and temporal tasks. | [Code](https://github.com/WPR001/Ego-ST) |

## 2025-01

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2025-01-17 | [SpatialCoT](https://arxiv.org/abs/2501.10074) | Bidirectional coordinate alignment | The model learns to connect image and language cues with coordinates before grounding multi-step navigation and manipulation plans. | [Project](https://spatialcot.github.io/) |

## 2024-12

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2024-12-10 | [SAT](https://arxiv.org/abs/2412.07755) | Simulated camera and object motion | Training questions cover static relations and how they change when either the observer or an object moves. | [Code](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/) |

## 2024-11

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2024-11-30 | [Video-3D LLM](https://arxiv.org/abs/2412.00493) | Position-aware video features | The pipeline samples views for scene coverage and projects depth into global coordinates using camera intrinsics and poses. | [Code](https://github.com/LaVi-Lab/Video-3D-LLM) |
| 2024-11-25 | [RoboSpatial](https://arxiv.org/abs/2411.16537) | Reference frames for robotic tasks | Indoor and tabletop scans support instruction tuning on spatial relationships from observer, object and world perspectives. | [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/) |

## 2024-09

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2024-09-26 | [LLaVA-3D](https://arxiv.org/abs/2409.18125) | 3D position embeddings for image patches | Depth and calibrated camera poses locate image patches in a common 3D frame for joint 2D and 3D instruction tuning. | [Code](https://github.com/ZCMax/LLaVA-3D) · [Project](https://zcmax.github.io/projects/LLaVA-3D/) |
| 2024-09-15 | [SpatialPrompt](https://arxiv.org/abs/2409.09788) | Reference objects for metric estimates | A zero-shot prompt asks the model to use a visible object as a scale reference for estimating size or distance. | [Code](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) |

## 2024-08

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2024-08-01 | [Coarse Correspondences](https://arxiv.org/abs/2408.00754) | Cross-view tracking as a visual prompt | An external tracker marks corresponding objects across frames or viewpoints for a multimodal model without task-specific fine-tuning. | [Project](https://coarse-correspondence.github.io/) |

## 2024-07

| Date | Method ↗ paper | Mechanism | How it works | Resources |
|---|---|---|---|---|
| 2024-07-19 | [ZeroVLM](https://arxiv.org/abs/2407.14133) | Generated views for spatial prompting | Zero-1-to-3 synthesizes additional viewpoints from one image, and a view prompt guides the model through spatial comparisons. | [Code](https://github.com/zhouhao028/Iknow_up) |

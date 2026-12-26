# Method guide

[Home](../README.md) · [中文](../README.zh-CN.md) · [导读](all.md) · [Search](../index.html)

## 2026

| Method | Approach | Links |
|---|---|---|
| [Uspace](https://arxiv.org/abs/2612.41456) | StreamLink connects incoming patches to earlier frames, and shared hidden states support depth, camera pose, answer timing and question answering. | [GitHub](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace) |
| [PlanePruner](https://arxiv.org/abs/2612.40503) | The VSI-Bench pipeline estimates depth and camera parameters with LingBot-Map, learns geometry-aware feature updates and pools patches on shared planes. | — |
| [LSM-VLM](https://arxiv.org/abs/2612.30223) | The system retrieves an observed view when available and calls a world model to generate missing viewpoints along a planned route. | [Project](https://lsm-vlm.github.io/demo) |
| [Spatial-VCD](https://arxiv.org/abs/2612.19776) | In the reported ScanNet profile, VGGT processes all 32 frames while the VLM vision encoder processes four keyframes and the language model receives compact updates for the other 28. | — |
| [SMVP](https://arxiv.org/abs/2612.06846) | The method preserves distinctive cross-view matches and removes repeated content without camera poses or an external geometry model. | [Project](https://github.com/fanyunfeng-bit/SMVP) |
| [GPD](https://arxiv.org/abs/2610.12355) | The teacher gets routed depth, semantic or overhead cues and the reference answer, while only incorrect trajectories receive the extra distillation loss. | [GitHub](https://github.com/ZJU-REAL/GPD) |
| [Spatial-OPSD](https://arxiv.org/abs/2609.37055) | A teacher with geometry from perception and reconstruction tools supervises student-generated tokens during training without answer labels. | [GitHub](https://github.com/vermouth599/Spatial-OPSD) |
| [MVRD](https://arxiv.org/abs/2608.10864) | The student learns pairwise patch similarities from a geometry teacher and can run without the teacher at inference. | [GitHub](https://github.com/kietngt00/MVRD) |
| [Stream3D-VLM](https://arxiv.org/abs/2606.06891) | The model fuses incoming geometric features with video tokens, compresses them by voxel and learns when to answer during a stream. | [GitHub](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/) |
| [Spatial-TTT](https://arxiv.org/abs/2603.12255) | The model learns from dense 3D descriptions and updates a subset of weights over video chunks alongside sliding-window attention. | [GitHub](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/) |
| [Think3D](https://arxiv.org/abs/2601.13029) | The agent manipulates a reconstructed scene using camera poses as anchors, and Think3D-RL learns tool use from final-answer rewards. | [GitHub](https://github.com/zhangzaibin/spagent) |

## 2025

| Method | Approach | Links |
|---|---|---|
| [G²VLM](https://arxiv.org/abs/2511.21688) | The model first trains a geometry expert with 3D annotations and then jointly trains both experts with shared attention. | [GitHub](https://github.com/Sage-PhysicalAI/G2VLM) |
| [VLM²](https://arxiv.org/abs/2511.20644) | A sliding window retains recent observations while a fixed-capacity bank consolidates 3D-aware features for later retrieval. | [GitHub](https://github.com/sair-lab/VLM2) |
| [Cambrian-S](https://arxiv.org/abs/2511.04670) | The study trains on VSI-590K and separately tests a memory system that uses prediction errors to identify event boundaries. | [GitHub](https://github.com/cambrian-mllm/cambrian-s) · [Hugging Face](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) |
| [Spatial-SSRL](https://arxiv.org/abs/2510.27606) | Patch transformations, depth ordering and relative 3D positions supply automatically verifiable answers from RGB or RGB-D inputs. | [GitHub](https://github.com/InternLM/Spatial-SSRL) |
| [SpatialLadder](https://arxiv.org/abs/2510.08531) | The curriculum starts with object localization, adds spatial tasks across images and video, and ends with reinforcement learning from verifiable rewards. | [GitHub](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder) |
| [MindCube](https://arxiv.org/abs/2506.21458) | Joint training teaches the model to construct a cognitive map from limited views and use it to answer questions about unseen space. | [GitHub](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) |
| [Spatial-MLLM](https://arxiv.org/abs/2505.23747) | A VGGT backbone supplies structural features alongside a 2D visual encoder, and geometry also guides frame selection at inference. | [GitHub](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/) |
| [VLM-3R](https://arxiv.org/abs/2505.20279) | A CUT3R encoder supplies geometry tokens from monocular video for fusion with visual features during spatial instruction tuning. | [GitHub](https://github.com/VITA-Group/VLM-3R) · [Project](https://vlm-3r.github.io/) |
| [SpatialLLM](https://arxiv.org/abs/2505.00788) | Training pairs questions about object positions and orientations with conversations about more complex 3D relationships. | [Project](https://github.com/3d-spatial-reasoning/spatial-llm) |
| [SpatialReasoner](https://arxiv.org/abs/2504.20024) | The model predicts object locations and orientations, computes distances or angles, and uses these intermediate values to answer questions. | [GitHub](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/) |
| [SpaceR](https://arxiv.org/abs/2504.01805) | The training procedure extends GRPO to encourage layout inference on video questions and mixes in general multimodal examples. | [GitHub](https://github.com/OuyangKun10/SpaceR) |
| [SPAR](https://arxiv.org/abs/2503.22976) | The authors derive spatial questions from 3D ground truth and train on image inputs for single-view and multi-view reasoning. | [GitHub](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/) |
| [ST-Think / ST-R1](https://arxiv.org/abs/2503.12542) | Long reasoning traces initialize the model before a GRPO stage that incorporates reverse reasoning on spatial and temporal tasks. | [GitHub](https://github.com/WPR001/Ego-ST) |
| [SpatialCoT](https://arxiv.org/abs/2501.10074) | The model learns to connect image and language cues with coordinates before grounding multi-step navigation and manipulation plans. | [Project](https://spatialcot.github.io/) |

## 2024

| Method | Approach | Links |
|---|---|---|
| [SAT](https://arxiv.org/abs/2412.07755) | Training questions cover static relations and how they change when either the observer or an object moves. | [GitHub](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/) |
| [RoboSpatial](https://arxiv.org/abs/2411.16537) | Indoor and tabletop scans support instruction tuning on spatial relationships from observer, object and world perspectives. | [GitHub](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/) |
| [SpatialPrompt](https://arxiv.org/abs/2409.09788) | A zero-shot prompt asks the model to use a visible object as a scale reference for estimating size or distance. | [GitHub](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) |
| [Coarse Correspondences](https://arxiv.org/abs/2408.00754) | An external tracker marks corresponding objects across frames or viewpoints for a multimodal model without task-specific fine-tuning. | [Project](https://coarse-correspondence.github.io/) |
| [ZeroVLM](https://arxiv.org/abs/2407.14133) | Zero-1-to-3 synthesizes additional viewpoints from one image, and a view prompt guides the model through spatial comparisons. | [GitHub](https://github.com/zhouhao028/Iknow_up) |

# Benchmark guide

[Home](../README.md) · [All papers](all.md) · [Benchmarks](benchmarks.md) · [Methods](methods.md) · [Reviews and analyses](analysis.md) · [Scope](scope.md)

**53 selected papers.** Start with the visual evidence required by the question. Data links sometimes contain annotations, examples or a collection. Source imagery may require separate access.


## 2026-12

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-12-01 | [HiSpace](https://arxiv.org/abs/2612.00948) | Third-person video | Tracks people, gaze, object manipulation and paths to infer future or counterfactual outcomes. | [Project](https://hispace-bench.github.io/) |

## 2026-11

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-11-19 | [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | Streaming video with an advance query | Tests whether a model can identify when enough evidence has arrived to answer a spatial question. | [Project](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench) |
| 2026-11-01 | [ReconSpatial](https://arxiv.org/abs/2611.02026) | Multi-view images | Scores relative layout and metric placement separately when reconstructing objects in one coordinate frame. | [Project](https://hyperwjf.github.io/ReconSpatial/) |

## 2026-10

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-10-19 | [SpatialScout](https://arxiv.org/abs/2610.26659) | Interactive RGB views and camera poses | Tests whether an agent can explore rooms and map target objects with metric 3D boxes. | [Project](https://github.com/JesseZZZZZ/SpatialScout) |
| 2026-10-09 | [OccludeBench](https://arxiv.org/abs/2610.13790) | Masked photographs | Contrasts recovery of hidden objects from shadows or reflections with inference from scene context. | [Project](https://github.com/addisonwu05/OccludeBench) |
| 2026-10-02 | [SpatialMind-2K](https://arxiv.org/abs/2610.04139) | Driving and egocentric video prefixes | Tests distances, motion directions and spatial relations during and beyond the observed clip. | [Project](https://brack-wang.github.io/spatialmind/) |

## 2026-09

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-09-21 | [ReSTI](https://arxiv.org/abs/2609.24727) | Video and revised annotations | Rechecks spatiotemporal judgments against corrected timestamps, coordinate frames and units. | [Project](https://github.com/pengzhansun/ReSTI) · [Data](https://github.com/pengzhansun/ReSTI/blob/main/annotations/resti.jsonl) |
| 2026-09-01 | [Dyn-3D](https://arxiv.org/abs/2609.01059) | Rendered videos | Separates camera motion from changes in image appearance through controlled counterfactual scenes. | [Project](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl) |

## 2026-08

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-08-22 | [GUI-Primitives](https://arxiv.org/abs/2608.21832) | Interface screenshots | Changes only the relation in paired instructions to distinguish object localization from relational selection. | [Project](https://abrar2652.github.io/gui-primitives/) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) |

## 2026-07

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-07-09 | [MultiView-Bench](https://arxiv.org/abs/2607.08970) | Multi-view renderings | Tests whether object positions from different viewpoints can be integrated in a fixed world frame. | [Data](https://huggingface.co/datasets/suijinru/MultiViewBench) |
| 2026-07-01 | [MindEdit-Bench](https://arxiv.org/abs/2607.00491) | Indoor photo triplets | Tests how moving or rotating an object would change spatial relations and visibility across views. | [Project](https://zoda.zone/benchmarks/mindedit-bench/) · [Data](https://huggingface.co/datasets/ZODAOfficial/MindEdit-Bench) |

## 2026-06

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-06-26 | [SpatialUAV](https://arxiv.org/abs/2606.27876) | Low-altitude drone and ground views | Tests spatial relations, motion and correspondence between aerial and ground observations. | [Project](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV) |
| 2026-06-10 | [4DP-QA-Bench](https://arxiv.org/abs/2606.11568) | Video | Compares image-plane tracking with motion in a fixed reference frame to disentangle camera and object movement. | [Project](https://research.nvidia.com/labs/lpr/4dpqa/) |
| 2026-06-02 | [OVO-S-Bench](https://arxiv.org/abs/2606.03890) | Streaming egocentric video | Tests whether models retain spatial evidence beyond the current view and integrate it into a scene map. | [Project](https://internlm.github.io/OVO-S-Bench/) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) |

## 2026-05

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-05-29 | [SpatialAct](https://arxiv.org/abs/2605.31148) | Interactive 3D scenes | Compares single-step error correction with iterative action refinement from visual feedback. | [Project](https://tianhui-liu.github.io/projects/SpatialAct/) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) |
| 2026-05-16 | [EPIC-Bench](https://arxiv.org/abs/2605.17070) | Images and referring expressions | Tests fine-grained visual grounding for target localization, navigation and manipulation. | [Project](https://epic-bench.github.io/EPIC-Bench/) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) |

## 2026-04

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-04-27 | [ReVSI](https://arxiv.org/abs/2604.24300) | Indoor videos at controlled frame counts | Checks which spatial questions are answerable from the actual frames shown at each sampling budget. | [Project](https://3dlg-hcvc.github.io/revsi/) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) |

## 2026-03

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-03-13 | [SVCBench](https://arxiv.org/abs/2603.12703) | Streaming video | Checks object identities, visible counts and recurring events at multiple points in a stream. | [Project](https://buaa-colalab.github.io/SVCBench/) · [Data](https://huggingface.co/datasets/buaaplay/SVCBench) |
| 2026-03-04 | [SCP-Bench](https://arxiv.org/abs/2603.03944) | Video excerpts | Tests whether observed events support inferences about unseen past or future spatial states. | [Project](https://guangstrip.github.io/SCP-Bench/) · [Data](https://huggingface.co/datasets/GuangsTrip/SCP-Bench) |

## 2026-02

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-02-24 | [SpatiaLQA](https://arxiv.org/abs/2602.20901) | Indoor photographs | Tests how object relations constrain the order of steps in a physical task. | [Project](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA) |
| 2026-02-08 | [SSI-Bench](https://arxiv.org/abs/2602.07864) | Images of real structures | Requires ranking components using geometry, connectivity and physical constraints. | [Project](https://ssi-bench.github.io/) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) |
| 2026-02-03 | [SpatiaLab](https://arxiv.org/abs/2602.03916) | Real-world images | Tests position, depth, occlusion, orientation, scale, navigation and 3D geometry in varied scenes. | [Project](https://spatialab-reasoning.github.io/) · [Data](https://huggingface.co/datasets/ciol-research/SpatiaLab) |

## 2026-01

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2026-01-20 | [CityCube](https://arxiv.org/abs/2601.14339) | Multi-view urban images | Tests spatial reasoning across camera movements and viewpoints from vehicles, drones and satellites. | [Project](https://xhtshr.github.io/CityCube-project/) · [Data](https://huggingface.co/datasets/BigBro23/CityCube-Bench) |

## 2025-12

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-12-29 | [SpatialMosaic-Bench](https://arxiv.org/abs/2512.23365) | Multiple views | Requires combining fragmented observations when occlusion or small overlaps hide parts of a scene. | [Project](https://kanghee-lee.github.io/spatialmosaic/) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) |
| 2025-12-11 | [MMSI-Video-Bench](https://arxiv.org/abs/2512.10863) | Video and video pairs | Tests scene construction, motion, planning and prediction within and across videos. | [Project](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench) |

## 2025-11

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-11-26 | [SpatialBench](https://arxiv.org/abs/2511.21471) | Video | Uses 15 tasks to trace how perception, symbolic reasoning and causal inference support planning. | [Project](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench) |
| 2025-11-17 | [SpatialSky-Bench](https://arxiv.org/abs/2511.13269) | UAV imagery | Tests distance, height and landing safety from aerial perspectives. | [Project](https://github.com/linglingxiansen/SpatialSKy) · [Data](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark) |
| 2025-11-06 | [VSI-SUPER](https://arxiv.org/abs/2511.04670) | Long video | Tests long-range spatial recall and continuous counting as new observations arrive. | [Project](https://cambrian-mllm.github.io/cambrian-s/) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) |

## 2025-10

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-10-25 | [DynaSolidGeo](https://arxiv.org/abs/2510.22340) | Geometry diagrams and video | Varies solid geometry problems and scores intermediate reasoning as well as answers. The data link provides samples. | [Project](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) |

## 2025-09

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-09-29 | [SpinBench](https://arxiv.org/abs/2509.25390) | Images | Tests relative pose, rotation and changes of viewpoint with one or more objects. | [Project](https://spinbench25.github.io/) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) |
| 2025-09-23 | [SIBench](https://arxiv.org/abs/2509.18905) | Images and video | Groups 23 task settings into perception, spatial understanding and planning. | [Project](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) |
| 2025-09-22 | [MSMU-Bench](https://arxiv.org/abs/2509.17664) | Images with depth cues | Measures accuracy on quantitative spatial questions about physical dimensions and distances. | [Project](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU) |
| 2025-09-08 | [Ego3D-Bench](https://arxiv.org/abs/2509.06266) | Egocentric views | Tests object relations and metric distances across images from a moving observer. | [Project](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench) |

## 2025-08

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-08-19 | [RynnEC-Bench](https://arxiv.org/abs/2508.14160) | Egocentric video | Tests object properties, region segmentation and spatial judgments in camera and world coordinates. | [Project](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench) |

## 2025-06

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-06-26 | [MindCube](https://arxiv.org/abs/2506.21458) | Sparse views | Tests cognitive mapping, perspective shifts and hypothetical movements from limited observations. | [Project](https://mind-cube.github.io/) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) |
| 2025-06-04 | [RefSpatial-Bench](https://arxiv.org/abs/2506.04308) | Scene images | Requires locating an interaction point from an instruction that combines several spatial relations. | [Project](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) |
| 2025-06-03 | [OmniSpatial](https://arxiv.org/abs/2506.03135) | Images | Covers dynamics, relational logic, spatial interaction and perspective taking. | [Project](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial) |

## 2025-05

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-05-29 | [MMSI-Bench](https://arxiv.org/abs/2505.23764) | Multiple images | Requires matching overlapping views and reasoning about how objects, cameras and scenes change. | [Project](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench) |
| 2025-05-27 | [ViewSpatial-Bench](https://arxiv.org/abs/2505.21500) | Single image | Contrasts directions in the camera frame with directions from a person's viewpoint. | [Project](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) |
| 2025-05-27 | [Jigsaw-Puzzles](https://arxiv.org/abs/2505.20728) | Image tiles | Tests whether models can recover spatial structure and order from scrambled image patches. | [Data](https://huggingface.co/datasets/zesen01/Jigsaw-Puzzles) |
| 2025-05-08 | [SITE](https://arxiv.org/abs/2505.05456) | Images and video | Tests spatial visualization and orientation across static scenes, viewpoint changes and motion. | [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) |

## 2025-04

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-04-21 | [All-Angles Bench](https://arxiv.org/abs/2504.15280) | Multiple views | Tests object matching, relative position and camera pose across partially overlapping views. | [Project](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) |

## 2025-03

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-03-31 | [STI-Bench](https://arxiv.org/abs/2503.23765) | Real-world video | Tests estimates and predictions of object pose, displacement and motion in robot and driving scenes. | [Project](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench) |

## 2025-02

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2025-02-17 | [BSA](https://arxiv.org/abs/2502.11859) | Psychometric diagrams | Tests perception, spatial relations, orientation, mental rotation and visualization in nine experiments. | [Project](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility) |
| 2025-02-05 | [iVISPAR](https://arxiv.org/abs/2502.03214) | Interactive 2D or 3D puzzles | Requires planning and executing a sequence of tile moves to reach a target layout. | [Project](https://github.com/SharkyBamboozle/iVISPAR) |

## 2024-12

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2024-12-18 | [VSI-Bench](https://arxiv.org/abs/2412.14171) | Indoor video | Measures counting, metric estimation, relative layout, routes and appearance order from a walkthrough. | [Project](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) |
| 2024-12-17 | [SPHERE](https://arxiv.org/abs/2412.12693) | Scene images | Builds from basic relations to combined judgments involving proximity, viewpoints and physical constraints. | [Project](https://sphere-vlm.github.io/) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) |
| 2024-12-10 | [3DSRBench](https://arxiv.org/abs/2412.07825) | Natural images | Tests 3D height, location and orientation under common and unusual camera viewpoints. | [Project](https://3dsrbench.github.io/) · [Data](https://huggingface.co/datasets/ccvl/3DSRBench) |
| 2024-12-10 | [SAT Real](https://arxiv.org/abs/2412.07755) | Real-world images | Asks how spatial relationships change when the camera or an object moves. | [Project](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) |

## 2024-11

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2024-11-25 | [RoboSpatial-Home](https://arxiv.org/abs/2411.16537) | Indoor images | Tests spatial configuration, placement context and whether objects fit in available space. | [Project](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) |

## 2024-09

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2024-09-15 | [Q-Spatial Bench](https://arxiv.org/abs/2409.09788) | Single image | Asks for real-world sizes and distances from visual reference objects. | [Project](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) |

## 2024-08

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2024-08-30 | [MAPWise](https://arxiv.org/abs/2409.00255) | Choropleth maps | Tests how well models read geographic regions and compare values across a map. | [Project](https://map-wise.github.io/) · [Data](https://github.com/map-wise/mapwise-dataset) |

## 2024-07

| Date | Benchmark ↗ paper | Inputs | What the evaluation measures | Resources |
|---|---|---|---|---|
| 2024-07-02 | [VSP](https://arxiv.org/abs/2407.01863) | Diagrams and maps | Separates perception errors from planning errors in mazes, block arrangements, collisions and routes. | [Project](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning) |

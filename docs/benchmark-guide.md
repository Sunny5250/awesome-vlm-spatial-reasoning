# Benchmark guide

[Home](../README.md) · [中文](../README.zh-CN.md) · [Venues](venues.md) · [Code](code.md) · [All papers](all.md) · [Benchmarks](benchmarks.md) · [Methods](methods.md) · [Reviews and analyses](analysis.md) · [Scope](scope.md)

**53 selected papers.** Start with the visual evidence required by the question. Data links sometimes contain annotations, examples or a collection. Source imagery may require separate access.


## 2026-12

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-12-01 | [HiSpace](https://arxiv.org/abs/2612.00948) | Third-person video | [6,000 questions · 23.3 h](https://arxiv.org/abs/2612.00948) | Tracks people, gaze, object manipulation and paths to infer future or counterfactual outcomes. | [Project](https://hispace-bench.github.io/) |

## 2026-11

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-11-19 | [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | Streaming video with an advance query | [3,636 episodes · 9 tasks](https://arxiv.org/html/2611.25865) | Tests whether a model can identify when enough evidence has arrived to answer a spatial question. | [Code](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench) |
| 2026-11-01 | [ReconSpatial](https://arxiv.org/abs/2611.02026) | Multi-view images | [1,388 atomic items · 840 reconstructions · 346 navigation episodes](https://arxiv.org/html/2611.02026) | Scores relative layout and metric placement separately when reconstructing objects in one coordinate frame. | [GitHub](https://github.com/Hyperwjf/ReconSpatial) · [Project](https://hyperwjf.github.io/ReconSpatial/) |

## 2026-10

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-10-19 | [SpatialScout](https://arxiv.org/abs/2610.26659) | Interactive RGB views and camera poses | [3,140 targets · 80 scenes](https://arxiv.org/abs/2610.26659) | Tests whether an agent can explore rooms and map target objects with metric 3D boxes. | [Code](https://github.com/JesseZZZZZ/SpatialScout) |
| 2026-10-09 | [OccludeBench](https://arxiv.org/abs/2610.13790) | Masked photographs | [378 images](https://arxiv.org/html/2610.13790) | Contrasts recovery of hidden objects from shadows or reflections with inference from scene context. | [Code](https://github.com/addisonwu05/OccludeBench) |
| 2026-10-02 | [SpatialMind-2K](https://arxiv.org/abs/2610.04139) | Driving and egocentric video prefixes | [2,000 questions · 357 clips](https://arxiv.org/html/2610.04139) | Tests distances, motion directions and spatial relations during and beyond the observed clip. | [GitHub](https://github.com/Brack-Wang/spatialmind) · [Project](https://brack-wang.github.io/spatialmind/) |

## 2026-09

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-09-21 | [ReSTI](https://arxiv.org/abs/2609.24727) | Video and revised annotations | [1,782 retained questions](https://arxiv.org/abs/2609.24727) | Rechecks spatiotemporal judgments against corrected timestamps, coordinate frames and units. | [Data · GitHub](https://github.com/pengzhansun/ReSTI) · [Data](https://github.com/pengzhansun/ReSTI/blob/main/annotations/resti.jsonl) |
| 2026-09-01 | [Dyn-3D](https://arxiv.org/abs/2609.01059) | Rendered videos | [16,063 questions · 835 videos](https://arxiv.org/html/2609.01059) | Separates camera motion from changes in image appearance through controlled counterfactual scenes. | [Code](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl) |

## 2026-08

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-08-22 | [GUI-Primitives](https://arxiv.org/abs/2608.21832) | Interface screenshots | [994 items · 7 relations](https://arxiv.org/abs/2608.21832) | Changes only the relation in paired instructions to distinguish object localization from relational selection. | [Code](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/) |

## 2026-07

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-07-09 | [MultiView-Bench](https://arxiv.org/abs/2607.08970) | Multi-view renderings | [500 main trials · 5 variants](https://arxiv.org/html/2607.08970) | Tests whether object positions from different viewpoints can be integrated in a fixed world frame. | [Data](https://huggingface.co/datasets/suijinru/MultiViewBench) |
| 2026-07-01 | [MindEdit-Bench](https://arxiv.org/abs/2607.00491) | Indoor photo triplets | [1,003 questions · 120 scenes](https://arxiv.org/abs/2607.00491) | Tests how moving or rotating an object would change spatial relations and visibility across views. | [Data](https://huggingface.co/datasets/ZODAOfficial/MindEdit-Bench) · [Project](https://zoda.zone/benchmarks/mindedit-bench/) |

## 2026-06

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-06-26 | [SpatialUAV](https://arxiv.org/abs/2606.27876) | Low-altitude drone and ground views | [4,331 instances · 14 tasks](https://arxiv.org/abs/2606.27876) | Tests spatial relations, motion and correspondence between aerial and ground observations. | [Code](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV) |
| 2026-06-10 | [4DP-QA-Bench](https://arxiv.org/abs/2606.11568) | Video | [≈2,200 test samples](https://arxiv.org/abs/2606.11568) | Compares image-plane tracking with motion in a fixed reference frame to disentangle camera and object movement. | [Project](https://research.nvidia.com/labs/lpr/4dpqa/) |
| 2026-06-02 | [OVO-S-Bench](https://arxiv.org/abs/2606.03890) | Streaming egocentric video | [1,680 questions · 348 videos](https://arxiv.org/abs/2606.03890) | Tests whether models retain spatial evidence beyond the current view and integrate it into a scene map. | [Code](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/) |

## 2026-05

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-05-29 | [SpatialAct](https://arxiv.org/abs/2605.31148) | Interactive 3D scenes | [4,355 questions · 333 scenes](https://tianhui-liu.github.io/projects/SpatialAct/) | Compares single-step error correction with iterative action refinement from visual feedback. | [Code](https://github.com/tsinghua-fib-lab/SpatialAct) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) · [Project](https://tianhui-liu.github.io/projects/SpatialAct/) |
| 2026-05-16 | [EPIC-Bench](https://arxiv.org/abs/2605.17070) | Images and referring expressions | [≈6,600 image–text–mask triples · 23 tasks](https://arxiv.org/abs/2605.17070) | Tests fine-grained visual grounding for target localization, navigation and manipulation. | [Code](https://github.com/rxc205/EPIC-Bench-Eval) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) · [Project](https://epic-bench.github.io/EPIC-Bench/) |

## 2026-04

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-04-27 | [ReVSI](https://arxiv.org/abs/2604.24300) | Indoor videos at controlled frame counts | [381 scenes · 5 datasets](https://arxiv.org/abs/2604.24300) | Checks which spatial questions are answerable from the actual frames shown at each sampling budget. | [Code](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/) |

## 2026-03

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-03-13 | [SVCBench](https://arxiv.org/abs/2603.12703) | Streaming video | [1,000 questions · 4,576 query points](https://arxiv.org/abs/2603.12703) | Checks object identities, visible counts and recurring events at multiple points in a stream. | [Code](https://github.com/buaa-colalab/SVCBench) · [Data](https://huggingface.co/datasets/buaaplay/SVCBench) · [Project](https://buaa-colalab.github.io/SVCBench/) |
| 2026-03-04 | [SCP-Bench](https://arxiv.org/abs/2603.03944) | Video excerpts | [2,500 questions · 1,181 videos](https://arxiv.org/abs/2603.03944) | Tests whether observed events support inferences about unseen past or future spatial states. | [Data](https://huggingface.co/datasets/GuangsTrip/SCP-Bench) · [Project](https://guangstrip.github.io/SCP-Bench/) |

## 2026-02

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-02-24 | [SpatiaLQA](https://arxiv.org/abs/2602.20901) | Indoor photographs | [9,605 questions · 241 scenes](https://arxiv.org/abs/2602.20901) | Tests how object relations constrain the order of steps in a physical task. | [Code](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA) |
| 2026-02-08 | [SSI-Bench](https://arxiv.org/abs/2602.07864) | Images of real structures | [1,000 ranking questions](https://arxiv.org/abs/2602.07864) | Requires ranking components using geometry, connectivity and physical constraints. | [Code](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/) |
| 2026-02-03 | [SpatiaLab](https://arxiv.org/abs/2602.03916) | Real-world images | [1,400 questions · 30 tasks](https://arxiv.org/abs/2602.03916) | Tests position, depth, occlusion, orientation, scale, navigation and 3D geometry in varied scenes. | [GitHub](https://github.com/SpatiaLab-Reasoning/SpatiaLab) · [Data](https://huggingface.co/datasets/ciol-research/SpatiaLab) · [Project](https://spatialab-reasoning.github.io/) |

## 2026-01

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2026-01-20 | [CityCube](https://arxiv.org/abs/2601.14339) | Multi-view urban images | [5,022 questions · 5 dimensions](https://arxiv.org/abs/2601.14339) | Tests spatial reasoning across camera movements and viewpoints from vehicles, drones and satellites. | [Data](https://huggingface.co/datasets/BigBro23/CityCube-Bench) · [Project](https://xhtshr.github.io/CityCube-project/) |

## 2025-12

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-12-29 | [SpatialMosaic-Bench](https://arxiv.org/abs/2512.23365) | Multiple views | [1M questions · 11 tasks](https://arxiv.org/abs/2512.23365) | Requires combining fragmented observations when occlusion or small overlaps hide parts of a scene. | [Code](https://github.com/Kanghee-Lee/SpatialMosaic-project) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) · [Project](https://kanghee-lee.github.io/spatialmosaic/) |
| 2025-12-11 | [MMSI-Video-Bench](https://arxiv.org/abs/2512.10863) | Video and video pairs | [1,106 questions · 1,278 clips](https://arxiv.org/abs/2512.10863) | Tests scene construction, motion, planning and prediction within and across videos. | [Code](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench) |

## 2025-11

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-11-26 | [SpatialBench](https://arxiv.org/abs/2511.21471) | Video | [3,193 questions · 117 videos](https://arxiv.org/html/2511.21471) | Uses 15 tasks to trace how perception, symbolic reasoning and causal inference support planning. | [Code](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench) |
| 2025-11-17 | [SpatialSky-Bench](https://arxiv.org/abs/2511.13269) | UAV imagery | [≈1,000 questions · 13 tasks](https://arxiv.org/html/2511.13269) | Tests distance, height and landing safety from aerial perspectives. | [Code](https://github.com/linglingxiansen/SpatialSKy) · [Data](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark) |
| 2025-11-06 | [VSI-SUPER](https://arxiv.org/abs/2511.04670) | Long video | [10–240 min recall · 10–120 min counting](https://arxiv.org/html/2511.04670) | Tests long-range spatial recall and continuous counting as new observations arrive. | [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) |

## 2025-10

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-10-25 | [DynaSolidGeo](https://arxiv.org/abs/2510.22340) | Geometry diagrams and video | [503 seed questions](https://arxiv.org/abs/2510.22340) | Varies solid geometry problems and scores intermediate reasoning as well as answers. The data link provides samples. | [Code](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) · [Project](https://zgca-ai4edu.github.io/DynaSolidGeo) |

## 2025-09

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-09-29 | [SpinBench](https://arxiv.org/abs/2509.25390) | Images | [2,599 questions](https://arxiv.org/html/2509.25390) | Tests relative pose, rotation and changes of viewpoint with one or more objects. | [Code](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/) |
| 2025-09-23 | [SIBench](https://arxiv.org/abs/2509.18905) | Images and video | [23 task settings](https://arxiv.org/abs/2509.18905) | Groups 23 task settings into perception, spatial understanding and planning. | [Code](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) · [Project](https://sibench.github.io/Awesome-Visual-Spatial-Reasoning) |
| 2025-09-22 | [MSMU-Bench](https://arxiv.org/abs/2509.17664) | Images with depth cues | [≈1,000 held-out questions](https://arxiv.org/pdf/2509.17664#page=6) | Measures accuracy on quantitative spatial questions about physical dimensions and distances. | [Code](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU) |
| 2025-09-08 | [Ego3D-Bench](https://arxiv.org/abs/2509.06266) | Egocentric views | [8,600+ questions](https://arxiv.org/abs/2509.06266) | Tests object relations and metric distances across images from a moving observer. | [Code](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench) |

## 2025-08

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-08-19 | [RynnEC-Bench](https://arxiv.org/abs/2508.14160) | Egocentric video | [22 tasks · 10 held-out homes](https://arxiv.org/html/2508.14160) | Tests object properties, region segmentation and spatial judgments in camera and world coordinates. | [Code](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench) |

## 2025-06

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-06-26 | [MindCube](https://arxiv.org/abs/2506.21458) | Sparse views | [21,154 questions · 3,268 images](https://arxiv.org/abs/2506.21458) | Tests cognitive mapping, perspective shifts and hypothetical movements from limited observations. | [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) |
| 2025-06-04 | [RefSpatial-Bench](https://arxiv.org/abs/2506.04308) | Scene images | [100 localization + 100 placement queries](https://arxiv.org/html/2506.04308) | Requires locating an interaction point from an instruction that combines several spatial relations. | [Code](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer) |
| 2025-06-03 | [OmniSpatial](https://arxiv.org/abs/2506.03135) | Images | [8,400+ questions · 50 subcategories](https://arxiv.org/abs/2506.03135) | Covers dynamics, relational logic, spatial interaction and perspective taking. | [Code](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial) |

## 2025-05

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-05-29 | [MMSI-Bench](https://arxiv.org/abs/2505.23764) | Multiple images | [1,000 multiple-choice questions](https://arxiv.org/abs/2505.23764) | Requires matching overlapping views and reasoning about how objects, cameras and scenes change. | [Code](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench) |
| 2025-05-27 | [ViewSpatial-Bench](https://arxiv.org/abs/2505.21500) | Single image | [5,712 test samples · 5 tasks](https://arxiv.org/html/2505.21500) | Contrasts directions in the camera frame with directions from a person's viewpoint. | [Code](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) · [Project](https://zju-real.github.io/ViewSpatial-Page) |
| 2025-05-27 | [Jigsaw-Puzzles](https://arxiv.org/abs/2505.20728) | Image tiles | [1,100 images · 5 tasks](https://arxiv.org/abs/2505.20728) | Tests whether models can recover spatial structure and order from scrambled image patches. | [Data](https://huggingface.co/datasets/zesen01/Jigsaw-Puzzles) |
| 2025-05-08 | [SITE](https://arxiv.org/abs/2505.05456) | Images and video | [4,260 image questions · 3,808 video questions](https://arxiv.org/html/2505.05456) | Tests spatial visualization and orientation across static scenes, viewpoint changes and motion. | [Code](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/) |

## 2025-04

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-04-21 | [All-Angles Bench](https://arxiv.org/abs/2504.15280) | Multiple views | [2,100+ questions · 90 scenes](https://arxiv.org/abs/2504.15280) | Tests object matching, relative position and camera pose across partially overlapping views. | [Code](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) · [Project](https://danielchyeh.github.io/All-Angles-Bench) |

## 2025-03

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-03-31 | [STI-Bench](https://arxiv.org/abs/2503.23765) | Real-world video | [2,064 questions · 8 tasks](https://arxiv.org/pdf/2503.23765#page=3) | Tests estimates and predictions of object pose, displacement and motion in robot and driving scenes. | [Code](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench) |

## 2025-02

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2025-02-17 | [BSA](https://arxiv.org/abs/2502.11859) | Psychometric diagrams | [9 experiments · 5 abilities](https://arxiv.org/abs/2502.11859) | Tests perception, spatial relations, orientation, mental rotation and visualization in nine experiments. | [Code](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility) |
| 2025-02-05 | [iVISPAR](https://arxiv.org/abs/2502.03214) | Interactive 2D or 3D puzzles | [300 boards · 3 modalities](https://arxiv.org/html/2502.03214) | Requires planning and executing a sequence of tile moves to reach a target layout. | [Code](https://github.com/SharkyBamboozle/iVISPAR) |

## 2024-12

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2024-12-18 | [VSI-Bench](https://arxiv.org/abs/2412.14171) | Indoor video | [5,130 questions · 288 scenes](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) | Measures counting, metric estimation, relative layout, routes and appearance order from a walkthrough. | [Code](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io) |
| 2024-12-17 | [SPHERE](https://arxiv.org/abs/2412.12693) | Scene images | [2,285 questions](https://arxiv.org/html/2412.12693) | Builds from basic relations to combined judgments involving proximity, viewpoints and physical constraints. | [Code](https://github.com/zwenyu/SPHERE-VLM) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) · [Project](https://sphere-vlm.github.io/) |
| 2024-12-10 | [3DSRBench](https://arxiv.org/abs/2412.07825) | Natural images | [2,772 questions · 12 types](https://arxiv.org/abs/2412.07825) | Tests 3D height, location and orientation under common and unusual camera viewpoints. | [Data](https://huggingface.co/datasets/ccvl/3DSRBench) · [Project](https://3dsrbench.github.io/) |
| 2024-12-10 | [SAT Real](https://arxiv.org/abs/2412.07755) | Real-world images | [150 real-image questions](https://arxiv.org/abs/2412.07755) | Asks how spatial relationships change when the camera or an object moves. | [Code](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/) |

## 2024-11

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2024-11-25 | [RoboSpatial-Home](https://arxiv.org/abs/2411.16537) | Indoor images | [350 questions](https://arxiv.org/html/2411.16537) | Tests spatial configuration, placement context and whether objects fit in available space. | [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/) |

## 2024-09

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2024-09-15 | [Q-Spatial Bench](https://arxiv.org/abs/2409.09788) | Single image | [271 questions · 5 categories](https://arxiv.org/abs/2409.09788) | Asks for real-world sizes and distances from visual reference objects. | [Code](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) |

## 2024-08

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2024-08-30 | [MAPWise](https://arxiv.org/abs/2409.00255) | Choropleth maps | [3,000 questions · 3 regions](https://arxiv.org/abs/2409.00255) | Tests how well models read geographic regions and compare values across a map. | [Data · GitHub](https://github.com/map-wise/mapwise-dataset) · [Project](https://map-wise.github.io/) |

## 2024-07

| Date | Benchmark ↗ paper | Inputs | Scale ↗ source | What the evaluation measures | Resources |
|---|---|---|---|---|---|
| 2024-07-02 | [VSP](https://arxiv.org/abs/2407.01863) | Diagrams and maps | [4,400 questions · 10 tasks](https://arxiv.org/html/2407.01863) | Separates perception errors from planning errors in mazes, block arrangements, collisions and routes. | [Code](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning) |

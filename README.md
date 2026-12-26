<a id="top"></a>

# Awesome VLM Spatial Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

[![Papers](https://img.shields.io/badge/Papers-1,236-164766)](docs/all.md)
[![Benchmarks](https://img.shields.io/badge/Benchmarks-432-00796B)](docs/benchmarks.md)
[![Methods](https://img.shields.io/badge/Methods-880-335BA5)](docs/methods.md)
[![With code](https://img.shields.io/badge/With_code-338-82448D)](docs/code.md)
[![Updated](https://img.shields.io/badge/Updated-2026--12--26-455A64)](docs/scope.md)

**English · [简体中文](README.zh-CN.md)**　|　[All papers by date](docs/all.md) · [Code](docs/code.md) · [Venues](docs/venues.md) · [CSV](data/papers.csv) · [BibTeX](data/papers.bib) · [Offline search](index.html)

A reading list for **spatial reasoning in vision-language models**. Explore how models estimate distances, connect different views, remember a room and plan actions from images, video or 3D observations.

**26 Jun 2024 – 26 Dec 2026** · 858 core papers and 378 related works. [432 benchmark papers](docs/benchmarks.md) and [880 methods](docs/methods.md) overlap by 122 papers. [46 surveys and analyses](docs/analysis.md) and [25 earlier foundations](docs/foundations.md) have separate reading lists.

**Start with a survey**　[Spatial understanding in LLMs and VLMs](https://aclanthology.org/2026.aacl-long.67/) · [Training data](https://arxiv.org/abs/2610.19108) · [Tasks, benchmarks and methods](https://arxiv.org/abs/2511.15722) · [All surveys](#topic-reviews)

## Contents

| Find a starting point | Explore the literature | Work with the data |
|---|---|---|
| [Methods with code](#methods) | [Latest papers](#latest) | [Datasets and scale](#datasets) |
| [Recommended benchmarks](#benchmarks) | [Conference highlights](#venues) | [All 17 topics](#topics) |
| [Reading paths](#reading) | [Paper tree](#tree) · [Timeline](#timeline) | [Citation and contributions](#contribute) |

<a id="methods"></a>

## Methods with code

Select a **method** to read its paper or **Code** to inspect its implementation. Stars refer to the linked public repository. Rows follow first release month. The selection covers different mechanisms and computing requirements.

| Method ↗ paper | First seen | Venue | Key idea | Links | Stars |
|---|---|---|---|---|---|
| [Uspace](https://arxiv.org/abs/2612.41456) | 2026-12 | arXiv | Joint streaming reconstruction and reasoning | [Code](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace) | [![H-EmbodVis/Uspace](https://img.shields.io/github/stars/H-EmbodVis/Uspace?style=social)](https://github.com/H-EmbodVis/Uspace) |
| [GPD](https://arxiv.org/abs/2610.12355) | 2026-10 | arXiv | Question-dependent geometric supervision | [Code](https://github.com/ZJU-REAL/GPD) | [![ZJU-REAL/GPD](https://img.shields.io/github/stars/ZJU-REAL/GPD?style=social)](https://github.com/ZJU-REAL/GPD) |
| [Spatial-OPSD](https://arxiv.org/abs/2609.37055) | 2026-09 | arXiv | Label-free on-policy self-distillation | [Code](https://github.com/vermouth599/Spatial-OPSD) | [![vermouth599/Spatial-OPSD](https://img.shields.io/github/stars/vermouth599/Spatial-OPSD?style=social)](https://github.com/vermouth599/Spatial-OPSD) |
| [MVRD](https://arxiv.org/abs/2608.10864) | 2026-08 | [NeurIPS 2026](https://openreview.net/forum?id=VZx7BlptSD) | Distillation of cross-view patch relations | [Code](https://github.com/kietngt00/MVRD) | [![kietngt00/MVRD](https://img.shields.io/github/stars/kietngt00/MVRD?style=social)](https://github.com/kietngt00/MVRD) |
| [Stream3D-VLM](https://arxiv.org/abs/2606.06891) | 2026-06 | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1896.pdf) | Incremental geometry and voxel compression | [Code](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/) | [![hanxunyu/Stream3D-VLM](https://img.shields.io/github/stars/hanxunyu/Stream3D-VLM?style=social)](https://github.com/hanxunyu/Stream3D-VLM) |
| [Spatial-TTT](https://arxiv.org/abs/2603.12255) | 2026-03 | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10554.pdf) | Test-time updates to fast weights | [Code](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/) | [![THU-SI/Spatial-TTT](https://img.shields.io/github/stars/THU-SI/Spatial-TTT?style=social)](https://github.com/THU-SI/Spatial-TTT) |
| [Think3D](https://arxiv.org/abs/2601.13029) | 2026-01 | arXiv | Interactive exploration of reconstructed point clouds | [Code](https://github.com/zhangzaibin/spagent) | [![zhangzaibin/spagent](https://img.shields.io/github/stars/zhangzaibin/spagent?style=social)](https://github.com/zhangzaibin/spagent) |
| [G²VLM](https://arxiv.org/abs/2511.21688) | 2025-11 | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_G2VLM_Geometry_Grounded_Vision_Language_Model_with_Unified_3D_Reconstruction_CVPR_2026_paper.html) | Joint geometric and semantic experts | [Code](https://github.com/Sage-PhysicalAI/G2VLM) | [![Sage-PhysicalAI/G2VLM](https://img.shields.io/github/stars/Sage-PhysicalAI/G2VLM?style=social)](https://github.com/Sage-PhysicalAI/G2VLM) |
| [VLM²](https://arxiv.org/abs/2511.20644) | 2025-11 | [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4761.pdf) | Working and episodic memory | [Code](https://github.com/sair-lab/VLM2) | [![sair-lab/VLM2](https://img.shields.io/github/stars/sair-lab/VLM2?style=social)](https://github.com/sair-lab/VLM2) |
| [Cambrian-S](https://arxiv.org/abs/2511.04670) | 2025-11 | [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) | Spatial instruction tuning and predictive memory | [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) | [![cambrian-mllm/cambrian-s](https://img.shields.io/github/stars/cambrian-mllm/cambrian-s?style=social)](https://github.com/cambrian-mllm/cambrian-s) |
| [Spatial-SSRL](https://arxiv.org/abs/2510.27606) | 2025-10 | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Spatial-SSRL_Enhancing_Spatial_Understanding_via_Self-Supervised_Reinforcement_Learning_CVPR_2026_paper.html) | Self-supervised spatial rewards | [Code](https://github.com/InternLM/Spatial-SSRL) | [![InternLM/Spatial-SSRL](https://img.shields.io/github/stars/InternLM/Spatial-SSRL?style=social)](https://github.com/InternLM/Spatial-SSRL) |
| [MindCube](https://arxiv.org/abs/2506.21458) | 2025-06 | [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) | Map generation before reasoning | [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) | [![mll-lab-nu/MindCube](https://img.shields.io/github/stars/mll-lab-nu/MindCube?style=social)](https://github.com/mll-lab-nu/MindCube) |
| [Spatial-MLLM](https://arxiv.org/abs/2505.23747) | 2025-05 | [NeurIPS 2025](https://openreview.net/forum?id=RnXS7aK4rK) | Dual semantic and geometric encoders | [Code](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/) | [![THU-SI/Spatial-MLLM](https://img.shields.io/github/stars/THU-SI/Spatial-MLLM?style=social)](https://github.com/THU-SI/Spatial-MLLM) |
| [SpatialReasoner](https://arxiv.org/abs/2504.20024) | 2025-04 | [NeurIPS 2025](https://openreview.net/forum?id=hFaXVjRFHI) | Explicit intermediate 3D vectors | [Code](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/) | [![johnson111788/SpatialReasoner](https://img.shields.io/github/stars/johnson111788/SpatialReasoner?style=social)](https://github.com/johnson111788/SpatialReasoner) |
| [SpaceR](https://arxiv.org/abs/2504.01805) | 2025-04 | arXiv | Map imagination with verifiable rewards | [Code](https://github.com/OuyangKun10/SpaceR) | [![OuyangKun10/SpaceR](https://img.shields.io/github/stars/OuyangKun10/SpaceR?style=social)](https://github.com/OuyangKun10/SpaceR) |
| [SPAR](https://arxiv.org/abs/2503.22976) | 2025-03 | [NeurIPS 2025](https://openreview.net/forum?id=GzgPleFl8f) | Image supervision from 3D scene annotations | [Code](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/) | [![LogosIntelligenceLab/SPAR](https://img.shields.io/github/stars/LogosIntelligenceLab/SPAR?style=social)](https://github.com/LogosIntelligenceLab/SPAR) |
| [RoboSpatial](https://arxiv.org/abs/2411.16537) | 2024-11 | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) | Reference frames for robotic tasks | [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/) | [![NVlabs/RoboSpatial](https://img.shields.io/github/stars/NVlabs/RoboSpatial?style=social)](https://github.com/NVlabs/RoboSpatial) |
| [LLaVA-3D](https://arxiv.org/abs/2409.18125) | 2024-09 | [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1603) | 3D position embeddings for image patches | [Code](https://github.com/ZCMax/LLaVA-3D) · [Project](https://zcmax.github.io/projects/LLaVA-3D/) | [![ZCMax/LLaVA-3D](https://img.shields.io/github/stars/ZCMax/LLaVA-3D?style=social)](https://github.com/ZCMax/LLaVA-3D) |

[All 338 papers with code](docs/code.md) · [32 method profiles with implementation notes](docs/method-guide.md) · [All methods](docs/methods.md) · [↑ Contents](#top)

<a id="benchmarks"></a>

## Recommended benchmarks

Each row asks a different spatial question. Follow the benchmark name for the paper and [compare dataset sizes](#datasets) before choosing a protocol.

| Benchmark ↗ paper | First seen | Venue | Question | Links | Stars |
|---|---|---|---|---|---|
| [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | 2026-11 | arXiv | When is there enough evidence to answer? | [Code](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench) | [![shamanneo/prospace](https://img.shields.io/github/stars/shamanneo/prospace?style=social)](https://github.com/shamanneo/prospace) |
| [SpatialScout](https://arxiv.org/abs/2610.26659) | 2026-10 | arXiv | Where are the targets after active exploration? | [Code](https://github.com/JesseZZZZZ/SpatialScout) | [![JesseZZZZZ/SpatialScout](https://img.shields.io/github/stars/JesseZZZZZ/SpatialScout?style=social)](https://github.com/JesseZZZZZ/SpatialScout) |
| [OccludeBench](https://arxiv.org/abs/2610.13790) | 2026-10 | arXiv | What do shadows and reflections reveal? | [Code](https://github.com/addisonwu05/OccludeBench) | [![addisonwu05/OccludeBench](https://img.shields.io/github/stars/addisonwu05/OccludeBench?style=social)](https://github.com/addisonwu05/OccludeBench) |
| [Dyn-3D](https://arxiv.org/abs/2609.01059) | 2026-09 | arXiv | What moved, the object or the camera? | [Code](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl) | [![InkMindSpace/Dyn-3D](https://img.shields.io/github/stars/InkMindSpace/Dyn-3D?style=social)](https://github.com/InkMindSpace/Dyn-3D) |
| [OVO-S-Bench](https://arxiv.org/abs/2606.03890) | 2026-06 | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2374/) | Can a model remember a place outside its current view? | [Code](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/) | [![InternLM/OVO-S-Bench](https://img.shields.io/github/stars/InternLM/OVO-S-Bench?style=social)](https://github.com/InternLM/OVO-S-Bench) |
| [ReVSI](https://arxiv.org/abs/2604.24300) | 2026-04 | [ICML 2026](https://openreview.net/forum?id=FTC7najzZT) | Do the sampled frames contain the evidence? | [Code](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/) | [![3dlg-hcvc/revsi](https://img.shields.io/github/stars/3dlg-hcvc/revsi?style=social)](https://github.com/3dlg-hcvc/revsi) |
| [MMSI-Video-Bench](https://arxiv.org/abs/2512.10863) | 2025-12 | arXiv | How does a scene change across videos? | [Code](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench) | [![Sage-PhysicalAI/MMSI-Video-Bench](https://img.shields.io/github/stars/Sage-PhysicalAI/MMSI-Video-Bench?style=social)](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) |
| [VSI-SUPER](https://arxiv.org/abs/2511.04670) | 2025-11 | [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) | Can a stream support long-range recall and counting? | [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) | [![cambrian-mllm/cambrian-s](https://img.shields.io/github/stars/cambrian-mllm/cambrian-s?style=social)](https://github.com/cambrian-mllm/cambrian-s) |
| [MindCube](https://arxiv.org/abs/2506.21458) | 2025-06 | [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) | Can sparse views support an imagined move? | [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) | [![mll-lab-nu/MindCube](https://img.shields.io/github/stars/mll-lab-nu/MindCube?style=social)](https://github.com/mll-lab-nu/MindCube) |
| [RefSpatial-Bench](https://arxiv.org/abs/2506.04308) | 2025-06 | [NeurIPS 2025](https://openreview.net/forum?id=OGxalNUHbJ) | Which point satisfies several spatial constraints? | [Code](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer) | [![Zhoues/RoboRefer](https://img.shields.io/github/stars/Zhoues/RoboRefer?style=social)](https://github.com/Zhoues/RoboRefer) |
| [MMSI-Bench](https://arxiv.org/abs/2505.23764) | 2025-05 | [ICLR 2026](https://openreview.net/forum?id=gHRoX4vXm3) | Can different views be put into one scene? | [Code](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench) | [![Sage-PhysicalAI/MMSI-Bench](https://img.shields.io/github/stars/Sage-PhysicalAI/MMSI-Bench?style=social)](https://github.com/Sage-PhysicalAI/MMSI-Bench) |
| [VSI-Bench](https://arxiv.org/abs/2412.14171) | 2024-12 | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.html) | What are the distances and routes in a walkthrough? | [Code](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io) | [![vision-x-nyu/thinking-in-space](https://img.shields.io/github/stars/vision-x-nyu/thinking-in-space?style=social)](https://github.com/vision-x-nyu/thinking-in-space) |
| [Q-Spatial Bench](https://arxiv.org/abs/2409.09788) | 2024-09 | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.947/) | Can reference objects give a real-world scale? | [Code](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) | [![andrewliao11/Q-Spatial-Bench-code](https://img.shields.io/github/stars/andrewliao11/Q-Spatial-Bench-code?style=social)](https://github.com/andrewliao11/Q-Spatial-Bench-code) |

[All 432 benchmark papers](docs/benchmarks.md) · [53 detailed profiles](docs/benchmark-guide.md) · [↑ Contents](#top)

<a id="latest"></a>

## Latest papers

Selected December 2026 releases. `B` benchmark · `M` method · `B+M` both · `A` analysis · `S` survey.

- `2026-12 M` **Uspace** · [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) · [Code](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace)
- `2026-12 M` [PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning](https://arxiv.org/abs/2612.40503)
- `2026-12 B` [Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space](https://arxiv.org/abs/2612.39846)
- `2026-12 B` **BeyondSight** · [Active Spatial Reasoning Beyond Local Perception](https://arxiv.org/abs/2612.38762)
- `2026-12 B` **CameraShortcut** · [Turn or Move? Vision-Language Models Cannot Tell When the Camera Does Both](https://arxiv.org/abs/2612.29751)

[All December releases](docs/all.md#2026-12) · [2025](docs/all.md#2025-12) · [2024](docs/all.md#2024-12)

<a id="venues"></a>

## Conference highlights

[517 papers by venue](docs/venues.md). Numbers count papers in this collection. † marks 18 venue labels based on author statements. Findings and satellite tracks have their own links. Each selection below links to the full event list.

- **2026**　[AAAI (11)](docs/venues.md#v-aaai2026) · [AACL (2)](docs/venues.md#v-aacl2026) · [AACL Findings (1)](docs/venues.md#v-aaclfindings2026) · [ACCV (1)](docs/venues.md#v-accv2026) · [ACL (10)](docs/venues.md#v-acl2026) · [ACL Findings (4)](docs/venues.md#v-aclfindings2026) · [ACL SRW (1)](docs/venues.md#v-aclsrw2026) · [ACM MM (17)](docs/venues.md#v-acmmm2026) · [BMVC (1)](docs/venues.md#v-bmvc2026) · [COLM (1)](docs/venues.md#v-colm2026) · [CVPR (58)](docs/venues.md#v-cvpr2026) · [CVPR Findings (15)](docs/venues.md#v-cvprfindings2026) · [CoRL (2)](docs/venues.md#v-corl2026) · [CogSci (1)](docs/venues.md#v-cogsci2026) · [EACL (1)](docs/venues.md#v-eacl2026) · [ECCV (59)](docs/venues.md#v-eccv2026) · [EMNLP (15)](docs/venues.md#v-emnlp2026) · [EMNLP Findings (11)](docs/venues.md#v-emnlpfindings2026) · [HRI (1)](docs/venues.md#v-hri2026) · [ICASSP (1)](docs/venues.md#v-icassp2026) · [ICLR (43)](docs/venues.md#v-iclr2026) · [ICME (1)](docs/venues.md#v-icme2026) · [ICML (25)](docs/venues.md#v-icml2026) · [ICRA (1)](docs/venues.md#v-icra2026) · [IJCAI (1)](docs/venues.md#v-ijcai2026) · [IROS (4)](docs/venues.md#v-iros2026) · [MICCAI (1)](docs/venues.md#v-miccai2026) · [NeurIPS (54)](docs/venues.md#v-neurips2026) · [UIST (1)](docs/venues.md#v-uist2026) · [WACV (7)](docs/venues.md#v-wacv2026)
- **2025**　[AAAI (2)](docs/venues.md#v-aaai2025) · [AACL (1)](docs/venues.md#v-aacl2025) · [ACL (7)](docs/venues.md#v-acl2025) · [ACL AnalogyANGLE (1)](docs/venues.md#v-aclanalogyangle2025) · [ACL Demo (1)](docs/venues.md#v-acldemo2025) · [ACL Findings (1)](docs/venues.md#v-aclfindings2025) · [ACM MM (7)](docs/venues.md#v-acmmm2025) · [COLM (2)](docs/venues.md#v-colm2025) · [CVPR (25)](docs/venues.md#v-cvpr2025) · [EMNLP (5)](docs/venues.md#v-emnlp2025) · [EMNLP Findings (7)](docs/venues.md#v-emnlpfindings2025) · [ICCV (25)](docs/venues.md#v-iccv2025) · [ICCVW (1)](docs/venues.md#v-iccvw2025) · [ICLR (8)](docs/venues.md#v-iclr2025) · [ICME (1)](docs/venues.md#v-icme2025) · [ICML (5)](docs/venues.md#v-icml2025) · [IJCAI (1)](docs/venues.md#v-ijcai2025) · [IROS (3)](docs/venues.md#v-iros2025) · [NAACL (1)](docs/venues.md#v-naacl2025) · [NAACL Findings (1)](docs/venues.md#v-naaclfindings2025) · [NeurIPS (42)](docs/venues.md#v-neurips2025) · [RSS (1)](docs/venues.md#v-rss2025) · [SIGSPATIAL (1)](docs/venues.md#v-sigspatial2025) · [WACV (1)](docs/venues.md#v-wacv2025)
- **2024**　[ACL Findings (2)](docs/venues.md#v-aclfindings2024) · [ACM MM (2)](docs/venues.md#v-acmmm2024) · [ECCV (3)](docs/venues.md#v-eccv2024) · [EMNLP (3)](docs/venues.md#v-emnlp2024) · [EMNLP Findings (1)](docs/venues.md#v-emnlpfindings2024) · [NeurIPS (4)](docs/venues.md#v-neurips2024)
- **Journal**　[Artificial Intelligence Review (1)](docs/venues.md#v-artificial-intelligence-review)

### NeurIPS 2026　[All 54](docs/venues.md#v-neurips2026)

- `2026-11 B` [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) · [Code](https://github.com/dyfcalid/Lost-on-Campus) · [Project](https://dyfcalid.github.io/Lost-on-Campus)
- `2026-11 B` [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) · [Code](https://github.com/VITA-Group/VeriWorld) · [Data](https://huggingface.co/datasets/yanyanzheng96/VeriWorld)
- `2026-08 M` **MVRD** · [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) · [Code](https://github.com/kietngt00/MVRD)

### EMNLP 2026　[All 15](docs/venues.md#v-emnlp2026)

- `2026-09 M` [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) · **Smol-VL-BLV** · [Code](https://github.com/Shreyansh262/Small-Yet-Assistive) · [Project](https://smol-vl-blv.github.io/Smol-VL-BLV-website)
- `2026-08 B` [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) · [Code](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/)
- `2026-06 B` [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) · [Code](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/)

### ECCV 2026　[All 59](docs/venues.md#v-eccv2026)

- `2026-06 B+M` **Stream3D-Bench** · [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) · [Code](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/)
- `2026-03 B` [SVCBench: A Streaming Video Counting Benchmark for Spatial-Temporal State Maintenance](https://arxiv.org/abs/2603.12703) · [Code](https://github.com/buaa-colalab/SVCBench) · [Data](https://huggingface.co/datasets/buaaplay/SVCBench) · [Project](https://buaa-colalab.github.io/SVCBench/)
- `2026-03 M` [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) · [Code](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/)

### ICML 2026　[All 25](docs/venues.md#v-icml2026)

- `2026-07 M` [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) · [Code](https://github.com/xiaomi-research/spatio-lm)
- `2026-04 B` [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) · [Code](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/)
- `2026-02 B` **SSI-Bench** · [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) · [Code](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/)

### CVPR 2026　[All 58](docs/venues.md#v-cvpr2026)

- `2026-02 B+M` [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) · [Code](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA)
- `2025-11 M` **G²VLM** · [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) · [Code](https://github.com/Sage-PhysicalAI/G2VLM)
- `2025-11 B+M` **SpatialSky-Bench** · [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) · [Code](https://github.com/linglingxiansen/SpatialSKy) · [Data](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark)

### ICLR 2026　[All 43](docs/venues.md#v-iclr2026)

- `2025-11 B+M` **VSI-SUPER** · [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) · [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/)
- `2025-10 M` [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) · [Code](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder)
- `2025-09 B` [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) · [Code](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/)

### NeurIPS 2025　[All 42](docs/venues.md#v-neurips2025)

- `2025-09 B+M` **MSMU-Bench** · [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) · [Code](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU)
- `2025-06 B+M` **RefSpatial-Bench** · [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) · [Code](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer)
- `2025-05 M` [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) · [Code](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/)

### ICCV 2025　[All 25](docs/venues.md#v-iccv2025)

- `2025-05 B` [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) · [Code](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/)
- `2025-03 B` [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) · [Code](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench)
- `2024-09 M` [LLaVA-3D: A Simple yet Effective Pathway to Empowering LMMs with 3D-awareness](https://arxiv.org/abs/2409.18125) · [Code](https://github.com/ZCMax/LLaVA-3D) · [Project](https://zcmax.github.io/projects/LLaVA-3D/)

### CVPR 2025　[All 25](docs/venues.md#v-cvpr2025)

- `2024-12 B` **VSI-Bench** · [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) · [Code](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io)
- `2024-11 M` [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://arxiv.org/abs/2412.00493) · [Code](https://github.com/LaVi-Lab/Video-3D-LLM)
- `2024-11 B+M` **RoboSpatial-Home** · [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) · [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/)

[↑ Contents](#top)

<a id="tree"></a>

## Paper tree

![Four families of methods with twelve mechanisms and twenty-four papers](assets/paper-tree.svg)

[Open the 24 papers in the tree](docs/atlas.md#paper-tree) · [Browse all topics](#topics)

<a id="timeline"></a>

## Timeline

![Spatial evaluation, methods and diagnostics from 2024 to 2026](assets/timeline.svg)

[Open the 15 timeline papers](docs/atlas.md#timeline) · [Month-by-month index](docs/all.md) · [Earlier foundations](docs/foundations.md)

<a id="reading"></a>

## Reading paths

**How much of a room must the model see?** Start with [VSI-Bench](https://arxiv.org/abs/2412.14171) for a walkthrough. Compare [ReVSI](https://arxiv.org/abs/2604.24300) for evidence at a fixed frame budget and [ProSpace-Bench](https://arxiv.org/abs/2611.25865) for the first answerable moment in a stream. Check the question denominator, source frames decoded and visual tokens processed at each step.

**Can the model put different views into one coordinate frame?** [MMSI-Bench](https://arxiv.org/abs/2505.23764) tests how observations fit together. [Disjoint-3DQA](https://arxiv.org/abs/2505.24257) separates the evidence across views. [MindCube](https://arxiv.org/abs/2506.21458) asks what a change in viewpoint would reveal.

**What stays in memory?** Compare the events retained by [Cambrian-S](https://arxiv.org/abs/2511.04670), the working and episodic stores of [VLM²](https://arxiv.org/abs/2511.20644) and the fast weights in [Spatial-TTT](https://arxiv.org/abs/2603.12255). Look for what resets when a new scene begins.

<details>
<summary>More comparisons by evidence, training signal and inference cost</summary>

#### Choose a benchmark by the evidence it requires

| Question | Starting points | What changes |
|---|---|---|
| Must the agent collect the evidence? | [BeyondSight](https://arxiv.org/abs/2612.38762) · [SpatialScout](https://arxiv.org/abs/2610.26659) | Views are chosen during interaction. Evidence can be distributed across rooms. |
| Does a correct attribute imply a correct joint answer? | [SpaReCo-Bench](https://arxiv.org/abs/2612.00896) · [SpatialCF-Bench](https://arxiv.org/abs/2611.38120) | A shared scene or a paired counterfactual exposes contradictory answers. |
| When can the model answer? | [ProSpace-Bench](https://arxiv.org/abs/2611.25865) · [Stream3D-VLM](https://arxiv.org/abs/2606.06891) | Only the prefix of the stream is visible. |
| Are labels and inputs sufficient? | [ReSTI](https://arxiv.org/abs/2609.24727) · [ReVSI](https://arxiv.org/abs/2604.24300) | The timestamp, reference frame, unit or frame budget changes what can be judged. |
| Can the model update an unseen configuration? | [MindEdit-Bench](https://arxiv.org/abs/2607.00491) · [MindCube](https://arxiv.org/abs/2506.21458) | An edit or a viewpoint shift changes the implied state. |
| Can it recover the room from a walkthrough? | [MMSI-Video-Bench](https://arxiv.org/abs/2512.10863) · [VSI-Bench](https://arxiv.org/abs/2412.14171) | The camera moves. Estimation, order and route questions require different evidence. |
| Can it connect separated views? | [Disjoint-3DQA](https://arxiv.org/abs/2505.24257) · [MMSI-Bench](https://arxiv.org/abs/2505.23764) | Shared objects and camera motion help align observations. |
| What can one image tell us? | [3DSRBench](https://arxiv.org/abs/2412.07825) · [Q-Spatial Bench](https://arxiv.org/abs/2409.09788) | Orientation, depth order and metric scale require different cues. |

#### Choose a method by what it stores or learns

| Family | Representative papers | Check before comparing |
|---|---|---|
| Geometry inside a streaming model | [Uspace](https://arxiv.org/abs/2612.41456) · [Stream3D-VLM](https://arxiv.org/abs/2606.06891) · [G²VLM](https://arxiv.org/abs/2511.21688) | Which model produces depth or pose? Is it trained jointly? |
| Compression across views | [PlanePruner](https://arxiv.org/abs/2612.40503) · [Spatial-VCD](https://arxiv.org/abs/2612.19776) · [SMVP](https://arxiv.org/abs/2612.06846) | Count source frames, encoder calls, external features and tokens separately. |
| Distillation | [SpatialOPSD](https://arxiv.org/abs/2610.11366) · [Spatial-OPSD](https://arxiv.org/abs/2609.37055) · [MVRD](https://arxiv.org/abs/2608.10864) | The two OPSD papers use different teachers. One uses coding-agent traces, the other privileged geometry. |
| Persistent state | [Spatial-TTT](https://arxiv.org/abs/2603.12255) · [VLM²](https://arxiv.org/abs/2511.20644) · [Cambrian-S](https://arxiv.org/abs/2511.04670) | What persists across frames? What resets between episodes? |
| Reward and supervision | [Spatial-SSRL](https://arxiv.org/abs/2510.27606) · [SpaceR](https://arxiv.org/abs/2504.01805) · [SPAR](https://arxiv.org/abs/2503.22976) | Distinguish reward signals, reference answers, synthetic data and geometry labels. |
| Coordinates and maps | [MindCube](https://arxiv.org/abs/2506.21458) · [SpatialReasoner](https://arxiv.org/abs/2504.20024) · [SpatialCoT](https://arxiv.org/abs/2501.10074) | Is the map supplied, predicted, learned or elicited by a prompt? |
| Spatial features | [Spatial-MLLM](https://arxiv.org/abs/2505.23747) · [Video-3D LLM](https://arxiv.org/abs/2412.00493) · [LLaVA-3D](https://arxiv.org/abs/2409.18125) | Distinguish RGB-only observations from depth, calibrated poses or point clouds. |

#### Reading a result

- **Is the necessary evidence visible?** [ReVSI](https://arxiv.org/abs/2604.24300) provides frame-budget-specific variants. Track the question set as well as the number of frames.
- **Did vision contribute?** [Visual Credit Audit](https://arxiv.org/abs/2607.27069) distinguishes answer correctness, extra support from the image and response to relation changes.
- **Which capability improved?** Separate numeric estimates, configuration, temporal order and planning. [Thinking in Space](https://arxiv.org/abs/2412.14171) probes cognitive maps on relative distance. That result concerns a particular subtask.
- **What is being counted?** Roles overlap for 122 papers. Each paper has one catalogue entry. The counts measure papers, so a suite containing many tasks can still contribute just one.

</details>

<a id="datasets"></a>

## Datasets and scale

53 benchmark profiles by first release year. Select a **scale** for the primary source. Counts may refer to a split, questions, scenes, tasks or episodes. Data links may contain only annotations or samples. Image access can require a separate license.

### 2026 · 23

| Benchmark ↗ paper | Inputs | Scale ↗ source | What it tests | Resources |
|---|---|---|---|---|
| [HiSpace](https://arxiv.org/abs/2612.00948) | Third-person video | [6,000 questions · 23.3 h](https://arxiv.org/abs/2612.00948) | Tracks people, gaze, object manipulation and paths to infer future or counterfactual outcomes. | [Project](https://hispace-bench.github.io/) |
| [ProSpace-Bench](https://arxiv.org/abs/2611.25865) | Streaming video with an advance query | [3,636 episodes · 9 tasks](https://arxiv.org/html/2611.25865) | Tests whether a model can identify when enough evidence has arrived to answer a spatial question. | [Code](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench) |
| [ReconSpatial](https://arxiv.org/abs/2611.02026) | Multi-view images | [1,388 atomic items · 840 reconstructions · 346 navigation episodes](https://arxiv.org/html/2611.02026) | Scores relative layout and metric placement separately when reconstructing objects in one coordinate frame. | [GitHub](https://github.com/Hyperwjf/ReconSpatial) · [Project](https://hyperwjf.github.io/ReconSpatial/) |
| [SpatialScout](https://arxiv.org/abs/2610.26659) | Interactive RGB views and camera poses | [3,140 targets · 80 scenes](https://arxiv.org/abs/2610.26659) | Tests whether an agent can explore rooms and map target objects with metric 3D boxes. | [Code](https://github.com/JesseZZZZZ/SpatialScout) |
| [OccludeBench](https://arxiv.org/abs/2610.13790) | Masked photographs | [378 images](https://arxiv.org/html/2610.13790) | Contrasts recovery of hidden objects from shadows or reflections with inference from scene context. | [Code](https://github.com/addisonwu05/OccludeBench) |
| [SpatialMind-2K](https://arxiv.org/abs/2610.04139) | Driving and egocentric video prefixes | [2,000 questions · 357 clips](https://arxiv.org/html/2610.04139) | Tests distances, motion directions and spatial relations during and beyond the observed clip. | [GitHub](https://github.com/Brack-Wang/spatialmind) · [Project](https://brack-wang.github.io/spatialmind/) |
| [ReSTI](https://arxiv.org/abs/2609.24727) | Video and revised annotations | [1,782 retained questions](https://arxiv.org/abs/2609.24727) | Rechecks spatiotemporal judgments against corrected timestamps, coordinate frames and units. | [Data · GitHub](https://github.com/pengzhansun/ReSTI) · [Data](https://github.com/pengzhansun/ReSTI/blob/main/annotations/resti.jsonl) |
| [Dyn-3D](https://arxiv.org/abs/2609.01059) | Rendered videos | [16,063 questions · 835 videos](https://arxiv.org/html/2609.01059) | Separates camera motion from changes in image appearance through controlled counterfactual scenes. | [Code](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl) |
| [GUI-Primitives](https://arxiv.org/abs/2608.21832) | Interface screenshots | [994 items · 7 relations](https://arxiv.org/abs/2608.21832) | Changes only the relation in paired instructions to distinguish object localization from relational selection. | [Code](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/) |
| [MultiView-Bench](https://arxiv.org/abs/2607.08970) | Multi-view renderings | [500 main trials · 5 variants](https://arxiv.org/html/2607.08970) | Tests whether object positions from different viewpoints can be integrated in a fixed world frame. | [Data](https://huggingface.co/datasets/suijinru/MultiViewBench) |
| [MindEdit-Bench](https://arxiv.org/abs/2607.00491) | Indoor photo triplets | [1,003 questions · 120 scenes](https://arxiv.org/abs/2607.00491) | Tests how moving or rotating an object would change spatial relations and visibility across views. | [Data](https://huggingface.co/datasets/ZODAOfficial/MindEdit-Bench) · [Project](https://zoda.zone/benchmarks/mindedit-bench/) |
| [SpatialUAV](https://arxiv.org/abs/2606.27876) | Low-altitude drone and ground views | [4,331 instances · 14 tasks](https://arxiv.org/abs/2606.27876) | Tests spatial relations, motion and correspondence between aerial and ground observations. | [Code](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV) |
| [4DP-QA-Bench](https://arxiv.org/abs/2606.11568) | Video | [≈2,200 test samples](https://arxiv.org/abs/2606.11568) | Compares image-plane tracking with motion in a fixed reference frame to disentangle camera and object movement. | [Project](https://research.nvidia.com/labs/lpr/4dpqa/) |
| [OVO-S-Bench](https://arxiv.org/abs/2606.03890) | Streaming egocentric video | [1,680 questions · 348 videos](https://arxiv.org/abs/2606.03890) | Tests whether models retain spatial evidence beyond the current view and integrate it into a scene map. | [Code](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/) |
| [SpatialAct](https://arxiv.org/abs/2605.31148) | Interactive 3D scenes | [4,355 questions · 333 scenes](https://tianhui-liu.github.io/projects/SpatialAct/) | Compares single-step error correction with iterative action refinement from visual feedback. | [Code](https://github.com/tsinghua-fib-lab/SpatialAct) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) · [Project](https://tianhui-liu.github.io/projects/SpatialAct/) |
| [EPIC-Bench](https://arxiv.org/abs/2605.17070) | Images and referring expressions | [≈6,600 image–text–mask triples · 23 tasks](https://arxiv.org/abs/2605.17070) | Tests fine-grained visual grounding for target localization, navigation and manipulation. | [Code](https://github.com/rxc205/EPIC-Bench-Eval) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) · [Project](https://epic-bench.github.io/EPIC-Bench/) |
| [ReVSI](https://arxiv.org/abs/2604.24300) | Indoor videos at controlled frame counts | [381 scenes · 5 datasets](https://arxiv.org/abs/2604.24300) | Checks which spatial questions are answerable from the actual frames shown at each sampling budget. | [Code](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/) |
| [SVCBench](https://arxiv.org/abs/2603.12703) | Streaming video | [1,000 questions · 4,576 query points](https://arxiv.org/abs/2603.12703) | Checks object identities, visible counts and recurring events at multiple points in a stream. | [Code](https://github.com/buaa-colalab/SVCBench) · [Data](https://huggingface.co/datasets/buaaplay/SVCBench) · [Project](https://buaa-colalab.github.io/SVCBench/) |
| [SCP-Bench](https://arxiv.org/abs/2603.03944) | Video excerpts | [2,500 questions · 1,181 videos](https://arxiv.org/abs/2603.03944) | Tests whether observed events support inferences about unseen past or future spatial states. | [Data](https://huggingface.co/datasets/GuangsTrip/SCP-Bench) · [Project](https://guangstrip.github.io/SCP-Bench/) |
| [SpatiaLQA](https://arxiv.org/abs/2602.20901) | Indoor photographs | [9,605 questions · 241 scenes](https://arxiv.org/abs/2602.20901) | Tests how object relations constrain the order of steps in a physical task. | [Code](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA) |
| [SSI-Bench](https://arxiv.org/abs/2602.07864) | Images of real structures | [1,000 ranking questions](https://arxiv.org/abs/2602.07864) | Requires ranking components using geometry, connectivity and physical constraints. | [Code](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/) |
| [SpatiaLab](https://arxiv.org/abs/2602.03916) | Real-world images | [1,400 questions · 30 tasks](https://arxiv.org/abs/2602.03916) | Tests position, depth, occlusion, orientation, scale, navigation and 3D geometry in varied scenes. | [GitHub](https://github.com/SpatiaLab-Reasoning/SpatiaLab) · [Data](https://huggingface.co/datasets/ciol-research/SpatiaLab) · [Project](https://spatialab-reasoning.github.io/) |
| [CityCube](https://arxiv.org/abs/2601.14339) | Multi-view urban images | [5,022 questions · 5 dimensions](https://arxiv.org/abs/2601.14339) | Tests spatial reasoning across camera movements and viewpoints from vehicles, drones and satellites. | [Data](https://huggingface.co/datasets/BigBro23/CityCube-Bench) · [Project](https://xhtshr.github.io/CityCube-project/) |

### 2025 · 22

| Benchmark ↗ paper | Inputs | Scale ↗ source | What it tests | Resources |
|---|---|---|---|---|
| [SpatialMosaic-Bench](https://arxiv.org/abs/2512.23365) | Multiple views | [1M questions · 11 tasks](https://arxiv.org/abs/2512.23365) | Requires combining fragmented observations when occlusion or small overlaps hide parts of a scene. | [Code](https://github.com/Kanghee-Lee/SpatialMosaic-project) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) · [Project](https://kanghee-lee.github.io/spatialmosaic/) |
| [MMSI-Video-Bench](https://arxiv.org/abs/2512.10863) | Video and video pairs | [1,106 questions · 1,278 clips](https://arxiv.org/abs/2512.10863) | Tests scene construction, motion, planning and prediction within and across videos. | [Code](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench) |
| [SpatialBench](https://arxiv.org/abs/2511.21471) | Video | [3,193 questions · 117 videos](https://arxiv.org/html/2511.21471) | Uses 15 tasks to trace how perception, symbolic reasoning and causal inference support planning. | [Code](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench) |
| [SpatialSky-Bench](https://arxiv.org/abs/2511.13269) | UAV imagery | [≈1,000 questions · 13 tasks](https://arxiv.org/html/2511.13269) | Tests distance, height and landing safety from aerial perspectives. | [Code](https://github.com/linglingxiansen/SpatialSKy) · [Data](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark) |
| [VSI-SUPER](https://arxiv.org/abs/2511.04670) | Long video | [10–240 min recall · 10–120 min counting](https://arxiv.org/html/2511.04670) | Tests long-range spatial recall and continuous counting as new observations arrive. | [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/) |
| [DynaSolidGeo](https://arxiv.org/abs/2510.22340) | Geometry diagrams and video | [503 seed questions](https://arxiv.org/abs/2510.22340) | Varies solid geometry problems and scores intermediate reasoning as well as answers. The data link provides samples. | [Code](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) · [Project](https://zgca-ai4edu.github.io/DynaSolidGeo) |
| [SpinBench](https://arxiv.org/abs/2509.25390) | Images | [2,599 questions](https://arxiv.org/html/2509.25390) | Tests relative pose, rotation and changes of viewpoint with one or more objects. | [Code](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/) |
| [SIBench](https://arxiv.org/abs/2509.18905) | Images and video | [23 task settings](https://arxiv.org/abs/2509.18905) | Groups 23 task settings into perception, spatial understanding and planning. | [Code](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) · [Project](https://sibench.github.io/Awesome-Visual-Spatial-Reasoning) |
| [MSMU-Bench](https://arxiv.org/abs/2509.17664) | Images with depth cues | [≈1,000 held-out questions](https://arxiv.org/pdf/2509.17664#page=6) | Measures accuracy on quantitative spatial questions about physical dimensions and distances. | [Code](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU) |
| [Ego3D-Bench](https://arxiv.org/abs/2509.06266) | Egocentric views | [8,600+ questions](https://arxiv.org/abs/2509.06266) | Tests object relations and metric distances across images from a moving observer. | [Code](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench) |
| [RynnEC-Bench](https://arxiv.org/abs/2508.14160) | Egocentric video | [22 tasks · 10 held-out homes](https://arxiv.org/html/2508.14160) | Tests object properties, region segmentation and spatial judgments in camera and world coordinates. | [Code](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench) |
| [MindCube](https://arxiv.org/abs/2506.21458) | Sparse views | [21,154 questions · 3,268 images](https://arxiv.org/abs/2506.21458) | Tests cognitive mapping, perspective shifts and hypothetical movements from limited observations. | [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/) |
| [RefSpatial-Bench](https://arxiv.org/abs/2506.04308) | Scene images | [100 localization + 100 placement queries](https://arxiv.org/html/2506.04308) | Requires locating an interaction point from an instruction that combines several spatial relations. | [Code](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer) |
| [OmniSpatial](https://arxiv.org/abs/2506.03135) | Images | [8,400+ questions · 50 subcategories](https://arxiv.org/abs/2506.03135) | Covers dynamics, relational logic, spatial interaction and perspective taking. | [Code](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial) |
| [MMSI-Bench](https://arxiv.org/abs/2505.23764) | Multiple images | [1,000 multiple-choice questions](https://arxiv.org/abs/2505.23764) | Requires matching overlapping views and reasoning about how objects, cameras and scenes change. | [Code](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench) |
| [ViewSpatial-Bench](https://arxiv.org/abs/2505.21500) | Single image | [5,712 test samples · 5 tasks](https://arxiv.org/html/2505.21500) | Contrasts directions in the camera frame with directions from a person's viewpoint. | [Code](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) · [Project](https://zju-real.github.io/ViewSpatial-Page) |
| [Jigsaw-Puzzles](https://arxiv.org/abs/2505.20728) | Image tiles | [1,100 images · 5 tasks](https://arxiv.org/abs/2505.20728) | Tests whether models can recover spatial structure and order from scrambled image patches. | [Data](https://huggingface.co/datasets/zesen01/Jigsaw-Puzzles) |
| [SITE](https://arxiv.org/abs/2505.05456) | Images and video | [4,260 image questions · 3,808 video questions](https://arxiv.org/html/2505.05456) | Tests spatial visualization and orientation across static scenes, viewpoint changes and motion. | [Code](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/) |
| [All-Angles Bench](https://arxiv.org/abs/2504.15280) | Multiple views | [2,100+ questions · 90 scenes](https://arxiv.org/abs/2504.15280) | Tests object matching, relative position and camera pose across partially overlapping views. | [Code](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) · [Project](https://danielchyeh.github.io/All-Angles-Bench) |
| [STI-Bench](https://arxiv.org/abs/2503.23765) | Real-world video | [2,064 questions · 8 tasks](https://arxiv.org/pdf/2503.23765#page=3) | Tests estimates and predictions of object pose, displacement and motion in robot and driving scenes. | [Code](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench) |
| [BSA](https://arxiv.org/abs/2502.11859) | Psychometric diagrams | [9 experiments · 5 abilities](https://arxiv.org/abs/2502.11859) | Tests perception, spatial relations, orientation, mental rotation and visualization in nine experiments. | [Code](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility) |
| [iVISPAR](https://arxiv.org/abs/2502.03214) | Interactive 2D or 3D puzzles | [300 boards · 3 modalities](https://arxiv.org/html/2502.03214) | Requires planning and executing a sequence of tile moves to reach a target layout. | [Code](https://github.com/SharkyBamboozle/iVISPAR) |

### 2024 · 8

| Benchmark ↗ paper | Inputs | Scale ↗ source | What it tests | Resources |
|---|---|---|---|---|
| [VSI-Bench](https://arxiv.org/abs/2412.14171) | Indoor video | [5,130 questions · 288 scenes](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) | Measures counting, metric estimation, relative layout, routes and appearance order from a walkthrough. | [Code](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io) |
| [SPHERE](https://arxiv.org/abs/2412.12693) | Scene images | [2,285 questions](https://arxiv.org/html/2412.12693) | Builds from basic relations to combined judgments involving proximity, viewpoints and physical constraints. | [Code](https://github.com/zwenyu/SPHERE-VLM) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) · [Project](https://sphere-vlm.github.io/) |
| [3DSRBench](https://arxiv.org/abs/2412.07825) | Natural images | [2,772 questions · 12 types](https://arxiv.org/abs/2412.07825) | Tests 3D height, location and orientation under common and unusual camera viewpoints. | [Data](https://huggingface.co/datasets/ccvl/3DSRBench) · [Project](https://3dsrbench.github.io/) |
| [SAT Real](https://arxiv.org/abs/2412.07755) | Real-world images | [150 real-image questions](https://arxiv.org/abs/2412.07755) | Asks how spatial relationships change when the camera or an object moves. | [Code](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/) |
| [RoboSpatial-Home](https://arxiv.org/abs/2411.16537) | Indoor images | [350 questions](https://arxiv.org/html/2411.16537) | Tests spatial configuration, placement context and whether objects fit in available space. | [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/) |
| [Q-Spatial Bench](https://arxiv.org/abs/2409.09788) | Single image | [271 questions · 5 categories](https://arxiv.org/abs/2409.09788) | Asks for real-world sizes and distances from visual reference objects. | [Code](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench) |
| [MAPWise](https://arxiv.org/abs/2409.00255) | Choropleth maps | [3,000 questions · 3 regions](https://arxiv.org/abs/2409.00255) | Tests how well models read geographic regions and compare values across a map. | [Data · GitHub](https://github.com/map-wise/mapwise-dataset) · [Project](https://map-wise.github.io/) |
| [VSP](https://arxiv.org/abs/2407.01863) | Diagrams and maps | [4,400 questions · 10 tasks](https://arxiv.org/html/2407.01863) | Separates perception errors from planning errors in mazes, block arrangements, collisions and routes. | [Code](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning) |

[All benchmark papers](docs/benchmarks.md) · [↑ Contents](#top)

<a id="topics"></a>

## Papers by topic

1,236 papers, each filed once under its main topic. Within each topic, core work comes first and related work is expandable. Both lists run newest first. Search the [multi-tag index](docs/all.md) for papers that span several topics.

`B` benchmark · `M` method · `B+M` both · `A` analysis · `S` survey · † author-reported venue

| Area | Explore by topic |
|---|---|
| **Evaluation** | [Surveys (11)](#topic-reviews) · [Shortcuts and reliability (88)](#topic-diagnostics) · [General spatial benchmarks (38)](#topic-ability) |
| **Spatial representation** | [Grounding and relations (91)](#topic-grounding) · [Metric and 3D geometry (160)](#topic-geometry) · [Pose and viewpoint changes (126)](#topic-views) · [Cognitive maps and world models (51)](#topic-maps) · [Diagrams, maps and puzzles (59)](#topic-diagrams) |
| **Video and embodied tasks** | [Motion and temporal reasoning (77)](#topic-video) · [Streaming and spatial memory (81)](#topic-memory) · [Navigation and driving (96)](#topic-navigation) · [Manipulation and interaction (67)](#topic-robotics) |
| **Learning and inference** | [Training data and supervision (63)](#topic-learning) · [Reinforcement learning (70)](#topic-reward) · [Distillation (15)](#topic-distillation) · [Prompting, search and tools (110)](#topic-tools) · [Token and frame efficiency (33)](#topic-compression) |

### Evaluation

<a id="topic-reviews"></a>

#### Surveys · 11

- `2026-11 S` [Spatial Reasoning in Multimodal Foundation Models: A Survey of Spatial Understanding in LLMs and VLMs](https://aclanthology.org/2026.aacl-long.67/) · AACL 2026
- `2026-10 S` [Towards a Data-Centric Understanding of Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2610.19108)
- `2026-08 S` [Spatial intelligence in vision-language models: a comprehensive survey](https://link.springer.com/article/10.1007/s10462-026-11671-x) · Artificial Intelligence Review · [Code](https://github.com/vulab-AI/Awesome-Spatial-VLMs)
- `2025-11 S` [Spatial Reasoning in Multimodal Large Language Models: A Survey of Tasks, Benchmarks and Methods](https://arxiv.org/abs/2511.15722)
- `2025-10 S` [Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks](https://arxiv.org/abs/2510.25760) · [GitHub](https://github.com/zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning)

<details>
<summary>6 related papers</summary>

- `2026-12 S` [Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges](https://arxiv.org/abs/2612.31362)
- `2026-11 S` [Geo-spatial and Geo-temporal Reasoning in Vision-Language and Large Language Models : A Review](https://aclanthology.org/2026.aacl-long.65/) · AACL 2026
- `2026-09 S` [An overview of 3D Vision-Language Models](https://arxiv.org/abs/2609.05583) · [Code](https://github.com/usmarcv/Tutorial-3DVLMs) · [Project](https://usmarcv.github.io/Tutorial-3DVLMs)
- `2025-07 S` [Reconstructing 4D Spatial Intelligence: A Survey](https://arxiv.org/abs/2507.21045) · [GitHub](https://github.com/yukangcao/Awesome-4D-Spatial-Intelligence)
- `2025-04 S` [A Survey of Large Language Model-Powered Spatial Intelligence Across Scales: Advances in Embodied Agents, Smart Cities, and Earth Science](https://arxiv.org/abs/2504.09848)
- `2025-04 S` [How to Enable LLM with 3D Capacity? A Survey of Spatial Reasoning in LLM](https://arxiv.org/abs/2504.05786) · [IJCAI 2025](https://ijcai.org/proceedings/2025/1200)

</details>

[↑ Topic index](#topics)

<a id="topic-diagnostics"></a>

#### Shortcuts and reliability · 88

- `2026-12 M` [Where Do Spatial Answers Come From? Tracing Utility Across the Visual Scene](https://arxiv.org/abs/2612.28669)
- `2026-12 A` [Beyond Object-Centric Explanations: A Mechanistic View of Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.27517)
- `2026-12 B` [SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2612.24114)
- `2026-12 B` [Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration](https://arxiv.org/abs/2612.16572) · **SQA3D-C / GeoAnchor**
- `2026-12 M` [Mental Chronometry for Vision-Language Models: Claims of Spatial Simulation Need Controlled Cost Curves](https://arxiv.org/abs/2612.10529) · [Project](https://mental-chronometry.github.io)
- `2026-12 B` [Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.00896) · **SpaReCo-Bench**
- `2026-11 B` [SpatialProbe: Diagnosing Internal 3D Representations of Vision-Language Models for Fine-Grained Spatial Reasoning](https://arxiv.org/abs/2611.39740) · **SpatialProbe-Bench** · [GitHub](https://github.com/Bi8bo001/SpatialProbe) · [Project](https://bi8bo001.github.io/spatialprobe-website)
- `2026-11 B` **SpatialCF-Bench** · [Seeing or Guessing? An Empirical Study of Biases in Spatial Reasoning for Vision-Language Models via Counterfactuals](https://arxiv.org/abs/2611.38120)
- `2026-11 M` [Seeing Right, Writing Wrong: Where Short Chain-of-Thought Breaks Spatial VQA](https://arxiv.org/abs/2611.28665) · [Code](https://github.com/MING-ZCH/seeing-right-writing-wrong) · [Project](https://ming-zch.github.io/seeing-right-writing-wrong)
- `2026-11 B` [CueClash: Frontier Vision-Language Models Judge 3-D Relations Close to the Picture Plane](https://arxiv.org/abs/2611.22180)
- `2026-11 B` [Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2611.14838) · [NeurIPS 2026](https://openreview.net/forum?id=OL7Mvsjyzg) · [Code](https://github.com/zgazak/sophon)
- `2026-11 A` [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/abs/2611.14060) · [Code](https://github.com/chen4study-hub/where-vlms-get-left-right)
- `2026-11 M` [Discarded or Unreachable? Diagnosing and Repairing Spatial Relation Failure in Vision--Language Similarity](https://arxiv.org/abs/2611.05565) · [Code](https://github.com/mahdims/vl-spatial-moment)
- `2026-10 B` **BedBench** · [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639) · [Code](https://github.com/leduckhai/BedBench)
- `2026-10 A` [What Makes a Good Visual Representation for Spatial Understanding in MLLMs?](https://arxiv.org/abs/2610.17844)
- `2026-10 A` [When VLMs Destroy What They Know: Spatial Representations Fall Below Lexical Priors](https://arxiv.org/abs/2610.13910)
- `2026-10 A` [S-Space: Exploring Spatial Workspace in Multimodal Language Models](https://arxiv.org/abs/2610.13527)
- `2026-10 B` [SpatialChain: A Benchmark for Auditing Spatial Reasoning Faithfulness in VLMs](https://arxiv.org/abs/2610.06413) · [Code](https://github.com/spatialchain/SpatialChainBenchmark)
- `2026-10 M` [Readout Blindness: VLM Scores Miss the Spatial Direction Their Frozen Encoders Retain](https://arxiv.org/abs/2610.06324)
- `2026-10 B` [Seeing, Saying, but Not Using: From Reportable Spatial Facts to Usable States in Multimodal Large Language Models](https://arxiv.org/abs/2610.02876) · **SpaceConflict**
- `2026-09 A` [Who Is Left of Whom? Tracing Spatial Evidence and Role Binding in Relative-Position Reasoning](https://arxiv.org/abs/2609.35486)
- `2026-09 A` [WM-VLM: Probing Internal World Models for Interleaved Visual-Textual Reasoning](https://arxiv.org/abs/2609.34826) · [Code](https://github.com/yuh-zha/WM-VLM)
- `2026-09 B` [ReSTI: A Source-Grounded Audit and Repair of STI-Bench](https://arxiv.org/abs/2609.24727) · [Data · GitHub](https://github.com/pengzhansun/ReSTI) · [Data](https://github.com/pengzhansun/ReSTI/blob/main/annotations/resti.jsonl)
- `2026-08 M` [RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction](https://arxiv.org/abs/2609.27890)
- `2026-08 A` [When Memory Lies: An Empirical Study of Spatial Memory Staleness in VLM Agents](https://arxiv.org/abs/2608.04574)
- `2026-08 M` [RECAP: Relation Evidence Calibration for Detecting Spatial Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2609.26093) · [Code](https://github.com/SouthWinter/RECAP)
- `2026-07 A` **Visual Credit Audit (VCA)** · [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/abs/2607.27069) · [Code](https://github.com/SouthWinter/VCA)
- `2026-07 M` [Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models](https://arxiv.org/abs/2607.21085) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835914)
- `2026-07 B` [Diagnosing Spatial Consistency across Perspectives and Viewpoints in Large Vision-Language Models](https://aclanthology.org/2026.acl-long.1514/) · ACL 2026
- `2026-06 M` [Decodable Is Not Grounded: A Vision-Ablation Arbiter for VLM Spatial Reasoning](https://arxiv.org/abs/2606.31257)
- `2026-06 M` [From Hallucination to Grounding: Diagnosing Visual Spatial Intelligence via CRISP](https://arxiv.org/abs/2606.26535) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/2755.pdf) · [Code](https://github.com/iiyamayuki/CRISP-Bench)
- `2026-06 B` [Consistent Yet Wrong: Evidence Insensitivity in Spatial Vision-Language Models](https://arxiv.org/abs/2606.02742) · **ViewDiag**
- `2026-06 A` [Mechanistic Diagnostics of Spatial Lexical Bias in Multimodal Large Language Model Spatial Reasoning](https://arxiv.org/abs/2606.01914) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2575/)
- `2026-05 M` [Seeing Isn't Knowing: Do VLMs Know When Not to Answer Spatial Questions (and Why)?](https://arxiv.org/abs/2605.30557) · **SPATIALUNCERTAIN** · [Code](https://github.com/zhangyuejoslin/SpatialUncertain_code) · [Project](https://zhangyuejoslin.github.io/spatialuncertain)
- `2026-05 B` [Why Far Looks Up: Probing Spatial Representation in Vision-Language Models](https://arxiv.org/abs/2605.30161) · **SpatialTunnel** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10791.pdf) · [Project](https://cheolhong0916.github.io/whyfarlooksup.github.io)
- `2026-05 A` [Which Pretraining Paradigm Better Serves Spatial Intelligence? An Empirical Comparison of Vision-Language and Video Generation Models](https://arxiv.org/abs/2605.28132) · [Code](https://github.com/om-ai-lab/Probing-VLM-VGM)
- `2026-05 B` [SpaceDG: Benchmarking Spatial Intelligence under Visual Degradation](https://arxiv.org/abs/2605.22536) · **SpaceDG-Bench**
- `2026-05 B` [Do Vision-Language Models Understand 3D Scenes or Just Catalogue Objects?](https://arxiv.org/abs/2605.20448)
- `2026-05 A` [Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models](https://arxiv.org/abs/2605.07148) · [NeurIPS 2026](https://openreview.net/forum?id=wSSsA6iviw) · [Code](https://github.com/pittisl/vlm-latent-shaping)
- `2026-04 B` [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) · [ICML 2026](https://openreview.net/forum?id=FTC7najzZT) · [Code](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/)
- `2026-04 M` [Chain-of-Thought Degrades Visual Spatial Reasoning Capabilities of Multimodal LLMs](https://arxiv.org/abs/2604.16060) · [ACL 2026](https://aclanthology.org/2026.acl-short.71/)
- `2026-04 A` [Semantic Richness or Geometric Reasoning? The Fragility of VLM's Visual Invariance](https://arxiv.org/abs/2604.01848)
- `2026-04 M` [Multimodal Language Models Cannot Spot Spatial Inconsistencies](https://arxiv.org/abs/2604.00799)
- `2026-03 A` [The Dual Mechanisms of Spatial Variable Binding in Vision-Language Models](https://arxiv.org/abs/2603.22278)
- `2026-03 B` [CVT-Bench: Probing Spatial-State Integrity through Counterfactual Viewpoint Transformations](https://arxiv.org/abs/2603.21114) · [GitHub](https://github.com/shanmukha-here/CVT-Bench) · [Project](https://shanmukha-here.github.io/CVT-Bench)
- `2026-03 M` [Attention in Space: Functional Roles of VLM Heads for Spatial Reasoning](https://arxiv.org/abs/2603.20662) · **CogVSR**
- `2026-03 M` [Temporal Gains, Spatial Costs: Revisiting Video Fine-Tuning in Multimodal Large Language Models](https://arxiv.org/abs/2603.17541) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.114/)
- `2026-03 A` [Evaluating VLMs' Spatial Reasoning Over Robot Motion: A Step Towards Robot Planning with Motion Preferences](https://arxiv.org/abs/2603.13100)
- `2026-03 B` [ESPIRE: A Diagnostic Benchmark for Embodied Spatial Reasoning of Vision-Language Models](https://arxiv.org/abs/2603.13033)
- `2026-03 M` [Spatial Reasoning is Not a Free Lunch: A Controlled Study on LLaVA](https://arxiv.org/abs/2603.12545)
- `2026-03 M` [On the Generalization Capacities of MLLMs for Spatial Intelligence](https://arxiv.org/abs/2603.06704) · [ICLR 2026](https://openreview.net/forum?id=2026-Oral--3694-ec81b336)
- `2026-02 A` [When More Is Less: A Systematic Analysis of Spatial and Commonsense Information for Visual Spatial Reasoning](https://arxiv.org/abs/2602.21619)
- `2026-02 A` [Can Vision-Language Models See Squares? Text-Recognition Mediates Spatial Reasoning Across Three Model Families](https://arxiv.org/abs/2602.15950)
- `2026-02 B` **FlipSet** · [Egocentric Bias in Vision-Language Models](https://arxiv.org/abs/2602.15892) · CogSci 2026†
- `2026-01 A` [Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models](https://arxiv.org/abs/2601.12626) · [ICLR 2026](https://openreview.net/forum?id=2zXRGiorSu) · [Code](https://github.com/Raphoo/linear-mech-vlms)
- `2026-01 M` [The Spatial Blindspot of Vision-Language Models](https://arxiv.org/abs/2601.09954)
- `2026-01 M` [Predicting When to Trust Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2601.11644)
- `2025-12 B` [VLN-MME: Diagnosing MLLMs as Language-guided Visual Navigation agents](https://arxiv.org/abs/2512.24851) · [ACL 2026](https://aclanthology.org/2026.acl-long.1300/)
- `2025-12 B` [Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference](https://arxiv.org/abs/2512.08860) · [Code](https://github.com/Amiton7/Tri-Bench)
- `2025-11 A` **NoSense / VSI-SUPER / VSC-Repeat** · [Solving Spatial Supersensing Without Spatial Supersensing](https://arxiv.org/abs/2511.16655) · [Code](https://github.com/bethgelab/supersanity)
- `2025-11 B+M` **VSI-Bench-Debiased** · [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) · [Code](https://github.com/vision-x-nyu/test-set-training) · [Project](https://vision-x-nyu.github.io/test-set-training)
- `2025-09 B` [Blind to Position, Biased in Language: Probing Mid-Layer Representational Bias in Vision-Language Encoders for Zero-Shot Language-Grounded Spatial Understanding](https://arxiv.org/abs/2509.23098) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/33.pdf)
- `2025-09 M` [Beyond the Vision Encoder: Identifying and Mitigating Spatial Bias in Large Vision-Language Models](https://arxiv.org/abs/2509.21984)
- `2025-09 B` **MulSeT** · [Why Do MLLMs Struggle with Spatial Understanding? A Systematic Analysis from Data to Architecture](https://arxiv.org/abs/2509.02359) · [Data](https://huggingface.co/datasets/WanyueZhang/MulSeT)
- `2025-08 A` [How Well Do Vision--Language Models Understand Cities? A Comparative Study on Spatial Reasoning from Street-View Images](https://arxiv.org/abs/2508.21565)
- `2025-04 M` [Vision language models are unreliable at trivial spatial cognition](https://arxiv.org/abs/2504.16061)
- `2025-03 A` **ADAPTVIS** · [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://arxiv.org/abs/2503.01773) · [ICML 2025](https://openreview.net/forum?id=k7vcuqLK4X) · [Code](https://github.com/shiqichen17/AdaptVis)
- `2025-02 B` [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models](https://arxiv.org/abs/2502.08636) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_Spatial457_A_Diagnostic_Benchmark_for_6D_Spatial_Reasoning_of_Large_CVPR_2025_paper.html) · [Code](https://github.com/XingruiWang/Spatial457)
- `2025-02 A` [Exploring Spatial Language Grounding Through Referring Expressions](https://arxiv.org/abs/2502.04359) · [AACL 2025](https://aclanthology.org/2025.ijcnlp-long.183/) · [Other version](https://arxiv.org/abs/2511.06146)
- `2024-10 A` [Do Vision-Language Models Represent Space and How? Evaluating Spatial Frame of Reference Under Ambiguities](https://arxiv.org/abs/2410.17385) · [ICLR 2025](https://openreview.net/forum?id=84pDoCD4lH)
- `2024-09 A` [Failures in Perspective-taking of Multimodal AI Systems](https://arxiv.org/abs/2409.13929)
- `2024-08 B` [REVISION: Rendering Tools Enable Spatial Fidelity in Vision-Language Models](https://arxiv.org/abs/2408.02231) · **RevQA** · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/04416.pdf)
- `2024-08 A` [Exploring Spatial Schema Intuitions in Large Language and Vision Models](https://aclanthology.org/2024.findings-acl.365/) · ACL Findings 2024 · [Code](https://github.com/PhilWicke/Image-Schemas-in-LLMs) · [Project](https://cisnlp.github.io/Spatial_Schemas)

<details>
<summary>15 related papers</summary>

- `2026-11 M` [Co-Occurrence Priors Override Visual Spatial Evidence: Understanding False Alarms in Vision-Language Models for Construction Struck-By Hazard Detection](https://arxiv.org/abs/2611.04112)
- `2026-11 B` [Answering Without Arriving: An Evidence Audit for Embodied Question Answering](https://arxiv.org/abs/2611.01958)
- `2026-10 B` **UNICORNS** · [Do 3D Large Language Models Really Use 3D Evidence?](https://arxiv.org/abs/2610.24447)
- `2026-09 B` **EDCT-Bench** · [Uncovering Faithfulness Gaps in VLMs via Explanation-Driven Counterfactual Testing](https://arxiv.org/abs/2609.17953)
- `2026-08 A` [Toward AI-Friendly Cartography: Understanding How Color Design Influences Foundation Model Spatial Reasoning on Sequential Choropleth Maps](https://arxiv.org/abs/2608.15736)
- `2026-08 A` [Can Vision-Language Models Assess Proxemic Risk from Egocentric Robot Images?](https://arxiv.org/abs/2608.12515)
- `2026-08 M` [From Recovery to Drop-off: How Action Post-training Reduces a VLM's Late-Layer Depth Decodability](https://arxiv.org/abs/2608.08904)
- `2026-07 B` [SciReC: Diagnostic Evaluation of Multimodal, Multi-Turn Relational Reasoning with Adaptive Interaction](https://arxiv.org/abs/2608.27461)
- `2026-05 A` [Mechanisms of Object Localization in Vision-Language Models](https://arxiv.org/abs/2605.19792) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Schaumloffel_Mechanisms_of_Object_Localization_in_Vision-Language_Models_CVPR_2026_paper.html)
- `2026-05 A` [Exploring Bottlenecks in VLM-LLM Navigation: How 3D Scene Understanding Capability Impacts Zero-Shot VLN](https://arxiv.org/abs/2605.14801)
- `2026-04 M` [Mitigating Hallucination in Vision-Language Model with Depth and Spatial-aware Key-Value Refinement](https://openreview.net/forum?id=FHTt9ipAra) · ICLR 2026
- `2025-12 A` [Investigating Spatial Attention Bias in Vision-Language Models](https://arxiv.org/abs/2512.18231)
- `2025-07 M` [Grounded, or a Good Guesser? A Per-Question Balanced Dataset to Separate Blind from Grounded Models for Embodied Question Answering](https://aclanthology.org/2025.acl-short.11/) · ACL 2025
- `2025-02 B` [Revisiting 3D LLM Benchmarks: Are We Really Testing 3D Capabilities?](https://arxiv.org/abs/2502.08503) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1222/) · [Code](https://github.com/LLM-class-group/Revisiting-3D-LLM-Benchmarks)
- `2024-09 A` [Lexicon3D: Probing Visual Foundation Models for Complex 3D Scene Understanding](https://arxiv.org/abs/2409.03757) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/8c67fc501a50977947c5bebbc39ca8f6-Abstract-Conference.html) · [Code](https://github.com/YunzeMan/Lexicon3D) · [Project](https://yunzeman.github.io/lexicon3d)

</details>

[↑ Topic index](#topics)

<a id="topic-ability"></a>

#### General spatial benchmarks · 38

- `2026-12 B` [FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models](https://arxiv.org/abs/2612.33522)
- `2026-12 B` [WebSpatial: A Benchmarking Framework of Spatial Intelligence via Web-based Runtime Environments](https://openreview.net/forum?id=0nPfx2aDes) · NeurIPS 2026
- `2026-11 B` [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) · [NeurIPS 2026](https://openreview.net/forum?id=lLZbYegc4T) · [Code](https://github.com/VITA-Group/VeriWorld) · [Data](https://huggingface.co/datasets/yanyanzheng96/VeriWorld)
- `2026-09 B` [KilometerVision: A New Frontier for Large-Scale Spatial Intelligence in VLMs](https://arxiv.org/abs/2609.39588) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/14470.pdf) · [Project](https://perception-test-challenge.github.io/kilometervision.html)
- `2026-09 B` [Stand Up and Move: Benchmarking Interactive Spatial Intelligence in WalkerBench](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11135.pdf) · ECCV 2026
- `2026-08 B` [ChainSpace: A Chained-Reasoning Paradigm for Spatial Intelligence](https://arxiv.org/abs/2608.15788) · [NeurIPS 2026](https://openreview.net/forum?id=kcBg1aX6Gx)
- `2026-02 B` [SpatiaLab: Can Vision-Language Models Perform Spatial Reasoning in the Wild?](https://arxiv.org/abs/2602.03916) · [ICLR 2026](https://openreview.net/forum?id=fWWUPOb0CT) · [GitHub](https://github.com/SpatiaLab-Reasoning/SpatiaLab) · [Data](https://huggingface.co/datasets/ciol-research/SpatiaLab) · [Project](https://spatialab-reasoning.github.io/)
- `2025-12 B` [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) · [Code](https://github.com/ByteDance-Seed/SpatialTree) · [Project](https://spatialtree.github.io)
- `2025-12 B` [From Indoor to Open World: Revealing the Spatial Reasoning Gap in MLLMs](https://arxiv.org/abs/2512.19683) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_From_Indoor_to_Open_World_Revealing_the_Spatial_Reasoning_Gap_CVPR_2026_paper.html) · [Project](https://mingrui-wu.github.io/openbench)
- `2025-12 B` [From Macro to Micro: Benchmarking Microscopic Spatial Intelligence on Molecules via Vision-Language Models](https://arxiv.org/abs/2512.10867) · **MiSI-Bench** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9414.pdf) · [Data](https://huggingface.co/datasets/zongzhao/MiSI-bench)
- `2025-11 B` [SpatialBench: Benchmarking Multimodal Large Language Models for Spatial Cognition](https://arxiv.org/abs/2511.21471) · [Code](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench)
- `2025-11 B` [InfiniBench: Infinite Benchmarking for Visual Spatial Reasoning with Customizable Scene Complexity](https://arxiv.org/abs/2511.18200) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InfiniBench_Infinite_Benchmarking_for_Visual_Spatial_Reasoning_with_Customizable_Scene_CVPR_2026_paper.html)
- `2025-10 B` [Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.13394) · [ICLR 2026](https://openreview.net/forum?id=bMINsPQpME) · [Code](https://github.com/shinmohuang/SpatialDise) · [Project](https://shinmohuang.github.io/spatialdise_page)
- `2025-10 B` [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) · **SpaceVista-Bench / SpaceVista-1M** · [ICML 2026](https://openreview.net/forum?id=4i4K7wVYUW) · [Code](https://github.com/PeiwenSun2000/SpaceVista) · [Project](https://peiwensun2000.github.io/mm2km)
- `2025-10 B` [Reasoning under Vision: Understanding Visual-Spatial Cognition in Vision-Language Models for CAPTCHA](https://arxiv.org/abs/2510.06067) · **CAPTCHA-X** · [AACL Findings 2026](https://aclanthology.org/2026.findings-aacl.43/)
- `2025-10 B` [AtomWorld: A Benchmark for Evaluating Spatial Reasoning in Large Language Models on Crystalline Materials](https://arxiv.org/abs/2510.04704) · [ICML 2026](https://openreview.net/forum?id=tqr5sZlS6Y)
- `2025-10 B` [Spatial CAPTCHA: Generatively Benchmarking Spatial Reasoning for Human-Machine Differentiation](https://arxiv.org/abs/2510.03863) · [ICLR 2026](https://openreview.net/forum?id=8LAc5kzjhz)
- `2025-09 B` **SIBench** · [How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective](https://arxiv.org/abs/2509.18905) · [Code](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) · [Project](https://sibench.github.io/Awesome-Visual-Spatial-Reasoning)
- `2025-09 B` **RocketScience** · [Understanding Space Is Rocket Science -- Only Top Reasoning Models Can Solve Spatial Understanding Tasks](https://arxiv.org/abs/2509.02175) · [Code](https://github.com/nilshoehing/rocketscience)
- `2025-08 B+M` **RynnEC-Bench** · [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) · [Code](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench)
- `2025-08 B` **EASI** · [Holistic Evaluation of Multimodal LLMs on Spatial Intelligence](https://arxiv.org/abs/2508.13142) · [Code](https://github.com/EvolvingLMMs-Lab/EASI)
- `2025-07 B` [Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models](https://arxiv.org/abs/2507.02978) · [ACL 2026](https://aclanthology.org/2026.acl-long.1119/)
- `2025-06 B+M` [SIRI-Bench: Challenging VLMs' Spatial Intelligence through Complex Reasoning Tasks](https://arxiv.org/abs/2506.14512)
- `2025-06 B` [Unfolding Spatial Cognition: Evaluating Multimodal Models on Visual Simulations](https://arxiv.org/abs/2506.04633) · **STARE** · [ICLR 2026](https://openreview.net/forum?id=fbGmSV6tUw) · [Code](https://github.com/STARE-bench/STARE)
- `2025-06 B` [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) · [ICLR 2026](https://openreview.net/forum?id=6nZKT2rL0H) · [Code](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial)
- `2025-05 B` [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) · **SpatialCorpus / SpatialAgent** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wu_SpatialScore_Towards_Comprehensive_Evaluation_for_Spatial_Intelligence_CVPR_2026_paper.html) · [Code](https://github.com/haoningwu3639/SpatialScore) · [Project](https://haoningwu3639.github.io/SpatialScore)
- `2025-05 B` [MIRAGE: A Multi-modal Benchmark for Spatial Perception, Reasoning, and Intelligence](https://arxiv.org/abs/2505.10604)
- `2025-05 B` [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2422) · [Code](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/)
- `2025-03 B` [Mind the Gap: Benchmarking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19707) · [Code](https://github.com/stogiannidis/srbench) · [Data](https://huggingface.co/datasets/stogiannidis/srbench)
- `2025-03 B` [CoSpace: Benchmarking Continuous Space Perception Ability for Vision-Language Models](https://arxiv.org/abs/2503.14161) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhu_CoSpace_Benchmarking_Continuous_Space_Perception_Ability_for_Vision-Language_Models_CVPR_2025_paper.html)
- `2025-02 B` **BSA** · [Defining and Evaluating Visual Language Models' Basic Spatial Abilities: A Perspective from Psychometrics](https://arxiv.org/abs/2502.11859) · [ACL 2025](https://aclanthology.org/2025.acl-long.567/) · [Code](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility)
- `2024-12 B` [SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation](https://arxiv.org/abs/2412.12693) · [ACL 2025](https://aclanthology.org/2025.acl-long.568/) · [Code](https://github.com/zwenyu/SPHERE-VLM) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) · [Project](https://sphere-vlm.github.io/)
- `2024-11 B` **Spatial-MM** · [An Empirical Analysis on Spatial Reasoning Capabilities of Large Multimodal Models](https://arxiv.org/abs/2411.06048) · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1195/) · [Data · GitHub](https://github.com/FatemehShiri/Spatial-MM)
- `2024-10 B` **SPACE** · [Does Spatial Cognition Emerge in Frontier Models?](https://arxiv.org/abs/2410.06468) · [ICLR 2025](https://openreview.net/forum?id=WK6K1FMEQ1) · [Code](https://github.com/apple-aiml-research/ml-space-benchmark)

<details>
<summary>4 related papers</summary>

- `2026-03 B` **SCBench** · [Spatial Competence Benchmark](https://arxiv.org/abs/2604.09594)
- `2026-01 B` [SpaRRTa: A Synthetic Benchmark for Evaluating Spatial Intelligence in Visual Foundation Models](https://arxiv.org/abs/2601.11729)
- `2024-10 B` [ActiView: Evaluating Active Perception Ability for Multimodal Large Language Models](https://arxiv.org/abs/2410.04659) · [ACL 2025](https://aclanthology.org/2025.acl-long.376/)
- `2024-07 B` [VisMin: Visual Minimal-Change Understanding](https://arxiv.org/abs/2407.16772) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3070c3388552a08a3326f0d28dc2af9-Abstract-Conference.html)

</details>

[↑ Topic index](#topics)

### Spatial representation

<a id="topic-grounding"></a>

#### Grounding and relations · 91

- `2026-12 B+M` [LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding](https://arxiv.org/abs/2612.30357)
- `2026-12 M` [Measure, Don't Memorize: Scale-Equivariant Metric Grounding for 3D Large Language Models](https://arxiv.org/abs/2612.26381)
- `2026-12 B` [OccReason-KITTI: A Benchmark for 3D Occlusion Reasoning](https://arxiv.org/abs/2612.05038)
- `2026-12 B` **CoSpatial-Bench** · [Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding](https://arxiv.org/abs/2612.02015) · [GitHub](https://github.com/zhouzjj/CoSpatial-Bench)
- `2026-11 M` [PhysMoE: Fast Spatial Grounding with Single-Token Coordinate Representation in Modality-Decoupled VLMs](https://arxiv.org/abs/2611.13000) · [Code](https://github.com/lrm20011/ps_moe_open)
- `2026-10 B` [Hear, Localize, and Reason: Spatially Aware Scene Understanding for Audio-Visual LLMs](https://arxiv.org/abs/2610.21588) · **HLR-AVSceneQA / HLR-LLM** · [NeurIPS 2026](https://openreview.net/forum?id=AK3Ucj8EpF)
- `2026-10 B` [OccludeBench: Can VLMs Find What's Missing?](https://arxiv.org/abs/2610.13790) · [Code](https://github.com/addisonwu05/OccludeBench)
- `2026-10 B` [M3SunAgent: Monocular 3D Spatial Understanding Agent for Metric Depth Estimation and 3D Visual Grounding](https://arxiv.org/abs/2610.07982)
- `2026-10 M` [RelationVGGT: Visual Geometry Transformers for 3D Spatial Relation Segmentation](https://arxiv.org/abs/2610.00970) · [NeurIPS 2026](https://openreview.net/forum?id=sV4QSsSN7r)
- `2026-09 M` [Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding](https://arxiv.org/abs/2609.29835) · **SpatialLiDAR-QA / SpatialLiDAR-LM**
- `2026-08 M` [Grounding Isn't Knowing: Do VLMs Need Object Localization for Spatial Reasoning?](https://arxiv.org/abs/2608.23074)
- `2026-08 B` [Object-Uni: A Unified Model for Object-Centric Spatial Understanding and Controllable Generation](https://arxiv.org/abs/2608.22757) · [NeurIPS 2026](https://openreview.net/forum?id=GDwGbEZvpN)
- `2026-08 M` [A Modular Agent for Reliable and Auditable Spatial Relation Verification in CT Scans](https://arxiv.org/abs/2608.21140)
- `2026-08 M` [Chain-of-Spatial-Thoughts: Architecture-Agnostic Spatial Grounding for Vision Language Models](https://arxiv.org/abs/2608.10278) · [Project](https://mmahdavian.github.io/chain-of-spatial-thoughts)
- `2026-08 M` [SEER: A Self-Grounded Evidence Interface for Controlled Spatial Relation Classification](https://arxiv.org/abs/2608.03631) · [Code](https://github.com/SouthWinter/SEER)
- `2026-07 M` [GeoAnchor: Collaborative Reasoning via Latent Decomposition for 3D Spatial Understanding](https://arxiv.org/abs/2607.13454) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835036)
- `2026-07 B` [Evaluation of Multilingual Ability to Use Spatial Deictic Expressions in Vision-Language Models](https://arxiv.org/abs/2607.07251) · [ACL SRW 2026](https://aclanthology.org/2026.acl-srw.106/)
- `2026-07 M` [Ground3D-LMM: Fine-Grained 3D Point Grounding and Spatial Reasoning with LMM](https://arxiv.org/abs/2607.05493) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5032.pdf)
- `2026-05 M` [SSR3D-LLM: Structured Spatial Reasoning via Latent Steps for Fine-Grained Grounding in Unified 3D-LLMs](https://arxiv.org/abs/2605.28490) · [NeurIPS 2026](https://openreview.net/forum?id=OUChPEe6IJ)
- `2026-05 B` **SpatialBabel** · [3D Primitives are a Spatial Language for VLMs](https://arxiv.org/abs/2605.12586)
- `2026-05 B` [From Where Things Are to What They Are For: Benchmarking Spatial-Functional Intelligence in Multimodal LLMs](https://arxiv.org/abs/2605.02130) · **SFI-Bench** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_From_Where_Things_Are_to_What_They_Are_For_Benchmarking_CVPR_2026_paper.html)
- `2026-04 M` [Where’s the Chicken? Unpacking Spatial Awareness in Vision-Language Models](https://openreview.net/forum?id=XSZV6I3icC) · ICLR 2026
- `2026-03 M` [CREG: Compass Relational Evidence Graph for Characterizing Directional Structure in VLM Spatial-Reasoning Attribution](https://arxiv.org/abs/2603.20475)
- `2026-03 B` [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12101.pdf) · [Code](https://github.com/youngwanLEE/multihopspatial) · [Project](https://youngwanlee.github.io/multihopspatial)
- `2026-03 M` [Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models](https://arxiv.org/abs/2603.18002) · [Code](https://github.com/kevinqu7/Loc3R-VLM) · [Project](https://kevinqu7.github.io/loc3r-vlm)
- `2026-03 B` **Real-3DQA** · [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) · [ICLR 2026](https://openreview.net/forum?id=3vlMiJwo8b) · [Code](https://github.com/xianzhengma/Real-3DQA) · [Project](https://real-3dqa.github.io)
- `2026-02 M` [SoPE: Spherical Coordinate-Based Positional Embedding for Enhancing Spatial Perception of 3D LVLMs](https://arxiv.org/abs/2602.22716) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yip_SoPE_Spherical_Coordinate-Based_Positional_Embedding_for_Enhancing_Spatial_Perception_of_CVPR_2026_paper.html)
- `2026-02 B+M` [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xie_SpatiaLQA_A_Benchmark_for_Evaluating_Spatial_Logical_Reasoning_in_Vision-Language_CVPR_2026_paper.html) · [Code](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA)
- `2026-02 M` **SurgCount-HD** · [Chain-of-Look Spatial Reasoning for Dense Surgical Instrument Counting](https://arxiv.org/abs/2602.11024) · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/867)
- `2026-01 B` [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) · [NeurIPS 2026](https://openreview.net/forum?id=xHoB89Oc4p) · [Code](https://github.com/CausalSpatial/CausalSpatial)
- `2026-01 B` [Left-Right Symmetry Breaking in CLIP-style Vision-Language Models Trained on Synthetic Spatial-Relation Data](https://arxiv.org/abs/2601.12809) · [ICML 2026](https://openreview.net/forum?id=9dKTHof9rW)
- `2025-12 B` [GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation](https://arxiv.org/abs/2512.17495) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_GroundingME_Exposing_the_Visual_Grounding_Gap_in_MLLMs_through_Multi-Dimensional_CVPR_2026_paper.html)
- `2025-12 M` [N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2512.16561)
- `2025-12 M` [SATGround: A Spatially-Aware Approach for Visual Grounding in Remote Sensing](https://arxiv.org/abs/2512.08881)
- `2025-12 M` [S$^2$-MLLM: Boosting Spatial Reasoning Capability of MLLMs for 3D Visual Grounding with Structural Guidance](https://arxiv.org/abs/2512.01223) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_S2-MLLM_Boosting_Spatial_Reasoning_Capability_of_MLLMs_for_3D_Visual_CVPR_2026_paper.html)
- `2025-12 M` [Robust Cross-modal Alignment Learning for Cross-Scene Spatial Reasoning and Grounding](https://openreview.net/forum?id=xjC5NqqSHs) · NeurIPS 2025
- `2025-09 B` [Spatial Reasoning in Foundation Models: Benchmarking Object-Centric Spatial Understanding](https://arxiv.org/abs/2509.21922)
- `2025-08 B+M` [Beyond the Visible: Benchmarking and Improving Occlusion Perception in Multimodal Large Language Models](https://arxiv.org/abs/2508.04059) · **O-Bench** · [Project](https://byzhaochen.github.io/O-Bench)
- `2025-07 B` [LRR-Bench: Left, Right or Rotate? Vision-Language models Still Struggle With Spatial Understanding Tasks](https://arxiv.org/abs/2507.20174)
- `2025-07 M` **SpatialReasoner** · [A Neural Representation Framework with LLM-Driven Spatial Reasoning for Open-Vocabulary 3D Visual Grounding](https://arxiv.org/abs/2507.06719) · [ACM MM 2025](https://doi.org/10.1145/3746027.3754918)
- `2025-06 B` [SpaCE-10: A Comprehensive Benchmark for Multimodal Large Language Models in Compositional Spatial Intelligence](https://arxiv.org/abs/2506.07966) · [ICLR 2026](https://openreview.net/forum?id=Df7UjwEgIx)
- `2025-05 B` **SpatialMQA** · [Can Multimodal Large Language Models Understand Spatial Relations?](https://arxiv.org/abs/2505.19015) · [ACL 2025](https://aclanthology.org/2025.acl-long.31/)
- `2025-05 M` [Spatial-LLaVA: Enhancing Large Language Models with Spatial Referring Expressions for Visual Understanding](https://arxiv.org/abs/2505.12194)
- `2025-04 B` [CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting](https://arxiv.org/abs/2504.15485) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1508) · [Code](https://github.com/atinpothiraj/CAPTURe)
- `2025-04 B+M` [The Point, the Vision and the Text: Does Point Cloud Boost Spatial Reasoning of Large Language Models? A Bias-Controlled Study](https://arxiv.org/abs/2504.04540) · **ScanReQA** · [Code](https://github.com/EmbodiedCity/ScanReQA.code)
- `2025-02 M` [Object-centric Binding in Contrastive Language-Image Pretraining](https://arxiv.org/abs/2502.14113) · [NeurIPS 2025](https://openreview.net/forum?id=dsUK4Xql8Z)
- `2025-01 M` [SpatialCoT: Advancing Spatial Reasoning through Coordinate Alignment and Chain-of-Thought for Embodied Task Planning](https://arxiv.org/abs/2501.10074) · [Project](https://spatialcot.github.io/)
- `2024-12 B` **VSRE** · [Expand VSR Benchmark for VLLM to Expertize in Spatial Rules](https://arxiv.org/abs/2412.18224) · [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32945) · [Data · GitHub](https://github.com/peijin360/vsre)

<details>
<summary>43 related papers</summary>

- `2026-12 B+M` [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) · **WorldGround3D-Bench / WorldGround3D-1M** · [Code](https://github.com/PolyU-VCLab/WorldGround3D) · [Project](https://polyu-vclab.github.io/WorldGround3D-page)
- `2026-12 M` [QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs](https://arxiv.org/abs/2612.03339) · [NeurIPS 2026](https://openreview.net/forum?id=CbyT2otOb4) · [Code](https://github.com/fereenwong/QGround)
- `2026-12 M` [Resolving Set-Valued 3D Visual Grounding in 2D with One Vision-Language Model Call](https://arxiv.org/abs/2612.02382) · [GitHub](https://github.com/yathAg/set-valued-3dvg)
- `2026-12 B` [MammoGPS: A Benchmark for Visual Grounding, Perception, and Spatial Reasoning in Mammography](https://openreview.net/forum?id=rur6yVHoR5) · NeurIPS 2026
- `2026-11 M` [RVLM: Fewer Tokens, Better Resolution Scaling, Fine-Grained Spatial Grounding](https://arxiv.org/abs/2611.29146)
- `2026-11 M` [DACA: Dual-Anchor Collaborative Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2611.25722) · [Code](https://github.com/liujia99/DACA)
- `2026-11 B` [How Finely Can Vision-Language Models See Biology? Bio-VQA: A Benchmark for Taxonomic, Morphological, Spatial and Individual Reasoning](https://arxiv.org/abs/2611.05559)
- `2026-09 B` [EyeVQA: Benchmarking Ophthalmic Vision-Language Models from Recognition to Spatial Grounding](https://arxiv.org/abs/2609.32352) · [Data · GitHub](https://github.com/PKUTHM/EyeVQA)
- `2026-07 B` [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420) · [GitHub](https://github.com/MM-MVR/HoloCount) · [Project](https://mm-mvr.github.io/HoloCount)
- `2026-06 M` **ViGiL3D++** · [Scaling Diverse Language Generation for 3D Visual Grounding](https://arxiv.org/abs/2606.20946) · [GitHub](https://github.com/3dlg-hcvc/vigil3dpp) · [Project](https://3dlg-hcvc.github.io/vigil3dpp)
- `2026-06 M` [RT-Counter: Real-Time Text-Guided Open-Vocabulary Object Counting](https://arxiv.org/abs/2606.17561) · [Code](https://github.com/Jason-Mar1/RT-Counter)
- `2026-05 M` [SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching](https://arxiv.org/abs/2605.21788)
- `2026-04 M` **MCM-VG** · [Multiple Consistent 2D-3D Mappings for Robust Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2604.26261)
- `2026-04 M` [Enhancing Fine-Grained Spatial Grounding in 3D CT Report Generation via Discriminative Guidance](https://arxiv.org/abs/2604.10437)
- `2026-03 B+M` [TerraScope: Pixel-Grounded Visual Reasoning for Earth Observation](https://arxiv.org/abs/2603.19039) · **TerraScope-Bench** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shu_TerraScope_Pixel-Grounded_Visual_Reasoning_for_Earth_Observation_CVPR_2026_paper.html)
- `2026-03 M` [SpatialPoint: Spatial-aware Point Prediction for Embodied Localization](https://arxiv.org/abs/2603.26690)
- `2026-03 M` [UniGround: Universal 3D Visual Grounding via Training-Free Scene Parsing](https://arxiv.org/abs/2603.08131)
- `2026-03 M` [3D-DRES: Detailed 3D Referring Expression Segmentation](https://arxiv.org/abs/2603.02896) · **DetailRefer / DetailBase** · [AAAI 2026](https://doi.org/10.1609/aaai.v40i4.37288)
- `2026-02 B+M` [RegionReasoner: Region-Grounded Multi-Round Visual Reasoning](https://arxiv.org/abs/2602.03733) · **RegionDial-Bench** · [ICLR 2026](https://openreview.net/forum?id=KW6ZNSCrNG)
- `2026-02 M` [Z3D: Zero-Shot 3D Visual Grounding from Images](https://arxiv.org/abs/2602.03361) · [ACL 2026](https://aclanthology.org/2026.acl-short.13/) · [Code](https://github.com/col14m/z3d)
- `2026-01 M` [OnlineSI: Taming Large Language Model for Online 3D Understanding and Grounding](https://arxiv.org/abs/2601.16538)
- `2025-12 M` [OpenGround: Planning-based Online Perception for Open-World 3D Visual Grounding](https://arxiv.org/abs/2512.23020) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1639.pdf) · [Code](https://github.com/why-102/openground) · [Project](https://why-102.github.io/openground.io)
- `2025-12 M` [PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding](https://arxiv.org/abs/2512.20907) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5380.pdf)
- `2025-12 M` [View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs](https://arxiv.org/abs/2512.09215) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i9.37677)
- `2025-12 B` [Where Does It Exist from the Low-Altitude: Spatial Aerial Video Grounding](https://openreview.net/forum?id=ktvr5cyMdu) · NeurIPS 2025
- `2025-11 B+M` [C2F-Space: Coarse-to-Fine Space Grounding for Spatial Instructions using Vision-Language Models](https://arxiv.org/abs/2511.15333)
- `2025-11 M` **DEER-3D** · [Error-Driven Scene Editing for 3D Grounding in Large Language Models](https://arxiv.org/abs/2511.14086) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13545.pdf) · [Code](https://github.com/zhangyuejoslin/Deer-3D)
- `2025-09 M` [SCENEFORGE: Enhancing 3D-text alignment with Structured Scene Compositions](https://arxiv.org/abs/2509.15693) · [NeurIPS 2025](https://openreview.net/forum?id=BNpIO5iYGc)
- `2025-08 M` [Dual Enhancement on 3D Vision-Language Perception for Monocular 3D Visual Grounding](https://arxiv.org/abs/2508.19165) · [ACM MM 2025](https://doi.org/10.1145/3746027.3755497)
- `2025-06 B` [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) · **GeoEval3D** · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2563) · [Code](https://github.com/snskysk/GeoProg3D) · [Project](https://snskysk.github.io/GeoProg3D)
- `2025-06 M` [Visual Structures Helps Visual Reasoning: Addressing the Binding Problem in VLMs](https://arxiv.org/abs/2506.22146) · [NeurIPS 2025](https://openreview.net/forum?id=T52hZeT7rn)
- `2025-06 M` [SPAZER: Spatial-Semantic Progressive Reasoning Agent for Zero-shot 3D Visual Grounding](https://arxiv.org/abs/2506.21924) · [NeurIPS 2025](https://openreview.net/forum?id=nfxTpNiSMH)
- `2025-06 M` [Unified Representation Space for 3D Visual Grounding](https://arxiv.org/abs/2506.14238)
- `2025-06 B` [From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes](https://arxiv.org/abs/2506.04897) · **Anywhere3D-Bench** · [NeurIPS 2025](https://openreview.net/forum?id=Kzj3nBorD8)
- `2025-05 M` **SeeGround** · [Zero-Shot 3D Visual Grounding from Vision-Language Models](https://arxiv.org/abs/2505.22429)
- `2025-04 M` [DSM: Constructing a Diverse Semantic Map for 3D Visual Grounding](https://arxiv.org/abs/2504.08307) · [GitHub](https://github.com/binicey/DSM) · [Project](https://binicey.github.io/DSM)
- `2025-03 M` [ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning](https://arxiv.org/abs/2503.23297) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_ReasonGrounder_LVLM-Guided_Hierarchical_Feature_Splatting_for_Open-Vocabulary_3D_Visual_Grounding_CVPR_2025_paper.html)
- `2025-03 B` [Unveiling the Mist over 3D Vision-Language Understanding: Object-centric Evaluation with Chain-of-Analysis](https://arxiv.org/abs/2503.22420) · **Beacon3D** · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_Unveiling_the_Mist_over_3D_Vision-Language_Understanding_Object-centric_Evaluation_with_CVPR_2025_paper.html)
- `2024-12 M` [SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding](https://arxiv.org/abs/2412.04383) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_SeeGround_See_and_Ground_for_Zero-Shot_Open-Vocabulary_3D_Visual_Grounding_CVPR_2025_paper.html)
- `2024-10 M` [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2410.13860) · [Code](https://github.com/Sage-PhysicalAI/VLM-Grounder)
- `2024-10 B` [MC-Bench: A Benchmark for Multi-Context Visual Grounding in the Era of MLLMs](https://arxiv.org/abs/2410.12332) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2162) · [Code](https://github.com/XuYunqiu/MC-Bench) · [Project](https://xuyunqiu.github.io/MC-Bench)
- `2024-07 M` [RefMask3D: Language-Guided Transformer for 3D Referring Segmentation](https://arxiv.org/abs/2407.18244) · [ACM MM 2024](https://doi.org/10.1145/3664647.3680998) · [Code](https://github.com/heshuting555/RefMask3D)
- `2024-07 B+M` [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) · **ReGround3D** · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01267.pdf) · [Code](https://github.com/ZCMax/ScanReason) · [Project](https://zcmax.github.io/projects/ScanReason)

</details>

[↑ Topic index](#topics)

<a id="topic-geometry"></a>

#### Metric and 3D geometry · 160

- `2026-12 B` [Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space](https://arxiv.org/abs/2612.39846)
- `2026-12 M` [SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency](https://arxiv.org/abs/2612.30876)
- `2026-12 M` **MoVE-MLLM** · [Adaptive Spatial Reasoning with Evolving Visual Expert Selection](https://arxiv.org/abs/2612.15172)
- `2026-12 M` [Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry](https://arxiv.org/abs/2612.09691) · **SpaBench / SpaDataset** · [NeurIPS 2026](https://openreview.net/forum?id=7OtFTKPxC5)
- `2026-12 M` [Reason the Scene, Reconstruct the Space, Render the Unseen: TinkerCube for Spatial Intelligence](https://arxiv.org/abs/2612.06016)
- `2026-11 M` [Structured 3D Scene Representations Improve VLM Spatial Reasoning](https://arxiv.org/abs/2611.38360)
- `2026-11 B+M` [Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments](https://arxiv.org/abs/2611.32094) · **Clinical3D-45K**
- `2026-11 M` [SpatialDuet: Bayesian task routing between a metric expert and a geometry expert for spatial intelligence](https://arxiv.org/abs/2611.29168)
- `2026-11 B+M` [SpatialCast: Reading the 3D World via Cast Shadows](https://arxiv.org/abs/2611.22657)
- `2026-11 M` [SpatialMind: Adaptive Multi-Level Geometric Fusion for Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2611.22415) · [Code](https://github.com/zhaosb-star/SpatialMind)
- `2026-10 M` [Zhengrong-Spatial-Aware 1.0: Advancing 3D Multimodal Intelligence](https://arxiv.org/abs/2610.37216)
- `2026-10 M` [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) · **GeoUG** · [Code](https://github.com/hku-sail/GeoUG) · [Project](https://yangr116.github.io/geoug-project-page)
- `2026-10 M` [Think-Capture: Active 3D Geometry Acquisition for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.29232) · [Code](https://github.com/819346675/Think-Capture)
- `2026-10 M` [DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.22356) · [Code](https://github.com/sumuru789/DK-VLM) · [Project](https://sumuru789.github.io/DK-VLM-website)
- `2026-10 M` [GeoReader: Learning Latent Geometry for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.18694) · [Code](https://github.com/iris0329/GeoReader) · [Project](https://iris0329.github.io/georeader-homepage)
- `2026-10 B` [RoTA-Bench: Evaluating 3D Spatial Reasoning through Interactive Projection Alignment](https://arxiv.org/abs/2610.17665)
- `2026-10 M` [GeoLatent: Geometry-Guided Latent Structuring with Routed Optimization for 3D Reasoning](https://arxiv.org/abs/2610.02091)
- `2026-09 M` [Soft Spatial Reasoning](https://arxiv.org/abs/2609.38717) · [Code](https://github.com/rafiibnsultan/Soft_Spatial_Reasoning)
- `2026-09 M` [GaugeVLM: Structuring Spatial Supervision with Measured Geometric Interventions](https://arxiv.org/abs/2609.38285)
- `2026-09 M` [Geometric Encoding for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.34148)
- `2026-09 M` [SceneScaffold: Active Scene-State Construction for Unified 3D Scene Understanding](https://arxiv.org/abs/2609.33518) · [NeurIPS 2026](https://openreview.net/forum?id=B3wsHZckwI) · [Code](https://github.com/lixiangqi707/SceneScaffold)
- `2026-09 B+M` [DepthEvidence: Unifying Metric Depth Prediction and Geometric Reasoning in Multimodal Language Models](https://arxiv.org/abs/2609.31103) · **Depth-VQA**
- `2026-09 B` [Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes](https://arxiv.org/abs/2609.25841) · **MetricReasoner** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5753.pdf)
- `2026-09 B` [SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes](https://arxiv.org/abs/2609.16233)
- `2026-09 M` **TTL-SR** · [Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning](https://arxiv.org/abs/2609.06004) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835932)
- `2026-08 M` [Qwen-3D: A Generalist 3D Vision-Language Model for Spatial Understanding](https://arxiv.org/abs/2608.02980) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3614.pdf)
- `2026-08 B` [SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2608.01709) · [Project](https://namhai1810.github.io/SpatialQuery)
- `2026-07 M` **VLM-IE3D** · [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/abs/2607.21595) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/446.pdf) · [Code](https://github.com/Vegetebird/VLM-IE3D)
- `2026-07 M` [Towards Enhancing 3D Spatial Reasoning in Medical Multimodal Large Language Models](https://arxiv.org/abs/2607.13860) · [Code](https://github.com/2020420145009/hounsfield)
- `2026-07 M` [AffIn-Space: Learning Affine-Invariant Representations for 3D Spatial Understanding with MLLMs](https://openreview.net/forum?id=ZRymA5ujIZ) · ICML 2026
- `2026-07 M` [Answering Cross-Dimensional Geometric Visual Questions by Multi-constraint Spatial Reasoning](https://aclanthology.org/2026.findings-acl.1656/) · ACL Findings 2026
- `2026-06 M` [SpatialSV: Internalizing Interpretable 3D Spatial Awareness in MLLMs via Task-Oriented Visual Supervision](https://arxiv.org/abs/2606.19915) · [IJCAI 2026](https://ijcai.org/proceedings/2026/188)
- `2026-06 M` [OneCanvas: 3D Scene Understanding via Panoramic Reprojection](https://arxiv.org/abs/2606.19253) · [NeurIPS 2026](https://openreview.net/forum?id=z9GVQGjnKg) · [Code](https://github.com/baranowskibrt/onecanvas) · [Project](https://baranowskibrt.github.io/onecanvas)
- `2026-06 M` [MASER: Modality-Adaptive Specialist Routing for Embodied 3D Spatial Intelligence](https://arxiv.org/abs/2606.02463)
- `2026-05 M` [Multi-Turn Multi-Agent Dialogue for Collaborative Reconstruction Improves VLM Performance on Spatial Reasoning, But Only Barely](https://arxiv.org/abs/2605.31387)
- `2026-05 M` **GR3D** · [Grounded 3D-Aware Spatial Vision-Language Modeling](https://arxiv.org/abs/2605.30307) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cheng_Grounded_3D-Aware_Spatial_Vision-Language_Modeling_CVPR_2026_paper.html)
- `2026-05 M` [Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning](https://arxiv.org/abs/2605.30231) · **GASP** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yeh_Beyond_3D_VQAs_Injecting_3D_Spatial_Priors_into_Vision-Language_Models_CVPR_2026_paper.html) · [GitHub](https://github.com/danielchyeh/GASP) · [Project](https://danielchyeh.github.io/GASP)
- `2026-05 B` [Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models](https://arxiv.org/abs/2605.29074) · [ACM MM 2026](https://doi.org/10.1145/3767308.3836261)
- `2026-05 M` **GAMSI** · [Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence](https://arxiv.org/abs/2605.25334)
- `2026-05 B` [SPACENUM: Revisiting Spatial Numerical Understanding in VLMs](https://arxiv.org/abs/2605.23898)
- `2026-05 M` [GeoWorld-VLM: Geometry from World Models for Vision-Language Models](https://arxiv.org/abs/2605.16713)
- `2026-05 M` [SpatialForge: Bootstrapping 3D-Aware Spatial Reasoning from Open-World 2D Images](https://arxiv.org/abs/2605.11462)
- `2026-04 B` [Beyond a Single Frame: Multi-Frame Spatially Grounded Reasoning Across Volumetric MRI](https://arxiv.org/abs/2604.15808) · **SGMRI-VQA**
- `2026-04 M` [GeoAlign: Geometric Feature Realignment for MLLM Spatial Reasoning](https://arxiv.org/abs/2604.12630)
- `2026-04 M` [Let Geometry GUIDE: Layer-wise Unrolling of Geometric Priors in Multimodal LLMs](https://arxiv.org/abs/2604.05695)
- `2026-04 M` [Lifting Unlabeled Internet-level Data for 3D Scene Understanding](https://arxiv.org/abs/2604.01907) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Lifting_Unlabeled_Internet-level_Data_for_3D_Scene_Understanding_CVPR_2026_paper.html)
- `2026-03 B+M` [SpatialStack: Layered Geometry-Language Fusion for 3D VLM Spatial Reasoning](https://arxiv.org/abs/2603.27437) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_SpatialStack_Layered_Geometry-Language_Fusion_for_3D_VLM_Spatial_Reasoning_CVPR_2026_paper.html)
- `2026-03 M` **GeoSR** · [Make Geometry Matter for Spatial Reasoning](https://arxiv.org/abs/2603.26639) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/482.pdf) · [Code](https://github.com/SuhZhang/GeoSR) · [Project](https://suhzhang.github.io/GeoSR)
- `2026-03 M` [HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models](https://arxiv.org/abs/2603.25411) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_HiSpatial_Taming_Hierarchical_3D_Spatial_Understanding_in_Vision-Language_Models_CVPR_2026_paper.html) · [Code](https://github.com/microsoft/HiSpatial) · [Project](https://microsoft.github.io/HiSpatial)
- `2026-03 M` [GAP-MLLM: Geometry-Aligned Pre-training for Activating 3D Spatial Perception in Multimodal Large Language Models](https://arxiv.org/abs/2603.16461) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1515.pdf)
- `2026-03 M` [RieMind: Geometry-Grounded Spatial Agent for Scene Understanding](https://arxiv.org/abs/2603.15386)
- `2026-03 B+M` [LatentGeo: Learnable Auxiliary Constructions in Latent Space for Multimodal Geometric Reasoning](https://arxiv.org/abs/2603.12166)
- `2026-03 M` [Boosting MLLM Spatial Reasoning with Geometrically Referenced 3D Scene Representations](https://arxiv.org/abs/2603.08592)
- `2026-02 B` [PointCoT: A Multi-modal Benchmark for Explicit 3D Geometric Reasoning](https://arxiv.org/abs/2602.23945)
- `2026-02 B` **SSI-Bench** · [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) · [ICML 2026](https://openreview.net/forum?id=1YJiPH8UFQ) · [Code](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/)
- `2026-02 M` [Thinking with Geometry: Active Geometry Integration for Spatial Reasoning](https://arxiv.org/abs/2602.06037) · **GeoThinker** · [ICML 2026](https://openreview.net/forum?id=2mEC3bPBlS) · [Code](https://github.com/Li-Hao-yuan/GeoThinker)
- `2026-01 B` [SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery](https://arxiv.org/abs/2601.13401)
- `2025-12 M` [Lemon: A Unified and Scalable 3D Multimodal Model for Universal Spatial Understanding](https://arxiv.org/abs/2512.12822)
- `2025-12 B` [Think, Then Look: Active Spatial Reasoning for House-Scale 3D Scene Understanding](https://arxiv.org/abs/2512.03284)
- `2025-12 M` [Masking Matters: Unlocking the Spatial Reasoning Capabilities of LLMs for 3D Scene-Language Understanding](https://arxiv.org/abs/2512.02487) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeon_Masking_Matters_Unlocking_the_Spatial_Reasoning_Capabilities_of_LLMs_for_CVPR_2026_paper.html) · [Code](https://github.com/Jyerim/3D-SLIM)
- `2025-11 M` [DenseScan: Advancing 3D Scene Understanding with 2D Dense Annotation](https://arxiv.org/abs/2512.00226)
- `2025-11 M` [HMR3D: Hierarchical Multimodal Representation for 3D Scene Understanding with Large Vision-Language Model](https://arxiv.org/abs/2511.22961)
- `2025-11 M` [Geometrically-Constrained Agent for Spatial Reasoning](https://arxiv.org/abs/2511.22659) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Geometrically-Constrained_Agent_for_Spatial_Reasoning_CVPR_2026_paper.html)
- `2025-11 M` **G²VLM** · [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Hu_G2VLM_Geometry_Grounded_Vision_Language_Model_with_Unified_3D_Reconstruction_CVPR_2026_paper.html) · [Code](https://github.com/Sage-PhysicalAI/G2VLM)
- `2025-11 M` [SpatialGeo:Boosting Spatial Reasoning in Multimodal LLMs via Geometry-Semantics Fusion](https://arxiv.org/abs/2511.17308) · [Code](https://github.com/Ricky-PLUS/SpatialGeo) · [Project](https://ricky-plus.github.io/SpatialGeoPages)
- `2025-11 M` [DenseAnnotate: Enabling Scalable Dense Caption Collection for Images and 3D Scenes via Spoken Descriptions](https://arxiv.org/abs/2511.12452)
- `2025-11 M` [Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression](https://arxiv.org/abs/2511.11239) · **GEODE**
- `2025-11 M` **SandboxVLM** · [Abstract 3D Perception for Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2511.10946) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Abstract_3D_Perception_for_Spatial_Intelligence_in_Vision-Language_Models_CVPR_2026_paper.html)
- `2025-10 M` [Finding 3D Scene Analogies with Multimodal Foundation Models](https://arxiv.org/abs/2510.23184)
- `2025-10 B+M` [REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting](https://arxiv.org/abs/2510.16410) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Shi_REALM_An_MLLM-Agent_Framework_for_Open_World_3D_Reasoning_Segmentation_CVPR_2026_paper.html) · [Code](https://github.com/ChangyueShi/REALM-Code) · [Project](https://ChangyueShi.github.io/REALM)
- `2025-09 M` [Euclid's Gift: Enhancing Spatial Perception and Reasoning in Vision-Language Models via Geometric Surrogate Tasks](https://arxiv.org/abs/2509.24473) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41466) · [Project](https://zgca-ai4edu.github.io/Euclids_Gift)
- `2025-09 B+M` **MSMU-Bench** · [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) · [NeurIPS 2025](https://openreview.net/forum?id=PRCizVyL1K) · [Code](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU)
- `2025-09 B+M` [GeoPQA: Bridging the Visual Perception Gap in MLLMs for Geometric Reasoning](https://arxiv.org/abs/2509.17437) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.1400/)
- `2025-09 B` [Text-Scene: A Scene-to-Language Parsing Framework for 3D Scene Understanding](https://arxiv.org/abs/2509.16721) · **InPlan3D**
- `2025-09 M` [SmolRGPT: Efficient Spatial Reasoning for Warehouse Environments with 600M Parameters](https://arxiv.org/abs/2509.15490) · [Code](https://github.com/abtraore/SmolRGPT)
- `2025-09 M` [Reg3D: Reconstructive Geometry Instruction Tuning for 3D Scene Understanding](https://arxiv.org/abs/2509.03635)
- `2025-07 M` [Towards Scalable Spatial Intelligence via 2D-to-3D Data Lifting](https://arxiv.org/abs/2507.18678) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1131)
- `2025-07 M` [Spatial 3D-LLM: Exploring Spatial Awareness in 3D Vision-Language Models](https://arxiv.org/abs/2507.16524) · ICME 2025† · [GitHub](https://github.com/bjshuyuan/Spatial-3D-LLM)
- `2025-07 M` [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781) · [NeurIPS 2025](https://openreview.net/forum?id=JaOcuRbglz) · [Code](https://github.com/liziwennba/SURPRISE3D)
- `2025-07 M` [Learn 3D VQA Better with Active Selection and Reannotation](https://arxiv.org/abs/2507.04630) · [ACM MM 2025](https://doi.org/10.1145/3746027.3755515) · [GitHub](https://github.com/fz-zsl/AQuA)
- `2025-07 M` [HCNQA: Enhancing 3D VQA with Hierarchical Concentration Narrowing Supervision](https://arxiv.org/abs/2507.01800) · [Code](https://github.com/JianuoZhu/HCNQA)
- `2025-06 B` [GIQ: Benchmarking 3D Geometric Reasoning of Vision Foundation Models with Simulated and Real Polyhedra](https://arxiv.org/abs/2506.08194) · [ICLR 2026](https://openreview.net/forum?id=Uf8X57bQIr)
- `2025-06 M` [Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs](https://arxiv.org/abs/2506.04220) · [NeurIPS 2025](https://openreview.net/forum?id=rbIlWjTFKj) · [Code](https://github.com/neu-3dvi/struct2d)
- `2025-06 M` [3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding](https://arxiv.org/abs/2506.01946) · [NeurIPS 2025](https://openreview.net/forum?id=KQuVaVUPL6) · [Code](https://github.com/Visual-AI/3DRS) · [Project](https://visual-ai.github.io/3drs)
- `2025-05 M` [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) · [NeurIPS 2025](https://openreview.net/forum?id=RnXS7aK4rK) · [Code](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/)
- `2025-05 M` [3D Question Answering via only 2D Vision-Language Models](https://arxiv.org/abs/2505.22143) · [ICML 2025](https://openreview.net/forum?id=IkhJApkJQ3)
- `2025-05 B+M` [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fan_VLM-3R_Vision-Language_Models_Augmented_with_Instruction-Aligned_3D_Reconstruction_CVPR_2026_paper.html) · [Code](https://github.com/VITA-Group/VLM-3R) · [Project](https://vlm-3r.github.io/)
- `2025-05 B+M` [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) · **SSRBench** · [NeurIPS 2025](https://openreview.net/forum?id=SOc0tHCewe) · [Code](https://github.com/yliu-cs/SSR) · [Project](https://yliu-cs.github.io/SSR)
- `2025-05 M` [SpatialLLM: A Compound 3D-Informed Design towards Spatially-Intelligent Large Multimodal Models](https://arxiv.org/abs/2505.00788) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ma_SpatialLLM_A_Compound_3D-Informed_Design_towards_Spatially-Intelligent_Large_Multimodal_Models_CVPR_2025_paper.html) · [GitHub](https://github.com/3d-spatial-reasoning/spatial-llm)
- `2025-04 M` [SpatialReasoner: Towards Explicit and Generalizable 3D Spatial Reasoning](https://arxiv.org/abs/2504.20024) · [NeurIPS 2025](https://openreview.net/forum?id=hFaXVjRFHI) · [Code](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/)
- `2025-03 M` [VoxRep: Enhancing 3D Spatial Understanding in 2D Vision-Language Models via Voxel Representation](https://arxiv.org/abs/2503.21214)
- `2025-03 M` [MLLM-For3D: Adapting Multimodal Large Language Model for 3D Reasoning Segmentation](https://arxiv.org/abs/2503.18135) · [NeurIPS 2025](https://openreview.net/forum?id=IiPSP4OUYx)
- `2025-03 M` **CUA-O3D** · [Cross-Modal and Uncertainty-Aware Agglomeration for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2503.16707) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Li_Cross-Modal_and_Uncertainty-Aware_Agglomeration_for_Open-Vocabulary_3D_Scene_Understanding_CVPR_2025_paper.html) · [Code](https://github.com/TyroneLi/CUA_O3D)
- `2025-03 B` [MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs](https://arxiv.org/abs/2503.13111) · **CA-VQA** · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2320)
- `2025-03 B` [Open3D-VQA: A Benchmark for Comprehensive Spatial Reasoning with Multimodal Large Language Model in Open Space](https://arxiv.org/abs/2503.11094) · [Code](https://github.com/EmbodiedCity/Open3D-VQA.code)
- `2025-03 M` [Decoupling the components of geometric understanding in Vision Language Models](https://arxiv.org/abs/2503.03840)
- `2025-03 M` [DSPNet: Dual-vision Scene Perception for Robust 3D Question Answering](https://arxiv.org/abs/2503.03190) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Luo_DSPNet_Dual-vision_Scene_Perception_for_Robust_3D_Question_Answering_CVPR_2025_paper.html) · [Code](https://github.com/LZ-CH/DSPNet)
- `2025-03 M` [Inst3D-LMM: Instance-Aware 3D Scene Understanding with Multi-modal Instruction Tuning](https://arxiv.org/abs/2503.00513) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yu_Inst3D-LMM_Instance-Aware_3D_Scene_Understanding_with_Multi-modal_Instruction_Tuning_CVPR_2025_paper.html)
- `2025-01 M` [3UR-LLM: An End-to-End Multimodal Large Language Model for 3D Scene Understanding](https://arxiv.org/abs/2501.07819)
- `2024-12 B` [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036) · [ICML 2026](https://openreview.net/forum?id=NMn3qzg6hQ) · [Code](https://github.com/Changhao-Xiang/GePBench)
- `2024-12 B` [3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark](https://arxiv.org/abs/2412.07825) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1723) · [Data](https://huggingface.co/datasets/ccvl/3DSRBench) · [Project](https://3dsrbench.github.io/)
- `2024-12 M` [3D Spatial Understanding in MLLMs: Disambiguation and Evaluation](https://arxiv.org/abs/2412.06613)
- `2024-11 M` [Video-3D LLM: Learning Position-Aware Video Representation for 3D Scene Understanding](https://arxiv.org/abs/2412.00493) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zheng_Video-3D_LLM_Learning_Position-Aware_Video_Representation_for_3D_Scene_Understanding_CVPR_2025_paper.html) · [Code](https://github.com/LaVi-Lab/Video-3D-LLM)
- `2024-11 M` [Open-Vocabulary Octree-Graph for 3D Scene Understanding](https://arxiv.org/abs/2411.16253) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2021) · [Code](https://github.com/yifeisu/OV-Octree-Graph)
- `2024-09 M` [LLaVA-3D: A Simple yet Effective Pathway to Empowering LMMs with 3D-awareness](https://arxiv.org/abs/2409.18125) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1603) · [Code](https://github.com/ZCMax/LLaVA-3D) · [Project](https://zcmax.github.io/projects/LLaVA-3D/)
- `2024-08 B+M` [Space3D-Bench: Spatial 3D Question Answering Benchmark](https://arxiv.org/abs/2408.16662) · **RAG3D-Chat**
- `2024-08 B` **GeoMeter** · [Understanding Depth and Height Perception in Large Visual-Language Models](https://arxiv.org/abs/2408.11748)
- `2024-08 M` [LLMI3D: MLLM-based 3D Perception from a Single 2D Image](https://arxiv.org/abs/2408.07422)

<details>
<summary>52 related papers</summary>

- `2026-12 B` [From Scenes to Semantics: PersianClevr for Bilingual 3D Visual Reasoning](https://arxiv.org/abs/2612.19511) · [Data](https://huggingface.co/datasets/PrismaticLab/PersianClevr)
- `2026-12 M` [Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning](https://arxiv.org/abs/2612.16144)
- `2026-11 A` **MMSI4D** · [Understanding Multimodal Social Interaction Beyond the Image Plane](https://arxiv.org/abs/2611.39981)
- `2026-10 B` [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/abs/2610.41651) · **MIRA-Bench** · [NeurIPS 2026](https://openreview.net/forum?id=SD4Gs6UDWS) · [Code](https://github.com/EvaYin-cloud/MIRA-Bench)
- `2026-10 M` [Beyond Pattern Matching in 3D MLLMs: Part-Level Functional Reasoning for Generalizable Recognition](https://arxiv.org/abs/2610.32262) · [ACM MM 2026](https://doi.org/10.1145/3767308.3836480) · [GitHub](https://github.com/this233/pfir-3d)
- `2026-10 M` [P$^3$-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models](https://arxiv.org/abs/2610.28018) · [NeurIPS 2026](https://openreview.net/forum?id=XlVqVpPeMI)
- `2026-10 M` [Unravel: Recovering an Interactive 3D Scene from a Single Image](https://arxiv.org/abs/2610.16146)
- `2026-10 M` **OctLLM** · [Octrees as an Explicit 3D Language](https://arxiv.org/abs/2610.02388) · [Code](https://github.com/octree-nn/octllm) · [Project](https://plurato.github.io/OctLLM-page)
- `2026-09 M` [From Alignment to Fusion in 3D Vision-Language](https://arxiv.org/abs/2609.28222)
- `2026-09 M` [Fysiverse-3D-Vision Technical Report: Generating Executable 3D Worlds from Images through Unified Spatial Reasoning](https://arxiv.org/abs/2609.25741)
- `2026-09 M` [GoDeep: Annotation-Free Open-Vocabulary 3D Scene Understanding via Language-Space Lifting](https://arxiv.org/abs/2609.09082)
- `2026-09 B` [MetaStructAtlas: A Grounded 3D Vision-Language Dataset and Benchmark for Functional and Structural Reasoning in Whole-Body PET/CT](https://arxiv.org/abs/2609.03690) · **MetaStructVQA**
- `2026-08 B` [StateSight: Benchmarking Latent Spatial-State Reconstruction in Vision-Language Models](https://arxiv.org/abs/2608.20414)
- `2026-08 M` [Disentangling 3D Modeling from Spatial Reasoning](https://arxiv.org/abs/2608.05242)
- `2026-08 M` [SmartMage: Dynamic Modality Orchestration for 3D Scene Understanding](https://arxiv.org/abs/2608.05137) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835083) · [GitHub](https://github.com/YueCheong/SmartMage) · [Project](https://yuecheong.github.io/SmartMage)
- `2026-07 M` [On the Efficacy of Self-Supervised Point Cloud Encoders for Efficient 3D Large Language Models](https://arxiv.org/abs/2607.29136)
- `2026-07 M` [Beyond Visual Ambiguity: Guiding Robust Monocular Depth Estimation in Challenging Scenarios via Detailed Long Captions](https://arxiv.org/abs/2607.28285) · **CapDepth** · [ACM MM 2026](https://doi.org/10.1145/3767308.3834932)
- `2026-06 B` [3D-PLOT-LLM: Part-Level Object Tokens for 3D Large Language Models](https://arxiv.org/abs/2606.19828) · **PartVerse-QA** · [NeurIPS 2026](https://openreview.net/forum?id=tubVmG86qx)
- `2026-06 M` [Language as a Sensor: Calibrated Spatial Belief Estimation in 3D Scenes from Natural Language](https://arxiv.org/abs/2606.08666) · **VL-Map** · [Code](https://github.com/MIT-SPARK/Language-As-A-Sensor) · [Project](https://aryan-naveen.github.io/language-as-a-sensor)
- `2026-05 B+M` [DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs](https://arxiv.org/abs/2605.15876)
- `2026-05 B` [Lost in Volume: The CT-SpatialVQA Benchmark for Evaluating Semantic-Spatial Understanding of 3D Medical Vision-Language Models](https://arxiv.org/abs/2605.08787)
- `2026-04 M` [MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding](https://arxiv.org/abs/2604.09167)
- `2026-04 M` **UniScene3D** · [RGB-Pointmap Pretraining for Unified 3D Scene Understanding](https://arxiv.org/abs/2604.02546) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4286.pdf) · [Code](https://github.com/Yebulabula/UniScene3D) · [Project](https://yebulabula.github.io/UniScene3D)
- `2026-03 M` [Chat-Scene++: Exploiting Context-Rich Object Identification for 3D LLM](https://arxiv.org/abs/2603.27507)
- `2026-03 M` [3DCity-LLM: Empowering Multi-modality Large Language Models for 3D City-scale Perception and Understanding](https://arxiv.org/abs/2603.23447) · [Code](https://github.com/SYSU-3DSTAILab/3D-City-LLM)
- `2026-03 B+M` [DeepSight: Bridging Depth Maps and Language with a Depth-Driven Multimodal Model](https://arxiv.org/abs/2603.06090)
- `2026-01 M` [MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources](https://arxiv.org/abs/2601.22054) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7476.pdf) · [Code](https://github.com/metric-anything/metric-anything) · [Project](https://metric-anything.github.io/metric-anything-io)
- `2026-01 M` [3D CoCa v2: Contrastive Learners with Test-Time Search for Generalizable Spatial Intelligence](https://arxiv.org/abs/2601.06496) · [Code](https://github.com/AIGeeksGroup/3DCoCav2)
- `2025-11 M` [Scenes as Tokens: Multi-Scale Normal Distributions Transform Tokenizer for General 3D Vision-Language Understanding](https://arxiv.org/abs/2511.21191) · **NDTokenizer3D** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tang_Scenes_as_Tokens_Multi-Scale_Normal_Distributions_Transform_Tokenizer_for_General_CVPR_2026_paper.html)
- `2025-11 M` [LLaVA$^3$: Representing 3D Scenes like a Cubist Painter to Boost 3D Scene Understanding of VLMs](https://arxiv.org/abs/2511.16454) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i10.37791)
- `2025-11 M` [Part-X-MLLM: Part-aware 3D Multimodal Large Language Model](https://arxiv.org/abs/2511.13647) · [ICLR 2026](https://openreview.net/forum?id=WffiETiSeU)
- `2025-10 M` [Mamba-3VL: Taming State Space Model for 3D Vision Language Learning](https://iccv.thecvf.com/virtual/2025/poster/2351) · ICCV 2025
- `2025-08 M` [UniUGG: Unified 3D Understanding and Generation via Geometric-Semantic Encoding](https://arxiv.org/abs/2508.11952) · [ICLR 2026](https://openreview.net/forum?id=XbMp83tvK7)
- `2025-07 B` [BenchDepth: Are We on the Right Way to Evaluate Depth Foundation Models?](https://arxiv.org/abs/2507.15321) · [GitHub](https://github.com/zhyever/BenchDepth) · [Project](https://zhyever.github.io/benchdepth)
- `2025-07 M` [GaussianVLM: Scene-centric 3D Vision-Language Models using Language-aligned Gaussian Splats for Embodied Reasoning and Beyond](https://arxiv.org/abs/2507.00886)
- `2025-06 M` [LEO-VL: Efficient Scene Representation for Scalable 3D Vision-Language Learning](https://arxiv.org/abs/2506.09935)
- `2025-06 M` [Pts3D-LLM: Studying the Impact of Token Structure for 3D Scene Understanding With Large Language Models](https://arxiv.org/abs/2506.05689)
- `2025-05 M` [Uni3D-MoE: Scalable Multimodal 3D Scene Understanding via Mixture of Experts](https://arxiv.org/abs/2505.21079)
- `2025-05 M` [CCL-LGS: Contrastive Codebook Learning for 3D Language Gaussian Splatting](https://arxiv.org/abs/2505.20469) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/290) · [Code](https://github.com/epsilontl/CCL-LGS) · [Project](https://epsilontl.github.io/CCL-LGS)
- `2025-05 M` [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) · [NeurIPS 2025](https://openreview.net/forum?id=uHGG3s0XyZ) · [Code](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation)
- `2025-03 M` [Decorum: A Language-Based Approach For Style-Conditioned Synthesis of Indoor 3D Scenes](https://arxiv.org/abs/2503.18155)
- `2025-03 M` [ExCap3D: Expressive 3D Scene Understanding via Object Captioning with Varying Detail](https://arxiv.org/abs/2503.17044) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1623) · [Code](https://github.com/cy94/ExCap3D) · [Project](https://cy94.github.io/excap3d)
- `2025-03 M` **UniVLG** · [Unifying 2D and 3D Vision-Language Understanding](https://arxiv.org/abs/2503.10745) · [ICML 2025](https://openreview.net/forum?id=FcTeo26AfZ)
- `2025-03 M` [SplatTalk: 3D VQA with Gaussian Splatting](https://arxiv.org/abs/2503.06271) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2061)
- `2025-02 B` [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.414/) · [Code](https://github.com/ml-postech/GeoDANO)
- `2024-12 M` [3DGraphLLM: Combining Semantic Graphs and Large Language Models for 3D Scene Understanding](https://arxiv.org/abs/2412.18450) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2415) · [Code](https://github.com/CognitiveAISystems/3DGraphLLM)
- `2024-12 B+M` [LSceneLLM: Enhancing Large 3D Scene Understanding Using Adaptive Visual Preferences](https://arxiv.org/abs/2412.01292) · **XR-Scene** · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhi_LSceneLLM_Enhancing_Large_3D_Scene_Understanding_Using_Adaptive_Visual_Preferences_CVPR_2025_paper.html)
- `2024-11 M` [PerLA: Perceptive 3D Language Assistant](https://arxiv.org/abs/2411.19774) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mei_PerLA_Perceptive_3D_Language_Assistant_CVPR_2025_paper.html) · [Code](https://github.com/gfmei/PerLA) · [Project](https://gfmei.github.io/PerLA)
- `2024-11 M` [ROOT: VLM based System for Indoor Scene Understanding and Beyond](https://arxiv.org/abs/2411.15714) · [Code](https://github.com/harrytea/ROOT)
- `2024-10 M` [3D Vision-Language Gaussian Splatting](https://arxiv.org/abs/2410.07577) · [ICLR 2025](https://openreview.net/forum?id=SSE9myD9SG)
- `2024-09 B+M` [Robin3D: Improving 3D Large Language Model via Robust Instruction Tuning](https://arxiv.org/abs/2410.00255) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1036)
- `2024-07 M` [Dense Multimodal Alignment for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2407.09781) · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/06612.pdf)

</details>

[↑ Topic index](#topics)

<a id="topic-views"></a>

#### Pose and viewpoint changes · 126

- `2026-12 B` [SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections](https://arxiv.org/abs/2612.33040)
- `2026-12 M` [I-CVA: Identity-Initialized Cross-View Adaptation for Compact Multimodal Models](https://arxiv.org/abs/2612.30038) · [Code](https://github.com/tejas1794/icva)
- `2026-12 M` [CrossViewReasoner: Spatial Reasoning for Active Perception](https://arxiv.org/abs/2612.28172) · [Code](https://github.com/ZhongyaoTuo/CrossViewReasoner)
- `2026-12 B+M` **3DCoordBench** · [Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action](https://arxiv.org/abs/2612.24106)
- `2026-12 M` [Fuse-to-Imagination: Geometrically Grounded Progressive Spatial Reasoning](https://arxiv.org/abs/2612.23932) · [Code](https://github.com/LittttleRed/fuse-to-imagination-code) · [Project](https://littttlered.github.io/fuse-to-imagination)
- `2026-12 B` **ORBIT-3D** · [Do VLMs See Space Beyond Their Own Viewpoint?](https://arxiv.org/abs/2612.16701)
- `2026-12 M` [GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning](https://arxiv.org/abs/2612.13697)
- `2026-12 M` [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349) · [GitHub](https://github.com/cvlab-kaist/Quartet4D) · [Project](https://cvlab-kaist.github.io/Quartet4D)
- `2026-11 M` [RevealBelief: Calibrated Spatial Reasoning from Revealing Views](https://arxiv.org/abs/2611.40517)
- `2026-11 B` [Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs](https://arxiv.org/abs/2611.40471)
- `2026-11 B+M` [SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence](https://arxiv.org/abs/2611.36849)
- `2026-11 B+M` [Bridging Blind Spots With Words: Decentralized Multi-View Spatial Reasoning via Language-Constrained Communication](https://arxiv.org/abs/2611.29112)
- `2026-11 M` [S-Mind: Internalizing Multi-View Geometry for Spatial Intelligence](https://arxiv.org/abs/2611.28649)
- `2026-11 B` [StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning](https://arxiv.org/abs/2611.27915) · **Stereo3D-Bench** · [Project](https://xpeng-robotics.github.io/stereovlm)
- `2026-10 B` [Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?](https://arxiv.org/abs/2610.34149) · **SATE-Bench** · [Code](https://github.com/gtc-gh/SATE-Bench) · [Project](https://gtc-gh.github.io/SATE-Bench)
- `2026-10 M` [Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction](https://arxiv.org/abs/2610.23302) · **Spatial-TRM**
- `2026-10 M` [EgoP$^{2}$C: Internalizing Plan-Perceive-Compose for Spatial Reasoning in Egocentric Video](https://arxiv.org/abs/2610.22681)
- `2026-10 B` [Frame Evidence:A Benchmark for Reference Frames and Visual Evidence in Multi-Image Spatial Reasoning](https://arxiv.org/abs/2610.19564)
- `2026-10 B` [Same Space or Not: Benchmarking Spatial Intelligence Through Cross-View Contradictions](https://arxiv.org/abs/2610.23959) · **SSoN**
- `2026-10 M` **Vantage** · [Seek-and-View Reasoning for Multi-View Spatial Understanding](https://arxiv.org/abs/2610.11810)
- `2026-10 M` [Render to Reason: Novel-View Semantic Prediction Improves Spatial Understanding in VLMs](https://arxiv.org/abs/2610.05417) · [Code](https://github.com/yuqunw/R2R) · [Project](https://yuqunw.github.io/Render2Reason)
- `2026-10 M` [Fine-Tuning VLM for Enhancing AI's Spatial Intelligence: Understanding 3D and 2D Rotations](https://arxiv.org/abs/2610.04206)
- `2026-09 M` [LeRF: Learning Reference Coordinate Frames for Perspective Taking Reasoning](https://arxiv.org/abs/2609.36219)
- `2026-09 B` **SPACE** · [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835525) · [Code](https://github.com/JHang2020/SPACE-Eval)
- `2026-09 M` [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](https://arxiv.org/abs/2609.07258) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/12480.pdf) · [Code](https://github.com/co1dspring/MV-STRIDE) · [Project](https://co1dspring.github.io/MV-STRIDE)
- `2026-09 B` [Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.06880) · **POVBench** · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.2083/) · [Code](https://github.com/mimo-owl/povbench-eval) · [Project](https://mimo-owl.github.io/POVBench)
- `2026-09 B+M` [SEERBench: A Spatial Ego-Exo Reasoning Benchmark for MLLMs with a Simple Yet Effective Baseline](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8883.pdf) · ECCV 2026
- `2026-08 M` [SPARGen: Unifying Spatial Perception and Reasoning through Native Multimodal Generation](https://arxiv.org/abs/2608.14138)
- `2026-08 M` [Advantage-Guided Gate: Reshaping Open-Ended Reasoning for Vision-Based Spatial Intelligence](https://arxiv.org/abs/2608.07987) · [GitHub](https://github.com/LingLin-ll/Advantage-Guided-Gate)
- `2026-08 B` [CrossProjection: Benchmarking Spatial Grounding across Projection and Section Views](https://arxiv.org/abs/2608.00473)
- `2026-07 M` [OrientSAM: Mitigating Camera-Centric Shortcut in Multimodal Spatial Reasoning via Orientation-Aware Spatial Alignment](https://arxiv.org/abs/2607.17657)
- `2026-07 M` [Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding](https://arxiv.org/abs/2607.15054) · [NeurIPS 2026](https://openreview.net/forum?id=iy3I2l9nX3) · [Code](https://github.com/Visual-AI/ViPS) · [Project](https://visual-ai.github.io/vips)
- `2026-07 B+M` [Reinforcing Egocentric Spatial Perception in Multimodal Large Language Models via Ego Scene Augmentation](https://arxiv.org/abs/2607.14497) · [Code](https://github.com/Chikit-WONG/spatialGraph)
- `2026-07 B` [MultiView-Bench: A Diagnostic Benchmark for World-Centric Multi-View Integration in VLMs](https://arxiv.org/abs/2607.08970) · [Data](https://huggingface.co/datasets/suijinru/MultiViewBench)
- `2026-07 M` [SpaR3D-MoE: Adaptive 3D Spatial Reasoning from Sparse Views Meets Geometry-Inductive Mixture-of-Experts](https://arxiv.org/abs/2607.06620) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9690.pdf)
- `2026-07 B+M` [R3D: Quantitative 3D Spatial Reasoning for Egocentric Wearables](https://arxiv.org/abs/2607.02921) · **R3D-Bench**
- `2026-07 B` [MindEdit-Bench: Benchmarking Object-Level Counterfactual Spatial Reasoning in VLMs from In-the-Wild Photos](https://arxiv.org/abs/2607.00491) · [Data](https://huggingface.co/datasets/ZODAOfficial/MindEdit-Bench) · [Project](https://zoda.zone/benchmarks/mindedit-bench/)
- `2026-06 B` [CVSBench: A Comprehensive Benchmark for Cross-view Spatial Reasoning and Dreaming](https://arxiv.org/abs/2606.22476) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1285.pdf) · [Data](https://huggingface.co/datasets/zlyzlyzly/CVSBench)
- `2026-06 M` [SpaCE: Rethinking Spatial Capacity and Generalization in Multi-Frame Multimodal Large Language Models](https://arxiv.org/abs/2606.23717)
- `2026-06 M` [Reason, Then Re-reason: Cross-view Revisiting Improves Spatial Reasoning](https://arxiv.org/abs/2606.11683) · [ICML 2026](https://openreview.net/forum?id=WikPLZyyrT) · [Project](https://zhenjiemao.github.io/ReRe)
- `2026-06 B+M` **ReasonMatch-Bench / DCRL** · [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhong_Eliciting_Complex_Spatial_Reasoning_in_MLLMs_through_Wide-Baseline_Matching_CVPR_2026_paper.html) · [Code](https://github.com/aim-uofa/ReasonMatch) · [Project](https://aim-uofa.github.io/reasonmatch)
- `2026-06 M` **KeyVT** · [Zero-Shot 3D Question Answering via Hierarchical View-to-Token Transportation](https://arxiv.org/abs/2606.03100) · [ICML 2026](https://openreview.net/forum?id=Tg9q3RHCdM)
- `2026-05 B+M` [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) · **TVRBench** · [Code](https://github.com/aim-uofa/TVRBench)
- `2026-05 M` [How and What to Imagine? Visual Thinking in Unified Multimodal Models for Cross-View Spatial Reasoning](https://arxiv.org/abs/2605.27310) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1404/) · [Code](https://github.com/MyLittleChange/VDrop)
- `2026-05 B` [EgoProx: Evaluating MLLMs on Egocentric 3D Proximity Reasoning Across a Cognitive Hierarchy](https://arxiv.org/abs/2605.24456) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_EgoProx_Evaluating_MLLMs_on_Egocentric_3D_Proximity_Reasoning_Across_a_CVPR_2026_paper.html)
- `2026-05 M` [Cambrian-P: Pose-Grounded Video Understanding](https://arxiv.org/abs/2605.22819) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4404.pdf)
- `2026-05 B` [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) · **CrossViewBench / CrossViewSet / CrossViewer** · [Code](https://github.com/Thinkirin/Crossview-Suite)
- `2026-05 B+M` [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) · **PanoSpace-Bench** · [NeurIPS 2026](https://openreview.net/forum?id=hgAZq94Mbr) · [Code](https://github.com/wcpcp/PanoWorld) · [Project](https://wcpcp.github.io/PanoWorld)
- `2026-05 B` [Beyond Localization: A Comprehensive Benchmark of Perspective-Conditioned Spatial Reasoning in MLLMs from Omnidirectional Images](https://arxiv.org/abs/2605.12413) · **PCSR-Bench** · [ACM MM 2026](https://doi.org/10.1145/3767308.3836277) · [Code](https://github.com/Caleb-ychen/PCSR-Benchmark)
- `2026-05 M` [Thinking with Novel Views: A Systematic Analysis of Generative-Augmented Spatial Intelligence](https://arxiv.org/abs/2605.10588)
- `2026-04 B+M` **EgoPoint-Bench** · [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.838/) · [Code](https://github.com/GUYYYUG/EgoPoint) · [Project](https://guyyyug.github.io/EgoPoint-Bench)
- `2026-04 M` [Enhancing MLLM Spatial Understanding via Active 3D Scene Exploration for Multi-Perspective Reasoning](https://arxiv.org/abs/2604.06725)
- `2026-04 B` **ViewBench** · [Token Warping Helps MLLMs Look from Nearby Viewpoints](https://arxiv.org/abs/2604.02870) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Token_Warping_Helps_MLLMs_Look_from_Nearby_Viewpoints_CVPR_2026_paper.html)
- `2026-04 B` [Are VLMs Lost Between Sky and Space? LinkS$^2$Bench for UAV-Satellite Dynamic Cross-View Spatial Intelligence](https://arxiv.org/abs/2604.02020)
- `2026-03 M` [Learning Multi-View Spatial Reasoning from Cross-View Relations](https://arxiv.org/abs/2603.27967) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_Learning_Multi-View_Spatial_Reasoning_from_Cross-View_Relations_CVPR_2026_paper.html)
- `2026-03 B` [Communicating about Space: Language-Mediated Spatial Integration Across Partial Views](https://arxiv.org/abs/2603.27183) · **COSMIC** · [Code](https://github.com/ankursikarwar/Cosmic)
- `2026-03 M` [Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding](https://arxiv.org/abs/2603.17980) · **Motion-MLLM**
- `2026-03 M` [3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models](https://arxiv.org/abs/2603.07751) · [ICML 2026](https://openreview.net/forum?id=Hm8OEDKpiO) · [Code](https://github.com/Jasaxion/3ViewSense)
- `2026-03 M` [ViewFusion: Structured Spatial Thinking Chains for Multi-View Reasoning](https://arxiv.org/abs/2603.06024) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7822.pdf)
- `2026-03 A` [Visuospatial Perspective Taking in Multimodal Language Models](https://arxiv.org/abs/2603.23510)
- `2026-02 M` [From Correspondence to Actions: Human-Like Multi-Image Spatial Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2602.08735) · [ICML 2026](https://openreview.net/forum?id=wCQEvBldlz)
- `2026-02 M` **CAMCUE** · [Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning](https://arxiv.org/abs/2602.06041)
- `2026-01 B` **VRRPI-Bench / VRRPI-Diag** · [Lost in Space? Vision-Language Models Struggle with Relative Camera Pose Estimation](https://arxiv.org/abs/2601.22228)
- `2026-01 B` [m2sv: A Scalable Benchmark for Map-to-Street-View Spatial Reasoning](https://arxiv.org/abs/2601.19099)
- `2026-01 B` [Spatial-Conditioned Reasoning in Long-Egocentric Videos](https://arxiv.org/abs/2601.18100)
- `2026-01 M` [Cognitively-Inspired Tokens Overcome Egocentric Bias in Multimodal Models](https://arxiv.org/abs/2601.16378)
- `2026-01 B` [Assessing Situational and Spatial Awareness of VLMs with Synthetically Generated Video](https://arxiv.org/abs/2601.15780)
- `2026-01 B` [CityCube: Benchmarking Cross-view Spatial Reasoning on Vision-Language Models in Urban Environments](https://arxiv.org/abs/2601.14339) · [ACL 2026](https://aclanthology.org/2026.acl-long.416/) · [Data](https://huggingface.co/datasets/BigBro23/CityCube-Bench) · [Project](https://xhtshr.github.io/CityCube-project/)
- `2025-12 B` **SpatialMosaic-Bench** · [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) · [Code](https://github.com/Kanghee-Lee/SpatialMosaic-project) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) · [Project](https://kanghee-lee.github.io/spatialmosaic/)
- `2025-12 B` **CrossPoint-Bench / CroPond** · [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) · [Code](https://github.com/WangYipu2002/CrossPoint)
- `2025-12 B` [Reasoning Path and Latent State Analysis for Multi-view Visual Spatial Reasoning: A Cognitive Science Perspective](https://arxiv.org/abs/2512.02340) · **ReMindView-Bench** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6483.pdf) · [Code](https://github.com/pittisl/ReMindView-Bench) · [Data](https://huggingface.co/datasets/Xue0823/ReMindView-Bench)
- `2025-11 B` [REM: Evaluating LLM Embodied Spatial Reasoning through Multi-Frame Trajectories](https://arxiv.org/abs/2512.00736) · [COLM 2025](https://openreview.net/pdf/f0632dcb2d7ef41f07f0cf67492a41d5a8622c95.pdf)
- `2025-11 M` [SpaceMind: Camera-Guided Modality Fusion for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2511.23075) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_SpaceMind_Camera-Guided_Modality_Fusion_for_Spatial_Reasoning_in_Vision-Language_Models_CVPR_2026_paper.html)
- `2025-11 M` [PerspAct: Enhancing LLM Situated Collaboration Skills through Perspective Taking and Active Vision](https://arxiv.org/abs/2511.08098)
- `2025-09 B` [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) · [ICLR 2026](https://openreview.net/forum?id=r7rUDgGYC4) · [Code](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/)
- `2025-09 M` [Growing Perspectives: Modelling Embodied Perspective Taking and Inner Narrative Development Using Large Language Models](https://arxiv.org/abs/2509.11868)
- `2025-09 B+M` **Ego3D-Bench** · [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) · [ICLR 2026](https://openreview.net/forum?id=fqehqG4WvL) · [Code](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench)
- `2025-08 M` [SEER-VAR: Semantic Egocentric Environment Reasoner for Vehicle Augmented Reality](https://arxiv.org/abs/2508.17255)
- `2025-08 B` [RotBench: Evaluating Multimodal Large Language Models on Identifying Image Rotation](https://arxiv.org/abs/2508.13968) · [EACL 2026](https://aclanthology.org/2026.eacl-long.259/) · [Code](https://github.com/tianyiniu/RotBench)
- `2025-08 B+M` [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) · [ACM MM 2025](https://doi.org/10.1145/3746027.3758244) · [Code](https://github.com/matthewdm0816/MVScanQA) · [Project](https://matthewdm0816.github.io/tripalign-mvscanqa)
- `2025-05 B` **Disjoint-3DQA** · [Out of Sight, Not Out of Context? Egocentric Spatial Reasoning in VLMs Across Disjoint Frames](https://arxiv.org/abs/2505.24257) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.816/)
- `2025-05 B` [MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence](https://arxiv.org/abs/2505.23764) · [ICLR 2026](https://openreview.net/forum?id=gHRoX4vXm3) · [Code](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench)
- `2025-05 B` [Seeing Isn't Orienting: A Cognitively Informed Hierarchical Benchmark for Object Orientation in MLLMs](https://arxiv.org/abs/2505.21649) · **DORI** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11372.pdf) · [Data](https://huggingface.co/datasets/appledora/DORI-Benchmark)
- `2025-05 B` [ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models](https://arxiv.org/abs/2505.21500) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/172.pdf) · [Code](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) · [Project](https://zju-real.github.io/ViewSpatial-Page)
- `2025-05 B` [MMPerspective: Do MLLMs Understand Perspective? A Comprehensive Benchmark for Perspective Perception, Reasoning, and Robustness](https://arxiv.org/abs/2505.20426) · [NeurIPS 2025](https://openreview.net/forum?id=VkuNZHv1fe) · [Project](https://yunlong10.github.io/MMPerspective)
- `2025-05 B+M` [Multi-SpatialMLLM: Multi-Frame Spatial Understanding with Multi-Modal Large Language Models](https://arxiv.org/abs/2505.17015) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xu_Multi-SpatialMLLM_Multi-Frame_Spatial_Understanding_with_Multi-Modal_Large_Language_Models_CVPR_2026_paper.html)
- `2025-05 B` **OSR-Bench** · [Are Multimodal Large Language Models Ready for Omnidirectional Spatial Reasoning?](https://arxiv.org/abs/2505.11907) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41460) · [Data](https://huggingface.co/datasets/UUUserna/OSR-Bench)
- `2025-05 A` [Beyond Recognition: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2505.03821) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40682)
- `2025-04 B` **All-Angles Bench** · [Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs](https://arxiv.org/abs/2504.15280) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i14.38188) · [Code](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) · [Project](https://danielchyeh.github.io/All-Angles-Bench)
- `2025-04 M` [Advancing Egocentric Video Question Answering with Multimodal Large Language Models](https://arxiv.org/abs/2504.04550)
- `2025-04 M` [Refining CLIP's Spatial Awareness: A Visual-Centric Perspective](https://arxiv.org/abs/2504.02328) · [ICLR 2025](https://openreview.net/forum?id=38No4B8sx6)
- `2025-03 M` [Empowering Large Language Models with 3D Situation Awareness](https://arxiv.org/abs/2503.23024) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yuan_Empowering_Large_Language_Models_with_3D_Situation_Awareness_CVPR_2025_paper.html)
- `2025-03 M` [EgoDTM: Towards 3D-Aware Egocentric Video-Language Pretraining](https://arxiv.org/abs/2503.15470) · [NeurIPS 2025](https://openreview.net/forum?id=r2GebY4MnU) · [Code](https://github.com/xuboshen/EgoDTM)
- `2024-12 B` [Do Multimodal Language Models Really Understand Direction? A Benchmark for Compass Direction Reasoning](https://arxiv.org/abs/2412.16599)
- `2024-11 B+M` **EgoOrientBench** · [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Jung_Is_Right_Right_Enhancing_Object_Orientation_Understanding_in_Multimodal_Large_CVPR_2025_paper.html) · [Code](https://github.com/jhCOR/EgoOrientBench)
- `2024-10 B+M` [SPARTUN3D: Situated Spatial Understanding of 3D World in Large Language Models](https://arxiv.org/abs/2410.03878) · [ICLR 2025](https://openreview.net/forum?id=FGMkSL8NR0)
- `2024-09 A` [Seeing Through Their Eyes: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2409.12969)
- `2024-08 M` [LLaVA-VSD: Large Language-and-Vision Assistant for Visual Spatial Description](https://arxiv.org/abs/2408.04957) · [ACM MM 2024](https://doi.org/10.1145/3664647.3688992)
- `2024-08 M` [Coarse Correspondences Boost Spatial-Temporal Reasoning in Multimodal Language Model](https://arxiv.org/abs/2408.00754) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Liu_Coarse_Correspondences_Boost_Spatial-Temporal_Reasoning_in_Multimodal_Language_Model_CVPR_2025_paper.html) · [Project](https://coarse-correspondence.github.io/)
- `2024-07 M` **ZeroVLM** · [I Know About "Up"! Enhancing Spatial Reasoning in Visual Language Models Through 3D Reconstruction](https://arxiv.org/abs/2407.14133) · [Code](https://github.com/zhouhao028/Iknow_up)

<details>
<summary>26 related papers</summary>

- `2026-12 B+M` [CORO-V: Consistent Orientations of Multiple Objects in Video](https://arxiv.org/abs/2612.04204) · **CORO-Bench / CORO-58K**
- `2026-11 M` [PAVE: Preference-Aligned Visual Egocentric Learning for the Blind and Low-Vision Users](https://arxiv.org/abs/2611.32996) · [GitHub](https://github.com/shawnliang420/PAVE)
- `2026-11 M` [They Can See It but Not Say It: Iterative Self Knowledge Re-expression in Visual Reasoning Relative Pose Identification](https://arxiv.org/abs/2611.10483) · [NeurIPS 2026](https://openreview.net/forum?id=b4HCV0e0V8) · [Code](https://github.com/astudentuser/Codes_of_SKR-ID)
- `2026-11 M` **LieVLM** · [Lie Routing Vision Language Models for View-Robust 3D Understanding](https://arxiv.org/abs/2611.02306) · [NeurIPS 2026](https://openreview.net/forum?id=sBOq6IiZpM)
- `2026-10 B` [MindView: Benchmarking Generative Multi-View Spatial Intelligence](https://arxiv.org/abs/2610.28622)
- `2026-10 M` [EgoAlign: Situated 3D Understanding without Situation Descriptions](https://arxiv.org/abs/2610.16176)
- `2026-10 B+M` **OR-Bench / RotationCue** · [Rotated, but How Far? Diagnosing and Improving Object-Rotation Reasoning in VLMs](https://arxiv.org/abs/2610.05715)
- `2026-09 B` [Decoding the Disaster: Multi-Task Geospatial Reasoning with Vision-Language Models and Crowdsourced Imagery for Disaster Mapping](https://arxiv.org/abs/2610.00302) · **GRDisaster**
- `2026-09 M` [Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models](https://arxiv.org/abs/2609.33109) · **ReferOri / OG-VLM**
- `2026-09 M` [Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding](https://arxiv.org/abs/2609.04741) · **IVSGround** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9572.pdf)
- `2026-08 M` [CoordRefer: Coordinate-Aware 3D Visual Grounding from Multiview Images](https://arxiv.org/abs/2608.05569)
- `2026-08 M` [GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding](https://arxiv.org/abs/2608.00518)
- `2026-06 M` [ReScene: Structured Indoor Scene Reconstruction from Multi-View Captures](https://arxiv.org/abs/2606.28060)
- `2026-06 B` [SCOPE: Real-Time Natural Language Camera Agent at the Edge](https://arxiv.org/abs/2606.02951) · [HRI 2026](https://doi.org/10.1145/3757279.3785641) · [Code](https://github.com/HindsboNikolaj/SCOPE)
- `2026-05 M` [EgoAdapt: A Multi-Scene Egocentric Adaptation Method for CVPR 2026 HD-EPIC VQA Challenge](https://arxiv.org/abs/2605.24500)
- `2026-05 B+M` [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) · [Code](https://github.com/hsiangwei0903/CaMo)
- `2026-04 B` **GSI-Bench** · [Exploring Spatial Intelligence from a Generative Perspective](https://arxiv.org/abs/2604.20570) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_Exploring_Spatial_Intelligence_from_a_Generative_Perspective_CVPR_2026_paper.html) · [Code](https://github.com/aim-uofa/GSI-Bench) · [Project](https://aim-uofa.github.io/GSI-Bench)
- `2026-04 M` [CT-1: Vision-Language-Camera Models Transfer Spatial Reasoning Knowledge to Camera-Controllable Video Generation](https://arxiv.org/abs/2604.09201) · [ACM MM 2026](https://doi.org/10.1145/3767308.3836002)
- `2026-03 M` [AgroOmni: A Large-Scale Multi-view Agricultural Dataset for Cross-Scale Multimodal Reasoning](https://arxiv.org/abs/2603.14342) · [NeurIPS 2026](https://openreview.net/forum?id=SGObw0CXzN) · [Code](https://github.com/Jrookie2005/AgroOmni) · [Data](https://huggingface.co/datasets/AgroOmni/AgroOmni)
- `2026-03 B` **CameraMotionVQA / CameraMotionDataset** · [Geometry-Guided Camera Motion Understanding in VideoLLMs](https://arxiv.org/abs/2603.13119)
- `2026-02 B` [EgoSound: Benchmarking Sound Understanding in Egocentric Videos](https://arxiv.org/abs/2602.14122) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhu_EgoSound_Benchmarking_Sound_Understanding_in_Egocentric_Videos_CVPR_2026_paper.html) · [Code](https://github.com/groolegend/EgoSound) · [Project](https://groolegend.github.io/EgoSound)
- `2025-10 B` [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) · [ICLR 2026](https://openreview.net/forum?id=5THcDkGGjt) · [Code](https://github.com/KangLiao929/Puffin) · [Project](https://kangliao929.github.io/projects/puffin)
- `2025-08 M` [SeqVLM: Proposal-Guided Multi-View Sequences Reasoning via VLM for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2508.20758) · [ACM MM 2025](https://doi.org/10.1145/3746027.3754985) · [Code](https://github.com/JiawLin/SeqVLM)
- `2025-07 M` [MVL-Loc: Leveraging Vision-Language Model for Generalizable Multi-Scene Camera Relocalization](https://arxiv.org/abs/2507.04509)
- `2025-06 M` [Unleashing the Multi-View Fusion Potential: Noise Correction in VLM for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2506.22817) · **MVOV3D**
- `2024-09 B` **MSQA / MSNN** · [Multi-modal Situated Reasoning in 3D Scenes](https://arxiv.org/abs/2409.02389) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/feaeec8ec2d3cb131fe18517ff14ec1f-Abstract-Datasets_and_Benchmarks_Track.html)

</details>

[↑ Topic index](#topics)

<a id="topic-maps"></a>

#### Cognitive maps and world models · 51

- `2026-12 B+M` [EgoLayout: Towards a Structured Human-Understandable Scene Representation from Egocentric Views](https://arxiv.org/abs/2612.08858) · **EgoLayout-Bench** · [Project](https://egolayout.github.io)
- `2026-11 B+M` [MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning](https://arxiv.org/abs/2611.41423) · **MURIS-Bench / MURIS-Instruct**
- `2026-11 M` [Palimpsest: Spatial Belief Improvement through Self-Evolving Agents](https://arxiv.org/abs/2611.40627)
- `2026-11 B` **ReconSpatial** · [Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models](https://arxiv.org/abs/2611.02026) · [GitHub](https://github.com/Hyperwjf/ReconSpatial) · [Project](https://hyperwjf.github.io/ReconSpatial/)
- `2026-10 B` [Representing the Unseen: Rethinking Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2610.37437) · **ImagiRep / GEARS**
- `2026-10 M` [GeoLift: Grounding Video Spatial Reasoning in Explicit 3D Maps](https://arxiv.org/abs/2610.33558)
- `2026-10 M` [GeoThinker-$F$: Endogenous Predictive World Representations for Fast Spatial Intelligence](https://arxiv.org/abs/2610.20592)
- `2026-10 M` [Spatial Reasoning in Large Vision-Language Models via Egocentric-to-Allocentric Transformation](https://aclanthology.org/2026.findings-emnlp.1782/) · EMNLP Findings 2026
- `2026-10 B` [AIVE: Active Imagined View Exploration for Visual Spatial Reasoning](https://aclanthology.org/2026.emnlp-main.967/) · EMNLP 2026
- `2026-09 M` [4MT-VLM: How Coarse Is a VLMs Cognitive Map?](https://arxiv.org/abs/2609.39238)
- `2026-09 M` [Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering](https://arxiv.org/abs/2609.38177) · [NeurIPS 2026](https://openreview.net/forum?id=masWIidGAx) · [GitHub](https://github.com/cvlab-kaist/Imagine3D-LLM) · [Project](https://cvlab-kaist.github.io/Imagine3D-LLM)
- `2026-09 M` [InsightMap: Structured Spatial Modeling for Embodied Multimodal Reasoning](https://arxiv.org/abs/2609.37187)
- `2026-09 M` [CabinSI: Omni-Cabin Spatial Reasoning through Explicit Visual Cognitive Maps](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/916.pdf) · ECCV 2026
- `2026-08 M` [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) · [Code](https://github.com/CKL9001/AlloEgo-VLM)
- `2026-06 M` [CoCoSI: Collaborative Cognitive Map Construction for Spatial Intelligence](https://arxiv.org/abs/2606.10401)
- `2026-05 B` [ArchSIBench: Benchmarking the Architectural Spatial Intelligence of Vision-Language Models](https://arxiv.org/abs/2605.20837) · [Data](https://huggingface.co/datasets/ArchSIBench/ArchSIBench)
- `2026-05 M` [LASAR: Towards Spatio-temporal Reasoning with Latent Cognitive Map](https://arxiv.org/abs/2605.16899) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tang_LASAR_Towards_Spatio-temporal_Reasoning_with_Latent_Cognitive_Map_CVPR_2026_paper.html)
- `2026-05 M` [SpaceMind++: Toward Allocentric Cognitive Maps for Spatially Grounded Video MLLMs](https://arxiv.org/abs/2605.09449)
- `2026-05 M` [R$^3$L: Reasoning 3D Layouts from Relative Spatial Relations](https://arxiv.org/abs/2605.06758) · [ICML 2026](https://openreview.net/forum?id=LxqIJW626c) · [Code](https://github.com/Neal2020GitHub/R3L)
- `2026-04 M` [SpatialImaginer: Towards Adaptive Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2604.17385) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835048)
- `2026-04 B+M` [EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs](https://arxiv.org/abs/2604.03318) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_EgoMind_Activating_Spatial_Cognition_through_Linguistic_Reasoning_in_MLLMs_CVPR_2026_paper.html) · [Code](https://github.com/Hyggge/EgoMind)
- `2026-03 M` [Cog3DMap: Multi-View Vision-Language Reasoning with 3D Cognitive Maps](https://arxiv.org/abs/2603.23023)
- `2026-03 B` [Mind over Space: Can Multimodal Large Language Models Mentally Navigate?](https://arxiv.org/abs/2603.21577) · **Video2Mental / NavMind**
- `2026-03 M` [PARSE: Part-Aware Relational Spatial Modeling](https://arxiv.org/abs/2603.07704) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Bai_PARSE_Part-Aware_Relational_Spatial_Modeling_CVPR_2026_paper.html) · [Project](https://otanaaa.github.io/PARSE-project-page)
- `2026-02 M` [SSR: Pushing the Limit of Spatial Intelligence with Structured Scene Reasoning](https://arxiv.org/abs/2603.00409)
- `2026-02 M` [Allocentric Perceiver: Disentangling Allocentric Reasoning from Egocentric Visual Priors via Frame Instantiation](https://arxiv.org/abs/2602.05789) · [NeurIPS 2026](https://openreview.net/forum?id=IchiIZiHVH)
- `2026-01 M` [Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps](https://arxiv.org/abs/2601.11442) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41205)
- `2025-12 M` [SpatialDreamer: Incentivizing Spatial Reasoning via Active Mental Imagery](https://arxiv.org/abs/2512.07733) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41207)
- `2025-12 M` [Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling](https://arxiv.org/abs/2512.01821) · **RePE / GeoGen**
- `2025-11 M` [Video2Layout: Recall and Reconstruct Metric-Grounded Cognitive Map for Spatial Reasoning](https://arxiv.org/abs/2511.16160)
- `2025-11 B` [Imagine in Space: Exploring the Frontier of Spatial Intelligence and Reasoning Efficiency in Vision Language Models](https://arxiv.org/abs/2511.13782) · **SpatiaLite**
- `2025-10 M` [ZING-3D: Zero-shot Incremental 3D Scene Graphs via Vision-Language Models](https://arxiv.org/abs/2510.21069)
- `2025-10 M` [Think with 3D: Geometric Imagination Grounded Spatial Reasoning from Limited Views](https://arxiv.org/abs/2510.18632) · **3DThinker** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Think_with_3D_Geometric_Imagination_Grounded_Spatial_Reasoning_from_Limited_CVPR_2026_paper.html) · [Code](https://github.com/zhangquanchen/3DThinker)
- `2025-09 B` [Blueprint-Bench: Comparing spatial intelligence of LLMs, agents and image models](https://arxiv.org/abs/2509.25229)
- `2025-09 B+M` **CFpano** · [Omnidirectional Spatial Modeling from Correlated Panoramas](https://arxiv.org/abs/2509.02164)
- `2025-06 B+M` [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) · [ICLR 2026](https://openreview.net/forum?id=0FhrtdKLtD) · [Code](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/)
- `2025-06 M` [CLiViS: Unleashing Cognitive Map through Linguistic-Visual Synergy for Embodied Visual Reasoning](https://arxiv.org/abs/2506.17629) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_CLiViS_Unleashing_Cognitive_Map_through_Linguistic-Visual_Synergy_for_Embodied_Visual_CVPR_2026_paper.html) · [Code](https://github.com/Teacher-Tom/CLiViS)
- `2025-05 M` **ViCA2** · [Towards Visuospatial Cognition via Hierarchical Fusion of Visual Experts](https://arxiv.org/abs/2505.12363)
- `2025-04 M` [Perspective-Aware Reasoning in Vision-Language Models via Mental Imagery Simulation](https://arxiv.org/abs/2504.17207) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/449)
- `2025-01 M` [Imagine while Reasoning in Space: Multimodal Visualization-of-Thought](https://arxiv.org/abs/2501.07542) · **MVoT** · [ICML 2025](https://openreview.net/forum?id=6vk6Xg24ZC)
- `2024-12 B` **VSI-Bench** · [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_Thinking_in_Space_How_Multimodal_Large_Language_Models_See_Remember_CVPR_2025_paper.html) · [Code](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io)
- `2024-12 M` [LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models](https://arxiv.org/abs/2412.02193) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.html)
- `2024-11 M` [3D Scene Graph Guided Vision-Language Pre-training](https://arxiv.org/abs/2411.18666)

<details>
<summary>8 related papers</summary>

- `2026-07 M` [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) · [NeurIPS 2026](https://openreview.net/forum?id=Xcm4VFn0nR) · [Code](https://github.com/OceansDepp/CAIRN) · [Project](https://oceansdepp.github.io/cairn_web)
- `2026-06 M` [Think While You Map: Asynchronous Vision-Language Agents for Incremental 3D Scene Graphs](https://arxiv.org/abs/2606.31471) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9724.pdf) · [Code](https://github.com/denizbickici/ThinkGraphs) · [Project](https://denizbickici.github.io/thinkgraphs)
- `2026-06 M` [Graph it first! Enabling Reasoning on Long-form Egocentric Videos through Scene Graphs](https://arxiv.org/abs/2606.25842)
- `2025-09 M` [LayoutAgent: A Vision-Language Agent Guided Compositional Diffusion for Spatial Layout Planning](https://arxiv.org/abs/2509.22720)
- `2025-08 M` [VLEM: Real-Time 3D Vision-Language Embedding Mapping](https://arxiv.org/abs/2508.06291)
- `2025-06 M` [FreeQ-Graph: Free-form Querying with Semantic Consistent Scene Graph for 3D Scene Understanding](https://arxiv.org/abs/2506.13629)
- `2025-03 M` [Open-Vocabulary Functional 3D Scene Graphs for Real-World Indoor Spaces](https://arxiv.org/abs/2503.19199) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_Open-Vocabulary_Functional_3D_Scene_Graphs_for_Real-World_Indoor_Spaces_CVPR_2025_paper.html)
- `2024-12 M` [LLaVA-SpaceSGG: Visual Instruct Tuning for Open-vocabulary Scene Graph Generation with Enhanced Spatial Relations](https://arxiv.org/abs/2412.06322) · [WACV 2025](https://openaccess.thecvf.com/content/WACV2025/papers/Xu_LLaVA-SpaceSGG_Visual_Instruct_Tuning_for_Open-Vocabulary_Scene_Graph_Generation_with_WACV_2025_paper.pdf) · [Code](https://github.com/Endlinc/LLaVA-SpaceSGG)

</details>

[↑ Topic index](#topics)

<a id="topic-diagrams"></a>

#### Diagrams, maps and puzzles · 59

- `2026-12 B+M` [MapVLM: Hierarchical Map Understanding from Spatial Perception to Route-Level Reasoning](https://arxiv.org/abs/2612.10468) · **MapCogBench**
- `2026-11 M` [TuringSpace: Grounding Spatial Intelligence in Action with Interactive CAPTCHAs](https://arxiv.org/abs/2611.25387)
- `2026-11 B` [AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay](https://arxiv.org/abs/2611.08755) · [NeurIPS 2026](https://openreview.net/forum?id=DxBsMki9Zo)
- `2026-10 B` [Mind the Spatial Gap: A Benchmark for Geospatial Reasoning and Constrained Spatial Editing](https://arxiv.org/abs/2610.12881) · **GeoSpatialBench**
- `2026-09 B` [PuzzleMate: Benchmarking MLLMs for Egocentric Puzzle Assistance](https://arxiv.org/abs/2609.14473)
- `2026-08 B` [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2620/) · [Code](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/)
- `2026-08 B` [PolyComp: A Polycube-based Benchmark for Compositional 3D Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2608.14741)
- `2026-06 B` [PlanBench-V: A Spatial Planning Map Benchmark for Vision-Language Models](https://arxiv.org/abs/2606.05744)
- `2026-04 M` [GIST: Multimodal Knowledge Extraction and Spatial Grounding via Intelligent Semantic Topology](https://arxiv.org/abs/2604.15495)
- `2026-04 B` [Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym](https://arxiv.org/abs/2604.09338) · [Code](https://github.com/lkaesberg/Spatial-Gym)
- `2026-03 B` [From Pixels to BFS: High Maze Accuracy Does Not Imply Visual Planning](https://arxiv.org/abs/2603.26839) · **MazeBench** · [Code](https://github.com/alrod97/LLMs_mazes)
- `2026-03 M` [It's Time to Get It Right: Improving Analog Clock Reading and Clock-Hand Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2603.08011) · **TickTockVQA / Swap-DPO** · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41436)
- `2026-02 B` [EarthSpatialBench: Benchmarking Spatial Reasoning Capabilities of Multimodal LLMs on Earth Imagery](https://arxiv.org/abs/2602.15918)
- `2026-02 B` **MathSpatial** · [Do MLLMs Really Understand Space? A Mathematical Reasoning Evaluation](https://arxiv.org/abs/2602.11635) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1292/) · [GitHub](https://github.com/shuolucs/MathSpatial) · [Project](https://shuolucs.github.io/MathSpatial)
- `2026-01 B` [TangramPuzzle: Evaluating Multimodal Large Language Models with Compositional Spatial Reasoning](https://arxiv.org/abs/2601.16520)
- `2025-12 B` [Cube Bench: A Benchmark for Spatial Visual Reasoning in MLLMs](https://arxiv.org/abs/2512.20595) · **Rubik Cube** · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1259/) · [Code](https://github.com/dana-23/cube-bench)
- `2025-12 B` [GamiBench: Evaluating Spatial Reasoning and 2D-to-3D Planning Capabilities of MLLMs with Origami Folding Tasks](https://arxiv.org/abs/2512.22207) · [Code](https://github.com/stvngo/GamiBench)
- `2025-12 M` [CVP: Central-Peripheral Vision-Inspired Multimodal Model for Spatial Reasoning](https://arxiv.org/abs/2512.08135) · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/601)
- `2025-11 B` [ORIGAMISPACE: Benchmarking Multimodal LLMs in Multi-Step Spatial Reasoning with Mathematical Constraints](https://arxiv.org/abs/2511.18450) · [NeurIPS 2025](https://openreview.net/forum?id=y7ahj9RoXQ)
- `2025-11 B` [Reasoning via Video: The First Evaluation of Video Models' Reasoning Abilities through Maze-Solving Tasks](https://arxiv.org/abs/2511.15065) · **VR-Bench**
- `2025-10 B` [DynaSolidGeo: A Dynamic Benchmark for Genuine Spatial Mathematical Reasoning of VLMs in Solid Geometry](https://arxiv.org/abs/2510.22340) · [Code](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) · [Project](https://zgca-ai4edu.github.io/DynaSolidGeo)
- `2025-10 B` [CapGeo-Bench: Decoupling Visual Perception from Reasoning and Evaluating Geometric Understanding](https://arxiv.org/abs/2510.09302) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1062/) · [Code](https://github.com/YuYingLi0/CapGeo)
- `2025-09 M` [Visual serial processing deficits explain divergences in human and VLM reasoning](https://arxiv.org/abs/2509.25142)
- `2025-09 M` [Learning GUI Grounding with Spatial Reasoning from Visual Feedback](https://arxiv.org/abs/2509.21552) · [ICML 2026](https://openreview.net/forum?id=dqmt0Yd4rc)
- `2025-09 M` [Large Vision Models Can Solve Mental Rotation Problems](https://arxiv.org/abs/2509.15271) · ICASSP 2026†
- `2025-08 B` [11Plus-Bench: Demystifying Multimodal LLM Spatial Reasoning with Cognitive-Inspired Analysis](https://arxiv.org/abs/2508.20068)
- `2025-08 B` [MaRVL-QA: A Benchmark for Mathematical Reasoning over Visual Landscapes](https://arxiv.org/abs/2508.17180)
- `2025-05 B` [SOLIDGEO: Measuring Multimodal Spatial Math Reasoning in Solid Geometry](https://arxiv.org/abs/2505.21177) · [NeurIPS 2025](https://openreview.net/forum?id=nQq4bMcP7L)
- `2025-05 B` [Jigsaw-Puzzles: From Seeing to Understanding to Reasoning in Vision-Language Models](https://arxiv.org/abs/2505.20728) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1320/) · [Data](https://huggingface.co/datasets/zesen01/Jigsaw-Puzzles)
- `2025-05 M` [ReGUIDE: Data Efficient GUI Grounding via Spatial Reasoning and Search](https://arxiv.org/abs/2505.15259)
- `2025-04 M` [Compositional-ARC: Assessing Systematic Generalization in Abstract Spatial Reasoning](https://arxiv.org/abs/2504.01445) · [ICLR 2026](https://openreview.net/forum?id=h497VpgFKd)
- `2025-03 B` [LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?](https://arxiv.org/abs/2503.19990) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11707.pdf)
- `2025-03 B` **MapBench** · [Can Large Vision Language Models Read Maps Like a Human?](https://arxiv.org/abs/2503.14607) · [Code](https://github.com/taco-group/MapBench)
- `2025-02 B` [iVISPAR -- An Interactive Visual-Spatial Reasoning Benchmark for VLMs](https://arxiv.org/abs/2502.03214) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1359/) · [Code](https://github.com/SharkyBamboozle/iVISPAR)
- `2024-12 B` [MapEval: A Map-Based Evaluation of Geo-Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2501.00316) · [ICML 2025](https://openreview.net/forum?id=hS2Ed5XYRq) · [Project](https://mapeval.github.io)
- `2024-08 B` [MAPWise: Evaluating Vision-Language Models for Advanced Map Queries](https://arxiv.org/abs/2409.00255) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.473/) · [Data · GitHub](https://github.com/map-wise/mapwise-dataset) · [Project](https://map-wise.github.io/)
- `2024-07 B` [GRASP: A Grid-Based Benchmark for Evaluating Commonsense Spatial Reasoning](https://arxiv.org/abs/2407.01892)
- `2024-07 B` [VSP: Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs](https://arxiv.org/abs/2407.01863) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/42) · [Code](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning)

<details>
<summary>21 related papers</summary>

- `2026-11 B+M` [GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351) · [Code](https://github.com/AllSpark-Research/GameAtlas) · [Project](https://allspark-research.github.io/GameAtlas)
- `2026-10 B` [Game2Real-Bench: Do Toy Games Reveal and Transfer to Real-World Visual Reasoning?](https://arxiv.org/abs/2610.18834) · [Code](https://github.com/QingAnLiu/Game2Real-Bench)
- `2026-10 M` **GeoVec-VLM** · [Geospatial Vector Geometry as a Native Spatial Modality for Vision-Language Models](https://arxiv.org/abs/2610.16769) · [GitHub](https://github.com/TXFR/GeoVector-VLM)
- `2026-10 M` [A Decade of PhotoMappers: A Longitudinal Study of Crowdsourced Disaster Photos Geolocalization with Vision-Language Models and Geospatial Reasoning](https://arxiv.org/abs/2610.15403) · [Code](https://github.com/bobleegogogo/PhotoMappers-VLM)
- `2026-08 B` [OmniRouting: A Semantic-Coupled Multimodal Benchmark for Constraint-Aware Spatial Reasoning in PCB Routing](https://arxiv.org/abs/2608.04434)
- `2026-06 B` [MapReason-OSM: Can Vision-Language Models Make Graph-Verifiable Mobility Decisions from Street Maps ?](https://arxiv.org/abs/2606.22597) · [Code](https://github.com/Vi-Sri/mapreason-osm)
- `2026-02 B` [MapVerse: A Benchmark for Geospatial Question Answering on Diverse Real-World Maps](https://arxiv.org/abs/2602.10518) · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/607)
- `2026-01 M` [MMP-A\*: Multimodal Perception Enhanced Incremental Heuristic Search on Path Planning](https://arxiv.org/abs/2601.01910)
- `2025-12 B+M` [START: Spatial and Textual Learning for Chart Understanding](https://arxiv.org/abs/2512.07186) · **CS-Bench** · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/872)
- `2025-12 B` [CartoMapQA: A Fundamental Benchmark Dataset Evaluating Vision-Language Models on Cartographic Map Understanding](https://arxiv.org/abs/2512.03558) · SIGSPATIAL 2025† · [Code](https://github.com/ungquanghuy-kddi/CartoMapQA)
- `2025-06 M` [Play to Generalize: Learning to Reason Through Game Play](https://arxiv.org/abs/2506.08011) · [ICLR 2026](https://openreview.net/forum?id=u1tsgXPh2o) · [Project](https://yunfeixie233.github.io/ViGaL)
- `2025-05 B` [MineAnyBuild: Benchmarking Spatial Planning for Open-world AI Agents](https://arxiv.org/abs/2505.20148) · [NeurIPS 2025](https://openreview.net/forum?id=UlwaJPzLs2)
- `2025-05 M` [Visual Planning: Let's Think Only with Images](https://arxiv.org/abs/2505.11409) · [ICLR 2026](https://openreview.net/forum?id=wsnse46kRO)
- `2025-04 B` [VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2504.15279) · [ICLR 2026](https://openreview.net/forum?id=mXuzDDVXxi) · [Code](https://github.com/VisuLogic-Benchmark/VisuLogic-Eval) · [Project](https://visulogic-benchmark.github.io/VisuLogic)
- `2025-04 M` [Intelligence of Things: A Spatial Context-Aware Control System for Smart Devices](https://arxiv.org/abs/2504.13942)
- `2025-03 B` [Math Blind: Failures in Diagram Understanding Undermine Reasoning in MLLMs](https://arxiv.org/abs/2503.20745) · [ICLR 2026](https://openreview.net/forum?id=RtvmTxdQV9)
- `2025-03 B` **RSMMVP** · [A Vision Centric Remote Sensing Benchmark](https://arxiv.org/abs/2503.15816)
- `2024-11 B` [GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks](https://arxiv.org/abs/2411.19325) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/733) · [Code](https://github.com/The-AI-Alliance/GEO-Bench-VLM)
- `2024-09 M` [Diagram Formalization Enhanced Multi-Modal Geometry Problem Solver](https://arxiv.org/abs/2409.04214)
- `2024-08 B` [Tangram: Benchmark for Evaluating Geometric Element Recognition in Large Multimodal Models](https://arxiv.org/abs/2408.13854)
- `2024-06 B` [FlowVQA: Mapping Multimodal Logic in Visual Question Answering with Flowcharts](https://arxiv.org/abs/2406.19237) · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.78/)

</details>

[↑ Topic index](#topics)

### Video and embodied tasks

<a id="topic-video"></a>

#### Motion and temporal reasoning · 77

- `2026-12 B` **CameraShortcut** · [Turn or Move? Vision-Language Models Cannot Tell When the Camera Does Both](https://arxiv.org/abs/2612.29751)
- `2026-12 M` [Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding](https://arxiv.org/abs/2612.17323) · [Project](https://insait-institute.github.io/EvidenceThinker)
- `2026-12 M` [T4D: Comprehending the Dynamic World with MLLMs](https://arxiv.org/abs/2612.07012)
- `2026-12 B` **HiSpace** · [Humans in Space: Benchmarking Dynamic Human-Grounded Spatial Reasoning](https://arxiv.org/abs/2612.00948) · [Project](https://hispace-bench.github.io/)
- `2026-11 B` [QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence](https://arxiv.org/abs/2611.33991)
- `2026-11 B` [SofaSpace: A Benchmark for Executable Visual Spatial Reasoning in Continuous Motion and Environment Construction](https://arxiv.org/abs/2611.32285)
- `2026-11 B+M` [Pros4D: Modeling Evolving 4D Worlds in Latent Space for Dynamic Spatial Reasoning](https://arxiv.org/abs/2611.19803) · **Pros4D-Bench**
- `2026-11 M` [BEV3SR: Evidence-Aware 3D Spatial Reasoning from Video](https://arxiv.org/abs/2611.09816)
- `2026-11 B+M` [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) · [Code](https://github.com/liuyifan22/FlowBench)
- `2026-11 B+M` [Trace4D: Grounded Spatiotemporal Reasoning via 4D State Sequences](https://arxiv.org/abs/2611.02759) · **Trace4D-Bench / Trace4D-Train** · [Project](https://cvlab-kaist.github.io/Trace4D)
- `2026-10 M` [GenDSR: Transferring Representations from Video Generation Models for Dynamic Spatial Reasoning](https://arxiv.org/abs/2610.41314)
- `2026-10 M` [DynThinker: Unifying Static 3D and Dynamic 4D Spatial Reasoning](https://arxiv.org/abs/2610.20598)
- `2026-10 B` [SpaceCast-Bench: Evaluating Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12402) · [Code](https://github.com/ZJU-REAL/SpaceCast-Bench)
- `2026-10 B` **SpatialMind-2K** · [From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.04139) · [GitHub](https://github.com/Brack-Wang/spatialmind) · [Project](https://brack-wang.github.io/spatialmind/)
- `2026-10 M` **CROSS** · [From Reasoning Failures to Composable Video Spatial Intelligence](https://arxiv.org/abs/2610.01999)
- `2026-10 B+M` [From Perception to Simulation: Unveiling and Empowering Mental Spatial Dynamics in MLLMs](https://arxiv.org/abs/2611.22541) · **MentalGrid / SpatialWalker** · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1497/)
- `2026-09 B` [Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos](https://arxiv.org/abs/2609.34630) · **Beyond3D** · [Project](https://beyond3d-bench.github.io/website)
- `2026-09 M` [EgoTSR++: Egocentric Spatiotemporal Reasoning for Task Progress Understanding](https://arxiv.org/abs/2609.31751)
- `2026-09 M` [Spatial-Interactor: Learning Spatial Reasoning through Interaction with the Observable Physical World](https://arxiv.org/abs/2609.23038)
- `2026-09 B+M` [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) · [Code](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl)
- `2026-09 M` [VoxAnchor: Explicit Voxel-Semantic Grounding for Spatial Understanding in Videos](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7697.pdf) · ECCV 2026
- `2026-08 B+M` [StateTrace: An Object-Centric Framework for Hidden-State Spatiotemporal Reasoning in Long Videos](https://arxiv.org/abs/2608.18532) · **HSR-Bench** · [ACM MM 2026](https://doi.org/10.1145/3767308.3835004)
- `2026-08 B` [GST-Bench: Can VLMs Develop Global Spatial Awareness from Video?](https://arxiv.org/abs/2608.05747)
- `2026-07 M` [ConsiSpace: Learning Geometric Consistency Matters for Video Spatial Reasoning](https://arxiv.org/abs/2607.17599) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6027.pdf)
- `2026-07 M` [DynTrace: Tracking Dynamic Object Evidence for 4D Spatio-Temporal Reasoning in MLLMs](https://arxiv.org/abs/2607.12503) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835179)
- `2026-07 M` [SpaceEra++: A Unified Framework Towards 3D Spatial Reasoning in Video](https://arxiv.org/abs/2607.01784)
- `2026-06 B` **4DP-QA-Bench** · [4DP-QA: Scalable QA for 4D Perception in Vision Language Models](https://arxiv.org/abs/2606.11568) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cho_4DP-QA_Scalable_QA_for_4D_Perception_in_Vision_Language_Models_CVPR_2026_paper.html) · [Project](https://research.nvidia.com/labs/lpr/4dpqa/)
- `2026-06 M` **GeoVR** · [Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models](https://arxiv.org/abs/2606.05833)
- `2026-05 M` [STORM: Internalized Modeling for Spatial-Temporal Reasoning in Video-Language Models](https://arxiv.org/abs/2605.26014)
- `2026-05 B` [VGenST-Bench: A Benchmark for Spatio-Temporal Reasoning via Active Video Synthesis](https://arxiv.org/abs/2605.22570) · [Code](https://github.com/zinosii/VGenST-Bench) · [Project](https://zinosii.github.io/VGenST-Bench)
- `2026-05 B` [ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop](https://arxiv.org/abs/2605.18746)
- `2026-05 B+M` [ViSRA: A Video-based Spatial Reasoning Agent for Multi-modal Large Language Models](https://arxiv.org/abs/2605.10106)
- `2026-05 M` [4DThinker: Thinking with 4D Imagery for Dynamic Spatial Understanding](https://arxiv.org/abs/2605.05997) · [Code](https://github.com/zhangquanchen/4DThinker)
- `2026-04 M` [From Perception to Planning: Evolving Ego-Centric Task-Oriented Spatiotemporal Reasoning via Curriculum Learning](https://arxiv.org/abs/2604.10517) · **EgoTSR** · [ICML 2026](https://openreview.net/forum?id=QHKJhiz88q)
- `2026-04 B` [PinpointQA: A Benchmark for Small Object-Centric Spatial Understanding in Indoor Videos](https://arxiv.org/abs/2604.08991) · [Code](https://github.com/rainchowz/PinpointQA) · [Project](https://rainchowz.github.io/PinpointQA)
- `2026-03 B` [Reasoning over Video: Evaluating How MLLMs Extract, Integrate, and Reconstruct Spatiotemporal Evidence](https://arxiv.org/abs/2603.13091) · **VAEX-BENCH** · [Project](https://disl-lab.github.io/VAEX-Bench)
- `2026-03 B` [Stepping VLMs onto the Court: Benchmarking Spatial Intelligence in Sports](https://arxiv.org/abs/2603.09896) · **CourtSI-Bench**
- `2026-03 B` [Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence](https://arxiv.org/abs/2603.07660) · [ICML 2026](https://openreview.net/forum?id=UGAP2F6FfV) · [Code](https://github.com/Visionary-Laboratory/Holi-Spatial) · [Project](https://visionary-laboratory.github.io/holi-spatial)
- `2026-03 M` [Thinking with Spatial Code for Physical-World Video Reasoning](https://arxiv.org/abs/2603.05591) · [Code](https://github.com/Beckschen/spatialcode)
- `2026-03 B` **SCP-Bench** · [SCP: Spatial Causal Prediction in Video](https://arxiv.org/abs/2603.03944) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41206) · [Data](https://huggingface.co/datasets/GuangsTrip/SCP-Bench) · [Project](https://guangstrip.github.io/SCP-Bench/)
- `2026-02 M` [Spa3R: Predictive Spatial Field Modeling for 3D Visual Reasoning](https://arxiv.org/abs/2602.21186)
- `2026-02 M` [TraceVision: Trajectory-Aware Vision-Language Model for Human-Like Spatial Understanding](https://arxiv.org/abs/2602.19768) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835840)
- `2026-01 B` [Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs](https://arxiv.org/abs/2601.09430)
- `2025-12 B` [Spatial4D-Bench: A Versatile 4D Spatial Intelligence Benchmark](https://arxiv.org/abs/2601.00092)
- `2025-12 M` [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557) · **DSR-Bench / DSR-Train** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_Learning_to_Reason_in_4D_Dynamic_Spatial_Understanding_for_Vision_CVPR_2026_paper.html)
- `2025-12 M` [FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos](https://arxiv.org/abs/2512.10927) · [Code](https://github.com/Wolfv0/FoundationMotion)
- `2025-12 B` [MMSI-Video-Bench: A Holistic Benchmark for Video-Based Spatial Intelligence](https://arxiv.org/abs/2512.10863) · [Code](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench)
- `2025-11 B+M` [R-AVST: Empowering Video-LLMs with Fine-Grained Spatio-Temporal Reasoning in Complex Audio-Visual Scenarios](https://arxiv.org/abs/2511.16901) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i9.37704) · [Code](https://github.com/zhlllau/R-AVST)
- `2025-11 M` [Video Spatial Reasoning with Object-Centric 3D Rollout](https://arxiv.org/abs/2511.13190) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i11.37899)
- `2025-11 M` [SA-CLIP: Language Guided Image Spatial and Action Feature Learning](https://aclanthology.org/2025.findings-emnlp.1134/) · EMNLP Findings 2025
- `2025-10 B` [STAR-Bench: Probing Deep Spatio-Temporal Reasoning as Audio 4D Intelligence](https://arxiv.org/abs/2510.24693) · [ICLR 2026](https://openreview.net/forum?id=Ts6j3GoZDE) · [Code](https://github.com/InternLM/StarBench) · [Project](https://internlm.github.io/StarBench)
- `2025-10 B` [DSI-Bench: A Benchmark for Dynamic Spatial Intelligence](https://arxiv.org/abs/2510.18873)
- `2025-08 M` [Beyond Pixels: Introducing Geometric-Semantic World Priors for Video-based Embodied Models via Spatio-temporal Alignment](https://arxiv.org/abs/2509.00210) · **VEME**
- `2025-08 B` [VLM4D: Towards Spatiotemporal Awareness in Vision Language Models](https://arxiv.org/abs/2508.02095) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1307)
- `2025-06 B+M` [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) · **SAVVY-Bench** · [NeurIPS 2025](https://neurips.cc/virtual/2025/oral/130272) · [Code](https://github.com/shlizee/savvy) · [Project](https://zijuncui02.github.io/SAVVY)
- `2025-05 M` [Learning from Videos for 3D World: Enhancing MLLMs with 3D Vision Geometry Priors](https://arxiv.org/abs/2505.24625) · [NeurIPS 2025](https://openreview.net/forum?id=oUYmk8WaG0)
- `2025-05 B` [Breaking Down Video LLM Benchmarks: Knowledge, Spatial Perception, or True Temporal Understanding?](https://arxiv.org/abs/2505.14321) · **VBenchComp**
- `2025-03 B` [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/350) · [Code](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench)
- `2025-03 B+M` [ST-VLM: Kinematic Instruction Tuning for Spatio-Temporal Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19355) · **STKit-Bench**
- `2025-03 B` [V-STaR: Benchmarking Video-LLMs on Video Spatio-Temporal Reasoning](https://arxiv.org/abs/2503.11495) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41403)
- `2025-01 M` [GPT4Scene: Understand 3D Scenes from Videos with Vision-Language Models](https://arxiv.org/abs/2501.01428) · [ICLR 2026](https://openreview.net/forum?id=0fib2BYc0L)
- `2024-12 B+M` **SAT Real** · [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) · [COLM 2025](https://openreview.net/pdf?id=DW8U8ZWa1U) · [Code](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/)
- `2024-09 M` [VideoINSTA: Zero-shot Long Video Understanding via Informative Spatial-Temporal Reasoning with LLMs](https://arxiv.org/abs/2409.20365) · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.384/) · [Code](https://github.com/mayhugotong/VideoINSTA)

<details>
<summary>14 related papers</summary>

- `2026-12 B+M` [Multi-Object Vector Sketch Animation via Occlusion Resolution and Motion Planning Choreography](https://arxiv.org/abs/2612.05301)
- `2026-10 M` [Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video](https://arxiv.org/abs/2610.37619)
- `2026-10 B` [Perception Test 2026: Challenge Summary and Extension to City-scale Audio-Visual Reasoning](https://arxiv.org/abs/2610.12081)
- `2026-09 M` [OPERA: A Unified Omnimodal Progressive Spatio-Temporal Reasoning Agent for Referring Video Segmentation](https://arxiv.org/abs/2609.33338)
- `2026-08 B+M` [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1518/) · [Code](https://github.com/ASU-Suo-Lab/Inter-3D-VQA)
- `2026-05 B` [CaST-Bench: Benchmarking Causal Chain-Grounded Spatio-Temporal Reasoning for Video Question Answering](https://arxiv.org/abs/2605.23216) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_CaST-Bench_Benchmarking_Causal_Chain-Grounded_Spatio-Temporal_Reasoning_for_Video_Question_Answering_CVPR_2026_paper.html) · [Project](https://woven-by-toyota.github.io/CaST-Bench)
- `2026-03 M` [GridVAD: Open-Set Video Anomaly Detection via Spatial Reasoning over Stratified Frame Grids](https://arxiv.org/abs/2603.25467)
- `2026-01 B+M` [Structure Over Scale: Learning Visual Reasoning from Pedagogical Video](https://arxiv.org/abs/2601.23251) · **SoSVQA** · [NeurIPS 2026](https://openreview.net/forum?id=Ke7sRt4MQA)
- `2026-01 M` [Video Evidence to Reasoning Efficient Video Understanding via Explicit Evidence Grounding](https://arxiv.org/abs/2601.07761) · ICME 2026†
- `2025-10 M` [Where, Not What: Compelling Video LLMs to Learn Geometric Causality for 3D-Grounding](https://arxiv.org/abs/2510.17034)
- `2025-09 B` [Can you SPLICE it together? A Human Curated Benchmark for Probing Visual Reasoning in VLMs](https://arxiv.org/abs/2509.24640) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.604/)
- `2025-09 M` [Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy](https://arxiv.org/abs/2509.24385) · [ICLR 2026](https://openreview.net/forum?id=l1cLdEjESj)
- `2025-09 M` [SpatialVID: A Large-Scale Video Dataset with Spatial Annotations](https://arxiv.org/abs/2509.09676) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SpatialVID_A_Large-Scale_Video_Dataset_with_Spatial_Annotations_CVPR_2026_paper.html) · [Project](https://nju-3dv.github.io/projects/SpatialVID)
- `2025-01 M` [3D-MoE: Towards Spatial Intelligence with Mixture-of-Experts for 3D Reasoning and Action Generation](https://arxiv.org/abs/2501.16698) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1301/) · [GitHub](https://github.com/yueen-ma/3D-MoE)

</details>

[↑ Topic index](#topics)

<a id="topic-memory"></a>

#### Streaming and spatial memory · 81

- `2026-12 M` **Uspace** · [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) · [Code](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace)
- `2026-12 M` [LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning](https://arxiv.org/abs/2612.30223) · [Project](https://lsm-vlm.github.io/demo)
- `2026-12 M` [StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory](https://arxiv.org/abs/2612.26331)
- `2026-12 M` [LiveSpace: Online Spatial Memory and Real-Time Reasoning for Streaming Spatial Intelligence](https://arxiv.org/abs/2612.18693) · [GitHub](https://github.com/YoungbeomYoo/LiveSpace) · [Project](https://youngbeomyoo.github.io/LiveSpace)
- `2026-12 B+M` [Follow the BEEP: Belief over Entities for Embodied Spatial Perception](https://arxiv.org/abs/2612.14252) · **BEEP-Bench**
- `2026-12 M` [ESM-VLA: Event-Linked Spatial Memory for Hierarchical Robot Manipulation in Simulation](https://arxiv.org/abs/2612.08651)
- `2026-12 M` [SpatialMem: Object-Level 3D Memory Boosts Spatial Understanding from Monocular Videos](https://arxiv.org/abs/2612.07511)
- `2026-11 M` [AuditMap: Self-Auditing Spatial Video Agents with Persistent Map](https://arxiv.org/abs/2612.00260) · [Code](https://github.com/weixingW/AuditMap)
- `2026-11 M` [GeoRecall: Streaming Spatial Reasoning through Cross-Level Geometry and Historical Evidence Re-reading](https://arxiv.org/abs/2611.40597)
- `2026-11 M` [RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation](https://arxiv.org/abs/2611.35950) · [GitHub](https://github.com/YilinJ10/RevolveVLN) · [Project](https://yilinj10.github.io/RevolveVLN)
- `2026-11 B+M` [SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory](https://arxiv.org/abs/2611.25925) · **MetricBench**
- `2026-11 B` **ProSpace-Bench** · [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) · [Code](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench)
- `2026-11 B` [EgoWitness: Benchmarking Instance-Level Spatial Memory and Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2611.25849) · **EgoClue** · [GitHub](https://github.com/egowitness/EgoWitness)
- `2026-11 B` [Lost in the Hallway: Benchmarking Persistent Spatial Memory Across Revisits](https://arxiv.org/abs/2611.21485) · **ReSpaceBench / RS-30K**
- `2026-10 M` [ChronoReplay: One Answer Interface Is Not Enough for Streaming Spatial Intelligence](https://arxiv.org/abs/2610.34283)
- `2026-10 M` [SpatialBrain: Spatial Intelligence Growing from Experience](https://arxiv.org/abs/2610.29317)
- `2026-10 B` [MemAct: Recalling the Past and Acquiring the Future for Streaming Spatial Understanding](https://arxiv.org/abs/2610.17640) · **MemAct-Bench / MemAct-Data**
- `2026-10 B` [SpaTime: Streaming Vision-Language Models for Spatio-temporal Reasoning](https://arxiv.org/abs/2610.08713) · **StreamVSTI-Bench / StreamVSI-Bench**
- `2026-10 B` **Ego-SpaCR / SpaC-MEM** · [Have I Scene This Before? Spatially Grounded Conversational Memory for Complex Queries in Egocentric Assistants](https://arxiv.org/abs/2610.05526)
- `2026-09 M` [OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation](https://arxiv.org/abs/2609.28798) · [Project](https://occ4m-sup.github.io/occ4m-supplementary)
- `2026-09 M` [Assisted Spatial Cognition Through Vision-Language Models](https://arxiv.org/abs/2609.12747)
- `2026-09 B+M` [StreamSpatial: A Benchmark and Framework for Streaming 3D Visual-Spatial Reasoning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4616.pdf) · ECCV 2026
- `2026-08 B` [EgoMonth: A Month-Level Egocentric Video Benchmark for Long-Term Spatiotemporal Memory](https://arxiv.org/abs/2608.13113)
- `2026-08 M` [Spatial Memory Agent: Experience-Grounded Procedural Memory for Spatial Intelligence](https://arxiv.org/abs/2608.12743)
- `2026-07 B` **VSI-Super-Wild** · [Towards Spatial Supersensing in the Wild](https://arxiv.org/abs/2607.13681) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3259.pdf)
- `2026-06 M` [FARM: Find Anything using Relational Spatial Memory](https://arxiv.org/abs/2606.15476)
- `2026-06 B+M` [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) · **UCS-Bench / DirectMe** · [ICML 2026](https://openreview.net/forum?id=UfVYPA9VnD) · [Code](https://github.com/cocowy1/UCS-Bench)
- `2026-06 M` [SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning](https://arxiv.org/abs/2606.08992)
- `2026-06 B+M` **Stream3D-Bench** · [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1896.pdf) · [Code](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/)
- `2026-06 B` [LongSpace: Exploring Long-Horizon Spatial Memory from Perception to Recall in Video](https://arxiv.org/abs/2606.05677) · **LongSpace-Bench** · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.227/)
- `2026-06 B` [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2374/) · [Code](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/)
- `2026-05 M` [Reasmory: 3D Reconstruction as Explicit Memory for VLMs Spatial Reasoning](https://arxiv.org/abs/2606.00963)
- `2026-05 M` [Q-GeoMem: Question-Guided Geometric Memory for Video Spatial Reasoning](https://arxiv.org/abs/2605.27318)
- `2026-05 M` **SOMA** · [Spatial Memory for Out-of-Vision Manipulation in Vision-Language-Action](https://arxiv.org/abs/2605.22283) · [ICML 2026](https://openreview.net/forum?id=5i888dLp8N)
- `2026-05 B` [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) · [Code](https://github.com/RuipingL/EgoExoMem)
- `2026-04 B` [SpaMEM: Benchmarking Dynamic Spatial Reasoning via Perception-Memory Integration in Embodied Environments](https://arxiv.org/abs/2604.22409) · [Data](https://huggingface.co/datasets/mill-ct-liao/SpaMEM)
- `2026-03 B` [See, Remember, Explore: A Benchmark and Baselines for Streaming Spatial Reasoning](https://arxiv.org/abs/2603.23864) · **S3-Bench / AMF-VLM**
- `2026-03 M` [GSMem: 3D Gaussian Splatting as Persistent Spatial Memory for Zero-Shot Embodied Exploration and Reasoning](https://arxiv.org/abs/2603.19137) · [GitHub](https://github.com/vulab-AI/GSMem) · [Project](https://vulab-ai.github.io/GSMem)
- `2026-03 M` [RenderMem: Rendering as a Spatial Memory Read](https://arxiv.org/abs/2603.14669)
- `2026-03 B` **GroundedPlanBench / V2GP** · [Spatially Grounded Long-Horizon Task Planning in the Wild](https://arxiv.org/abs/2603.13433) · IROS 2026†
- `2026-03 M` [RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/3192.pdf)
- `2026-03 B` [SVCBench: A Streaming Video Counting Benchmark for Spatial-Temporal State Maintenance](https://arxiv.org/abs/2603.12703) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1279.pdf) · [Code](https://github.com/buaa-colalab/SVCBench) · [Data](https://huggingface.co/datasets/buaaplay/SVCBench) · [Project](https://buaa-colalab.github.io/SVCBench/)
- `2026-03 M` [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10554.pdf) · [Code](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/)
- `2026-01 M` [SpatialMem: Metric-Aligned Long-Horizon Video Memory for Language Grounding and QA](https://arxiv.org/abs/2601.14895)
- `2025-11 M` **VLM²** · [Vision-Language Memory for Spatial Reasoning](https://arxiv.org/abs/2511.20644) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4761.pdf) · [Code](https://github.com/sair-lab/VLM2)
- `2025-11 B+M` **VSI-SUPER** · [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) · [ICLR 2026](https://openreview.net/forum?id=rBFDvZu6pb) · [Code](https://github.com/cambrian-mllm/cambrian-s) · [Data](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/)
- `2025-10 M` [SUM-AgriVLN: Spatial Understanding Memory for Agricultural Vision-and-Language Navigation](https://arxiv.org/abs/2510.14357) · [GitHub](https://github.com/AlexTraveling/SUM-AgriVLN)
- `2025-10 M` **VL-KnG** · [Spatiotemporal Knowledge Graphs as Persistent Scene Memory for Embodied Question Answering](https://arxiv.org/abs/2510.01483)
- `2025-08 M` [Embodied Spatial Intelligence: from Implicit Scene Modeling to Spatial Reasoning](https://arxiv.org/abs/2509.00465)
- `2025-08 M` [MSNav: Zero-Shot Vision-and-Language Navigation with Dynamic Memory and LLM Spatial Reasoning](https://arxiv.org/abs/2508.16654)
- `2025-08 M` [Designing Memory-Augmented AR Agents for Spatiotemporal Reasoning in Personalized Task Assistance](https://arxiv.org/abs/2508.08774)
- `2025-06 B` [EOC-Bench: Can MLLMs Identify, Recall, and Forecast Objects in an Egocentric World?](https://arxiv.org/abs/2506.05287) · [NeurIPS 2025](https://openreview.net/forum?id=Sm7RXgRx29)
- `2025-05 B` [3DLLM-Mem: Long-Term Spatial-Temporal Memory for Embodied 3D Large Language Model](https://arxiv.org/abs/2505.22657) · **3DMem-Bench** · [NeurIPS 2025](https://openreview.net/forum?id=q5QaTQcUbS)
- `2025-03 M` [M3: 3D-Spatial MultiModal Memory](https://arxiv.org/abs/2503.16413) · [ICLR 2025](https://openreview.net/forum?id=XYdstv3ySl) · [Code](https://github.com/MaureenZOU/m3-spatial)
- `2025-02 B+M` [Mem2Ego: Empowering Vision-Language Models with Global-to-Ego Memory for Long-Horizon Embodied Navigation](https://arxiv.org/abs/2502.14254)
- `2024-11 M` [3D-Mem: 3D Scene Memory for Embodied Exploration and Reasoning](https://arxiv.org/abs/2411.17735) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yang_3D-Mem_3D_Scene_Memory_for_Embodied_Exploration_and_Reasoning_CVPR_2025_paper.html)

<details>
<summary>25 related papers</summary>

- `2026-12 B+M` [Memor: Scaling Flexible Memory Decoding for Spatial Intelligence](https://arxiv.org/abs/2612.38632) · [Code](https://github.com/facebookresearch/memor) · [Project](https://facebookresearch.github.io/memor)
- `2026-12 M` [MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs](https://arxiv.org/abs/2612.36166) · [Project](https://dscho1234.github.io/MemSeek)
- `2026-12 M` [Collaborative Embodied Question Answering via Scene-Graph Augmented Memory Probing](https://arxiv.org/abs/2612.33028)
- `2026-12 M` [Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness](https://arxiv.org/abs/2612.30218) · [Data](https://huggingface.co/datasets/iesc/MMI-Nav)
- `2026-12 M` [Stop Going Back and Forth: Closed-Loop Global Spatial Memory for Lifelong Object Navigation](https://arxiv.org/abs/2612.28129) · **LoopNav**
- `2026-12 M` [NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory](https://arxiv.org/abs/2612.10030)
- `2026-12 B+M` [DejaVenu: Metric-Free Dynamic Spatial Memory for Mobile Robots in Changing Environments](https://arxiv.org/abs/2612.06469) · **DejaZoo** · [Project](https://ai4ce.github.io/DejaVenu)
- `2026-12 M` [CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation](https://arxiv.org/abs/2612.01187)
- `2026-11 M` [MaRSNav: Context-Aware Spatial Memory Retrieval and Revisable Task State for Continuous Vision-and-Language Navigation](https://arxiv.org/abs/2611.38940)
- `2026-11 M` [SuperNav-1.5: Structured Spatial Memory for Agentic Navigation Systems](https://arxiv.org/abs/2611.29912) · [Code](https://github.com/zju3dv/SuperNav) · [Project](https://zju3dv.github.io/SuperNav-1.5)
- `2026-11 M` [Persistent Metric-Semantic Maritime Scene Memory from Open-Vocabulary 3D Scene Graphs](https://arxiv.org/abs/2611.13903) · [Project](https://kimachristensen.github.io/maritime_3dsg)
- `2026-10 M` [GeoMem-VLA: Internalizing 3D Scene Understanding into Temporal Memory for Vision-Language-Action Models](https://arxiv.org/abs/2610.29866)
- `2026-10 M` [Spatial Memory Intelligence: Endowing World Models with Understanding-Driven Long-Term Memory](https://arxiv.org/abs/2610.02521)
- `2026-09 B+M` [EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations](https://arxiv.org/abs/2612.08017) · [Code](https://github.com/3dlg-hcvc/EgoRecall) · [Project](https://3dlg-hcvc.github.io/EgoRecall)
- `2026-09 M` [Informative Viewpoint Selection for Episodic-Memory Embodied Question Answering using Omnidirectional Images](https://arxiv.org/abs/2609.33288) · ACCV 2026†
- `2026-09 B+M` **LTE / SMB** · [Linguistic Trajectory Encoding for Efficient Long-Horizon Spatial Memory in Embodied Agents](https://arxiv.org/abs/2609.04802) · [NeurIPS 2026](https://openreview.net/forum?id=UwaYppr2E8) · [Code](https://github.com/Sealical/st-mem) · [Project](https://sealical.github.io/st-mem)
- `2026-07 M` [Parse, Search, and Confirmation: Training-Free Aerial Vision-and-Dialog Navigation with Chain-of-Thought Reasoning and Structured Spatial Memory](https://arxiv.org/abs/2607.11529) · **PSC-AVDN** · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Qi_Parse_Search_and_Confirmation_Training-Free_Aerial_Vision-and-Dialog_Navigation_with_Chain-of-Thought_CVPR_2026_paper.html) · [Code](https://github.com/QY6616/PSC-AVDN)
- `2026-06 M` [HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory](https://arxiv.org/abs/2606.23565)
- `2026-04 M` [EmbodiedLGR: Integrating Lightweight Graph Representation and Retrieval for Semantic-Spatial Memory in Robotic Agents](https://arxiv.org/abs/2604.18271) · IROS 2026†
- `2026-04 M` [EgoTL: Egocentric Think-Aloud Chains for Long-Horizon Tasks](https://arxiv.org/abs/2604.09535) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40711)
- `2026-03 M` **DIVRR / DynHuman-EQA** · [Memory-Efficient Active Perception for Embodied Question Answering in Dynamic Human-Populated Scenes](https://arxiv.org/abs/2603.09541)
- `2025-09 M` [JanusVLN: Decoupling Semantics and Spatiality with Dual Implicit Memory for Vision-Language Navigation](https://arxiv.org/abs/2509.22548) · [ICLR 2026](https://openreview.net/forum?id=RnuB0Nlbd5) · [Code](https://github.com/MIV-XJTU/JanusVLN) · [Project](https://miv-xjtu.github.io/JanusVLN.github.io)
- `2025-08 M` [RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems](https://arxiv.org/abs/2508.01415) · CoRL 2026†
- `2025-06 M` [Mem4Nav: Boosting Vision-and-Language Navigation in Urban Environments with a Hierarchical Spatial-Cognition Long-Short Memory System](https://arxiv.org/abs/2506.19433)
- `2024-12 M` [Embodied VideoAgent: Persistent Memory from Egocentric Videos and Embodied Sensors Enables Dynamic Scene Understanding](https://arxiv.org/abs/2501.00358) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/103)

</details>

[↑ Topic index](#topics)

<a id="topic-navigation"></a>

#### Navigation and driving · 96

- `2026-12 B` **BeyondSight** · [Active Spatial Reasoning Beyond Local Perception](https://arxiv.org/abs/2612.38762)
- `2026-12 M` [OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation](https://arxiv.org/abs/2612.34840)
- `2026-11 M` [Frontier-as-Token: Structured Spatial Reasoning for Zero-shot Object Navigation](https://arxiv.org/abs/2611.40343) · [IROS 2026](https://doi.org/10.1109/IROS61738.2026.11777566)
- `2026-11 B` [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) · [NeurIPS 2026](https://openreview.net/forum?id=lU1kNLfVEL) · [Code](https://github.com/dyfcalid/Lost-on-Campus) · [Project](https://dyfcalid.github.io/Lost-on-Campus)
- `2026-11 B` [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143) · [Code](https://github.com/rxjfighting/ROAM-Bench) · [Project](https://rxjfighting.github.io/ROAM-Bench)
- `2026-11 B` [Seeking in Space: Benchmarking Purposeful Active Exploration of Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2611.31215) · **ActSpace-Bench**
- `2026-11 B` [RSLiveBench-UAV: A Continually Evolving Vision-Language Benchmark for Aerial Spatial Intelligence](https://arxiv.org/abs/2611.14953)
- `2026-10 B` [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659) · [Code](https://github.com/JesseZZZZZ/SpatialScout)
- `2026-10 M` [From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models](https://arxiv.org/abs/2610.24676) · [NeurIPS 2026](https://openreview.net/forum?id=pCouEwaa1S) · [Project](https://fangzhou2000.github.io/projects/v2w)
- `2026-10 B` [STRIDE: Evaluating Spatiotemporal Reasoning in Driving Edge Cases](https://arxiv.org/abs/2610.22795) · [Code](https://github.com/PlusLabNLP/STRIDE) · [Project](https://pluslabnlp.github.io/STRIDE)
- `2026-09 B` [VCN-Bench: A Video-Contextualized Navigation Benchmark for Spatial Reasoning over Prior Visual Experience](https://arxiv.org/abs/2609.34687)
- `2026-09 B` [Beyond Spatial Benchmarks: From Spatial Reasoning to Navigation](https://arxiv.org/abs/2609.29934) · **Spatial-Nav-100K / Spatial-NPD** · [Code](https://github.com/ylwhxht/Spatial-Nav)
- `2026-09 B` [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) · **OmniEchoBench** · [Code](https://github.com/PKU-VaLuE-Lab/OmniEcho)
- `2026-09 B` [VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control](https://arxiv.org/abs/2609.19554) · **VA-Bench**
- `2026-09 B` [EgoPathBench: Evaluating Zero-Shot Egocentric Waypoint Decision-Making in Vision-Language Models](https://arxiv.org/abs/2609.16610)
- `2026-09 M` [EgoSIS: From Factorized Visual Ego-Transitions to Motion-Canonical Spatial Evidence for UAV Reasoning](https://arxiv.org/abs/2609.08938)
- `2026-08 M` [LightNav-0: Eliciting VLM Spatial Intelligence for Generalist Embodied Navigation](https://arxiv.org/abs/2608.30935)
- `2026-08 M` [AirForesight: Current-to-Future Spatial Map Imagination with Cross-Space Planning Consistency for UAV-VLN](https://arxiv.org/abs/2608.12835) · [ACM MM 2026](https://doi.org/10.1145/3767308.3836065)
- `2026-07 M` [MetaSpace: Metamorphic Testing for Spatial Cognition in Embodied Agents](https://arxiv.org/abs/2608.07533)
- `2026-07 B` [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) · **SIS-Bench** · [ACM MM 2026](https://doi.org/10.1145/3767308.3835635) · [Code](https://github.com/IntelliSensing/Self-in-Space) · [Project](https://choucisan.github.io/publications/self-in-space)
- `2026-07 M` [DM-KG: A Novel Method for Boosting Spatial Cognition of Vision-Language Models in Street View Imagery](https://arxiv.org/abs/2607.12319)
- `2026-06 M` [AeroVerse-SatAgent: UAV-Satellite Collaborative Spatial Reasoning Inspired by the Dual Visual Pathway Theory of Cognitive Neuroscience](https://arxiv.org/abs/2606.31467)
- `2026-06 B` [SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion](https://arxiv.org/abs/2606.27876) · [Code](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV)
- `2026-06 B` [SpatialWorld: Benchmarking Interactive Spatial Reasoning of Multimodal Agents in Real-World Tasks](https://arxiv.org/abs/2606.09669)
- `2026-03 M` [SPAN-Nav: Generalized Spatial Awareness for Versatile Embodied Navigation](https://arxiv.org/abs/2603.09163)
- `2026-03 M` [ViSA-Enhanced Aerial VLN: A Visual-Spatial Reasoning Enhanced Framework for Aerial Vision-Language Navigation](https://arxiv.org/abs/2603.08007)
- `2026-02 B` [UDVideoQA: A Traffic Video Question Answering Dataset for Multi-Object Spatio-Temporal Reasoning in Urban Dynamics](https://arxiv.org/abs/2602.21137) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40695) · [Code](https://github.com/UDVideoQA/UDVideoQA-finetune) · [Project](https://ud-videoqa.github.io/UD-VideoQA/UD-VideoQA)
- `2026-02 B` [From Steering to Pedalling: Do Autonomous Driving VLMs Generalize to Cyclist-Assistive Spatial Perception and Planning?](https://arxiv.org/abs/2602.10771) · **CyclingVQA**
- `2026-01 M` [Spatial-VLN: Zero-Shot Vision-and-Language Navigation With Explicit Spatial Perception and Exploration](https://arxiv.org/abs/2601.12766) · [Project](https://yueluhhxx.github.io/Spatial-VLN-web)
- `2026-01 M` [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) · [Code](https://github.com/VisionXLab/AirSpatialBot)
- `2025-12 B` [Geo3DVQA: Evaluating Vision-Language Models for 3D Geospatial Reasoning from Aerial Imagery](https://arxiv.org/abs/2512.07276) · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/244) · [Code](https://github.com/mm1129/Geo3DVQA)
- `2025-11 M` [MonoSR: Open-Vocabulary Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2511.19119) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/5232.pdf)
- `2025-11 B` [RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios](https://arxiv.org/abs/2511.18011) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10203.pdf) · [Code](https://github.com/tsinghua-fib-lab/RoadBench)
- `2025-11 B` [IndustryNav: Evaluating Spatial Reasoning and Safety of Embodied Agents in Dynamic Industrial Navigation](https://arxiv.org/abs/2511.17384)
- `2025-11 B+M` **SpatialSky-Bench** · [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Is_your_VLM_Sky-Ready_A_Comprehensive_Spatial_Intelligence_Benchmark_for_CVPR_2026_paper.html) · [Code](https://github.com/linglingxiansen/SpatialSKy) · [Data](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark)
- `2025-10 B` [Towards Physics-informed Spatial Intelligence with Human Priors: An Autonomous Driving Pilot Study](https://arxiv.org/abs/2510.21160) · **SIGBench** · [NeurIPS 2025](https://openreview.net/forum?id=pEUBqS8nTk)
- `2025-10 M` [DIV-Nav: Open-Vocabulary Spatial Relationships for Multi-Object Navigation](https://arxiv.org/abs/2510.16518) · [Project](https://anonsub42.github.io/reponame)
- `2025-10 B+M` [NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions](https://arxiv.org/abs/2510.08173)
- `2025-09 M` [Vehicle-to-Infrastructure Collaborative Spatial Perception via Multimodal Large Language Models](https://arxiv.org/abs/2509.03837)
- `2025-08 M` [From reactive to cognitive: brain-inspired spatial intelligence for embodied agents](https://arxiv.org/abs/2508.17198)
- `2025-08 M` [STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes](https://arxiv.org/abs/2508.10427) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i7.37441) · [Code](https://github.com/turingmotors/STRIDE-QA-Dataset) · [Project](https://turingmotors.github.io/stride-qa)
- `2025-06 M` [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/247) · [Code](https://github.com/tsinghua-fib-lab/UrbanLLaVA)
- `2025-05 M` [SpatialLLM: From Multi-modality Data to Urban Spatial Intelligence](https://arxiv.org/abs/2505.12703) · [Code](https://github.com/WHU-USI3DV/SpatialLLM)
- `2025-04 M` [GeoNav: Empowering MLLMs with dual-scale geospatial reasoning for language-goal aerial navigation](https://arxiv.org/abs/2504.09587)
- `2025-04 M` **BrainNav** · [Endowing Embodied Agents with Spatial Reasoning Capabilities for Vision-and-Language Navigation](https://arxiv.org/abs/2504.08806)
- `2025-04 B` [NuScenes-SpatialQA: A Spatial Understanding and Reasoning Benchmark for Vision-Language Models in Autonomous Driving](https://arxiv.org/abs/2504.03164)
- `2025-03 M` [Logic-RAG: Augmenting Large Multimodal Models with Visual-Spatial Knowledge for Road Scene Understanding](https://arxiv.org/abs/2503.12663) · [Code](https://github.com/Imran2205/LogicRAG)
- `2024-11 M` [TopV-Nav: Unlocking the Top-View Spatial Reasoning Potential of MLLM for Zero-shot Object Navigation](https://arxiv.org/abs/2411.16425)
- `2024-11 B` [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) · [NeurIPS 2025](https://openreview.net/forum?id=A9Jfrc1ouy) · [Code](https://github.com/XiandaGuo/Drive-MLLM)
- `2024-11 M` [End-to-End Navigation with Vision Language Models: Transforming Spatial Reasoning into Question-Answering](https://arxiv.org/abs/2411.05755) · **VLMnav** · [Code](https://github.com/Jirl-upenn/VLMnav) · [Project](https://jirl-upenn.github.io/VLMnav)

<details>
<summary>46 related papers</summary>

- `2026-12 M` [OpenXNav: A Generalist Physical Agent for Any Open-World Navigation](https://arxiv.org/abs/2612.39195) · [GitHub](https://github.com/ZYT-AIM/OpenXNav) · [Project](https://zyt-aim.github.io/OpenXNav)
- `2026-12 M` [WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents](https://arxiv.org/abs/2612.30215)
- `2026-12 B` [UrbanAgentBench : Evaluating Multimodal Agents for Real-world Urban Task Solving in Fragmented Spatial Environments](https://arxiv.org/abs/2612.07105)
- `2026-12 M` [SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.04110)
- `2026-12 M` [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548)
- `2026-11 M` [FeaXDrive2: Body-Scene Spatial Grounding for Feasibility-Aware Generative Driving](https://arxiv.org/abs/2611.34658)
- `2026-11 M` [SpatialScout-V2: Can VLM Agents Actively Explore Real-World 3D Scenes and Localize Objects?](https://arxiv.org/abs/2611.26177)
- `2026-10 M` [HGWM: Hierarchical Graph-Guided World Model for Zero-Shot Object Navigation via Graph Matching](https://arxiv.org/abs/2610.32554)
- `2026-10 M` [AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding](https://arxiv.org/abs/2610.11060)
- `2026-10 M` [AeroVerifier: A Typed Spatial Verifier for Frozen Vision-Language Models in Aerial Visual Question Answering](https://aclanthology.org/2026.findings-emnlp.1125/) · EMNLP Findings 2026
- `2026-09 M` **HFLEX-EQA** · [Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering](https://arxiv.org/abs/2609.26360)
- `2026-09 M` [AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation](https://arxiv.org/abs/2609.18789) · [Code](https://github.com/humanoidAdaGeoVLN/adageovln) · [Project](https://humanoid-research.github.io/adageovln)
- `2026-09 M` [SAFE-EQA: Semantic-Aware Efficient Exploration for Embodied Question Answering](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9929.pdf) · ECCV 2026
- `2026-08 M` [UrbanGround: From Local Perception to Spatial Agency in a Real-Scale City](https://arxiv.org/abs/2608.27456) · [Code](https://github.com/UrbanGround/UrbanGround)
- `2026-07 B` [SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents](https://arxiv.org/abs/2607.14543)
- `2026-06 M` [OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs](https://arxiv.org/abs/2606.22617) · [NeurIPS 2026](https://openreview.net/forum?id=XICFVurCWx)
- `2026-06 B+M` [Semantic Flip: Synthetic OOD Generation for Robust Refusal in Embodied Question Answering and Spatial Localization](https://arxiv.org/abs/2606.16898) · **SpaceReject** · [GitHub](https://github.com/ndb796/SemanticFlip) · [Project](https://ndb796.github.io/SemanticFlip)
- `2026-05 B+M` [Sentinel: Embodied Cooperative Spatial Reasoning and Planning](https://arxiv.org/abs/2605.26239) · **CoSaR** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8238.pdf) · [Code](https://github.com/UMass-Embodied-AGI/Sentinel)
- `2026-05 B` **EQA-Decision / RoboDecision** · [Extending Embodied Question Answering from Perception to Decision](https://arxiv.org/abs/2605.25813) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Gong_Extending_Embodied_Question_Answering_from_Perception_to_Decision_CVPR_2026_paper.html)
- `2026-05 M` [G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation](https://arxiv.org/abs/2605.25646)
- `2026-05 M` [GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation](https://arxiv.org/abs/2605.22036) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GA-VLN_Geometry-Aware_BEV_Representation_for_Efficient_Vision-Language_Navigation_CVPR_2026_paper.html)
- `2026-05 M` [SEDualVLN: A Spatially-Enhanced Dual-System Framework for Vision-Language Navigation](https://arxiv.org/abs/2605.17249)
- `2026-03 M` [SpatialFly: Implicit 3D Prior-Guided Visual Reparameterization for Continuous UAV Vision-and-Language Navigation](https://arxiv.org/abs/2603.21046)
- `2026-03 M` [KLDrive: Fine-Grained 3D Scene Reasoning for Autonomous Driving based on Knowledge Graph](https://arxiv.org/abs/2603.21029)
- `2026-03 M` [BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion](https://arxiv.org/abs/2603.09961) · [Project](https://xin-yu-gao.github.io/beacon)
- `2026-02 B+M` [UrbanGraphEmbeddings: Learning and Evaluating Spatially Grounded Multimodal Embeddings for Urban Science](https://arxiv.org/abs/2602.08342) · **UGBench / UGData**
- `2025-12 M` **LVLDrive** · [Spatial-aware Vision Language Model for Autonomous Driving](https://arxiv.org/abs/2512.24331)
- `2025-12 M` [ImagineNav++: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination](https://arxiv.org/abs/2512.17435)
- `2025-12 M` [D3D-VLP: Dynamic 3D Vision-Language-Planning Model for Embodied Grounding and Navigation](https://arxiv.org/abs/2512.12622) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_D3D-VLP_Dynamic_3D_Vision-Language-Planning_Model_for_Embodied_Grounding_and_Navigation_CVPR_2026_paper.html)
- `2025-12 M` [SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving](https://arxiv.org/abs/2512.10719) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_SpaceDrive_Infusing_Spatial_Awareness_into_VLM-based_Autonomous_Driving_CVPR_2026_paper.html) · [Code](https://github.com/zhenghao2519/SpaceDrive)
- `2025-12 M` [Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning](https://arxiv.org/abs/2512.08639) · [Code](https://github.com/return-sleep/AeroAct)
- `2025-11 B+M` [Words into World: A Task-Adaptive Agent for Language-Guided Spatial Retrieval in AR](https://arxiv.org/abs/2512.00294) · **GroundedAR-Bench**
- `2025-11 M` [Prune-Then-Plan: Step-Level Calibration for Stable Frontier Exploration in Embodied Question Answering](https://arxiv.org/abs/2511.19768) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/40817) · [Code](https://github.com/NoahFrahm/Prune-Then-Plan) · [Project](https://noahfrahm.github.io/Prune-Then-Plan-project-page)
- `2025-10 B` [Beyond the Destination: A Novel Benchmark for Exploration-Aware Embodied Question Answering](https://iccv.thecvf.com/virtual/2025/poster/45) · ICCV 2025
- `2025-09 M` [FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph](https://arxiv.org/abs/2509.13733) · [Code](https://github.com/HorizonRobotics/HoloAgent) · [Project](https://horizonrobotics.github.io/robot_lab/fsr-vln)
- `2025-07 M` [3D-MoRe: Unified Modal-Contextual Reasoning for Embodied Question Answering](https://arxiv.org/abs/2507.12026) · IROS 2025†
- `2025-03 B+M` [NuGrounding: A Multi-View 3D Visual Grounding Framework in Autonomous Driving](https://arxiv.org/abs/2503.22436)
- `2025-03 M` [Talk2PC: Enhancing 3D Visual Grounding through LiDAR and Radar Point Clouds Fusion for Autonomous Driving](https://arxiv.org/abs/2503.08336) · [Code](https://github.com/GuanRunwei/TPCNet)
- `2025-03 M` [AutoSpatial: Visual-Language Reasoning for Social Robot Navigation through Efficient Spatial Reasoning Learning](https://arxiv.org/abs/2503.07557)
- `2025-02 M` [VL-Nav: Neuro-Symbolic Reasoning-based Vision-Language Navigation](https://arxiv.org/abs/2502.00931) · IROS 2026†
- `2024-12 M` [Social-LLaVA: Enhancing Robot Navigation through Human-Language Reasoning in Social Spaces](https://arxiv.org/abs/2501.09024)
- `2024-12 M` [GraphEQA: Using 3D Semantic Scene Graphs for Real-time Embodied Question Answering](https://arxiv.org/abs/2412.14480) · [Code](https://github.com/SaumyaSaxena/graph_eqa) · [Project](https://saumyasaxena.github.io/grapheqa)
- `2024-12 B+M` [NoisyEQA: Benchmarking Embodied Question Answering Against Noisy Queries](https://arxiv.org/abs/2412.10726)
- `2024-10 M` [EfficientEQA: An Efficient Approach to Open-Vocabulary Embodied Question Answering](https://arxiv.org/abs/2410.20263) · IROS 2025† · [GitHub](https://github.com/chengkaiAcademyCity/EfficientEQA)
- `2024-10 M` [ImagineNav: Prompting Vision-Language Models as Embodied Navigator through Scene Imagination](https://arxiv.org/abs/2410.09874) · [ICLR 2025](https://openreview.net/forum?id=vQFw9ryKyK)
- `2024-10 M` [Exploring Spatial Representation to Enhance LLM Reasoning in Aerial Vision-Language Navigation](https://arxiv.org/abs/2410.08500)

</details>

[↑ Topic index](#topics)

<a id="topic-robotics"></a>

#### Manipulation and interaction · 67

- `2026-12 B+M` [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) · **ManiSpatial-565K / SimplerEnv-Spatial** · [Code](https://github.com/blinleaf/SpaVLA) · [Project](https://blinleaf.github.io/spavla)
- `2026-12 B` [Robo3DSG: Benchmarking Spatial Understanding in Vision-Language-Action Models](https://arxiv.org/abs/2612.09378)
- `2026-12 M` [Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception](https://arxiv.org/abs/2612.04919)
- `2026-11 B+M` [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) · **Robo3D-Bench / Robo3D-3M** · [Code](https://github.com/MingchaoQi/Robo3D-VLM) · [Project](https://mingchaoqi.github.io/Robo3D-VLM)
- `2026-10 B` [BEHAVIOR-Spatial Benchmark: Evaluating Spatial Understanding for Robotics](https://arxiv.org/abs/2610.34051)
- `2026-10 B` [Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models](https://arxiv.org/abs/2610.12696) · [Project](https://justintiensmith.github.io/Spa-Bench)
- `2026-09 B` [Spatial Amsan: A Benchmark for Perception-Grounded Spatial Reasoning and Action Evaluation in Egocentric Manipulation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/967.pdf) · ECCV 2026
- `2026-08 M` [GaussVLA: Geometry-Aware Spatial Reasoning for Vision-Language-Action Model](https://arxiv.org/abs/2608.24959) · BMVC 2026†
- `2026-08 B` [OmniCAD: A Large-Scale Benchmark for 3D Spatial Reasoning in Robotics Assemblies](https://arxiv.org/abs/2608.22637)
- `2026-08 M` [Reference-Based Manipulation: A Framework and Pipeline for Multimodal Spatial Reasoning](https://arxiv.org/abs/2608.04798) · [UIST 2026](https://doi.org/10.1145/3830398.3830657)
- `2026-07 M` [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) · [ICML 2026](https://proceedings.mlr.press/v306/wu26bi.html) · [Code](https://github.com/xiaomi-research/spatio-lm)
- `2026-05 B` [SpatialAct: Probing Spatial Reasoning-to-Action Capabilities of VLM Agents in 3D Scenes](https://arxiv.org/abs/2605.31148) · [Code](https://github.com/tsinghua-fib-lab/SpatialAct) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) · [Project](https://tianhui-liu.github.io/projects/SpatialAct/)
- `2026-05 B+M` [Seeing Together: Multi-Robot Cooperative Egocentric Spatial Reasoning with Multimodal Large Language Models](https://arxiv.org/abs/2605.18431) · **CoopSR / EgoTeam** · [NeurIPS 2026](https://openreview.net/forum?id=9LAZdtxn3n)
- `2026-05 B` [EPIC-Bench: A Perception-Centric Benchmark for Fine-Grained Embodied Visual Grounding in Vision-Language Models](https://arxiv.org/abs/2605.17070) · [Code](https://github.com/rxc205/EPIC-Bench-Eval) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) · [Project](https://epic-bench.github.io/EPIC-Bench/)
- `2026-04 B` [AssemLM: A Spatial Reasoning Multimodal Large Language Model for Robotic Assembly](https://arxiv.org/abs/2604.08983) · **AssemBench**
- `2026-03 B+M` [HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models](https://arxiv.org/abs/2603.26362) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Sayem_HandVQA_Diagnosing_and_Improving_Fine-Grained_Spatial_Reasoning_about_Hands_in_CVPR_2026_paper.html) · [Code](https://github.com/kcsayem/handvqa) · [Project](https://kcsayem.github.io/handvqa)
- `2025-12 B` **TraceSpatial-Bench / RoboTracer** · [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1304.pdf) · [Code](https://github.com/Zhoues/RoboTracer) · [Project](https://zhoues.github.io/RoboTracer)
- `2025-10 B` [Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes](https://arxiv.org/abs/2510.19400) · **MV-RoboBench** · [ICLR 2026](https://openreview.net/forum?id=jXDZJAfRZB) · [Code](https://github.com/microsoft/MV-RoboBench) · [Project](https://aaronfengzy.github.io/MV-RoboBench-Webpage)
- `2025-10 M` [DepthVLA: Enhancing Vision-Language-Action Models with Depth-Aware Spatial Reasoning](https://arxiv.org/abs/2510.13375)
- `2025-09 M` [RetoVLA: Reusing Register Tokens for Spatial Reasoning in Vision-Language-Action Models](https://arxiv.org/abs/2509.21243) · ICRA 2026†
- `2025-07 M` [Evo-0: Vision-Language-Action Model with Implicit Spatial Understanding](https://arxiv.org/abs/2507.00416)
- `2025-06 B+M` **RefSpatial-Bench** · [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) · [NeurIPS 2025](https://openreview.net/forum?id=OGxalNUHbJ) · [Code](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer)
- `2025-05 M` [InSpire: Vision-Language-Action Models with Intrinsic Spatial Reasoning](https://arxiv.org/abs/2505.13888)
- `2025-02 M` [SoFar: Language-Grounded Orientation Bridges Spatial Reasoning and Object Manipulation](https://arxiv.org/abs/2502.13143) · [NeurIPS 2025](https://openreview.net/forum?id=kmv7yg6QXv)
- `2025-02 B+M` [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) · **SA-Bench / SAIT** · [Code](https://github.com/byungokhan/Space-awareVLM)
- `2025-01 M` [SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model](https://arxiv.org/abs/2501.15830) · [RSS 2025](https://www.roboticsproceedings.org/rss21/p011.pdf)
- `2024-11 B+M` **RoboSpatial-Home** · [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Song_RoboSpatial_Teaching_Spatial_Understanding_to_2D_and_3D_Vision-Language_Models_CVPR_2025_paper.html) · [Code](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/)
- `2024-10 M` [Structured Spatial Reasoning with Open Vocabulary Object Detectors](https://arxiv.org/abs/2410.07394)

<details>
<summary>39 related papers</summary>

- `2026-12 M` [Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding](https://arxiv.org/abs/2612.32974)
- `2026-12 M` [Don't Retrain, Re-Frame: Kinematic Re-Anchoring as a Geometric Interface for Spatial Generalization of Frozen VLAs](https://arxiv.org/abs/2612.22954)
- `2026-12 M` [From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies](https://arxiv.org/abs/2612.08215) · **AIMS-VLA** · [Project](https://9r-song.github.io/aims-vla)
- `2026-11 M` [Ground, Guide, Act: Improving VLA Spatial Generalization with Multimodal Foundation Models](https://arxiv.org/abs/2611.31452) · **MFM-VLA** · [Code](https://github.com/Tom-zgt/MFM-VLA) · [Project](https://tom-zgt.github.io/MFM-VLA)
- `2026-11 M` [SLA: Scaling Spatial-Language-Action Model via Continual Pre-training](https://arxiv.org/abs/2611.08373) · [Code](https://github.com/OpenHelix-Team/Spatial-Forcing)
- `2026-11 B` [MESA: An Evaluation Framework for Compositional, Semantic, and Spatial Generalization in Robotics](https://arxiv.org/abs/2611.05567) · [Code](https://github.com/pairlab/mesa-env) · [Project](https://pairlab.github.io/MESA)
- `2026-10 M` [Relational Spatial Alignment for Vision-Language-Action Models](https://arxiv.org/abs/2610.24705)
- `2026-09 M` [Towards Spatial Perception for Heterogeneous Robot Collaboration in Subterranean Mining Environments](https://arxiv.org/abs/2609.37419)
- `2026-09 M` **Simify** · [Test-Time Spatial Reasoning for Robot Manipulation Using Generative Real-to-Sim](https://arxiv.org/abs/2609.33982)
- `2026-09 M` [Grounded Action Model: 3D Grounding as a Foundation for Robotics](https://arxiv.org/abs/2609.23863)
- `2026-08 M` [Pointing-VLA: Typed Spatial Grounding Interfaces for Vision-Language-Action Manipulation](https://arxiv.org/abs/2608.23138)
- `2026-08 M` [ThinkAfford: Affordance-Centric Reasoning for Fine-Grained 3D Grounding in Cluttered Scenes](https://arxiv.org/abs/2608.10981)
- `2026-08 M` [SpatialAfford: Teaching Compact VLMs Where to Look and Where to Ground for Affordance](https://arxiv.org/abs/2608.00502)
- `2026-07 M` [CosFly-VLA: A Spatially Aware Vision-Language-Action Model for UAV Tracking](https://arxiv.org/abs/2607.15004)
- `2026-07 B+M` [ActiveFly-Bench: Aligning Embodied Question Answering with Vision-Language-Action for Aerial Embodied Perception](https://arxiv.org/abs/2607.10180)
- `2026-07 M` [The Moving Eye: Enhancing VLA Spatial Generalization via Hybrid Dynamic Data Collection](https://arxiv.org/abs/2607.02322)
- `2026-06 B+M` [ScoutVLA: UAV-Centric Active Perception via a Dual-Expert VLA Model for Open-World Embodied Question Answering](https://arxiv.org/abs/2606.14772)
- `2026-06 M` [VeriSpace: Spatially Grounded Action Verification for Vision-Language-Action Models](https://arxiv.org/abs/2606.10568)
- `2026-05 M` [Evo-Depth: A Lightweight Depth-Enhanced Vision-Language-Action Model](https://arxiv.org/abs/2605.14950) · [NeurIPS 2026](https://openreview.net/forum?id=G2jacreNCB)
- `2026-05 M` [VEGA: Visual Encoder Grounding Alignment for Spatially-Aware Vision-Language-Action Models](https://arxiv.org/abs/2605.10485)
- `2026-04 M` [CLASP: Closed-loop Asynchronous Spatial Perception for Open-vocabulary Desktop Object Grasping](https://arxiv.org/abs/2604.11320)
- `2026-03 M` **Unveiler** · [Learning Object-Centric Spatial Reasoning for Sequential Manipulation in Cluttered Environments](https://arxiv.org/abs/2603.02511)
- `2026-03 M` [ArtLLM: Generating Articulated Assets via 3D LLM](https://arxiv.org/abs/2603.01142) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_ArtLLM_Generating_Articulated_Assets_via_3D_LLM_CVPR_2026_paper.html) · [Code](https://github.com/AuthorityWang/ArtLLM) · [Project](https://authoritywang.github.io/artllm)
- `2026-02 M` [ROCKET: Residual-Oriented Multi-Layer Alignment for Spatially-Aware Vision-Language-Action Models](https://arxiv.org/abs/2602.17951) · [NeurIPS 2026](https://openreview.net/forum?id=XvSZyjKLY8) · [Code](https://github.com/CASE-Lab-UMD/ROCKET-VLA)
- `2026-02 B` [RADAR: Benchmarking Vision-Language-Action Generalization via Real-World Dynamics, Spatial-Physical Intelligence, and Autonomous Evaluation](https://arxiv.org/abs/2602.10980)
- `2026-02 M` [EgoActor: Grounding Task Planning into Spatial-aware Egocentric Actions for Humanoid Robots via Visual-Language Models](https://arxiv.org/abs/2602.04515) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1136/)
- `2025-11 M` [SPEAR-1: Scaling Beyond Robot Demonstrations via 3D Understanding](https://arxiv.org/abs/2511.17411) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Nikolov_SPEAR-1_Scaling_Beyond_Robot_Demonstrations_via_3D_Understanding_CVPR_2026_paper.html)
- `2025-11 M` [AffordBot: 3D Fine-grained Embodied Reasoning via Multimodal Large Language Models](https://arxiv.org/abs/2511.10017) · [NeurIPS 2025](https://openreview.net/forum?id=N5vXT7AGuo)
- `2025-10 M` [From Spatial to Actions: Grounding Vision-Language-Action Model in Spatial Foundation Priors](https://arxiv.org/abs/2510.17439) · **FALCON** · [ICLR 2026](https://openreview.net/forum?id=fzmittHfq3)
- `2025-09 M` [Attribute-based Object Grounding and Robot Grasp Detection with Spatial Reasoning](https://arxiv.org/abs/2509.08126)
- `2025-07 B` [Assessing the Value of Visual Input: A Benchmark of Multimodal Large Language Models for Robotic Path Planning](https://arxiv.org/abs/2507.12391)
- `2025-07 M` [RoboBrain 2.0 Technical Report](https://arxiv.org/abs/2507.02029)
- `2025-06 M` [Multimodal Spatial Language Maps for Robot Navigation and Manipulation](https://arxiv.org/abs/2506.06862)
- `2025-05 M` [Towards Embodied Cognition in Robots via Spatially Grounded Synthetic Worlds](https://arxiv.org/abs/2505.14366)
- `2025-03 M` [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)
- `2025-03 M` [VISO-Grasp: Vision-Language Informed Spatial Object-centric 6-DoF Active View Planning and Grasping in Clutter and Invisibility](https://arxiv.org/abs/2503.12609) · IROS 2025† · [Code](https://github.com/YitianShi/vMF-Contact)
- `2025-03 M` [PhysVLM: Enabling Visual Language Models to Understand Robotic Physical Reachability](https://arxiv.org/abs/2503.08481) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_PhysVLM_Enabling_Visual_Language_Models_to_Understand_Robotic_Physical_Reachability_CVPR_2025_paper.html)
- `2024-10 M` [Task-oriented Robotic Manipulation with Vision Language Models](https://arxiv.org/abs/2410.15863)
- `2024-09 M` [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) · [Code](https://github.com/huangwl18/ReKep) · [Project](https://rekep-robot.github.io)

</details>

[↑ Topic index](#topics)

### Learning and inference

<a id="topic-learning"></a>

#### Training data and supervision · 63

- `2026-12 M` [SpaDAG: Planning and Learning with Checkable Task Graphs for Spatial Reasoning](https://arxiv.org/abs/2612.09018) · [GitHub](https://github.com/W-Ted/SpaDAG) · [Project](https://w-ted.github.io/publications/SpaDAG)
- `2026-12 M` [Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention](https://arxiv.org/abs/2612.08398)
- `2026-12 M` [Diffusion Thinking for Fast Long-Form Spatial Reasoning in Vision--Language Models](https://openreview.net/forum?id=lBRcoVJDrO) · NeurIPS 2026
- `2026-11 M` [Spatial Foundry: A Multimodal Dataset for Spatial Intelligence](https://arxiv.org/abs/2611.17318)
- `2026-11 M` [USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling](https://arxiv.org/abs/2611.06040)
- `2026-10 M` [DiFuse: Fusing Native Diffusion Representations for Spatial Reasoning in Unified Multimodal Models](https://arxiv.org/abs/2610.39609)
- `2026-09 M` [Uruqi: Learning Spatial Cognition from Visual Experience](https://arxiv.org/abs/2609.39195)
- `2026-09 M` [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) · **Smol-VL-BLV** · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2273/) · [Code](https://github.com/Shreyansh262/Small-Yet-Assistive) · [Project](https://smol-vl-blv.github.io/Smol-VL-BLV-website)
- `2026-09 M` [SpatialBlock: Enhancing Spatial Intelligence in LVLMs via Synthetic Block-Stacking Problem](https://arxiv.org/abs/2609.07064) · [Code](https://github.com/rsoohyun/SpatialBlock)
- `2026-09 M` [MindBlock: Probing Spatial Assembly and Structure in Unified Multimodal Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6769.pdf) · ECCV 2026
- `2026-07 M` [E-ViC: Reasoning Beyond Text via Embodied Visual Chain for Spatial Intelligence](https://aclanthology.org/2026.acl-long.1870/) · ACL 2026
- `2026-06 M` [ScAle: Attention Head Scaling as a Minimal Adapter for Spatial Reasoning in Vision Language Models](https://arxiv.org/abs/2606.29579) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8221.pdf)
- `2026-06 M` [Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning](https://arxiv.org/abs/2606.11719)
- `2026-06 B+M` [Imaginative Perception Tokens Enhance Spatial Reasoning in Multimodal Language Models](https://arxiv.org/abs/2606.03988) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/1776.pdf)
- `2026-05 M` [JoyAI-Image: Awaking Spatial Intelligence in Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2605.04128) · [Code](https://github.com/jd-opensource/JoyAI-Image)
- `2026-04 M` [OpenSpatial: A Principled Data Engine for Empowering Spatial Intelligence](https://arxiv.org/abs/2604.07296) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6992.pdf) · [Code](https://github.com/VINHYU/OpenSpatial)
- `2026-03 M` [Unleashing Spatial Reasoning in Multimodal Large Language Models via Textual Representation Guided Reasoning](https://arxiv.org/abs/2603.23404) · [ACL 2026](https://aclanthology.org/2026.acl-long.620/)
- `2026-03 M` [Perceptio: Perception Enhanced Vision Language Models via Spatial Token Generation](https://arxiv.org/abs/2603.18795)
- `2026-03 M` [GroundSet: A Cadastral-Grounded Dataset for Spatial Understanding with Vector Data](https://arxiv.org/abs/2603.14609) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4427.pdf)
- `2026-02 M` [Towards Understanding Multimodal Fine-Tuning: Spatial Features](https://arxiv.org/abs/2602.08713)
- `2026-02 M` [MosaicThinker: On-Device Visual Spatial Reasoning for Embodied AI via Iterative Construction of Space Representation](https://arxiv.org/abs/2602.07082)
- `2026-01 M` [Thinking with Blueprints: Assisting Vision-Language Models in Spatial Reasoning via Structured Object Representation](https://arxiv.org/abs/2601.01984) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41380)
- `2025-12 M` **SPRITE** · [Scaling Spatial Reasoning in MLLMs through Programmatic Data Synthesis](https://arxiv.org/abs/2512.16237) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41410)
- `2025-12 M` [Stitch and Tell: A Structured Multimodal Data Augmentation Method for Spatial Understanding](https://arxiv.org/abs/2512.06769) · [NeurIPS 2025](https://openreview.net/forum?id=GkztRjE4P4)
- `2025-12 M` [COOPER: A Unified Model for Cooperative Perception and Reasoning in Spatial Intelligence](https://arxiv.org/abs/2512.04563) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41394)
- `2025-11 M` [LAST: LeArning to Think in Space and Time for Generalist Vision-Language Models](https://arxiv.org/abs/2511.19261)
- `2025-11 M` [Scaling Spatial Intelligence with Multimodal Foundation Models](https://arxiv.org/abs/2511.13719) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Cai_Scaling_Spatial_Intelligence_with_Multimodal_Foundation_Models_CVPR_2026_paper.html) · [Code](https://github.com/OpenSenseNova/SenseNova-SI)
- `2025-11 B+M` **VST-P / VST-R** · [Visual Spatial Tuning](https://arxiv.org/abs/2511.05491) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7020.pdf)
- `2025-11 M` [SIMS-V: Simulated Instruction-Tuning for Spatial Video Understanding](https://arxiv.org/abs/2511.04668) · [Project](https://ellisbrown.github.io/sims-v)
- `2025-11 B` [ProcWorld: Benchmarking Large Model Planning in Reachability-Constrained Environments](https://aclanthology.org/2025.emnlp-main.635/) · EMNLP 2025
- `2025-10 M` [GRAID: Enhancing Spatial Reasoning of VLMs Through High-Fidelity Data Generation](https://arxiv.org/abs/2510.22118) · [Code](https://github.com/KE7/graid) · [Project](https://ke7.github.io/graid)
- `2025-10 M` [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) · [ICLR 2026](https://openreview.net/forum?id=KtrFXlvgrK) · [Code](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder)
- `2025-10 M` [Spatial-ViLT: Enhancing Visual Spatial Reasoning through Multi-Task Learning](https://arxiv.org/abs/2510.03441)
- `2025-09 M` [Visual Jigsaw Post-Training Improves MLLMs](https://arxiv.org/abs/2509.25190) · [ICLR 2026](https://openreview.net/forum?id=tBf2SUzfZw) · [Code](https://github.com/penghao-wu/visual_jigsaw) · [Project](https://penghao-wu.github.io/visual_jigsaw)
- `2025-08 M` [TinyGiantVLM: A Lightweight Vision-Language Architecture for Spatial Reasoning under Resource Constraints](https://arxiv.org/abs/2508.17595)
- `2025-07 M` [Enhancing Spatial Reasoning through Visual and Textual Thinking](https://arxiv.org/abs/2507.20529) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i28.39514)
- `2025-07 B+M` [M2-Reasoning: Empowering MLLMs with Unified General and Spatial Reasoning](https://arxiv.org/abs/2507.08306)
- `2025-07 M` [Testing Spatial Intuitions of Humans and Large Language and Multimodal Models in Analogies](https://aclanthology.org/2025.analogyangle-1.9/) · ACL AnalogyANGLE 2025
- `2025-07 M` [FORG3D: Flexible Object Rendering for Generating Vision-Language Spatial Reasoning Data from 3D Scenes](https://aclanthology.org/2025.acl-demo.36/) · ACL Demo 2025 · [Code](https://github.com/compling-wat/FORG3D)
- `2025-06 M` [Enhancing Spatial Reasoning in Multimodal Large Language Models through Reasoning-based Segmentation](https://arxiv.org/abs/2506.23120) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/2398)
- `2025-06 B` [InternSpatial: A Comprehensive Dataset for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2506.18385) · **InternSpatial-Bench** · [ICLR 2026](https://openreview.net/forum?id=L6bEitSMeu)
- `2025-06 M` [SpatialLM: Training Large Language Models for Structured Indoor Modeling](https://arxiv.org/abs/2506.07491) · [NeurIPS 2025](https://openreview.net/forum?id=u1lNQH5upa)
- `2025-05 B+M` **ViCA / ViCA-322K** · [Visuospatial Cognitive Assistant](https://arxiv.org/abs/2505.12312)
- `2025-05 M` [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) · [Code](https://github.com/dktpt44/ChatMap) · [Project](https://dktpt44.github.io/LV-GPT)
- `2025-04 M` [SpaRE: Enhancing Spatial Reasoning in Vision-Language Models with Synthetic Data](https://arxiv.org/abs/2504.20648) · [ACL 2025](https://aclanthology.org/2025.acl-long.387/)
- `2025-04 M` [Scaling and Beyond: Advancing Spatial Reasoning in MLLMs Requires New Recipes](https://arxiv.org/abs/2504.15037)
- `2025-03 B+M` **SPAR / SPAR-Bench / SPAR-7M** · [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) · [NeurIPS 2025](https://openreview.net/forum?id=GzgPleFl8f) · [Code](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/)
- `2024-12 M` [CAD-GPT: Synthesising CAD Construction Sequence with Spatial Reasoning-Enhanced Multimodal LLMs](https://arxiv.org/abs/2412.19663) · [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32849)
- `2024-10 M` [Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning](https://arxiv.org/abs/2410.16162) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.217/) · [Code](https://github.com/YihongT/Sparkle)
- `2024-09 B` **SVAT** · [Can Vision Language Models Learn from Visual Demonstrations of Ambiguous Spatial Reasoning?](https://arxiv.org/abs/2409.17080) · [GitHub](https://github.com/groundlight/vlm-visual-demonstrations)

<details>
<summary>13 related papers</summary>

- `2026-11 M` [UNITE: Consolidating Embodied VLM Specialists via Shared-Anchor One-Bit Factorization](https://arxiv.org/abs/2611.20767)
- `2026-07 B+M` **ConVBench / ConVLM** · [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/abs/2607.21722)
- `2026-06 M` **RefRad2D** · [Scalable Training of Spatially Grounded 2D Vision-Language Models for Radiology](https://arxiv.org/abs/2606.20477) · MICCAI 2026†
- `2026-02 M` [Vision-aligned Latent Reasoning for Multi-modal Large Language Model](https://arxiv.org/abs/2602.04476) · [ICML 2026](https://openreview.net/forum?id=qmvoTiXSfG)
- `2025-12 B+M` [BabyVLM-V2: Toward Developmentally Grounded Pretraining and Benchmarking of Vision Foundation Models](https://arxiv.org/abs/2512.10932) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_BabyVLM-V2_Toward_Developmentally_Grounded_Pretraining_and_Benchmarking_of_Vision_Foundation_CVPR_2026_paper.html)
- `2025-05 M` **SKG2DATA** · [Spatial Knowledge Graph-Guided Multimodal Synthesis](https://arxiv.org/abs/2505.22633) · [Code](https://github.com/zjunlp/Knowledge2Data)
- `2025-05 M` [DC-Scene: Data-Centric Learning for 3D Scene Understanding](https://arxiv.org/abs/2505.15232) · [Code](https://github.com/AIGeeksGroup/DC-Scene)
- `2025-03 B+M` [PiSA: A Self-Augmented Data Engine and Training Strategy for 3D Understanding with Large Models](https://arxiv.org/abs/2503.10529) · **PiSA-Bench** · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/186)
- `2025-01 B+M` [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411) · **PhysAgent** · [ICLR 2025](https://openreview.net/forum?id=2025-Oral--3-e73f2549) · [Data](https://huggingface.co/datasets/USC-GVL/PhysBench)
- `2024-12 M` [ProVision: Programmatically Scaling Vision-centric Instruction Data for Multimodal Language Models](https://arxiv.org/abs/2412.07012) · [Code](https://github.com/JieyuZ2/ProVision) · [Data](https://huggingface.co/datasets/Salesforce/ProVision-10M)
- `2024-11 M` [Learning to Reason Iteratively and Parallelly for Complex Visual Reasoning Scenarios](https://arxiv.org/abs/2411.13754) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f9668d223e713943634dce9c66e8f2c1-Abstract-Conference.html) · [Code](https://github.com/shantanuj/IPRM_Iterative_and_Parallel_Reasoning_Mechanism)
- `2024-11 M` [VLA-3D: A Dataset for 3D Semantic Scene Understanding and Navigation](https://arxiv.org/abs/2411.03540) · [Code](https://github.com/HaochenZ11/VLA-3D)
- `2024-07 B+M` [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.1072/) · [Code](https://github.com/zwq2018/Multi-modal-Self-instruct) · [Data](https://huggingface.co/datasets/zwq2018/Multi-modal-Self-instruct)

</details>

[↑ Topic index](#topics)

<a id="topic-reward"></a>

#### Reinforcement learning · 70

- `2026-12 M` [Spatial Context Sensitivity after RLVR in Small Vision-Language Models](https://arxiv.org/abs/2612.32788)
- `2026-12 M` [SPARK: Path-Aware Experiential Self-Evolution for VLMs Spatiotemporal Reasoning](https://arxiv.org/abs/2612.03226) · [NeurIPS 2026](https://openreview.net/forum?id=dTAuerzEJF)
- `2026-11 M` [From Space to Math: Teaching MLLMs to Abstract Spatial Reasoning as Mathematics](https://arxiv.org/abs/2611.37699) · **MASIR**
- `2026-11 M` [Spatial-Zero: Self-Evolving Spatial Reasoning in Vision-Language Models from Zero Data](https://arxiv.org/abs/2611.30424) · [Code](https://github.com/YutongLi2024/Spatial-Zero)
- `2026-11 M` **FARON** · [Spatial Query Execution as Verifiable Rewards for Multi-step Spatial Reasoning](https://arxiv.org/abs/2611.26787)
- `2026-10 M` [Depth as Verifiable Geometric Feedback: Enhancing Spatial Reasoning in Multimodal Large Language Models](https://aclanthology.org/2026.findings-emnlp.2206/) · EMNLP Findings 2026
- `2026-09 M` [SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision--Language Models](https://arxiv.org/abs/2609.38716) · [Code](https://github.com/rafiibnsultan/SpatialCORE)
- `2026-09 M` [Unfold The World: Factorize 4D Properties in Reinforcing Spatial Reasoning](https://arxiv.org/abs/2609.03729) · **FactoSR** · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/73.pdf)
- `2026-08 M` [SCOUT: Unlocking Enhanced Spatial Reasoning via Structured Chain-of-Thought and Multi-Objective Process Reward](https://arxiv.org/abs/2608.12220)
- `2026-07 M` [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/abs/2607.22864) · [NeurIPS 2026](https://openreview.net/forum?id=YQbS1ro7SL)
- `2026-07 M` [LenGuard-GPC: Length Guarding with Guided-Prompt Consistency for Spatial Reasoning Reinforcement Learning](https://arxiv.org/abs/2607.17243)
- `2026-07 M` [MentalThink: Shaping Thoughts in Mental SVG World](https://arxiv.org/abs/2607.03530)
- `2026-07 M` [OmniView-Space: Reinforcing Spatial Reasoning via Multi-Perspective Spatial Mapping](https://arxiv.org/abs/2607.00881)
- `2026-06 M` **DR-MV3D** · [Dense Reward for Multi-View 3D Reasoning with Global Maps and Local Views](https://arxiv.org/abs/2606.23557) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9504.pdf)
- `2026-06 M` [Reinforcing Dual-Path Reasoning in Spatial Vision Language Models](https://arxiv.org/abs/2606.17539)
- `2026-06 M` [SVoT: State-aware Visualization-of-Thought for Spatial Reasoning via Reinforcement Learning](https://arxiv.org/abs/2606.11770) · [NeurIPS 2026](https://openreview.net/forum?id=iEEi07lQqo)
- `2026-06 M` [Active Exploring like a Pigeon: Reinforcing Spatial Reasoning via Agentic Vision-Language Models](https://arxiv.org/abs/2606.02459) · [ICML 2026](https://openreview.net/forum?id=pxN9ZXdBhV)
- `2026-05 M` [Self-Evolving Spatial Reasoning in Vision Language Models via Geometric Logic Consistency](https://arxiv.org/abs/2605.18162)
- `2026-04 M` [SpatialEvo: Self-Evolving Spatial Intelligence via Deterministic Geometric Environments](https://arxiv.org/abs/2604.14144)
- `2026-04 M` [Faithful GRPO: Improving Visual Spatial Reasoning in Multimodal Language Models via Constrained Policy Optimization](https://arxiv.org/abs/2604.08476)
- `2026-03 B+M` [Ego to World: Collaborative Spatial Reasoning in Embodied Systems via Reinforcement Learning](https://arxiv.org/abs/2603.14811)
- `2026-03 M` [Perception-Aware Multimodal Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2603.06985)
- `2026-03 M` [3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding](https://arxiv.org/abs/2603.04976) · [ICML 2026](https://openreview.net/forum?id=t6h8LhOupF)
- `2026-03 M` [ACE-Brain-0: Spatial Intelligence as a Shared Scaffold for Universal Embodiments](https://arxiv.org/abs/2603.03198) · [GitHub](https://github.com/DAXIAORobotics/ACE-Brain-0)
- `2026-02 B+M` [PanoEnv: Exploring 3D Spatial Intelligence in Panoramic Environments with Reinforcement Learning](https://arxiv.org/abs/2602.21992) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_PanoEnv_Exploring_3D_Spatial_Intelligence_in_Panoramic_Environments_with_Reinforcement_CVPR_2026_paper.html)
- `2026-01 M` [CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning](https://arxiv.org/abs/2602.00181)
- `2026-01 M` [RSGround-R1: Rethinking Remote Sensing Visual Grounding through Spatial Reasoning](https://arxiv.org/abs/2601.21634)
- `2026-01 M` [Smooth Operator: Smooth Verifiable Reward Activates Spatial Reasoning Ability of Vision-Language Model](https://arxiv.org/abs/2601.07695) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1660/)
- `2025-12 M` [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://arxiv.org/abs/2512.04069) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_SpaceTools_Tool-Augmented_Spatial_Reasoning_via_Double_Interactive_RL_CVPR_2026_paper.html) · [Code](https://github.com/spacetools/SpaceTools) · [Project](https://spacetools.github.io)
- `2025-11 M` [SpatialThinker: Reinforcing Scene Graph-Grounded Spatial Reasoning via Dense Rewards](https://arxiv.org/abs/2511.07403)
- `2025-11 M` [Actial: Activate Spatial Reasoning Ability of Multimodal Large Language Models](https://arxiv.org/abs/2511.01618) · [NeurIPS 2025](https://openreview.net/forum?id=jquTBzt3Av)
- `2025-10 M` [Spatial-SSRL: Enhancing Spatial Understanding via Self-Supervised Reinforcement Learning](https://arxiv.org/abs/2510.27606) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Liu_Spatial-SSRL_Enhancing_Spatial_Understanding_via_Self-Supervised_Reinforcement_Learning_CVPR_2026_paper.html) · [Code](https://github.com/InternLM/Spatial-SSRL)
- `2025-10 M` [Spatial Preference Rewarding for MLLMs Spatial Understanding](https://arxiv.org/abs/2510.14374) · [ICCV 2025](https://iccv.thecvf.com/virtual/2025/poster/1662) · [Code](https://github.com/hanqiu-hq/SPR)
- `2025-10 M` [Video-STR: Reinforcing MLLMs in Video Spatio-Temporal Reasoning with Relation Graph](https://arxiv.org/abs/2510.10976)
- `2025-09 M` [VideoAnchor: Reinforcing Subspace-Structured Visual Cues for Coherent Visual-Spatial Reasoning](https://arxiv.org/abs/2509.25151) · [ICLR 2026](https://openreview.net/forum?id=2JLPQbHABc) · [Code](https://github.com/feufhd/VideoAnchor)
- `2025-08 M` [Enhancing Vision-Language Model Training with Reinforcement Learning in Synthetic Worlds for Real-World Success](https://arxiv.org/abs/2508.04280)
- `2025-07 M` [Enhancing Spatial Reasoning in Vision-Language Models via Chain-of-Thought Prompting and Reinforcement Learning](https://arxiv.org/abs/2507.13362) · [Code](https://github.com/Yvonne511/spatial-vlm-investigator)
- `2025-06 M` **SpatialReasoner-R1** · [Fine-Grained Preference Optimization Improves Spatial Reasoning in VLMs](https://arxiv.org/abs/2506.21656) · [NeurIPS 2025](https://openreview.net/forum?id=L9vV3wVC72)
- `2025-06 M` [Scene-R1: Video-Grounded Large Language Models for 3D Scene Reasoning with Lightweight Annotations](https://arxiv.org/abs/2506.17545) · [Code](https://github.com/819346675/Scene-R1)
- `2025-06 M` **VILASR** · [Reinforcing Spatial Reasoning in Vision-Language Models with Interwoven Thinking and Visual Drawing](https://arxiv.org/abs/2506.09965) · [NeurIPS 2025](https://openreview.net/forum?id=yyWeSAsOhs)
- `2025-06 M` [SVQA-R1: Reinforcing Spatial Reasoning in MLLMs via View-Consistent Reward Optimization](https://arxiv.org/abs/2506.01371)
- `2025-05 M` [STAR-R1: Spatial TrAnsformation Reasoning by Reinforcing Multimodal LLMs](https://arxiv.org/abs/2505.15804) · [GitHub](https://github.com/zongzhao23/STAR-R1)
- `2025-04 M` [Embodied-R: Collaborative Framework for Activating Embodied Spatial Reasoning in Foundation Models via Reinforcement Learning](https://arxiv.org/abs/2504.12680) · [ACM MM 2025](https://doi.org/10.1145/3746027.3755703)
- `2025-04 M` [SpaceR: Reinforcing MLLMs in Video Spatial Reasoning](https://arxiv.org/abs/2504.01805) · [Code](https://github.com/OuyangKun10/SpaceR)
- `2025-04 M` [Improved Visual-Spatial Reasoning via R1-Zero-Like Training](https://arxiv.org/abs/2504.00883)
- `2025-03 M` [MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse](https://arxiv.org/abs/2503.18470) · [ICLR 2026](https://openreview.net/forum?id=EdQzLC0Zra) · [Code](https://github.com/PzySeere/MetaSpatial)
- `2025-03 B+M` **ST-Think / ST-R1 / Ego-ST Bench** · [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) · [WACV 2026](https://wacv.thecvf.com/virtual/2026/poster/792) · [Code](https://github.com/WPR001/Ego-ST)
- `2025-01 M` [RLS3: RL-Based Synthetic Sample Selection to Enhance Spatial Reasoning in Vision-Language Models for Indoor Autonomous Perception](https://arxiv.org/abs/2501.18880)

<details>
<summary>22 related papers</summary>

- `2026-12 M` [RuleZero: Rule-First Self-Play for Visual Reasoning](https://arxiv.org/abs/2612.23921)
- `2026-12 B+M` [RoboProgress: Dense Reward Prediction with Spatio-Temporal Reasoning](https://arxiv.org/abs/2612.10013) · **RoboProgBench**
- `2026-11 M` [Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters](https://arxiv.org/abs/2612.00442)
- `2026-11 M` [Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER](https://arxiv.org/abs/2611.10552) · [NeurIPS 2026](https://openreview.net/forum?id=Ux4SAiuLgN) · [Code](https://github.com/minhngh/Tiger)
- `2026-08 M` [Annotations as Rollouts: Efficient and Scalable Reinforcement Learning for Video MLLMs](https://arxiv.org/abs/2608.20492) · **OraRL**
- `2026-05 B+M` **CRPO / DyBench** · [Learning Spatiotemporal Sensitivity in Video LLMs via Counterfactual Reinforcement Learning](https://arxiv.org/abs/2605.21988) · [GitHub](https://github.com/ddz16/crpo.github.io) · [Project](https://ddz16.github.io/crpo.github.io)
- `2026-05 M` [Leveraging Latent Visual Reasoning in Silence](https://arxiv.org/abs/2605.18641) · [NeurIPS 2026](https://openreview.net/forum?id=UWAxka38jg) · [Code](https://github.com/ddydyd32/silent-lvr)
- `2026-05 M` [CaC: Advancing Video Reward Models via Hierarchical Spatiotemporal Concentrating](https://arxiv.org/abs/2605.11723) · [NeurIPS 2026](https://openreview.net/forum?id=K18iJJE8cU)
- `2026-04 M` [Reinforcing 3D Understanding in Point-VLMs via Geometric Reward Credit Assignment](https://arxiv.org/abs/2604.21160)
- `2026-04 M` [OmniVLA-RL: A Vision-Language-Action Model with Spatial Understanding and Online RL](https://arxiv.org/abs/2604.17706)
- `2026-04 M` [Vero: An Open RL Recipe for General Visual Reasoning](https://arxiv.org/abs/2604.04917)
- `2026-04 M` [STRIVE: Structured Spatiotemporal Exploration for Reinforcement Learning in Video Question Answering](https://arxiv.org/abs/2604.01824)
- `2026-03 M` [Pixelis: Reasoning in Pixels, from Seeing to Acting](https://arxiv.org/abs/2603.25091)
- `2026-02 M` [RL-RIG: A Generative Spatial Reasoner via Intrinsic Reflection](https://arxiv.org/abs/2602.19974)
- `2026-02 B+M` [SpatialReward: Bridging the Perception Gap in Online RL for Image Editing via Explicit Spatial Reasoning](https://arxiv.org/abs/2602.07458) · **MultiEditReward-Bench** · [ICML 2026](https://openreview.net/forum?id=kdKSU8ULh9)
- `2025-12 M` [VideoCuRL: Video Curriculum Reinforcement Learning with Orthogonal Difficulty Decomposition](https://arxiv.org/abs/2601.00887) · [ACL 2026](https://aclanthology.org/2026.acl-long.953/)
- `2025-10 M` [RewardMap: Tackling Sparse Rewards in Fine-grained Visual Reasoning via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2510.02240) · [ICLR 2026](https://openreview.net/forum?id=iRVbPxHNrX) · [Code](https://github.com/fscdc/RewardMap) · [Project](https://fscdc.github.io/RewardMap)
- `2025-08 M` [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i25.39178) · [Code](https://github.com/bytedance/SIFThinker)
- `2025-07 M` [3D-R1: Enhancing Reasoning in 3D VLMs for Unified Scene Understanding](https://arxiv.org/abs/2507.23478) · [Code](https://github.com/AIGeeksGroup/3D-R1) · [Project](https://aigeeksgroup.github.io/3D-R1)
- `2025-05 M` **ViGoRL** · [Grounded Reinforcement Learning for Visual Reasoning](https://arxiv.org/abs/2505.23678) · [NeurIPS 2025](https://openreview.net/forum?id=1amnhVRQ3l)
- `2025-03 M` [Video-R1: Reinforcing Video Reasoning in MLLMs](https://arxiv.org/abs/2503.21776) · [NeurIPS 2025](https://openreview.net/forum?id=a2JTVVvcEl) · [Code](https://github.com/tulerfeng/Video-R1)
- `2025-03 M` [PRISM: Preference Refinement via Implicit Scene Modeling for 3D Vision-Language Preference-Based Reinforcement Learning](https://arxiv.org/abs/2503.10177)

</details>

[↑ Topic index](#topics)

<a id="topic-distillation"></a>

#### Distillation · 15

- `2026-12 M` [GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning](https://arxiv.org/abs/2612.05871)
- `2026-12 M` [Latent Spatial Reasoning: Building Innate 3D Awareness via Latent-Space Distillation](https://openreview.net/forum?id=GYKRmOVktq) · NeurIPS 2026
- `2026-11 B+M` [CST-Bench: Benchmarking Counterfactual Spatial Transition Reasoning with Causal Transition On-Policy Self-Distillation](https://arxiv.org/abs/2611.07541) · **CT-OPSD**
- `2026-10 M` **GPD** · [Distilling Routed 3D Privilege for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12355) · [Code](https://github.com/ZJU-REAL/GPD)
- `2026-10 M` [SpatialOPSD: Self-Distilling Spatial Intelligence from Verified Coding Agent Traces](https://arxiv.org/abs/2610.11366)
- `2026-09 M` [Spatial-OPSD: Self-Improving Spatial Reasoning via Label-Free Self-Distillation](https://arxiv.org/abs/2609.37055) · [Code](https://github.com/vermouth599/Spatial-OPSD)
- `2026-08 M` **MVRD** · [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) · [NeurIPS 2026](https://openreview.net/forum?id=VZx7BlptSD) · [Code](https://github.com/kietngt00/MVRD)
- `2026-07 M` [PseudoGD: Enhancing Spatial Reasoning in Vision-Language Models through Pseudo Geometric Knowledge Distillation](https://aclanthology.org/2026.findings-acl.1539/) · ACL Findings 2026
- `2026-05 M` [Distilling 3D Spatial Reasoning into a Lightweight Vision-Language Model with CoT](https://arxiv.org/abs/2605.09719)
- `2026-04 B+M` [World2VLM: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning](https://arxiv.org/abs/2604.26934) · [Code](https://github.com/WanyueZhang-ai/World2VLM) · [Data](https://huggingface.co/datasets/WanyueZhang/World2VLM)
- `2025-10 M` [SpatialTraceGen: High-Fidelity Traces for Efficient VLM Spatial Reasoning Distillation](https://arxiv.org/abs/2511.00054)
- `2025-06 M` [3D-Aware Vision-Language Models Fine-Tuning with Geometric Distillation](https://arxiv.org/abs/2506.09883) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.562/)

<details>
<summary>3 related papers</summary>

- `2026-12 M` [Look Where You Reason: Reasoning-Guided Spatial Grounding for Distilling Reasoning Segmentation Models](https://arxiv.org/abs/2612.29883)
- `2026-07 M` [Distill What RGB Can Recover: Privileged 3D Evidence for RGB-Only Vision-Language Models](https://arxiv.org/abs/2608.00110)
- `2026-05 M` **APEIRIA** · [Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs](https://arxiv.org/abs/2606.01215) · [ICML 2026](https://openreview.net/forum?id=Q3M37WtXsW) · [Code](https://github.com/oceanflowlab/APEIRIA)

</details>

[↑ Topic index](#topics)

<a id="topic-tools"></a>

#### Prompting, search and tools · 110

- `2026-12 M` [Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos](https://arxiv.org/abs/2612.39166)
- `2026-12 M` [RayCode: Thinking with Rays for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2612.37097)
- `2026-12 M` [CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent](https://arxiv.org/abs/2612.20859) · [Code](https://github.com/fhfjsd1/CogSpace)
- `2026-12 B+M` [HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2612.13006) · **RefS-Bench**
- `2026-12 M` **SCoRE** · [Hit or Miss? Synthetic In-Context Demonstrations for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.07901) · [Code](https://github.com/lavi-unibg/synthetic-in-context-learning)
- `2026-12 M` [UrbanAtlas: An Agentic Vision-Language Model for Spatio-Temporal Reasoning in Dynamic Urban Sensing](https://arxiv.org/abs/2612.07530)
- `2026-12 M` [SpatialDarwin: Harness Evolution for Spatial Reasoning](https://arxiv.org/abs/2612.04338)
- `2026-12 M` [SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents](https://arxiv.org/abs/2612.02447) · [Code](https://github.com/cvlab-kaist/SpatialPaw) · [Project](https://cvlab-kaist.github.io/SpatialPaw)
- `2026-11 M` [World As a Program: Programmable Spatial Reasoning for Multimodal LLMs](https://arxiv.org/abs/2611.40532)
- `2026-11 M` [SpatialCraft: Evolving Procedural Intelligence from Experience and Skills for Spatial Reasoning Agents](https://arxiv.org/abs/2611.31475)
- `2026-11 M` **LatentParse** · [Parsing Visual Latents for Multimodal Spatial Reasoning](https://arxiv.org/abs/2611.31021) · [Code](https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse)
- `2026-11 M` [Space-X: Self-Evolving Spatial Agents Weaving Clues into Evidence Chains](https://arxiv.org/abs/2611.24004)
- `2026-11 M` [SpaceMCP: Vision Language Model Spatial Reasoning via Model Context Protocol](https://arxiv.org/abs/2611.15680)
- `2026-11 M` [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) · [NeurIPS 2026](https://openreview.net/forum?id=L6id31iRwA) · [Code](https://github.com/tmlr-group/Spatial-Harness)
- `2026-11 M` [WorldMind: Test-Time Scaling for Visual Spatial Reasoning through Latent World Simulation](https://arxiv.org/abs/2611.10151)
- `2026-10 M` [Parse Before You Execute: Efficient Tool-Integrated Spatial Reasoning Agents with Executable Primitives](https://arxiv.org/abs/2610.41389) · **PEPS**
- `2026-10 B+M` [VoxProg: 3D Spatial Reasoning through Voxel Programming](https://arxiv.org/abs/2610.30127) · **VoxProg-Bench**
- `2026-10 M` [S-Agent 2.0: Spatial Reasoning with a General Coding Agent](https://arxiv.org/abs/2610.28354)
- `2026-10 M` [MJev-Spatial: System One Spatial Intelligence via Native Attention Matching](https://arxiv.org/abs/2610.22276) · [Code](https://github.com/Fr0zenCrane/MJev-Spatial)
- `2026-10 M` [DeSpatial: The devil of Agentic Spatial Reasoning Lies in 3D Itself](https://arxiv.org/abs/2610.20990)
- `2026-10 M` [Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence](https://arxiv.org/abs/2610.20312) · **HiMeco**
- `2026-10 M` [Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes](https://arxiv.org/abs/2610.18356) · [NeurIPS 2026](https://openreview.net/forum?id=ls2ORqqsqZ) · [Code](https://github.com/AMAP-ML/Urbex)
- `2026-10 M` [EvoSpatial: Experience-Driven Skill and Tool Evolution for Spatial Reasoning Agents](https://arxiv.org/abs/2610.16679)
- `2026-10 M` [ReTAC: Residual Test-Time Agentic Computation for Video Spatial Reasoning](https://arxiv.org/abs/2610.16315)
- `2026-10 M` [SpatialASM: Internalizing Active Mentalization for Spatial Reasoning](https://arxiv.org/abs/2610.13832)
- `2026-10 M` [Agentic AI with Structured CoT for Enhancing AI's Spatial Intelligence: Visualization and Reasoning of Rotation](https://arxiv.org/abs/2610.04188)
- `2026-10 M` [Improving Allocentric Spatial Reasoning of VLMs via Perspective-conditional Prompt-based Contrastive Decoding](https://aclanthology.org/2026.findings-emnlp.1037/) · EMNLP Findings 2026
- `2026-09 M` [SpatialSkill: Self-Evolving Skills for Cross-View Spatial Reasoning](https://arxiv.org/abs/2609.34124) · [Code](https://github.com/vindahi/SpatialSkill)
- `2026-09 M` [SpatialSpeak: QA-Native Reconstruction with Local and Global Context for Spatial Chain-of-Thought Reasoning](https://arxiv.org/abs/2609.33616) · [GitHub](https://github.com/yangcaoai/SpatialSpeak-VLM) · [Project](https://yangcaoai.github.io/SpatialSpeak)
- `2026-09 M` [SphMind: Towards Robust, Training-Free VLM-based Spatial Reasoning with a 360 Camera](https://arxiv.org/abs/2609.33462) · [NeurIPS 2026](https://openreview.net/forum?id=85idnnCtik) · [Project](https://empactlab.github.io/SphMind-NeurIPS-2026)
- `2026-09 M` [CityToolVQA: Tool-Augmented Visual Question Answering for 3D Spatial Cognition in Urban Low-Altitude Environments](https://arxiv.org/abs/2609.32427)
- `2026-09 M` [Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models](https://arxiv.org/abs/2609.29073)
- `2026-09 M` [INTCORT: Training-Free Spatial Reasoning Enhancement for Vision-Language Models via Input Transformations and Confidence Routing](https://arxiv.org/abs/2609.24813)
- `2026-09 M` [GraFT: A Training-Free Framework for Spatial Reasoning in Multimodal Large Language Models via 3D Scene Graphs](https://arxiv.org/abs/2609.03892)
- `2026-08 M` [Improving Spatial-Temporal Reasoning in Video-Language Models with Structured Video Prompting](https://arxiv.org/abs/2608.28666)
- `2026-08 M` [Is Visual Prompting All You Need? Studying VLM Spatial Reasoning under Progressive Visual Scaffolds](https://arxiv.org/abs/2608.21170) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.2397/)
- `2026-08 M` **NeSy-Spatial** · [Self-Evolving Neuro-Symbolic Skills for Tool-Augmented Spatial Reasoning](https://arxiv.org/abs/2608.07955)
- `2026-08 M` [Trace, Verify, and Correct: A Training-Free Framework for Spatial Reasoning in Multimodal LLMs](https://arxiv.org/abs/2608.04759)
- `2026-07 B+M` [SpatialCLI: Learning to Reason With Spatial Tools, Then Without Them](https://arxiv.org/abs/2607.27703) · **SpatialCLI-Bench**
- `2026-07 M` [When Depth Is Better Told Than Shown: Depth-Ordinal Prompting for Vision-Language Spatial Reasoning](https://arxiv.org/abs/2607.11173)
- `2026-07 M` [GRASP: Awakening Latent Spatial Reasoning in LVLMs via Training-free Geometric Rectification](https://openreview.net/forum?id=U7ZEioVmGC) · ICML 2026
- `2026-06 M` [Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning](https://arxiv.org/abs/2606.31645) · **RoboSpatialBrain** · [Code](https://github.com/YuxiangXie2003/RoboSpatialBrain)
- `2026-06 B` [SATURN: Symbolic Spatial Reasoning for Multi-Perspective Grounding](https://arxiv.org/abs/2606.22694) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2475/)
- `2026-06 M` [S-Agent: Spatial Tool-Use Elicits Reasoning for Spatial Intelligence](https://arxiv.org/abs/2606.20515) · [GitHub](https://github.com/Ropedia/S-Agent) · [Project](https://Ropedia.github.io/S-Agent)
- `2026-06 M` [PROSE: Training-Free Egocentric Scene Registration with Vision-Language Models](https://arxiv.org/abs/2606.16569) · CoRL 2026†
- `2026-06 M` [SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning](https://arxiv.org/abs/2606.13673) · [NeurIPS 2026](https://openreview.net/forum?id=tHCYfFr3sR)
- `2026-06 M` [Perceive, Interact, Reason: Building Tool-Augmented Visual Agents for Spatial Reasoning](https://arxiv.org/abs/2606.12830) · [NeurIPS 2026](https://openreview.net/forum?id=BlPie2QVxk)
- `2026-06 M` [AlloSpatial: Agentic Harness Framework for Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2606.08952) · [NeurIPS 2026](https://openreview.net/forum?id=Gu9oMaNyKv)
- `2026-06 M` [Skill-3D: Evolving Scene-Aware Skills for Agentic 3D Spatial Reasoning](https://arxiv.org/abs/2606.07436) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.203/)
- `2026-06 M` [Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators](https://arxiv.org/abs/2606.06476) · **Astra** · [NeurIPS 2026](https://openreview.net/forum?id=wYAS2pbniI) · [GitHub](https://github.com/ZCMax/Thinking-With-Imagination) · [Project](https://zcmax.github.io/projects/Thinking-With-Imagination)
- `2026-05 M` [ProSR: Process-Shaped Spatial Reasoning for Reliable Chain-of-Thought in VLMs](https://arxiv.org/abs/2605.25524)
- `2026-05 M` [SPATIOROUTE: Dynamic Prompt Routing for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2605.18209)
- `2026-05 B+M` [Flame3D: Zero-shot Compositional Reasoning of 3D Scenes with Agentic Language Models](https://arxiv.org/abs/2605.09218) · **Compose3D**
- `2026-04 M` [SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning](https://arxiv.org/abs/2604.21190) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9786.pdf) · [Code](https://github.com/CY-H1329/SpatiO) · [Project](https://cy-h1329.github.io/spatio)
- `2026-04 M` [LAST: Leveraging Tools as Hints to Enhance Spatial Reasoning for Multimodal Large Language Models](https://arxiv.org/abs/2604.09712)
- `2026-03 M` [World2Mind: Cognition Toolkit for Allocentric Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2603.09774)
- `2026-03 M` [Graph-of-Mark: Promote Spatial Reasoning in Multimodal Language Models with Graph-Based Visual Prompting](https://arxiv.org/abs/2603.06663) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40329)
- `2026-03 M` [pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2603.00905) · [ICLR 2026](https://openreview.net/forum?id=yv15C8ql24)
- `2026-02 M` [Keep it SymPL: Symbolic Projective Layout for Allocentric Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.19117) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Jang_Keep_it_SymPL_Symbolic_Projective_Layout_for_Allocentric_Spatial_Reasoning_CVPR_2026_paper.html)
- `2026-02 M` [When and How Much to Imagine: Adaptive Test-Time Scaling with World Models for Visual Spatial Reasoning](https://arxiv.org/abs/2602.08236) · **AVIC / AVIC-R** · [NeurIPS 2026](https://openreview.net/forum?id=2lkBbc7J7q)
- `2026-01 M` [Think3D: Thinking with Space for Spatial Reasoning](https://arxiv.org/abs/2601.13029) · [Code](https://github.com/zhangzaibin/spagent)
- `2026-01 M` [CoV: Chain-of-View Prompting for Spatial Reasoning](https://arxiv.org/abs/2601.05172) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1623/) · [Code](https://github.com/ziplab/CoV)
- `2025-12 M` [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934) · [ICLR 2026](https://openreview.net/forum?id=XCW1l9qcxy) · [Code](https://github.com/transductive-visualprogram/tvp) · [Project](https://transductive-visualprogram.github.io)
- `2025-12 M` [EagleVision: A Dual-Stage Framework with BEV-grounding-based Chain-of-Thought for Spatial Intelligence](https://arxiv.org/abs/2512.15160) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wan_EagleVision_A_Dual-Stage_Framework_with_BEV-grounding-based_Chain-of-Thought_for_Spatial_Intelligence_CVPR_2026_paper.html)
- `2025-12 M` [Tool-Augmented Spatiotemporal Reasoning for Streamlining Video Question Answering Task](https://arxiv.org/abs/2512.10359) · [NeurIPS 2025](https://openreview.net/forum?id=OFz4VDn0SO) · [Code](https://github.com/fansunqi/VideoTool)
- `2025-12 M` [Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling](https://arxiv.org/abs/2512.05809) · [Code](https://github.com/chandar-lab/visa-for-mindjourney)
- `2025-10 M` [A Multi-Modal Neuro-Symbolic Approach for Spatial Reasoning-Based Visual Grounding in Robotics](https://arxiv.org/abs/2510.27033)
- `2025-10 M` [Neuro-Symbolic Spatial Reasoning in Segmentation](https://arxiv.org/abs/2510.15841)
- `2025-10 M` [Prompt-Guided Spatial Understanding with RGB-D Transformers for Fine-Grained Object Relation Reasoning](https://arxiv.org/abs/2510.11996) · [ICCVW 2025](https://openaccess.thecvf.com/content/ICCV2025W/AICity/papers/Muturi_Prompt-Guided_Spatial_Understanding_with_RGB-D_Transformers_for_Fine-Grained_Object_Relation_ICCVW_2025_paper.pdf)
- `2025-09 M` [See&amp;Trek: Training-Free Spatial Prompting for Multimodal Large Language Model](https://arxiv.org/abs/2509.16087) · [NeurIPS 2025](https://openreview.net/forum?id=2exr4mlbx1)
- `2025-07 M` [MindJourney: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2507.12508) · [NeurIPS 2025](https://openreview.net/forum?id=L2W4wQsNkY) · [Code](https://github.com/UMass-Embodied-AGI/MindJourney) · [Project](https://umass-embodied-agi.github.io/MindJourney)
- `2025-07 M` [Warehouse Spatial Question Answering with LLM Agent](https://arxiv.org/abs/2507.10778) · [Code](https://github.com/hsiangwei0903/SpatialAgent)
- `2025-06 B` [MARBLE: An Agentic Benchmark for Spatial Reasoning and Visual Abstraction](https://arxiv.org/abs/2506.22992) · [NeurIPS 2026](https://openreview.net/forum?id=Ke4tOr2Cva)
- `2025-06 M` [Spatial Understanding from Videos: Structured Prompts Meet Simulation Data](https://arxiv.org/abs/2506.03642) · [NeurIPS 2025](https://openreview.net/forum?id=SBYCu5uJJf)
- `2025-05 M` [Visual Embodied Brain: Let Multimodal Large Language Models See, Think, and Control in Spaces](https://arxiv.org/abs/2506.00123)
- `2025-05 B+M` [Bridging the Dynamic Perception Gap: Training-Free Draft Chain-of-Thought for Dynamic Multimodal Spatial Reasoning](https://arxiv.org/abs/2505.16579) · **GRASSLAND / D2R** · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.349/) · [Data · GitHub](https://github.com/Cratileo/D2R)
- `2025-05 M` [SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models](https://arxiv.org/abs/2505.04911)
- `2025-03 M` [Beyond Semantics: Rediscovering Spatial Awareness in Vision-Language Models](https://arxiv.org/abs/2503.17349)
- `2025-03 B+M` [EmbodiedVSR: Dynamic Scene Graph-Guided Chain-of-Thought Reasoning for Visual Spatial Tasks](https://arxiv.org/abs/2503.11089) · **eSpatial-Benchmark**
- `2025-02 M` [Mitigating Hallucinations in Multimodal Spatial Relations through Constraint-Aware Prompting](https://arxiv.org/abs/2502.08317) · [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.192/)
- `2025-02 B` [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Marsili_Visual_Agentic_AI_for_Spatial_Reasoning_with_a_Dynamic_API_CVPR_2025_paper.html) · [Code](https://github.com/damianomarsili/VADAR) · [Project](https://glab-caltech.github.io/vadar)
- `2024-12 M` [Emma-X: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/abs/2412.11974) · [ACL 2025](https://aclanthology.org/2025.acl-long.695/) · [Code](https://github.com/declare-lab/Emma-X)
- `2024-11 M` [Grid-augmented vision: A simple yet effective approach for enhanced spatial understanding in multi-modal agents](https://arxiv.org/abs/2411.18270)
- `2024-09 B+M` **Q-Spatial Bench / SpatialPrompt** · [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.947/) · [Code](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench)

<details>
<summary>26 related papers</summary>

- `2026-11 M` [HeightProg: Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images](https://arxiv.org/abs/2611.38730) · **AltiBench** · [Code](https://github.com/Avalon-S/HeightProg) · [Project](https://avalon-s.github.io/HeightProg)
- `2026-10 M` [QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding](https://arxiv.org/abs/2611.01084) · [GitHub](https://github.com/jwliao1209/QVR3D)
- `2026-09 M` [Spatial Strategies, Not Actions: Vector-Quantized Geodesics as Tools for LLM-Driven Agents](https://arxiv.org/abs/2610.00613)
- `2026-09 M` **ReImaGin** · [Reasoning with Image Generation](https://arxiv.org/abs/2609.16409) · COLM 2026† · [Code](https://github.com/multimodal-ai-lab/reimagin)
- `2026-07 M` [ViewMind3D: Modular View-Aware Inference for Training-Free 3D-QA](https://arxiv.org/abs/2607.28442)
- `2026-07 B` [Beyond the Single Camera: Agentic Multi-View Reasoning in Sports Video Understanding](https://arxiv.org/abs/2607.11844) · **SportMV-Bench / SportMV-Agent**
- `2026-06 M` [Agentic Collaborative Cognition for Zero-Shot 3D Understanding](https://arxiv.org/abs/2606.24649) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4266.pdf) · [Project](https://zhangbo135.github.io/agentic-collaborative-cognition)
- `2026-06 M` [One Image is All You Need: Agentic One-Shot Image Generation via Text-Based World Models for Long-Tail Spatial Perception](https://arxiv.org/abs/2606.20764) · **WMGen-v1**
- `2026-04 B` [SurgCoT: Advancing Spatiotemporal Reasoning in Surgical Videos through a Chain-of-Thought Benchmark](https://arxiv.org/abs/2604.20319) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_SurgCoT_Advancing_Spatiotemporal_Reasoning_in_Surgical_Videos_through_a_Chain-of-Thought_CVPR_2026_paper.html) · [GitHub](https://github.com/CVI-SZU/SurgCoT)
- `2026-04 M` [3D-VCD: Hallucination Mitigation in 3D-LLM Embodied Agents through Visual Contrastive Decoding](https://arxiv.org/abs/2604.08645) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Ogunleye_3D-VCD_Hallucination_Mitigation_in_3D-LLM_Embodied_Agents_through_Visual_Contrastive_CVPR_2026_paper.html)
- `2026-04 M` [Think, Act, Build: An Agentic Framework with Vision Language Models for Zero-Shot 3D Visual Grounding](https://arxiv.org/abs/2604.00528) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.649/)
- `2026-02 M` [Spatial Chain-of-Thought: Bridging Understanding and Generation Models for Spatial Reasoning Generation](https://arxiv.org/abs/2602.11980)
- `2026-01 M` [OpenVoxel: Training-Free Grouping and Captioning Voxels for Open-Vocabulary 3D Scene Understanding](https://arxiv.org/abs/2601.09575) · [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_OpenVoxel_Training-Free_Grouping_and_Captioning_Voxels_for_Open-Vocabulary_3D_Scene_CVPR_2026_paper.html) · [Code](https://github.com/NVlabs/OpenVoxel) · [Project](https://peterjohnsonhuang.github.io/openvoxel-pages)
- `2025-11 M` [Adapt-As-You-Walk Through the Clouds: Training-Free Online Test-Time Adaptation of 3D Vision-Language Foundation Models](https://arxiv.org/abs/2511.15311) · **Uni-Adapter** · [AAAI 2026](https://doi.org/10.1609/aaai.v40i11.37888) · [Code](https://github.com/Mehran-TAM/Uni-Adapter) · [Project](https://mehran-tam.github.io/Uni-Adapter)
- `2025-10 M` [Enhancing Vision-Language Models for Autonomous Driving through Task-Specific Prompting and Spatial Reasoning](https://arxiv.org/abs/2510.24152) · [Code](https://github.com/wuaodi/UCAS-CSU-phase2)
- `2025-10 M` **ToolEQA** · [Multi-Step Reasoning for Embodied Question Answering via Tool Augmentation](https://arxiv.org/abs/2510.20310)
- `2025-09 M` [3D Aware Region Prompted Vision Language Model](https://arxiv.org/abs/2509.13317) · [ICLR 2026](https://openreview.net/forum?id=GTpf2NuwtR)
- `2025-09 M` [Mind Meets Space: Rethinking Agentic Spatial Intelligence from a Neuroscience-inspired Perspective](https://arxiv.org/abs/2509.09154)
- `2025-07 M` [ByDeWay: Boost Your multimodal LLM with DEpth prompting in a Training-Free Way](https://arxiv.org/abs/2507.08679)
- `2025-06 M` [GraphPad: Inference-Time 3D Scene Graph Updates for Embodied Question Answering](https://arxiv.org/abs/2506.01174)
- `2025-05 M` [Agentic 3D Scene Generation with Spatially Contextualized VLMs](https://arxiv.org/abs/2505.20129) · [Project](https://spatctxvlm.github.io/project_page)
- `2025-04 M` [MPDrive: Improving Spatial Understanding with Marker-Based Prompt Learning for Autonomous Driving](https://arxiv.org/abs/2504.00379) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhang_MPDrive_Improving_Spatial_Understanding_with_Marker-Based_Prompt_Learning_for_Autonomous_CVPR_2025_paper.html)
- `2025-03 M` [3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o](https://arxiv.org/abs/2503.13185)
- `2025-03 B+M` [Integrating Chain-of-Thought for Multimodal Alignment: A Study on 3D Vision-Language Learning](https://arxiv.org/abs/2503.06232) · **3D-CoT Benchmark** · [Data](https://huggingface.co/datasets/Battam/3D-CoT)
- `2025-02 M` [Language-to-Space Programming for Training-Free 3D Visual Grounding](https://arxiv.org/abs/2502.01401) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.191/)
- `2024-12 M` [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://arxiv.org/abs/2412.04455) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_Code-as-Monitor_Constraint-aware_Visual_Programming_for_Reactive_and_Proactive_Robotic_Failure_CVPR_2025_paper.html) · [Project](https://zhoues.github.io/Code-as-Monitor)

</details>

[↑ Topic index](#topics)

<a id="topic-compression"></a>

#### Token and frame efficiency · 33

- `2026-12 M` [PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning](https://arxiv.org/abs/2612.40503)
- `2026-12 M` [SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos](https://arxiv.org/abs/2612.26210) · [GitHub](https://github.com/Visionary-Laboratory/SceneCompiler) · [Project](https://visionary-laboratory.github.io/SceneCompiler)
- `2026-12 M` **Spatial-VCD** · [Smart Laziness Makes Efficient Spatial Intelligence: Exploring View Compensation for Spatial MLLMs](https://arxiv.org/abs/2612.19776)
- `2026-12 M` **GeoZip** · [Latent Geometry Compression for Spatially Intelligent Multimodal LLMs](https://arxiv.org/abs/2612.15037)
- `2026-12 M` [SMVP: Multi-View Visual Token Pruning for Accelerating Vision-Language Spatial Understanding](https://arxiv.org/abs/2612.06846) · [GitHub](https://github.com/fanyunfeng-bit/SMVP)
- `2026-11 M` [CORA: Geometry- and Question-Aware Token Pruning for Multi-View 3D Reasoning in VLMs](https://arxiv.org/abs/2611.39210)
- `2026-10 M` [Thinking from Above: Efficient Spatial Reasoning with Bird's-Eye-View Visual Tokens](https://arxiv.org/abs/2610.22700) · **Cambrian-BEV**
- `2026-10 M` [GeoGR: Spatial-Semantic Token Compression and Group Routing for Efficient 3D VLMs](https://arxiv.org/abs/2610.13035) · [Code](https://github.com/EIT-NLP/GeoGR)
- `2026-09 M` [CoVeR: Coverage-Based Token Pruning for Multi-View 3D Reasoning in VLMs](https://arxiv.org/abs/2609.08345) · [GitHub](https://github.com/humansensinglab/CoVeR) · [Project](https://humansensinglab.github.io/CoVeR)
- `2026-08 M` [HiSC: Hierarchical Spatial Clustering Token Compression for Efficient 3D Scene Understanding](https://arxiv.org/abs/2608.04610) · [ACM MM 2026](https://doi.org/10.1145/3767308.3835801) · [Code](https://github.com/elecreak/HiSC)
- `2026-08 M` [3DZip: Spatial-Aware Feature Diversity-Guided Token Compression for 3D Question Answering](https://arxiv.org/abs/2608.01185) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/10383.pdf) · [Code](https://github.com/cvsp-lab/3DZip) · [Project](https://cvsp-lab.github.io/3DZip)
- `2026-07 M` **ByDeWay-V2** · [Explainable and Resource-Efficient Spatial Reasoning in Multimodal LLMs for Decision-Critical Applications](https://arxiv.org/abs/2607.27145)
- `2026-07 M` [Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering](https://arxiv.org/abs/2607.04079)
- `2026-05 B+M` [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) · [NeurIPS 2026](https://openreview.net/forum?id=XyYCbuAP7m) · [Code](https://github.com/Ma-Potter/EventPrune)
- `2026-04 M` [Efficient Multimodal Spatial Reasoning via Dynamic and Asymmetric Routing](https://openreview.net/forum?id=BQASoLmREU) · ICLR 2026
- `2026-03 M` [SeGPruner: Semantic-Geometric Visual Token Pruner for 3D Question Answering](https://arxiv.org/abs/2603.29437)
- `2025-10 M` **MSSR** · [Pursuing Minimal Sufficiency in Spatial Reasoning](https://arxiv.org/abs/2510.16688) · [ICLR 2026](https://openreview.net/forum?id=bZAKJwyn1n) · [Code](https://github.com/gyj155/mssr)
- `2025-06 M` [Zero-shot 3D Question Answering via Voxel-based Dynamic Token Compression](https://openaccess.thecvf.com/content/CVPR2025/html/Huang_Zero-shot_3D_Question_Answering_via_Voxel-based_Dynamic_Token_Compression_CVPR_2025_paper.html) · CVPR 2025

<details>
<summary>15 related papers</summary>

- `2026-12 M` [From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs](https://arxiv.org/abs/2612.18487) · **Q3DPress** · [Code](https://github.com/qiaomu0516/Q3DPress) · [Project](https://qiaomu0516.github.io/Q3DPress)
- `2026-11 M` [ReMiC: Representation-Driven Token Pruning for 3D VLMs via Minimax Hierarchical Clustering](https://arxiv.org/abs/2611.28124)
- `2026-10 M` [3D-SceneQ: Empowering 3D LLM With Query-Guided Adaptive Pruning and Multi-Modal Feature Enhancement](https://arxiv.org/abs/2610.37202)
- `2026-10 M` [TP-JSCC: Efficient Token Pruning and Joint Source-Channel Coding for LVLMs-based 3D-VQA in Cloud-Edge Collaboration](https://arxiv.org/abs/2610.35489) · [GitHub](https://github.com/yuanhui0325/TP-JSCC)
- `2026-09 M` [SparseTalk - Sparsifying 3D Gaussian Language Fields for Efficient 3D Visual Question Answering](https://arxiv.org/abs/2609.15137)
- `2026-08 M` **MemTree3D** · [Memory Tree Guided Key Frame Querying for Efficient 3D Question Answering](https://arxiv.org/abs/2608.18009) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8982.pdf) · [GitHub](https://github.com/hsiangwei0903/MemTree3D)
- `2026-08 M` [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/abs/2608.13226) · [ECCV 2026](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9631.pdf) · [Code](https://github.com/Brucess/CoverPrune)
- `2026-06 M` [PruneGround: Plug-and-play Spatial Pruning for 3D Visual Grounding](https://arxiv.org/abs/2606.31148) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1578/) · [Code](https://github.com/leduckhai/PruneGround)
- `2026-04 M` [CAPruner: Conceptual-Adjacent Scene Graph Pruner for Enhancing 3D Spatial Reasoning of Large Language Models](https://arxiv.org/abs/2606.07529) · [ACL 2026](https://aclanthology.org/2026.acl-long.23/) · [Code](https://github.com/fz-zsl/CAPruner)
- `2026-04 M` [Efficient3D: A Unified Framework for Adaptive and Debiased Token Reduction in 3D MLLMs](https://arxiv.org/abs/2604.02689) · [CVPR Findings 2026](https://cvpr.thecvf.com/virtual/2026/poster/41382) · [Code](https://github.com/sol924/Efficient3D)
- `2026-03 M` [OmniVLN: Omnidirectional 3D Perception and Token-Efficient LLM Reasoning for Visual-Language Navigation across Air and Ground Platforms](https://arxiv.org/abs/2603.17351)
- `2026-03 M` [DepthCache: Depth-Guided Training-Free Visual Token Merging for Vision-Language-Action Model Inference](https://arxiv.org/abs/2603.10469)
- `2025-07 M` [Fast3D: Accelerating 3D Multi-modal Large Language Models for Efficient 3D Scene Understanding](https://arxiv.org/abs/2507.09334) · [ACM MM 2025](https://doi.org/10.1145/3746027.3755119) · [Code](https://github.com/wencan25/Fast3D)
- `2025-02 M` [DCFormer: Efficient 3D Vision-Language Modeling with Decomposed Convolutions](https://arxiv.org/abs/2502.05091) · [Code](https://github.com/mirthAI/DCFormer)
- `2024-10 M` [Spatial-Aware Efficient Projector for MLLMs via Multi-Layer Feature Aggregation](https://arxiv.org/abs/2410.10319)

</details>

[↑ Topic index](#topics)

<a id="contribute"></a>

## Citation and contributions

- **Cite the research.** Import [papers.bib](data/papers.bib) into a reference manager. Entries cite the indexed version, usually arXiv v1. Check the camera-ready metadata before submitting a manuscript.
- **Search offline.** Save [index.html](index.html) and open it in a browser. Filter by family, venue, code, year, topic, scope and role. The catalogue is embedded.
- **Help improve the list.** [Suggest a paper or correction](CONTRIBUTING.md) with the publication link and its spatial task. The [scope](docs/scope.md) and [search log](docs/queries.md) describe coverage. The latest arXiv v1 found is dated 24 December 2026. Preprints, renamed papers, partial proceedings coverage and approximate tags leave room for omissions and misclassification.

The layout draws on [Awesome Industrial Anomaly Detection](https://github.com/m-3lab/awesome-industrial-anomaly-detection). See also [Awesome Visual Spatial Reasoning](https://github.com/SIBench/Awesome-Visual-Spatial-Reasoning), [Awesome Spatial VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs), [Awesome 3D Spatial Reasoning](https://github.com/wufeim/awesome-3d-spatial-reasoning) and [Awesome Spatial Reasoning](https://github.com/arijitray1993/awesome-spatial-reasoning).

[↑ Contents](#top)

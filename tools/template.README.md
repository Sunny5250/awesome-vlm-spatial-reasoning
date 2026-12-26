<a id="top"></a>

# Awesome VLM Spatial Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

[![Papers](https://img.shields.io/badge/Papers-@@all@@-164766)](docs/all.md)
[![Benchmarks](https://img.shields.io/badge/Benchmarks-@@benchmarks@@-00796B)](docs/benchmarks.md)
[![Methods](https://img.shields.io/badge/Methods-@@methods@@-335BA5)](docs/methods.md)
[![With code](https://img.shields.io/badge/With_code-@@code@@-82448D)](docs/code.md)
[![Updated](https://img.shields.io/badge/Updated-2026--12--26-455A64)](docs/scope.md)

**English · [简体中文](README.zh-CN.md)**　|　[All papers by date](docs/all.md) · [Code](docs/code.md) · [Venues](docs/venues.md) · [CSV](data/papers.csv) · [BibTeX](data/papers.bib) · [Offline search](index.html)

A reading list for **spatial reasoning in vision-language models**. Explore how models estimate distances, connect different views, remember a room and plan actions from images, video or 3D observations.

**26 Jun 2024 – 26 Dec 2026** · @@core@@ core papers and @@related@@ related works. [@@benchmarks@@ benchmark papers](docs/benchmarks.md) and [@@methods@@ methods](docs/methods.md) overlap by @@both@@ papers. [@@analysis@@ surveys and analyses](docs/analysis.md) and [@@old@@ earlier foundations](docs/foundations.md) have separate reading lists.

**Start with a survey**　[Spatial understanding in LLMs and VLMs](https://aclanthology.org/2026.aacl-long.67/) · [Training data](https://arxiv.org/abs/2610.19108) · [Tasks, benchmarks and methods](https://arxiv.org/abs/2511.15722) · [All surveys](#topic-reviews)

## Contents

| Find a starting point | Explore the literature | Work with the data |
|---|---|---|
| [Methods with code](#methods) | [Latest papers](#latest) | [Datasets and scale](#datasets) |
| [Recommended benchmarks](#benchmarks) | [Conference highlights](#venues) | [All @@families@@ topics](#topics) |
| [Reading paths](#reading) | [Paper tree](#tree) · [Timeline](#timeline) | [Citation and contributions](#contribute) |

<a id="methods"></a>

## Methods with code

Select a **method** to read its paper or **Code** to inspect its implementation. Stars refer to the linked public repository. Rows follow first release month. The selection covers different mechanisms and computing requirements.

@@METHODS@@

[All @@code@@ papers with code](docs/code.md) · [@@mg@@ method profiles with implementation notes](docs/method-guide.md) · [All methods](docs/methods.md) · [↑ Contents](#top)

<a id="benchmarks"></a>

## Recommended benchmarks

Each row asks a different spatial question. Follow the benchmark name for the paper and [compare dataset sizes](#datasets) before choosing a protocol.

@@BENCHMARKS@@

[All @@benchmarks@@ benchmark papers](docs/benchmarks.md) · [@@bg@@ detailed profiles](docs/benchmark-guide.md) · [↑ Contents](#top)

<a id="latest"></a>

## Latest papers

Selected December 2026 releases. `B` benchmark · `M` method · `B+M` both · `A` analysis · `S` survey.

@@LATEST@@

[All December releases](docs/all.md#2026-12) · [2025](docs/all.md#2025-12) · [2024](docs/all.md#2024-12)

<a id="venues"></a>

## Conference highlights

[@@matched@@ papers by venue](docs/venues.md). Numbers count papers in this collection. † marks @@reported@@ venue labels based on author statements. Findings and satellite tracks have their own links. Each selection below links to the full event list.

@@VENUES@@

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
- **What is being counted?** Roles overlap for @@both@@ papers. Each paper has one catalogue entry. The counts measure papers, so a suite containing many tasks can still contribute just one.

</details>

<a id="datasets"></a>

## Datasets and scale

@@bg@@ benchmark profiles by first release year. Select a **scale** for the primary source. Counts may refer to a split, questions, scenes, tasks or episodes. Data links may contain only annotations or samples. Image access can require a separate license.

@@SETS@@

[All benchmark papers](docs/benchmarks.md) · [↑ Contents](#top)

<a id="topics"></a>

## Papers by topic

@@all@@ papers, each filed once under its main topic. Within each topic, core work comes first and related work is expandable. Both lists run newest first. Search the [multi-tag index](docs/all.md) for papers that span several topics.

`B` benchmark · `M` method · `B+M` both · `A` analysis · `S` survey · † author-reported venue

@@TOC@@

@@TOPICS@@

<a id="contribute"></a>

## Citation and contributions

- **Cite the research.** Import [papers.bib](data/papers.bib) into a reference manager. Entries cite the indexed version, usually arXiv v1. Check the camera-ready metadata before submitting a manuscript.
- **Search offline.** Save [index.html](index.html) and open it in a browser. Filter by family, venue, code, year, topic, scope and role. The catalogue is embedded.
- **Help improve the list.** [Suggest a paper or correction](CONTRIBUTING.md) with the publication link and its spatial task. The [scope](docs/scope.md) and [search log](docs/queries.md) describe coverage. The latest arXiv v1 found is dated 24 December 2026. Preprints, renamed papers, partial proceedings coverage and approximate tags leave room for omissions and misclassification.

The layout draws on [Awesome Industrial Anomaly Detection](https://github.com/m-3lab/awesome-industrial-anomaly-detection). See also [Awesome Visual Spatial Reasoning](https://github.com/SIBench/Awesome-Visual-Spatial-Reasoning), [Awesome Spatial VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs), [Awesome 3D Spatial Reasoning](https://github.com/wufeim/awesome-3d-spatial-reasoning) and [Awesome Spatial Reasoning](https://github.com/arijitray1993/awesome-spatial-reasoning).

[↑ Contents](#top)

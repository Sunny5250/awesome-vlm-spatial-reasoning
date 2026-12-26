# Awesome VLM Spatial Reasoning

**[中文导航](README.zh-CN.md) · [Benchmark guide](docs/benchmark-guide.md) · [Method guide](docs/method-guide.md) · [All papers](docs/all.md) · [CSV](data/papers.csv)**

Can a model point to a chair, tell which way it faces, then find it again after walking into another room? This collection follows those questions across images, multi-view observations, video, 3D scenes and interactive environments.

**26 Jun 2024 – 26 Dec 2026** · **@@all@@ papers** · **@@core@@ core** · **@@related@@ related** · Newest first

| I want to… | Start here | Dig deeper |
|---|---|---|
| Pick an evaluation | [@@bg@@ benchmark profiles](docs/benchmark-guide.md) with inputs, tasks and data | [@@benchmarks@@ evaluation papers](docs/benchmarks.md) |
| Compare approaches | [@@mg@@ method profiles](docs/method-guide.md) with mechanisms and dependencies | [@@methods@@ method papers](docs/methods.md) |
| Check whether a model uses the image | [Evidence and controls](#reading-a-result) | [@@analysis@@ analyses and reviews](docs/analysis.md) |
| Trace an idea | [@@old@@ earlier foundations](docs/foundations.md) | [Full timeline](docs/all.md) · [Search and inclusion](docs/scope.md) |

Download [index.html](index.html) and open the saved file in a browser for instant, offline filtering by year, author, topic, scope and role. All records are embedded. For a spreadsheet, use [papers.csv](data/papers.csv).

## Choose a benchmark by the evidence it requires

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

## Choose a method by what it stores or learns

| Family | Representative papers | Check before comparing |
|---|---|---|
| Geometry inside a streaming model | [Uspace](https://arxiv.org/abs/2612.41456) · [Stream3D-VLM](https://arxiv.org/abs/2606.06891) · [G²VLM](https://arxiv.org/abs/2511.21688) | Which model produces depth or pose? Is it trained jointly? |
| Compression across views | [PlanePruner](https://arxiv.org/abs/2612.40503) · [Spatial-VCD](https://arxiv.org/abs/2612.19776) · [SMVP](https://arxiv.org/abs/2612.06846) | Count source frames, encoder calls, external features and tokens separately. |
| Distillation | [SpatialOPSD](https://arxiv.org/abs/2610.11366) · [Spatial-OPSD](https://arxiv.org/abs/2609.37055) · [MVRD](https://arxiv.org/abs/2608.10864) | The two OPSD papers use different teachers. One uses coding-agent traces, the other privileged geometry. |
| Persistent state | [Spatial-TTT](https://arxiv.org/abs/2603.12255) · [VLM²](https://arxiv.org/abs/2511.20644) · [Cambrian-S](https://arxiv.org/abs/2511.04670) | What persists across frames? What resets between episodes? |
| Reward and supervision | [Spatial-SSRL](https://arxiv.org/abs/2510.27606) · [SpaceR](https://arxiv.org/abs/2504.01805) · [SPAR](https://arxiv.org/abs/2503.22976) | Distinguish reward signals, reference answers, synthetic data and geometry labels. |
| Coordinates and maps | [MindCube](https://arxiv.org/abs/2506.21458) · [SpatialReasoner](https://arxiv.org/abs/2504.20024) · [SpatialCoT](https://arxiv.org/abs/2501.10074) | Is the map supplied, predicted, learned or elicited by a prompt? |
| Spatial features | [Spatial-MLLM](https://arxiv.org/abs/2505.23747) · [Video-3D LLM](https://arxiv.org/abs/2412.00493) · [LLaVA-3D](https://arxiv.org/abs/2409.18125) | Distinguish RGB-only observations from depth, calibrated poses or point clouds. |

## Reading a result

- **Is the necessary evidence visible?** [ReVSI](https://arxiv.org/abs/2604.24300) provides frame-budget-specific variants. Track the question set as well as the number of frames.
- **Did vision contribute?** [Visual Credit Audit](https://arxiv.org/abs/2607.27069) distinguishes answer correctness, extra support from the image and response to relation changes.
- **Which capability improved?** Separate numeric estimates, configuration, temporal order and planning. [Thinking in Space](https://arxiv.org/abs/2412.14171) probes cognitive maps on relative distance. That result concerns a particular subtask.
- **What is being counted?** Roles overlap for @@both@@ papers. Each paper has one catalogue entry. The counts measure papers, so a suite containing many tasks can still contribute just one.

## Scope and contributions

This is a high-recall, evolving bibliography. It includes preprints. The newest indexed submission in this snapshot is dated 24 December 2026. Publication and indexing delays, renamed versions, incomplete venue coverage and automatic tagging can introduce gaps or errors. See [how we searched](docs/scope.md) and [how to add or correct an entry](CONTRIBUTING.md).

Other useful collections include [Awesome Visual Spatial Reasoning](https://github.com/SIBench/Awesome-Visual-Spatial-Reasoning), [Awesome Spatial VLMs](https://github.com/vulab-AI/Awesome-Spatial-VLMs), [Awesome 3D Spatial Reasoning](https://github.com/wufeim/awesome-3d-spatial-reasoning) and [Awesome Spatial Reasoning](https://github.com/arijitray1993/awesome-spatial-reasoning). Their links helped us discover papers. Please cite the original research when using it.

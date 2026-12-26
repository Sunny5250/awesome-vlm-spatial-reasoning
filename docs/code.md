# 代码

[Home](../README.md) · [中文](../README.zh-CN.md) · [导读](all.md) · [Search](../index.html)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) · [GitHub](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace)<br>
  在视觉编码阶段关联前后帧，同时完成在线三维重建与空间问答。
- [I-CVA: Identity-Initialized Cross-View Adaptation for Compact Multimodal Models](https://arxiv.org/abs/2612.30038) · [GitHub](https://github.com/tejas1794/icva)<br>
  逐个融合相邻视图，检验小模型跨视角匹配和推理时的稳定性。
- [CrossViewReasoner: Spatial Reasoning for Active Perception](https://arxiv.org/abs/2612.28172) · [GitHub](https://github.com/ZhongyaoTuo/CrossViewReasoner)<br>
  根据已有视图选择下一个观察位置，改进相对位姿估计和重建。
- [Fuse-to-Imagination: Geometrically Grounded Progressive Spatial Reasoning](https://arxiv.org/abs/2612.23932) · [GitHub](https://github.com/LittttleRed/fuse-to-imagination-code) · [Project](https://littttlered.github.io/fuse-to-imagination)<br>
  逐步拼合多个视图，再想象解题所需的新视角。
- [CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent](https://arxiv.org/abs/2612.20859) · [GitHub](https://github.com/fhfjsd1/CogSpace)<br>
  在交互式三维场景中记录物体的位置和尺度，供模型测量与推断。
- [From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs](https://arxiv.org/abs/2612.18487) · [GitHub](https://github.com/qiaomu0516/Q3DPress) · [Project](https://qiaomu0516.github.io/Q3DPress)<br>
  按物体的三维位置合并多个视图，比较压缩前后的视频空间判断。
- [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) · [GitHub](https://github.com/PolyU-VCLab/WorldGround3D) · [Project](https://polyu-vclab.github.io/WorldGround3D-page)<br>
  从单张照片中找出同时满足多条空间描述的目标并估计三维框。
- [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) · [GitHub](https://github.com/blinleaf/SpaVLA) · [Project](https://blinleaf.github.io/spavla)<br>
  改变物体和放置点的位置，让模型先解出空间指令再控制机械臂。
- [Hit or Miss? Synthetic In-Context Demonstrations for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.07901) · [GitHub](https://github.com/lavi-unibg/synthetic-in-context-learning)<br>
  比较不同合成示例能否帮助模型判断真实图像中的物体关系。
- [SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents](https://arxiv.org/abs/2612.02447) · [GitHub](https://github.com/cvlab-kaist/SpatialPaw) · [Project](https://cvlab-kaist.github.io/SpatialPaw)<br>
  由视觉模型选择对象和关键帧，交给几何工具计算位置与运动。

### 2026-11

- [AuditMap: Self-Auditing Spatial Video Agents with Persistent Map](https://arxiv.org/abs/2612.00260) · [GitHub](https://github.com/weixingW/AuditMap)<br>
  对照视频核查三维测量工具的参数，发现错误后重看并更新地图。
- [HeightProg: Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images](https://arxiv.org/abs/2611.38730) · [GitHub](https://github.com/Avalon-S/HeightProg) · [Project](https://avalon-s.github.io/HeightProg)<br>
  单独给视觉语言模型补充高度测量值，分辨高度估算与计算错误。
- [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) · [GitHub](https://github.com/MingchaoQi/Robo3D-VLM) · [Project](https://mingchaoqi.github.io/Robo3D-VLM)<br>
  用三维点依次表示操作对象、接触点、放置位置和移动路径。
- [GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351) · [GitHub](https://github.com/AllSpark-Research/GameAtlas) · [Project](https://allspark-research.github.io/GameAtlas)<br>
  对照游戏场景渲染图修改代码，检查场景布局等空间约束是否满足。
- [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) · [GitHub](https://github.com/dyfcalid/Lost-on-Campus) · [Project](https://dyfcalid.github.io/Lost-on-Campus)<br>
  在真实校园中预判前进后的视野，并在自身视角与全局坐标间定位。
- [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143) · [GitHub](https://github.com/rxjfighting/ROAM-Bench) · [Project](https://rxjfighting.github.io/ROAM-Bench)<br>
  边移动边搜集证据，核实房间与物体的方向、几何关系及位置变化。
- [Parsing Visual Latents for Multimodal Spatial Reasoning](https://arxiv.org/abs/2611.31021) · [GitHub](https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse)<br>
  解析视觉编码器中的几何特征，推断不同视图中物体的三维关系。
- [Spatial-Zero: Self-Evolving Spatial Reasoning in Vision-Language Models from Zero Data](https://arxiv.org/abs/2611.30424) · [GitHub](https://github.com/YutongLi2024/Spatial-Zero)<br>
  让模型自行生成训练题，学习距离、三维关系和视角转换。
- [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) · [GitHub](https://github.com/VITA-Group/VeriWorld) · [Data](https://huggingface.co/datasets/yanyanzheng96/VeriWorld)<br>
  在三维环境中执行空间操作，用程序验证动作是否达到目标。
- [Seeing Right, Writing Wrong: Where Short Chain-of-Thought Breaks Spatial VQA](https://arxiv.org/abs/2611.28665) · [GitHub](https://github.com/MING-ZCH/seeing-right-writing-wrong) · [Project](https://ming-zch.github.io/seeing-right-writing-wrong)<br>
  让模型先写出空间关系，再检查错误描述是否压过原图证据。
- [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) · [GitHub](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench)<br>
  预先给定空间条件，在视频播放中判断条件是否成立及成立时刻。
- [SpatialMind: Adaptive Multi-Level Geometric Fusion for Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2611.22415) · [GitHub](https://github.com/zhaosb-star/SpatialMind)<br>
  根据空间问题动态选择并融合不同层次的三维特征。
- [Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2611.14838) · [GitHub](https://github.com/zgazak/sophon)<br>
  去除物体、场景和纹理提示，用纯几何问题追踪空间信息流失的环节。
- [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/abs/2611.14060) · [GitHub](https://github.com/chen4study-hub/where-vlms-get-left-right)<br>
  单独镜像不同模块的位置编码，追查模型判断左右的依据。
- [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) · [GitHub](https://github.com/tmlr-group/Spatial-Harness)<br>
  将场景写成可执行的物理状态，用模拟结果验证空间推断。
- [They Can See It but Not Say It: Iterative Self Knowledge Re-expression in Visual Reasoning Relative Pose Identification](https://arxiv.org/abs/2611.10483) · [GitHub](https://github.com/astudentuser/Codes_of_SKR-ID)<br>
  用无标注图像对纠正选项偏差，改善跨视角相对位姿判断。
- [Discarded or Unreachable? Diagnosing and Repairing Spatial Relation Failure in Vision--Language Similarity](https://arxiv.org/abs/2611.05565) · [GitHub](https://github.com/mahdims/vl-spatial-moment)<br>
  逐步检查图文对比模型在何处丢失左右方向，用局部特征恢复关系。
- [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) · [GitHub](https://github.com/liuyifan22/FlowBench)<br>
  改变物体运动条件，比较直接观察结果与想象运动后果的差距。

### 2026-10

- [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/abs/2610.41651) · [GitHub](https://github.com/EvaYin-cloud/MIRA-Bench)<br>
  在有镜面的场景中区分实物与倒影，检查错误深度对判断的影响。
- [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639) · [GitHub](https://github.com/leduckhai/BedBench)<br>
  用三维物体的分色计数和组合判断，检查模型能否一致使用视觉事实。
- [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) · [GitHub](https://github.com/hku-sail/GeoUG) · [Project](https://yangr116.github.io/geoug-project-page)<br>
  对比训练时生成深度与新视角、推理时直接提供几何证据的效果。
- [Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?](https://arxiv.org/abs/2610.34149) · [GitHub](https://github.com/gtc-gh/SATE-Bench) · [Project](https://gtc-gh.github.io/SATE-Bench)<br>
  遇到人体遮挡时主动换角度观察，判断何时已有足够线索作答。
- [Think-Capture: Active 3D Geometry Acquisition for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.29232) · [GitHub](https://github.com/819346675/Think-Capture)<br>
  先找出问题涉及的物体，再按需补充几何信息以消除视角歧义。
- [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659) · [GitHub](https://github.com/JesseZZZZZ/SpatialScout)<br>
  限制探索步数，要求跨视图辨认同一物体并还原带尺度的三维地图。
- [STRIDE: Evaluating Spatiotemporal Reasoning in Driving Edge Cases](https://arxiv.org/abs/2610.22795) · [GitHub](https://github.com/PlusLabNLP/STRIDE) · [Project](https://pluslabnlp.github.io/STRIDE)<br>
  从驾驶画面中追踪物体位置变化，推断异常路况可能导致的后果。
- [DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.22356) · [GitHub](https://github.com/sumuru789/DK-VLM) · [Project](https://sumuru789.github.io/DK-VLM-website)<br>
  同时按图像块的输入位置和场景几何位置计算注意力。
- [MJev-Spatial: System One Spatial Intelligence via Native Attention Matching](https://arxiv.org/abs/2610.22276) · [GitHub](https://github.com/Fr0zenCrane/MJev-Spatial)<br>
  利用注意力投影给候选方位、数值或图像区域打分。
- [Game2Real-Bench: Do Toy Games Reveal and Transfer to Real-World Visual Reasoning?](https://arxiv.org/abs/2610.18834) · [GitHub](https://github.com/QingAnLiu/Game2Real-Bench)<br>
  配对小游戏和真实场景中的空间任务，比较同一能力能否跨场景迁移。
- [GeoReader: Learning Latent Geometry for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.18694) · [GitHub](https://github.com/iris0329/GeoReader) · [Project](https://iris0329.github.io/georeader-homepage)<br>
  将图像中的几何特征译成模型可直接使用的距离与多视角线索。
- [A Decade of PhotoMappers: A Longitudinal Study of Crowdsourced Disaster Photos Geolocalization with Vision-Language Models and Geospatial Reasoning](https://arxiv.org/abs/2610.15403) · [GitHub](https://github.com/bobleegogogo/PhotoMappers-VLM)<br>
  对照灾害照片、街景与遥感图，区分整体布局和局部地标对定位的作用。
- [OccludeBench: Can VLMs Find What's Missing?](https://arxiv.org/abs/2610.13790) · [GitHub](https://github.com/addisonwu05/OccludeBench)<br>
  依据阴影、反射或场景布局推断被完全遮挡的物体。
- [SpaceCast-Bench: Evaluating Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12402) · [GitHub](https://github.com/ZJU-REAL/SpaceCast-Bench)<br>
  先观察场景，再推演干预后的空间变化，回答画面未展示的结果。
- [Distilling Routed 3D Privilege for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12355) · [GitHub](https://github.com/ZJU-REAL/GPD)<br>
  训练时按需给教师提供三维线索，将空间判断能力蒸馏给学生。
- [SpatialChain: A Benchmark for Auditing Spatial Reasoning Faithfulness in VLMs](https://arxiv.org/abs/2610.06413) · [GitHub](https://github.com/spatialchain/SpatialChainBenchmark)<br>
  将空间问答的推理步骤与场景图核对，逐步检查关系是否有据可查。
- [Render to Reason: Novel-View Semantic Prediction Improves Spatial Understanding in VLMs](https://arxiv.org/abs/2610.05417) · [GitHub](https://github.com/yuqunw/R2R) · [Project](https://yuqunw.github.io/Render2Reason)<br>
  预测未见视角下的语义布局，帮助模型学习物体之间的几何关系。

### 2026-09

- [EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations](https://arxiv.org/abs/2612.08017) · [GitHub](https://github.com/3dlg-hcvc/EgoRecall) · [Project](https://3dlg-hcvc.github.io/EgoRecall)<br>
  结合相机与场景参照系，按观察顺序和空间关系找回视野外的物体。
- [Soft Spatial Reasoning](https://arxiv.org/abs/2609.38717) · [GitHub](https://github.com/rafiibnsultan/Soft_Spatial_Reasoning)<br>
  根据每步的不确定性保留多种候选解释，延后对空间关系的取舍。
- [SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision--Language Models](https://arxiv.org/abs/2609.38716) · [GitHub](https://github.com/rafiibnsultan/SpatialCORE)<br>
  依据定位置信度决定在推理时是否采用模型生成的区域线索。
- [Spatial-OPSD: Self-Improving Spatial Reasoning via Label-Free Self-Distillation](https://arxiv.org/abs/2609.37055) · [GitHub](https://github.com/vermouth599/Spatial-OPSD)<br>
  从感知与重建工具获取三维线索，无需人工答案即可训练空间推理。
- [WM-VLM: Probing Internal World Models for Interleaved Visual-Textual Reasoning](https://arxiv.org/abs/2609.34826) · [GitHub](https://github.com/yuh-zha/WM-VLM)<br>
  交替生成文字和中间画面，模拟二维与三维心理旋转。
- [SpatialSkill: Self-Evolving Skills for Cross-View Spatial Reasoning](https://arxiv.org/abs/2609.34124) · [GitHub](https://github.com/vindahi/SpatialSkill)<br>
  在城市场景中验证跨视角对应关系，把可复用的步骤写入操作手册。
- [SceneScaffold: Active Scene-State Construction for Unified 3D Scene Understanding](https://arxiv.org/abs/2609.33518) · [GitHub](https://github.com/lixiangqi707/SceneScaffold)<br>
  构建场景状态，辅助区分必须依靠空间关系才能辨认的物体。
- [Beyond Spatial Benchmarks: From Spatial Reasoning to Navigation](https://arxiv.org/abs/2609.29934) · [GitHub](https://github.com/ylwhxht/Spatial-Nav)<br>
  检验空间问答能力向导航的迁移，并按目标和行进阶段提供空间监督。
- [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) · [GitHub](https://github.com/Shreyansh262/Small-Yet-Assistive) · [Project](https://smol-vl-blv.github.io/Smol-VL-BLV-website)<br>
  面向低视力用户，在图像描述中给出障碍物方向、距离和风险。
- [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) · [GitHub](https://github.com/PKU-VaLuE-Lab/OmniEcho)<br>
  联合空间音频与画面判断声源方位、估算距离并选择导航方向。
- [Reasoning with Image Generation](https://arxiv.org/abs/2609.16409) · [GitHub](https://github.com/multimodal-ai-lab/reimagin)<br>
  生成新视图辅助多视角推断和碰撞预测。
- [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) · [GitHub](https://github.com/JHang2020/SPACE-Eval)<br>
  以画中人物为参照分辨左右，核对身体部位与接触物体是否对应。
- [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](https://arxiv.org/abs/2609.07258) · [GitHub](https://github.com/co1dspring/MV-STRIDE) · [Project](https://co1dspring.github.io/MV-STRIDE)<br>
  组合多个视角设置空间问答，排除只靠一张图就能解答的题目。
- [SpatialBlock: Enhancing Spatial Intelligence in LVLMs via Synthetic Block-Stacking Problem](https://arxiv.org/abs/2609.07064) · [GitHub](https://github.com/rsoohyun/SpatialBlock)<br>
  利用积木的投影和视角变化训练模型推断三维结构。
- [Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.06880) · [GitHub](https://github.com/mimo-owl/povbench-eval) · [Project](https://mimo-owl.github.io/POVBench)<br>
  从语境和画面推断说话者的观察位置，再解释指令中的相对方位。
- [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) · [GitHub](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl)<br>
  用三维反事实渲染分离相机自运动与物体的真实运动。

### 2026-08

- [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) · [GitHub](https://github.com/ASU-Suo-Lab/Inter-3D-VQA)<br>
  融合路口相机和激光雷达数据，推断交通参与者的三维时空关系。
- [UrbanGround: From Local Perception to Spatial Agency in a Real-Scale City](https://arxiv.org/abs/2608.27456) · [GitHub](https://github.com/UrbanGround/UrbanGround)<br>
  在香港三维街区中对照街景和地图，判断朝向、规划路线并避让行人。
- [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) · [GitHub](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/)<br>
  成对切换界面指令中的方位、包含或对齐条件，检查点击位置是否随之改变。
- [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) · [GitHub](https://github.com/CKL9001/AlloEgo-VLM)<br>
  对同一图像分别按观察者和场景参照系提问，检查关系判断。
- [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/abs/2608.13226) · [GitHub](https://github.com/Brucess/CoverPrune)<br>
  联合考虑位置、时间与外观，检验压缩后能否保留空间推理能力。
- [Spatial intelligence in vision-language models: a comprehensive survey](https://link.springer.com/article/10.1007/s10462-026-11671-x) · [GitHub](https://github.com/vulab-AI/Awesome-Spatial-VLMs)<br>
  梳理视觉语言模型的空间任务、常见错误与改进方法。
- [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) · [GitHub](https://github.com/kietngt00/MVRD)<br>
  蒸馏不同视角中图像块间的相似度，让模型学习跨视角对应关系。
- [RECAP: Relation Evidence Calibration for Detecting Spatial Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2609.26093) · [GitHub](https://github.com/SouthWinter/RECAP)<br>
  对照图像对相反空间关系的支持程度，筛出缺乏视觉依据的答案。
- [SEER: A Self-Grounded Evidence Interface for Controlled Spatial Relation Classification](https://arxiv.org/abs/2608.03631) · [GitHub](https://github.com/SouthWinter/SEER)<br>
  先定位题目指定的两个物体，再根据两者的布局判断空间关系。

### 2026-07

- [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/abs/2607.27069) · [GitHub](https://github.com/SouthWinter/VCA)<br>
  对照有图与无图的二选一回答，区分猜对和依靠图像作出的判断。
- [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/abs/2607.21595) · [GitHub](https://github.com/Vegetebird/VLM-IE3D)<br>
  从彩色视频同时学习隐式和显式三维几何，辅助空间关系推断。
- [Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding](https://arxiv.org/abs/2607.15054) · [GitHub](https://github.com/Visual-AI/ViPS) · [Project](https://visual-ai.github.io/vips)<br>
  结合多个视觉专家的先验，比较不同线索对空间推理的贡献。
- [Towards Enhancing 3D Spatial Reasoning in Medical Multimodal Large Language Models](https://arxiv.org/abs/2607.13860) · [GitHub](https://github.com/2020420145009/hounsfield)<br>
  沿连续医学切片追踪同一结构，利用跨切片空间信息排除伪影。
- [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) · [GitHub](https://github.com/IntelliSensing/Self-in-Space) · [Project](https://choucisan.github.io/publications/self-in-space)<br>
  对比无人机对外部场景和自身运动的判断，追踪飞行中的空间记忆。
- [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) · [GitHub](https://github.com/OceansDepp/CAIRN) · [Project](https://oceansdepp.github.io/cairn_web)<br>
  结合物体间的位置关系和房间连通性，推断跨房间的空间关系。
- [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) · [GitHub](https://github.com/xiaomi-research/spatio-lm)<br>
  通过轻量视觉模块提取模型已有的空间信息，检验空间问答与感知表现。

### 2026-06

- [Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning](https://arxiv.org/abs/2606.31645) · [GitHub](https://github.com/YuxiangXie2003/RoboSpatialBrain)<br>
  按具身任务类型切换推理提示，判断场景关系和放置可行性。
- [SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion](https://arxiv.org/abs/2606.27876) · [GitHub](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV)<br>
  比较不同无人机及空地视角下的物体相对位置与运动方向。
- [From Hallucination to Grounding: Diagnosing Visual Spatial Intelligence via CRISP](https://arxiv.org/abs/2606.26535) · [GitHub](https://github.com/iiyamayuki/CRISP-Bench)<br>
  以带真实尺度的三维场景图核对隐含感知与显式推断是否一致。
- [MapReason-OSM: Can Vision-Language Models Make Graph-Verifiable Mobility Decisions from Street Maps ?](https://arxiv.org/abs/2606.22597) · [GitHub](https://github.com/Vi-Sri/mapreason-osm)<br>
  从街道图选择路线、设施位置与停车点，用路网代价核验决策。
- [OneCanvas: 3D Scene Understanding via Panoramic Reprojection](https://arxiv.org/abs/2606.19253) · [GitHub](https://github.com/baranowskibrt/onecanvas) · [Project](https://baranowskibrt.github.io/onecanvas)<br>
  将多幅图像重投影到同一全景画布，以深度和方位推断空间关系。
- [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) · [GitHub](https://github.com/cocowy1/UCS-Bench)<br>
  按用户当下的视角提问，检验第一人称视频中的空间记忆更新。
- [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) · [GitHub](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/)<br>
  逐帧补入几何线索，在视频流中判断何时作答并推断三维关系。
- [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) · [GitHub](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/)<br>
  结合第一人称视频中已离开视野的线索，推断地点和环境布局。
- [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) · [GitHub](https://github.com/aim-uofa/ReasonMatch) · [Project](https://aim-uofa.github.io/reasonmatch)<br>
  在视角相距较远的图像间寻找对应点，比较视角跨度与匹配粒度。

### 2026-05

- [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) · [GitHub](https://github.com/aim-uofa/TVRBench)<br>
  按参考图调整观察位置和朝向，检验能否精确复现目标视角。
- [Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs](https://arxiv.org/abs/2606.01215) · [GitHub](https://github.com/oceanflowlab/APEIRIA)<br>
  把三维符号程序改写成推理步骤，教模型逐项验证物体间的空间关系。
- [SpatialAct: Probing Spatial Reasoning-to-Action Capabilities of VLM Agents in 3D Scenes](https://arxiv.org/abs/2605.31148) · [GitHub](https://github.com/tsinghua-fib-lab/SpatialAct) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) · [Project](https://tianhui-liu.github.io/projects/SpatialAct/)<br>
  在三维场景中根据观测还原布局，把物体间的位置关系转成连续动作。
- [Seeing Isn't Knowing: Do VLMs Know When Not to Answer Spatial Questions (and Why)?](https://arxiv.org/abs/2605.30557) · [GitHub](https://github.com/zhangyuejoslin/SpatialUncertain_code) · [Project](https://zhangyuejoslin.github.io/spatialuncertain)<br>
  在二维投影不足以确定三维关系时，检查模型能否识别并说明歧义。
- [How and What to Imagine? Visual Thinking in Unified Multimodal Models for Cross-View Spatial Reasoning](https://arxiv.org/abs/2605.27310) · [GitHub](https://github.com/MyLittleChange/VDrop)<br>
  训练时遮去部分视图，分析生成的中间图像如何帮助跨视角推理。
- [VGenST-Bench: A Benchmark for Spatio-Temporal Reasoning via Active Video Synthesis](https://arxiv.org/abs/2605.22570) · [GitHub](https://github.com/zinosii/VGenST-Bench) · [Project](https://zinosii.github.io/VGenST-Bench)<br>
  控制合成视频的尺度、视角和场景动态，分开考查感知与时空推断。
- [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) · [GitHub](https://github.com/hsiangwei0903/CaMo)<br>
  将场景内容和相机运动写成空间叙述，检验文字能否支持后续推断。
- [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) · [GitHub](https://github.com/Ma-Potter/EventPrune)<br>
  用事件相机选取关键运动片段，检验视频模型的动态空间判断。
- [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) · [GitHub](https://github.com/RuipingL/EgoExoMem)<br>
  联合同步拍摄的第一和第三人称视频，跨视角推断物体时空关系。
- [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) · [GitHub](https://github.com/Thinkirin/Crossview-Suite)<br>
  先识别各幅画面的物体，再对齐不同视角，最后推断跨视图关系。
- [EPIC-Bench: A Perception-Centric Benchmark for Fine-Grained Embodied Visual Grounding in Vision-Language Models](https://arxiv.org/abs/2605.17070) · [GitHub](https://github.com/rxc205/EPIC-Bench-Eval) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) · [Project](https://epic-bench.github.io/EPIC-Bench/)<br>
  根据空间属性和相对位置区分目标，在图中标出物体或可操作区域。
- [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) · [GitHub](https://github.com/wcpcp/PanoWorld) · [Project](https://wcpcp.github.io/PanoWorld)<br>
  将全景图视为以观察者为中心的连续球面，判断物体的相对方位。
- [Beyond Localization: A Comprehensive Benchmark of Perspective-Conditioned Spatial Reasoning in MLLMs from Omnidirectional Images](https://arxiv.org/abs/2605.12413) · [GitHub](https://github.com/Caleb-ychen/PCSR-Benchmark)<br>
  在同一室内全景图中切换指定观察视角，推断方位和空间关系。
- [Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models](https://arxiv.org/abs/2605.07148) · [GitHub](https://github.com/pittisl/vlm-latent-shaping)<br>
  检查模型能否从第一人称画面形成不依赖观察位置的三维拓扑图。
- [4DThinker: Thinking with 4D Imagery for Dynamic Spatial Understanding](https://arxiv.org/abs/2605.05997) · [GitHub](https://github.com/zhangquanchen/4DThinker)<br>
  在模型内部模拟四维场景变化，结合语言和动态视觉线索作答。
- [JoyAI-Image: Awaking Spatial Intelligence in Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2605.04128) · [GitHub](https://github.com/jd-opensource/JoyAI-Image)<br>
  联合训练图像理解与编辑，检验模型对几何关系的判断和控制。

### 2026-04

- [World2VLM: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning](https://arxiv.org/abs/2604.26934) · [GitHub](https://github.com/WanyueZhang-ai/World2VLM) · [Data](https://huggingface.co/datasets/WanyueZhang/World2VLM)<br>
  将世界模型对场景变化的预测蒸馏给视觉语言模型，辅助动态空间推断。
- [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) · [GitHub](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/)<br>
  按不同采样帧数重新标注三维关系，只询问画面证据充分的问题。
- [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) · [GitHub](https://github.com/GUYYYUG/EgoPoint) · [Project](https://guyyyug.github.io/EgoPoint-Bench)<br>
  根据第一人称画面中的手指朝向找出目标，排查显著性和距离偏差。
- [SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning](https://arxiv.org/abs/2604.21190) · [GitHub](https://github.com/CY-H1329/SpatiO) · [Project](https://cy-h1329.github.io/spatio)<br>
  依据空间问题的难度选择推理路径，组合不同模型的判断。
- [Exploring Spatial Intelligence from a Generative Perspective](https://arxiv.org/abs/2604.20570) · [GitHub](https://github.com/aim-uofa/GSI-Bench) · [Project](https://aim-uofa.github.io/GSI-Bench)<br>
  按空间指令编辑真实与合成图像，检查修改位置和保留区域是否正确。
- [CAPruner: Conceptual-Adjacent Scene Graph Pruner for Enhancing 3D Spatial Reasoning of Large Language Models](https://arxiv.org/abs/2606.07529) · [GitHub](https://github.com/fz-zsl/CAPruner)<br>
  按场景图中的邻接关系删减节点，保留推断目标位置所需的参照物。
- [Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym](https://arxiv.org/abs/2604.09338) · [GitHub](https://github.com/lkaesberg/Spatial-Gym)<br>
  在二维网格中逐步选择路径并允许回溯，对比图像与文字线索。
- [PinpointQA: A Benchmark for Small Object-Centric Spatial Understanding in Indoor Videos](https://arxiv.org/abs/2604.08991) · [GitHub](https://github.com/rainchowz/PinpointQA) · [Project](https://rainchowz.github.io/PinpointQA)<br>
  从室内视频辨认小物体，找出最近参照物并描述相对位置。
- [OpenSpatial: A Principled Data Engine for Empowering Spatial Intelligence](https://arxiv.org/abs/2604.07296) · [GitHub](https://github.com/VINHYU/OpenSpatial)<br>
  利用三维框生成测量、物体关系和视角变化等空间任务。
- [EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs](https://arxiv.org/abs/2604.03318) · [GitHub](https://github.com/Hyggge/EgoMind)<br>
  将跨帧描述写成文字场景图，逐步推断第一人称视频中的空间关系。

### 2026-03

- [Communicating about Space: Language-Mediated Spatial Integration Across Partial Views](https://arxiv.org/abs/2603.27183) · [GitHub](https://github.com/ankursikarwar/Cosmic)<br>
  两个智能体仅通过文字交流，整合从不同视角观察到的室内布局。
- [From Pixels to BFS: High Maze Accuracy Does Not Imply Visual Planning](https://arxiv.org/abs/2603.26839) · [GitHub](https://github.com/alrod97/LLMs_mazes)<br>
  改变迷宫结构与求解条件，区分直接看图规划和转录后搜索。
- [Make Geometry Matter for Spatial Reasoning](https://arxiv.org/abs/2603.26639) · [GitHub](https://github.com/SuhZhang/GeoSR) · [Project](https://suhzhang.github.io/GeoSR)<br>
  训练模型在回答空间问题时主动使用几何标记，检验其实际作用。
- [HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models](https://arxiv.org/abs/2603.26362) · [GitHub](https://github.com/kcsayem/handvqa) · [Project](https://kcsayem.github.io/handvqa)<br>
  从手部图像判断指关节间的夹角、距离与相对位置。
- [HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models](https://arxiv.org/abs/2603.25411) · [GitHub](https://github.com/microsoft/HiSpatial) · [Project](https://microsoft.github.io/HiSpatial)<br>
  将学习过程分成四级，从基础几何感知逐步过渡到抽象空间推断。
- [3DCity-LLM: Empowering Multi-modality Large Language Models for 3D City-scale Perception and Understanding](https://arxiv.org/abs/2603.23447) · [GitHub](https://github.com/SYSU-3DSTAILab/3D-City-LLM)<br>
  结合目标、物体间关系和全局布局，利用三维数值回答城市规划问题。
- [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) · [GitHub](https://github.com/youngwanLEE/multihopspatial) · [Project](https://youngwanlee.github.io/multihopspatial)<br>
  切换观察视角，串联一至三步空间关系以找出目标。
- [Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models](https://arxiv.org/abs/2603.18002) · [GitHub](https://github.com/kevinqu7/Loc3R-VLM) · [Project](https://kevinqu7.github.io/loc3r-vlm)<br>
  结合全局布局重建与观察者位置，推断第一人称视角下的方位。
- [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) · [GitHub](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/)<br>
  在测试时更新部分参数，持续记住视频流中的空间证据。
- [3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models](https://arxiv.org/abs/2603.07751) · [GitHub](https://github.com/Jasaxion/3ViewSense)<br>
  将场景投影成正交视图，辅助心像旋转和遮挡条件下的积木计数。
- [Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence](https://arxiv.org/abs/2603.07660) · [GitHub](https://github.com/Visionary-Laboratory/Holi-Spatial) · [Project](https://visionary-laboratory.github.io/holi-spatial)<br>
  将视频还原为三维场景，自动生成物体几何与相互关系问答。
- [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) · [GitHub](https://github.com/xianzhengma/Real-3DQA) · [Project](https://real-3dqa.github.io)<br>
  对照纯文本与三维输入，检查空间问答能否靠语言线索猜对。
- [Thinking with Spatial Code for Physical-World Video Reasoning](https://arxiv.org/abs/2603.05591) · [GitHub](https://github.com/Beckschen/spatialcode)<br>
  把视频转成带朝向的三维框和语义标签，用空间变量推断视角关系。
- [ArtLLM: Generating Articulated Assets via 3D LLM](https://arxiv.org/abs/2603.01142) · [GitHub](https://github.com/AuthorityWang/ArtLLM) · [Project](https://authoritywang.github.io/artllm)<br>
  从点云推断可动部件的布局、关节连接方式与运动结构。

### 2026-02

- [UDVideoQA: A Traffic Video Question Answering Dataset for Multi-Object Spatio-Temporal Reasoning in Urban Dynamics](https://arxiv.org/abs/2602.21137) · [GitHub](https://github.com/UDVideoQA/UDVideoQA-finetune) · [Project](https://ud-videoqa.github.io/UD-VideoQA/UD-VideoQA)<br>
  跟踪路口多个交通参与者的相对运动，推断事件起因与反事实结果。
- [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) · [GitHub](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA)<br>
  逐步抽取与问题有关的场景子图，推断多个空间条件的逻辑组合。
- [EgoSound: Benchmarking Sound Understanding in Egocentric Videos](https://arxiv.org/abs/2602.14122) · [GitHub](https://github.com/groolegend/EgoSound) · [Project](https://groolegend.github.io/EgoSound)<br>
  结合第一视角画面和声音，判断声源相对观察者的方向与距离。
- [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) · [GitHub](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/)<br>
  利用几何、拓扑和物理约束，比较结构部件的三维关系并排序。
- [Thinking with Geometry: Active Geometry Integration for Spatial Reasoning](https://arxiv.org/abs/2602.06037) · [GitHub](https://github.com/Li-Hao-yuan/GeoThinker)<br>
  在推理过程中主动提取三维几何线索，解答依赖场景结构的问题。

### 2026-01

- [MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources](https://arxiv.org/abs/2601.22054) · [GitHub](https://github.com/metric-anything/metric-anything) · [Project](https://metric-anything.github.io/metric-anything-io)<br>
  将度量深度编码器接入视觉语言模型，分项检验距离、尺度和路线推断。
- [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) · [GitHub](https://github.com/CausalSpatial/CausalSpatial)<br>
  推演物体移动后是否会碰撞、遮挡或通过指定空间，并预测后续轨迹。
- [Think3D: Thinking with Space for Spatial Reasoning](https://arxiv.org/abs/2601.13029) · [GitHub](https://github.com/zhangzaibin/spagent)<br>
  让模型在三维空间中查看新视角，检验遮挡和多视图关系。
- [Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models](https://arxiv.org/abs/2601.12626) · [GitHub](https://github.com/Raphoo/linear-mech-vlms)<br>
  追踪物体坐标如何编码到文字表征中，并用于后续时空推断。
- [CoV: Chain-of-View Prompting for Spatial Reasoning](https://arxiv.org/abs/2601.05172) · [GitHub](https://github.com/ziplab/CoV)<br>
  从视频中选取与问题相关的视角，逐步调整观察位置处理遮挡。
- [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) · [GitHub](https://github.com/VisionXLab/AirSpatialBot)<br>
  在无人机画面中结合车辆属性与相对位置，回答车辆之间的空间问题。

## 2025

### 2025-12

- [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) · [GitHub](https://github.com/Kanghee-Lee/SpatialMosaic-project) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) · [Project](https://kanghee-lee.github.io/spatialmosaic/)<br>
  汇集各视角下局部可见的物体线索，解答单一视角信息不足的问题。
- [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934) · [GitHub](https://github.com/transductive-visualprogram/tvp) · [Project](https://transductive-visualprogram.github.io)<br>
  从三维问答的解题程序中抽取常用操作，扩充工具库。
- [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) · [GitHub](https://github.com/ByteDance-Seed/SpatialTree) · [Project](https://spatialtree.github.io)<br>
  按感知、心理建图、模拟和行动四层分析空间能力的依赖关系。
- [Cube Bench: A Benchmark for Spatial Visual Reasoning in MLLMs](https://arxiv.org/abs/2512.20595) · [GitHub](https://github.com/dana-23/cube-bench)<br>
  看图还原魔方状态，预测转动结果，再规划复原步骤并纠错。
- [GamiBench: Evaluating Spatial Reasoning and 2D-to-3D Planning Capabilities of MLLMs with Origami Folding Tasks](https://arxiv.org/abs/2512.22207) · [GitHub](https://github.com/stvngo/GamiBench)<br>
  沿折纸步骤追踪纸面朝向和形状变化，推断平面折叠形成的立体结构。
- [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) · [GitHub](https://github.com/Zhoues/RoboTracer) · [Project](https://zhoues.github.io/RoboTracer)<br>
  从多步指代中找出参照物并测量实际距离，据此推算机器人运动轨迹。
- [FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos](https://arxiv.org/abs/2512.10927) · [GitHub](https://github.com/Wolfv0/FoundationMotion)<br>
  从视频轨迹自动标注细粒度运动描述，生成物体移动与空间关系问题。
- [MMSI-Video-Bench: A Holistic Benchmark for Video-Based Spatial Intelligence](https://arxiv.org/abs/2512.10863) · [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench)<br>
  从室内和机器人视频考查几何推断、运动定位与跨视频对应。
- [Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference](https://arxiv.org/abs/2512.08860) · [GitHub](https://github.com/Amiton7/Tri-Bench)<br>
  改变相机倾角并加入干扰物，检验平面三角形的相对几何判断。
- [Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning](https://arxiv.org/abs/2512.08639) · [GitHub](https://github.com/return-sleep/AeroAct)<br>
  用第一人称单目航拍序列联合推断空间布局、飞行轨迹与后续动作。
- [Geo3DVQA: Evaluating Vision-Language Models for 3D Geospatial Reasoning from Aerial Imagery](https://arxiv.org/abs/2512.07276) · [GitHub](https://github.com/mm1129/Geo3DVQA)<br>
  仅凭彩色航拍图估算地物高度，推断含垂直尺度的三维地理关系。
- [Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling](https://arxiv.org/abs/2512.05809) · [GitHub](https://github.com/chandar-lab/visa-for-mindjourney)<br>
  检验世界模型生成的新视角是否真的能帮助判断空间关系。
- [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) · [GitHub](https://github.com/WangYipu2002/CrossPoint)<br>
  给定一幅画面上的点，在另一视角中找出同一位置的投影。
- [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://arxiv.org/abs/2512.04069) · [GitHub](https://github.com/spacetools/SpaceTools) · [Project](https://spacetools.github.io)<br>
  训练模型调用工具测量空间关系，处理机器人所需的精细几何判断。
- [CartoMapQA: A Fundamental Benchmark Dataset Evaluating Vision-Language Models on Cartographic Map Understanding](https://arxiv.org/abs/2512.03558) · [GitHub](https://github.com/ungquanghuy-kddi/CartoMapQA)<br>
  对照地图符号与比例尺估计图上距离，并沿路网推断行进路线。
- [Masking Matters: Unlocking the Spatial Reasoning Capabilities of LLMs for 3D Scene-Language Understanding](https://arxiv.org/abs/2512.02487) · [GitHub](https://github.com/Jyerim/3D-SLIM)<br>
  按物体的空间密度和问题指令分配注意力，减小输入顺序对推断的影响。
- [Reasoning Path and Latent State Analysis for Multi-view Visual Spatial Reasoning: A Cognitive Science Perspective](https://arxiv.org/abs/2512.02340) · [GitHub](https://github.com/pittisl/ReMindView-Bench) · [Data](https://huggingface.co/datasets/Xue0823/ReMindView-Bench)<br>
  对照推理过程与内部状态，检查模型如何整合并记住多视角场景。

### 2025-11

- [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) · [GitHub](https://github.com/Sage-PhysicalAI/G2VLM)<br>
  同时训练三维重建和空间问答，让模型用重建出的场景结构辅助推断。
- [SpatialBench: Benchmarking Multimodal Large Language Models for Spatial Cognition](https://arxiv.org/abs/2511.21471) · [GitHub](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench)<br>
  在视频任务中串联场景观察、因果判断和空间规划。
- [Vision-Language Memory for Spatial Reasoning](https://arxiv.org/abs/2511.20644) · [GitHub](https://github.com/sair-lab/VLM2)<br>
  从二维视频积累跨视角一致的三维记忆，保留物体间几何关系。
- [RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios](https://arxiv.org/abs/2511.18011) · [GitHub](https://github.com/tsinghua-fib-lab/RoadBench)<br>
  对照俯视图和第一人称画面，从局部标线推断整段道路的空间关系。
- [SpatialGeo:Boosting Spatial Reasoning in Multimodal LLMs via Geometry-Semantics Fusion](https://arxiv.org/abs/2511.17308) · [GitHub](https://github.com/Ricky-PLUS/SpatialGeo) · [Project](https://ricky-plus.github.io/SpatialGeoPages)<br>
  分层融合物体语义和自监督几何特征，弥补视觉编码丢失的位置信息。
- [Solving Spatial Supersensing Without Spatial Supersensing](https://arxiv.org/abs/2511.16655) · [GitHub](https://github.com/bethgelab/supersanity)<br>
  让视频重复经过同一房间，检查跨场景回忆与累计计数是否可靠。
- [Error-Driven Scene Editing for 3D Grounding in Large Language Models](https://arxiv.org/abs/2511.14086) · [GitHub](https://github.com/zhangyuejoslin/Deer-3D)<br>
  编辑三维场景中物体的位置，用反事实样例纠正指代判断偏差。
- [Scaling Spatial Intelligence with Multimodal Foundation Models](https://arxiv.org/abs/2511.13719) · [GitHub](https://github.com/OpenSenseNova/SenseNova-SI) · [Hugging Face](https://huggingface.co/collections/sensenova/sensenova-si)<br>
  比较训练数据规模对视角转换和场景推理的影响，分析语言捷径。
- [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) · [GitHub](https://github.com/linglingxiansen/SpatialSKy) · [Project](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark)<br>
  从无人机视角估算距离和高度，判断备选位置是否适合降落。
- [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) · [GitHub](https://github.com/cambrian-mllm/cambrian-s) · [Hugging Face](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/)<br>
  在长视频中回忆场景并持续计数，检验跨时间的空间记忆。
- [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) · [GitHub](https://github.com/vision-x-nyu/test-set-training) · [Project](https://vision-x-nyu.github.io/test-set-training)<br>
  从纯文字答题中找出空间题库的选项偏差，删减可被猜中的题目。

### 2025-10

- [Spatial-SSRL: Enhancing Spatial Understanding via Self-Supervised Reinforcement Learning](https://arxiv.org/abs/2510.27606) · [GitHub](https://github.com/InternLM/Spatial-SSRL)<br>
  通过图块重排、翻转识别和深度排序学习三维相对位置。
- [Enhancing Vision-Language Models for Autonomous Driving through Task-Specific Prompting and Spatial Reasoning](https://arxiv.org/abs/2510.24152) · [GitHub](https://github.com/wuaodi/UCAS-CSU-phase2)<br>
  为驾驶画面指定坐标系和方向规则，关联多个摄像头下的物体。
- [DynaSolidGeo: A Dynamic Benchmark for Genuine Spatial Mathematical Reasoning of VLMs in Solid Geometry](https://arxiv.org/abs/2510.22340) · [GitHub](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) · [Project](https://zgca-ai4edu.github.io/DynaSolidGeo)<br>
  动态改写立体几何题，检查心理旋转与空间想象环节的错误。
- [GRAID: Enhancing Spatial Reasoning of VLMs Through High-Fidelity Data Generation](https://arxiv.org/abs/2510.22118) · [GitHub](https://github.com/KE7/graid) · [Project](https://ke7.github.io/graid)<br>
  从道路图像生成物体相对位置问答，检验对新场景的迁移。
- [Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes](https://arxiv.org/abs/2510.19400) · [GitHub](https://github.com/microsoft/MV-RoboBench) · [Project](https://aaronfengzy.github.io/MV-RoboBench-Webpage)<br>
  对照操作现场的多相机画面，检验跨视角空间判断与任务执行的关联。
- [Think with 3D: Geometric Imagination Grounded Spatial Reasoning from Limited Views](https://arxiv.org/abs/2510.18632) · [GitHub](https://github.com/zhangquanchen/3DThinker)<br>
  从少数视图想象三维几何，补足遮挡或未观察区域的空间线索。
- [Pursuing Minimal Sufficiency in Spatial Reasoning](https://arxiv.org/abs/2510.16688) · [GitHub](https://github.com/gyj155/mssr)<br>
  从语言指令确定观察方向，逐步筛出回答空间问题所需的证据。
- [Spatial Preference Rewarding for MLLMs Spatial Understanding](https://arxiv.org/abs/2510.14374) · [GitHub](https://github.com/hanqiu-hq/SPR)<br>
  按空间描述的准确程度给模型回答排序，训练细粒度空间判断。
- [Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.13394) · [GitHub](https://github.com/shinmohuang/SpatialDise) · [Project](https://shinmohuang.github.io/spatialdise_page)<br>
  将物体自身与物体间的空间关系分为静态和动态两类考查。
- [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) · [GitHub](https://github.com/PeiwenSun2000/SpaceVista) · [Project](https://peiwensun2000.github.io/mm2km)<br>
  结合尺度信息分阶段训练，把空间估算从毫米扩展到公里。
- [CapGeo-Bench: Decoupling Visual Perception from Reasoning and Evaluating Geometric Understanding](https://arxiv.org/abs/2510.09302) · [GitHub](https://github.com/YuYingLi0/CapGeo)<br>
  逐项核对几何图形、相互位置与数值标注，分离读图错误和解题错误。
- [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) · [GitHub](https://github.com/KangLiao929/Puffin) · [Project](https://kangliao929.github.io/projects/puffin)<br>
  用语言描述相机参数和拍摄方式，关联画面线索与相机几何。
- [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) · [GitHub](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder)<br>
  从位置感知逐级训练到多步推断，检验对新空间场景的泛化。
- [RewardMap: Tackling Sparse Rewards in Fine-grained Visual Reasoning via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2510.02240) · [GitHub](https://github.com/fscdc/RewardMap) · [Project](https://fscdc.github.io/RewardMap)<br>
  在交通线路图上拆解路线推理，给中间步骤提供反馈。

### 2025-09

- [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) · [GitHub](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/)<br>
  逐级测试平移、旋转、物体相对姿态和观察视角变化的辨别能力。
- [Visual Jigsaw Post-Training Improves MLLMs](https://arxiv.org/abs/2509.25190) · [GitHub](https://github.com/penghao-wu/visual_jigsaw) · [Project](https://penghao-wu.github.io/visual_jigsaw)<br>
  打乱图像块，让模型用文字给出复原布局所需的排列顺序。
- [VideoAnchor: Reinforcing Subspace-Structured Visual Cues for Coherent Visual-Spatial Reasoning](https://arxiv.org/abs/2509.25151) · [GitHub](https://github.com/feufhd/VideoAnchor)<br>
  强化模型对视频中关键视觉特征的注意，减少空间推理时的语言偏差。
- [How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective](https://arxiv.org/abs/2509.18905) · [GitHub](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) · [Project](https://sibench.github.io/Awesome-Visual-Spatial-Reasoning)<br>
  在感知、理解和规划任务中对照估距与跨视角推断表现。
- [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) · [GitHub](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU)<br>
  将深度加入位置编码，利用精确物理标注训练三维空间测量。
- [SmolRGPT: Efficient Spatial Reasoning for Warehouse Environments with 600M Parameters](https://arxiv.org/abs/2509.15490) · [GitHub](https://github.com/abtraore/SmolRGPT)<br>
  结合仓库图像与深度信息，判断指定区域之间的空间关系。
- [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) · [GitHub](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench)<br>
  利用户外第一人称多视图，推断观察者与周围目标的空间关系。
- [Understanding Space Is Rocket Science -- Only Top Reasoning Models Can Solve Spatial Understanding Tasks](https://arxiv.org/abs/2509.02175) · [GitHub](https://github.com/nilshoehing/rocketscience)<br>
  用实景对照图文分辨空间排序错误来自定位还是关系推断。

### 2025-08

- [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) · [GitHub](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench)<br>
  从第一人称视频提取物体区域，在相机与世界坐标系中判断关系。
- [RotBench: Evaluating Multimodal Large Language Models on Identifying Image Rotation](https://arxiv.org/abs/2508.13968) · [GitHub](https://github.com/tianyiniu/RotBench)<br>
  判断照片旋转了多少度，特别检验能否分清顺时针和逆时针转向。
- [Holistic Evaluation of Multimodal LLMs on Spatial Intelligence](https://arxiv.org/abs/2508.13142) · [GitHub](https://github.com/EvolvingLMMs-Lab/EASI) · [Hugging Face](https://huggingface.co/spaces/lmms-lab-si/EASI-Leaderboard)<br>
  在八个空间基准上对照人和模型的表现，归纳共同失误。
- [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) · [GitHub](https://github.com/matthewdm0816/MVScanQA) · [Project](https://matthewdm0816.github.io/tripalign-mvscanqa)<br>
  用必须整合多幅画面才能回答的问题，检验跨视角场景理解。
- [STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes](https://arxiv.org/abs/2508.10427) · [GitHub](https://github.com/turingmotors/STRIDE-QA-Dataset) · [Project](https://turingmotors.github.io/stride-qa)<br>
  在城市驾驶视频中定位道路目标，检验后续运动预测能否前后一致。
- [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259) · [GitHub](https://github.com/bytedance/SIFThinker)<br>
  交替生成带深度的定位框和文字步骤，修正空间题中的关注区域。

### 2025-07

- [MindJourney: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2507.12508) · [GitHub](https://github.com/UMass-Embodied-AGI/MindJourney) · [Project](https://umass-embodied-agi.github.io/MindJourney)<br>
  让世界模型模拟观察位置的变化，用新视角解答空间题。
- [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781) · [GitHub](https://github.com/liziwennba/SURPRISE3D)<br>
  去掉物体名称，要求模型凭相对位置、视角和实际距离分割目标。
- [Enhancing Spatial Reasoning in Vision-Language Models via Chain-of-Thought Prompting and Reinforcement Learning](https://arxiv.org/abs/2507.13362) · [GitHub](https://github.com/Yvonne511/spatial-vlm-investigator)<br>
  在空间问答上对比监督微调与强化学习，检查跨数据集泛化。

### 2025-06

- [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) · [GitHub](https://github.com/snskysk/GeoProg3D) · [Project](https://snskysk.github.io/GeoProg3D)<br>
  在城市三维场景中组合地标、方向、距离和海拔条件进行测量与定位。
- [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) · [GitHub](https://github.com/tsinghua-fib-lab/UrbanLLaVA)<br>
  将局部街景与城市全局信息关联，分阶段学习空间关系和领域知识。
- [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) · [GitHub](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/)<br>
  用稀疏视图构建认知地图，推演转身或移动后物体的相对位置。
- [CLiViS: Unleashing Cognitive Map through Linguistic-Visual Synergy for Embodied Visual Reasoning](https://arxiv.org/abs/2506.17629) · [GitHub](https://github.com/Teacher-Tom/CLiViS)<br>
  依任务规划反复查阅第一人称视频，更新认知地图来推断时空关系。
- [Unfolding Spatial Cognition: Evaluating Multimodal Models on Visual Simulations](https://arxiv.org/abs/2506.04633) · [GitHub](https://github.com/STARE-bench/STARE)<br>
  通过多步视觉模拟推演物体经一连串空间变换后的状态。
- [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) · [GitHub](https://github.com/shlizee/savvy) · [Project](https://zijuncui02.github.io/SAVVY)<br>
  结合视频和空间音频追踪物体，将第一人称轨迹转到统一地图。
- [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) · [GitHub](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer)<br>
  按多步空间描述寻找目标，逐步核对有关距离与方向的判断。
- [Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs](https://arxiv.org/abs/2506.04220) · [GitHub](https://github.com/neu-3dvi/struct2d)<br>
  为模型提供结构化二维线索，分辨读图失误和空间推理失误。
- [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) · [GitHub](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial)<br>
  比较动态变化、物体关系、空间交互和视角转换四类判断。
- [3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding](https://arxiv.org/abs/2506.01946) · [GitHub](https://github.com/Visual-AI/3DRS) · [Project](https://visual-ai.github.io/3drs)<br>
  用跨视图对应诊断模型的三维感知，再从三维模型中蒸馏空间特征。

### 2025-05

- [MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence](https://arxiv.org/abs/2505.23764) · [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench)<br>
  通过多图选择题区分定位、重叠匹配、场景变换和空间逻辑错误。
- [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) · [GitHub](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/)<br>
  分别提取二维语义和场景结构，从多张平面图像推断三维空间关系。
- [Spatial Knowledge Graph-Guided Multimodal Synthesis](https://arxiv.org/abs/2505.22633) · [GitHub](https://github.com/zjunlp/Knowledge2Data)<br>
  根据空间知识图谱合成方向和距离关系问答。
- [ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models](https://arxiv.org/abs/2505.21500) · [GitHub](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) · [Project](https://zju-real.github.io/ViewSpatial-Page)<br>
  按不同观察者的视角定位目标，检查模型切换参照系后的方位判断。
- [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) · [GitHub](https://github.com/VITA-Group/VLM-3R) · [Project](https://vlm-3r.github.io/)<br>
  将重建的三维结构与问题指令对齐，追踪物体关系随时间的变化。
- [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) · [GitHub](https://github.com/haoningwu3639/SpatialScore) · [Project](https://haoningwu3639.github.io/SpatialScore)<br>
  用三十类空间任务比较问答微调与调用空间感知工具的效果。
- [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) · [GitHub](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation)<br>
  遇到视觉错觉时，分区域判断单目深度和双目视差哪种更可信。
- [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) · [GitHub](https://github.com/yliu-cs/SSR) · [Project](https://yliu-cs.github.io/SSR)<br>
  用带中间推理步骤的空间问答训练模型，检验深度感知能力。
- [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) · [GitHub](https://github.com/dktpt44/ChatMap) · [Project](https://dktpt44.github.io/LV-GPT)<br>
  为视障用户描述环境，用物体间的位置关系回答出行问题。
- [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) · [GitHub](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/)<br>
  在单图、多图和视频中比较空间可视化与方向判断能力。

### 2025-04

- [SpatialReasoner: Towards Explicit and Generalizable 3D Spatial Reasoning](https://arxiv.org/abs/2504.20024) · [GitHub](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/)<br>
  在感知、几何计算和作答阶段共用三维表示，使推断步骤可核对。
- [CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting](https://arxiv.org/abs/2504.15485) · [GitHub](https://github.com/atinpothiraj/CAPTURe)<br>
  根据可见部分的排列规律，推断被遮挡物体的数量。
- [Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs](https://arxiv.org/abs/2504.15280) · [GitHub](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) · [Project](https://danielchyeh.github.io/All-Angles-Bench)<br>
  用真实场景中多个角度拍摄的图像，检验跨视图场景推断能力。
- [VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2504.15279) · [GitHub](https://github.com/VisuLogic-Benchmark/VisuLogic-Eval) · [Project](https://visulogic-benchmark.github.io/VisuLogic)<br>
  空间关系子集要求只依据图形排列推断规律，减少文字线索的影响。
- [The Point, the Vision and the Text: Does Point Cloud Boost Spatial Reasoning of Large Language Models? A Bias-Controlled Study](https://arxiv.org/abs/2504.04540) · [GitHub](https://github.com/EmbodiedCity/ScanReQA.code)<br>
  比较点云、图像与纯文本输入下的两物体空间关系判断。
- [SpaceR: Reinforcing MLLMs in Video Spatial Reasoning](https://arxiv.org/abs/2504.01805) · [GitHub](https://github.com/OuyangKun10/SpaceR)<br>
  用可核验的视频问题训练模型跨帧推断位置、距离和方向。

### 2025-03

- [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) · [GitHub](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench)<br>
  定量估计和预测视频中物体的姿态、位移和运动状态。
- [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) · [GitHub](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/)<br>
  从单图方位判断过渡到跨视角推理，用配套题集测试迁移。
- [Mind the Gap: Benchmarking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19707) · [GitHub](https://github.com/stogiannidis/srbench) · [Data](https://huggingface.co/datasets/stogiannidis/srbench)<br>
  分别测量物体关系、方向导航、心理旋转与空间可视化能力。
- [MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse](https://arxiv.org/abs/2503.18470) · [GitHub](https://github.com/PzySeere/MetaSpatial)<br>
  结合渲染视图与物理约束反复调整三维物体布局。
- [Can Large Vision Language Models Read Maps Like a Human?](https://arxiv.org/abs/2503.14607) · [GitHub](https://github.com/taco-group/MapBench)<br>
  直接读取像素地图中的道路和标记，规划通往目标地点的户外路径。
- [Logic-RAG: Augmenting Large Multimodal Models with Visual-Spatial Knowledge for Road Scene Understanding](https://arxiv.org/abs/2503.12663) · [GitHub](https://github.com/Imran2205/LogicRAG)<br>
  把驾驶视频中的物体关系写成一阶逻辑事实，检索并推导所问的位置关系。
- [VISO-Grasp: Vision-Language Informed Spatial Object-centric 6-DoF Active View Planning and Grasping in Clutter and Invisibility](https://arxiv.org/abs/2503.12609) · [GitHub](https://github.com/YitianShi/vMF-Contact)<br>
  根据物体间的遮挡关系选择新视角，更新场景后推算抓取姿态。
- [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) · [GitHub](https://github.com/WPR001/Ego-ST)<br>
  从第一视角视频出题，跟踪观察者移动前后物体的时空关系。
- [Open3D-VQA: A Benchmark for Comprehensive Spatial Reasoning with Multimodal Large Language Model in Open Space](https://arxiv.org/abs/2503.11094) · [GitHub](https://github.com/EmbodiedCity/Open3D-VQA.code)<br>
  依据航拍视角下的场景线索，推断地面物体之间的三维空间关系。
- [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://arxiv.org/abs/2503.01773) · [GitHub](https://github.com/shiqichen17/AdaptVis)<br>
  追踪注意力集中区域，分析两个物体的上下与前后关系为何容易误判。

### 2025-02

- [Defining and Evaluating Visual Language Models' Basic Spatial Abilities: A Perspective from Psychometrics](https://arxiv.org/abs/2502.11859) · [GitHub](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility)<br>
  用心理测量题区分空间知觉、关系、定向、旋转与可视化能力。
- [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) · [GitHub](https://github.com/ml-postech/GeoDANO)<br>
  从平面几何图中读出图形和关系，检验视觉编码对几何解题的影响。
- [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models](https://arxiv.org/abs/2502.08636) · [GitHub](https://github.com/XingruiWang/Spatial457)<br>
  逐级增加题目难度，从物体识别过渡到三维位置和朝向的联合判断。
- [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) · [GitHub](https://github.com/byungokhan/Space-awareVLM)<br>
  根据目标路线与周围物体的相对位置，为导盲机器人生成步行提示。
- [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) · [GitHub](https://github.com/damianomarsili/VADAR) · [Project](https://glab-caltech.github.io/vadar)<br>
  动态生成可调用的函数，组合解答三维场景中的空间问题。
- [iVISPAR -- An Interactive Visual-Spatial Reasoning Benchmark for VLMs](https://arxiv.org/abs/2502.03214) · [GitHub](https://github.com/SharkyBamboozle/iVISPAR)<br>
  在交互式空间谜题中对照二维、三维和文字输入，比较规划步数与最短解。

## 2024

### 2024-12

- [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036) · [GitHub](https://github.com/Changhao-Xiang/GePBench)<br>
  分解基础几何感知任务，检验模型对图形及其相互关系的辨认。
- [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) · [GitHub](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io)<br>
  根据室内漫游视频推断物体距离、房间大小、路线与出现顺序。
- [SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation](https://arxiv.org/abs/2412.12693) · [GitHub](https://github.com/zwenyu/SPHERE-VLM) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) · [Project](https://sphere-vlm.github.io/)<br>
  从简单方向关系递进到涉及邻近、视角和物理约束的组合判断。
- [Emma-X: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/abs/2412.11974) · [GitHub](https://github.com/declare-lab/Emma-X) · [Hugging Face](https://huggingface.co/declare-lab/Emma-X)<br>
  在机器人行动前推断下一步的空间位置，串联定位和子任务规划。
- [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) · [GitHub](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/)<br>
  在模拟场景中对照物体静态关系与观察者移动后的空间变化。
- [LLaVA-SpaceSGG: Visual Instruct Tuning for Open-vocabulary Scene Graph Generation with Enhanced Spatial Relations](https://arxiv.org/abs/2412.06322) · [GitHub](https://github.com/Endlinc/LLaVA-SpaceSGG)<br>
  结合物体位置和深度训练视觉问答，从图像提取空间关系图。

### 2024-11

- [GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks](https://arxiv.org/abs/2411.19325) · [GitHub](https://github.com/The-AI-Alliance/GEO-Bench-VLM)<br>
  遥感空间子集要求辨别成对地物的位置关系，并按复合描述选择目标。
- [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) · [GitHub](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/)<br>
  分别以自身、世界与物体为参照判断位置关系，推断可放置物体的区域。
- [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) · [GitHub](https://github.com/jhCOR/EgoOrientBench)<br>
  统一按用户视角标注方向，纠正物体自身朝向与观察者左右的混淆。
- [ROOT: VLM based System for Indoor Scene Understanding and Beyond](https://arxiv.org/abs/2411.15714) · [GitHub](https://github.com/harrytea/ROOT)<br>
  从室内图像生成分层空间关系图，并估计各物体之间的距离。
- [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) · [GitHub](https://github.com/XiandaGuo/Drive-MLLM)<br>
  根据车载画面估算朝向、深度与成对距离，判断横向顺序和前后关系。

### 2024-10

- [Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning](https://arxiv.org/abs/2410.16162) · [GitHub](https://github.com/YihongT/Sparkle)<br>
  用合成任务逐项训练基础空间能力，测试其向复杂推断的迁移。
- [Does Spatial Cognition Emerge in Frontier Models?](https://arxiv.org/abs/2410.06468) · [GitHub](https://github.com/apple-aiml-research/ml-space-benchmark)<br>
  将同一空间任务写成文字和图像两版，比较不同输入下的推断。

### 2024-09

- [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) · [GitHub](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench)<br>
  以图中已知物体为参照，分步估计其他物体的大小和距离。
- [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) · [GitHub](https://github.com/huangwl18/ReKep) · [Project](https://rekep-robot.github.io)<br>
  从图像与指令生成三维关键点间的几何约束，用于规划多步操作。

### 2024-07

- [I Know About "Up"! Enhancing Spatial Reasoning in Visual Language Models Through 3D Reconstruction](https://arxiv.org/abs/2407.14133) · [GitHub](https://github.com/zhouhao028/Iknow_up)<br>
  结合三维重建和视觉提示，纠正模型对上下左右等基本方向的误判。
- [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) · [GitHub](https://github.com/zwq2018/Multi-modal-Self-instruct) · [Data](https://huggingface.co/datasets/zwq2018/Multi-modal-Self-instruct)<br>
  用模拟道路图生成路线规划题，单独测试多模态模型的读图导航能力。
- [VSP: Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs](https://arxiv.org/abs/2407.01863) · [GitHub](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning)<br>
  将视觉路径规划拆成感知与推断子任务，定位各环节的错误。
- [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) · [GitHub](https://github.com/ZCMax/ScanReason) · [Project](https://zcmax.github.io/projects/ScanReason)<br>
  空间子集要求先定位参照物，再结合三维布局推断指令所指的目标。

# VLM 空间推理

[Home](../README.md) · [中文](../README.zh-CN.md) · [导读](all.md) · [Search](../index.html)

[基准选读](benchmark-guide.md) · [方法选读](method-guide.md) · [综述与分析](analysis.md) · [代码](code.md) · [按会议查找](venues.md) · [早期工作](foundations.md) · [相邻研究](related.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) · [GitHub](https://github.com/H-EmbodVis/Uspace) · [Project](https://h-embodvis.github.io/Uspace)<br>
  在视觉编码阶段关联前后帧，同时完成在线三维重建与空间问答。
- [PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning](https://arxiv.org/abs/2612.40503)<br>
  根据场景中的平面结构压缩视频，检验距离和布局判断能否保留。
- [Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space](https://arxiv.org/abs/2612.39846)<br>
  把道路、室内和桌面场景写成可执行程序，核对三维布局和尺度。
- [Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos](https://arxiv.org/abs/2612.39166)<br>
  根据三维地图中缺少的线索回查视频，补齐场景再回答问题。
- [Active Spatial Reasoning Beyond Local Perception](https://arxiv.org/abs/2612.38762)<br>
  主动寻找只呈现部分条件的视图，恢复三维几何后推断不可见关系。
- [RayCode: Thinking with Rays for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2612.37097)<br>
  从不同视点标记物体射线，用几何计算判断相对方向。
- [OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation](https://arxiv.org/abs/2612.34840)<br>
  以正前方为参照，按需调取环视画面推断导航指令对应的方向。
- [FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models](https://arxiv.org/abs/2612.33522)<br>
  汇总二十二套视觉题库，比较几何、关系与数量等七类空间能力。
- [SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections](https://arxiv.org/abs/2612.33040)<br>
  结合真实照片和受控场景，区分镜面反射与真实物体的空间位置。
- [SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency](https://arxiv.org/abs/2612.30876)<br>
  将不同图像中的指代对象统一到三维坐标系，再计算空间关系。
- [LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding](https://arxiv.org/abs/2612.30357)<br>
  以画面人物为参照判断左右，把人体部位与朝向编码进视觉特征。
- [LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning](https://arxiv.org/abs/2612.30223) · [Project](https://lsm-vlm.github.io/demo)<br>
  用长期场景图和短期俯视图补足缺失视角，判断相对方向和路线。
- [I-CVA: Identity-Initialized Cross-View Adaptation for Compact Multimodal Models](https://arxiv.org/abs/2612.30038) · [GitHub](https://github.com/tejas1794/icva)<br>
  逐个融合相邻视图，检验小模型跨视角匹配和推理时的稳定性。
- [Turn or Move? Vision-Language Models Cannot Tell When the Camera Does Both](https://arxiv.org/abs/2612.29751)<br>
  将相机转动与平移设成相反方向，检验模型是否只看画面总偏移。
- [Where Do Spatial Answers Come From? Tracing Utility Across the Visual Scene](https://arxiv.org/abs/2612.28669)<br>
  干预目标、墙面与地板的特征，追踪哪些区域实际影响视频空间答案。
- [CrossViewReasoner: Spatial Reasoning for Active Perception](https://arxiv.org/abs/2612.28172) · [GitHub](https://github.com/ZhongyaoTuo/CrossViewReasoner)<br>
  根据已有视图选择下一个观察位置，改进相对位姿估计和重建。
- [Beyond Object-Centric Explanations: A Mechanistic View of Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.27517)<br>
  分区改动位置编码和注意力，分辨目标与背景对空间推断的贡献。
- [Measure, Don't Memorize: Scale-Equivariant Metric Grounding for 3D Large Language Models](https://arxiv.org/abs/2612.26381)<br>
  缩放点云场景，检查模型报出的物体长度是否同比例变化。
- [StreamReason: Observer-Centric Streaming Reasoning over Persistent Spatial Memory](https://arxiv.org/abs/2612.26331)<br>
  按提问时间和观察者位置，将持续积累的世界坐标转换为当前视角。
- [SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos](https://arxiv.org/abs/2612.26210) · [Project](https://github.com/Visionary-Laboratory/SceneCompiler) · [Project](https://visionary-laboratory.github.io/SceneCompiler)<br>
  依据问题选择能同时看清目标与参照物的少量视频帧。
- [SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2612.24114)<br>
  保持相机位置不变并改变朝向，检查不同画面下的全局空间判断。
- [Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action](https://arxiv.org/abs/2612.24106)<br>
  指定三维坐标系，要求模型算出平移量、旋转量和操作方向。
- [Fuse-to-Imagination: Geometrically Grounded Progressive Spatial Reasoning](https://arxiv.org/abs/2612.23932) · [GitHub](https://github.com/LittttleRed/fuse-to-imagination-code) · [Project](https://littttlered.github.io/fuse-to-imagination)<br>
  逐步拼合多个视图，再想象解题所需的新视角。
- [CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent](https://arxiv.org/abs/2612.20859) · [GitHub](https://github.com/fhfjsd1/CogSpace)<br>
  在交互式三维场景中记录物体的位置和尺度，供模型测量与推断。
- [Smart Laziness Makes Efficient Spatial Intelligence: Exploring View Compensation for Spatial MLLMs](https://arxiv.org/abs/2612.19776)<br>
  保存关键帧和视角变化带来的新增信息，压缩视频空间问答的输入。
- [From Scenes to Semantics: PersianClevr for Bilingual 3D Visual Reasoning](https://arxiv.org/abs/2612.19511) · [Data](https://huggingface.co/datasets/PrismaticLab/PersianClevr)<br>
  用英语和波斯语询问同一批三维场景中的相对位置和数量关系。
- [LiveSpace: Online Spatial Memory and Real-Time Reasoning for Streaming Spatial Intelligence](https://arxiv.org/abs/2612.18693) · [Project](https://github.com/YoungbeomYoo/LiveSpace) · [Project](https://youngbeomyoo.github.io/LiveSpace)<br>
  边看边构建空间记忆，答题时只调取相关视频片段和空间证据。
- [From Tokens to Physical Evidence: Query-Aware Visual Compression for Efficient 3D-VLMs](https://arxiv.org/abs/2612.18487) · [GitHub](https://github.com/qiaomu0516/Q3DPress) · [Project](https://qiaomu0516.github.io/Q3DPress)<br>
  按物体的三维位置合并多个视图，比较压缩前后的视频空间判断。
- [Spatial Context Sensitivity after RLVR in Small Vision-Language Models](https://arxiv.org/abs/2612.32788)<br>
  加入正确或冲突的辅助关系，比较强化学习前后的深度和远近判断。
- [Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding](https://arxiv.org/abs/2612.17323) · [Project](https://insait-institute.github.io/EvidenceThinker)<br>
  逐帧预测问题涉及物体的三维朝向框，再据此推断空间关系。
- [Do VLMs See Space Beyond Their Own Viewpoint?](https://arxiv.org/abs/2612.16701)<br>
  分别以观察者、物体和物体部位为参照，判断位置和朝向。
- [Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration](https://arxiv.org/abs/2612.16572)<br>
  控制点云失真方式，找出影响三维问答的几何误差并修复视觉特征。
- [Adaptive Spatial Reasoning with Evolving Visual Expert Selection](https://arxiv.org/abs/2612.15172)<br>
  根据空间问题选择视觉专家，融合语义、运动和几何线索。
- [Latent Geometry Compression for Spatially Intelligent Multimodal LLMs](https://arxiv.org/abs/2612.15037)<br>
  通过跨视图特征重建学习紧凑的几何表示，用于视频空间推理。
- [Follow the BEEP: Belief over Entities for Embodied Spatial Perception](https://arxiv.org/abs/2612.14252)<br>
  从多视图估计物体状态分布，根据不确定性选择下一处观察位置。
- [GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning](https://arxiv.org/abs/2612.13697)<br>
  同时输入和预测相机几何，学习从彩色图像推断空间关系。
- [HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2612.13006)<br>
  生成能区分两种空间假设的新视角，检查哪种解释符合场景。
- [WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild](https://arxiv.org/abs/2612.11709) · [GitHub](https://github.com/PolyU-VCLab/WorldGround3D) · [Project](https://polyu-vclab.github.io/WorldGround3D-page)<br>
  从单张照片中找出同时满足多条空间描述的目标并估计三维框。
- [SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation](https://arxiv.org/abs/2612.11628) · [GitHub](https://github.com/blinleaf/SpaVLA) · [Project](https://blinleaf.github.io/spavla)<br>
  改变物体和放置点的位置，让模型先解出空间指令再控制机械臂。
- [MapVLM: Hierarchical Map Understanding from Spatial Perception to Route-Level Reasoning](https://arxiv.org/abs/2612.10468)<br>
  从地图符号辨认地点，沿道路的连通关系推断完整路线。
- [Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry](https://arxiv.org/abs/2612.09691)<br>
  将深度编码进图像块的位置，改进真实距离与尺度判断。
- [Robo3DSG: Benchmarking Spatial Understanding in Vision-Language-Action Models](https://arxiv.org/abs/2612.09378)<br>
  改变参照物关系与实际间距，分别检查机器人选物和按关系摆放的能力。
- [SpaDAG: Planning and Learning with Checkable Task Graphs for Spatial Reasoning](https://arxiv.org/abs/2612.09018) · [Project](https://github.com/W-Ted/SpaDAG) · [Project](https://w-ted.github.io/publications/SpaDAG)<br>
  把空间问题拆成有依赖关系的子任务，分别执行并验证结果。
- [EgoLayout: Towards a Structured Human-Understandable Scene Representation from Egocentric Views](https://arxiv.org/abs/2612.08858) · [Project](https://egolayout.github.io)<br>
  从两三张第一人称图像恢复场景内指定物体的空间属性。
- [Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention](https://arxiv.org/abs/2612.08398)<br>
  利用注意力中的位置线索，校正小模型对方向和远近的判断。
- [Hit or Miss? Synthetic In-Context Demonstrations for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.07901) · [GitHub](https://github.com/lavi-unibg/synthetic-in-context-learning)<br>
  比较不同合成示例能否帮助模型判断真实图像中的物体关系。
- [UrbanAtlas: An Agentic Vision-Language Model for Spatio-Temporal Reasoning in Dynamic Urban Sensing](https://arxiv.org/abs/2612.07530)<br>
  对照城市场景的时空观测，匹配地点并推断位置顺序。
- [SpatialMem: Object-Level 3D Memory Boosts Spatial Understanding from Monocular Videos](https://arxiv.org/abs/2612.07511)<br>
  跨视角纠正物体误合并与重复计数，估算物间距离和房间面积。
- [UrbanAgentBench : Evaluating Multimodal Agents for Real-world Urban Task Solving in Fragmented Spatial Environments](https://arxiv.org/abs/2612.07105)<br>
  串联地图、卫星图与网页线索，按城市任务中的空间条件选择地点。
- [T4D: Comprehending the Dynamic World with MLLMs](https://arxiv.org/abs/2612.07012)<br>
  将三维点轨迹与视频画面结合，判断运动物体之间的关系变化。
- [SMVP: Multi-View Visual Token Pruning for Accelerating Vision-Language Spatial Understanding](https://arxiv.org/abs/2612.06846) · [Project](https://github.com/fanyunfeng-bit/SMVP)<br>
  筛选能保留多视图关系的图像块，分别测试距离、路线与方向判断。
- [Reason the Scene, Reconstruct the Space, Render the Unseen: TinkerCube for Spatial Intelligence](https://arxiv.org/abs/2612.06016)<br>
  在空间问答中联合预测目标视角的几何结构并生成相应画面。
- [GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning](https://arxiv.org/abs/2612.05871)<br>
  用双向注意力和多教师蒸馏，让模型边推断边标出点、框和轨迹。
- [OccReason-KITTI: A Benchmark for 3D Occlusion Reasoning](https://arxiv.org/abs/2612.05038)<br>
  区分遮挡后的未知空间和空地，判断驾驶视野中的潜在危险。
- [Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception](https://arxiv.org/abs/2612.04919)<br>
  从多个视角判断抓取后应朝哪个方向抽出物体，减少对邻近物体的扰动。
- [Mental Chronometry for Vision-Language Models: Claims of Spatial Simulation Need Controlled Cost Curves](https://arxiv.org/abs/2612.10529) · [Project](https://mental-chronometry.github.io)<br>
  按旋转角度比较推理成本，区分逐步空间模拟与重复尝试。
- [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349) · [Project](https://github.com/cvlab-kaist/Quartet4D) · [Project](https://cvlab-kaist.github.io/Quartet4D)<br>
  找出问题指定的参照物和视角，再计算目标的相对运动轨迹。
- [SpatialDarwin: Harness Evolution for Spatial Reasoning](https://arxiv.org/abs/2612.04338)<br>
  分别优化提示、工具和程序，比较它们对多视图空间推理的帮助。
- [CORO-V: Consistent Orientations of Multiple Objects in Video](https://arxiv.org/abs/2612.04204)<br>
  补充物体朝向与相机转动线索，检验左右判断和运动归因的变化。
- [SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.04110)<br>
  从图文指令提取相对运动意图，预测飞行后场景几何将如何变化。
- [SPARK: Path-Aware Experiential Self-Evolution for VLMs Spatiotemporal Reasoning](https://arxiv.org/abs/2612.03226)<br>
  对比依赖不同视觉证据的解题路径，复用视频时空推理经验。
- [SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents](https://arxiv.org/abs/2612.02447) · [GitHub](https://github.com/cvlab-kaist/SpatialPaw) · [Project](https://cvlab-kaist.github.io/SpatialPaw)<br>
  由视觉模型选择对象和关键帧，交给几何工具计算位置与运动。
- [Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding](https://arxiv.org/abs/2612.02015) · [Project](https://github.com/zhouzjj/CoSpatial-Bench)<br>
  更换参照物和关系词，选出对同一目标成立的全部位置描述。
- [Humans in Space: Benchmarking Dynamic Human-Grounded Spatial Reasoning](https://arxiv.org/abs/2612.00948) · [Project](https://hispace-bench.github.io/)<br>
  跟随人的转身、搬运与视线变化，推断前方有什么、物体去了哪里。
- [Recognition Gains, Compositional Gaps: Rethinking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2612.00896)<br>
  用同一批图像比较单项空间属性识别与多重空间约束的组合判断。
- [WebSpatial: A Benchmarking Framework of Spatial Intelligence via Web-based Runtime Environments](https://openreview.net/forum?id=0nPfx2aDes)<br>
  从网页图形和交互过程生成方向变换、关系判断与心理旋转题。
- [MammoGPS: A Benchmark for Visual Grounding, Perception, and Spatial Reasoning in Mammography](https://openreview.net/forum?id=rur6yVHoR5)<br>
  以乳头和胸肌为参照判断病灶位置，并用翻转图像检查方位偏差。
- [Latent Spatial Reasoning: Building Innate 3D Awareness via Latent-Space Distillation](https://openreview.net/forum?id=GYKRmOVktq)<br>
  将三维知识蒸馏为可查询的空间标记，在语言推断中按需调用。
- [Diffusion Thinking for Fast Long-Form Spatial Reasoning in Vision--Language Models](https://openreview.net/forum?id=lBRcoVJDrO)<br>
  用扩散模型并行生成中间推理步骤，缩短复杂空间题的作答时间。

### 2026-11

- [AuditMap: Self-Auditing Spatial Video Agents with Persistent Map](https://arxiv.org/abs/2612.00260) · [GitHub](https://github.com/weixingW/AuditMap)<br>
  对照视频核查三维测量工具的参数，发现错误后重看并更新地图。
- [MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning](https://arxiv.org/abs/2611.41423)<br>
  对照室内地图定位第一人称视角，将语言指令映射到连续坐标。
- [Palimpsest: Spatial Belief Improvement through Self-Evolving Agents](https://arxiv.org/abs/2611.40627)<br>
  先将视频中的物体和几何关系写成可执行场景，再据此回答问题。
- [GeoRecall: Streaming Spatial Reasoning through Cross-Level Geometry and Historical Evidence Re-reading](https://arxiv.org/abs/2611.40597)<br>
  在观察时融合视频和几何线索，回答空间问题时重读历史证据。
- [World As a Program: Programmable Spatial Reasoning for Multimodal LLMs](https://arxiv.org/abs/2611.40532)<br>
  把场景编写成可查询和修改的程序，用于空间问答与布局编辑。
- [RevealBelief: Calibrated Spatial Reasoning from Revealing Views](https://arxiv.org/abs/2611.40517)<br>
  根据局部视图生成多种可能的场景，新增观测后更新空间答案的概率。
- [Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs](https://arxiv.org/abs/2611.40471)<br>
  根据室内漫游的第一人称画面，还原走过的路径和到访位置。
- [Frontier-as-Token: Structured Spatial Reasoning for Zero-shot Object Navigation](https://arxiv.org/abs/2611.40343)<br>
  对照不同探索边界的位置与历史观测，比较下一步搜索方向。
- [SpatialProbe: Diagnosing Internal 3D Representations of Vision-Language Models for Fine-Grained Spatial Reasoning](https://arxiv.org/abs/2611.39740) · [Project](https://github.com/Bi8bo001/SpatialProbe) · [Project](https://bi8bo001.github.io/spatialprobe-website)<br>
  探查模型内部能否建立、变换并使用三维场景表征。
- [HeightProg: Typed Programs over Frozen Sensors for Metric 3D Question Answering on Aerial Images](https://arxiv.org/abs/2611.38730) · [GitHub](https://github.com/Avalon-S/HeightProg) · [Project](https://avalon-s.github.io/HeightProg)<br>
  单独给视觉语言模型补充高度测量值，分辨高度估算与计算错误。
- [Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation](https://arxiv.org/abs/2611.38702) · [GitHub](https://github.com/MingchaoQi/Robo3D-VLM) · [Project](https://mingchaoqi.github.io/Robo3D-VLM)<br>
  用三维点依次表示操作对象、接触点、放置位置和移动路径。
- [Structured 3D Scene Representations Improve VLM Spatial Reasoning](https://arxiv.org/abs/2611.38360)<br>
  逐项扰动物体清单里的三维信息，找出最影响空间问答的误差。
- [Seeing or Guessing? An Empirical Study of Biases in Spatial Reasoning for Vision-Language Models via Counterfactuals](https://arxiv.org/abs/2611.38120)<br>
  成对改变场景中的空间事实，区分视觉判断错误和语言先验干扰。
- [From Space to Math: Teaching MLLMs to Abstract Spatial Reasoning as Mathematics](https://arxiv.org/abs/2611.37699)<br>
  把场景中的空间问题转写成数学表达式，再求出答案。
- [SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence](https://arxiv.org/abs/2611.36849)<br>
  结合各角色的视角、观察历史和行动，推断他们掌握的空间信息。
- [GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development](https://arxiv.org/abs/2611.36351) · [GitHub](https://github.com/AllSpark-Research/GameAtlas) · [Project](https://allspark-research.github.io/GameAtlas)<br>
  对照游戏场景渲染图修改代码，检查场景布局等空间约束是否满足。
- [RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation](https://arxiv.org/abs/2611.35950) · [Project](https://github.com/YilinJ10/RevolveVLN) · [Project](https://yilinj10.github.io/RevolveVLN)<br>
  随相机移动更新历史视图的几何位置，按当前视角重算空间关系。
- [FeaXDrive2: Body-Scene Spatial Grounding for Feasibility-Aware Generative Driving](https://arxiv.org/abs/2611.34658)<br>
  保持行车轨迹不变而改变车身尺寸，判断车辆能否安全通过。
- [QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence](https://arxiv.org/abs/2611.33991)<br>
  定量区分物体运动和相机自运动，按不同参照系比较位移与速度。
- [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145) · [GitHub](https://github.com/dyfcalid/Lost-on-Campus) · [Project](https://dyfcalid.github.io/Lost-on-Campus)<br>
  在真实校园中预判前进后的视野，并在自身视角与全局坐标间定位。
- [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143) · [GitHub](https://github.com/rxjfighting/ROAM-Bench) · [Project](https://rxjfighting.github.io/ROAM-Bench)<br>
  边移动边搜集证据，核实房间与物体的方向、几何关系及位置变化。
- [SofaSpace: A Benchmark for Executable Visual Spatial Reasoning in Continuous Motion and Environment Construction](https://arxiv.org/abs/2611.32285)<br>
  规划刚体连续转弯的路径，反推可供物体完整通过的通道布局。
- [Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments](https://arxiv.org/abs/2611.32094)<br>
  从模拟诊室漫游视频构建场景记忆，再调用三维运算回答问题。
- [SpatialCraft: Evolving Procedural Intelligence from Experience and Skills for Spatial Reasoning Agents](https://arxiv.org/abs/2611.31475)<br>
  从同一道空间题的不同解法中提取可复用的操作步骤。
- [Seeking in Space: Benchmarking Purposeful Active Exploration of Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2611.31215)<br>
  分开考查主动选取观察位置、记住线索与利用线索推断空间关系。
- [Parsing Visual Latents for Multimodal Spatial Reasoning](https://arxiv.org/abs/2611.31021) · [GitHub](https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse)<br>
  解析视觉编码器中的几何特征，推断不同视图中物体的三维关系。
- [Spatial-Zero: Self-Evolving Spatial Reasoning in Vision-Language Models from Zero Data](https://arxiv.org/abs/2611.30424) · [GitHub](https://github.com/YutongLi2024/Spatial-Zero)<br>
  让模型自行生成训练题，学习距离、三维关系和视角转换。
- [VeriWorld: A Verifiable Visual SWE-Bench for Spatial Reasoning in 3D Environments](https://arxiv.org/abs/2611.30226) · [GitHub](https://github.com/VITA-Group/VeriWorld) · [Data](https://huggingface.co/datasets/yanyanzheng96/VeriWorld)<br>
  在三维环境中执行空间操作，用程序验证动作是否达到目标。
- [SpatialDuet: Bayesian task routing between a metric expert and a geometry expert for spatial intelligence](https://arxiv.org/abs/2611.29168)<br>
  按题目分配尺度估计和几何推断任务，在单图与视频上比较效果。
- [Bridging Blind Spots With Words: Decentralized Multi-View Spatial Reasoning via Language-Constrained Communication](https://arxiv.org/abs/2611.29112)<br>
  让视野受限的智能体交换文字线索，共同还原空间关系。
- [Seeing Right, Writing Wrong: Where Short Chain-of-Thought Breaks Spatial VQA](https://arxiv.org/abs/2611.28665) · [GitHub](https://github.com/MING-ZCH/seeing-right-writing-wrong) · [Project](https://ming-zch.github.io/seeing-right-writing-wrong)<br>
  让模型先写出空间关系，再检查错误描述是否压过原图证据。
- [S-Mind: Internalizing Multi-View Geometry for Spatial Intelligence](https://arxiv.org/abs/2611.28649)<br>
  把多视角几何压入少量标记，再从各个视角还原场景。
- [StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning](https://arxiv.org/abs/2611.27915) · [Project](https://xpeng-robotics.github.io/stereovlm)<br>
  结合双目图像，逐级推算点的位置、物体尺度与空间关系。
- [Spatial Query Execution as Verifiable Rewards for Multi-step Spatial Reasoning](https://arxiv.org/abs/2611.26787)<br>
  在可控场景中执行空间查询，用查询结果核对多步推断。
- [SpatialScout-V2: Can VLM Agents Actively Explore Real-World 3D Scenes and Localize Objects?](https://arxiv.org/abs/2611.26177)<br>
  在真实住宅中选择观测角度，跨视图估算并修正各物体的三维中心。
- [SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory](https://arxiv.org/abs/2611.25925)<br>
  积累使用视觉工具的经验，按定量空间问题选择测量步骤。
- [Thinking in Streams: Proactive Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2611.25865) · [GitHub](https://github.com/shamanneo/prospace) · [Data](https://huggingface.co/datasets/shamanneo/ProSpace-Bench)<br>
  预先给定空间条件，在视频播放中判断条件是否成立及成立时刻。
- [EgoWitness: Benchmarking Instance-Level Spatial Memory and Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2611.25849) · [Project](https://github.com/egowitness/EgoWitness)<br>
  从第一人称视频辨认同一物体，再计算不同时间和位置之间的关系。
- [TuringSpace: Grounding Spatial Intelligence in Action with Interactive CAPTCHAs](https://arxiv.org/abs/2611.25387)<br>
  把图形间的空间关系转为屏幕上的点击与拖动操作。
- [Space-X: Self-Evolving Spatial Agents Weaving Clues into Evidence Chains](https://arxiv.org/abs/2611.24004)<br>
  跟踪多视图线索的获取和匹配过程，定位证据缺失的步骤。
- [SpatialCast: Reading the 3D World via Cast Shadows](https://arxiv.org/abs/2611.22657)<br>
  根据投影阴影反推物体姿态、光源位置和观察视角。
- [SpatialMind: Adaptive Multi-Level Geometric Fusion for Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2611.22415) · [GitHub](https://github.com/zhaosb-star/SpatialMind)<br>
  根据空间问题动态选择并融合不同层次的三维特征。
- [CueClash: Frontier Vision-Language Models Judge 3-D Relations Close to the Picture Plane](https://arxiv.org/abs/2611.22180)<br>
  让二维投影与真实地面布局产生冲突，辨别三维判断依据。
- [Lost in the Hallway: Benchmarking Persistent Spatial Memory Across Revisits](https://arxiv.org/abs/2611.21485)<br>
  重访相似房间时辨认原来的地点，推断两次造访之间的物体变化。
- [Pros4D: Modeling Evolving 4D Worlds in Latent Space for Dynamic Spatial Reasoning](https://arxiv.org/abs/2611.19803)<br>
  用连续的四维场景表征回溯已发生的运动，预测接下来的位置变化。
- [SpaceMCP: Vision Language Model Spatial Reasoning via Model Context Protocol](https://arxiv.org/abs/2611.15680)<br>
  通过统一接口调用空间工具，处理视频与多视图中的关系问题。
- [RSLiveBench-UAV: A Continually Evolving Vision-Language Benchmark for Aerial Spatial Intelligence](https://arxiv.org/abs/2611.14953)<br>
  在视角与尺度不断变化的航拍画面中，跟踪同一目标并推断空间关系。
- [Sophon: A Procedural Diagnostic for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2611.14838) · [GitHub](https://github.com/zgazak/sophon)<br>
  去除物体、场景和纹理提示，用纯几何问题追踪空间信息流失的环节。
- [Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3](https://arxiv.org/abs/2611.14060) · [GitHub](https://github.com/chen4study-hub/where-vlms-get-left-right)<br>
  单独镜像不同模块的位置编码，追查模型判断左右的依据。
- [Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines](https://arxiv.org/abs/2611.11344) · [GitHub](https://github.com/tmlr-group/Spatial-Harness)<br>
  将场景写成可执行的物理状态，用模拟结果验证空间推断。
- [They Can See It but Not Say It: Iterative Self Knowledge Re-expression in Visual Reasoning Relative Pose Identification](https://arxiv.org/abs/2611.10483) · [GitHub](https://github.com/astudentuser/Codes_of_SKR-ID)<br>
  用无标注图像对纠正选项偏差，改善跨视角相对位姿判断。
- [WorldMind: Test-Time Scaling for Visual Spatial Reasoning through Latent World Simulation](https://arxiv.org/abs/2611.10151)<br>
  让视觉语言模型选择有用的空间变换，由世界模型模拟结果。
- [BEV3SR: Evidence-Aware 3D Spatial Reasoning from Video](https://arxiv.org/abs/2611.09816)<br>
  从深度视频构建带尺度的俯视图，按问题指定的参照系计算或查图。
- [AtariBench: Evaluating Spatiotemporal Reasoning of Vision-Language Models in Atari Gameplay](https://arxiv.org/abs/2611.08755)<br>
  从连续游戏画面推断物体的运动方向，再据此选择下一步动作。
- [CST-Bench: Benchmarking Counterfactual Spatial Transition Reasoning with Causal Transition On-Policy Self-Distillation](https://arxiv.org/abs/2611.07541)<br>
  移动或交换物体，检查哪些方位关系随之改变、哪些保持不变。
- [USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling](https://arxiv.org/abs/2611.06040)<br>
  从水下图像中的物体边界和几何线索推断空间关系。
- [Discarded or Unreachable? Diagnosing and Repairing Spatial Relation Failure in Vision--Language Similarity](https://arxiv.org/abs/2611.05565) · [GitHub](https://github.com/mahdims/vl-spatial-moment)<br>
  逐步检查图文对比模型在何处丢失左右方向，用局部特征恢复关系。
- [How Finely Can Vision-Language Models See Biology? Bio-VQA: A Benchmark for Taxonomic, Morphological, Spatial and Individual Reasoning](https://arxiv.org/abs/2611.05559)<br>
  从生物照片测量形态特征的尺寸，对照不看图时的估计误差。
- [Co-Occurrence Priors Override Visual Spatial Evidence: Understanding False Alarms in Vision-Language Models for Construction Struck-By Hazard Detection](https://arxiv.org/abs/2611.04112)<br>
  改变工人与挖掘机的间距，检验共现偏见是否引发碰撞风险误报。
- [FlowBench: Counterfactual Imagination Training for Spatial Intelligence](https://arxiv.org/abs/2611.03937) · [GitHub](https://github.com/liuyifan22/FlowBench)<br>
  改变物体运动条件，比较直接观察结果与想象运动后果的差距。
- [Trace4D: Grounded Spatiotemporal Reasoning via 4D State Sequences](https://arxiv.org/abs/2611.02759) · [Project](https://cvlab-kaist.github.io/Trace4D)<br>
  按时间排列三维状态，在视点变化时追踪物体间关系的演变。
- [Lie Routing Vision Language Models for View-Robust 3D Understanding](https://arxiv.org/abs/2611.02306)<br>
  根据相机旋转调整视觉特征，检验跨视角空间判断是否一致。
- [Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models](https://arxiv.org/abs/2611.02026) · [Project](https://github.com/Hyperwjf/ReconSpatial) · [Project](https://hyperwjf.github.io/ReconSpatial/)<br>
  在统一坐标系重建多视角布局，分开检查相对关系与绝对位置。
- [Spatial Reasoning in Multimodal Foundation Models: A Survey of Spatial Understanding in LLMs and VLMs](https://aclanthology.org/2026.aacl-long.67/)<br>
  按几何、拓扑和空间关系梳理多模态模型的任务与方法。

### 2026-10

- [When Depth Lies: Benchmarking Vision-Language Models on Mirror-Induced RGB-D Ambiguity](https://arxiv.org/abs/2610.41651) · [GitHub](https://github.com/EvaYin-cloud/MIRA-Bench)<br>
  在有镜面的场景中区分实物与倒影，检查错误深度对判断的影响。
- [Parse Before You Execute: Efficient Tool-Integrated Spatial Reasoning Agents with Executable Primitives](https://arxiv.org/abs/2610.41389)<br>
  先解析参照系、对象、状态和度量，再执行相应的空间计算。
- [GenDSR: Transferring Representations from Video Generation Models for Dynamic Spatial Reasoning](https://arxiv.org/abs/2610.41314)<br>
  将视频生成模型中学到的运动线索迁移到动态空间问答。
- [Where Do Vision Language Models Fail at 3D Reasoning?](https://arxiv.org/abs/2610.39639) · [GitHub](https://github.com/leduckhai/BedBench)<br>
  用三维物体的分色计数和组合判断，检查模型能否一致使用视觉事实。
- [DiFuse: Fusing Native Diffusion Representations for Spatial Reasoning in Unified Multimodal Models](https://arxiv.org/abs/2610.39609)<br>
  把扩散网络的中间特征用于统一多模态模型的空间判断。
- [Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video](https://arxiv.org/abs/2610.37619)<br>
  在第一人称网球视频中估算球的三维位置，预测击球前人和球的轨迹。
- [Representing the Unseen: Rethinking Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2610.37437)<br>
  比较俯视图和全景图在想象场景中判断距离与开放空间的作用。
- [Zhengrong-Spatial-Aware 1.0: Advancing 3D Multimodal Intelligence](https://arxiv.org/abs/2610.37216)<br>
  对比引入带尺度的三维点图和微调通用模型两种空间问答训练方案。
- [Learning and Reasoning with Geometry: How Generation Helps Spatial Understanding](https://arxiv.org/abs/2610.36022) · [GitHub](https://github.com/hku-sail/GeoUG) · [Project](https://yangr116.github.io/geoug-project-page)<br>
  对比训练时生成深度与新视角、推理时直接提供几何证据的效果。
- [ChronoReplay: One Answer Interface Is Not Enough for Streaming Spatial Intelligence](https://arxiv.org/abs/2610.34283)<br>
  按时间顺序重放不同形式的监督信号，同时学习方向判断和位移估计。
- [Humans in Space: Can MLLMs Construct Human-Centric Spatial Understanding via Active Exocentric Exploration?](https://arxiv.org/abs/2610.34149) · [GitHub](https://github.com/gtc-gh/SATE-Bench) · [Project](https://gtc-gh.github.io/SATE-Bench)<br>
  遇到人体遮挡时主动换角度观察，判断何时已有足够线索作答。
- [BEHAVIOR-Spatial Benchmark: Evaluating Spatial Understanding for Robotics](https://arxiv.org/abs/2610.34051)<br>
  改变布局或指定目标，对照空间问答、指点定位与机器人实际操作。
- [GeoLift: Grounding Video Spatial Reasoning in Explicit 3D Maps](https://arxiv.org/abs/2610.33558)<br>
  把视频各帧中的目标映射到共享三维坐标系，按真实尺度推断关系。
- [VoxProg: 3D Spatial Reasoning through Voxel Programming](https://arxiv.org/abs/2610.30127)<br>
  在体素网格中找出参照面和边界，计算符合指令的物体摆放姿态。
- [SpatialBrain: Spatial Intelligence Growing from Experience](https://arxiv.org/abs/2610.29317)<br>
  在空间问答中积累经验，学习何时重建、测量或切换参照系。
- [Think-Capture: Active 3D Geometry Acquisition for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.29232) · [GitHub](https://github.com/819346675/Think-Capture)<br>
  先找出问题涉及的物体，再按需补充几何信息以消除视角歧义。
- [S-Agent 2.0: Spatial Reasoning with a General Coding Agent](https://arxiv.org/abs/2610.28354)<br>
  用代码调取和更新场景记忆，复查空间题所需的视觉证据。
- [P$^3$-VLM: A Point-based Alternative for Grounded 3D Vision-Language Models](https://arxiv.org/abs/2610.28018)<br>
  用点替代三维框提示，检查空间问答是否依赖边框泄露的类别线索。
- [SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?](https://arxiv.org/abs/2610.26659) · [GitHub](https://github.com/JesseZZZZZ/SpatialScout)<br>
  限制探索步数，要求跨视图辨认同一物体并还原带尺度的三维地图。
- [Relational Spatial Alignment for Vision-Language-Action Models](https://arxiv.org/abs/2610.24705)<br>
  对齐三维特征间的关系，检验空间推断如何影响实际操作。
- [From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models](https://arxiv.org/abs/2610.24676) · [Project](https://fangzhou2000.github.io/projects/v2w)<br>
  主动选择新视角，结合相机位姿推断单张图中看不到的三维关系。
- [Do 3D Large Language Models Really Use 3D Evidence?](https://arxiv.org/abs/2610.24447)<br>
  改变物体高度或可用空间，检验三维模型能否依据场景纠正错误前提。
- [Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction](https://arxiv.org/abs/2610.23302)<br>
  依据指定参照系和方位反复校正预测，圈出物体附近的可用空地。
- [STRIDE: Evaluating Spatiotemporal Reasoning in Driving Edge Cases](https://arxiv.org/abs/2610.22795) · [GitHub](https://github.com/PlusLabNLP/STRIDE) · [Project](https://pluslabnlp.github.io/STRIDE)<br>
  从驾驶画面中追踪物体位置变化，推断异常路况可能导致的后果。
- [Thinking from Above: Efficient Spatial Reasoning with Bird's-Eye-View Visual Tokens](https://arxiv.org/abs/2610.22700)<br>
  将视频中同一位置的观测合并为俯视图，再回答空间问题。
- [EgoP$^{2}$C: Internalizing Plan-Perceive-Compose for Spatial Reasoning in Egocentric Video](https://arxiv.org/abs/2610.22681)<br>
  把规划、观察和整合证据的过程蒸馏进单个模型，回答空间问题。
- [DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.22356) · [GitHub](https://github.com/sumuru789/DK-VLM) · [Project](https://sumuru789.github.io/DK-VLM-website)<br>
  同时按图像块的输入位置和场景几何位置计算注意力。
- [MJev-Spatial: System One Spatial Intelligence via Native Attention Matching](https://arxiv.org/abs/2610.22276) · [GitHub](https://github.com/Fr0zenCrane/MJev-Spatial)<br>
  利用注意力投影给候选方位、数值或图像区域打分。
- [Hear, Localize, and Reason: Spatially Aware Scene Understanding for Audio-Visual LLMs](https://arxiv.org/abs/2610.21588)<br>
  结合声源与画面线索定位目标，判断各物体之间的空间关系。
- [DeSpatial: The devil of Agentic Spatial Reasoning Lies in 3D Itself](https://arxiv.org/abs/2610.20990)<br>
  把分散的感知结果统一到有尺度和重力方向的三维场景中。
- [DynThinker: Unifying Static 3D and Dynamic 4D Spatial Reasoning](https://arxiv.org/abs/2610.20598)<br>
  按场景语义选择几何和运动线索，共同训练静态与动态空间推断。
- [GeoThinker-$F$: Endogenous Predictive World Representations for Fast Spatial Intelligence](https://arxiv.org/abs/2610.20592)<br>
  从模型内部预测场景几何表征，减少空间推断时的额外编码。
- [Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence](https://arxiv.org/abs/2610.20312)<br>
  分析具身空间题的失败尝试，在后续解题时调整取证步骤。
- [Frame Evidence:A Benchmark for Reference Frames and Visual Evidence in Multi-Image Spatial Reasoning](https://arxiv.org/abs/2610.19564)<br>
  更换参照系或增删观察画面，检查空间答案是否随证据合理变化。
- [Towards a Data-Centric Understanding of Spatial Reasoning in Multimodal Large Language Models](https://arxiv.org/abs/2610.19108)<br>
  从训练数据的来源、标注和构造方式梳理空间推理方法。
- [Game2Real-Bench: Do Toy Games Reveal and Transfer to Real-World Visual Reasoning?](https://arxiv.org/abs/2610.18834) · [GitHub](https://github.com/QingAnLiu/Game2Real-Bench)<br>
  配对小游戏和真实场景中的空间任务，比较同一能力能否跨场景迁移。
- [GeoReader: Learning Latent Geometry for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.18694) · [GitHub](https://github.com/iris0329/GeoReader) · [Project](https://iris0329.github.io/georeader-homepage)<br>
  将图像中的几何特征译成模型可直接使用的距离与多视角线索。
- [What Makes a Good Visual Representation for Spatial Understanding in MLLMs?](https://arxiv.org/abs/2610.17844)<br>
  对照几何特征融合和蒸馏，比较两者对静态与动态空间问答的作用。
- [RoTA-Bench: Evaluating 3D Spatial Reasoning through Interactive Projection Alignment](https://arxiv.org/abs/2610.17665)<br>
  逐步旋转三维物体，使它的投影与给定的目标轮廓重合。
- [MemAct: Recalling the Past and Acquiring the Future for Streaming Spatial Understanding](https://arxiv.org/abs/2610.17640)<br>
  遇到遮挡或尺度不明时，选择回看历史画面或移动到新视角。
- [Geospatial Vector Geometry as a Native Spatial Modality for Vision-Language Models](https://arxiv.org/abs/2610.16769) · [Project](https://github.com/TXFR/GeoVector-VLM)<br>
  结合地理矢量数据、图像与文字指代，推断地物间的空间关系。
- [EvoSpatial: Experience-Driven Skill and Tool Evolution for Spatial Reasoning Agents](https://arxiv.org/abs/2610.16679)<br>
  按空间题的需要生成计算工具，结合执行结果修正已有解法。
- [ReTAC: Residual Test-Time Agentic Computation for Video Spatial Reasoning](https://arxiv.org/abs/2610.16315)<br>
  只为尚未解决的空间问题补充视频观测和推理步骤。
- [EgoAlign: Situated 3D Understanding without Situation Descriptions](https://arxiv.org/abs/2610.16176)<br>
  将场景转到智能体自身坐标系，在缺少姿态描述时回答方位问题。
- [A Decade of PhotoMappers: A Longitudinal Study of Crowdsourced Disaster Photos Geolocalization with Vision-Language Models and Geospatial Reasoning](https://arxiv.org/abs/2610.15403) · [GitHub](https://github.com/bobleegogogo/PhotoMappers-VLM)<br>
  对照灾害照片、街景与遥感图，区分整体布局和局部地标对定位的作用。
- [Same Space or Not: Benchmarking Spatial Intelligence Through Cross-View Contradictions](https://arxiv.org/abs/2610.23959)<br>
  比较同一房间的四个视角，找出哪一幅与其余画面的布局矛盾。
- [SpatialASM: Internalizing Active Mentalization for Spatial Reasoning](https://arxiv.org/abs/2610.13832)<br>
  从选取视角和想象新视图的示范中学习主动观察。
- [OccludeBench: Can VLMs Find What's Missing?](https://arxiv.org/abs/2610.13790) · [GitHub](https://github.com/addisonwu05/OccludeBench)<br>
  依据阴影、反射或场景布局推断被完全遮挡的物体。
- [S-Space: Exploring Spatial Workspace in Multimodal Language Models](https://arxiv.org/abs/2610.13527)<br>
  分开探测物体位置的内部表征与切换视角时的空间变换。
- [Mind the Spatial Gap: A Benchmark for Geospatial Reasoning and Constrained Spatial Editing](https://arxiv.org/abs/2610.12881)<br>
  先判断地图上的拓扑、次序和距离，再按同一组约束编辑几何布局。
- [Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models](https://arxiv.org/abs/2610.12696) · [Project](https://justintiensmith.github.io/Spa-Bench)<br>
  改变真实桌面布局，要求机械臂按大小和排列次序选物并按指定关系摆放。
- [SpaceCast-Bench: Evaluating Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12402) · [GitHub](https://github.com/ZJU-REAL/SpaceCast-Bench)<br>
  先观察场景，再推演干预后的空间变化，回答画面未展示的结果。
- [Distilling Routed 3D Privilege for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.12355) · [GitHub](https://github.com/ZJU-REAL/GPD)<br>
  训练时按需给教师提供三维线索，将空间判断能力蒸馏给学生。
- [Perception Test 2026: Challenge Summary and Extension to City-scale Audio-Visual Reasoning](https://arxiv.org/abs/2610.12081)<br>
  用城市步行长视频考查跨街区的空间判断和视听线索整合。
- [Seek-and-View Reasoning for Multi-View Spatial Understanding](https://arxiv.org/abs/2610.11810)<br>
  围绕空间问题规划新观察视角，用补充画面验证判断。
- [SpatialOPSD: Self-Distilling Spatial Intelligence from Verified Coding Agent Traces](https://arxiv.org/abs/2610.11366)<br>
  从可运行并经验证的代码轨迹中，学习独立完成空间推断。
- [AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding](https://arxiv.org/abs/2610.11060)<br>
  预测未来道路几何、可通行区域与潜在碰撞区，据此规划行车轨迹。
- [SpaTime: Streaming Vision-Language Models for Spatio-temporal Reasoning](https://arxiv.org/abs/2610.08713)<br>
  逐帧加入几何线索，学习何时已有足够依据回答时空问题。
- [SpatialChain: A Benchmark for Auditing Spatial Reasoning Faithfulness in VLMs](https://arxiv.org/abs/2610.06413) · [GitHub](https://github.com/spatialchain/SpatialChainBenchmark)<br>
  将空间问答的推理步骤与场景图核对，逐步检查关系是否有据可查。
- [Readout Blindness: VLM Scores Miss the Spatial Direction Their Frozen Encoders Retain](https://arxiv.org/abs/2610.06324)<br>
  根据图块中心的相对位移判断方向，与多模态模型直接回答作对照。
- [Rotated, but How Far? Diagnosing and Improving Object-Rotation Reasoning in VLMs](https://arxiv.org/abs/2610.05715)<br>
  识别物体是否旋转、转过多大角度，并比较不同视角下的旋转。
- [Have I Scene This Before? Spatially Grounded Conversational Memory for Complex Queries in Egocentric Assistants](https://arxiv.org/abs/2610.05526)<br>
  将对话事实绑定到三维物体，结合不同场景的几何线索做反事实推断。
- [Render to Reason: Novel-View Semantic Prediction Improves Spatial Understanding in VLMs](https://arxiv.org/abs/2610.05417) · [GitHub](https://github.com/yuqunw/R2R) · [Project](https://yuqunw.github.io/Render2Reason)<br>
  预测未见视角下的语义布局，帮助模型学习物体之间的几何关系。
- [Fine-Tuning VLM for Enhancing AI's Spatial Intelligence: Understanding 3D and 2D Rotations](https://arxiv.org/abs/2610.04206)<br>
  用二维和三维物体的旋转图像微调模型，分别测试转轴和角度。
- [Agentic AI with Structured CoT for Enhancing AI's Spatial Intelligence: Visualization and Reasoning of Rotation](https://arxiv.org/abs/2610.04188)<br>
  用立体旋转题比较不同的分步提示对视觉语言模型的影响。
- [From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2610.04139) · [Project](https://github.com/Brack-Wang/spatialmind) · [Project](https://brack-wang.github.io/spatialmind/)<br>
  从驾驶和日常第一人称视频中估计场景尺度，预测后续空间状态。
- [Seeing, Saying, but Not Using: From Reportable Spatial Facts to Usable States in Multimodal Large Language Models](https://arxiv.org/abs/2610.02876)<br>
  在冲突情境中检查模型能否把说得出的空间事实用于后续推断。
- [GeoLatent: Geometry-Guided Latent Structuring with Routed Optimization for 3D Reasoning](https://arxiv.org/abs/2610.02091)<br>
  将共性与差异几何信息分开对齐，辅助从平面图像推断三维关系。
- [From Reasoning Failures to Composable Video Spatial Intelligence](https://arxiv.org/abs/2610.01999)<br>
  将视频答题错误拆成证据、几何表征与推断三类，组合几何运算求解。
- [Spatial Reasoning in Large Vision-Language Models via Egocentric-to-Allocentric Transformation](https://aclanthology.org/2026.findings-emnlp.1782/)<br>
  将各视角下的局部关系转换为统一的场景坐标，完成多图推断。
- [Improving Allocentric Spatial Reasoning of VLMs via Perspective-conditional Prompt-based Contrastive Decoding](https://aclanthology.org/2026.findings-emnlp.1037/)<br>
  对比两种视角下的输出，让模型按指定物体的朝向判断方向。
- [Depth as Verifiable Geometric Feedback: Enhancing Spatial Reasoning in Multimodal Large Language Models](https://aclanthology.org/2026.findings-emnlp.2206/)<br>
  用深度信息核验模型推断的几何关系，为强化学习提供反馈。
- [AIVE: Active Imagined View Exploration for Visual Spatial Reasoning](https://aclanthology.org/2026.emnlp-main.967/)<br>
  根据视觉问题选择最有用的想象视角，减少反复搜索。
- [AeroVerifier: A Typed Spatial Verifier for Frozen Vision-Language Models in Aerial Visual Question Answering](https://aclanthology.org/2026.findings-emnlp.1125/)<br>
  从航拍画面确定指代对象与观察视角，再用三维几何核对位置关系。
- [From Perception to Simulation: Unveiling and Empowering Mental Spatial Dynamics in MLLMs](https://arxiv.org/abs/2611.22541)<br>
  不提供中间画面，要求模型在脑中逐步更新网格的空间状态。

### 2026-09

- [EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations](https://arxiv.org/abs/2612.08017) · [GitHub](https://github.com/3dlg-hcvc/EgoRecall) · [Project](https://3dlg-hcvc.github.io/EgoRecall)<br>
  结合相机与场景参照系，按观察顺序和空间关系找回视野外的物体。
- [KilometerVision: A New Frontier for Large-Scale Spatial Intelligence in VLMs](https://arxiv.org/abs/2609.39588) · [Project](https://perception-test-challenge.github.io/kilometervision.html)<br>
  从长达一公里的实景视频推断地理布局，检查路径整合能力。
- [4MT-VLM: How Coarse Is a VLMs Cognitive Map?](https://arxiv.org/abs/2609.39238)<br>
  固定地形布局并移除形状或颜色线索，检验认知地图保留多少细节。
- [Uruqi: Learning Spatial Cognition from Visual Experience](https://arxiv.org/abs/2609.39195)<br>
  从连续视觉观测学习物体位置随视角变化的规律。
- [Soft Spatial Reasoning](https://arxiv.org/abs/2609.38717) · [GitHub](https://github.com/rafiibnsultan/Soft_Spatial_Reasoning)<br>
  根据每步的不确定性保留多种候选解释，延后对空间关系的取舍。
- [SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision--Language Models](https://arxiv.org/abs/2609.38716) · [GitHub](https://github.com/rafiibnsultan/SpatialCORE)<br>
  依据定位置信度决定在推理时是否采用模型生成的区域线索。
- [GaugeVLM: Structuring Spatial Supervision with Measured Geometric Interventions](https://arxiv.org/abs/2609.38285)<br>
  精确移动物体和相机，检查多次观测中的空间关系判断能否自洽。
- [Imagine3D-LLM: Teaching MLLMs to Imagine 3D Scenes Before Answering](https://arxiv.org/abs/2609.38177) · [Project](https://github.com/cvlab-kaist/Imagine3D-LLM) · [Project](https://cvlab-kaist.github.io/Imagine3D-LLM)<br>
  用少量可学习标记汇总三维场景，先构造空间表征再回答问题。
- [InsightMap: Structured Spatial Modeling for Embodied Multimodal Reasoning](https://arxiv.org/abs/2609.37187)<br>
  将局部观察写入俯视地图，推断导航动作如何改变空间状态。
- [Spatial-OPSD: Self-Improving Spatial Reasoning via Label-Free Self-Distillation](https://arxiv.org/abs/2609.37055) · [GitHub](https://github.com/vermouth599/Spatial-OPSD)<br>
  从感知与重建工具获取三维线索，无需人工答案即可训练空间推理。
- [Decoding the Disaster: Multi-Task Geospatial Reasoning with Vision-Language Models and Crowdsourced Imagery for Disaster Mapping](https://arxiv.org/abs/2610.00302)<br>
  将灾区街景和遥感图像配对，核对拍摄地点并判断受灾程度。
- [LeRF: Learning Reference Coordinate Frames for Perspective Taking Reasoning](https://arxiv.org/abs/2609.36219)<br>
  显式建立各观察者的坐标系，回答随观察视角变化的方位问题。
- [Who Is Left of Whom? Tracing Spatial Evidence and Role Binding in Relative-Position Reasoning](https://arxiv.org/abs/2609.35486)<br>
  追踪位置线索和问题中两个物体的角色，检验左右关系为何颠倒。
- [WM-VLM: Probing Internal World Models for Interleaved Visual-Textual Reasoning](https://arxiv.org/abs/2609.34826) · [GitHub](https://github.com/yuh-zha/WM-VLM)<br>
  交替生成文字和中间画面，模拟二维与三维心理旋转。
- [VCN-Bench: A Video-Contextualized Navigation Benchmark for Spatial Reasoning over Prior Visual Experience](https://arxiv.org/abs/2609.34687)<br>
  根据先前看过的视频重建环境线索，在实际移动中调整导航路线。
- [Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos](https://arxiv.org/abs/2609.34630) · [Project](https://beyond3d-bench.github.io/website)<br>
  在第一人称视频中推断已被移走且不再可见的物体位置。
- [Geometric Encoding for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.34148)<br>
  将视频中的几何结构编码成上下文，供模型推断场景中的空间关系。
- [SpatialSkill: Self-Evolving Skills for Cross-View Spatial Reasoning](https://arxiv.org/abs/2609.34124) · [GitHub](https://github.com/vindahi/SpatialSkill)<br>
  在城市场景中验证跨视角对应关系，把可复用的步骤写入操作手册。
- [SpatialSpeak: QA-Native Reconstruction with Local and Global Context for Spatial Chain-of-Thought Reasoning](https://arxiv.org/abs/2609.33616) · [Project](https://github.com/yangcaoai/SpatialSpeak-VLM) · [Project](https://yangcaoai.github.io/SpatialSpeak)<br>
  同时询问局部标记点和全局物体中心，让模型从多视图恢复几何。
- [SceneScaffold: Active Scene-State Construction for Unified 3D Scene Understanding](https://arxiv.org/abs/2609.33518) · [GitHub](https://github.com/lixiangqi707/SceneScaffold)<br>
  构建场景状态，辅助区分必须依靠空间关系才能辨认的物体。
- [SphMind: Towards Robust, Training-Free VLM-based Spatial Reasoning with a 360 Camera](https://arxiv.org/abs/2609.33462) · [Project](https://empactlab.github.io/SphMind-NeurIPS-2026)<br>
  将全景图中的物体关系映射到球面，辅助跨区域方位判断。
- [Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models](https://arxiv.org/abs/2609.33109)<br>
  根据文字或框选提示，从单张或多张图像推断物体朝向与轴对称性。
- [CityToolVQA: Tool-Augmented Visual Question Answering for 3D Spatial Cognition in Urban Low-Altitude Environments](https://arxiv.org/abs/2609.32427)<br>
  根据城市场景的深度线索测量实际距离和物体尺寸。
- [DepthEvidence: Unifying Metric Depth Prediction and Geometric Reasoning in Multimodal Language Models](https://arxiv.org/abs/2609.31103)<br>
  先估计场景的真实深度，再比较物体远近并核对数值约束。
- [Beyond Spatial Benchmarks: From Spatial Reasoning to Navigation](https://arxiv.org/abs/2609.29934) · [GitHub](https://github.com/ylwhxht/Spatial-Nav)<br>
  检验空间问答能力向导航的迁移，并按目标和行进阶段提供空间监督。
- [Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding](https://arxiv.org/abs/2609.29835)<br>
  按单步或多步关系描述，在激光雷达点云中找到对应目标。
- [Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models](https://arxiv.org/abs/2609.29073)<br>
  把多视图检测结果放入共同坐标系，计算距离、尺寸和方位。
- [EgoTSR++: Egocentric Spatiotemporal Reasoning for Task Progress Understanding](https://arxiv.org/abs/2609.31751)<br>
  调换两张画面的顺序，检查模型是否依据物体布局判断任务进度。
- [OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation](https://arxiv.org/abs/2609.28798) · [Project](https://occ4m-sup.github.io/occ4m-supplementary)<br>
  追踪容器交换位置和视角变化，推断看不见的物体藏在哪里。
- [Small yet Assistive: Spatially-Aware Post-Training for Low Vision](https://arxiv.org/abs/2609.28757) · [GitHub](https://github.com/Shreyansh262/Small-Yet-Assistive) · [Project](https://smol-vl-blv.github.io/Smol-VL-BLV-website)<br>
  面向低视力用户，在图像描述中给出障碍物方向、距离和风险。
- [Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering](https://arxiv.org/abs/2609.26360)<br>
  结合户型图、场景图和探索记录，推断尚未进入的目标房间在哪里。
- [Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes](https://arxiv.org/abs/2609.25841)<br>
  以室内照片中已知尺寸的物体为标尺，推算其他物体的实际尺度。
- [INTCORT: Training-Free Spatial Reasoning Enhancement for Vision-Language Models via Input Transformations and Confidence Routing](https://arxiv.org/abs/2609.24813)<br>
  变换图像并反向提问，依据关系词的置信度校正空间判断。
- [ReSTI: A Source-Grounded Audit and Repair of STI-Bench](https://arxiv.org/abs/2609.24727) · [Project](https://github.com/pengzhansun/ReSTI) · [Data](https://github.com/pengzhansun/ReSTI/blob/main/annotations/resti.jsonl)<br>
  回查原始三维标注，修正相机与场景坐标错位及旋转平面错误。
- [OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents](https://arxiv.org/abs/2609.23407) · [GitHub](https://github.com/PKU-VaLuE-Lab/OmniEcho)<br>
  联合空间音频与画面判断声源方位、估算距离并选择导航方向。
- [Spatial-Interactor: Learning Spatial Reasoning through Interaction with the Observable Physical World](https://arxiv.org/abs/2609.23038)<br>
  从旁观物体变化到主动移动，再到连续交互，分阶段学习空间变化。
- [VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control](https://arxiv.org/abs/2609.19554)<br>
  从演示视频学习操作，在新布局下主动选视角并用实际坐标控制机械臂。
- [EgoPathBench: Evaluating Zero-Shot Egocentric Waypoint Decision-Making in Vision-Language Models](https://arxiv.org/abs/2609.16610)<br>
  从第一人称画面选择连续航点，检查局部选择能否连成可行路线。
- [Reasoning with Image Generation](https://arxiv.org/abs/2609.16409) · [GitHub](https://github.com/multimodal-ai-lab/reimagin)<br>
  生成新视图辅助多视角推断和碰撞预测。
- [SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes](https://arxiv.org/abs/2609.16233)<br>
  从室内多层级场景中推断房间、功能区和物体之间的空间关系。
- [PuzzleMate: Benchmarking MLLMs for Egocentric Puzzle Assistance](https://arxiv.org/abs/2609.14473)<br>
  从第一人称画面辨认拼图片的细微差异，指导下一步拼接。
- [Assisted Spatial Cognition Through Vision-Language Models](https://arxiv.org/abs/2609.12747)<br>
  从手机漫游视频恢复三维环境，估计使用者与周边物体的距离。
- [EgoSIS: From Factorized Visual Ego-Transitions to Motion-Canonical Spatial Evidence for UAV Reasoning](https://arxiv.org/abs/2609.08938)<br>
  通过光流对齐无人机的连续画面，区分相机运动与场景变化。
- [Human-Centric Image Captioning with Subject-Centered Spatial Understanding](https://arxiv.org/abs/2609.08300) · [GitHub](https://github.com/JHang2020/SPACE-Eval)<br>
  以画中人物为参照分辨左右，核对身体部位与接触物体是否对应。
- [MV-STRIDE: Enabling MLLMs to Master Multi-View Spatial Reasoning via Hierarchical Capability Modeling](https://arxiv.org/abs/2609.07258) · [GitHub](https://github.com/co1dspring/MV-STRIDE) · [Project](https://co1dspring.github.io/MV-STRIDE)<br>
  组合多个视角设置空间问答，排除只靠一张图就能解答的题目。
- [SpatialBlock: Enhancing Spatial Intelligence in LVLMs via Synthetic Block-Stacking Problem](https://arxiv.org/abs/2609.07064) · [GitHub](https://github.com/rsoohyun/SpatialBlock)<br>
  利用积木的投影和视角变化训练模型推断三维结构。
- [Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2609.06880) · [GitHub](https://github.com/mimo-owl/povbench-eval) · [Project](https://mimo-owl.github.io/POVBench)<br>
  从语境和画面推断说话者的观察位置，再解释指令中的相对方位。
- [Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning](https://arxiv.org/abs/2609.06004)<br>
  用测试图像中的几何一致性约束校正模型对距离和尺度的估计。
- [GraFT: A Training-Free Framework for Spatial Reasoning in Multimodal Large Language Models via 3D Scene Graphs](https://arxiv.org/abs/2609.03892)<br>
  用俯视图或场景图补充视频中不易直接观察的空间关系。
- [Unfold The World: Factorize 4D Properties in Reinforcing Spatial Reasoning](https://arxiv.org/abs/2609.03729)<br>
  将动态场景拆成多个几何子任务，分别训练空间和时间判断。
- [Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models](https://arxiv.org/abs/2609.01059) · [GitHub](https://github.com/InkMindSpace/Dyn-3D) · [Data](https://github.com/InkMindSpace/Dyn-3D/blob/main/data/Dyn-3D.jsonl)<br>
  用三维反事实渲染分离相机自运动与物体的真实运动。
- [VoxAnchor: Explicit Voxel-Semantic Grounding for Spatial Understanding in Videos](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/7697.pdf)<br>
  将单目视频各帧投到统一的体素网格中，估计物距和相机位移。
- [StreamSpatial: A Benchmark and Framework for Streaming 3D Visual-Spatial Reasoning](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/4616.pdf)<br>
  在视频流中按提问时刻回溯、判断和预测多个主体的三维关系。
- [Stand Up and Move: Benchmarking Interactive Spatial Intelligence in WalkerBench](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/11135.pdf)<br>
  在街景中主动移动，利用视差消除单一视角下的距离歧义。
- [Spatial Amsan: A Benchmark for Perception-Grounded Spatial Reasoning and Action Evaluation in Egocentric Manipulation](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/967.pdf)<br>
  在七巧板和木块拼图视频中跟踪接触关系，判断每步操作是否接近目标。
- [SEERBench: A Spatial Ego-Exo Reasoning Benchmark for MLLMs with a Simple Yet Effective Baseline](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8883.pdf)<br>
  联合第一人称与旁观视角，推断同一场景中的位置和相对方向。
- [MindBlock: Probing Spatial Assembly and Structure in Unified Multimodal Models](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/6769.pdf)<br>
  从多个方向生成积木视图，重建后检验拼装结构是否一致。
- [CabinSI: Omni-Cabin Spatial Reasoning through Explicit Visual Cognitive Maps](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/916.pdf)<br>
  将车内外多路画面投到同一俯视图，按乘客视角判断目标方位。

### 2026-08

- [Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering](https://arxiv.org/abs/2608.28762) · [GitHub](https://github.com/ASU-Suo-Lab/Inter-3D-VQA)<br>
  融合路口相机和激光雷达数据，推断交通参与者的三维时空关系。
- [UrbanGround: From Local Perception to Spatial Agency in a Real-Scale City](https://arxiv.org/abs/2608.27456) · [GitHub](https://github.com/UrbanGround/UrbanGround)<br>
  在香港三维街区中对照街景和地图，判断朝向、规划路线并避让行人。
- [Grounding Isn't Knowing: Do VLMs Need Object Localization for Spatial Reasoning?](https://arxiv.org/abs/2608.23074)<br>
  干预定位相关的视觉特征，观察物体关系判断是否随之改变。
- [Object-Uni: A Unified Model for Object-Centric Spatial Understanding and Controllable Generation](https://arxiv.org/abs/2608.22757)<br>
  用视角描述物体朝向，把同一画面中各实例与各自的姿态对应。
- [Improving Spatial-Temporal Reasoning in Video-Language Models with Structured Video Prompting](https://arxiv.org/abs/2608.28666)<br>
  为视频添加位置和时间标记，比较模型组织跨帧证据的能力。
- [OmniCAD: A Large-Scale Benchmark for 3D Spatial Reasoning in Robotics Assemblies](https://arxiv.org/abs/2608.22637)<br>
  从装配图推断零件的位置和朝向，检查配合关系与装配约束。
- [GUI-Primitives: Diagnosing Spatial Reasoning Failures in Vision-Language GUI Grounding](https://arxiv.org/abs/2608.21832) · [GitHub](https://github.com/Abrar2652/gui-primitives) · [Data](https://huggingface.co/datasets/kagnlp/gui-primitives) · [Project](https://abrar2652.github.io/gui-primitives/)<br>
  成对切换界面指令中的方位、包含或对齐条件，检查点击位置是否随之改变。
- [RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction](https://arxiv.org/abs/2609.27890)<br>
  结合场景图和目标框的几何关系，纠正与图像不符的方位描述。
- [Is Visual Prompting All You Need? Studying VLM Spatial Reasoning under Progressive Visual Scaffolds](https://arxiv.org/abs/2608.21170)<br>
  给方格添加坐标和规则标记，区分路径规划中的看图错误与规则错误。
- [StateTrace: An Object-Centric Framework for Hidden-State Spatiotemporal Reasoning in Long Videos](https://arxiv.org/abs/2608.18532)<br>
  结合物体轨迹、相互关系和状态变化，推断长视频中看不见的状态。
- [ChainSpace: A Chained-Reasoning Paradigm for Spatial Intelligence](https://arxiv.org/abs/2608.15788)<br>
  在多轮问答中跟踪空间状态，检查早期判断如何影响后续推断。
- [Toward AI-Friendly Cartography: Understanding How Color Design Influences Foundation Model Spatial Reasoning on Sequential Choropleth Maps](https://arxiv.org/abs/2608.15736)<br>
  改变分级设色地图的配色，检查区域识别、排序和空间分布判断。
- [AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models](https://arxiv.org/abs/2608.15605) · [GitHub](https://github.com/CKL9001/AlloEgo-VLM)<br>
  对同一图像分别按观察者和场景参照系提问，检查关系判断。
- [StateSight: Benchmarking Latent Spatial-State Reconstruction in Vision-Language Models](https://arxiv.org/abs/2608.20414)<br>
  折叠立方体展开图、推算遮挡积木数量，并统计网格连通区域。
- [SPARGen: Unifying Spatial Perception and Reasoning through Native Multimodal Generation](https://arxiv.org/abs/2608.14138)<br>
  用同一生成模型完成三维重建、逐点匹配和空间问题求解。
- [PolyComp: A Polycube-based Benchmark for Compositional 3D Spatial Reasoning in Multimodal Models](https://arxiv.org/abs/2608.14741)<br>
  从四组积木中选出能拼成指定立体形状的两个部件。
- [CoverPrune: Coverage-Driven Token Pruning for 3D VLMs via Optimal Transport](https://arxiv.org/abs/2608.13226) · [GitHub](https://github.com/Brucess/CoverPrune)<br>
  联合考虑位置、时间与外观，检验压缩后能否保留空间推理能力。
- [EgoMonth: A Month-Level Egocentric Video Benchmark for Long-Term Spatiotemporal Memory](https://arxiv.org/abs/2608.13113)<br>
  从长达一个月的第一人称视频回忆路线，跨视角推断方向。
- [AirForesight: Current-to-Future Spatial Map Imagination with Cross-Space Planning Consistency for UAV-VLN](https://arxiv.org/abs/2608.12835)<br>
  从稀疏航拍视图推演未来地图，核对图上路径与实际飞行方向。
- [Spatial Memory Agent: Experience-Grounded Procedural Memory for Spatial Intelligence](https://arxiv.org/abs/2608.12743)<br>
  保存解答空间问题时的操作经验，遇到相似问题时检索和复用。
- [Can Vision-Language Models Assess Proxemic Risk from Egocentric Robot Images?](https://arxiv.org/abs/2608.12515)<br>
  从机器人第一人称画面判断人与机器人的间距是否带来风险。
- [SCOUT: Unlocking Enhanced Spatial Reasoning via Structured Chain-of-Thought and Multi-Objective Process Reward](https://arxiv.org/abs/2608.12220)<br>
  分步检查空间推理过程，分别奖励正确的中间判断和最终答案。
- [Spatial intelligence in vision-language models: a comprehensive survey](https://link.springer.com/article/10.1007/s10462-026-11671-x) · [GitHub](https://github.com/vulab-AI/Awesome-Spatial-VLMs)<br>
  梳理视觉语言模型的空间任务、常见错误与改进方法。
- [Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models](https://arxiv.org/abs/2608.10864) · [GitHub](https://github.com/kietngt00/MVRD)<br>
  蒸馏不同视角中图像块间的相似度，让模型学习跨视角对应关系。
- [Chain-of-Spatial-Thoughts: Architecture-Agnostic Spatial Grounding for Vision Language Models](https://arxiv.org/abs/2608.10278) · [Project](https://mmahdavian.github.io/chain-of-spatial-thoughts)<br>
  将场景几何与物体空间属性蒸馏到隐含标记，辅助关系推断。
- [Advantage-Guided Gate: Reshaping Open-Ended Reasoning for Vision-Based Spatial Intelligence](https://arxiv.org/abs/2608.07987) · [Project](https://github.com/LingLin-ll/Advantage-Guided-Gate)<br>
  分别评估推理步骤和完整路径的价值，纠正空间问答中的决策错误。
- [Self-Evolving Neuro-Symbolic Skills for Tool-Augmented Spatial Reasoning](https://arxiv.org/abs/2608.07955)<br>
  将反复用到的感知与几何计算组合成可更新的空间工具。
- [GST-Bench: Can VLMs Develop Global Spatial Awareness from Video?](https://arxiv.org/abs/2608.05747)<br>
  对照局部和全局问题，检验从连续视频恢复整体空间布局的能力。
- [Trace, Verify, and Correct: A Training-Free Framework for Spatial Reasoning in Multimodal LLMs](https://arxiv.org/abs/2608.04759)<br>
  逐步记录空间推断的证据，查出并修正不一致的结论。
- [When Memory Lies: An Empirical Study of Spatial Memory Staleness in VLM Agents](https://arxiv.org/abs/2608.04574)<br>
  动态改变网格环境，检查模型能否识别过期的空间记忆并调整路线。
- [OmniRouting: A Semantic-Coupled Multimodal Benchmark for Constraint-Aware Spatial Reasoning in PCB Routing](https://arxiv.org/abs/2608.04434)<br>
  在间距、线宽和避障约束下，为电路板规划走线、过孔与布线层。
- [RECAP: Relation Evidence Calibration for Detecting Spatial Relation Hallucinations in Vision-Language Models](https://arxiv.org/abs/2609.26093) · [GitHub](https://github.com/SouthWinter/RECAP)<br>
  对照图像对相反空间关系的支持程度，筛出缺乏视觉依据的答案。
- [SEER: A Self-Grounded Evidence Interface for Controlled Spatial Relation Classification](https://arxiv.org/abs/2608.03631) · [GitHub](https://github.com/SouthWinter/SEER)<br>
  先定位题目指定的两个物体，再根据两者的布局判断空间关系。
- [SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2608.01709) · [Project](https://namhai1810.github.io/SpatialQuery)<br>
  从单张室内照片比较同类物体的实际距离，区分不同距离定义。
- [GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding](https://arxiv.org/abs/2608.00518)<br>
  按不同观察视角验证方位假设，消除三维指代表达中的歧义。
- [CrossProjection: Benchmarking Spatial Grounding across Projection and Section Views](https://arxiv.org/abs/2608.00473)<br>
  在建筑图纸间匹配同一结构，反推剖切位置并求出几何量。

### 2026-07

- [Distill What RGB Can Recover: Privileged 3D Evidence for RGB-Only Vision-Language Models](https://arxiv.org/abs/2608.00110)<br>
  比较哪些深度与位置信息经蒸馏后仍能用于纯彩色图像空间推断。
- [ViewMind3D: Modular View-Aware Inference for Training-Free 3D-QA](https://arxiv.org/abs/2607.28442)<br>
  根据问题选视图、定位物体，再借助俯视图解释相对位置。
- [SpatialCLI: Learning to Reason With Spatial Tools, Then Without Them](https://arxiv.org/abs/2607.27703)<br>
  训练模型调用空间工具，并测试脱离工具后能否独立判断。
- [Explainable and Resource-Efficient Spatial Reasoning in Multimodal LLMs for Decision-Critical Applications](https://arxiv.org/abs/2607.27145)<br>
  把物体间的上下、包含和接触关系写进提示，与深度线索一起判断。
- [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/abs/2607.27069) · [GitHub](https://github.com/SouthWinter/VCA)<br>
  对照有图与无图的二选一回答，区分猜对和依靠图像作出的判断。
- [MetaSpace: Metamorphic Testing for Spatial Cognition in Embodied Agents](https://arxiv.org/abs/2608.07533)<br>
  对同一场景施加受控变换，检查智能体的空间判断是否遵循变换规律。
- [Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests](https://arxiv.org/abs/2607.22864)<br>
  用堆叠结构逐级测试空间感知与心理旋转，区分错误发生在哪一步。
- [Be Consistent! Enhancing Robust Visual Reasoning in LVLMs with Consistency Constraints](https://arxiv.org/abs/2607.21722)<br>
  用同一图像的两种等价问法，检查空间关系判断是否一致。
- [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/abs/2607.21595) · [GitHub](https://github.com/Vegetebird/VLM-IE3D)<br>
  从彩色视频同时学习隐式和显式三维几何，辅助空间关系推断。
- [Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models](https://arxiv.org/abs/2607.21085)<br>
  引入三维几何证据，纠正二维画面造成的空间关系误判。
- [OrientSAM: Mitigating Camera-Centric Shortcut in Multimodal Spatial Reasoning via Orientation-Aware Spatial Alignment](https://arxiv.org/abs/2607.17657)<br>
  引入物体朝向，纠正模型在转换视角时仍沿用相机坐标的错误。
- [ConsiSpace: Learning Geometric Consistency Matters for Video Spatial Reasoning](https://arxiv.org/abs/2607.17599)<br>
  依据几何一致性组织多帧证据，并在训练中约束跨帧空间判断。
- [LenGuard-GPC: Length Guarding with Guided-Prompt Consistency for Spatial Reasoning Reinforcement Learning](https://arxiv.org/abs/2607.17243)<br>
  在多视图推理中约束回答长度，并比较有无提示时的预测。
- [Beyond Single Expert: Harmonizing Diverse Visual Priors in MLLMs for Spatial Understanding](https://arxiv.org/abs/2607.15054) · [GitHub](https://github.com/Visual-AI/ViPS) · [Project](https://visual-ai.github.io/vips)<br>
  结合多个视觉专家的先验，比较不同线索对空间推理的贡献。
- [CosFly-VLA: A Spatially Aware Vision-Language-Action Model for UAV Tracking](https://arxiv.org/abs/2607.15004)<br>
  把深度、距离和三维关系融入航拍训练，推断跟踪目标的位置与可见性。
- [SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents](https://arxiv.org/abs/2607.14543)<br>
  在危险动作前检查物体间的位置条件，并与不涉及空间的安全要求对照。
- [Towards Enhancing 3D Spatial Reasoning in Medical Multimodal Large Language Models](https://arxiv.org/abs/2607.13860) · [GitHub](https://github.com/2020420145009/hounsfield)<br>
  沿连续医学切片追踪同一结构，利用跨切片空间信息排除伪影。
- [Towards Spatial Supersensing in the Wild](https://arxiv.org/abs/2607.13681)<br>
  从连续数小时的实拍视频追踪观察者、物体和环境布局的变化。
- [GeoAnchor: Collaborative Reasoning via Latent Decomposition for 3D Spatial Understanding](https://arxiv.org/abs/2607.13454)<br>
  分别编码位置、相对朝向和场景结构，从图像推断三维关系。
- [DynTrace: Tracking Dynamic Object Evidence for 4D Spatio-Temporal Reasoning in MLLMs](https://arxiv.org/abs/2607.12503)<br>
  补偿视角改变带来的画面位移，跟踪运动物体的连续变化。
- [Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence](https://arxiv.org/abs/2607.12477) · [GitHub](https://github.com/IntelliSensing/Self-in-Space) · [Project](https://choucisan.github.io/publications/self-in-space)<br>
  对比无人机对外部场景和自身运动的判断，追踪飞行中的空间记忆。
- [DM-KG: A Novel Method for Boosting Spatial Cognition of Vision-Language Models in Street View Imagery](https://arxiv.org/abs/2607.12319)<br>
  从街景图提取物体间的钟点方位与直线距离，建立关系图辅助问答。
- [When Depth Is Better Told Than Shown: Depth-Ordinal Prompting for Vision-Language Spatial Reasoning](https://arxiv.org/abs/2607.11173)<br>
  把物体间的深度顺序写成文字，与直接输入深度图作比较。
- [ActiveFly-Bench: Aligning Embodied Question Answering with Vision-Language-Action for Aerial Embodied Perception](https://arxiv.org/abs/2607.10180)<br>
  航拍问答的空间子集要求调整观察视角，按左右等相对方位辨认物体。
- [MultiView-Bench: A Diagnostic Benchmark for World-Centric Multi-View Integration in VLMs](https://arxiv.org/abs/2607.08970) · [Data](https://huggingface.co/datasets/suijinru/MultiViewBench)<br>
  将局部视图统一到世界坐标系，检查模型是否掌握整个场景的布局。
- [Evaluation of Multilingual Ability to Use Spatial Deictic Expressions in Vision-Language Models](https://arxiv.org/abs/2607.07251)<br>
  依据说话者、物体与场景的位置，在多种语言中选择远近指示词。
- [SpaR3D-MoE: Adaptive 3D Spatial Reasoning from Sparse Views Meets Geometry-Inductive Mixture-of-Experts](https://arxiv.org/abs/2607.06620)<br>
  从少量彩色视图提取几何信息，按问题选择专家推断三维关系。
- [CAIRN: Cross-Room 3D Scene Understanding with Topology-Aware Large Multimodal Models](https://arxiv.org/abs/2607.06534) · [GitHub](https://github.com/OceansDepp/CAIRN) · [Project](https://oceansdepp.github.io/cairn_web)<br>
  结合物体间的位置关系和房间连通性，推断跨房间的空间关系。
- [HoloCount: A Holistic Visual Counting Benchmark for MLLMs](https://arxiv.org/abs/2607.06420) · [Project](https://github.com/MM-MVR/HoloCount) · [Project](https://mm-mvr.github.io/HoloCount)<br>
  在计数题中按物体间的位置关系筛选目标，再组合条件求出总数。
- [Ground3D-LMM: Fine-Grained 3D Point Grounding and Spatial Reasoning with LMM](https://arxiv.org/abs/2607.05493)<br>
  指出所测量的三维区域，估算尺寸、厚度、间隙和距离。
- [Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering](https://arxiv.org/abs/2607.04079)<br>
  按三维位置在线删去重复观测，分项检查路线、方向和尺度判断。
- [MentalThink: Shaping Thoughts in Mental SVG World](https://arxiv.org/abs/2607.03530)<br>
  用可编辑的矢量图记录场景，逐步修改图形完成空间推断。
- [R3D: Quantitative 3D Spatial Reasoning for Egocentric Wearables](https://arxiv.org/abs/2607.02921)<br>
  利用可穿戴设备记录的第一人称画面，估算物体间距和体积。
- [SpaceEra++: A Unified Framework Towards 3D Spatial Reasoning in Video](https://arxiv.org/abs/2607.01784)<br>
  按场景覆盖与物体语义选帧，用绝对坐标和相对关系约束物体位置。
- [SciReC: Diagnostic Evaluation of Multimodal, Multi-Turn Relational Reasoning with Adaptive Interaction](https://arxiv.org/abs/2608.27461)<br>
  从科学图文的多轮问答中单独测量空间关系推理，区分关系和记忆错误。
- [OmniView-Space: Reinforcing Spatial Reasoning via Multi-Perspective Spatial Mapping](https://arxiv.org/abs/2607.00881)<br>
  从多个视角重排场景几何，训练模型借助认知地图回答空间问题。
- [MindEdit-Bench: Benchmarking Object-Level Counterfactual Spatial Reasoning in VLMs from In-the-Wild Photos](https://arxiv.org/abs/2607.00491) · [Data](https://huggingface.co/datasets/ZODAOfficial/MindEdit-Bench) · [Project](https://zoda.zone/benchmarks/mindedit-bench/)<br>
  根据室内场景的三张照片，推断假设改变某件物品后的空间关系。
- [GRASP: Awakening Latent Spatial Reasoning in LVLMs via Training-free Geometric Rectification](https://openreview.net/forum?id=U7ZEioVmGC)<br>
  用几何变换构造对照图，修正模型对物体位置关系的判断。
- [AffIn-Space: Learning Affine-Invariant Representations for 3D Spatial Understanding with MLLMs](https://openreview.net/forum?id=ZRymA5ujIZ)<br>
  分离物体几何和相机姿态，检查观察距离与视角变化对判断的影响。
- [PseudoGD: Enhancing Spatial Reasoning in Vision-Language Models through Pseudo Geometric Knowledge Distillation](https://aclanthology.org/2026.findings-acl.1539/)<br>
  从普通二维图像提取伪几何监督，让视觉编码器学会三维空间问答。
- [E-ViC: Reasoning Beyond Text via Embodied Visual Chain for Spatial Intelligence](https://aclanthology.org/2026.acl-long.1870/)<br>
  让模型在推理中主动改变观察视角，获取判断空间关系所需的线索。
- [Diagnosing Spatial Consistency across Perspectives and Viewpoints in Large Vision-Language Models](https://aclanthology.org/2026.acl-long.1514/)<br>
  切换观察者与观察位置，检查模型在不同视角下的空间判断是否相容。
- [Answering Cross-Dimensional Geometric Visual Questions by Multi-constraint Spatial Reasoning](https://aclanthology.org/2026.findings-acl.1656/)<br>
  从平面展开图推断折叠后各面是否相邻或相对，再核对纹理朝向。
- [SpatioLM: Towards General Physical Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2608.01899) · [GitHub](https://github.com/xiaomi-research/spatio-lm)<br>
  通过轻量视觉模块提取模型已有的空间信息，检验空间问答与感知表现。

### 2026-06

- [Technical Report of RoboSpatial Challenge at CVPR 2026: Selective Reasoning Activation and Reference-Frame Disambiguation for Embodied Spatial Reasoning](https://arxiv.org/abs/2606.31645) · [GitHub](https://github.com/YuxiangXie2003/RoboSpatialBrain)<br>
  按具身任务类型切换推理提示，判断场景关系和放置可行性。
- [AeroVerse-SatAgent: UAV-Satellite Collaborative Spatial Reasoning Inspired by the Dual Visual Pathway Theory of Cognitive Neuroscience](https://arxiv.org/abs/2606.31467)<br>
  对齐无人机与卫星视图，利用俯视几何消除遮挡和视角变化带来的歧义。
- [Decodable Is Not Grounded: A Vision-Ablation Arbiter for VLM Spatial Reasoning](https://arxiv.org/abs/2606.31257)<br>
  用灰图替换原图，区分内部空间信号来自视觉证据还是既有偏见。
- [ScAle: Attention Head Scaling as a Minimal Adapter for Spatial Reasoning in Vision Language Models](https://arxiv.org/abs/2606.29579)<br>
  只调整注意力头的缩放系数，检验模型能否学会空间关系。
- [ReScene: Structured Indoor Scene Reconstruction from Multi-View Captures](https://arxiv.org/abs/2606.28060)<br>
  从室内场景构造问答，分别测试距离、相对位置、视角和计数。
- [SpatialUAV: Benchmarking Spatial Intelligence for Low-Altitude UAV Perception, Collaboration, and Motion](https://arxiv.org/abs/2606.27876) · [GitHub](https://github.com/Hyu-Zhang/SpatialUAV) · [Data](https://huggingface.co/datasets/iLearn-Lab/SpatialUAV)<br>
  比较不同无人机及空地视角下的物体相对位置与运动方向。
- [From Hallucination to Grounding: Diagnosing Visual Spatial Intelligence via CRISP](https://arxiv.org/abs/2606.26535) · [GitHub](https://github.com/iiyamayuki/CRISP-Bench)<br>
  以带真实尺度的三维场景图核对隐含感知与显式推断是否一致。
- [Graph it first! Enabling Reasoning on Long-form Egocentric Videos through Scene Graphs](https://arxiv.org/abs/2606.25842)<br>
  从第一视角视频维护物体位置和进出容器的记录，分别测试位置与运动判断。
- [Dense Reward for Multi-View 3D Reasoning with Global Maps and Local Views](https://arxiv.org/abs/2606.23557)<br>
  分别奖励建图、选取视角和从自身视角定位目标三个步骤。
- [SATURN: Symbolic Spatial Reasoning for Multi-Perspective Grounding](https://arxiv.org/abs/2606.22694)<br>
  将不同观察者的视角写进空间谓词，再用程序组合多步关系。
- [OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs](https://arxiv.org/abs/2606.22617)<br>
  在车载多相机画面间建立对应关系，结合相机位姿推断深度与几何。
- [MapReason-OSM: Can Vision-Language Models Make Graph-Verifiable Mobility Decisions from Street Maps ?](https://arxiv.org/abs/2606.22597) · [GitHub](https://github.com/Vi-Sri/mapreason-osm)<br>
  从街道图选择路线、设施位置与停车点，用路网代价核验决策。
- [CVSBench: A Comprehensive Benchmark for Cross-view Spatial Reasoning and Dreaming](https://arxiv.org/abs/2606.22476) · [Data](https://huggingface.co/datasets/zlyzlyzly/CVSBench)<br>
  对照卫星图和街景图，匹配地面物体并核对场景布局是否一致。
- [S-Agent: Spatial Tool-Use Elicits Reasoning for Spatial Intelligence](https://arxiv.org/abs/2606.20515) · [Project](https://github.com/Ropedia/S-Agent) · [Project](https://Ropedia.github.io/S-Agent)<br>
  先在图像中定位物体，再调用三维工具获取作答所需的几何量。
- [SpatialSV: Internalizing Interpretable 3D Spatial Awareness in MLLMs via Task-Oriented Visual Supervision](https://arxiv.org/abs/2606.19915)<br>
  训练模型将二维视觉特征还原为三维结构，为空间回答提供依据。
- [OneCanvas: 3D Scene Understanding via Panoramic Reprojection](https://arxiv.org/abs/2606.19253) · [GitHub](https://github.com/baranowskibrt/onecanvas) · [Project](https://baranowskibrt.github.io/onecanvas)<br>
  将多幅图像重投影到同一全景画布，以深度和方位推断空间关系。
- [SpaCE: Rethinking Spatial Capacity and Generalization in Multi-Frame Multimodal Large Language Models](https://arxiv.org/abs/2606.23717)<br>
  从理论上分析多帧输入条件下的空间推理能力、样本需求与泛化。
- [Reinforcing Dual-Path Reasoning in Spatial Vision Language Models](https://arxiv.org/abs/2606.17539)<br>
  在直接推断和先定位再计算之间选择，处理深度与距离问题。
- [FARM: Find Anything using Relational Spatial Memory](https://arxiv.org/abs/2606.15476)<br>
  从多视角记忆中检索物体，逐项核对指令里的相对位置约束。
- [Keep It in Mind: User Centric Continual Spatial Intelligence Reasoning in Egocentric Video Streams](https://arxiv.org/abs/2606.15200) · [GitHub](https://github.com/cocowy1/UCS-Bench)<br>
  按用户当下的视角提问，检验第一人称视频中的空间记忆更新。
- [SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning](https://arxiv.org/abs/2606.13673)<br>
  让模型编写程序组合空间操作，比较不同工具接口下的推理效果。
- [Perceive, Interact, Reason: Building Tool-Augmented Visual Agents for Spatial Reasoning](https://arxiv.org/abs/2606.12830)<br>
  结合感知工具和交互操作，按问题需要改变视觉输入并追踪空间关系。
- [SVoT: State-aware Visualization-of-Thought for Spatial Reasoning via Reinforcement Learning](https://arxiv.org/abs/2606.11770)<br>
  交替更新图示和文字描述，检查多步空间操作后的状态。
- [Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning](https://arxiv.org/abs/2606.11719)<br>
  根据模型答错的空间问题迭代构造训练数据。
- [Reason, Then Re-reason: Cross-view Revisiting Improves Spatial Reasoning](https://arxiv.org/abs/2606.11683) · [Project](https://zhenjiemao.github.io/ReRe)<br>
  先根据原视频形成空间假设，再从其他视角回看并修正判断。
- [4DP-QA: Scalable QA for 4D Perception in Vision Language Models](https://arxiv.org/abs/2606.11568) · [Project](https://research.nvidia.com/labs/lpr/4dpqa/)<br>
  分别控制物体与相机的运动，用视频问答检验两类运动能否区分。
- [VeriSpace: Spatially Grounded Action Verification for Vision-Language-Action Models](https://arxiv.org/abs/2606.10568)<br>
  依据物体位置与几何约束，逐个检查候选动作是否可行、能否接近目标。
- [CoCoSI: Collaborative Cognitive Map Construction for Spatial Intelligence](https://arxiv.org/abs/2606.10401)<br>
  多个智能体共同构造认知地图，将局部观察合并为空间记忆。
- [SpatialWorld: Benchmarking Interactive Spatial Reasoning of Multimodal Agents in Real-World Tasks](https://arxiv.org/abs/2606.09669)<br>
  在多个模拟环境中主动搜集第一人称视觉线索，规划家务、出行等任务。
- [SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning](https://arxiv.org/abs/2606.08992)<br>
  结合导航进度和分层场景记忆，分析物体间关系并预测下一步方向。
- [AlloSpatial: Agentic Harness Framework for Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2606.08952)<br>
  在固定的场景坐标中查询拓扑、通行条件和路径，辅助跨视角推理。
- [Skill-3D: Evolving Scene-Aware Skills for Agentic 3D Spatial Reasoning](https://arxiv.org/abs/2606.07436)<br>
  按场景存储已成功的工具调用步骤，在新的三维问题中复用。
- [Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors](https://arxiv.org/abs/2606.06891) · [GitHub](https://github.com/hanxunyu/Stream3D-VLM) · [Project](https://stream3d-vlm.github.io/)<br>
  逐帧补入几何线索，在视频流中判断何时作答并推断三维关系。
- [Thinking with Imagination: Agentic Visual Spatial Reasoning with World Simulators](https://arxiv.org/abs/2606.06476) · [Project](https://github.com/ZCMax/Thinking-With-Imagination) · [Project](https://zcmax.github.io/projects/Thinking-With-Imagination)<br>
  由视觉语言模型选择观察动作，让世界模型生成新视图辅助判断。
- [Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models](https://arxiv.org/abs/2606.05833)<br>
  从三维模型蒸馏几何知识，减少视频各帧之间的空间表征冲突。
- [PlanBench-V: A Spatial Planning Map Benchmark for Vision-Language Models](https://arxiv.org/abs/2606.05744)<br>
  读取国土空间规划图，判断地物间的相邻、连通、排列次序和距离。
- [LongSpace: Exploring Long-Horizon Spatial Memory from Perception to Recall in Video](https://arxiv.org/abs/2606.05677)<br>
  用房间漫游视频区分场景感知、关系判断与长时间后的空间回忆。
- [Imaginative Perception Tokens Enhance Spatial Reasoning in Multimodal Language Models](https://arxiv.org/abs/2606.03988)<br>
  补出未见视角的画面，完成换位观察、路径追踪和多视图计数。
- [OVO-S-Bench: A Hierarchical Benchmark for Streaming Spatial Intelligence in Multimodal LLMs](https://arxiv.org/abs/2606.03890) · [GitHub](https://github.com/InternLM/OVO-S-Bench) · [Data](https://modelscope.cn/datasets/JoeLeelyf/OVO-S-Bench/) · [Project](https://internlm.github.io/OVO-S-Bench/)<br>
  结合第一人称视频中已离开视野的线索，推断地点和环境布局。
- [Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching](https://arxiv.org/abs/2606.03577) · [GitHub](https://github.com/aim-uofa/ReasonMatch) · [Project](https://aim-uofa.github.io/reasonmatch)<br>
  在视角相距较远的图像间寻找对应点，比较视角跨度与匹配粒度。
- [Zero-Shot 3D Question Answering via Hierarchical View-to-Token Transportation](https://arxiv.org/abs/2606.03100)<br>
  联合筛选视角与图像块，比较不同选帧策略对距离和方位判断的影响。
- [Consistent Yet Wrong: Evidence Insensitivity in Spatial Vision-Language Models](https://arxiv.org/abs/2606.02742)<br>
  改变观察角度，检查模型的距离估计是否随可用视觉证据更新。
- [MASER: Modality-Adaptive Specialist Routing for Embodied 3D Spatial Intelligence](https://arxiv.org/abs/2606.02463)<br>
  根据具身空间问题选择彩色图、深度图、点云等输入的合适组合。
- [Active Exploring like a Pigeon: Reinforcing Spatial Reasoning via Agentic Vision-Language Models](https://arxiv.org/abs/2606.02459)<br>
  主动切换视角更新物体位置和朝向，用程序检验空间关系。
- [Mechanistic Diagnostics of Spatial Lexical Bias in Multimodal Large Language Model Spatial Reasoning](https://arxiv.org/abs/2606.01914)<br>
  在空间二选一问题中增加干扰选项，定位语言模块的方位词偏好。

### 2026-05

- [Target Viewpoint Reproduction: Benchmarking and Post-Training Vision-Language Models for Active Spatial Control](https://arxiv.org/abs/2606.01247) · [GitHub](https://github.com/aim-uofa/TVRBench)<br>
  按参考图调整观察位置和朝向，检验能否精确复现目标视角。
- [Distilling Neuro-Symbolic Programs into 3D Multi-modal LLMs](https://arxiv.org/abs/2606.01215) · [GitHub](https://github.com/oceanflowlab/APEIRIA)<br>
  把三维符号程序改写成推理步骤，教模型逐项验证物体间的空间关系。
- [Reasmory: 3D Reconstruction as Explicit Memory for VLMs Spatial Reasoning](https://arxiv.org/abs/2606.00963)<br>
  在重建的三维场景中执行查询程序，切换相机视角验证空间判断。
- [Multi-Turn Multi-Agent Dialogue for Collaborative Reconstruction Improves VLM Performance on Spatial Reasoning, But Only Barely](https://arxiv.org/abs/2605.31387)<br>
  让持有不同视图的智能体多轮对话，共同重建场景的空间结构。
- [SpatialAct: Probing Spatial Reasoning-to-Action Capabilities of VLM Agents in 3D Scenes](https://arxiv.org/abs/2605.31148) · [GitHub](https://github.com/tsinghua-fib-lab/SpatialAct) · [Data](https://huggingface.co/datasets/Tianhui-Liu/SpatialAct) · [Project](https://tianhui-liu.github.io/projects/SpatialAct/)<br>
  在三维场景中根据观测还原布局，把物体间的位置关系转成连续动作。
- [Seeing Isn't Knowing: Do VLMs Know When Not to Answer Spatial Questions (and Why)?](https://arxiv.org/abs/2605.30557) · [GitHub](https://github.com/zhangyuejoslin/SpatialUncertain_code) · [Project](https://zhangyuejoslin.github.io/spatialuncertain)<br>
  在二维投影不足以确定三维关系时，检查模型能否识别并说明歧义。
- [Grounded 3D-Aware Spatial Vision-Language Modeling](https://arxiv.org/abs/2605.30307)<br>
  在空间推理过程中标记图像区域，并从单幅图像推算目标三维框。
- [Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning](https://arxiv.org/abs/2605.30231) · [Project](https://github.com/danielchyeh/GASP) · [Project](https://danielchyeh.github.io/GASP)<br>
  将三维空间先验注入语言模型的中间层，增强几何关系推断。
- [Why Far Looks Up: Probing Spatial Representation in Vision-Language Models](https://arxiv.org/abs/2605.30161) · [Project](https://cheolhong0916.github.io/whyfarlooksup.github.io)<br>
  用最小差异图像对检查模型是否混淆画面上下与真实远近。
- [Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models](https://arxiv.org/abs/2605.29074)<br>
  从机器人视角判断物体关系和跨视图对应，再推断抓取点和轨迹。
- [SSR3D-LLM: Structured Spatial Reasoning via Latent Steps for Fine-Grained Grounding in Unified 3D-LLMs](https://arxiv.org/abs/2605.28490)<br>
  依次核对描述中的空间条件，在三维场景中逐步排除不符对象。
- [Q-GeoMem: Question-Guided Geometric Memory for Video Spatial Reasoning](https://arxiv.org/abs/2605.27318)<br>
  按视频问题筛选跨视角几何证据，减少长期记忆中的无关内容。
- [How and What to Imagine? Visual Thinking in Unified Multimodal Models for Cross-View Spatial Reasoning](https://arxiv.org/abs/2605.27310) · [GitHub](https://github.com/MyLittleChange/VDrop)<br>
  训练时遮去部分视图，分析生成的中间图像如何帮助跨视角推理。
- [Extending Embodied Question Answering from Perception to Decision](https://arxiv.org/abs/2605.25813)<br>
  分别考查静态布局、物体位置以及场景变化对下一步决策的影响。
- [ProSR: Process-Shaped Spatial Reasoning for Reliable Chain-of-Thought in VLMs](https://arxiv.org/abs/2605.25524)<br>
  在训练中约束取证步骤，让模型依照图像推断空间关系。
- [Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence](https://arxiv.org/abs/2605.25334)<br>
  从彩色图像分别学习场景的整体三维结构和物体的精确尺度。
- [EgoProx: Evaluating MLLMs on Egocentric 3D Proximity Reasoning Across a Cognitive Hierarchy](https://arxiv.org/abs/2605.24456)<br>
  从第一人称画面判断物体在三维空间中的远近关系。
- [SPACENUM: Revisiting Spatial Numerical Understanding in VLMs](https://arxiv.org/abs/2605.23898)<br>
  在动作幅度、坐标数值与可见空间布局之间进行双向转换。
- [Cambrian-P: Pose-Grounded Video Understanding](https://arxiv.org/abs/2605.22819)<br>
  逐帧预测相机位姿，帮助模型将视频中的多次观察对齐到同一空间。
- [VGenST-Bench: A Benchmark for Spatio-Temporal Reasoning via Active Video Synthesis](https://arxiv.org/abs/2605.22570) · [GitHub](https://github.com/zinosii/VGenST-Bench) · [Project](https://zinosii.github.io/VGenST-Bench)<br>
  控制合成视频的尺度、视角和场景动态，分开考查感知与时空推断。
- [SpaceDG: Benchmarking Spatial Intelligence under Visual Degradation](https://arxiv.org/abs/2605.22536)<br>
  对照清晰与退化图像，检查画质变化对空间判断的影响。
- [Learning Spatiotemporal Sensitivity in Video LLMs via Counterfactual Reinforcement Learning](https://arxiv.org/abs/2605.21988) · [Project](https://github.com/ddz16/crpo.github.io) · [Project](https://ddz16.github.io/crpo.github.io)<br>
  通过反事实视频对比，检验物体运动发生改变时答案能否随之改变。
- [SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching](https://arxiv.org/abs/2605.21788)<br>
  从二维视图提取物体间关系，合并为三维场景图后匹配复合指令。
- [ArchSIBench: Benchmarking the Architectural Spatial Intelligence of Vision-Language Models](https://arxiv.org/abs/2605.20837) · [Data](https://huggingface.co/datasets/ArchSIBench/ArchSIBench)<br>
  从建筑布局推断通行路线与功能分区，对照受过建筑训练的读者。
- [Do Vision-Language Models Understand 3D Scenes or Just Catalogue Objects?](https://arxiv.org/abs/2605.20448)<br>
  从遮挡顺序和镜面反射推断三维布局，再判断物体能否重新摆放。
- [CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models](https://arxiv.org/abs/2605.20165) · [GitHub](https://github.com/hsiangwei0903/CaMo)<br>
  将场景内容和相机运动写成空间叙述，检验文字能否支持后续推断。
- [EventPrune: Cascaded Event-Assisted Token Pruning for Efficient Embodied Spatial Reasoning](https://arxiv.org/abs/2605.19506) · [GitHub](https://github.com/Ma-Potter/EventPrune)<br>
  用事件相机选取关键运动片段，检验视频模型的动态空间判断。
- [ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop](https://arxiv.org/abs/2605.18746)<br>
  在模拟环境中对照二维和三维输入，分析深度误差对行动判断的影响。
- [EgoExoMem: Cross-View Memory Reasoning over Synchronized Egocentric and Exocentric Videos](https://arxiv.org/abs/2605.18734) · [GitHub](https://github.com/RuipingL/EgoExoMem)<br>
  联合同步拍摄的第一和第三人称视频，跨视角推断物体时空关系。
- [CrossView Suite: Harnessing Cross-view Spatial Intelligence of MLLMs with Dataset, Model and Benchmark](https://arxiv.org/abs/2605.18621) · [GitHub](https://github.com/Thinkirin/Crossview-Suite)<br>
  先识别各幅画面的物体，再对齐不同视角，最后推断跨视图关系。
- [Seeing Together: Multi-Robot Cooperative Egocentric Spatial Reasoning with Multimodal Large Language Models](https://arxiv.org/abs/2605.18431)<br>
  融合多台机器人的第一人称视频，结合运动与几何线索推断空间关系。
- [SPATIOROUTE: Dynamic Prompt Routing for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2605.18209)<br>
  按问题类型选择提示，处理具身场景中的方位和可操作性判断。
- [Self-Evolving Spatial Reasoning in Vision Language Models via Geometric Logic Consistency](https://arxiv.org/abs/2605.18162)<br>
  对场景施加答案变化已知的变换，用前后判断的一致性训练模型。
- [SEDualVLN: A Spatially-Enhanced Dual-System Framework for Vision-Language Navigation](https://arxiv.org/abs/2605.17249)<br>
  对照俯视地图和路径沿途的渲染图，分阶段推断下一个航点。
- [EPIC-Bench: A Perception-Centric Benchmark for Fine-Grained Embodied Visual Grounding in Vision-Language Models](https://arxiv.org/abs/2605.17070) · [GitHub](https://github.com/rxc205/EPIC-Bench-Eval) · [Data](https://huggingface.co/datasets/rxc205/EPIC-Bench) · [Project](https://epic-bench.github.io/EPIC-Bench/)<br>
  根据空间属性和相对位置区分目标，在图中标出物体或可操作区域。
- [LASAR: Towards Spatio-temporal Reasoning with Latent Cognitive Map](https://arxiv.org/abs/2605.16899)<br>
  分别保存经历和认知地图，从零散观察中学习拓扑关系与距离。
- [GeoWorld-VLM: Geometry from World Models for Vision-Language Models](https://arxiv.org/abs/2605.16713)<br>
  从可控制相机的视频世界模型中蒸馏几何知识，辅助左右和遮挡判断。
- [DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs](https://arxiv.org/abs/2605.15876)<br>
  让视觉语言模型直接从室内外图像预测每个像素的实际深度。
- [PanoWorld: Towards Spatial Supersensing in 360$^\circ$ Panorama World](https://arxiv.org/abs/2605.13169) · [GitHub](https://github.com/wcpcp/PanoWorld) · [Project](https://wcpcp.github.io/PanoWorld)<br>
  将全景图视为以观察者为中心的连续球面，判断物体的相对方位。
- [3D Primitives are a Spatial Language for VLMs](https://arxiv.org/abs/2605.12586)<br>
  比较用几何图元重建场景与直接回答同一场景空间问题的差异。
- [Beyond Localization: A Comprehensive Benchmark of Perspective-Conditioned Spatial Reasoning in MLLMs from Omnidirectional Images](https://arxiv.org/abs/2605.12413) · [GitHub](https://github.com/Caleb-ychen/PCSR-Benchmark)<br>
  在同一室内全景图中切换指定观察视角，推断方位和空间关系。
- [SpatialForge: Bootstrapping 3D-Aware Spatial Reasoning from Open-World 2D Images](https://arxiv.org/abs/2605.11462)<br>
  将自然图像转化成空间问答训练样本，让模型从二维线索推断三维关系。
- [Thinking with Novel Views: A Systematic Analysis of Generative-Augmented Spatial Intelligence](https://arxiv.org/abs/2605.10588)<br>
  遇到空间歧义时主动生成另一视角的图像，核对原先的判断。
- [ViSRA: A Video-based Spatial Reasoning Agent for Multi-modal Large Language Models](https://arxiv.org/abs/2605.10106)<br>
  调用视觉专家提取显式几何信息，解答未见过的视频空间问题。
- [Distilling 3D Spatial Reasoning into a Lightweight Vision-Language Model with CoT](https://arxiv.org/abs/2605.09719)<br>
  依据多项任务的不确定性分配蒸馏权重，训练轻量模型做三维推理。
- [SpaceMind++: Toward Allocentric Cognitive Maps for Spatially Grounded Video MLLMs](https://arxiv.org/abs/2605.09449)<br>
  从视频逐步建立世界坐标下的认知地图，保持跨帧空间关系一致。
- [Flame3D: Zero-shot Compositional Reasoning of 3D Scenes with Agentic Language Models](https://arxiv.org/abs/2605.09218)<br>
  在可编辑的三维记忆中组合工具，推断空闲区域和复杂几何关系。
- [Lost in Volume: The CT-SpatialVQA Benchmark for Evaluating Semantic-Spatial Understanding of 3D Medical Vision-Language Models](https://arxiv.org/abs/2605.08787)<br>
  从多层断层扫描图像判断解剖结构的语义和空间关系。
- [Uncovering and Shaping the Latent Representation of 3D Scene Topology in Vision-Language Models](https://arxiv.org/abs/2605.07148) · [GitHub](https://github.com/pittisl/vlm-latent-shaping)<br>
  检查模型能否从第一人称画面形成不依赖观察位置的三维拓扑图。
- [4DThinker: Thinking with 4D Imagery for Dynamic Spatial Understanding](https://arxiv.org/abs/2605.05997) · [GitHub](https://github.com/zhangquanchen/4DThinker)<br>
  在模型内部模拟四维场景变化，结合语言和动态视觉线索作答。
- [JoyAI-Image: Awaking Spatial Intelligence in Unified Multimodal Understanding and Generation](https://arxiv.org/abs/2605.04128) · [GitHub](https://github.com/jd-opensource/JoyAI-Image)<br>
  联合训练图像理解与编辑，检验模型对几何关系的判断和控制。
- [From Where Things Are to What They Are For: Benchmarking Spatial-Functional Intelligence in Multimodal LLMs](https://arxiv.org/abs/2605.02130)<br>
  从复杂布局还原物体间的关系，并结合所处位置判断物体用途。

### 2026-04

- [World2VLM: Distilling World Model Imagination into VLMs for Dynamic Spatial Reasoning](https://arxiv.org/abs/2604.26934) · [GitHub](https://github.com/WanyueZhang-ai/World2VLM) · [Data](https://huggingface.co/datasets/WanyueZhang/World2VLM)<br>
  将世界模型对场景变化的预测蒸馏给视觉语言模型，辅助动态空间推断。
- [ReVSI: Rebuilding Visual Spatial Intelligence Evaluation for Accurate Assessment of VLM 3D Reasoning](https://arxiv.org/abs/2604.24300) · [GitHub](https://github.com/3dlg-hcvc/revsi) · [Data](https://huggingface.co/datasets/3dlg-hcvc/ReVSI) · [Project](https://3dlg-hcvc.github.io/revsi/)<br>
  按不同采样帧数重新标注三维关系，只询问画面证据充分的问题。
- [SpaMEM: Benchmarking Dynamic Spatial Reasoning via Perception-Memory Integration in Embodied Environments](https://arxiv.org/abs/2604.22409) · [Data](https://huggingface.co/datasets/mill-ct-liao/SpaMEM)<br>
  随着物体出现、摆放和移除，逐步检验模型对场景状态的更新。
- [Do MLLMs Understand Pointing? Benchmarking and Enhancing Referential Reasoning in Egocentric Vision](https://arxiv.org/abs/2604.21461) · [GitHub](https://github.com/GUYYYUG/EgoPoint) · [Project](https://guyyyug.github.io/EgoPoint-Bench)<br>
  根据第一人称画面中的手指朝向找出目标，排查显著性和距离偏差。
- [SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning](https://arxiv.org/abs/2604.21190) · [GitHub](https://github.com/CY-H1329/SpatiO) · [Project](https://cy-h1329.github.io/spatio)<br>
  依据空间问题的难度选择推理路径，组合不同模型的判断。
- [Exploring Spatial Intelligence from a Generative Perspective](https://arxiv.org/abs/2604.20570) · [GitHub](https://github.com/aim-uofa/GSI-Bench) · [Project](https://aim-uofa.github.io/GSI-Bench)<br>
  按空间指令编辑真实与合成图像，检查修改位置和保留区域是否正确。
- [CAPruner: Conceptual-Adjacent Scene Graph Pruner for Enhancing 3D Spatial Reasoning of Large Language Models](https://arxiv.org/abs/2606.07529) · [GitHub](https://github.com/fz-zsl/CAPruner)<br>
  按场景图中的邻接关系删减节点，保留推断目标位置所需的参照物。
- [SpatialImaginer: Towards Adaptive Visual Imagination for Spatial Reasoning](https://arxiv.org/abs/2604.17385)<br>
  根据问题选择性生成图像，将几何关系可视化后推断答案。
- [Chain-of-Thought Degrades Visual Spatial Reasoning Capabilities of Multimodal LLMs](https://arxiv.org/abs/2604.16060)<br>
  在十三个空间基准上比较直接作答和先用文字逐步推理的结果。
- [Beyond a Single Frame: Multi-Frame Spatially Grounded Reasoning Across Volumetric MRI](https://arxiv.org/abs/2604.15808)<br>
  结合多帧磁共振切片定位解剖结构，并回答需要跨切片推断的问题。
- [SpatialEvo: Self-Evolving Spatial Intelligence via Deterministic Geometric Environments](https://arxiv.org/abs/2604.14144)<br>
  用确定性的几何计算核验模型自生成的三维空间题。
- [GeoAlign: Geometric Feature Realignment for MLLM Spatial Reasoning](https://arxiv.org/abs/2604.12630)<br>
  动态融合不同网络层的特征，重新对齐视觉语义与几何信息。
- [From Perception to Planning: Evolving Ego-Centric Task-Oriented Spatiotemporal Reasoning via Curriculum Learning](https://arxiv.org/abs/2604.10517)<br>
  从第一人称画面学习空间关系，再据此判断任务进度并规划后续动作。
- [Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym](https://arxiv.org/abs/2604.09338) · [GitHub](https://github.com/lkaesberg/Spatial-Gym)<br>
  在二维网格中逐步选择路径并允许回溯，对比图像与文字线索。
- [MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding](https://arxiv.org/abs/2604.09167)<br>
  多个智能体分工检索场景画面、定位目标，并编写程序验证几何关系。
- [PinpointQA: A Benchmark for Small Object-Centric Spatial Understanding in Indoor Videos](https://arxiv.org/abs/2604.08991) · [GitHub](https://github.com/rainchowz/PinpointQA) · [Project](https://rainchowz.github.io/PinpointQA)<br>
  从室内视频辨认小物体，找出最近参照物并描述相对位置。
- [AssemLM: A Spatial Reasoning Multimodal Large Language Model for Robotic Assembly](https://arxiv.org/abs/2604.08983)<br>
  对照装配说明书与零件点云，推断各部件的三维位置和旋转姿态。
- [Faithful GRPO: Improving Visual Spatial Reasoning in Multimodal Language Models via Constrained Policy Optimization](https://arxiv.org/abs/2604.08476)<br>
  同时检查空间推理的每一步是否符合图像、能否推出最后的答案。
- [LAST: Leveraging Tools as Hints to Enhance Spatial Reasoning for Multimodal Large Language Models](https://arxiv.org/abs/2604.09712)<br>
  将分割和深度等工具输出整理成可读提示，辅助空间推断。
- [OpenSpatial: A Principled Data Engine for Empowering Spatial Intelligence](https://arxiv.org/abs/2604.07296) · [GitHub](https://github.com/VINHYU/OpenSpatial)<br>
  利用三维框生成测量、物体关系和视角变化等空间任务。
- [Enhancing MLLM Spatial Understanding via Active 3D Scene Exploration for Multi-Perspective Reasoning](https://arxiv.org/abs/2604.06725)<br>
  从单幅图像重建三维网格，主动改变观察角度以求解空间问题。
- [Let Geometry GUIDE: Layer-wise Unrolling of Geometric Priors in Multimodal LLMs](https://arxiv.org/abs/2604.05695)<br>
  在多模态模型的浅层逐层引入几何先验，帮助模型推断三维关系。
- [Token Warping Helps MLLMs Look from Nearby Viewpoints](https://arxiv.org/abs/2604.02870)<br>
  按相邻视角的投影关系变换图像标记，推断换个位置后能看见什么。
- [Are VLMs Lost Between Sky and Space? LinkS$^2$Bench for UAV-Satellite Dynamic Cross-View Spatial Intelligence](https://arxiv.org/abs/2604.02020)<br>
  将移动无人机拍摄的画面与大范围卫星图对齐，推断动态空间关系。
- [Lifting Unlabeled Internet-level Data for 3D Scene Understanding](https://arxiv.org/abs/2604.01907)<br>
  从无标注视频构造七类三维问答，检验模型估算房间大小时的偏差。
- [Semantic Richness or Geometric Reasoning? The Fragility of VLM's Visual Invariance](https://arxiv.org/abs/2604.01848)<br>
  旋转和缩放目标，检验模型能否在几何变换后认出同一物体。
- [EgoMind: Activating Spatial Cognition through Linguistic Reasoning in MLLMs](https://arxiv.org/abs/2604.03318) · [GitHub](https://github.com/Hyggge/EgoMind)<br>
  将跨帧描述写成文字场景图，逐步推断第一人称视频中的空间关系。
- [Multimodal Language Models Cannot Spot Spatial Inconsistencies](https://arxiv.org/abs/2604.00799)<br>
  比较同一场景的两幅视图，找出违反三维运动一致性的物体。
- [Efficient Multimodal Spatial Reasoning via Dynamic and Asymmetric Routing](https://openreview.net/forum?id=BQASoLmREU)<br>
  按推理步骤和网络层分别压缩视觉与文字信息，减少多步空间推理开销。

### 2026-03

- [Learning Multi-View Spatial Reasoning from Cross-View Relations](https://arxiv.org/abs/2603.27967)<br>
  以不同视图间的关系构造训练样本，让模型联合多幅画面做空间推断。
- [SpatialStack: Layered Geometry-Language Fusion for 3D VLM Spatial Reasoning](https://arxiv.org/abs/2603.27437)<br>
  在多层网络中逐步融合几何和语言线索，辅助三维空间推断。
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
- [See, Remember, Explore: A Benchmark and Baselines for Streaming Spatial Reasoning](https://arxiv.org/abs/2603.23864)<br>
  在视频指定时刻提出空间问题，允许主动探索以补充缺失线索。
- [3DCity-LLM: Empowering Multi-modality Large Language Models for 3D City-scale Perception and Understanding](https://arxiv.org/abs/2603.23447) · [GitHub](https://github.com/SYSU-3DSTAILab/3D-City-LLM)<br>
  结合目标、物体间关系和全局布局，利用三维数值回答城市规划问题。
- [Unleashing Spatial Reasoning in Multimodal Large Language Models via Textual Representation Guided Reasoning](https://arxiv.org/abs/2603.23404)<br>
  把相机轨迹和物体位置写入同一场景描述，据此回答空间问题。
- [Cog3DMap: Multi-View Vision-Language Reasoning with 3D Cognitive Maps](https://arxiv.org/abs/2603.23023)<br>
  将多幅图像的语义和位置汇入三维认知地图，支持跨视角推断。
- [The Dual Mechanisms of Spatial Variable Binding in Vision-Language Models](https://arxiv.org/abs/2603.22278)<br>
  分别追踪视觉编码器中的物体布局和语言模块中的抽象空间关系。
- [Mind over Space: Can Multimodal Large Language Models Mentally Navigate?](https://arxiv.org/abs/2603.21577)<br>
  在脑中沿路线移动，检查长程规划时的空间状态是否保持一致。
- [CVT-Bench: Probing Spatial-State Integrity through Counterfactual Viewpoint Transformations](https://arxiv.org/abs/2603.21114) · [Project](https://github.com/shanmukha-here/CVT-Bench) · [Project](https://shanmukha-here.github.io/CVT-Bench)<br>
  改变视角、干扰信息及场景表示，检查空间状态能否保持一致。
- [Attention in Space: Functional Roles of VLM Heads for Spatial Reasoning](https://arxiv.org/abs/2603.20662)<br>
  将空间题拆成感知和关系推断等步骤，定位各步骤调用的注意力头。
- [CREG: Compass Relational Evidence Graph for Characterizing Directional Structure in VLM Spatial-Reasoning Attribution](https://arxiv.org/abs/2603.20475)<br>
  对照物体间的实际方向，检查归因热图是否保留了相对方位。
- [TerraScope: Pixel-Grounded Visual Reasoning for Earth Observation](https://arxiv.org/abs/2603.19039)<br>
  在遥感图像中圈出地物，测量覆盖率、实际面积与间隔距离。
- [MultihopSpatial: Multi-hop Compositional Spatial Reasoning Benchmark for Vision-Language Model](https://arxiv.org/abs/2603.18892) · [GitHub](https://github.com/youngwanLEE/multihopspatial) · [Project](https://youngwanlee.github.io/multihopspatial)<br>
  切换观察视角，串联一至三步空间关系以找出目标。
- [Perceptio: Perception Enhanced Vision Language Models via Spatial Token Generation](https://arxiv.org/abs/2603.18795)<br>
  用离散视觉编码补充物体细节，检验二维与三维空间关系判断。
- [Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models](https://arxiv.org/abs/2603.18002) · [GitHub](https://github.com/kevinqu7/Loc3R-VLM) · [Project](https://kevinqu7.github.io/loc3r-vlm)<br>
  结合全局布局重建与观察者位置，推断第一人称视角下的方位。
- [Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding](https://arxiv.org/abs/2603.17980)<br>
  将视频与惯性传感器记录的运动轨迹对齐，推断实际尺度和物体关系。
- [SpatialPoint: Spatial-aware Point Prediction for Embodied Localization](https://arxiv.org/abs/2603.26690)<br>
  融合图像与结构化深度，推算目标点在相机坐标系中的三维位置。
- [Ego to World: Collaborative Spatial Reasoning in Embodied Systems via Reinforcement Learning](https://arxiv.org/abs/2603.14811)<br>
  把不同观察者看到的局部场景合在一起，推断共同坐标下的关系。
- [RenderMem: Rendering as a Spatial Memory Read](https://arxiv.org/abs/2603.14669)<br>
  按问题指定的观察位置渲染三维记忆，推断换位后的场景关系。
- [Geometry-Guided Camera Motion Understanding in VideoLLMs](https://arxiv.org/abs/2603.13119)<br>
  提取视频帧之间的几何变化，判断拍摄相机的运动方式。
- [Evaluating VLMs' Spatial Reasoning Over Robot Motion: A Step Towards Robot Planning with Motion Preferences](https://arxiv.org/abs/2603.13100)<br>
  从机器人运动轨迹判断与物体的间距和路径形态是否符合用户要求。
- [Reasoning over Video: Evaluating How MLLMs Extract, Integrate, and Reconstruct Spatiotemporal Evidence](https://arxiv.org/abs/2603.13091) · [Project](https://disl-lab.github.io/VAEX-Bench)<br>
  对照直接读取与跨帧推断两类题目，检查物体、房间和户型的重建。
- [ESPIRE: A Diagnostic Benchmark for Embodied Spatial Reasoning of Vision-Language Models](https://arxiv.org/abs/2603.13033)<br>
  在物理模拟环境执行机器人任务，按空间推断环节诊断失败原因。
- [RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939)<br>
  记录动作如何改变三维场景，推断遮挡后物体的位置与状态。
- [Spatial-TTT: Streaming Visual-based Spatial Intelligence with Test-Time Training](https://arxiv.org/abs/2603.12255) · [GitHub](https://github.com/THU-SI/Spatial-TTT) · [Project](https://liuff19.github.io/Spatial-TTT/)<br>
  在测试时更新部分参数，持续记住视频流中的空间证据。
- [LatentGeo: Learnable Auxiliary Constructions in Latent Space for Multimodal Geometric Reasoning](https://arxiv.org/abs/2603.12166)<br>
  在隐空间补出几何图中缺少的辅助构造，再利用几何定理解题。
- [BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion](https://arxiv.org/abs/2603.09961) · [Project](https://xin-yu-gao.github.io/beacon)<br>
  结合四向观测与指令，从俯视角预测被遮挡区域中的可通行位置。
- [Stepping VLMs onto the Court: Benchmarking Spatial Intelligence in Sports](https://arxiv.org/abs/2603.09896)<br>
  用球场边界标定尺度，比较网球、羽毛球和乒乓球场景中的距离与位置。
- [World2Mind: Cognition Toolkit for Allocentric Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2603.09774)<br>
  按场景地图查询地标和路线，推断不依赖当前视角的位置关系。
- [Boosting MLLM Spatial Reasoning with Geometrically Referenced 3D Scene Representations](https://arxiv.org/abs/2603.08592)<br>
  为三维场景提供统一几何参照，帮助模型跨画面比较物体位置。
- [It's Time to Get It Right: Improving Analog Clock Reading and Clock-Hand Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2603.08011)<br>
  分辨钟面上的时针和分针，根据指针位置与相对角度读出时间。
- [ViSA-Enhanced Aerial VLN: A Visual-Spatial Reasoning Enhanced Framework for Aerial Vision-Language Navigation](https://arxiv.org/abs/2603.08007)<br>
  将结构化提示标在航拍图上，依据指令和画面中的位置关系规划航向。
- [3ViewSense: Spatial and Mental Perspective Reasoning from Orthographic Views in Vision-Language Models](https://arxiv.org/abs/2603.07751) · [GitHub](https://github.com/Jasaxion/3ViewSense)<br>
  将场景投影成正交视图，辅助心像旋转和遮挡条件下的积木计数。
- [PARSE: Part-Aware Relational Spatial Modeling](https://arxiv.org/abs/2603.07704) · [Project](https://otanaaa.github.io/PARSE-project-page)<br>
  细分物体的支撑、容纳和接触部位，判断三维布局是否合理。
- [Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence](https://arxiv.org/abs/2603.07660) · [GitHub](https://github.com/Visionary-Laboratory/Holi-Spatial) · [Project](https://visionary-laboratory.github.io/holi-spatial)<br>
  将视频还原为三维场景，自动生成物体几何与相互关系问答。
- [Perception-Aware Multimodal Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2603.06985)<br>
  从单幅图像选取相关区域，推断尺度差异较大的物体间的几何关系。
- [Do 3D Large Language Models Really Understand 3D Spatial Relationships?](https://arxiv.org/abs/2603.23523) · [GitHub](https://github.com/xianzhengma/Real-3DQA) · [Project](https://real-3dqa.github.io)<br>
  对照纯文本与三维输入，检查空间问答能否靠语言线索猜对。
- [DeepSight: Bridging Depth Maps and Language with a Depth-Driven Multimodal Model](https://arxiv.org/abs/2603.06090)<br>
  将深度图直接作为视觉输入，回答依赖场景深度的三维问题。
- [ViewFusion: Structured Spatial Thinking Chains for Multi-View Reasoning](https://arxiv.org/abs/2603.06024)<br>
  先显式对齐不同视角的空间信息，再结合问题逐步推断答案。
- [On the Generalization Capacities of MLLMs for Spatial Intelligence](https://arxiv.org/abs/2603.06704)<br>
  改变相机内参，检验模型学到的三维几何规律能否迁移到新相机。
- [Thinking with Spatial Code for Physical-World Video Reasoning](https://arxiv.org/abs/2603.05591) · [GitHub](https://github.com/Beckschen/spatialcode)<br>
  把视频转成带朝向的三维框和语义标签，用空间变量推断视角关系。
- [3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding](https://arxiv.org/abs/2603.04976)<br>
  用视频空间题进行强化学习，比较训练数据质量对各类空间判断的影响。
- [Visuospatial Perspective Taking in Multimodal Language Models](https://arxiv.org/abs/2603.23510)<br>
  代入画面中另一名观察者的视角，推断对方所见的场景。
- [SCP: Spatial Causal Prediction in Video](https://arxiv.org/abs/2603.03944) · [Data](https://huggingface.co/datasets/GuangsTrip/SCP-Bench) · [Project](https://guangstrip.github.io/SCP-Bench/)<br>
  从已观察到的视频片段推断事件将怎样改变物体的空间状态。
- [ACE-Brain-0: Spatial Intelligence as a Shared Scaffold for Universal Embodiments](https://arxiv.org/abs/2603.03198) · [Project](https://github.com/DAXIAORobotics/ACE-Brain-0) · [Hugging Face](https://huggingface.co/ACE-Brain/ACE-Brain-0-8B)<br>
  在驾驶、飞行与操作任务间共享空间推理训练，检验跨场景迁移。
- [Graph-of-Mark: Promote Spatial Reasoning in Multimodal Language Models with Graph-Based Visual Prompting](https://arxiv.org/abs/2603.06663)<br>
  在原图上把物体标记连成关系图，辅助判断物体间的空间关系。
- [ArtLLM: Generating Articulated Assets via 3D LLM](https://arxiv.org/abs/2603.01142) · [GitHub](https://github.com/AuthorityWang/ArtLLM) · [Project](https://authoritywang.github.io/artllm)<br>
  从点云推断可动部件的布局、关节连接方式与运动结构。
- [pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning](https://arxiv.org/abs/2603.00905)<br>
  生成视觉程序恢复相机姿态、重建场景并从新视角检查答案。

### 2026-02

- [SSR: Pushing the Limit of Spatial Intelligence with Structured Scene Reasoning](https://arxiv.org/abs/2603.00409)<br>
  用相对坐标串联局部物体关系，逐步推断场景的整体布局。
- [PointCoT: A Multi-modal Benchmark for Explicit 3D Geometric Reasoning](https://arxiv.org/abs/2602.23945)<br>
  要求模型从点云中找出结构依据，写出几何推断过程后再作答。
- [SoPE: Spherical Coordinate-Based Positional Embedding for Enhancing Spatial Perception of 3D LVLMs](https://arxiv.org/abs/2602.22716)<br>
  用球坐标同时编码点云中的相对距离与方向角。
- [PanoEnv: Exploring 3D Spatial Intelligence in Panoramic Environments with Reinforcement Learning](https://arxiv.org/abs/2602.21992)<br>
  以全景图构造三维问答，检验投影畸变对空间判断的影响。
- [When More Is Less: A Systematic Analysis of Spatial and Commonsense Information for Visual Spatial Reasoning](https://arxiv.org/abs/2602.21619)<br>
  分别补充空间线索和常识，检查哪些提示反而干扰位置关系判断。
- [Spa3R: Predictive Spatial Field Modeling for 3D Visual Reasoning](https://arxiv.org/abs/2602.21186)<br>
  从未知相机位姿的多张图像预测新视角特征，学习统一的空间布局。
- [UDVideoQA: A Traffic Video Question Answering Dataset for Multi-Object Spatio-Temporal Reasoning in Urban Dynamics](https://arxiv.org/abs/2602.21137) · [GitHub](https://github.com/UDVideoQA/UDVideoQA-finetune) · [Project](https://ud-videoqa.github.io/UD-VideoQA/UD-VideoQA)<br>
  跟踪路口多个交通参与者的相对运动，推断事件起因与反事实结果。
- [SpatiaLQA: A Benchmark for Evaluating Spatial Logical Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.20901) · [GitHub](https://github.com/xieyc99/SpatiaLQA) · [Data](https://huggingface.co/datasets/xyc99/SpatiaLQA)<br>
  逐步抽取与问题有关的场景子图，推断多个空间条件的逻辑组合。
- [RL-RIG: A Generative Spatial Reasoner via Intrinsic Reflection](https://arxiv.org/abs/2602.19974)<br>
  让视觉语言模型核查生成图中物体的相对位置，再据此修改图像。
- [Keep it SymPL: Symbolic Projective Layout for Allocentric Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2602.19117)<br>
  把观察对象视角下的布局写成符号，推断其左右和前后。
- [Can Vision-Language Models See Squares? Text-Recognition Mediates Spatial Reasoning Across Three Model Families](https://arxiv.org/abs/2602.15950)<br>
  对照文字和实心方格两种标记，检验网格定位有多依赖文字识别。
- [EarthSpatialBench: Benchmarking Spatial Reasoning Capabilities of Multimodal LLMs on Earth Imagery](https://arxiv.org/abs/2602.15918)<br>
  在遥感图像上比较地物的方向与距离，推断单体、成对和成组对象的拓扑关系。
- [EgoSound: Benchmarking Sound Understanding in Egocentric Videos](https://arxiv.org/abs/2602.14122) · [GitHub](https://github.com/groolegend/EgoSound) · [Project](https://groolegend.github.io/EgoSound)<br>
  结合第一视角画面和声音，判断声源相对观察者的方向与距离。
- [Spatial Chain-of-Thought: Bridging Understanding and Generation Models for Spatial Reasoning Generation](https://arxiv.org/abs/2602.11980)<br>
  在推理步骤之间生成图像，借助画面变化解决空间问题。
- [Do MLLMs Really Understand Space? A Mathematical Reasoning Evaluation](https://arxiv.org/abs/2602.11635) · [Project](https://github.com/shuolucs/MathSpatial) · [Project](https://shuolucs.github.io/MathSpatial)<br>
  在数学题中解析并变换二维与三维图形之间的空间关系。
- [RADAR: Benchmarking Vision-Language-Action Generalization via Real-World Dynamics, Spatial-Physical Intelligence, and Autonomous Evaluation](https://arxiv.org/abs/2602.10980)<br>
  在真实动态场景中设置几何推断与物理操作题，以三维指标检查结果。
- [From Steering to Pedalling: Do Autonomous Driving VLMs Generalize to Cyclist-Assistive Spatial Perception and Planning?](https://arxiv.org/abs/2602.10771)<br>
  切换到骑行者视角，结合车道位置、运动状态与交通规则判断可行路线。
- [MapVerse: A Benchmark for Geospatial Question Answering on Diverse Real-World Maps](https://arxiv.org/abs/2602.10518)<br>
  在十类真实地图上结合符号与布局，推断地理对象间的空间关系。
- [Egocentric Bias in Vision-Language Models](https://arxiv.org/abs/2602.15892)<br>
  要求模型从他人的视角作答，统计误用相机视角的情况。
- [From Correspondence to Actions: Human-Like Multi-Image Spatial Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2602.08735)<br>
  联合训练跨视图局部匹配和视角变化判断，模拟观察者移动后的视野。
- [UrbanGraphEmbeddings: Learning and Evaluating Spatially Grounded Multimodal Embeddings for Urban Science](https://arxiv.org/abs/2602.08342)<br>
  结合街景与局部路网寻找最近地标，回答同时涉及距离和方向的多步问题。
- [When and How Much to Imagine: Adaptive Test-Time Scaling with World Models for Visual Spatial Reasoning](https://arxiv.org/abs/2602.08236)<br>
  判断哪些空间题需要想象新视角，并按题目调整生成数量。
- [Thinking in Structures: Evaluating Spatial Intelligence in Constraint-Governed Spaces](https://arxiv.org/abs/2602.07864) · [GitHub](https://github.com/PIER-Lab/SSI-Bench) · [Data](https://huggingface.co/datasets/cyang203912/SSI-Bench) · [Project](https://ssi-bench.github.io/)<br>
  利用几何、拓扑和物理约束，比较结构部件的三维关系并排序。
- [Towards Understanding Multimodal Fine-Tuning: Spatial Features](https://arxiv.org/abs/2602.08713)<br>
  对比多模态微调前后的内部特征，找出编码空间关系的部分。
- [MosaicThinker: On-Device Visual Spatial Reasoning for Embodied AI via Iterative Construction of Space Representation](https://arxiv.org/abs/2602.07082)<br>
  把视频中的物体汇入语义地图，供设备端模型跨帧推断位置。
- [Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning](https://arxiv.org/abs/2602.06041)<br>
  根据文字描述预测新观察点的相机位姿，再从该视角回答问题。
- [Thinking with Geometry: Active Geometry Integration for Spatial Reasoning](https://arxiv.org/abs/2602.06037) · [GitHub](https://github.com/Li-Hao-yuan/GeoThinker)<br>
  在推理过程中主动提取三维几何线索，解答依赖场景结构的问题。
- [Allocentric Perceiver: Disentangling Allocentric Reasoning from Egocentric Visual Priors via Frame Instantiation](https://arxiv.org/abs/2602.05789)<br>
  将重建的场景几何转换到目标参照系，减少对相机视角的依赖。
- [SpatiaLab: Can Vision-Language Models Perform Spatial Reasoning in the Wild?](https://arxiv.org/abs/2602.03916) · [Project](https://github.com/SpatiaLab-Reasoning/SpatiaLab) · [Data](https://huggingface.co/datasets/ciol-research/SpatiaLab) · [Project](https://spatialab-reasoning.github.io/)<br>
  综合考查真实场景中的位置、遮挡、尺度、朝向和导航关系。

### 2026-01

- [CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning](https://arxiv.org/abs/2602.00181)<br>
  从连续画面推断相机如何移动，并区分观察、推理和作答步骤。
- [Lost in Space? Vision-Language Models Struggle with Relative Camera Pose Estimation](https://arxiv.org/abs/2601.22228)<br>
  从两张照片估计相机间的相对位姿，分析多视图几何推断的难点。
- [MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources](https://arxiv.org/abs/2601.22054) · [GitHub](https://github.com/metric-anything/metric-anything) · [Project](https://metric-anything.github.io/metric-anything-io)<br>
  将度量深度编码器接入视觉语言模型，分项检验距离、尺度和路线推断。
- [m2sv: A Scalable Benchmark for Map-to-Street-View Spatial Reasoning](https://arxiv.org/abs/2601.19099)<br>
  对齐正北朝上的地图和同一地点的街景照片，反推相机拍摄方向。
- [Spatial-Conditioned Reasoning in Long-Egocentric Videos](https://arxiv.org/abs/2601.18100)<br>
  向长时第一人称视频补充空间信号，检查导航问题的答案如何变化。
- [TangramPuzzle: Evaluating Multimodal Large Language Models with Compositional Spatial Reasoning](https://arxiv.org/abs/2601.16520)<br>
  从七巧板部件预测整体轮廓，再按轮廓还原满足几何约束的拼法。
- [Cognitively-Inspired Tokens Overcome Egocentric Bias in Multimodal Models](https://arxiv.org/abs/2601.16378)<br>
  用专门的视角标记纠正自我中心偏差，推断另一名观察者看到的内容。
- [Assessing Situational and Spatial Awareness of VLMs with Synthetically Generated Video](https://arxiv.org/abs/2601.15780)<br>
  跨视角追踪互动人物的角色，并从细微轨迹差异判断动作是否对准。
- [SpatialMem: Metric-Aligned Long-Horizon Video Memory for Language Grounding and QA](https://arxiv.org/abs/2601.14895)<br>
  依据视频构建场景记忆，检验检索结果能否支持空间关系推断。
- [CityCube: Benchmarking Cross-view Spatial Reasoning on Vision-Language Models in Urban Environments](https://arxiv.org/abs/2601.14339) · [Data](https://huggingface.co/datasets/BigBro23/CityCube-Bench) · [Project](https://xhtshr.github.io/CityCube-project/)<br>
  比较城市不同视角的画面，检验模型对跨视图空间关系的判断。
- [SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery](https://arxiv.org/abs/2601.13401)<br>
  根据卫星图清点建筑，估算森林面积，并将图上间距换算为实际距离。
- [CausalSpatial: A Benchmark for Object-Centric Causal Spatial Reasoning](https://arxiv.org/abs/2601.13304) · [GitHub](https://github.com/CausalSpatial/CausalSpatial)<br>
  推演物体移动后是否会碰撞、遮挡或通过指定空间，并预测后续轨迹。
- [Think3D: Thinking with Space for Spatial Reasoning](https://arxiv.org/abs/2601.13029) · [GitHub](https://github.com/zhangzaibin/spagent)<br>
  让模型在三维空间中查看新视角，检验遮挡和多视图关系。
- [Left-Right Symmetry Breaking in CLIP-style Vision-Language Models Trained on Synthetic Spatial-Relation Data](https://arxiv.org/abs/2601.12809)<br>
  在一维图像上拆解位置编码与注意力对左右关系判断的作用。
- [Linear Mechanisms for Spatiotemporal Reasoning in Vision Language Models](https://arxiv.org/abs/2601.12626) · [GitHub](https://github.com/Raphoo/linear-mech-vlms)<br>
  追踪物体坐标如何编码到文字表征中，并用于后续时空推断。
- [Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps](https://arxiv.org/abs/2601.11442)<br>
  将离散网格与连续坐标合并到认知地图，兼顾关系判断和距离估算。
- [The Spatial Blindspot of Vision-Language Models](https://arxiv.org/abs/2601.09954) · [Version](https://arxiv.org/abs/2603.12545)<br>
  在同一模型中替换视觉编码器和位置编码，比较相对位置与布局判断。
- [Predicting When to Trust Vision-Language Models for Spatial Reasoning](https://arxiv.org/abs/2601.11644)<br>
  对照坐标、遮挡和模型置信度，预测哪些方向判断值得采信。
- [Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs](https://arxiv.org/abs/2601.09430)<br>
  沿视频中多个物体之间的关系逐步推断，找到最终目标。
- [Smooth Operator: Smooth Verifiable Reward Activates Spatial Reasoning Ability of Vision-Language Model](https://arxiv.org/abs/2601.07695)<br>
  根据预测值与真实值的差距连续打分，训练三维数值估计。
- [CoV: Chain-of-View Prompting for Spatial Reasoning](https://arxiv.org/abs/2601.05172) · [GitHub](https://github.com/ziplab/CoV)<br>
  从视频中选取与问题相关的视角，逐步调整观察位置处理遮挡。
- [Thinking with Blueprints: Assisting Vision-Language Models in Spatial Reasoning via Structured Object Representation](https://arxiv.org/abs/2601.01984)<br>
  先写出场景布局，再回答物体关系问题，改变图像和问法检查稳定性。
- [MMP-A\*: Multimodal Perception Enhanced Incremental Heuristic Search on Path Planning](https://arxiv.org/abs/2601.01910)<br>
  从视觉布局选取中间航点，引导搜索算法在障碍间规划路径。
- [AirSpatialBot: A Spatially-Aware Aerial Agent for Fine-Grained Vehicle Attribute Recognization and Retrieval](https://arxiv.org/abs/2601.01416) · [GitHub](https://github.com/VisionXLab/AirSpatialBot)<br>
  在无人机画面中结合车辆属性与相对位置，回答车辆之间的空间问题。

## 2025

### 2025-12

- [Spatial4D-Bench: A Versatile 4D Spatial Intelligence Benchmark](https://arxiv.org/abs/2601.00092)<br>
  以十八类任务检验物体运动、路线规划与动态场景的物理合理性。
- [Spatial-aware Vision Language Model for Autonomous Driving](https://arxiv.org/abs/2512.24331)<br>
  把激光雷达点云与驾驶画面对齐，推算道路目标的实际距离和三维关系。
- [SpatialMosaic: A Multiview VLM Dataset for Partial Visibility](https://arxiv.org/abs/2512.23365) · [GitHub](https://github.com/Kanghee-Lee/SpatialMosaic-project) · [Data](https://huggingface.co/datasets/jmkey/spatial_mosaic_vqa) · [Project](https://kanghee-lee.github.io/spatialmosaic/)<br>
  汇集各视角下局部可见的物体线索，解答单一视角信息不足的问题。
- [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934) · [GitHub](https://github.com/transductive-visualprogram/tvp) · [Project](https://transductive-visualprogram.github.io)<br>
  从三维问答的解题程序中抽取常用操作，扩充工具库。
- [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617) · [GitHub](https://github.com/ByteDance-Seed/SpatialTree) · [Project](https://spatialtree.github.io)<br>
  按感知、心理建图、模拟和行动四层分析空间能力的依赖关系。
- [Cube Bench: A Benchmark for Spatial Visual Reasoning in MLLMs](https://arxiv.org/abs/2512.20595) · [GitHub](https://github.com/dana-23/cube-bench)<br>
  看图还原魔方状态，预测转动结果，再规划复原步骤并纠错。
- [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557)<br>
  按问题提取四维重建线索，推断物体几何和相对位置的变化。
- [GamiBench: Evaluating Spatial Reasoning and 2D-to-3D Planning Capabilities of MLLMs with Origami Folding Tasks](https://arxiv.org/abs/2512.22207) · [GitHub](https://github.com/stvngo/GamiBench)<br>
  沿折纸步骤追踪纸面朝向和形状变化，推断平面折叠形成的立体结构。
- [From Indoor to Open World: Revealing the Spatial Reasoning Gap in MLLMs](https://arxiv.org/abs/2512.19683) · [Project](https://mingrui-wu.github.io/openbench)<br>
  对照室内与街道视频，比较行人视角下的空间推理误差。
- [GroundingME: Exposing the Visual Grounding Gap in MLLMs through Multi-Dimensional Evaluation](https://arxiv.org/abs/2512.17495)<br>
  空间子集要求从复杂的位置关系描述中找出正确目标。
- [N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2512.16561)<br>
  先从彩色图与深度图预测三维框，再据此推断物体间的位置关系。
- [Scaling Spatial Reasoning in MLLMs through Programmatic Data Synthesis](https://arxiv.org/abs/2512.16237)<br>
  用程序批量构造空间关系题，检验模型对新场景和问法的迁移。
- [EagleVision: A Dual-Stage Framework with BEV-grounding-based Chain-of-Thought for Spatial Intelligence](https://arxiv.org/abs/2512.15160)<br>
  兼顾语义和视角差异选帧，再从俯视图估计距离与相对位置。
- [Towards Spatial Trace with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2512.13660) · [GitHub](https://github.com/Zhoues/RoboTracer) · [Project](https://zhoues.github.io/RoboTracer)<br>
  从多步指代中找出参照物并测量实际距离，据此推算机器人运动轨迹。
- [Lemon: A Unified and Scalable 3D Multimodal Model for Universal Spatial Understanding](https://arxiv.org/abs/2512.12822)<br>
  将点云块与语言标记合并编码，从物体识别逐步训练到场景空间推断。
- [BabyVLM-V2: Toward Developmentally Grounded Pretraining and Benchmarking of Vision Foundation Models](https://arxiv.org/abs/2512.10932)<br>
  用婴儿第一视角图像与话语训练模型，按儿童认知任务测试空间推理。
- [FoundationMotion: Auto-Labeling and Reasoning about Spatial Movement in Videos](https://arxiv.org/abs/2512.10927) · [GitHub](https://github.com/Wolfv0/FoundationMotion)<br>
  从视频轨迹自动标注细粒度运动描述，生成物体移动与空间关系问题。
- [From Macro to Micro: Benchmarking Microscopic Spatial Intelligence on Molecules via Vision-Language Models](https://arxiv.org/abs/2512.10867) · [Data](https://huggingface.co/datasets/zongzhao/MiSI-bench)<br>
  从分子图像推断微观结构中各部分的空间关系。
- [MMSI-Video-Bench: A Holistic Benchmark for Video-Based Spatial Intelligence](https://arxiv.org/abs/2512.10863) · [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Video-Bench) · [Data](https://huggingface.co/datasets/rbler/MMSI-Video-Bench)<br>
  从室内和机器人视频考查几何推断、运动定位与跨视频对应。
- [View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs](https://arxiv.org/abs/2512.09215)<br>
  用三维场景图组织多视角证据，沿物体间关系定位目标。
- [Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference](https://arxiv.org/abs/2512.08860) · [GitHub](https://github.com/Amiton7/Tri-Bench)<br>
  改变相机倾角并加入干扰物，检验平面三角形的相对几何判断。
- [Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning](https://arxiv.org/abs/2512.08639) · [GitHub](https://github.com/return-sleep/AeroAct)<br>
  用第一人称单目航拍序列联合推断空间布局、飞行轨迹与后续动作。
- [CVP: Central-Peripheral Vision-Inspired Multimodal Model for Spatial Reasoning](https://arxiv.org/abs/2512.08135)<br>
  用局部注意力锁定提问对象，同时以全局网格保留场景布局。
- [SpatialDreamer: Incentivizing Spatial Reasoning via Active Mental Imagery](https://arxiv.org/abs/2512.07733)<br>
  主动选择观察位置，借助世界模型想象新视图并据此推断。
- [Geo3DVQA: Evaluating Vision-Language Models for 3D Geospatial Reasoning from Aerial Imagery](https://arxiv.org/abs/2512.07276) · [GitHub](https://github.com/mm1129/Geo3DVQA)<br>
  仅凭彩色航拍图估算地物高度，推断含垂直尺度的三维地理关系。
- [Stitch and Tell: A Structured Multimodal Data Augmentation Method for Spatial Understanding](https://arxiv.org/abs/2512.06769)<br>
  拼接图像并生成描述，让模型学习物体之间的相对位置。
- [Probing the effectiveness of World Models for Spatial Reasoning through Test-time Scaling](https://arxiv.org/abs/2512.05809) · [GitHub](https://github.com/chandar-lab/visa-for-mindjourney)<br>
  检验世界模型生成的新视角是否真的能帮助判断空间关系。
- [Towards Cross-View Point Correspondence in Vision-Language Models](https://arxiv.org/abs/2512.04686) · [GitHub](https://github.com/WangYipu2002/CrossPoint)<br>
  给定一幅画面上的点，在另一视角中找出同一位置的投影。
- [COOPER: A Unified Model for Cooperative Perception and Reasoning in Spatial Intelligence](https://arxiv.org/abs/2512.04563)<br>
  综合多方观测，在共同场景中判断各物体的空间关系。
- [SpaceTools: Tool-Augmented Spatial Reasoning via Double Interactive RL](https://arxiv.org/abs/2512.04069) · [GitHub](https://github.com/spacetools/SpaceTools) · [Project](https://spacetools.github.io)<br>
  训练模型调用工具测量空间关系，处理机器人所需的精细几何判断。
- [CartoMapQA: A Fundamental Benchmark Dataset Evaluating Vision-Language Models on Cartographic Map Understanding](https://arxiv.org/abs/2512.03558) · [GitHub](https://github.com/ungquanghuy-kddi/CartoMapQA)<br>
  对照地图符号与比例尺估计图上距离，并沿路网推断行进路线。
- [Think, Then Look: Active Spatial Reasoning for House-Scale 3D Scene Understanding](https://arxiv.org/abs/2512.03284)<br>
  先分解涵盖整栋住宅的空间问题，再主动查找所需房间和观察视图。
- [Masking Matters: Unlocking the Spatial Reasoning Capabilities of LLMs for 3D Scene-Language Understanding](https://arxiv.org/abs/2512.02487) · [GitHub](https://github.com/Jyerim/3D-SLIM)<br>
  按物体的空间密度和问题指令分配注意力，减小输入顺序对推断的影响。
- [Reasoning Path and Latent State Analysis for Multi-view Visual Spatial Reasoning: A Cognitive Science Perspective](https://arxiv.org/abs/2512.02340) · [GitHub](https://github.com/pittisl/ReMindView-Bench) · [Data](https://huggingface.co/datasets/Xue0823/ReMindView-Bench)<br>
  对照推理过程与内部状态，检查模型如何整合并记住多视角场景。
- [Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling](https://arxiv.org/abs/2512.01821)<br>
  用图像生成结果反馈场景几何，学习相机位姿的相对变化。

### 2025-11

- [REM: Evaluating LLM Embodied Spatial Reasoning through Multi-Frame Trajectories](https://arxiv.org/abs/2512.00736)<br>
  沿多帧行动轨迹更新自身位置和周围环境，检验长程空间推断能力。
- [Words into World: A Task-Adaptive Agent for Language-Guided Spatial Retrieval in AR](https://arxiv.org/abs/2512.00294)<br>
  在增强现实场景中组合多个物体的位置条件，逐步检索符合描述的目标。
- [SpaceMind: Camera-Guided Modality Fusion for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2511.23075)<br>
  利用相机信息融合不同特征，仅凭彩色图像推断三维关系。
- [Geometrically-Constrained Agent for Spatial Reasoning](https://arxiv.org/abs/2511.22659)<br>
  将空间问题转成明确的几何约束，逐项核对视觉判断能否满足约束。
- [G$^2$VLM: Geometry Grounded Vision Language Model with Unified 3D Reconstruction and Spatial Reasoning](https://arxiv.org/abs/2511.21688) · [GitHub](https://github.com/Sage-PhysicalAI/G2VLM)<br>
  同时训练三维重建和空间问答，让模型用重建出的场景结构辅助推断。
- [SpatialBench: Benchmarking Multimodal Large Language Models for Spatial Cognition](https://arxiv.org/abs/2511.21471) · [GitHub](https://github.com/XPR2004/SpatialBench) · [Data](https://huggingface.co/datasets/XPR2004/SpatialBench)<br>
  在视频任务中串联场景观察、因果判断和空间规划。
- [Vision-Language Memory for Spatial Reasoning](https://arxiv.org/abs/2511.20644) · [GitHub](https://github.com/sair-lab/VLM2)<br>
  从二维视频积累跨视角一致的三维记忆，保留物体间几何关系。
- [LAST: LeArning to Think in Space and Time for Generalist Vision-Language Models](https://arxiv.org/abs/2511.19261)<br>
  让模型在回答前推断空间结构和时间变化，联合学习场景与视频理解。
- [MonoSR: Open-Vocabulary Spatial Reasoning from Monocular Images](https://arxiv.org/abs/2511.19119)<br>
  从单幅室内、户外或物体特写图像推断三维空间关系。
- [ORIGAMISPACE: Benchmarking Multimodal LLMs in Multi-Step Spatial Reasoning with Mathematical Constraints](https://arxiv.org/abs/2511.18450)<br>
  在数学约束下预测折纸图案、折叠步骤之间的空间关系与完整折痕图。
- [InfiniBench: Infinite Benchmarking for Visual Spatial Reasoning with Customizable Scene Complexity](https://arxiv.org/abs/2511.18200)<br>
  生成复杂度可控的三维场景，比较场景变化对空间判断的影响。
- [RoadBench: Benchmarking MLLMs on Fine-Grained Spatial Understanding and Reasoning under Urban Road Scenarios](https://arxiv.org/abs/2511.18011) · [GitHub](https://github.com/tsinghua-fib-lab/RoadBench)<br>
  对照俯视图和第一人称画面，从局部标线推断整段道路的空间关系。
- [SpatialGeo:Boosting Spatial Reasoning in Multimodal LLMs via Geometry-Semantics Fusion](https://arxiv.org/abs/2511.17308) · [GitHub](https://github.com/Ricky-PLUS/SpatialGeo) · [Project](https://ricky-plus.github.io/SpatialGeoPages)<br>
  分层融合物体语义和自监督几何特征，弥补视觉编码丢失的位置信息。
- [Solving Spatial Supersensing Without Spatial Supersensing](https://arxiv.org/abs/2511.16655) · [GitHub](https://github.com/bethgelab/supersanity)<br>
  让视频重复经过同一房间，检查跨场景回忆与累计计数是否可靠。
- [Video2Layout: Recall and Reconstruct Metric-Grounded Cognitive Map for Spatial Reasoning](https://arxiv.org/abs/2511.16160)<br>
  从视频重建带真实尺度的认知地图，细化物体位置与距离判断。
- [C2F-Space: Coarse-to-Fine Space Grounding for Spatial Instructions using Vision-Language Models](https://arxiv.org/abs/2511.15333)<br>
  按距离、几何形状和物体间关系，从粗到细圈出满足指令的区域。
- [Reasoning via Video: The First Evaluation of Video Models' Reasoning Abilities through Maze-Solving Tasks](https://arxiv.org/abs/2511.15065)<br>
  在多种迷宫中比较视频生成模型与视觉语言模型的多步路径规划。
- [Error-Driven Scene Editing for 3D Grounding in Large Language Models](https://arxiv.org/abs/2511.14086) · [GitHub](https://github.com/zhangyuejoslin/Deer-3D)<br>
  编辑三维场景中物体的位置，用反事实样例纠正指代判断偏差。
- [Scaling Spatial Intelligence with Multimodal Foundation Models](https://arxiv.org/abs/2511.13719) · [GitHub](https://github.com/OpenSenseNova/SenseNova-SI) · [Hugging Face](https://huggingface.co/collections/sensenova/sensenova-si)<br>
  比较训练数据规模对视角转换和场景推理的影响，分析语言捷径。
- [Is your VLM Sky-Ready? A Comprehensive Spatial Intelligence Benchmark for UAV Navigation](https://arxiv.org/abs/2511.13269) · [GitHub](https://github.com/linglingxiansen/SpatialSKy) · [Project](https://github.com/linglingxiansen/SpatialSKy/tree/main/benchmark)<br>
  从无人机视角估算距离和高度，判断备选位置是否适合降落。
- [Video Spatial Reasoning with Object-Centric 3D Rollout](https://arxiv.org/abs/2511.13190)<br>
  训练时扰动物体的三维几何属性，检验位置、朝向与物体关系判断。
- [Imagine in Space: Exploring the Frontier of Spatial Intelligence and Reasoning Efficiency in Vision Language Models](https://arxiv.org/abs/2511.13782)<br>
  改变合成场景中的空间问题，比较答题准确率与推理开销。
- [Spatial Reasoning in Multimodal Large Language Models: A Survey of Tasks, Benchmarks and Methods](https://arxiv.org/abs/2511.15722)<br>
  对照多模态大模型空间推理的任务定义、数据和评测方法。
- [Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression](https://arxiv.org/abs/2511.11239)<br>
  将三维推断和具体数值生成分开处理，减少空间答案的数值误差。
- [Abstract 3D Perception for Spatial Intelligence in Vision-Language Models](https://arxiv.org/abs/2511.10946)<br>
  将场景抽象为三维表示，利用其几何结构回答空间问题。
- [AffordBot: 3D Fine-grained Embodied Reasoning via Multimodal Large Language Models](https://arxiv.org/abs/2511.10017)<br>
  选择信息最充分的视角，推断可交互部件的位置与可行运动方式。
- [SpatialThinker: Reinforcing Scene Graph-Grounded Spatial Reasoning via Dense Rewards](https://arxiv.org/abs/2511.07403)<br>
  先生成物体和关系组成的场景图，再据图推断空间关系。
- [Visual Spatial Tuning](https://arxiv.org/abs/2511.05491)<br>
  将位置感知与关系推断分开训练，检验跨视图和视频问答能力。
- [Cambrian-S: Towards Spatial Supersensing in Video](https://arxiv.org/abs/2511.04670) · [GitHub](https://github.com/cambrian-mllm/cambrian-s) · [Hugging Face](https://huggingface.co/collections/nyu-visionx/vsi-super) · [Project](https://cambrian-mllm.github.io/cambrian-s/)<br>
  在长视频中回忆场景并持续计数，检验跨时间的空间记忆。
- [SIMS-V: Simulated Instruction-Tuning for Spatial Video Understanding](https://arxiv.org/abs/2511.04668) · [Project](https://ellisbrown.github.io/sims-v)<br>
  用模拟视频训练距离测量、视角转换与跨帧跟踪。
- [Benchmark Designers Should "Train on the Test Set" to Expose Exploitable Non-Visual Shortcuts](https://arxiv.org/abs/2511.04655) · [GitHub](https://github.com/vision-x-nyu/test-set-training) · [Project](https://vision-x-nyu.github.io/test-set-training)<br>
  从纯文字答题中找出空间题库的选项偏差，删减可被猜中的题目。
- [Actial: Activate Spatial Reasoning Ability of Multimodal Large Language Models](https://arxiv.org/abs/2511.01618)<br>
  用视角变化数据预训练，再用强化学习优化三维空间问答。
- [ProcWorld: Benchmarking Large Model Planning in Reachability-Constrained Environments](https://aclanthology.org/2025.emnlp-main.635/)<br>
  在有通行限制的场景中，根据视觉布局判断可达性并规划路线。

### 2025-10

- [Spatial-SSRL: Enhancing Spatial Understanding via Self-Supervised Reinforcement Learning](https://arxiv.org/abs/2510.27606) · [GitHub](https://github.com/InternLM/Spatial-SSRL)<br>
  通过图块重排、翻转识别和深度排序学习三维相对位置。
- [A Multi-Modal Neuro-Symbolic Approach for Spatial Reasoning-Based Visual Grounding in Robotics](https://arxiv.org/abs/2510.27033)<br>
  联合全景图和点云识别场景实体，用符号规则推断空间关系。
- [Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks](https://arxiv.org/abs/2510.25760) · [Project](https://github.com/zhengxuJosh/Awesome-Multimodal-Spatial-Reasoning)<br>
  串联二维关系判断、场景布局推断与三维空间操作。
- [SpatialTraceGen: High-Fidelity Traces for Efficient VLM Spatial Reasoning Distillation](https://arxiv.org/abs/2511.00054)<br>
  收集教师调用多个工具分步解题的轨迹，用少量样本训练空间推理。
- [Enhancing Vision-Language Models for Autonomous Driving through Task-Specific Prompting and Spatial Reasoning](https://arxiv.org/abs/2510.24152) · [GitHub](https://github.com/wuaodi/UCAS-CSU-phase2)<br>
  为驾驶画面指定坐标系和方向规则，关联多个摄像头下的物体。
- [DynaSolidGeo: A Dynamic Benchmark for Genuine Spatial Mathematical Reasoning of VLMs in Solid Geometry](https://arxiv.org/abs/2510.22340) · [GitHub](https://github.com/ChangtiWu/DynaSolidGeo) · [Data](https://huggingface.co/datasets/MaplesWCT/DynaSolidGeo-Sample) · [Project](https://zgca-ai4edu.github.io/DynaSolidGeo)<br>
  动态改写立体几何题，检查心理旋转与空间想象环节的错误。
- [GRAID: Enhancing Spatial Reasoning of VLMs Through High-Fidelity Data Generation](https://arxiv.org/abs/2510.22118) · [GitHub](https://github.com/KE7/graid) · [Project](https://ke7.github.io/graid)<br>
  从道路图像生成物体相对位置问答，检验对新场景的迁移。
- [Towards Physics-informed Spatial Intelligence with Human Priors: An Autonomous Driving Pilot Study](https://arxiv.org/abs/2510.21160)<br>
  在驾驶画面的网格中标出物体布局与相互关系，区分空间判断和语言先验。
- [Seeing Across Views: Benchmarking Spatial Reasoning of Vision-Language Models in Robotic Scenes](https://arxiv.org/abs/2510.19400) · [GitHub](https://github.com/microsoft/MV-RoboBench) · [Project](https://aaronfengzy.github.io/MV-RoboBench-Webpage)<br>
  对照操作现场的多相机画面，检验跨视角空间判断与任务执行的关联。
- [DSI-Bench: A Benchmark for Dynamic Spatial Intelligence](https://arxiv.org/abs/2510.18873)<br>
  将观察者与物体的运动拆成九种组合，检验动态三维空间判断。
- [Think with 3D: Geometric Imagination Grounded Spatial Reasoning from Limited Views](https://arxiv.org/abs/2510.18632) · [GitHub](https://github.com/zhangquanchen/3DThinker)<br>
  从少数视图想象三维几何，补足遮挡或未观察区域的空间线索。
- [Pursuing Minimal Sufficiency in Spatial Reasoning](https://arxiv.org/abs/2510.16688) · [GitHub](https://github.com/gyj155/mssr)<br>
  从语言指令确定观察方向，逐步筛出回答空间问题所需的证据。
- [DIV-Nav: Open-Vocabulary Spatial Relationships for Multi-Object Navigation](https://arxiv.org/abs/2510.16518) · [Project](https://anonsub42.github.io/reponame)<br>
  先找出多个物体共存的区域，再逐一核验指令中的相对位置条件。
- [Neuro-Symbolic Spatial Reasoning in Segmentation](https://arxiv.org/abs/2510.15841)<br>
  用空间关系规则约束视觉语言模型的分割结果，区分相似物体。
- [Spatial Preference Rewarding for MLLMs Spatial Understanding](https://arxiv.org/abs/2510.14374) · [GitHub](https://github.com/hanqiu-hq/SPR)<br>
  按空间描述的准确程度给模型回答排序，训练细粒度空间判断。
- [Spatial-DISE: A Unified Benchmark for Evaluating Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.13394) · [GitHub](https://github.com/shinmohuang/SpatialDise) · [Project](https://shinmohuang.github.io/spatialdise_page)<br>
  将物体自身与物体间的空间关系分为静态和动态两类考查。
- [Prompt-Guided Spatial Understanding with RGB-D Transformers for Fine-Grained Object Relation Reasoning](https://arxiv.org/abs/2510.11996)<br>
  将物体掩码的位置和尺寸写入提示，辅助三维空间问答。
- [Video-STR: Reinforcing MLLMs in Video Spatio-Temporal Reasoning with Relation Graph](https://arxiv.org/abs/2510.10976)<br>
  利用可验证的视频问答训练模型联合推断空间和时间关系。
- [SpaceVista: All-Scale Visual Spatial Reasoning from mm to km](https://arxiv.org/abs/2510.09606) · [GitHub](https://github.com/PeiwenSun2000/SpaceVista) · [Project](https://peiwensun2000.github.io/mm2km)<br>
  结合尺度信息分阶段训练，把空间估算从毫米扩展到公里。
- [CapGeo-Bench: Decoupling Visual Perception from Reasoning and Evaluating Geometric Understanding](https://arxiv.org/abs/2510.09302) · [GitHub](https://github.com/YuYingLi0/CapGeo)<br>
  逐项核对几何图形、相互位置与数值标注，分离读图错误和解题错误。
- [Thinking with Camera: A Unified Multimodal Model for Camera-Centric Understanding and Generation](https://arxiv.org/abs/2510.08673) · [GitHub](https://github.com/KangLiao929/Puffin) · [Project](https://kangliao929.github.io/projects/puffin)<br>
  用语言描述相机参数和拍摄方式，关联画面线索与相机几何。
- [SpatialLadder: Progressive Training for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2510.08531) · [GitHub](https://github.com/ZJU-REAL/SpatialLadder) · [Project](https://zju-real.github.io/SpatialLadder)<br>
  从位置感知逐级训练到多步推断，检验对新空间场景的泛化。
- [NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions](https://arxiv.org/abs/2510.08173)<br>
  用六类含空间条件的导航指令，检查智能体如何把方位描述落实为动作。
- [Reasoning under Vision: Understanding Visual-Spatial Cognition in Vision-Language Models for CAPTCHA](https://arxiv.org/abs/2510.06067)<br>
  比较七类视觉验证码中的空间判断和坐标定位误差。
- [Spatial CAPTCHA: Generatively Benchmarking Spatial Reasoning for Human-Machine Differentiation](https://arxiv.org/abs/2510.03863)<br>
  用空间验证码比较人和模型处理遮挡、换位与心理旋转的能力。
- [Spatial-ViLT: Enhancing Visual Spatial Reasoning through Multi-Task Learning](https://arxiv.org/abs/2510.03441)<br>
  结合遮挡训练与模型集成，判断物体的方向、拓扑与远近关系。
- [RewardMap: Tackling Sparse Rewards in Fine-grained Visual Reasoning via Multi-Stage Reinforcement Learning](https://arxiv.org/abs/2510.02240) · [GitHub](https://github.com/fscdc/RewardMap) · [Project](https://fscdc.github.io/RewardMap)<br>
  在交通线路图上拆解路线推理，给中间步骤提供反馈。
- [Mamba-3VL: Taming State Space Model for 3D Vision Language Learning](https://iccv.thecvf.com/virtual/2025/poster/2351)<br>
  按物体间的关系安排三维扫描顺序，保留判断相对位置所需的信息。

### 2025-09

- [SpinBench: Perspective and Rotation as a Lens on Spatial Reasoning in VLMs](https://arxiv.org/abs/2509.25390) · [GitHub](https://github.com/ZhangYuyou-10/SpinBench) · [Data](https://huggingface.co/datasets/YuyouZhang/SpinBench) · [Project](https://spinbench25.github.io/)<br>
  逐级测试平移、旋转、物体相对姿态和观察视角变化的辨别能力。
- [Visual Jigsaw Post-Training Improves MLLMs](https://arxiv.org/abs/2509.25190) · [GitHub](https://github.com/penghao-wu/visual_jigsaw) · [Project](https://penghao-wu.github.io/visual_jigsaw)<br>
  打乱图像块，让模型用文字给出复原布局所需的排列顺序。
- [VideoAnchor: Reinforcing Subspace-Structured Visual Cues for Coherent Visual-Spatial Reasoning](https://arxiv.org/abs/2509.25151) · [GitHub](https://github.com/feufhd/VideoAnchor)<br>
  强化模型对视频中关键视觉特征的注意，减少空间推理时的语言偏差。
- [Visual serial processing deficits explain divergences in human and VLM reasoning](https://arxiv.org/abs/2509.25142)<br>
  改变图形推理、计数和心理旋转需要的观察步骤，对照人类与模型表现。
- [Euclid's Gift: Enhancing Spatial Perception and Reasoning in Vision-Language Models via Geometric Surrogate Tasks](https://arxiv.org/abs/2509.24473) · [Project](https://zgca-ai4edu.github.io/Euclids_Gift)<br>
  用平面和立体几何题训练模型，检验所学知识能否迁移到空间问答。
- [Spatial Reasoning in Foundation Models: Benchmarking Object-Centric Spatial Understanding](https://arxiv.org/abs/2509.21922)<br>
  在可控场景中分别检查物体框、整体布局与物体间关系的判断。
- [Learning GUI Grounding with Spatial Reasoning from Visual Feedback](https://arxiv.org/abs/2509.21552)<br>
  判断光标与目标控件的相对方位，根据每次移动后的画面修正方向。
- [Blueprint-Bench: Comparing spatial intelligence of LLMs, agents and image models](https://arxiv.org/abs/2509.25229)<br>
  根据多张住宅照片推断房间布局，绘制对应的二维户型图。
- [How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective](https://arxiv.org/abs/2509.18905) · [GitHub](https://github.com/song2yu/SIBench-VSR) · [Data](https://huggingface.co/datasets/Two-hot/SIBench) · [Project](https://sibench.github.io/Awesome-Visual-Spatial-Reasoning)<br>
  在感知、理解和规划任务中对照估距与跨视角推断表现。
- [SD-VLM: Spatial Measuring and Understanding with Depth-Encoded Vision-Language Models](https://arxiv.org/abs/2509.17664) · [GitHub](https://github.com/cpystan/SD-VLM) · [Data](https://huggingface.co/datasets/cpystan/MSMU)<br>
  将深度加入位置编码，利用精确物理标注训练三维空间测量。
- [GeoPQA: Bridging the Visual Perception Gap in MLLMs for Geometric Reasoning](https://arxiv.org/abs/2509.17437)<br>
  用基础几何概念和位置关系提问，分辨读图错误和后续推理错误。
- [See&amp;Trek: Training-Free Spatial Prompting for Multimodal Large Language Model](https://arxiv.org/abs/2509.16087)<br>
  从视频选择信息丰富的关键帧，用空间提示串联不同视角。
- [SmolRGPT: Efficient Spatial Reasoning for Warehouse Environments with 600M Parameters](https://arxiv.org/abs/2509.15490) · [GitHub](https://github.com/abtraore/SmolRGPT)<br>
  结合仓库图像与深度信息，判断指定区域之间的空间关系。
- [3D Aware Region Prompted Vision Language Model](https://arxiv.org/abs/2509.13317)<br>
  用区域提示关联多帧中的物体，推断相对位置和实际尺寸。
- [Attribute-based Object Grounding and Robot Grasp Detection with Spatial Reasoning](https://arxiv.org/abs/2509.08126)<br>
  用深度与相对位置指令区分桌面上的同类物体，并推断抓取姿态。
- [Spatial Reasoning with Vision-Language Models in Ego-Centric Multi-View Scenes](https://arxiv.org/abs/2509.06266) · [GitHub](https://github.com/vbdi/Ego3D-Bench) · [Data](https://huggingface.co/datasets/vbdai/Ego3D-Bench)<br>
  利用户外第一人称多视图，推断观察者与周围目标的空间关系。
- [Why Do MLLMs Struggle with Spatial Understanding? A Systematic Analysis from Data to Architecture](https://arxiv.org/abs/2509.02359) · [Data](https://huggingface.co/datasets/WanyueZhang/MulSeT)<br>
  对照单图、多视图与视频，分辨训练数据和模型结构如何影响空间判断。
- [Understanding Space Is Rocket Science -- Only Top Reasoning Models Can Solve Spatial Understanding Tasks](https://arxiv.org/abs/2509.02175) · [GitHub](https://github.com/nilshoehing/rocketscience)<br>
  用实景对照图文分辨空间排序错误来自定位还是关系推断。
- [Omnidirectional Spatial Modeling from Correlated Panoramas](https://arxiv.org/abs/2509.02164)<br>
  在相互关联的全景图之间匹配场景，检验不同视角下的空间一致性。

### 2025-08

- [Beyond Pixels: Introducing Geometric-Semantic World Priors for Video-based Embodied Models via Spatio-temporal Alignment](https://arxiv.org/abs/2509.00210)<br>
  用第一人称视频构建隐式认知地图，按任务回忆物体和环境几何。
- [How Well Do Vision--Language Models Understand Cities? A Comparative Study on Spatial Reasoning from Street-View Images](https://arxiv.org/abs/2508.21565)<br>
  从城市街景推断物体间的空间关系，比较否定和反事实提问的难度。
- [11Plus-Bench: Demystifying Multimodal LLM Spatial Reasoning with Cognitive-Inspired Analysis](https://arxiv.org/abs/2508.20068)<br>
  用标准空间能力测验对照人与模型，分析图形复杂度如何影响作答。
- [TinyGiantVLM: A Lightweight Vision-Language Architecture for Spatial Reasoning under Resource Constraints](https://arxiv.org/abs/2508.17595)<br>
  在仓库画面中辨别货物和周围物体的细微位置关系。
- [From reactive to cognitive: brain-inspired spatial intelligence for embodied agents](https://arxiv.org/abs/2508.17198)<br>
  把第一人称行进记录转为全局认知地图，再按目标检索空间线索。
- [MaRVL-QA: A Benchmark for Mathematical Reasoning over Visual Landscapes](https://arxiv.org/abs/2508.17180)<br>
  在函数图像中数出局部极值等拓扑特征，辨认图形经历的几何变换。
- [RynnEC: Bringing MLLMs into Embodied World](https://arxiv.org/abs/2508.14160) · [GitHub](https://github.com/alibaba-damo-academy/RynnEC) · [Data](https://huggingface.co/datasets/Alibaba-DAMO-Academy/RynnEC-Bench)<br>
  从第一人称视频提取物体区域，在相机与世界坐标系中判断关系。
- [RotBench: Evaluating Multimodal Large Language Models on Identifying Image Rotation](https://arxiv.org/abs/2508.13968) · [GitHub](https://github.com/tianyiniu/RotBench)<br>
  判断照片旋转了多少度，特别检验能否分清顺时针和逆时针转向。
- [Holistic Evaluation of Multimodal LLMs on Spatial Intelligence](https://arxiv.org/abs/2508.13142) · [GitHub](https://github.com/EvolvingLMMs-Lab/EASI) · [Hugging Face](https://huggingface.co/spaces/lmms-lab-si/EASI-Leaderboard)<br>
  在八个空间基准上对照人和模型的表现，归纳共同失误。
- [UniUGG: Unified 3D Understanding and Generation via Geometric-Semantic Encoding](https://arxiv.org/abs/2508.11952)<br>
  结合参考图和指定视角变换预测三维场景，同时回答空间问题。
- [Advancing 3D Scene Understanding with MV-ScanQA Multi-View Reasoning Evaluation and TripAlign Pre-training Dataset](https://arxiv.org/abs/2508.11058) · [GitHub](https://github.com/matthewdm0816/MVScanQA) · [Project](https://matthewdm0816.github.io/tripalign-mvscanqa)<br>
  用必须整合多幅画面才能回答的问题，检验跨视角场景理解。
- [STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes](https://arxiv.org/abs/2508.10427) · [GitHub](https://github.com/turingmotors/STRIDE-QA-Dataset) · [Project](https://turingmotors.github.io/stride-qa)<br>
  在城市驾驶视频中定位道路目标，检验后续运动预测能否前后一致。
- [SIFThinker: Spatially-Aware Image Focus for Visual Reasoning](https://arxiv.org/abs/2508.06259) · [GitHub](https://github.com/bytedance/SIFThinker)<br>
  交替生成带深度的定位框和文字步骤，修正空间题中的关注区域。
- [Beyond the Visible: Benchmarking and Improving Occlusion Perception in Multimodal Large Language Models](https://arxiv.org/abs/2508.04059) · [Project](https://byzhaochen.github.io/O-Bench)<br>
  从物体露出的局部推测整体形状，判断遮挡关系并作定量估计。
- [VLM4D: Towards Spatiotemporal Awareness in Vision Language Models](https://arxiv.org/abs/2508.02095)<br>
  在实拍和合成视频中区分平移、旋转、视角变化与运动连续性。

### 2025-07

- [Enhancing Spatial Reasoning through Visual and Textual Thinking](https://arxiv.org/abs/2507.20529)<br>
  交替利用图像与文字推理，判断二维和三维空间关系。
- [LRR-Bench: Left, Right or Rotate? Vision-Language models Still Struggle With Spatial Understanding Tasks](https://arxiv.org/abs/2507.20174)<br>
  分别考查画面中的绝对方位和物体在三维空间中的移动与旋转。
- [Spatial 3D-LLM: Exploring Spatial Awareness in 3D Vision-Language Models](https://arxiv.org/abs/2507.16524) · [Project](https://github.com/bjshuyuan/Spatial-3D-LLM)<br>
  根据三维场景估计物体在各轴上的间距，再按指令推断物体应移到哪里。
- [MindJourney: Test-Time Scaling with World Models for Spatial Reasoning](https://arxiv.org/abs/2507.12508) · [GitHub](https://github.com/UMass-Embodied-AGI/MindJourney) · [Project](https://umass-embodied-agi.github.io/MindJourney)<br>
  让世界模型模拟观察位置的变化，用新视角解答空间题。
- [Assessing the Value of Visual Input: A Benchmark of Multimodal Large Language Models for Robotic Path Planning](https://arxiv.org/abs/2507.12391)<br>
  在二维网格上规划无碰撞最短路，对照纯文字与图文输入的差异。
- [M2-Reasoning: Empowering MLLMs with Unified General and Spatial Reasoning](https://arxiv.org/abs/2507.08306)<br>
  联合训练通用题与空间题，用可验证的答案反馈优化多步推理。
- [SURPRISE3D: A Dataset for Spatial Understanding and Reasoning in Complex 3D Scenes](https://arxiv.org/abs/2507.07781) · [GitHub](https://github.com/liziwennba/SURPRISE3D)<br>
  去掉物体名称，要求模型凭相对位置、视角和实际距离分割目标。
- [Enhancing Spatial Reasoning in Vision-Language Models via Chain-of-Thought Prompting and Reinforcement Learning](https://arxiv.org/abs/2507.13362) · [GitHub](https://github.com/Yvonne511/spatial-vlm-investigator)<br>
  在空间问答上对比监督微调与强化学习，检查跨数据集泛化。
- [RoboBrain 2.0 Technical Report](https://arxiv.org/abs/2507.02029)<br>
  在具身场景中推断可操作位置、空间指代与物体运动轨迹。
- [Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision-Language Models](https://arxiv.org/abs/2507.02978)<br>
  从二维到三维，追踪形变过程如何改变物体结构。
- [Testing Spatial Intuitions of Humans and Large Language and Multimodal Models in Analogies](https://aclanthology.org/2025.analogyangle-1.9/)<br>
  对比人、语言模型和视觉语言模型对空间类比的生成与理解。

### 2025-06

- [GeoProg3D: Compositional Visual Reasoning for City-Scale 3D Language Fields](https://arxiv.org/abs/2506.23352) · [GitHub](https://github.com/snskysk/GeoProg3D) · [Project](https://snskysk.github.io/GeoProg3D)<br>
  在城市三维场景中组合地标、方向、距离和海拔条件进行测量与定位。
- [UrbanLLaVA: A Multi-modal Large Language Model for Urban Intelligence with Spatial Reasoning and Understanding](https://arxiv.org/abs/2506.23219) · [GitHub](https://github.com/tsinghua-fib-lab/UrbanLLaVA)<br>
  将局部街景与城市全局信息关联，分阶段学习空间关系和领域知识。
- [Enhancing Spatial Reasoning in Multimodal Large Language Models through Reasoning-based Segmentation](https://arxiv.org/abs/2506.23120)<br>
  先找出相关参照物，再按空间关系分割指令指定的目标。
- [MARBLE: An Agentic Benchmark for Spatial Reasoning and Visual Abstraction](https://arxiv.org/abs/2506.22992)<br>
  在立方体、迷宫和积木环境中改变观察方式和规划长度。
- [Visual Structures Helps Visual Reasoning: Addressing the Binding Problem in VLMs](https://arxiv.org/abs/2506.22146)<br>
  重组视觉输入，减少多物体场景中属性与位置关系的错配。
- [Fine-Grained Preference Optimization Improves Spatial Reasoning in VLMs](https://arxiv.org/abs/2506.21656)<br>
  分别给定位描述和逻辑推断提供偏好反馈，改进细粒度关系判断。
- [MindCube: Spatial Mental Modeling from Limited Views](https://arxiv.org/abs/2506.21458) · [GitHub](https://github.com/mll-lab-nu/MindCube) · [Data](https://huggingface.co/datasets/MLL-Lab/MindCube) · [Project](https://mind-cube.github.io/)<br>
  用稀疏视图构建认知地图，推演转身或移动后物体的相对位置。
- [InternSpatial: A Comprehensive Dataset for Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2506.18385)<br>
  构造空间推理训练集和独立题集，检验跨场景空间问答。
- [CLiViS: Unleashing Cognitive Map through Linguistic-Visual Synergy for Embodied Visual Reasoning](https://arxiv.org/abs/2506.17629) · [GitHub](https://github.com/Teacher-Tom/CLiViS)<br>
  依任务规划反复查阅第一人称视频，更新认知地图来推断时空关系。
- [SIRI-Bench: Challenging VLMs' Spatial Intelligence through Complex Reasoning Tasks](https://arxiv.org/abs/2506.14512)<br>
  将抽象数学题改写成三维场景中的视频问题，考查空间结构推断。
- [Reinforcing Spatial Reasoning in Vision-Language Models with Interwoven Thinking and Visual Drawing](https://arxiv.org/abs/2506.09965)<br>
  让模型通过逐步绘图完成空间想象和操作。
- [3D-Aware Vision-Language Models Fine-Tuning with Geometric Distillation](https://arxiv.org/abs/2506.09883)<br>
  蒸馏跨视图对应、相对深度和稠密匹配信息，增强三维几何判断。
- [GIQ: Benchmarking 3D Geometric Reasoning of Vision Foundation Models with Simulated and Real Polyhedra](https://arxiv.org/abs/2506.08194)<br>
  用不同对称性和复杂度的多面体，检验对称识别与心像旋转能力。
- [SpaCE-10: A Comprehensive Benchmark for Multimodal Large Language Models in Compositional Spatial Intelligence](https://arxiv.org/abs/2506.07966)<br>
  从单项能力到多条件组合，追踪计数失误如何影响空间判断。
- [EOC-Bench: Can MLLMs Identify, Recall, and Forecast Objects in an Egocentric World?](https://arxiv.org/abs/2506.05287)<br>
  从第一人称视频回溯物体相对位置和运动状态的变化。
- [From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes](https://arxiv.org/abs/2506.04897)<br>
  根据距离与相对位置条件，找出三维场景中符合要求的空间区域。
- [Unfolding Spatial Cognition: Evaluating Multimodal Models on Visual Simulations](https://arxiv.org/abs/2506.04633) · [GitHub](https://github.com/STARE-bench/STARE)<br>
  通过多步视觉模拟推演物体经一连串空间变换后的状态。
- [SAVVY: Spatial Awareness via Audio-Visual LLMs through Seeing and Hearing](https://arxiv.org/abs/2506.05414) · [GitHub](https://github.com/shlizee/savvy) · [Project](https://zijuncui02.github.io/SAVVY)<br>
  结合视频和空间音频追踪物体，将第一人称轨迹转到统一地图。
- [RoboRefer: Towards Spatial Referring with Reasoning in Vision-Language Models for Robotics](https://arxiv.org/abs/2506.04308) · [GitHub](https://github.com/Zhoues/RoboRefer) · [Data](https://huggingface.co/datasets/BAAI/RefSpatial-Bench) · [Project](https://zhoues.github.io/RoboRefer)<br>
  按多步空间描述寻找目标，逐步核对有关距离与方向的判断。
- [Struct2D: A Perception-Guided Framework for Spatial Reasoning in MLLMs](https://arxiv.org/abs/2506.04220) · [GitHub](https://github.com/neu-3dvi/struct2d)<br>
  为模型提供结构化二维线索，分辨读图失误和空间推理失误。
- [Spatial Understanding from Videos: Structured Prompts Meet Simulation Data](https://arxiv.org/abs/2506.03642)<br>
  分解视频中的场景与问题，用模拟数据检验多步空间推断。
- [OmniSpatial: Towards Comprehensive Spatial Reasoning Benchmark for Vision Language Models](https://arxiv.org/abs/2506.03135) · [GitHub](https://github.com/qizekun/OmniSpatial) · [Data](https://huggingface.co/datasets/qizekun/OmniSpatial)<br>
  比较动态变化、物体关系、空间交互和视角转换四类判断。
- [3DRS: MLLMs Need 3D-Aware Representation Supervision for Scene Understanding](https://arxiv.org/abs/2506.01946) · [GitHub](https://github.com/Visual-AI/3DRS) · [Project](https://visual-ai.github.io/3drs)<br>
  用跨视图对应诊断模型的三维感知，再从三维模型中蒸馏空间特征。
- [SVQA-R1: Reinforcing Spatial Reasoning in MLLMs via View-Consistent Reward Optimization](https://arxiv.org/abs/2506.01371)<br>
  改变视角和相对位置，用多视图答案的一致性训练空间问答。

### 2025-05

- [Learning from Videos for 3D World: Enhancing MLLMs with 3D Vision Geometry Priors](https://arxiv.org/abs/2505.24625)<br>
  直接从视频提取三维几何特征，与视觉信息结合后推断场景关系。
- [Out of Sight, Not Out of Context? Egocentric Spatial Reasoning in VLMs Across Disjoint Frames](https://arxiv.org/abs/2505.24257)<br>
  判断从未同框出现的两个物体之间的空间关系。
- [MMSI-Bench: A Benchmark for Multi-Image Spatial Intelligence](https://arxiv.org/abs/2505.23764) · [GitHub](https://github.com/Sage-PhysicalAI/MMSI-Bench) · [Data](https://huggingface.co/datasets/RunsenXu/MMSI-Bench)<br>
  通过多图选择题区分定位、重叠匹配、场景变换和空间逻辑错误。
- [Spatial-MLLM: Boosting MLLM Capabilities in Visual-based Spatial Intelligence](https://arxiv.org/abs/2505.23747) · [GitHub](https://github.com/THU-SI/Spatial-MLLM) · [Project](https://diankun-wu.github.io/Spatial-MLLM/)<br>
  分别提取二维语义和场景结构，从多张平面图像推断三维空间关系。
- [Grounded Reinforcement Learning for Visual Reasoning](https://arxiv.org/abs/2505.23678)<br>
  逐步标出推理所用区域并按需放大，在空间关系题上检验依据。
- [3DLLM-Mem: Long-Term Spatial-Temporal Memory for Embodied 3D Large Language Model](https://arxiv.org/abs/2505.22657)<br>
  在多房间环境调用历史观察，推断物体关系随交互发生的变化。
- [Spatial Knowledge Graph-Guided Multimodal Synthesis](https://arxiv.org/abs/2505.22633) · [GitHub](https://github.com/zjunlp/Knowledge2Data)<br>
  根据空间知识图谱合成方向和距离关系问答。
- [Seeing Isn't Orienting: A Cognitively Informed Hierarchical Benchmark for Object Orientation in MLLMs](https://arxiv.org/abs/2505.21649) · [Data](https://huggingface.co/datasets/appledora/DORI-Benchmark)<br>
  将物体朝向从一般位置判断中分离，分层检验方向辨别能力。
- [ViewSpatial-Bench: Evaluating Multi-perspective Spatial Localization in Vision-Language Models](https://arxiv.org/abs/2505.21500) · [GitHub](https://github.com/ZJU-REAL/ViewSpatial-Bench) · [Data](https://huggingface.co/datasets/lidingm/ViewSpatial-Bench) · [Project](https://zju-real.github.io/ViewSpatial-Page)<br>
  按不同观察者的视角定位目标，检查模型切换参照系后的方位判断。
- [SOLIDGEO: Measuring Multimodal Spatial Math Reasoning in Solid Geometry](https://arxiv.org/abs/2505.21177)<br>
  根据立体几何图推断投影、展开形状、空间度量与向量关系。
- [Jigsaw-Puzzles: From Seeing to Understanding to Reasoning in Vision-Language Models](https://arxiv.org/abs/2505.20728) · [Data](https://huggingface.co/datasets/zesen01/Jigsaw-Puzzles)<br>
  拆分真实图像，依据各个碎片间的相对位置推断整体结构。
- [MMPerspective: Do MLLMs Understand Perspective? A Comprehensive Benchmark for Perspective Perception, Reasoning, and Robustness](https://arxiv.org/abs/2505.20426) · [Project](https://yunlong10.github.io/MMPerspective)<br>
  识别图像的透视线索，检查保持透视关系的变换是否改变几何判断。
- [VLM-3R: Vision-Language Models Augmented with Instruction-Aligned 3D Reconstruction](https://arxiv.org/abs/2505.20279) · [GitHub](https://github.com/VITA-Group/VLM-3R) · [Project](https://vlm-3r.github.io/)<br>
  将重建的三维结构与问题指令对齐，追踪物体关系随时间的变化。
- [MineAnyBuild: Benchmarking Spatial Planning for Open-world AI Agents](https://arxiv.org/abs/2505.20148)<br>
  把图文建筑要求转成可执行的建造步骤，检查空间布局与可行性。
- [Agentic 3D Scene Generation with Spatially Contextualized VLMs](https://arxiv.org/abs/2505.20129) · [Project](https://spatctxvlm.github.io/project_page)<br>
  用场景图记录物体间的多重约束，推断三维布局并生成场景。
- [Can Multimodal Large Language Models Understand Spatial Relations?](https://arxiv.org/abs/2505.19015)<br>
  变换观察视角或参照对象，判断真实照片中物体之间的位置关系。
- [Multi-SpatialMLLM: Multi-Frame Spatial Understanding with Multi-Modal Large Language Models](https://arxiv.org/abs/2505.17015)<br>
  联合训练深度判断、视觉对应和动态感知，整合多帧中的空间信息。
- [SpatialScore: Towards Comprehensive Evaluation for Spatial Intelligence](https://arxiv.org/abs/2505.17012) · [GitHub](https://github.com/haoningwu3639/SpatialScore) · [Project](https://haoningwu3639.github.io/SpatialScore)<br>
  用三十类空间任务比较问答微调与调用空间感知工具的效果。
- [Bridging the Dynamic Perception Gap: Training-Free Draft Chain-of-Thought for Dynamic Multimodal Spatial Reasoning](https://arxiv.org/abs/2505.16579) · [Project](https://github.com/Cratileo/D2R)<br>
  在图上画出运动过程，辅助推断物体位置随时间的变化。
- [STAR-R1: Spatial TrAnsformation Reasoning by Reinforcing Multimodal LLMs](https://arxiv.org/abs/2505.15804) · [Project](https://github.com/zongzhao23/STAR-R1)<br>
  将视觉变换拆成可验证步骤，按局部变换是否正确给出奖励。
- [InSpire: Vision-Language-Action Models with Intrinsic Spatial Reasoning](https://arxiv.org/abs/2505.13888)<br>
  先回答物体相对机器人的方向，再预测动作，减少对固定布局的依赖。
- [3D Visual Illusion Depth Estimation](https://arxiv.org/abs/2505.13061) · [GitHub](https://github.com/YaoChengTang/3D-Visual-Illusion-Depth-Estimation)<br>
  遇到视觉错觉时，分区域判断单目深度和双目视差哪种更可信。
- [SSR: Enhancing Depth Perception in Vision-Language Models via Rationale-Guided Spatial Reasoning](https://arxiv.org/abs/2505.12448) · [GitHub](https://github.com/yliu-cs/SSR) · [Project](https://yliu-cs.github.io/SSR)<br>
  用带中间推理步骤的空间问答训练模型，检验深度感知能力。
- [Towards Visuospatial Cognition via Hierarchical Fusion of Visual Experts](https://arxiv.org/abs/2505.12363)<br>
  分层融合视觉专家提取的场景线索，辅助模型判断空间关系。
- [Visuospatial Cognitive Assistant](https://arxiv.org/abs/2505.12312)<br>
  从室内扫描构造视觉空间问答，训练模型估计距离与场景尺度。
- [Spatial-LLaVA: Enhancing Large Language Models with Spatial Referring Expressions for Visual Understanding](https://arxiv.org/abs/2505.12194)<br>
  用带参照物和方位词的对话训练模型判断空间陈述是否成立。
- [Are Multimodal Large Language Models Ready for Omnidirectional Spatial Reasoning?](https://arxiv.org/abs/2505.11907) · [Data](https://huggingface.co/datasets/UUUserna/OSR-Bench)<br>
  从全景图构建认知地图，推断物体数量、相对距离和方向。
- [A Light and Smart Wearable Platform with Multimodal Foundation Model for Enhanced Spatial Reasoning in People with Blindness and Low Vision](https://arxiv.org/abs/2505.10875) · [GitHub](https://github.com/dktpt44/ChatMap) · [Project](https://dktpt44.github.io/LV-GPT)<br>
  为视障用户描述环境，用物体间的位置关系回答出行问题。
- [MIRAGE: A Multi-modal Benchmark for Spatial Perception, Reasoning, and Intelligence](https://arxiv.org/abs/2505.10604)<br>
  对照直接计数与按空间关系筛选后计数的差别。
- [SITE: towards Spatial Intelligence Thorough Evaluation](https://arxiv.org/abs/2505.05456) · [GitHub](https://github.com/wenqi-wang20/SITE-Bench) · [Data](https://huggingface.co/datasets/franky-veteran/SITE-Bench) · [Project](https://wenqi-wang20.github.io/SITE-Bench.github.io/)<br>
  在单图、多图和视频中比较空间可视化与方向判断能力。
- [SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models](https://arxiv.org/abs/2505.04911)<br>
  按视野与图文相关性挑选关键帧，用于室内空间问答。
- [Beyond Recognition: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2505.03821)<br>
  改变人偶朝向和物体位置，从俯视图或平视图推断人偶的视野。
- [SpatialLLM: A Compound 3D-Informed Design towards Spatially-Intelligent Large Multimodal Models](https://arxiv.org/abs/2505.00788) · [Project](https://github.com/3d-spatial-reasoning/spatial-llm)<br>
  先训练物体的三维位置和朝向识别，再通过对话组合多个空间判断。

### 2025-04

- [SpaRE: Enhancing Spatial Reasoning in Vision-Language Models with Synthetic Data](https://arxiv.org/abs/2504.20648)<br>
  从图像描述中提取空间关系，转写成训练问答。
- [SpatialReasoner: Towards Explicit and Generalizable 3D Spatial Reasoning](https://arxiv.org/abs/2504.20024) · [GitHub](https://github.com/johnson111788/SpatialReasoner) · [Project](https://spatial-reasoner.github.io/)<br>
  在感知、几何计算和作答阶段共用三维表示，使推断步骤可核对。
- [Perspective-Aware Reasoning in Vision-Language Models via Mental Imagery Simulation](https://arxiv.org/abs/2504.17207)<br>
  模拟换位后所见的场景，按指定观察者的视角推断物体关系。
- [Vision language models are unreliable at trivial spatial cognition](https://arxiv.org/abs/2504.16061)<br>
  改写逻辑等价的问题，检查桌面物体的左右关系判断是否稳定。
- [CAPTURe: Evaluating Spatial Reasoning in Vision Language Models via Occluded Object Counting](https://arxiv.org/abs/2504.15485) · [GitHub](https://github.com/atinpothiraj/CAPTURe)<br>
  根据可见部分的排列规律，推断被遮挡物体的数量。
- [Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs](https://arxiv.org/abs/2504.15280) · [GitHub](https://github.com/Chenyu-Wang567/All-Angles-Bench) · [Data](https://huggingface.co/datasets/ch-chenyu/All-Angles-Bench) · [Project](https://danielchyeh.github.io/All-Angles-Bench)<br>
  用真实场景中多个角度拍摄的图像，检验跨视图场景推断能力。
- [VisuLogic: A Benchmark for Evaluating Visual Reasoning in Multi-modal Large Language Models](https://arxiv.org/abs/2504.15279) · [GitHub](https://github.com/VisuLogic-Benchmark/VisuLogic-Eval) · [Project](https://visulogic-benchmark.github.io/VisuLogic)<br>
  空间关系子集要求只依据图形排列推断规律，减少文字线索的影响。
- [Scaling and Beyond: Advancing Spatial Reasoning in MLLMs Requires New Recipes](https://arxiv.org/abs/2504.15037)<br>
  对照不同规模模型的空间推理表现，分析扩大模型规模的局限。
- [Embodied-R: Collaborative Framework for Activating Embodied Spatial Reasoning in Foundation Models via Reinforcement Learning](https://arxiv.org/abs/2504.12680)<br>
  结合视频中的连续观测与语言推断，判断具身场景的空间关系。
- [Intelligence of Things: A Spatial Context-Aware Control System for Smart Devices](https://arxiv.org/abs/2504.13942)<br>
  依据设备与窗户等参照物的相对位置，找出自然语言指令指定的设备。
- [GeoNav: Empowering MLLMs with dual-scale geospatial reasoning for language-goal aerial navigation](https://arxiv.org/abs/2504.09587)<br>
  结合城市地标与局部航拍视图，从大范围搜索逐步缩小目标位置。
- [Endowing Embodied Agents with Spatial Reasoning Capabilities for Vision-and-Language Navigation](https://arxiv.org/abs/2504.08806)<br>
  结合四向图像、坐标图与拓扑图，在相对朝向和绝对方向间转换。
- [How to Enable LLM with 3D Capacity? A Survey of Spatial Reasoning in LLM](https://arxiv.org/abs/2504.05786)<br>
  对照单图、多视图与点云输入，梳理多模态模型的三维空间推理。
- [The Point, the Vision and the Text: Does Point Cloud Boost Spatial Reasoning of Large Language Models? A Bias-Controlled Study](https://arxiv.org/abs/2504.04540) · [GitHub](https://github.com/EmbodiedCity/ScanReQA.code)<br>
  比较点云、图像与纯文本输入下的两物体空间关系判断。
- [NuScenes-SpatialQA: A Spatial Understanding and Reasoning Benchmark for Vision-Language Models in Autonomous Driving](https://arxiv.org/abs/2504.03164)<br>
  用驾驶场景的三维真值分别检查定性关系判断与定量空间估计。
- [SpaceR: Reinforcing MLLMs in Video Spatial Reasoning](https://arxiv.org/abs/2504.01805) · [GitHub](https://github.com/OuyangKun10/SpaceR)<br>
  用可核验的视频问题训练模型跨帧推断位置、距离和方向。
- [Compositional-ARC: Assessing Systematic Generalization in Abstract Spatial Reasoning](https://arxiv.org/abs/2504.01445)<br>
  从示例学会平移与旋转，在图像输入下推断未见过的变换组合。
- [Improved Visual-Spatial Reasoning via R1-Zero-Like Training](https://arxiv.org/abs/2504.00883)<br>
  从视频空间问答直接学习推理，比较不同强化学习设置。
- [MPDrive: Improving Spatial Understanding with Marker-Based Prompt Learning for Autonomous Driving](https://arxiv.org/abs/2504.00379)<br>
  用图像标记代替坐标描述，判断驾驶场景中目标的相对位置。

### 2025-03

- [STI-Bench: Are MLLMs Ready for Precise Spatial-Temporal World Understanding?](https://arxiv.org/abs/2503.23765) · [GitHub](https://github.com/MINT-SJTU/STI-Bench) · [Data](https://huggingface.co/datasets/MINT-SJTU/STI-Bench)<br>
  定量估计和预测视频中物体的姿态、位移和运动状态。
- [Empowering Large Language Models with 3D Situation Awareness](https://arxiv.org/abs/2503.23024)<br>
  从三维场景和情境描述预测观察者位置与朝向，再判断左右关系。
- [From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D](https://arxiv.org/abs/2503.22976) · [GitHub](https://github.com/LogosIntelligenceLab/SPAR) · [Project](https://logosintelligencelab.github.io/SPAR/)<br>
  从单图方位判断过渡到跨视角推理，用配套题集测试迁移。
- [Math Blind: Failures in Diagram Understanding Undermine Reasoning in MLLMs](https://arxiv.org/abs/2503.20745)<br>
  用基本图元与关系图检查几何读图错误如何传导到后续解题。
- [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)<br>
  结合多视角对应关系推断物体的三维框、抓取位置与运动轨迹。
- [LEGO-Puzzles: How Good Are MLLMs at Multi-Step Spatial Reasoning?](https://arxiv.org/abs/2503.19990)<br>
  从积木部件的相对位置出发，推断多步拼装顺序及中间结构。
- [Mind the Gap: Benchmarking Spatial Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19707) · [GitHub](https://github.com/stogiannidis/srbench) · [Data](https://huggingface.co/datasets/stogiannidis/srbench)<br>
  分别测量物体关系、方向导航、心理旋转与空间可视化能力。
- [ST-VLM: Kinematic Instruction Tuning for Spatio-Temporal Reasoning in Vision-Language Models](https://arxiv.org/abs/2503.19355)<br>
  从四维重建生成带真实尺度的指令数据，学习估算运动距离和速度。
- [MetaSpatial: Reinforcing 3D Spatial Reasoning in VLMs for the Metaverse](https://arxiv.org/abs/2503.18470) · [GitHub](https://github.com/PzySeere/MetaSpatial)<br>
  结合渲染视图与物理约束反复调整三维物体布局。
- [Beyond Semantics: Rediscovering Spatial Awareness in Vision-Language Models](https://arxiv.org/abs/2503.17349)<br>
  改变视觉标记的排列，追踪位置信息在模型内部如何传递。
- [A Vision Centric Remote Sensing Benchmark](https://arxiv.org/abs/2503.15816)<br>
  对照语义相近的遥感图像，判断方向、几何关系、大小与远近。
- [Can Large Vision Language Models Read Maps Like a Human?](https://arxiv.org/abs/2503.14607) · [GitHub](https://github.com/taco-group/MapBench)<br>
  直接读取像素地图中的道路和标记，规划通往目标地点的户外路径。
- [CoSpace: Benchmarking Continuous Space Perception Ability for Vision-Language Models](https://arxiv.org/abs/2503.14161)<br>
  根据原地转向拍摄的多张图像拼合连续空间，检验回答一致性。
- [3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o](https://arxiv.org/abs/2503.13185)<br>
  在图像中添加三维坐标轴，辅助跨维度定位和几何推断。
- [MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs](https://arxiv.org/abs/2503.13111)<br>
  用室内三维扫描构建空间问答，比较真实深度和多视图各自的作用。
- [Logic-RAG: Augmenting Large Multimodal Models with Visual-Spatial Knowledge for Road Scene Understanding](https://arxiv.org/abs/2503.12663) · [GitHub](https://github.com/Imran2205/LogicRAG)<br>
  把驾驶视频中的物体关系写成一阶逻辑事实，检索并推导所问的位置关系。
- [VISO-Grasp: Vision-Language Informed Spatial Object-centric 6-DoF Active View Planning and Grasping in Clutter and Invisibility](https://arxiv.org/abs/2503.12609) · [GitHub](https://github.com/YitianShi/vMF-Contact)<br>
  根据物体间的遮挡关系选择新视角，更新场景后推算抓取姿态。
- [ST-Think: How Multimodal Large Language Models Reason About 4D Worlds from Ego-Centric Videos](https://arxiv.org/abs/2503.12542) · [GitHub](https://github.com/WPR001/Ego-ST)<br>
  从第一视角视频出题，跟踪观察者移动前后物体的时空关系。
- [Open3D-VQA: A Benchmark for Comprehensive Spatial Reasoning with Multimodal Large Language Model in Open Space](https://arxiv.org/abs/2503.11094) · [GitHub](https://github.com/EmbodiedCity/Open3D-VQA.code)<br>
  依据航拍视角下的场景线索，推断地面物体之间的三维空间关系。
- [EmbodiedVSR: Dynamic Scene Graph-Guided Chain-of-Thought Reasoning for Visual Spatial Tasks](https://arxiv.org/abs/2503.11089)<br>
  沿视频更新动态场景图，用物体关系串联长时具身推断。
- [PhysVLM: Enabling Visual Language Models to Understand Robotic Physical Reachability](https://arxiv.org/abs/2503.08481)<br>
  结合场景与机器人自身的活动范围，判断目标位置能否触及。
- [AutoSpatial: Visual-Language Reasoning for Social Robot Navigation through Efficient Spatial Reasoning Learning](https://arxiv.org/abs/2503.07557)<br>
  在人群中判断行人与机器人的相对位置，预测运动并解释避让选择。
- [Decoupling the components of geometric understanding in Vision Language Models](https://arxiv.org/abs/2503.03840)<br>
  对照人类和模型对基础几何概念的理解，检验心像旋转带来的影响。
- [Why Is Spatial Reasoning Hard for VLMs? An Attention Mechanism Perspective on Focus Areas](https://arxiv.org/abs/2503.01773) · [GitHub](https://github.com/shiqichen17/AdaptVis)<br>
  追踪注意力集中区域，分析两个物体的上下与前后关系为何容易误判。

### 2025-02

- [SoFar: Language-Grounded Orientation Bridges Spatial Reasoning and Object Manipulation](https://arxiv.org/abs/2502.13143)<br>
  以杯柄朝向或插头插入方向描述物体姿态，推断操作所需的旋转。
- [Defining and Evaluating Visual Language Models' Basic Spatial Abilities: A Perspective from Psychometrics](https://arxiv.org/abs/2502.11859) · [GitHub](https://github.com/EmbodiedCity/BasicSpatialAbility.code) · [Data](https://huggingface.co/datasets/EmbodiedCity/BasicSpatialAbility)<br>
  用心理测量题区分空间知觉、关系、定向、旋转与可视化能力。
- [GeoDANO: Geometric VLM with Domain Agnostic Vision Encoder](https://arxiv.org/abs/2502.11360) · [GitHub](https://github.com/ml-postech/GeoDANO)<br>
  从平面几何图中读出图形和关系，检验视觉编码对几何解题的影响。
- [Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models](https://arxiv.org/abs/2502.08636) · [GitHub](https://github.com/XingruiWang/Spatial457)<br>
  逐级增加题目难度，从物体识别过渡到三维位置和朝向的联合判断。
- [Mitigating Hallucinations in Multimodal Spatial Relations through Constraint-Aware Prompting](https://arxiv.org/abs/2502.08317)<br>
  用物体间关系的对称性和传递性检查模型生成的空间描述。
- [Space-Aware Instruction Tuning: Dataset and Benchmark for Guide Dog Robots Assisting the Visually Impaired](https://arxiv.org/abs/2502.07183) · [GitHub](https://github.com/byungokhan/Space-awareVLM)<br>
  根据目标路线与周围物体的相对位置，为导盲机器人生成步行提示。
- [Visual Agentic AI for Spatial Reasoning with a Dynamic API](https://arxiv.org/abs/2502.06787) · [GitHub](https://github.com/damianomarsili/VADAR) · [Project](https://glab-caltech.github.io/vadar)<br>
  动态生成可调用的函数，组合解答三维场景中的空间问题。
- [iVISPAR -- An Interactive Visual-Spatial Reasoning Benchmark for VLMs](https://arxiv.org/abs/2502.03214) · [GitHub](https://github.com/SharkyBamboozle/iVISPAR)<br>
  在交互式空间谜题中对照二维、三维和文字输入，比较规划步数与最短解。
- [Exploring Spatial Language Grounding Through Referring Expressions](https://arxiv.org/abs/2502.04359) · [Version](https://arxiv.org/abs/2511.06146)<br>
  用含否定和多重空间关系的指代表达，区分方向、邻近与拓扑推断。

### 2025-01

- [RLS3: RL-Based Synthetic Sample Selection to Enhance Spatial Reasoning in Vision-Language Models for Indoor Autonomous Perception](https://arxiv.org/abs/2501.18880)<br>
  按训练反馈挑选合成样本，比较不同样本对空间关系判断的帮助。
- [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://arxiv.org/abs/2501.16411) · [Data](https://huggingface.co/datasets/USC-GVL/PhysBench)<br>
  以图像和视频测试物体间的物理关系与场景结构，并结合工具作答。
- [SpatialCoT: Advancing Spatial Reasoning through Coordinate Alignment and Chain-of-Thought for Embodied Task Planning](https://arxiv.org/abs/2501.10074) · [Project](https://spatialcot.github.io/)<br>
  双向对齐坐标与图文描述，分步定位空间指令涉及的物体。
- [Imagine while Reasoning in Space: Multimodal Visualization-of-Thought](https://arxiv.org/abs/2501.07542)<br>
  在语言推理步骤之间生成中间图像，追踪多步空间变化。
- [GPT4Scene: Understand 3D Scenes from Videos with Vision-Language Models](https://arxiv.org/abs/2501.01428)<br>
  用一致编号关联视频局部物体与俯视图，推断它们在房间中的关系。

## 2024

### 2024-12

- [Embodied VideoAgent: Persistent Memory from Egocentric Videos and Embodied Sensors Enables Dynamic Scene Understanding](https://arxiv.org/abs/2501.00358)<br>
  结合第一人称视频、深度和位姿，推断交互后物体落在哪个容器中。
- [MapEval: A Map-Based Evaluation of Geo-Spatial Reasoning in Foundation Models](https://arxiv.org/abs/2501.00316) · [Project](https://mapeval.github.io)<br>
  以地图图像、文字或接口为线索，比较距离、方向、地点和路线推断。
- [GePBench: Evaluating Fundamental Geometric Perception for Multimodal Large Language Models](https://arxiv.org/abs/2412.21036) · [GitHub](https://github.com/Changhao-Xiang/GePBench)<br>
  分解基础几何感知任务，检验模型对图形及其相互关系的辨认。
- [CAD-GPT: Synthesising CAD Construction Sequence with Spatial Reasoning-Enhanced Multimodal LLMs](https://arxiv.org/abs/2412.19663)<br>
  从单图推断草图平面的位置、朝向和拉伸方向，生成建模指令。
- [Expand VSR Benchmark for VLLM to Expertize in Spatial Rules](https://arxiv.org/abs/2412.18224) · [Project](https://github.com/peijin360/vsre)<br>
  扩充图像中的空间规则样例，检验位置关系在不同场景中的迁移。
- [Do Multimodal Language Models Really Understand Direction? A Benchmark for Compass Direction Reasoning](https://arxiv.org/abs/2412.16599)<br>
  用三类图像分别测试画面上下左右和地理东南西北的方向判断。
- [Thinking in Space: How Multimodal Large Language Models See, Remember, and Recall Spaces](https://arxiv.org/abs/2412.14171) · [GitHub](https://github.com/vision-x-nyu/thinking-in-space) · [Data](https://huggingface.co/datasets/nyu-visionx/VSI-Bench) · [Project](https://vision-x-nyu.github.io/thinking-in-space.github.io)<br>
  根据室内漫游视频推断物体距离、房间大小、路线与出现顺序。
- [SPHERE: Unveiling Spatial Blind Spots in Vision-Language Models Through Hierarchical Evaluation](https://arxiv.org/abs/2412.12693) · [GitHub](https://github.com/zwenyu/SPHERE-VLM) · [Data](https://huggingface.co/datasets/wei2912/SPHERE-VLM) · [Project](https://sphere-vlm.github.io/)<br>
  从简单方向关系递进到涉及邻近、视角和物理约束的组合判断。
- [Emma-X: An Embodied Multimodal Action Model with Grounded Chain of Thought and Look-ahead Spatial Reasoning](https://arxiv.org/abs/2412.11974) · [GitHub](https://github.com/declare-lab/Emma-X) · [Hugging Face](https://huggingface.co/declare-lab/Emma-X)<br>
  在机器人行动前推断下一步的空间位置，串联定位和子任务规划。
- [3DSRBench: A Comprehensive 3D Spatial Reasoning Benchmark](https://arxiv.org/abs/2412.07825) · [Data](https://huggingface.co/datasets/ccvl/3DSRBench) · [Project](https://3dsrbench.github.io/)<br>
  对比常规和罕见视角下的高度、朝向、位置与多物体关系判断。
- [SAT: Dynamic Spatial Aptitude Training for Multimodal Language Models](https://arxiv.org/abs/2412.07755) · [GitHub](https://github.com/arijitray1993/SAT) · [Data](https://huggingface.co/datasets/array/SAT) · [Project](https://arijitray.com/SAT/)<br>
  在模拟场景中对照物体静态关系与观察者移动后的空间变化。
- [LLaVA-SpaceSGG: Visual Instruct Tuning for Open-vocabulary Scene Graph Generation with Enhanced Spatial Relations](https://arxiv.org/abs/2412.06322) · [GitHub](https://github.com/Endlinc/LLaVA-SpaceSGG)<br>
  结合物体位置和深度训练视觉问答，从图像提取空间关系图。
- [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://arxiv.org/abs/2412.04455) · [Project](https://zhoues.github.io/Code-as-Monitor)<br>
  把机器人动作条件写成时空约束，用视觉观测判断是否已经或即将违反。
- [LayoutVLM: Differentiable Optimization of 3D Layout via Vision-Language Models](https://arxiv.org/abs/2412.02193)<br>
  结合房间与家具视图确定摆放位置和朝向，检查碰撞与越界。
- [LSceneLLM: Enhancing Large 3D Scene Understanding Using Adaptive Visual Preferences](https://arxiv.org/abs/2412.01292)<br>
  放大与指令相关的场景区域，结合多个房间的布局回答问题和规划行动。

### 2024-11

- [GEOBench-VLM: Benchmarking Vision-Language Models for Geospatial Tasks](https://arxiv.org/abs/2411.19325) · [GitHub](https://github.com/The-AI-Alliance/GEO-Bench-VLM)<br>
  遥感空间子集要求辨别成对地物的位置关系，并按复合描述选择目标。
- [RoboSpatial: Teaching Spatial Understanding to 2D and 3D Vision-Language Models for Robotics](https://arxiv.org/abs/2411.16537) · [GitHub](https://github.com/NVlabs/RoboSpatial) · [Data](https://huggingface.co/datasets/chanhee-luke/RoboSpatial-Home) · [Project](https://chanh.ee/RoboSpatial/)<br>
  分别以自身、世界与物体为参照判断位置关系，推断可放置物体的区域。
- [TopV-Nav: Unlocking the Top-View Spatial Reasoning Potential of MLLM for Zero-shot Object Navigation](https://arxiv.org/abs/2411.16425)<br>
  在可缩放的俯视地图上联合判断物体位置与下一步探索方向。
- [Is 'Right' Right? Enhancing Object Orientation Understanding in Multimodal Large Language Models through Egocentric Instruction Tuning](https://arxiv.org/abs/2411.16761) · [GitHub](https://github.com/jhCOR/EgoOrientBench)<br>
  统一按用户视角标注方向，纠正物体自身朝向与观察者左右的混淆。
- [ROOT: VLM based System for Indoor Scene Understanding and Beyond](https://arxiv.org/abs/2411.15714) · [GitHub](https://github.com/harrytea/ROOT)<br>
  从室内图像生成分层空间关系图，并估计各物体之间的距离。
- [SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models](https://arxiv.org/abs/2411.13112) · [GitHub](https://github.com/XiandaGuo/Drive-MLLM)<br>
  根据车载画面估算朝向、深度与成对距离，判断横向顺序和前后关系。
- [An Empirical Analysis on Spatial Reasoning Capabilities of Large Multimodal Models](https://arxiv.org/abs/2411.06048) · [Project](https://github.com/FatemehShiri/Spatial-MM)<br>
  切换人物和相机视角，检验框选物体与场景图对多步推断的影响。

### 2024-10

- [Do Vision-Language Models Represent Space and How? Evaluating Spatial Frame of Reference Under Ambiguities](https://arxiv.org/abs/2410.17385)<br>
  将有参照系歧义的空间题翻成多种语言，检查方位判断是否随语境变化。
- [Sparkle: Mastering Basic Spatial Capabilities in Vision Language Models Elicits Generalization to Spatial Reasoning](https://arxiv.org/abs/2410.16162) · [GitHub](https://github.com/YihongT/Sparkle)<br>
  用合成任务逐项训练基础空间能力，测试其向复杂推断的迁移。
- [Task-oriented Robotic Manipulation with Vision Language Models](https://arxiv.org/abs/2410.15863)<br>
  把画面中的物体关系表示成树，再按任务要求推断重新摆放后的布局。
- [Structured Spatial Reasoning with Open Vocabulary Object Detectors](https://arxiv.org/abs/2410.07394)<br>
  在实拍与合成场景中对照视觉语言模型和几何方法对空间关系的判断。
- [Does Spatial Cognition Emerge in Frontier Models?](https://arxiv.org/abs/2410.06468) · [GitHub](https://github.com/apple-aiml-research/ml-space-benchmark)<br>
  将同一空间任务写成文字和图像两版，比较不同输入下的推断。
- [SPARTUN3D: Situated Spatial Understanding of 3D World in Large Language Models](https://arxiv.org/abs/2410.03878)<br>
  将观察者的情境描述与三维视觉特征对齐，推断自身视角下的关系。

### 2024-09

- [Can Vision Language Models Learn from Visual Demonstrations of Ambiguous Spatial Reasoning?](https://arxiv.org/abs/2409.17080) · [Project](https://github.com/groundlight/vlm-visual-demonstrations)<br>
  通过视觉示例给出有歧义的空间操作，检验模型能否学会新规则。
- [Failures in Perspective-taking of Multimodal AI Systems](https://arxiv.org/abs/2409.13929)<br>
  借用发展心理学的换位实验，检查模型能否推断另一观察者所见。
- [Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision-Language Models](https://arxiv.org/abs/2409.09788) · [GitHub](https://github.com/andrewliao11/Q-Spatial-Bench-code) · [Data](https://huggingface.co/datasets/andrewliao11/Q-Spatial-Bench)<br>
  以图中已知物体为参照，分步估计其他物体的大小和距离。
- [Diagram Formalization Enhanced Multi-Modal Geometry Problem Solver](https://arxiv.org/abs/2409.04214)<br>
  将几何图中的关系形式化，结合视觉特征与自然语言解答开放式几何题。
- [Multi-modal Situated Reasoning in 3D Scenes](https://arxiv.org/abs/2409.02389)<br>
  结合文字、图像和点云确定自身处境，再推断下一步导航动作。
- [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652) · [GitHub](https://github.com/huangwl18/ReKep) · [Project](https://rekep-robot.github.io)<br>
  从图像与指令生成三维关键点间的几何约束，用于规划多步操作。
- [Seeing Through Their Eyes: Evaluating Visual Perspective Taking in Vision Language Models](https://arxiv.org/abs/2409.12969)<br>
  利用积木和圆点场景，判断另一名观察者能看到什么及其所见方位。

### 2024-08

- [MAPWise: Evaluating Vision-Language Models for Advanced Map Queries](https://arxiv.org/abs/2409.00255) · [Project](https://github.com/map-wise/mapwise-dataset) · [Project](https://map-wise.github.io/)<br>
  从复杂地图细节中识别地理对象，组合相对位置条件回答多步问题。
- [Space3D-Bench: Spatial 3D Question Answering Benchmark](https://arxiv.org/abs/2408.16662)<br>
  结合室内彩色图、深度和点云，回答涵盖多类物体关系的空间问题。
- [Understanding Depth and Height Perception in Large Visual-Language Models](https://arxiv.org/abs/2408.11748)<br>
  在二维和三维情境中分别判断物体的深度与高度。
- [LLaVA-VSD: Large Language-and-Vision Assistant for Visual Spatial Description](https://arxiv.org/abs/2408.04957)<br>
  给图中物体间的空间关系分类，再用自然语言描述这些关系。
- [REVISION: Rendering Tools Enable Spatial Fidelity in Vision-Language Models](https://arxiv.org/abs/2408.02231)<br>
  用渲染工具构造可控的物体布局，训练并检验图中空间关系判断。
- [Coarse Correspondences Boost Spatial-Temporal Reasoning in Multimodal Language Model](https://arxiv.org/abs/2408.00754) · [Project](https://coarse-correspondence.github.io/)<br>
  在不同画面中标出粗略对应区域，帮助模型追踪跨帧空间变化。

### 2024-07

- [VisMin: Visual Minimal-Change Understanding](https://arxiv.org/abs/2407.16772)<br>
  仅对调两个物体的位置，检验模型能否匹配正确的方位描述。
- [I Know About "Up"! Enhancing Spatial Reasoning in Visual Language Models Through 3D Reconstruction](https://arxiv.org/abs/2407.14133) · [GitHub](https://github.com/zhouhao028/Iknow_up)<br>
  结合三维重建和视觉提示，纠正模型对上下左右等基本方向的误判。
- [Multimodal Self-Instruct: Synthetic Abstract Image and Visual Reasoning Instruction Using Language Model](https://arxiv.org/abs/2407.07053) · [GitHub](https://github.com/zwq2018/Multi-modal-Self-instruct) · [Data](https://huggingface.co/datasets/zwq2018/Multi-modal-Self-instruct)<br>
  用模拟道路图生成路线规划题，单独测试多模态模型的读图导航能力。
- [VSP: Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs](https://arxiv.org/abs/2407.01863) · [GitHub](https://github.com/UCSB-NLP-Chang/Visual-Spatial-Planning)<br>
  将视觉路径规划拆成感知与推断子任务，定位各环节的错误。
- [ScanReason: Empowering 3D Visual Grounding with Reasoning Capabilities](https://arxiv.org/abs/2407.01525) · [GitHub](https://github.com/ZCMax/ScanReason) · [Project](https://zcmax.github.io/projects/ScanReason)<br>
  空间子集要求先定位参照物，再结合三维布局推断指令所指的目标。

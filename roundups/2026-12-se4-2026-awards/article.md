---
title: 2026 软工四大顶会 Distinguished Paper 全名单：75 篇获奖，一边用大模型一边在质疑它
title_en: "SE Big Four 2026 Distinguished Paper Awards"
kind: roundup
cover_title: 2026 软工四大顶会 Distinguished Paper Award
author: 供应链安全前沿
venue: ICSE / FSE / ISSTA / ASE 2026
collection: 顶会论文清单
highlights:
- 四会合计75篇获奖
- 大模型成了默认底座
- 一批论文在重测评测
digest: ICSE、FSE、ISSTA、ASE 2026 研究轨共评出 75 篇 Distinguished Paper，按会议列出，每篇一句话说清做了什么。四会合看：大模型成了默认底座，同时有一批论文在质疑 AI 写代码和评测本身。
---

## LIST INFO|本期说明

【范围】2026 年软件工程四大顶会研究轨的 ACM SIGSOFT Distinguished Paper Award 全部获奖论文，按会议召开时间排列：ICSE、FSE、ISSTA、ASE
【来源】获奖名单以各会官网的获奖页面或研究轨页面上逐篇的获奖标注为准；题头截图、作者与单位取自论文终稿
【口径】每篇一句话依据论文摘要与正文写成，数字均为论文原文给出的结果；方括号里是所属方向

四个会的 Distinguished Paper 此前已分别整理过逐篇的详细解读，这一期把它们合在一起，只保留一句话，方便一次看完、横向比较。

@table
会议 | 时间地点 | 获奖 | 一句话
ICSE | 4 月，里约热内卢 | 22 篇 | 12 篇一作来自中国内地
FSE | 7 月，蒙特利尔 | 10 篇 | 7 篇围绕大模型
ISSTA | 10 月，奥克兰 | 19 篇 | 4 篇在重测前人的结论
ASE | 10 月，慕尼黑 | 24 篇 | Agent 既是工具也被保护

## OVERVIEW|四会合看

#### 大模型成了默认底座

FSE 10 篇里 7 篇以大模型为工具或对象，ASE 和 ICSE 也有大半和它有关：修 issue 的 Agent（ADI 在 SWE-bench Verified 上 63.8%，Lingxi 74.6%）、找引入缺陷的提交、拆微服务、合成训练数据。这和同年安全四大顶会形成反差：那边 56 篇获奖论文里，和大模型直接相关的屈指可数。例外是 ISSTA，19 篇里专门改进大模型或 Agent 本身的只有 3 篇，6 篇在啃 GPU 内核编译、硬件描述语言编译器、MPI 这些传统工具够不着的系统。

#### 一边用，一边在质疑

ASE 有 4 篇在质疑 AI 写代码：标了"AI 生成"的代码评审者看得更久却没更仔细，效率研究用了 187 种互不兼容的指标，AI 生成代码的检测方法没有一种能泛化，需求一有歧义越强的模型掉得越多；FSE 的 vibe coding 那篇也在其列。==ISSTA 则有 4 篇直接重测前人的结论==，安卓恶意软件检测、大模型找等价变异体，换个数据就大幅缩水。ICSE 的 Python SAST 实测是同一个结论：合成基准上的分数，到真实漏洞上要打大折扣。

#### 开始算账

FSE 有 4 篇在帮大模型省钱（压缩、提前预测失败、调试每单 1.28 美元、模型融合），ICSE 有 4 篇在算成本和评测的账（格式化吃掉 24.5% 的 token、服务资源省一半、比赛胜率、提交信息评估每条 8 美分）。==评价标准正在从"能不能做"转向"做得起吗"==。

#### Agent 既是工具，也成了被保护的对象

ASE 的 COMA 攻击 Agent 的提示词压缩器，RefineAct 在运行时校验 Agent 的每个动作；SmartPoC 和 CtxFuzz 则用 Agent 去验证漏洞报告，因为自动化工具产出报告的速度已经远超人能核实的速度。

#### 国内团队

按第一作者单位，ICSE 22 篇里中国内地 12 篇，ASE 24 篇里 6 篇（另有香港 2 篇），FSE 10 篇里 4 篇；ISSTA 按参与计，内地机构参与 10 篇，字节跳动和华为的工业合作也在其中。

## ICSE|ICSE 2026（22 篇）

2026 年 4 月 12 日至 18 日，巴西里约热内卢。1469 篇投稿，研究轨录用 321 篇。其中 6 篇只拿到 ACM 数字图书馆版本或与终稿不同的预印本，配图为按论文信息排版的示意。

![An Empirical Study on Static Application 论文信息](assets/headers/icse-card-an-empirical-study-on-static-application.png)

### An Empirical Study on Static Application Security Testing (SAST) Tools for Python
Nankai University, University of Liverpool
【安全】8 款 Python SAST 工具在真实 CVE 上，单个最多检出 40%，8 个合起来也只覆盖 66.7%。

![WhisperCatcher 论文题头](assets/headers/icse-whispercatcher.png)

### WhisperCatcher: Demystifying Unauthorized and Encrypted Private Data Transmission in Android Applications
Xi'an Jiaotong University, University of Glasgow, Sun Yat-sen University
【安全】14879 个安卓应用里，4966 个在用户同意隐私政策前就上传隐私数据，其中 27.48% 的流量还先在应用层加了密。

![Towards Understanding and Characterizing 论文题头](assets/headers/icse-icv-vulns.png)

### Towards Understanding and Characterizing Vulnerabilities in Intelligent Connected Vehicles through Real-World Exploits
Tianjin University, China Automotive Technology and Research Center, Singapore Management University, Nankai University
【安全】用 8 场汽车漏洞挖掘赛的 649 个可利用漏洞检验已有分类，补上 1 个漏洞位置和 13 种漏洞类型。

![Well Begun is Half Done 论文题头](assets/headers/icse-well-begun-avr.png)

### Well Begun is Half Done: Location-Aware and Trace-Guided Iterative Automated Vulnerability Repair
Yangzhou University, Nanjing University of Posts and Telecommunications
【安全】先告诉大模型补丁该打在哪，再按是否引入新漏洞和污点覆盖筛选候选，正确修复的漏洞比现有方法多 8 到 13 个。

![The Hidden Cost of Readability 论文题头](assets/headers/icse-hidden-cost-readability.png)

### The Hidden Cost of Readability: How Code Formatting Silently Consumes Your LLM Budget
Monash University, Singapore Management University
【大模型】去掉缩进和换行，代码补全效果基本不变，输入 token 平均省下 24.5%。

![PreServe 论文题头](assets/headers/icse-preserve.png)

### PreServe: Intelligent Management for LMaaS Systems via Hierarchical Prediction
The Chinese University of Hong Kong
【大模型】分层预测大模型服务的整体负载和单个请求的资源占用，尾延迟降低超过 41.3%，资源消耗平均减少 49.38%。

![ProxyWar 论文题头](assets/headers/icse-proxywar.png)

### ProxyWar: Dynamic Assessment of LLM Code Generation in Game Arenas
The University of Adelaide
【大模型】让大模型写游戏 Agent 再打循环赛，pass@k 相近的两个模型，比赛胜率差了近三倍。

![Evaluating Generated Commit Messages wit 论文题头](assets/headers/icse-commit-msg-eval.png)

### Evaluating Generated Commit Messages with Large Language Models
Beijing Institute of Technology, Peking University, ByteDance, University College Cork
【大模型】用大模型评估提交信息，"为什么改"维度和人工评分的相关系数达 0.78，传统指标最高只有 0.20。

![Synthetic Repo-level Bug Dataset for Tra 论文信息](assets/headers/icse-card-synthetic-repo-level-bug-dataset-for-tra.png)

### Synthetic Repo-level Bug Dataset for Training Automated Program Repair Models
FPT Software AI Center, University of Texas at Dallas, Nanyang Technological University
【数据】用大模型批量合成可用测试验证的仓库级 bug 数据集 SWE-Synth，训练效果和人工整理的数据相当。

![Think Like Human Developers 论文题头](assets/headers/icse-think-like-human.png)

### Think Like Human Developers: Harnessing Community Knowledge for Structured Code Reasoning
Singapore Management University, University of Sydney
【数据】从开发者社区的问答里挖推理链，1.2 万条样本微调出的 CodeThinker 在 LiveCodeBench 中等题上比基座高 42.86%。

![SEAlign 论文题头](assets/headers/icse-sealign.png)

### SEAlign: Alignment Training for Software Engineering Agent
Peking University
【数据】用蒙特卡洛树搜索和关键动作的偏好优化做软件工程 Agent 的对齐训练，14B 模型在 SWE-Bench Verified 上达到 21.8%。

![What Makes Code Generation Ethically Sou 论文题头](assets/headers/icse-ethically-sourced.png)

### What Makes Code Generation Ethically Sourced?
Concordia University
【数据】提出"来源合乎伦理的代码生成"的 11 个维度；受访的 32 位从业者里，6 位提过 issue 要求把自己的代码移出 The Stack。

![HoarePrompt 论文题头](assets/headers/icse-hoareprompt.png)

### HoarePrompt: Structural Reasoning About Program Correctness in Natural Language
Peking University, University College London
【AI 辅助】把最强后条件演算搬到自然语言上，让大模型逐步推理程序状态，判断正确性的 MCC 比零样本思维链高 61%。

![Automating Just-In-Time Python Type Anno 论文题头](assets/headers/icse-jit-type-annotation.png)

### Automating Just-In-Time Python Type Annotation Updating
Zhejiang University
【AI 辅助】改代码时自动同步更新 Python 类型注解，提交给开源项目的 25 个更新中 20 个已被开发者确认。

![UniCoR 论文题头](assets/headers/icse-unicor.png)

### UniCoR: Modality Collaboration for Robust Cross-Language Hybrid Code Retrieval
Central South University, Harbin Institute of Technology, Zhejiang University, Hangzhou Dianzi University, Singapore Management University
【AI 辅助】针对"自然语言加代码"的混合查询做跨语言代码检索，MRR 和 MAP 比最好的基线平均高 8.64% 和 11.54%。

![A Comprehensive Study of Deep Learning M 论文题头](assets/headers/icse-dl-model-fixing.png)

### A Comprehensive Study of Deep Learning Model Fixing Approaches
Tianjin University, Kyushu University
【AI 辅助】统一评估 16 种深度学习模型修复方法，63 个场景里只有 11 个能在不掉准确率的前提下修复超过 5% 的故障。

![Can SAT Solvers Keep Up With the Linux K 论文题头](assets/headers/icse-sat-linux.png)

### Can SAT Solvers Keep Up With the Linux Kernel's Feature Model?
University of Magdeburg, TU Braunschweig
【形式化】就算每年都换上最好的 SAT 求解器，Linux 特征模型的分析仍以每年 10% 的速度变慢，大约七年耗时翻倍。

![Accurate Inference of Termination Condit 论文信息](assets/headers/icse-card-accurate-inference-of-termination-condit.png)

### Accurate Inference of Termination Conditions
Tsinghua University
【形式化】首个推断精确终止条件的方法，266 个程序里为 214 个推出精确条件，比现有最好的工具多 86%。

![Accelerating IC3 Verification by Exploit 论文信息](assets/headers/icse-card-accelerating-ic3-verification-by-exploit.png)

### Accelerating IC3 Verification by Exploiting Unsatisfiable Cores and Satisfying Models
National University of Defense Technology
【形式化】缓存并复用 IC3 里高度相似的求解结果，求解器调用最多减少 90.8%，整体提速 4.35 倍。

![Remediating Superfluous Re-Rendering in  论文信息](assets/headers/icse-card-remediating-superfluous-re-rendering-in.png)

### Remediating Superfluous Re-Rendering in React Applications
Northeastern University, Amazon, CISPA, Boston University
【形式化】归纳 5 种导致多余重渲染的 React 反模式，7758 个仓库里 92.1% 至少有一种，自动重构后渲染时间平均减少 20.54%。

!["Maybe We Need Some More Examples 论文题头](assets/headers/icse-genai-tool-use.png)

### "Maybe We Need Some More Examples:" Individual and Team Drivers of Developer GenAI Tool Use
Carnegie Mellon University, Oregon State University, Northwestern University, Microsoft, University of Victoria
【人】配对访谈 27 个团队的 54 位开发者，提出"生产力压力悖论"：组织期待快速见效，却不投入学习支持。

!["Making Our Life Less Monotonous" or "Ju 论文信息](assets/headers/icse-card-making-our-life-less-monotonous-or-just.png)

### "Making Our Life Less Monotonous" or "Just Tick Things Off": An Exploratory Multi-Method Study of Toil
Eindhoven University of Technology, ING
【人】结合 61 篇灰色文献和 ING 银行 11 位工程师的访谈：消除琐务总体受欢迎，但也担心冲击靠它工作的员工。

## FSE|FSE 2026（10 篇）

2026 年 7 月 5 日至 9 日，加拿大蒙特利尔，7 月 8 日全体会议上颁发。One Size Does Fit All 一篇的配图为按论文信息排版的示意。

![A Grounded Theory of Debugging in Profes 论文题头](assets/headers/fse-grounded-debugging.png)

### A Grounded Theory of Debugging in Professional Software Engineering Practice
University of California San Diego
【人】观察 12 名开发者完成 17 个真实调试任务，调试是不断更新心智模型、再决定下一步看什么的迭代过程。

![Building Software by Rolling the Dice 论文题头](assets/headers/fse-vibe-coding.png)

### Building Software by Rolling the Dice: A Qualitative Study of Vibe Coding
University of California Irvine, MoBagel, CalerieLife, University of Southampton
【人】分析 20 个 vibe coding 视频，重度依赖 AI 的主播近 40% 的提示词在重复请求或直接贴报错。

![Empowering Autonomous Debugging Agents w 论文题头](assets/headers/fse-debugging-agents-dynamic.png)

### Empowering Autonomous Debugging Agents with Efficient Dynamic Analysis
Southern University of Science and Technology, Ant Group
【Agent】给修 bug 的 Agent 换一套按函数交互的调试接口 ADI，基础 Agent 在 SWE-bench Verified 上解决 63.8%，每个任务约 1.28 美元。

![GraphLocator 论文题头](assets/headers/fse-graphlocator.png)

### GraphLocator: Graph-Guided Causal Reasoning for Issue Localization
Peking University, ByteDance
【Agent】用因果 issue 图从症状一路推到原因来定位代码，函数级召回率平均提高 19.49%。

![Pig 论文题头](assets/headers/fse-pig.png)

### Pig: Leveraging Large Language Models for Python Library Migrations
Korea University
【Agent】把 Python 换库迁移拆成 API 级的小单元交给大模型，364 个任务上成功率平均比基线高 53.5%。

![Clotho 论文题头](assets/headers/fse-clotho.png)

### Clotho: Measuring Task-Specific Pre-Generation Test Adequacy for LLM Inputs
KAIST, Chalmers University of Technology
【大模型】在生成任何输出之前，就从隐藏状态预测大模型在这条输入上会不会失败，只需标注 5.4% 的输入。

![Carbon-Taxed Transformers 论文题头](assets/headers/fse-carbon-taxed.png)

### Carbon-Taxed Transformers: A Green Compression Pipeline for Overgrown Language Models
University of Saskatchewan
【大模型】按"碳税"思路压缩代码大模型，推理内存最多减少 49 倍，碳排放最多减少 81%。

![One Size Does Fit All 论文信息](assets/headers/fse-model-fusion.png)

### One Size Does Fit All: Exploring Model Fusion for Software Engineering Tasks
National University of Defense Technology, Information Support Force Engineering University
【大模型】系统研究软工任务的模型融合，跨类别融合时现有方法都会大幅退化，作者的 Scaling-Masks 让漏洞检测准确率提高 63.49%。

![An Empirical Study of Fuzz Harness Degra 论文题头](assets/headers/fse-fuzz-harness-degradation.png)

### An Empirical Study of Fuzz Harness Degradation
Ruhr University Bochum, CISPA, MPI-SP
【安全】分析 OSS-Fuzz 上 9609 个测试桩版本，多数寿命很长，但约 5% 在最后一次更新后半年内覆盖率就掉 5 个百分点以上。

![Understanding Binary Code Similarity for 论文题头](assets/headers/fse-bcsd-vuln.png)

### Understanding Binary Code Similarity for Real-World Vulnerability Detection: A Large-Scale Empirical Study
Institute of Information Engineering CAS, Hangzhou Dianzi University, Shandong University
【安全】在 200 家厂商、6 万个固件上评估二进制相似性找漏洞，构建感知的查询把 MRR 从 0.818 提到 0.981。

## ISSTA|ISSTA 2026（19 篇）

2026 年 10 月 4 日至 9 日，美国奥克兰，与 SPLASH 同地举办。888 篇投稿，录用 210 篇。RPCSpecter 一篇的配图为按论文信息排版的示意。

![The Illusion of Success 论文题头](assets/headers/issta-android-malware-illusion.png)

### The Illusion of Success: Learning-Based Android Malware Detectors (Replicability Study)
The University of British Columbia
【重测】安卓恶意软件检测号称 95% 的召回率，换个数据子集就在 56% 到 94% 之间波动，只看包名的分类器都能追平。

![Re-evaluating Detection of Equivalent Mu 论文题头](assets/headers/issta-equivalent-mutants-llm.png)

### Re-evaluating Detection of Equivalent Mutants Using LLMs: We Should Properly Measure How Far We Are
IIIT Delhi, Sabancı University, Addis Ababa University, UIUC, University of Virginia
【重测】大模型检测等价变异体的漂亮结果来自数据泄露，换新数据集后 UniXCoder 的 F1 从 81.88% 掉到约 47%。

![Do Coverage and Mutation Scores of LLM-G 论文题头](assets/headers/issta-llm-test-coverage-mutation.png)

### Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate With Their Effectiveness? (Replicability Study)
University of Toronto
【重测】重做两项十年前的经典研究：对大模型写的测试，被测代码本身可能有 bug 时，覆盖率和变异分数就不可靠了。

![How Does Killing Surviving Mutants Help  论文题头](assets/headers/issta-killing-surviving-mutants.png)

### How Does Killing Surviving Mutants Help Detect Real Bugs with Assertion Generation? A Controlled Experiment
University of California, Irvine, Microsoft
【重测】Defects4J 的 642 个 bug 中，104 个只需给已有测试加一条断言就能发现，其中 63 个可以靠杀变异体找到。

![Industrial Practice of LLM-based Test Ca 论文题头](assets/headers/issta-llm-test-carving.png)

### Industrial Practice of LLM-based Test Case Carving and Assertion Generation (Experience Paper)
Fudan University, ByteDance
【测试】从真实流量和场景描述自动生成可回放的微服务测试，在字节跳动部署 9 个月，生成 3196 个测试，采纳率 85.4%。

![Uncovering Business Logic Bugs via Seman 论文题头](assets/headers/issta-business-logic-bugs.png)

### Uncovering Business Logic Bugs via Semantics-Driven Unit Test Generation (Experience Paper)
Tianjin University
【测试】从产品需求文档推导业务场景来指导大模型写单元测试，部署到 6 个生产仓库后发现 16 个新 bug。

![Characterizing and Repairing Obsolete An 论文题头](assets/headers/issta-obsolete-android-gui-tests.png)

### Characterizing and Repairing Obsolete Android GUI Tests under UI Evolution
Singapore Management University, Nanyang Technological University, University of Hong Kong
【测试】收集 736 个因应用改版而失效的 GUI 测试，GUIRevive 能修复 86.4%，工业部署中修复成功率 93%。

![Profiling-Guided Bayesian Optimization o 论文题头](assets/headers/issta-probo-jvm.png)

### Profiling-Guided Bayesian Optimization of JVM Configurations
The University of Texas at Austin, George Mason University
【测试】用运行时指标引导贝叶斯优化来调 JVM 参数，一个测试都不少跑，回归测试时间平均省 10.7%。

![Beyond Similarity Scores 论文题头](assets/headers/issta-blade-tpl-binaries.png)

### Beyond Similarity Scores: Evidence-Based Third-Party Library Detection for C/C++ Binaries
Nanyang Technological University, Imperial Global Singapore
【安全】二进制第三方库检测不能只看相似度，BLADE 改成逐一核实证据，F1 比现有方法高 41.83 个百分点。

![RPCSpecter 论文信息](assets/headers/issta-card-rpcspecter-detecting-blockchain-rpc-bugs.png)

### RPCSpecter: Detecting Blockchain RPC Bugs through a Specification-Driven, Constraint-Aware Fuzzing Approach
Sun Yat-sen University
【安全】从规范文档里挖出 RPC 参数的隐含约束来做模糊测试，在以太坊和 Solana 客户端上发现 26 个新 bug，拿到 3000 美元赏金。

![Characterizing Real-World Bugs in Tile P 论文题头](assets/headers/issta-tile-program-bugs.png)

### Characterizing Real-World Bugs in Tile Programs for Automated Bug Detection
University of Texas at Dallas, Peking University, Fudan University
【系统】首次系统研究 Triton 这类 tile 编程框架的 301 个真实 bug，近一半根因和类型、算子有关。

![Towards Understanding the Bugs in Verila 论文题头](assets/headers/issta-verilator-bugs.png)

### Towards Understanding the Bugs in Verilator, a Hardware Description Language Compiler
Nanjing University
【系统】研究开源硬件编译器 Verilator 的 488 个 bug，25.20% 是不报错、直接给出错误仿真结果的错误编译。

![Efficient Predictive Monitoring of Messa 论文题头](assets/headers/issta-mpi-predictive-monitoring.png)

### Efficient Predictive Monitoring of Message Passing Interface Programs
National University of Defense Technology
【系统】只跑一次 MPI 程序，就能推断其他事件交错下是否违反时序性质，38 个任务全部分析完，现有工具最多完成 14 个。

![SemantiX 论文题头](assets/headers/issta-semantix.png)

### SemantiX: A Compatibility Checker between Applications and Compositions of Distributed Systems
Northeastern University
【系统】检查应用需要的一致性语义和所选的分布式系统组合是否兼容，检查一种组合不到 200 毫秒。

![Poirot 论文题头](assets/headers/issta-poirot-ads-rca.png)

### Poirot: Automatic Root Cause Analysis of Safety Violations in ADS Simulation Testing via Hypothetical Reasoning
Fudan University
【自动驾驶】把自动驾驶的感知、预测、规划模块逐个换成理想版本来定位违规根因，425 个违规场景归结到 8 个故障。

![Are We Stuck? Modeling and Detecting Dea 论文题头](assets/headers/issta-multi-av-deadlocks.png)

### Are We Stuck? Modeling and Detecting Deadlocks in Multi-Autonomous Vehicle Systems
Singapore Management University, Zhejiang Sci-Tech University
【自动驾驶】首次系统研究多辆自动驾驶车之间的死锁，约 87% 的死锁里没有任何一辆车违反交通规则。

![Lingxi 论文题头](assets/headers/issta-lingxi.png)

### Lingxi: Repository-Level Issue Resolution Framework Enhanced by Procedural Knowledge Guided Scaling
University of Manitoba, Huawei
【大模型】从历史修复中提炼过程性知识来引导 issue 修复 Agent，SWE-bench Verified 上 Pass@1 达到 74.6%。

![Code-MUE 论文题头](assets/headers/issta-code-mue.png)

### Code-MUE: Measuring Code LLM' Uncertainty through Execution-based Semantic Interaction Graphs
Institute of AI for Industries CAS, Xi'an Jiaotong University, The University of Tokyo, University of Alberta
【大模型】对同一问题多次采样并实际执行代码，按运行行为是否一致来度量代码大模型的不确定性，完全黑盒。

![Evaluating the Impact of Explainable AI  论文题头](assets/headers/issta-xai-trust-code-review.png)

### Evaluating the Impact of Explainable AI on Trust in AI-Assisted Code Review
Technical University of Munich, University of Hohenheim
【大模型】34 名开发者的实验：给完整解释时最信任 AI 的代码评审意见，给适度解释时认同率最高。

## ASE|ASE 2026（24 篇）

2026 年 10 月 12 日至 16 日，德国慕尼黑，24 篇是软工四会里最多的。其中 7 篇只在 ACM 数字图书馆提供全文，配图为按论文信息排版的示意。

![When Compression Becomes an Attack Surfa 论文信息](assets/headers/ase-card-when-compression-becomes-an-attack-surfa.png)

### When Compression Becomes an Attack Surface: Black-Box Attacks on Prompt-Compressed LLM Agents
Hong Kong University of Science and Technology, Fudan University
【安全】攻击 Agent 的提示词压缩器，让它删掉安全护栏或任务关键证据，6 种压缩器上平均成功率 0.71。

![RefineAct 论文题头](assets/headers/ase-refineact.png)

### RefineAct: Automatic Runtime Verification of LLM Agent Actions
Tulane University, Polytechnique Montréal
【安全】从用户指令自动推出任务规格，运行时拦截并校验 Agent 的每个动作，失败发生率从 77% 降到 39%。

![SmartPoC 论文题头](assets/headers/ase-smartpoc.png)

### SmartPoC: Validating Smart Contract Vulnerability Findings through PoC Generation and Execution
Tsinghua University, People's Public Security University of China, National University of Singapore
【安全】把智能合约审计报告自动变成可执行的 PoC 来验证，545 条真实审计发现里确认 64 个漏洞，每条约 0.03 美元。

![CtxFuzz 论文题头](assets/headers/ase-ctxfuzz.png)

### CtxFuzz: Context-Aware Directed Fuzzing via Runtime Fuzzer-Agent Cooperation
Georgia Institute of Technology, Microsoft, Samsung Electronics, Seoul National University
【安全】让 Agent 和定向模糊器全程交换上下文，AIxCC 决赛 62 个目标触发 61 个，还发现两个 0day。

![KQFuzz 论文题头](assets/headers/ase-kqfuzz.png)

### KQFuzz: Knowledge-Guided Fuzzing for Quantum Libraries via Large Language Models
Shanghai Jiao Tong University, Nanyang Technological University, HKUST, Zhejiang University of Technology
【模糊测试】把代码库知识注入大模型来模糊测试量子计算库，在 Qiskit、PennyLane、Cirq 上发现 13 个 bug，12 个已修复。

![Hybrid Fuzzing in Input Generation Logic 论文信息](assets/headers/ase-card-hybrid-fuzzing-in-input-generation-logic.png)

### Hybrid Fuzzing in Input Generation Logic
Institute of Software CAS, CISPA
【模糊测试】把混合模糊测试搬进输入生成器程序本身，分支覆盖率平均高 98.3%，发现 25 个此前未知的漏洞。

![Learning the Lexical Structure of Black- 论文信息](assets/headers/ase-card-learning-the-lexical-structure-of-black.png)

### Learning the Lexical Structure of Black-Box Systems by Parsing Systematic String Edit Mutations
Humboldt University of Berlin, Stellenbosch University
【模糊测试】只靠系统性的字符串编辑变异和"接不接受"的回答，学出黑盒系统的词法结构。

![LLM-Based Agents for Identifying Bug-Int 论文题头](assets/headers/ase-agents-szz.png)

### LLM-Based Agents for Identifying Bug-Introducing Commits
MPI-SP, CISPA
【Agent】一个简单的 Agent 工作流，把找引入缺陷提交的 F1 从 0.64 提到 0.81，超过 SZZ 之后二十年的全部进步。

![AgentExecutor 论文题头](assets/headers/ase-agentexecutor.png)

### AgentExecutor: Partial Code Execution via Agentic Context Generation
Singapore Management University, Zhejiang University, York University
【Agent】用多 Agent 给缺上下文的代码片段补环境、补前缀，让它真正跑起来，覆盖率最高 94%。

![MicroAgent 论文题头](assets/headers/ase-microagent.png)

### MicroAgent: Context-Augmented Multi-agent Framework for Automatic Microservice Decomposition
The Chinese University of Hong Kong, Sun Yat-sen University
【Agent】把单体应用拆微服务的过程分给五个专门的 Agent，拆分准确率 89.2%，比现有最好方法高 24.6%。

![A11YRepair 论文题头](assets/headers/ase-a11yrepair.png)

### A11YRepair: Bridging Web Accessibility Barriers via Knowledge-Enhanced Divide-and-Conquer Repair
Technical University of Munich, Nanyang Technological University, Singapore Management University
【Agent】把相互关联的网页无障碍违规聚簇后分治修复，补丁已被 Google、微软、阿里巴巴等的项目合并。

![TDRepro 论文题头](assets/headers/ase-tdrepro.png)

### TDRepro: A Neurosymbolic Approach to Reproducing Timing-Dependent Flaky Test Failures
The University of Texas at Austin, George Mason University
【Agent】让大模型挑选插入延迟的位置来复现时序相关的不稳定测试，复现数是 FlakeRake 的两倍，用时是它的 1/10。

![Same Scrutiny, More Time 论文题头](assets/headers/ase-same-scrutiny.png)

### Same Scrutiny, More Time: Eye Tracking Insights into Reviewing LLM-Labelled Code
Chalmers University of Technology and University of Gothenburg, RISE
【AI 编程】32 名工程师的眼动实验：代码标上"大模型生成"后注视时间最多多 60%，审查却没有更彻底。

![Fragmented Markers, Mixed Results 论文题头](assets/headers/ase-fragmented-markers.png)

### Fragmented Markers, Mixed Results: A Systematic Review of AI Coding Assistants and Developer Productivity
Leipzig University
【AI 编程】AI 编程助手的效率研究一共用了 187 种指标，单篇通常只用 5 种，主观感受类结论比客观数据乐观。

![RealAIGC 论文信息](assets/headers/ase-card-realaigc-towards-more-realistic-evaluati.png)

### RealAIGC: Towards More Realistic Evaluation of AI-Generated Code Detection in Real-World Code Repository
East China University of Science and Technology
【AI 编程】从 GitHub 真实开发历史构建 AI 生成代码检测基准，评估的 28 种检测方法没有一种能泛化。

![Clarity Is Not Assumed 论文题头](assets/headers/ase-clarity-orchid.png)

### Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements
East China Normal University, Shanghai Innovation Institute
【AI 编程】构建 1304 个带歧义需求的代码生成任务，歧义让所有模型掉分，而且越先进的模型掉得越多。

![On the Reliability of Code Comprehension 论文题头](assets/headers/ase-comprehension-proxies.png)

### On the Reliability of Code Comprehension Proxies
New Jersey Institute of Technology, William & Mary
【AI 编程】用德尔菲专家共识定出标准答案，检验 14 种代码可理解性代理指标，输入输出类问题和作答时间最可靠。

![Stop When It Matters 论文信息](assets/headers/ase-card-stop-when-it-matters-detectability-guide.png)

### Stop When It Matters: Detectability-Guided Microbenchmarking for Performance Regression Testing
Fraunhofer FOKUS, TU Berlin, Rochester Institute of Technology, Wuhan University, Ontario Tech University, TU Munich, University of Waterloo
【性能】按最小可检测效应动态决定性能微基准跑多少次，执行时间最多减少 93%。

![Less Is More 论文题头](assets/headers/ase-less-is-more-mftune.png)

### Less Is More: Tuning Configurable Systems with Imperfect Fidelity
University of Birmingham
【性能】先在便宜的低保真环境里部分调优，再把结果带回真实环境，83.33% 的情况优于 10 种最先进的调参器。

![Discovering Performance Archetypes 论文题头](assets/headers/ase-performance-archetypes.png)

### Discovering Performance Archetypes: Critical-Path-Aware Pattern Analysis and Regression Detection
Polytechnique Montréal
【性能】分析近 8 万条关键执行路径，归纳出 13 种跨应用反复出现的性能原型，回归检测 F1 达 0.867。

![An Empirical Study of Data Access Practi 论文信息](assets/headers/ase-card-an-empirical-study-of-data-access-practi.png)

### An Empirical Study of Data Access Practice in Android AR Apps to Understand User Privacy Risks
University of Texas at San Antonio, Arizona State University
【其他】静态分析 179 个安卓 AR 应用，发现 58 处未披露的敏感数据访问和 82 处超出最小权限的情况。

![MiniPoly 论文题头](assets/headers/ase-minipoly.png)

### MiniPoly: Automatic Extraction of Efficient JavaScript Polyfill from Language Specification
Korea University
【其他】直接从 ECMA-262 规范自动提取 JavaScript polyfill，规范符合度高于业界常用的 core-js 和 es-shims。

![Automated Assertion Generation and Regre 论文题头](assets/headers/ase-nbtest.png)

### Automated Assertion Generation and Regression Testing for Machine Learning Notebooks
Cornell University, Dwarkadas J Sanghvi College of Engineering, Veermata Jijabai Technological Institute
【其他】首个面向机器学习 Notebook 的断言生成和回归测试，能发现 69.68% 的历史回归，SHAP 已接入持续集成。

![Towards Verifiable Fairness Testing 论文信息](assets/headers/ase-card-towards-verifiable-fairness-testing-audi.png)

### Towards Verifiable Fairness Testing: Auditable Coverage over Data-Supported Input Domains
Beijing Institute of Technology
【其他】把公平性测试的输入域切成可审计的覆盖单元，明确记录哪些区域测过、哪些没测。

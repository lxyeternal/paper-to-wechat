---
title: ISSTA 2026 Distinguished Paper 全名单：19 篇获奖，4 篇在把前人的结论重测一遍
title_en: "ISSTA 2026 ACM SIGSOFT Distinguished Paper Awards"
kind: roundup
cover_title: ISSTA 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: ISSTA 2026
collection: 顶会论文清单
highlights:
- 4篇重测推翻旧结论
- 4篇已在工业落地
- 6篇深挖底层系统bug
digest: ISSTA 2026 共评出 19 篇 Distinguished Paper。按方向整理。最鲜明的判断：4 篇在把前人的结论重测一遍，安卓恶意软件检测号称 95% 的召回率，换个切分方式就掉到 56%。
---

## LIST INFO|本期说明

【会议】ISSTA 2026，ACM SIGSOFT 软件测试与分析国际研讨会，2026 年 10 月 4 日至 9 日，美国奥克兰，与 SPLASH 同地举办
【奖项】ACM SIGSOFT Distinguished Paper Award，共 19 篇；当年 888 篇投稿，录用 210 篇
【来源】ISSTA 2026 研究轨页面上逐篇标注的获奖信息；题头截图、作者与单位取自论文终稿
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

同场还颁了两个奖：Most Influential Paper Award 给了十年前的 Sapienz（ISSTA 2016，Facebook 后来在内部大规模用它做安卓自动化测试）；Distinguished Artifact Award 4 篇，从 59 个评审制品中选出。

19 篇按研究对象分成六组。RPCSpecter 没拿到终稿全文，配图为按论文信息排版的示意。

赶时间的话，可以先看这几篇：做安全的看 **安卓恶意软件检测重测**（一个只看包名的分类器就能追平最先进工具）和 **BLADE**（C/C++ 二进制里的第三方库检测）；做测试的看 **NL2Test**（字节跳动内部用了 9 个月）和 **杀变异体到底有没有用** 的对照实验。

## REEVAL|把前人的结论重测一遍（4 篇）

![The Illusion of Success 论文题头](assets/headers/android-malware-illusion.png)

### The Illusion of Success: Learning-Based Android Malware Detectors (Replicability Study)
Michael Tegegn, Julia Rubin | The University of British Columbia
基于机器学习的安卓恶意软件检测器普遍报告 95% 以上的召回率，常见做法是从同一批数据源收集良性和恶意应用、随机切出训练集和测试集。作者先做了系统的文献调研，再设计了大规模的纵向评估。==即使把已知的实验偏差都校正掉，同一个数据集换不同子集，召回率就在 56% 到 94% 之间大幅波动==。更扎眼的是，一个只看应用包名的朴素分类器，效果就能追平甚至超过最先进的工具，说明模型学到的很可能是数据集里的捷径，而不是恶意行为本身。

![Re-evaluating Equivalent Mutants 论文题头](assets/headers/equivalent-mutants-llm.png)

### Re-evaluating Detection of Equivalent Mutants Using LLMs: We Should Properly Measure How Far We Are
Arjun Tandon, Mehmet Fırat Dündar, Milkiyas Gebremichael Gebru, Darko Marinov, Yiling Lou, Wenxi Wang | IIIT Delhi, Sabancı University, Addis Ababa University, UIUC, University of Virginia
等价变异体检测要判断一个变异体是否和原程序语义完全相同，是变异测试的老难题。此前一项研究报告大模型方法远超传统的编译器和机器学习方法。作者换了两个在变异算子、编程语言、项目来源上都不同的新数据集重测，==所有大模型方法的效果都大幅下降，UniXCoder 的 F1 从 81.88% 掉到约 47%==。追查原因，原数据集存在方法级的数据泄露：98.11% 的原始方法同时出现在训练集和测试集里，模型靠记住方法就能答对。

![Coverage and Mutation Scores 论文题头](assets/headers/llm-test-coverage-mutation.png)

### Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate With Their Effectiveness? (Replicability Study)
Junda Zhao, Shurui Zhou, Eldan Cohen | University of Toronto
大模型生成测试的论文，几乎都用覆盖率和变异分数来证明测试好。但十年前 Inozemtseva 等人和 Papadakis 等人已经指出，对人写的测试，一旦控制测试集大小，覆盖率、变异分数和真实 bug 检出率之间的相关性基本消失。作者用多种大模型生成大量测试集，重做了这两项经典研究，结论和原文明显不同：**测试集大小不再是主要的混杂因素**；而==覆盖率和变异分数是否有用取决于场景，被测代码本身可能有 bug 时，这两个指标就不可靠了==，因为大模型往往会照着有 bug 的实现写断言。

![Killing Surviving Mutants 论文题头](assets/headers/killing-surviving-mutants.png)

### How Does Killing Surviving Mutants Help Detect Real Bugs with Assertion Generation? A Controlled Experiment
Hang Du, Vijay Krishna Palepu, James A. Jones | University of California, Irvine, Microsoft
变异测试的核心动作是"杀死存活的变异体"，背后的假设是耦合效应：能抓住简单人工缺陷的测试，也能抓住更复杂的真实 bug。但一直没有研究直接测过这件事的因果作用。作者把测试改进限定为只加断言，这样每次改动都能精确归因到某个变异体。在 Defects4J 的 642 个 bug 中，==104 个只要给已有测试加一条断言就能被发现，其中 63 个可以通过有原则地杀变异体找到==；在预算有限时，随机杀掉 30% 相关的存活变异体，就能覆盖这批 bug 中的 84.5%。这算是给耦合效应补上了一份对照实验证据。

## INDUSTRY|测试生成与维护，落到工业（4 篇）

![NL2Test 论文题头](assets/headers/llm-test-carving.png)

### Industrial Practice of LLM-based Test Case Carving and Assertion Generation (Experience Paper)
Haozhen You, Zhen Dong, Jingjing Wang, Qiang Li, Xin Peng | Fudan University, ByteDance
企业微服务的回归测试常常缺少可靠的文档，测试工程师只能对着真实流量还原业务场景，再手工写成可回放的测试，又慢又容易错。NL2Test 输入一段自然语言的场景描述和执行场景时抓到的流量，自动完成两件事：从流量里"雕"出最小的可回放请求序列，并重建数据依赖，让动态值从前一个响应里取而不是写死；再生成贴合业务意图的断言，同时避开不确定的字段和编出来的路径。在 51 个工业场景上精确匹配率 82.4%，98% 能给出可用的草稿。==在字节跳动生产环境部署 9 个月，生成 3196 个测试，采纳率 85.4%==。

![SeGa 论文题头](assets/headers/business-logic-bugs.png)

### Uncovering Business Logic Bugs via Semantics-Driven Unit Test Generation (Experience Paper)
Chen Yang, Junjie Chen | Tianjin University
业务逻辑 bug 违反的是业务语义，代码本身可能毫无异常，现有以代码为中心的单元测试生成很难发现。SeGa 先从产品需求文档构建语义知识库，把相关需求按业务意图归组；给定被测方法，检索相关条目，推导出带前置条件、触发动作、预期结果和语义约束的细粒度业务场景，再用它指导大模型生成测试。在 4 个工业 Go 项目的 60 个真实业务逻辑 bug 上，比 4 种大模型测试生成方法多发现 22 到 25 个，精确率高 26.9% 到 34.3%。==部署到 6 个生产仓库后，发现 16 个此前未知的 bug，均已确认修复==。

![GUIRevive 论文题头](assets/headers/obsolete-android-gui-tests.png)

### Characterizing and Repairing Obsolete Android GUI Tests under UI Evolution
Shiwen Song, Yiheng Xiong, Wenbo Guo, Manqi Sun, Jiaolong Kong, Xiaofei Xie | Singapore Management University, Nanyang Technological University, University of Hong Kong
应用一改版，界面重排、控件改名，原有的 GUI 测试就大面积失效，哪怕功能根本没变。这个问题一直缺少系统的认识和公开基准。作者从 36 个真实应用的 668 个历史版本中收集了 736 个失效的 GUI 测试，实证分析发现修复有两大难点：控件属性频繁变化，很难认出原本要点的是哪个控件；界面流程变了，原来的操作序列需要增删步骤。据此提出的 GUIRevive ==能修复 86.4% 的失效测试，最多比现有最好方法高 220%==，在工业部署中修复成功率 93%。

![PROBO 论文题头](assets/headers/probo-jvm.png)

### Profiling-Guided Bayesian Optimization of JVM Configurations
Abdelrahman Baz, Wing Lam, August Shi | The University of Texas at Austin, George Mason University
回归测试很耗时，通常的思路是少跑一些测试。此前的工作发现另一条路：不减测试，只调 JVM 的配置参数，也能让 Java 项目的测试跑得更快，结果完全不变。难点在于参数空间巨大、参数之间相互影响。PROBO 把垃圾回收频率、JIT 编译速率、内存分配等运行时指标作为中间信号，引导贝叶斯优化，而不是直接拟合"参数到耗时"的映射。在 16 个项目上平均节省 10.7% 的测试时间，最多 27.4%，==效果是随机搜索的 1.85 倍、BOCA 的 2.49 倍==；调好的配置在之后约 88 次提交里仍能节省 8.8%。

## SEC|安全与供应链（2 篇）

![BLADE 论文题头](assets/headers/blade-tpl-binaries.png)

### Beyond Similarity Scores: Evidence-Based Third-Party Library Detection for C/C++ Binaries
Chengyue Liu, Zhengzi Xu, Lyuye Zhang, Jiahui Wu, Kaixuan Li, Yang Liu | Nanyang Technological University, Imperial Global Singapore
识别 C/C++ 二进制里用了哪些第三方库，是做漏洞排查和许可证合规的前提。现有方法几乎都靠相似度匹配：从二进制里抽特征，和库数据库比对。作者指出相似度分数不能当最终判决：可匹配的特征少时会漏报；更麻烦的是，==库之间因为共享依赖、分叉或功能相似而共享特征，一个二进制里明明只有一个库，几个候选的相似度都很高==。BLADE 把检测改成"收集证据再判定"，相似度只用来缩小候选范围，每个候选再用多来源的证据逐一核实。作者构建了目前最大的 C/C++ 二进制第三方库基准（3403 个二进制、1016 个库），BLADE 精确率 97.60%、召回率 93.74%，F1 比现有方法高 41.83 个百分点，每个二进制成本约 0.04 美元。

![RPCSpecter 论文信息](assets/headers/card-rpcspecter-detecting-blockchain-rpc-bugs.png)

### RPCSpecter: Detecting Blockchain RPC Bugs through a Specification-Driven, Constraint-Aware Fuzzing Approach
Yuming Xiao, Yuhong Nan, Zhijie Zhong, Mingxi Ye, Zibin Zheng | Sun Yat-sen University
区块链 RPC 是去中心化应用和链交互的主要接口，实现中的 bug 很难用常规测试发现，因为参数之间有大量文档里没写明的语义依赖。RPCSpecter 先从 RPC 规范文档中抽取这些隐含约束，转成可执行的约束；再按约束变异出既多样又语义合法的输入；最后做双向断言，对合法和非法请求的响应都做检查。在以太坊和 Solana 的 6 个客户端上==发现 26 个此前未知的 bug，其中一个同时影响 3 个主流以太坊客户端，被确认为漏洞并获得 3000 美元赏金==。

## SYSBUG|编译器与底层系统的 bug（4 篇）

![Tile Programs 论文题头](assets/headers/tile-program-bugs.png)

### Characterizing Real-World Bugs in Tile Programs for Automated Bug Detection
Ravishka Rathnasuriya, Zihe Song, Nidhi Majoju, Tingxi Li, Aaryaa Moharir, Wei Yang, Tao Xie | University of Texas at Dallas, Peking University, Fudan University
Triton 这类基于 tile 的编程框架，正成为深度学习里写高性能 GPU 内核的主流方式。它们的多级编译流程会引入独特的代码生成 bug：和输入形状、数据类型、后端目标强相关，常常表现为静默的结果错误或性能问题，现有编译器测试工具很难发现。这是对这类 bug 的首次系统研究，作者分析了 GitHub 上 301 个真实 bug 报告。==类型和算子相关的问题是最常见的根因，占 48.84%；崩溃占症状的约 58%==，其余大多是更难发现的静默错误。

![Verilator 论文题头](assets/headers/verilator-bugs.png)

### Towards Understanding the Bugs in Verilator, a Hardware Description Language Compiler
Songyan Jiang, Maolin Sun, Kang Chen, Qingyang Li, Yibiao Yang, Yuming Zhou | Nanjing University
Verilator 是最主要的开源硬件描述语言编译器，把 Verilog/SystemVerilog 设计转成 C++ 或 SystemC 模型，用于流片前的高速仿真。它一旦出错，仿真结果就不可信，整个硬件验证流程都会受影响。作者对三年间 488 个已确认的 Verilator bug 做了首次系统研究。崩溃是最常见的症状（146 个，29.92%），==其次是错误编译，占 25.20%，这类 bug 不报错、直接给出错误的仿真结果==，也是最危险的一类。

![MPI Predictive Monitoring 论文题头](assets/headers/mpi-predictive-monitoring.png)

### Efficient Predictive Monitoring of Message Passing Interface Programs
Jiaqiang Yao, Haocheng Geng, Zhenbang Chen | National University of Defense Technology
MPI 是高性能计算的标准编程模型，调度的不确定性让它的 bug 很难复现：非阻塞发送尚未完成就改了发送缓冲区、访问已释放的 RMA 窗口，这类问题只在罕见的事件交错下出现。现有动态检查只看单次执行实际走过的调度，静态方法在中大型程序上会超时或内存不够。作者提出首个面向 MPI 时序性质的高效预测式监控方法：==只需一次执行，就能推断出其他可能的事件交错下是否违反性质==。在 13 个真实 MPI 应用、38 个配置、10 类 bug 性质上，它能分析完全部 38 个任务，而 MPI-SV 和 MUST 分别只能完成 14 个和 11 个。

![SemantiX 论文题头](assets/headers/semantix.png)

### SemantiX: A Compatibility Checker between Applications and Compositions of Distributed Systems
Yifei Sun, Ji-Yong Shin | Northeastern University
现代分布式应用往往组合多个一致性保证各不相同的服务，应用需要的语义和所选系统的语义一旦不匹配，就会出现隐蔽的 bug。测试覆盖不全，完整的形式化验证又太慢太重。SemantiX 内置了形式化定义的一致性语义模块，==其中包括可见性约束的首个形式化定义==；再用 AppGraph 对复杂应用建模，检查它和多种分布式系统组合之间的兼容性。检查一种组合不到 200 毫秒，搜索可替代的组合不到 5 分钟，作者用视频流、电商和跨服务因果存储三个案例做了验证。

## ADS|自动驾驶（2 篇）

![Poirot 论文题头](assets/headers/poirot-ads-rca.png)

### Poirot: Automatic Root Cause Analysis of Safety Violations in ADS Simulation Testing via Hypothetical Reasoning
You Lu, Dingji Wang, Kun Zhang, Bihuan Chen, Jiyan Zhang, Xin Peng | Fudan University
自动驾驶仿真测试已经很会找安全违规，但很少回答"为什么会撞"。Poirot 用假设推理做根因分析，分两步：先重放违规场景，==把感知、预测、规划等模块逐个换成理想化的版本，看违规是否还会出现，以此锁定出错的模块==；再根据模块类型进一步定位到具体组件。模块级定位准确率比 ACAV 和 Rocas 高 187.29%，组件级准确率 90.62%。它把 425 个违规场景归结到 8 个故障上，调试时间减少 96.89%。

![WaitWatch 论文题头](assets/headers/multi-av-deadlocks.png)

### Are We Stuck? Modeling and Detecting Deadlocks in Multi-Autonomous Vehicle Systems
Mingfei Cheng, Xiaofei Xie, Lili Quan, Yuan Zhou | Singapore Management University, Zhejiang Sci-Tech University
多辆自动驾驶车同时上路时，彼此等待、互不相让，就可能陷入死锁，造成拥堵和长时间停滞。这是首个对多车系统死锁的系统研究。作者基于车辆规划轨迹和道路区域占用，用随时间变化的"等待"关系形式化定义自动驾驶中的死锁，再提出测试框架 WaitWatch，引导场景生成去制造循环等待。==生成的死锁场景是最好基线的 2.28 倍；约 87% 的死锁里没有任何车违反交通规则==，也就是说，每辆车都"守规矩"，整体却卡住了。

## LLM|大模型与 Agent（3 篇）

![Lingxi 论文题头](assets/headers/lingxi.png)

### Lingxi: Repository-Level Issue Resolution Framework Enhanced by Procedural Knowledge Guided Scaling
Xu Yang, Jiayuan Zhou, Michael Pacheco, Wenhan Zhu, Pengfei He, Shaowei Wang, Kui Liu, Ruiqi Pan | University of Manitoba, Huawei
做仓库级 issue 修复的 Agent 有两个短板：缺少"一个 issue 是怎样一步步修好的、为什么这么修"的过程性知识；只能靠堆算力盲目探索解空间。Lingxi 离线从历史修复数据中，通过分层抽象提炼出过程性知识，让 Agent 学到修复的思路和理由，而不只是最终补丁；在线修复时再用这些知识引导扩展搜索，把算力花在更可能对的方向上。==在 SWE-bench Verified 上 Pass@1 达到 74.6%，比五种最先进方法高 5.4 到 14.9 个百分点==。

![Code-MUE 论文题头](assets/headers/code-mue.png)

### Code-MUE: Measuring Code LLM' Uncertainty through Execution-based Semantic Interaction Graphs
Xiaoning Ren, Yinxing Xue, Lei Ma, Yuheng Huang | Institute of AI for Industries CAS, Xi'an Jiaotong University, The University of Tokyo, University of Alberta
代码大模型的输出有随机性，要可靠地自动化，就得分清它是有把握还是在瞎猜。白盒、灰盒方法用不了闭源模型，常见的黑盒文本指标又不适合代码：写法不同不代表语义不同。Code-MUE 完全黑盒，==对同一问题多次采样，实际执行这些代码，按运行行为是否一致建立"语义交互图"，再在图上计算不确定性==。在 8 个大模型上，它与代码正确性的 Spearman 相关系数最高达到 -0.98，明显优于基于词面和嵌入的基线。

![XAI Trust 论文题头](assets/headers/xai-trust-code-review.png)

### Evaluating the Impact of Explainable AI on Trust in AI-Assisted Code Review
Zhenhan Gao, Marvin Muñoz Barón, Umm-e Habiba, Daniel Graziotin, Stefan Wagner | Technical University of Munich, University of Hohenheim
大模型做代码评审越来越常见，但它为什么提这条意见，开发者往往看不懂，也就不知道该信几分。作者找了 34 名开发者做被试内实验，比较三种解释程度下的评审意见。==给完整解释时信任度最高（3.99/5），但给适度解释时开发者的认同率最高（89.22%）==：解释越多越让人信，却不等于越让人接受，解释的"量"需要拿捏。

## TAKEAWAYS|几点判断

#### 4 篇在把前人的结论重测一遍

这是今年 ISSTA 获奖名单最鲜明的特点。安卓恶意软件检测号称 95% 以上的召回率，换个数据子集就掉到 56%，只看包名的分类器都能追平；大模型检测等价变异体的漂亮结果，背后是 98% 的方法级数据泄露；覆盖率和变异分数，对大模型写的测试未必还能说明问题；杀变异体到底能不能抓真 bug，第一次有了对照实验。==两篇直接以 Replicability Study 为题，ISSTA 愿意把Distinguished Paper Award 给"重测"，本身就是一个信号==：评测方法本身也需要被测试。

#### 测试生成，开始比拼生产环境的数据

NL2Test 在字节跳动用了 9 个月、3196 个测试，SeGa 在 6 个生产仓库里抓到 16 个新 bug，GUIRevive 在工业部署中修复成功率 93%，Lingxi 由马尼托巴大学和华为合作完成。两篇直接标注为 Experience Paper。大模型生成测试的论文已经很多，能拿奖的开始拿真实部署说话。

#### ISSTA 是软工四会里最"底层"的一个

GPU 内核编译、硬件描述语言编译器、MPI、分布式一致性、自动驾驶多车死锁，6 篇在啃传统测试工具够不着的系统。和同年 FSE（10 篇里 7 篇围绕大模型）比，ISSTA 19 篇里专门改进大模型或 Agent 本身的只有 3 篇。有意思的是，安全顶会今年有 4 篇 GPU 攻击获奖，ISSTA 这边则在研究 GPU 内核本身的编译 bug。

#### 两篇安全，一篇在打"相似度"的迷信

BLADE 指出二进制第三方库检测的老问题：相似度高不等于真的用了这个库。这和安卓恶意软件那篇异曲同工，都在提醒高分数背后可能是错误的判定依据。RPCSpecter 把区块链 RPC 接口当作新的模糊测试对象，拿到了真实的漏洞赏金。

#### 内地机构参与 10 篇，新加坡 3 篇

按作者单位（合作论文会重复计）：内地机构参与 10 篇（复旦 3 篇，天津大学、南京大学、国防科大、中山大学、西安交大、浙江理工、华为各 1 篇），新加坡 3 篇（南洋理工、新加坡管理大学），北美参与 8 篇，欧洲只有慕尼黑工大 1 篇。

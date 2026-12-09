---
title: FSE 2026 Distinguished Paper 全名单：10 篇里 7 篇围绕大模型，4 篇在帮它省钱
title_en: "FSE 2026 ACM SIGSOFT Distinguished Paper Awards"
kind: roundup
cover_title: FSE 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: FSE 2026
collection: 顶会论文清单
highlights:
- 7篇围绕大模型
- 4篇在帮大模型省钱
- 国内一作拿下4篇
digest: FSE 2026 研究轨共评出 10 篇 Distinguished Paper。整理每篇做了什么、关键数字。最明显的判断：7 篇围绕大模型，其中 4 篇关心的是怎么让它更便宜；人怎么调试、怎么 vibe coding 也获奖。
---

## LIST INFO|本期说明

【会议】FSE 2026，ACM 软件工程基础国际会议，2026 年 7 月 5 日至 9 日，加拿大蒙特利尔
【奖项】ACM SIGSOFT Distinguished Paper Award，研究轨共 10 篇，7 月 8 日全体会议上颁发
【来源】获奖名单以 FSE 2026 研究轨页面 Awards 栏的 "FSE26 Distinguished Paper Awards" 为准；题头截图、作者与单位取自论文正式版或作者公开的终稿
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

下面按研究对象把 10 篇分成四组，每篇先放论文题头，再说它做了什么。其中 One Size Does Fit All 一篇只在 ACM 数字图书馆提供全文，题头为按论文信息排版的示意。文末附其他赛道的获奖情况。

赶时间的话，可以先看这几篇：做 Agent 的看 **ADI**（给调试 Agent 换一套按函数交互的调试器）；关心 AI 编程的看 **vibe coding** 那篇（7 场直播、254 条提示词）；做供应链安全的看 **OSS-Fuzz 测试桩退化**和**固件二进制相似性**两篇。

## HUMAN|人怎么写代码（2 篇）

![A Grounded Theory of Debugging 论文题头](assets/headers/grounded-debugging.png)

### A Grounded Theory of Debugging in Professional Software Engineering Practice
Haolin Li, Michael Coblenz | University of California San Diego
调试策略和工具研究了几十年，但"有经验的开发者在大型真实代码库里到底怎么推理 bug"，一直缺少理论。作者用扎根理论做定性研究：观察 7 名职业开发者和 5 名直播写代码的主播，在他们自己的代码库里完成 17 个调试任务，累计约 11 小时。得出的理论是：==调试是一个结构化、反复迭代的诊断过程，核心是不断更新脑子里的系统模型，再用这个模型决定下一步去收集什么信息==。开发者在"读代码导航"和"跑代码观察"之间来回切换，正向和反向追踪交替使用，并根据代码库的复杂度和熟悉程度调整。修复也很少一次成功：平均每个任务经历 1.65 轮"修复、验证"，17 个任务里有 9 个在第一次修复后又回到了更新心智模型那一步。

![Building Software by Rolling the Dice 论文题头](assets/headers/vibe-coding.png)

### Building Software by Rolling the Dice: A Qualitative Study of Vibe Coding
Yi-Hung Chou, Boyuan Jiang, Yi Wen Chen, Mingyue Weng, Victoria Jackson, Thomas Zimmermann, James A. Jones | University of California Irvine, MoBagel, CalerieLife, University of Southampton
vibe coding 指主要靠写提示词而不是写代码来做软件。它被宣传成生产力革命，但实践者到底怎么做，几乎没人研究。作者用扎根理论分析了 20 个 vibe coding 视频：7 场直播（约 16 小时、254 条提示词）和 13 个观点类视频（约 5 小时）。结果是一条光谱：==有人几乎完全交给 AI、从不看代码，有人逐行检查并修改生成结果==；但所有人都要面对生成的随机性，调试和修改被他们自己形容为"掷骰子"。重度依赖 AI 的两位主播，近 40% 的提示词都在重复同样的请求或直接贴报错，没有补充新信息。直播中平均超过 20% 的时间在等模型回复，有一位超过一半。

## AGENT|大模型与 Agent 做开发（3 篇）

![Empowering Autonomous Debugging Agents 论文题头](assets/headers/debugging-agents-dynamic.png)

### Empowering Autonomous Debugging Agents with Efficient Dynamic Analysis
Jiahong Xiang, Xiaoyang Xu, Xiaopan Chu, Hongliang Tian, Yuqun Zhang | Southern University of Science and Technology, Ant Group
修 bug 的 Agent 通常只能看到程序跑完后粗粒度的报错；给它接上传统的交互式调试器又不划算，逐行单步的交互方式会很快烧光预算、陷入无效循环。作者设计了面向 Agent 的调试接口 ADI，把交互粒度从"行"提到"函数"：核心数据结构叫 Frame Lifetime Trace，把一个函数从进入到返回的完整状态轨迹打包起来，再配一组高层导航命令。==只给一个基础 Agent 装上 ADI，在 SWE-bench Verified 上就解决了 63.8% 的任务==，略超经过大量优化的 Claude-Tools Agent，用 Claude Sonnet 3.7 平均每个任务成本 1.28 美元。作为插件接入现有最强的几个 Agent，解决率还能再提高 6.2% 到 18.5%。

![GraphLocator 论文题头](assets/headers/graphlocator.png)

### GraphLocator: Graph-Guided Causal Reasoning for Issue Localization
Wei Liu, Chao Peng, Pengfei Gao, Aofan Liu, Wei Zhang, Haiyan Zhao, Zhi Jin | Peking University, ByteDance
给一段自然语言写的 issue，找出仓库里需要改的代码位置，难在两个错位：一是 issue 描述的是症状，不是原因；二是一个 issue 常常对应多处相互依赖的代码。GraphLocator 用大模型构建"因果 issue 图"：节点是拆出来的子问题及其关联的代码实体，边是它们之间的因果依赖。它先在仓库图上定位症状，再沿着相邻节点迭代推理，不断发现新的子问题、更新因果关系。在三个真实的 Python 和 Java 数据集上，==函数级召回率平均提高 19.49%，精确率提高 11.89%==；把它生成的因果图交给下游修复环节，修复效果提升 28.74%。

![Pig 论文题头](assets/headers/pig.png)

### Pig: Leveraging Large Language Models for Python Library Migrations
Miryeong Kang, Wonseok Oh, Gabin An, Hakjoo Oh | Korea University
Python 项目换依赖库（比如从一个 HTTP 库迁到另一个）很常见，但又繁琐易错，现有方法大多依赖文档或示例代码，换个库就不灵。Pig 用四步流水线驾驭大模型：先按 API 切片，把迁移拆成小单元，只给模型最相关的上下文；再根据朴素做法的常见失败模式和候选 API 来设计提示词；然后从模型输出里只挑出和迁移相关的片段；最后移植回原程序并做后处理保证语义一致。==在 364 个 API 级迁移任务、7 种大模型上，成功率平均比基线提高 53.5%==。这篇的复现包同时拿到了 FSE 2026 的 Distinguished Artifact Award。

## LLMENG|大模型本身的工程（3 篇）

![Clotho 论文题头](assets/headers/clotho.png)

### Clotho: Measuring Task-Specific Pre-Generation Test Adequacy for LLM Inputs
Juyeon Yoon, Somin Kim, Robert Feldt, Shin Yoo | KAIST, Chalmers University of Technology
测试大模型在某个具体任务上的表现很贵：很多输入没有标准答案，只能靠人判断；现有的测试充分性指标又依赖输出的不确定性，必须先完整生成一遍。Clotho 换了个时间点：==在生成任何输出之前，直接从模型的隐藏状态估计这条输入有多难==。它用高斯混合模型从大量无标注输入里挑出最有信息量的样本交给人标注，再据此给新输入按"可能失败的概率"排序。在 8 个任务、3 个开源模型上，只标注平均 5.4% 的输入，失败预测的 ROC-AUC 就达到 0.716。从开源模型学到的分数还能迁移到闭源模型：按 Clotho 排序挑出的 100 条输入里，失败样本从随机挑选的 18.7 条增加到 42.5 条。

![Carbon-Taxed Transformers 论文题头](assets/headers/carbon-taxed.png)

### Carbon-Taxed Transformers: A Green Compression Pipeline for Overgrown Language Models
Ajmain Inqiad Alam, Palash Roy, Chanchal K. Roy, Banani Roy, Kevin A. Schneider | University of Saskatchewan
大模型进入软件工程之后，一个没人愿意谈的问题是计算成本：模型太大、太慢、太耗内存，也太耗碳。作者借用经济学里"碳税"的思路，设计了一条多架构的压缩流水线 CTT：对架构上的低效"征税"，对便于部署的压缩"奖励"，并且讲究各压缩步骤的先后顺序。在代码克隆检测、代码摘要、代码生成三类任务和三种架构的模型上，==推理时内存最多减少 49 倍，二氧化碳排放最多减少 81%==，克隆检测保留约 98% 的准确率，代码摘要约 89%，代码生成的文本指标最高保留 91%、pass@1 保留 68%。消融实验表明，压缩步骤的顺序本身就很关键。

![One Size Does Fit All 论文信息（示意）](assets/headers/model-fusion.png)

### One Size Does Fit All: Exploring Model Fusion for Software Engineering Tasks
Yinggang Qiu, Yihao Qin, Mingyang Geng, Shangwen Wang, Dezun Dong | National University of Defense Technology, Information Support Force Engineering University
为每个软件工程任务各微调一个模型，存储和部署成本会越来越高。模型融合直接在微调后的参数上做合并，压缩效果好，但在软件工程领域效果如何没人系统研究过。作者的发现分三层：==同一任务、不同编程语言之间融合，通常效果不错，数据少的语言还能沾光；同类任务融合，除 TALL-Masks 外的方法都会在某些任务上明显退化；跨类别、跨语言融合，所有现有方法都会在部分任务上大幅下降==。原因是参数变化小的"弱特征"会被变化大的"强特征"淹没。为此作者提出 Scaling-Masks，把弱特征的数值范围放大到与强特征相当：跨类别融合时漏洞检测的归一化准确率提高 63.49%，代码修复中 PHP 提高 24.02%。

## SECURITY|测试与安全（2 篇）

![An Empirical Study of Fuzz Harness Degradation 论文题头](assets/headers/fuzz-harness-degradation.png)

### An Empirical Study of Fuzz Harness Degradation
Philipp Görz, Joschua Schilling, Nicolai Bissantz, Thorsten Holz | Ruhr University Bochum, CISPA, MPI-SP
模糊测试要靠"测试桩"（fuzz harness）把模糊器连到被测代码上。OSS-Fuzz 为 510 个安全关键的开源 C/C++ 项目提供了测试桩，但它们大多由维护者或外部贡献者一次性写好，项目演进之后有没有人跟着维护，没人系统查过。作者分析了 342 个项目的 9609 个测试桩版本。结论有两面：总体上覆盖率只是缓慢下降，很多测试桩多年不改也能保持覆盖率和找 bug 的能力，寿命出乎意料地长；==但约 5% 的测试桩在最后一次更新后半年内，覆盖率就掉了 5 个百分点以上，时间越长比例越高==。作者分析了退化的根因并系统分类，还给 OSS-Fuzz 和 Fuzz Introspector 加了自动检测退化的新指标。

![Understanding Binary Code Similarity for Real-World Vulnerability Detection 论文题头](assets/headers/bcsd-vuln.png)

### Understanding Binary Code Similarity for Real-World Vulnerability Detection: A Large-Scale Empirical Study
Jingdong Guo, Chaopeng Dong, Yimo Ren, Siyuan Li, Jie Liu, Hong Li, Hongsong Zhu | Institute of Information Engineering CAS, Hangzhou Dianzi University, Shandong University
物联网固件大量使用第三方库，也就继承了这些库的漏洞；用二进制代码相似性检测（BCSD）去比对函数，是在固件里找已知漏洞的常用办法。但以往评估要么数据集太小，要么漏洞、库和固件的种类太单一。这篇不提新模型，而是在 ==200 家厂商的 6 万个固件镜像==上做大规模研究，考察四个因素：漏洞函数的版本、搜索空间大小、函数规模、编译工具链。结论是每个因素都会让效果大幅波动。作者据此提出两个实用改进：从真实二进制里挑代表性样本做查询（"构建感知"查询），平均倒数排名（MRR）从 0.818 提高到 0.981；先识别第三方库再在库内搜索的两阶段方法，又把 MRR 提高 18.5%。

## TAKEAWAYS|几点判断

#### 7 篇围绕大模型，和安全顶会形成反差

10 篇里有 7 篇以大模型为工具或对象：Agent 调试、issue 定位、库迁移、大模型测试、压缩、模型融合，以及研究人怎么用它写代码的 vibe coding。同年四个安全顶会的 Distinguished Paper 里，AI 相关的寥寥无几，USENIX Security 一篇都没有。软件工程界已经把大模型当成默认的研究底座，安全界获奖的仍然是系统和协议层面的硬攻击。

#### 4 篇在帮大模型省钱

CTT 压内存和碳排放，Clotho 在生成之前就预测失败、省掉推理成本，ADI 把每个修复任务压到 1.28 美元，模型融合省掉多份微调模型的存储。==大模型研究的评价标准正在从"能不能做"转向"做得起吗"==，评委显然认可这个方向。

#### 调试拿了两篇，一篇研究人，一篇研究 Agent

扎根理论那篇研究职业开发者怎么调试，ADI 研究怎么让 Agent 像样地调试，两篇在大会上还被排在同一个 Debugging 分会场。人的调试是"更新心智模型、决定下一步看什么"，而 ADI 做的正是把函数级的完整状态一次交给 Agent，让它少走单步调试的弯路。再加上 vibe coding 那篇，三篇定性或面向人的研究里有两篇用的是扎根理论。

#### 两篇落在供应链安全

OSS-Fuzz 测试桩的退化，和固件里第三方库漏洞的检测，研究的都是"别人的代码进了你的系统之后谁来负责"：测试桩写完没人维护，第三方库带着漏洞被编进成千上万的固件。两篇都是大规模实证，都给出了能直接落地的改进。

#### 国内一作 4 篇，产业合作明显

按第一作者单位：中国 4 篇（南方科技大学、北京大学、国防科技大学、中科院信工所），美国 2 篇（UCSD、UC Irvine），韩国 2 篇（KAIST、高丽大学），德国、加拿大各 1 篇。蚂蚁集团、字节跳动分别参与了 ADI 和 GraphLocator。

## OTHER|附：其他赛道获奖

- Distinguished Artifact Award：A Replication of Pig；LLM-Assisted Input-Requirement-Aware Differential Testing of Array Programming Frameworks
- 工业轨 Distinguished Paper：Bridging the Delay: Lag-Aware Spatio-Temporal Causal Inference for Microservice Root Cause Analysis
- 软件工程教育轨 Distinguished Paper：How Do Students Perceive Their Teammates?；Criminal Minds: How First-Year CS Students Plagiarize Code
- Test of Time 报告：Deep API Learning

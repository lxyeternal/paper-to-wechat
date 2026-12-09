---
title: ICSE 2026 Distinguished Paper 全名单：22 篇获奖，12 篇一作来自中国内地
title_en: "ICSE 2026 ACM SIGSOFT Distinguished Paper Awards"
kind: roundup
cover_title: ICSE 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: ICSE 2026
collection: 顶会论文清单
highlights:
- 12篇一作来自中国内地
- SAST工具只抓到四成
- 4篇在算大模型的账
digest: ICSE 2026 研究轨共评出 22 篇 Distinguished Paper。按方向整理。几个判断：一作来自中国内地的有 12 篇；4 篇在算大模型的成本与评测账；Python 静态安全扫描工具在真实漏洞上单个最多只抓到四成。
---

## LIST INFO|本期说明

【会议】ICSE 2026，第 48 届 IEEE/ACM 国际软件工程大会，2026 年 4 月 12 日至 18 日，巴西里约热内卢
【奖项】ACM SIGSOFT Distinguished Paper Award，研究轨共 22 篇；当年 1469 篇投稿，研究轨录用 321 篇
【来源】ICSE 2026 官方获奖页面与研究轨日程中的获奖标注；题头截图、作者与单位取自论文
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

同场其他奖项：Most Influential Paper Award 给了十年前 ICSE 2016 的《Automatically Learning Semantic Features for Defect Prediction》，用深度学习从代码里学缺陷预测特征，是这个方向的开山之作之一；工业轨（SEIP） Distinguished Paper 3 篇，其中一篇是 Uber 的工业级自动测试生成。

22 篇按研究对象分成六组。其中 4 篇只在 ACM 数字图书馆提供全文，React 那篇能拿到的只有匿名投稿版，SWE-Synth 能拿到的预印本标题与终稿不同，这 6 篇的配图为按论文信息排版的示意。

赶时间的话，可以先看这几篇：做安全的看 **Python SAST 工具实测**（8 个工具合起来也漏掉三分之一的真实漏洞）和 **智能网联汽车漏洞**（649 个来自漏洞挖掘赛的真实可利用漏洞）；关心大模型成本的看 **代码格式化吃掉 token 预算** 那篇；想看反直觉结论的看 **SAT 求解器追不上 Linux 内核**。

## SEC|安全与漏洞（4 篇）

![An Empirical Study on Static Application 论文信息](assets/headers/card-an-empirical-study-on-static-application.png)

### An Empirical Study on Static Application Security Testing (SAST) Tools for Python
Zhuohang Liu, Zhi Wang, Haotong Liu, Wanpeng Li | Nankai University, University of Liverpool
Python 是目前最流行的编程语言，市面上的静态应用安全测试（SAST）工具都宣称支持大量 CWE 类型，但它们在真实 Python 漏洞上的表现一直没有被系统检验过。作者从 117 个现有工具中按标准选出 8 个，在合成数据集和真实数据集（62 个开源 Python 项目的 108 个 CVE）上做对比。结果反差很大：在合成数据上表现都不错，==到了真实漏洞上，单个工具最多只能检出 40%；把 8 个工具的结果全部合起来，也只能覆盖 66.7%==。合成基准上的好成绩，没法代表真实项目里的检出能力。

![WhisperCatcher 论文题头](assets/headers/whispercatcher.png)

### WhisperCatcher: Demystifying Unauthorized and Encrypted Private Data Transmission in Android Applications
Zhaoyu Qiu, Ming Fan, Bocan Ma, Yutian Tang, Lei Xue, Haijun Wang, Ting Liu | Xi'an Jiaotong University, University of Glasgow, Sun Yat-sen University
很多安卓应用在用户点同意隐私政策之前就开始收集并上传隐私数据，而且是在应用代码层自己加密后再发，即便在协议层解开了加密，看到的也还是密文。WhisperCatcher 先抓取应用启动阶段、用户同意之前产生的原始流量，提取语义信息，再用流量语义引导静态分析，回到代码里找到加密前的数据来源。检测召回率 91.38%，F1 达 95.49%。==对 14879 个应用的大规模测量发现，4966 个应用在用户同意前就发送了隐私数据，涉及 13966 条流量，其中 27.48% 是应用自己加密过的==。

![智能网联汽车漏洞 论文题头](assets/headers/icv-vulns.png)

### Towards Understanding and Characterizing Vulnerabilities in Intelligent Connected Vehicles through Real-World Exploits
Yuelin Wang, Yuqiao Ning, Yanbang Sun, Xiaofei Xie, Zhihua Xie, Yang Chen, Zhen Guo, Shihao Xue, Junjie Wang, Sen Chen | Tianjin University, China Automotive Technology and Research Center, Singapore Management University, Nankai University
智能网联汽车太复杂，已有研究大多只看某个子系统，或者依赖问卷和访谈，结论偏宏观、没经过实际攻击验证。作者做了首个大规模的智能网联汽车漏洞实证研究：先梳理已有文献里关于漏洞位置和类型的分类，再用真实漏洞去检验。==数据来自 2023 年 1 月到 2024 年 4 月的 8 场汽车漏洞挖掘比赛，共 649 个可利用漏洞（其中 592 个来自比赛），覆盖 48 款车型==。对照之下，现有分类漏掉了 1 个漏洞位置和 13 种漏洞类型；作者还把漏洞归入 6 类威胁（如隐私数据泄露）和 4 个风险等级。

![LoopRepair 论文题头](assets/headers/well-begun-avr.png)

### Well Begun is Half Done: Location-Aware and Trace-Guided Iterative Automated Vulnerability Repair
Zhenlei Ye, Xiaobing Sun, Sicong Cao, Lili Bo, Bin Li | Yangzhou University, Nanjing University of Posts and Telecommunications
用大模型修漏洞，通常是反复改补丁直到看起来能用。作者指出两个缺口：只关心补丁写什么，不关心该改在哪里；迭代中间产生的补丁没有质量评估，好坏都往下传。LoopRepair 先告诉模型应该在哪里打补丁；迭代时再从两个维度评估没通过测试的候选补丁：是否引入新漏洞，以及污点语句的覆盖情况，挑出最好的进入下一轮。==在 VulnLoc+ 的 40 个漏洞上生成 27 个看起来可行的补丁，比基线多 8 到 22 个==；真正正确修复的漏洞也比现有方法多 8 到 13 个。

## LLMOPS|大模型怎么评、怎么省（4 篇）

![The Hidden Cost of Readability 论文题头](assets/headers/hidden-cost-readability.png)

### The Hidden Cost of Readability: How Code Formatting Silently Consumes Your LLM Budget
Dangfeng Pan, Zhensu Sun, Cenyuan Zhang, David Lo, Xiaoning Du | Monash University, Singapore Management University
缩进、换行这些格式是给人看的，大模型把代码当成一串 token 处理，未必需要它们，却要为它们付费。作者在 Java、Python、C++、C# 四种语言、10 个商用和开源大模型上做代码补全实验，==去掉格式后模型表现基本不变，输入 token 平均减少 24.5%==。输出端也能省：通过提示或微调让模型输出不带格式的代码，输出长度最多缩短 36.1%，正确性不受影响。作者还给了一个双向的代码格式转换工具，模型看和写的都是紧凑版本，人看到的仍是格式化后的代码。

![PreServe 论文题头](assets/headers/preserve.png)

### PreServe: Intelligent Management for LMaaS Systems via Hierarchical Prediction
Zhihan Jiang, Yujie Huang, Guangba Yu, Junjie Huang, Jiazhen Gu, Michael R. Lyu | The Chinese University of Hong Kong
大模型服务平台每天要处理数以百万计的请求，传统云服务的资源管理方法是为常规负载设计的，应付不了大模型请求长短不一、负载剧烈波动的特点。PreServe 做分层预测：粗粒度上预测周期性的 token 密度，提前扩缩容；细粒度上用新的请求负载预测器，估计每个请求会占多少资源，据此做路由和负载均衡。==尾延迟降低超过 41.3%，资源消耗平均减少 49.38%，SLO 违约减少 66.58%==，额外开销只有 0.23%。

![ProxyWar 论文题头](assets/headers/proxywar.png)

### ProxyWar: Dynamic Assessment of LLM Code Generation in Game Arenas
Xinyu Wang, Wenjun Peng, Qi Wu | The University of Adelaide
静态基准和 pass@k 只看代码能不能通过测试，看不出写出来的程序到底好不好。ProxyWar 让大模型写游戏 Agent 的代码，经过自动测试和迭代修复后，放进多种竞技游戏里打循环赛，同时评估功能正确性和策略表现。结果和静态榜单出入很大：==Qwen2.5-Coder 和 DeepSeek-R1 的 pass@k 相近，比赛胜率却差了近三倍（13.4% 对 39.6%）；O3-Mini 的 Pass@1 最高（97.3%），打比赛却只排在中游==。

![Commit Message 评测 论文题头](assets/headers/commit-msg-eval.png)

### Evaluating Generated Commit Messages with Large Language Models
Qunhong Zeng, Yuxia Zhang, Zexiong Ma, Bo Jiang, Ningyuan Sun, Klaas-Jan Stol, Xingyu Mou, Hui Liu | Beijing Institute of Technology, Peking University, ByteDance, University College Cork
自动生成提交信息已经做得不错，怎么评却一直是难题：BLEU、ROUGE-L 这类指标假设一段代码改动只有一种正确写法，研究者只好回到昂贵的人工评估。作者系统测试了用大模型当评估器，分别评提交信息"改了什么"和"为什么改"两个维度。==传统指标在"为什么改"上与人工评分的 Spearman 相关系数最高只有 0.20，大模型评估器达到 0.78==，"改了什么"维度也达到 0.65。用 GPT-4 评一条平均 0.08 美元。

## DATA|代码大模型的训练数据（4 篇）

![Synthetic Repo-level Bug Dataset for Tra 论文信息](assets/headers/card-synthetic-repo-level-bug-dataset-for-tra.png)

### Synthetic Repo-level Bug Dataset for Training Automated Program Repair Models
Minh V. T. Pham, Huy N. Phan, Hoang Nhat Phan, Cuong Chi Le, Tien N. Nguyen, Nghi D. Q. Bui | FPT Software AI Center, University of Texas at Dallas, Nanyang Technological University
训练仓库级程序修复模型，缺的是又多又真实的 bug 数据；靠挖掘加人工标注成本太高。作者用大模型对真实代码做有针对性的改写，批量合成 bug，同时合成从发现到修好的中间修复步骤，构建出数据集 SWE-Synth，每个 bug 都能用测试自动验证。==用合成数据训练出的模型，修复效果和用 SWE-Gym 这类人工整理的 GitHub 数据训练的相当==；预印本中报告，在 SWE-Bench Verified 上解决率 22.2%，人工数据为 18.2%。

![SVRC 论文题头](assets/headers/think-like-human.png)

### Think Like Human Developers: Harnessing Community Knowledge for Structured Code Reasoning
Chengran Yang, Zhensu Sun, Hong Jin Kang, Jieke Shi, David Lo | Singapore Management University, University of Sydney
提高代码推理能力需要高质量的推理数据，强化学习成本高，大模型自己合成的推理链又容易出错。SVRC 换了一个来源：从开发者社区的问答讨论中挖掘推理过程，按软件开发生命周期的步骤重新组织、补全和校验，得到结构化的推理链。用 12444 条这样的样本微调出 CodeThinker，==在 LiveCodeBench 中等难度题上 pass@1 比基座模型高 42.86%，比 GPT-4o 高 115.86%==。

![SEAlign 论文题头](assets/headers/sealign.png)

### SEAlign: Alignment Training for Software Engineering Agent
Kechi Zhang, Huangzhao Zhang, Ge Li, Jinliang You, Jia Li, Yunfei Zhao, Zhi Jin | Peking University
现有的后训练方法擅长让模型做竞赛题，放到真实软件工程任务里却不够用，作者把基础模型直接放进 Agent 里跑 SWE-Bench，==只能解决 3.7% 的问题==。SEAlign 利用软件工程流程本身的特点，以高质量的工作流程步骤为参照；在多步决策过程中用蒙特卡洛树搜索做细粒度对齐，再针对关键动作做偏好优化。作者还基于它搭了一个 Agent 开发平台，自动做出了几个小应用。14B 参数的模型在 SWE-Bench-Lite 和 SWE-Bench Verified 上分别达到 17.7% 和 21.8%。

![ES-CodeGen 论文题头](assets/headers/ethically-sourced.png)

### What Makes Code Generation Ethically Sourced?
Zhuolin Xu, Chenglin Li, Qiushi Li, Shin Hwei Tan | Concordia University
语音合成、图像生成已经在讨论"合乎伦理的来源"，代码生成还没有。作者提出 ES-CodeGen 的概念，指从数据收集到上线后的整个模型开发过程都要符合伦理和可持续的做法，涵盖许可证不清、隐私、公平、能耗等问题。作者读了 803 篇论文，筛出 71 篇相关的，归纳出 10 个初始维度；==又调查了 32 位从业者，其中 6 位曾在 GitHub 上提 issue，要求把自己的代码从 The Stack 训练集里移除==。最终形成 11 个维度，新增的一个是代码质量。

## AIENG|AI 辅助开发与 AI 系统质量（4 篇）

![HoarePrompt 论文题头](assets/headers/hoareprompt.png)

### HoarePrompt: Structural Reasoning About Program Correctness in Natural Language
Dimitrios Stamatios Bouras, Yihan Dai, Tairan Wang, Yingfei Xiong, Sergey Mechtaev | Peking University, University College London
需求通常用自然语言写，判断程序是否满足这样的需求很难，作者发现大模型直接做这件事效果很差，连明显的 bug 都常常漏掉。HoarePrompt 把程序验证的思想搬到自然语言上：借鉴最强后条件演算，让大模型一步步用自然语言描述程序在各个位置可能处于的状态；遇到循环，用少样本驱动的 k 归纳法处理。==判断正确性的 MCC 比直接用零样本思维链提升 61%，比靠大模型生成测试来判断的方法提升 106%==，其中归纳推理机制贡献了 26%。

![TypeUp 论文题头](assets/headers/jit-type-annotation.png)

### Automating Just-In-Time Python Type Annotation Updating
Zhipeng Xue, Zhipeng Gao, Xing Hu, Jingyuan Chen, Xin Xia, Shanping Li | Zhejiang University
Python 项目越来越多地加类型注解，但改代码时注解常常忘了跟着改，过时的注解会误导开发者，甚至埋下 bug。作者提出"即时类型注解更新"任务：在代码改动的同时自动更新注解，并给出基于大模型的方法 TypeUp。==效果比最先进的类型推断方法 TypeGen 高 41.9%；提交给开源项目的 25 个注解更新中，20 个已被开发者确认==。

![UniCoR 论文题头](assets/headers/unicor.png)

### UniCoR: Modality Collaboration for Robust Cross-Language Hybrid Code Retrieval
Yang Yang, Li Kuang, Jiakun Liu, Zhongxin Liu, Yingjie Xia, David Lo | Central South University, Harbin Institute of Technology, Zhejiang University, Hangzhou Dianzi University, Singapore Management University
用"自然语言描述加代码片段"混合查询来搜代码越来越常见，作者实证发现现有模型有三个短板：语义理解不足、两种输入融合得不好、跨语言泛化差。比如用代码搜代码，==从 Python 搜 Python 的平均 MRR 是 64.2%，从 Python 搜 Java 就掉到 49.82%==。UniCoR 用多视角的监督对比学习加强语义理解和模态融合，再对齐不同语言的表示，MRR 和 MAP 比最好的基线平均分别高 8.64% 和 11.54%。

![深度学习模型修复 论文题头](assets/headers/dl-model-fixing.png)

### A Comprehensive Study of Deep Learning Model Fixing Approaches
Hanmo You, Zan Wang, Zishuo Dong, Luanqi Mo, Jianjun Zhao, Junjie Chen | Tianjin University, Kyushu University
深度学习模型也会出错，已经有不少修复方法。作者在统一的实验设置下，评估了模型级、层级、神经元级三类共 16 种最先进的修复方法，不只看修复效果，还看对鲁棒性、公平性和向后兼容性的影响。==在全部 63 个场景中，只有 11 个场景能在不损失准确率的前提下修复超过 5% 的故障，其中 10 个是模型级方法==；排名前三的结果里 87% 也来自模型级方法，越"精细"的修复方法反而越不占优。

## FORMAL|程序分析与形式化（4 篇）

![SAT vs Linux 论文题头](assets/headers/sat-linux.png)

### Can SAT Solvers Keep Up With the Linux Kernel's Feature Model?
Elias Kuiter, Urs-Benedict Braun, Thomas Thüm, Sebastian Krieter, Gunter Saake | University of Magdeburg, TU Braunschweig
Linux 内核高度可配置，开发者用特征模型记录有哪些配置项、它们之间如何依赖，很多分析都要靠 SAT 求解器在这个模型上计算。内核的复杂度几十年来一直在涨，SAT 求解器的性能也一直在提升，谁跑得更快？作者用历史版本的 Linux 特征模型和历史版本的 SAT 求解器做了对照。==结论是求解器跟不上：即使每年都选最好的求解器，分析也在以每年 10% 的速度变慢，大约每七年耗时翻一倍==；单看某一个求解器，中位数每年变慢 13% 到 29%。

![Accurate Inference of Termination Condit 论文信息](assets/headers/card-accurate-inference-of-termination-condit.png)

### Accurate Inference of Termination Conditions
Biting Huang, Zhilei Han, Fei He | Tsinghua University
程序什么条件下会终止，什么条件下会死循环？这是首个推断精确终止条件的方法：反复找出不会终止的状态并剔除，再用终止性证明器验证当前条件，证明器之间通过多路数据共享相互配合。作者证明了方法的正确性、精确性和相对完备性，还为递归集设计了泛化技术加快收敛。==在 266 个程序上，CondTerm 为 214 个推出了精确的终止条件，比现有最好工具 Acabar 多 86%==；在 96 个不终止的程序上解出 78 个，多 90%。

![Accelerating IC3 Verification by Exploit 论文信息](assets/headers/card-accelerating-ic3-verification-by-exploit.png)

### Accelerating IC3 Verification by Exploiting Unsatisfiable Cores and Satisfying Models
Xinyi Gong, Liangze Yin, Yuhan Li, Ke Kang, Wei Dong, Shanshan Li, Ji Wang | National University of Defense Technology
IC3 是模型检测领域的突破性算法，但它要频繁调用约束求解器，验证复杂程序时开销很大。作者观察到 IC3 里求解的大量约束彼此高度相似，于是建了两个库，分别存下已求出的不可满足核和可满足模型，新的求解请求先拿库里的结果预判，能判就不调求解器。==在复杂样例上，求解器调用次数减少一个数量级（最多减少 90.8%），整体提速 4.35 倍，内存还用得更少==。

![Remediating Superfluous Re-Rendering in 论文信息](assets/headers/card-remediating-superfluous-re-rendering-in.png)

### Remediating Superfluous Re-Rendering in React Applications
Farideh Khalili, Satyajit Gokhale, Alexi Turcotte, Dale Xu, Frank Tip | Northeastern University, Amazon, CISPA, Boston University
React 会自动计算状态变化后需要更新的最小 DOM 改动，但它的语义复杂微妙，开发者经常写出触发多余重渲染的代码，拖慢页面响应。作者归纳了 5 种导致多余重渲染的反模式，设计了检测它们的静态分析和对应的自动重写规则。==调查 7758 个 React 仓库，92.1% 至少存在一种反模式==；应用重构后渲染操作平均减少 33.3%，渲染时间平均减少 20.54%，除一例外都保持了原有行为。

## HUMAN|人与组织（2 篇）

![GenAI 工具使用 论文题头](assets/headers/genai-tool-use.png)

### "Maybe We Need Some More Examples:" Individual and Team Drivers of Developer GenAI Tool Use
Courtney Miller, Rudrajit Choudhuri, Mara Ulloa, Sankeerti Haniyur, Robert DeLine, Margaret-Anne Storey, Emerson Murphy-Hill, Christian Bird, Jenna L. Butler | Carnegie Mellon University, Oregon State University, Northwestern University, Microsoft, University of Victoria
生成式 AI 工具人人能用，开发者的使用程度却差异很大。作者在 27 个团队里各找一名常用者和一名少用者，配对访谈了 54 位开发者。差异主要来自三点：把工具当协作者还是当一个功能，愿意试验还是偏保守，遇到问题时是坚持调整还是很快放弃。==作者提出"生产力压力悖论"：组织期待快速见效，却不投入学习支持，结果恰恰压低了想要的生产力提升==。

!["Making Our Life Less Monotonous" or "Ju 论文信息](assets/headers/card-making-our-life-less-monotonous-or-just.png)

### "Making Our Life Less Monotonous" or "Just Tick Things Off": An Exploratory Multi-Method Study of Toil
Tom Kafoe, Lina Ochoa, Sharath Siravuru, Alexander Serebrenik | Eindhoven University of Technology, ING
谷歌的站点可靠性工程（SRE）把"琐务"（toil）定义为生产运维中手工、重复、可自动化、被动应对、随服务规模增长又不留下长期价值的工作，并主张"琐务越少越好"。作者分析了 61 篇灰色文献，又在荷兰 ING 银行访谈了 11 位工程师，考察不同的人怎么定义琐务、怎么看待它的影响。==消除琐务总体上受欢迎，但也有阻力：成本和复杂度之外，还担心会冲击那些主要靠做琐务工作的员工==。

## TAKEAWAYS|几点判断

#### 12 篇一作来自中国内地

按第一作者单位：中国内地 12 篇（北大 2 篇、天津大学 2 篇，以及浙大、西安交大、南开、清华、国防科大、北理工、中南大学、扬州大学），香港 1 篇（港中文），澳大利亚 2 篇，欧洲 2 篇，美国 2 篇，加拿大、新加坡、越南各 1 篇。==美国一作只有 2 篇==。和同年 ASE（中国内地一作 6 篇、欧洲 7 篇）相比，ICSE 的获奖名单明显向国内团队倾斜。

#### 4 篇在算大模型的账

代码格式化白白占掉 24.5% 的输入 token；大模型服务的尾延迟可以降 41%；静态榜单上相近的两个模型，打比赛胜率差了三倍；提交信息的质量可以交给大模型来评，每条 8 美分。大模型进入工程实践之后，"花多少钱""怎么衡量好坏"本身成了软件工程问题。再加上 3 篇在研究训练数据从哪来，ES-CodeGen 还在问这些数据的来源是否正当。

#### 安全：工具宣称的和实际能做的差距很大

Python SAST 工具在合成数据上表现不错，换成真实 CVE，单个最多检出 40%，8 个合起来也只有三分之二。这和同年 ISSTA 的安卓恶意软件检测重测是同一个结论：评测集决定了分数，真实场景要打折扣。智能网联汽车那篇用漏洞挖掘赛里的 649 个真实可利用漏洞去检验文献中的分类，同样是在用实战数据校正已有认识。

#### 经典问题照样拿奖

SAT 求解器、IC3 模型检测、终止性推断，3 篇纯形式化方法的论文和一篇 React 静态分析一起获奖。SAT 那篇的结论尤其值得记住：求解器几十年的进步，赶不上 Linux 配置复杂度的增长速度。

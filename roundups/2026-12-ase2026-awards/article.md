---
title: ASE 2026 Distinguished Paper 全名单：24 篇获奖，Agent 既是工具也成了被保护的对象
title_en: "ASE 2026 ACM SIGSOFT Distinguished Paper Awards"
kind: roundup
cover_title: ASE 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: ASE 2026
collection: 顶会论文清单
highlights:
- 24篇是软工四会最多
- 两篇在验证漏洞报告
- 4篇在质疑AI写代码
digest: ASE 2026 研究轨共评出 24 篇 Distinguished Paper。按方向整理。最明显的判断：Agent 一边被拿来修 bug、拆微服务、找引入缺陷的提交，一边自己成了要防护的对象；还有 4 篇在质疑 AI 写代码。
---

## LIST INFO|本期说明

【会议】ASE 2026，第 41 届 IEEE/ACM 自动化软件工程国际会议，2026 年 10 月 12 日至 16 日，德国慕尼黑
【奖项】ACM SIGSOFT Distinguished Paper Award，研究轨共 24 篇
【来源】大会没有单独发布获奖名单页，名单以 ASE 2026 研究轨页面上逐篇标注的 "ACM SIGSOFT Distinguished Paper Award" 为准；题头截图、作者与单位取自论文终稿
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

24 篇比较多，下面按研究对象分成七组，每篇写得比较精炼。其中 7 篇只在 ACM 数字图书馆提供全文，配图为按论文信息排版的示意。

赶时间的话，可以先看这几篇：做 Agent 安全的看 **COMA**（攻击提示词压缩器，让 Agent 丢掉安全护栏）和 **RefineAct**（运行时校验 Agent 的每个动作）；做漏洞挖掘的看 **CtxFuzz** 和 **SmartPoC**；想看 Agent 有多能打的看 **找引入缺陷的提交**那篇（一步跨过 SZZ 二十年的进步）。

## AGENTSEC|Agent 安全与漏洞验证（4 篇）

![When Compression Becomes an Attack Surfa 论文信息](assets/headers/card-when-compression-becomes-an-attack-surfa.png)

### When Compression Becomes an Attack Surface: Black-Box Attacks on Prompt-Compressed LLM Agents
Zesen Liu, Zhixiang Zhang, Yuchong Xie, Dongdong She | Hong Kong University of Science and Technology, Fudan University
为了省钱提速，越来越多 Agent 在把输入交给大模型之前先做提示词压缩，压缩器决定了模型最终能看到什么。作者指出，==当可信输入和不可信输入共享同一个压缩预算时，攻击者只要扰动不可信的那部分，就能让压缩器把任务关键的证据或安全护栏删掉==。和提示注入、越狱不同，它打的是压缩器而不是大模型，扰动本身甚至不需要包含有意义的指令，也不需要在压缩后保留下来。作者把这类漏洞定义为"对抗性信息丢失"，提出迁移式黑盒攻击 COMA：在 3 类任务、6 种压缩器上平均攻击成功率 0.71，而最强的非压缩基线只有 0.21。把可信和不可信输入分开压缩，能明显提高鲁棒性。

![RefineAct 论文题头](assets/headers/refineact.png)

### RefineAct: Automatic Runtime Verification of LLM Agent Actions
Fraol Batole, Foutse Khomh, Hridesh Rajan | Tulane University, Polytechnique Montréal
会调用工具的 Agent 一旦偏离用户意图，可能删掉关键文件、泄露隐私、执行不可信代码，而且往往不可逆。传统软件有测试和契约来规定"应该怎样"，Agent 却没有任何规格说明可以在动作执行前拿来对照。RefineAct 从用户的自然语言指令自动推出一份任务专属的规格：先把意图翻译成 Prolog 谓词，刻画目标和安全要求；再细化成带前置、后置条件的行动计划和高风险动作模式；最后在运行时拦截 Agent 提出的每个动作，检查是否符合规格。==在 ToolEmu 的 144 个任务上，失败发生率从 77% 降到 39%==，任务质量评分从 1.0 提到 1.9（满分 3）。

![SmartPoC 论文题头](assets/headers/smartpoc.png)

### SmartPoC: Validating Smart Contract Vulnerability Findings through PoC Generation and Execution
Longfei Chen, Ruibin Yan, Taiyu Wong, Yiyang Chen, Jialai Wang, Chao Zhang | Tsinghua University, People's Public Security University of China, National University of Singapore
智能合约审计大量依赖静态分析，产出的是格式各异的漏洞报告，而不是能直接运行的概念验证（PoC），验证全靠人工。SmartPoC 把审计报告变成可执行的 PoC 并自动判定能否利用：先从每条报告里切出相关函数，去掉噪声；再让大模型在"生成、修复、执行"的循环里合成 PoC；最后用差分验证判断漏洞是否真的被触发。==在两个基准上确认漏洞的精确率超过 98%，召回率约 85%==；对 Etherscan 上的 545 条审计发现，确认了 64 个真实漏洞，平均每条成本 0.03 美元。

![CtxFuzz 论文题头](assets/headers/ctxfuzz.png)

### CtxFuzz: Context-Aware Directed Fuzzing via Runtime Fuzzer-Agent Cooperation
Jiho Kim, Dongkwan Kim, HyungSeok Han, Youngjoon Kim, Soyeon Park, Sangwoo Ji, Joshua Wang, Dae R. Jeong, Taesoo Kim | Georgia Institute of Technology, Microsoft, Samsung Electronics, Seoul National University
自动化工具产出漏洞报告的速度前所未有，但把报告变成确认的漏洞触发样例仍然很难：定向模糊测试只认一个目标位置，读不懂报告里的上下文；大模型读得懂，却常常找不到真正的触发机制。CtxFuzz 让 Agent 和模糊器在整个过程中持续交换信息：模糊器提供执行上下文（试过什么输入、程序怎么反应），Agent 提供语义上下文（对触发条件的假设、失败原因、有针对性的变异）。==在 AIxCC 决赛的 62 个目标上触发了 61 个，其中 29 个是现有最强的定向模糊器都到不了的==；在真实漏洞报告验证中还发现了两个 0day。

## FUZZ|模糊测试（3 篇）

![KQFuzz 论文题头](assets/headers/kqfuzz.png)

### KQFuzz: Knowledge-Guided Fuzzing for Quantum Libraries via Large Language Models
Fuyuan Xia, Qixin Zhang, Chenhao Ying, Haojin Zhu, Shuai Wang, Yuan Luo, Pingchuan Ma, Yuxuan Du | Shanghai Jiao Tong University, Nanyang Technological University, HKUST, Zhejiang University of Technology
量子计算库的正确性越来越关键，已有的大模型模糊测试方法不够灵活、效率也低。KQFuzz 把代码库知识注入提示词，生成高质量的量子种子程序，再配合适应度评估和两级变异去探索复杂路径。在 Qiskit、PennyLane、Cirq 上覆盖率比现有最好方法最多高 18.44%，==发现 13 个 bug，全部被确认，12 个已修复==。

![Hybrid Fuzzing in Input Generation Logic 论文信息](assets/headers/card-hybrid-fuzzing-in-input-generation-logic.png)

### Hybrid Fuzzing in Input Generation Logic
Siwei Wei, Shihao Zhu, Ruijie Meng, Yan Cai | Institute of Software CAS, CISPA
混合模糊测试用约束求解提高语义多样性，但求解出的输入回到队列里被逐字节变异，校验和、跨字段依赖一破坏就被程序早早拒绝；基于生成器的模糊测试能保证语法正确，语义多样性却受限于固定的生成器。这篇把混合模糊测试搬进"输入生成逻辑"里：对生成器程序本身做求解和演化。实现的 GenEvo 用一个本地中等规模的大模型，==分支覆盖率平均比各类对比模糊器高 98.3%，发现 25 个此前未知的漏洞==。

![Learning the Lexical Structure of Black- 论文信息](assets/headers/card-learning-the-lexical-structure-of-black.png)

### Learning the Lexical Structure of Black-Box Systems by Parsing Systematic String Edit Mutations
Moeketsi Raselimo, Lars Grunske, Bernd Fischer | Humboldt University of Berlin, Stellenbosch University
只给一批合法输入样例，能不能学出一个黑盒系统的词法结构？作者把系统当作判定器：对样例做系统性的字符串编辑变异，反复询问系统接不接受，再从回答中归纳出词法单元。在 TinyC、JSON、Zig、C 等多种语言上，学到的词法单元和真实词法分析器的大多相同，不一致的部分平均只影响 0 到约 15% 的字符；学到的词法单元还能当作精确的测试判定，用来发现系统偏离语言规范的地方。

## AGENTDEV|Agent 与大模型做工程（5 篇）

![LLM-Based Agents for Identifying Bug-Introducing Commits 论文题头](assets/headers/agents-szz.png)

### LLM-Based Agents for Identifying Bug-Introducing Commits
Niklas Risse, Marcel Böhme | MPI-SP, CISPA
从修复提交反推"是哪次提交引入了这个 bug"，奠基工作是 2005 年的 SZZ，它刚拿到 2026 年 ACM SIGSOFT 影响力奖。但二十年过去，2025 年最好的方法在最常用的 Linux 内核数据集上也只比 SZZ 高 10 个百分点的 F1。作者用一个简单的 Agent 工作流在候选提交里搜索，==把 F1 从 0.64 提到 0.81，这一步比 SZZ 之后二十年的全部进步（0.54 到 0.64）还大==。原因也找到了：Agent 会从修复提交的 diff 和说明里提炼出短小的、可以直接 grep 的模式，用它高效检索。

![AgentExecutor 论文题头](assets/headers/agentexecutor.png)

### AgentExecutor: Partial Code Execution via Agentic Context Generation
Junkai Chen, Chengran Yang, Xing Hu, Zhenhao Li, Xin Xia, David Lo | Singapore Management University, Zhejiang University, York University
动态分析需要把代码跑起来，可随手摘出来的代码片段常常缺上下文、缺依赖，根本跑不了。AgentExecutor 用多 Agent 分三步解决：准备执行环境、动态探索并迭代修补、用程序合成演化出可执行的前缀；Agent 可以自己创建资源文件、解决环境配置。覆盖率最高达 94% 和 90%，比 Treefix 高 19.9 和 13.8 个百分点，执行时间最多减少 80.3%，成本最多减少 56.6%。

![MicroAgent 论文题头](assets/headers/microagent.png)

### MicroAgent: Context-Augmented Multi-agent Framework for Automatic Microservice Decomposition
Zishan Su, Junjie Huang, Shiwen Shan, Xingyan Chen, Hui Zeng, Yuxin Su, Yanlin Wang, Michael R. Lyu | The Chinese University of Hong Kong, Sun Yat-sen University
把单体应用拆成微服务，人工做费时费力，自动方法抓不住语义，直接丢给大模型又会忽略上下文和设计原则。MicroAgent 把拆分过程分成五个子任务，各交给一个专门的 Agent，并为每个 Agent 提供多粒度的上下文。在 10 个 Java Web 应用上，平均拆分准确率 89.2%，比现有最好方法高 24.6%。

![A11YRepair 论文题头](assets/headers/a11yrepair.png)

### A11YRepair: Bridging Web Accessibility Barriers via Knowledge-Enhanced Divide-and-Conquer Repair
Kai Huang, Ling Zhu, Jian Zhang, Xiaofei Xie, Chunyang Chen | Technical University of Munich, Nanyang Technological University, Singapore Management University
网页无障碍问题的工具大多只管检测、不管修复，而现有自动修复系统面对它表现很差：一个页面往往有多处结构相关的违规，需要跨文件协同修改。A11YRepair 先把需要协同修改的违规聚成一簇，再结合无障碍规范（WCAG）分而治之地修复。作者构建了 60 个真实 Web 项目的基准，==生成的补丁已被 Google、微软、Facebook、IBM、Kubernetes、Docker、阿里巴巴等的项目合并==。

![TDRepro 论文题头](assets/headers/tdrepro.png)

### TDRepro: A Neurosymbolic Approach to Reproducing Timing-Dependent Flaky Test Failures
Shanto Rahman, Talank Baral, August Shi, Wing Lam | The University of Texas at Austin, George Mason University
时序相关的不稳定测试，失败取决于罕见的线程交错，跑很多次也未必复现。TDRepro 先找出和其他方法并发执行的方法，按代码与失败日志的嵌入相似度排序，再让大模型在排名靠前的方法里挑插入延迟的位置。在 82 个这类测试上，复现出的失败比 FlakeRake 多一倍，用时是反复重跑的 1/1482、FlakeRake 的 1/10。

## AICODE|AI 写的代码，人怎么看（5 篇）

![Same Scrutiny, More Time 论文题头](assets/headers/same-scrutiny.png)

### Same Scrutiny, More Time: Eye Tracking Insights into Reviewing LLM-Labelled Code
Ranim Khojah, Francisco Gomes de Oliveira Neto, Mazen Mohamad, Julian Frattini, Philipp Leitner | Chalmers University of Technology and University of Gothenburg, RISE
代码被标上"大模型生成"，评审者会更仔细吗？作者用"绿野仙踪"式实验加眼动追踪研究了 32 名工程师。结果是：==审查的彻底程度没有变化，但在标了"大模型生成"的代码上，注视时间最多多出 60%==，说明标签本身就在影响注意力；有人还会改用一套专门的标准去评判这类代码。

![Fragmented Markers, Mixed Results 论文题头](assets/headers/fragmented-markers.png)

### Fragmented Markers, Mixed Results: A Systematic Review of AI Coding Assistants and Developer Productivity
Annemarie Wittig, Alina Mailach, Norbert Siegmund | Leipzig University
AI 编程助手到底让开发者效率提高了多少？研究不少，但没法比较。这篇系统综述发现，文献里一共用了 ==187 种不同的效率衡量指标，而单篇研究通常只用其中 5 种==；正面效果在主观感受类的结论里更强，在客观统计类的结论里更弱。

![RealAIGC 论文信息](assets/headers/card-realaigc-towards-more-realistic-evaluati.png)

### RealAIGC: Towards More Realistic Evaluation of AI-Generated Code Detection in Real-World Code Repository
Wentao Chen, Yufei Chen, Huiqun Yu, Guisheng Fan, Kaiwen Zhi, Peite Guo, Jianyuan Yu | East China University of Science and Technology
编程 Agent 写的代码正在大量进入开源项目，检测 AI 生成代码对社区治理越来越重要，但现有基准和真实开发流程脱节。RealAIGC 从 GitHub 的真实开发历史构建，包含 5 种编程 Agent 提交的 PR 和人写的代码，覆盖 8 种语言、400 多万个函数，支持仓库、PR、提交、文件、函数五个粒度。评估了 28 种检测方法：==有监督方法只在小规模、单一语言的仓库里表现好，没有一种能泛化，在提交和 PR 粒度上全都很弱==。

![Clarity Is Not Assumed 论文题头](assets/headers/clarity-orchid.png)

### Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements
Di Yang, Xinou Xie, Xiuwen Yang, Ming Hu, Yihao Huang, Yueling Zhang, Weikai Miao, Ting Su, Chengcheng Wan, Geguang Pu | East China Normal University, Shanghai Innovation Institute
真实需求总是有歧义的，而代码生成基准几乎都假设需求清晰。作者构建了 Orchid，1304 个函数级任务，覆盖词汇、句法、语义、模糊四类歧义，做了首个系统研究。结论：歧义会让所有被测模型的表现下降，==而且越先进的模型下降得越多==。

![On the Reliability of Code Comprehension Proxies 论文题头](assets/headers/comprehension-proxies.png)

### On the Reliability of Code Comprehension Proxies
Erfan Arvan, Nadeeshan De Silva, Oscar Chaparro, Martin Kellogg | New Jersey Institute of Technology, William & Mary
代码可理解性研究常用各种"代理指标"，比如学生的打分或对输入输出问题的回答，但这些指标本身靠不靠谱没人验证过。作者先借用医学和国家安全预测里常用的德尔菲专家共识法，让 5 名职业工程师给 8 段代码排出可理解性的"标准答案"，再让 44 名学生做理解任务、测出 14 种代理指标。结论：输入输出类问题和作答时间最可靠，语法类问题不可靠。

## PERF|性能与配置（3 篇）

![Stop When It Matters 论文信息](assets/headers/card-stop-when-it-matters-detectability-guide.png)

### Stop When It Matters: Detectability-Guided Microbenchmarking for Performance Regression Testing
Zongxiong Chen, Derui Zhu, Jinfu Chen, Kundi Yao, Alexander Pretschner, Weiyi Shang, Manfred Hauswirth, Sonja Schimmler | Fraunhofer FOKUS, TU Berlin, Rochester Institute of Technology, Wuhan University, Ontario Tech University, TU Munich, University of Waterloo
持续集成里的性能微基准很贵。作者把"跑多少次"重新表述为最小可检测效应问题：设两个阈值，低于下限的变慢可以忽略，高于上限的必须抓住；运行中不断重估样本量，统计分辨率够了就提前停，确定达不到就及时放弃。在 1702 个微基准上，执行时间最多减少 93%，误报率和检测功效都符合设定目标。

![Less Is More 论文题头](assets/headers/less-is-more-mftune.png)

### Less Is More: Tuning Configurable Systems with Imperfect Fidelity
Yulong Ye, Miqing Li, Tao Chen | University of Birmingham
可配置系统调参，每测一次配置都很贵。作者发现"少即是多"：先在一个相似但便宜得多的"低保真"环境里部分调优，再把好结果作为种子带回真实环境，预算利用率高得多。MFTune 在超过一万种低保真设置里主动搜索合适的那个。和 10 种最先进调参器对比，在 83.33% 的情况下更好，最多提升 19.34%，实验累计运行 19 个月。

![Discovering Performance Archetypes 论文题头](assets/headers/performance-archetypes.png)

### Discovering Performance Archetypes: Critical-Path-Aware Pattern Analysis and Regression Detection
Kaveh Shahedi, Heng Li, Maxime Lamothe, Foutse Khomh | Polytechnique Montréal
在 SQLite、OpenSSL、FFmpeg、cURL 等 6 个 C/C++ 程序上，作者先证实==静态复杂度指标只能解释关键路径执行时间 10.4% 的方差==。于是结合静态特征、动态执行轨迹和内核级资源数据，分析了近 8 万条关键执行路径，归纳出 13 种跨应用反复出现的"性能原型"，其中 3 种通用原型覆盖 56.4% 的路径；据此做性能回归检测，F1 达到 0.867。

## OTHER|其他方向（4 篇）

![An Empirical Study of Data Access Practi 论文信息](assets/headers/card-an-empirical-study-of-data-access-practi.png)

### An Empirical Study of Data Access Practice in Android AR Apps to Understand User Privacy Risks
Sabbir Hussain Meraj, Long Trac, Xiaoyin Wang, Xusheng Xiao, Wei Wang | University of Texas at San Antonio, Arizona State University
增强现实应用要持续使用摄像头，接触人脸和周围环境等敏感数据。作者开发了针对 AR 核心组件（锚点和可追踪对象）的静态分析，研究了 179 个安卓 AR 应用：==发现 58 处未披露的敏感数据访问和 82 处违反最小权限原则的情况==，很多是通过不受限制的 SDK 接口拿到了超出功能所需的数据。

![MiniPoly 论文题头](assets/headers/minipoly.png)

### MiniPoly: Automatic Extraction of Efficient JavaScript Polyfill from Language Specification
Jungwoong Kim, Youngmin Cho, Jihyeok Park | Korea University
polyfill 是给旧环境补上新 JavaScript 内置 API 的实现，业界一直手写，经常和语言规范 ECMA-262 不一致。MiniPoly 是首个直接从规范自动提取正确且高效 polyfill 的编译框架：静态分析规范里的控制流表示并翻译成等价 JavaScript，再用重写规则把规范里的低效算法换成高效实现。它为 ES2025 的 89 个内置 API 生成了 polyfill，规范符合度高于业界常用的 core-js 和 es-shims。

![NBTest 论文题头](assets/headers/nbtest.png)

### Automated Assertion Generation and Regression Testing for Machine Learning Notebooks
Yingao (Elaine) Yao, Vedant Nimje, Varun Viswanath, Saikat Dutta | Cornell University, Dwarkadas J Sanghvi College of Engineering, Veermata Jijabai Technological Institute
数据科学家用 Jupyter Notebook 做实验，但几乎没有测试，不崩溃的"静默回归"经常没人发现。作者提出首个面向机器学习 Notebook 的断言生成方法 NBTestGen 和回归测试框架 NBTest：在 585 个 Kaggle Notebook 上生成 21542 条断言，杀死 72.21% 的机器学习相关变异体，能发现 69.68% 的历史回归。SHAP 已经把 NBTest 接入了自己的持续集成。

![Towards Verifiable Fairness Testing 论文信息](assets/headers/card-towards-verifiable-fairness-testing-audi.png)

### Towards Verifiable Fairness Testing: Auditable Coverage over Data-Supported Input Domains
Yingqian Guo, Wentian Zhao, Tian Song | Beijing Institute of Technology
教育、招聘、信贷等场景里的黑盒模型需要可审计的公平性测试，但现有方法说不清哪些合理区域测过、哪些没测。作者从参考数据构造出合理的输入区域，切成有限个覆盖单元，由调度器分配测试并明确记录测过和没测过的区域，让"测得够不够"变得可复现、可验证。

## TAKEAWAYS|几点判断

#### 24 篇，Agent 两头都占了

Agent 一边是工具：找引入缺陷的提交、拆微服务、让代码片段跑起来、和模糊器配合验证漏洞；一边成了被保护的对象：COMA 攻击 Agent 的提示词压缩环节，RefineAct 在运行时校验 Agent 的每个动作。==找引入缺陷提交那篇最能说明问题：一个简单的 Agent 工作流，一步就跨过了 SZZ 之后二十年的全部进步==。

#### 漏洞报告太多，验证成了瓶颈

SmartPoC 把智能合约审计报告变成可执行的 PoC，CtxFuzz 把漏洞报告变成确认的触发样例。两篇的出发点一样：自动化工具产出漏洞报告的速度远超人能核实的速度，下一步的价值在于"证明它是真的"。CtxFuzz 用的正是 AIxCC 决赛的目标。

#### 4 篇在质疑 AI 写代码

标了"AI 生成"的代码评审者看得更久但没更仔细；AI 编程助手的效率研究用了 187 种互不兼容的指标；检测 AI 生成代码的方法在真实仓库里全都泛化不了；需求一有歧义，越强的模型掉得越多。再加上同年 FSE 的 vibe coding 获奖论文，软件工程界对 AI 编程的态度明显从"能做多少"转向"到底靠不靠谱"。

#### 国内一作 6 篇，欧洲 7 篇

按第一作者单位：欧洲 7 篇（德国 5 篇、瑞典和英国各 1 篇），美国 6 篇，中国内地 6 篇（清华、上海交大、华东理工、华东师大、中科院软件所、北京理工），香港 2 篇（港中文、港科大），韩国、新加坡、加拿大各 1 篇。

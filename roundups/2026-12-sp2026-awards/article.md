---
title: IEEE S&P 2026 Distinguished Paper 全名单：14 篇获奖，一半在打硬件，GPU 成了新战场
title_en: "IEEE S&P 2026 Distinguished Paper Awards"
kind: roundup
cover_title: IEEE S&P 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: IEEE S&P 2026
collection: 顶会论文清单
highlights:
- 14篇里7篇在打硬件
- GPU成了新战场
- 苹果AMD英伟达都被拆
digest: IEEE S&P 2026 共评出 14 篇 Distinguished Paper。最明显的判断：一半在打硬件，从 DDR5、GPU 到 AMD 机密计算；AI 两篇都不碰模型本身，研究的是编译器和真实 SOC。
---

## LIST INFO|本期说明

【会议】IEEE S&P 2026，第 47 届 IEEE 安全与隐私研讨会，2026 年 5 月 18 日至 20 日，美国旧金山
【奖项】Distinguished Paper Award，共 14 篇，是今年 S&P 唯一的论文奖项
【来源】获奖名单以 sp2026.ieee-security.org 的 Award Papers 页面和开幕式官方幻灯片为准；题头截图取自论文，Nebula 和 Weighted Batched Threshold Encryption 两篇未能取得全文，配图为按论文信息排版的示意
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

开幕式上公布了评选过程：由各位 Associate Chair 组成评奖委员会，先提名 28 篇候选，每人手里 50 分投票，程序委员会主席不提名也不投票；最终 13 篇脱颖而出，不到投稿量的 1%。==第 14 篇比较特殊：它去年就被录用并投票选为 Distinguished Paper，因为漏洞披露和补丁的原因推迟到今年发表==，也就是下面的 Enter, Exit, Page Fault, Leak。

![S&P 2026 开幕式公布的评选说明](assets/slides/40.png)


下面按研究对象分组，每篇先放论文题头，再说它做了什么。赶时间的话，可以先看这几篇：做 AI 安全的看 **Your Compiler is Backdooring Your Model**（官方编译器自己把后门编进模型）；做系统安全的看 **GPUBreach** 和 **Phoenix**（Rowhammer 分别在 GPU 和 DDR5 上拿到 root）；关心大厂隐私承诺的看苹果差分隐私审计。

## HARDWARE|硬件与微架构（7 篇）

![Enter, Exit, Page Fault, Leak 论文题头](assets/headers/enter-exit-leak.png)

### Enter, Exit, Page Fault, Leak: Testing Isolation Boundaries for Microarchitectural Leaks
Oleksii Oleksenko, Flavien Solt, Cédric Fournet, Jana Hofmann, Boris Köpf, Stavros Volos | Microsoft Azure Research, ETH Zurich
虚拟机、内核、进程之间的隔离，CPU 在架构层面是保证的，但 Meltdown、Foreshadow 这类微架构侧信道一直绕开它，软件只能出一个补一个。这篇来自微软的工作把"被动打补丁"换成"主动做压力测试"：扩展基于模型的关系测试方法，设计了多安全域的测试用例生成器和执行沙箱，用泄漏模型描述"本该泄露什么"，再找出超出预期的跨域泄漏。在 6 款 x86-64 CPU 上跑了 88 个机器日、数十亿次硬件测量，==发现 4 个新的跨域泄漏，整个测试只有 2 次误报==；AMD 为此发布了 4 个 CVE。这就是那篇因为漏洞披露推迟一年发表的论文。

![Phoenix 论文题头](assets/headers/phoenix.png)

### Phoenix: Rowhammer Attacks on DDR5 with Self-Correcting Synchronization
Diego Meyer, Patrick Jattke, Michele Marazzi, Salman Qazi, Daniel Moghimi, Kaveh Razavi | ETH Zurich, Google
DDR5 在实际使用中对 Rowhammer 抵抗力明显更强，原因是芯片内部部署了更复杂的目标行刷新（TRR）机制。作者首次逆向了 DDR5 的 TRR，发现它的"盲区"比 DDR4 少得多，而且分散在许多个刷新周期里，有效的攻击模式必须精确跟踪上千次刷新，现有技术做不到。Phoenix 的办法是在攻击中检测到漏掉的刷新就自动校正节奏。结果是==测试的 15 款 DDR5 内存全部出现比特翻转==，并做出了首个 DDR5 上的 Rowhammer 提权利用：在默认设置的普通 DDR5 机器上，最快 109 秒拿到 root。作者的结论是，按行计数激活次数这类有原理保证的防护已经不可回避。

![GPUBreach 论文题头](assets/headers/gpubreach.png)

### GPUBreach: Privilege Escalation Attacks on GPUs using Rowhammer
Chris S. Lin, Yuqin Yan, Guozhen Ding, Joyce Qu, Joseph Zhu, David Lie, Gururaj Saileshwar | University of Toronto
NVIDIA 显卡的 GDDR 显存也会被 Rowhammer 翻转比特，但以往的 GPU 攻击只能随机翻转模型权重之类的数据，降低准确率，远不如 CPU 上能提权的攻击。GPUBreach 证明 GPU 上的 Rowhammer 同样可以提权：利用 GPU 页表的管理方式，判断新页表何时、在哪分配，再精准翻转显存里的页表项，==让一个普通用户的 CUDA 程序读写其他进程甚至其他租户的显存==。作者据此泄露了 cuPQC 库里的密钥，还篡改 cuBLAS 的 GPU 汇编，只改一个分支就能把模型准确率从最高 80% 打到 0%。更进一步，GPU 侧的提权可以延伸到 CPU 侧，绕过 IOMMU，拿到整机 root，即使不在多租户环境下也成立。

![Demystifying and Exploiting ASLR on NVIDIA GPUs 论文题头](assets/headers/gpu-aslr.png)

### Demystifying and Exploiting ASLR on NVIDIA GPUs
Ruofan Zhu, Ganhao Chen, Wenbo Shen, Lyuye Zhang, Dakun Shen, Rui Chang, Yanan Guo | Zhejiang University, Nanyang Technological University, University of Rochester
CPU 上的地址空间随机化（ASLR）被研究得很透，GPU 上的却几乎没人系统看过。这是对 NVIDIA GPU ASLR 的首次全面研究：作者提出两种技术大规模收集随机化后的 GPU 地址，画出细粒度的 GPU 内存布局，再用熵来量化随机化强度。发现包括：==GPU 堆根本没有随机化；GPU 区域和 CPU 区域的随机偏移相互关联==，比如 glibc 和 GPU 区域之间的偏移差只剩 7 比特熵，这同时削弱了 GPU 和 CPU 两边的 ASLR。NVIDIA 已确认这些问题，其中一个隐藏栈帧泄露 GPU 地址的问题在 570 版驱动中修复。作者还演示了如何从 GPU 一侧推出 CPU 的 ASLR 偏移。

![BreakFAST 论文题头](assets/headers/breakfast.png)

### BreakFAST: Confused Deputy Attack on Infinity Fabric to Break AMD SEV-SNP
Philipp Giersfeld, Benedict Schlüter, Shweta Shinde | ETH Zurich
SEV-SNP 是 AMD 的机密计算方案，让云上的虚拟机连宿主机的虚拟机监控器都不必信任，安全性依赖一个可信协处理器 PSP。作者发现虚拟机监控器可以改写内部设备（比如管电源的 SMU）的地址映射，而这会影响 PSP 访问内存时走哪条路，于是能实施"混淆代理"攻击：骗 PSP 替攻击者往内部设备的地址范围写入指定值。为了知道往哪写、写什么，他们逆向了一个没有文档的内部设备 FASTREG。两者结合，==借 PSP 之手关掉 IOMMU 的 SEV-SNP 保护，进而伪造远程证明、对生产环境的机密虚拟机开启调试模式==。在 Zen 4 和 Zen 5 上，攻击成功率 100%，耗时 1 到 25 毫秒。AMD 已确认并分配两个 CVE。这篇论文的旧标题是 FASTION。

![TREVEX 论文题头](assets/headers/trevex.png)

### TREVEX: A Black-Box Detection Framework For Data-Flow Transient Execution Vulnerabilities
Daniel Weber, Fabian Thomas, Leon Trampert, Ruiyi Zhang, Michael Schwarz | CISPA Helmholtz Center for Information Security
Meltdown、Spectre 之后，瞬态执行漏洞大多还是人工挖出来的；已有的自动化方法要么只找已知变种，要么需要 RTL 设计、泄漏契约或指令集模拟器。TREVEX 是一个芯片流片后的黑盒检测框架，不需要这些前提，直接检测不同执行上下文之间任何意料之外的瞬态数据流。在 Intel、AMD、兆芯的 20 种微架构上，==它发现了影响 AMD CPU 的新攻击 FP-DSS，非特权攻击者甚至恶意网页都能借此跨安全域泄露数据==，包括操作系统的数据；还发现了 AMD 上 FPVI 的新变种，以及兆芯 CPU 同样受 FPVI 影响。这篇同时拿到了今年的 Distinguished Artifact Award。

![Goldilocks 论文题头](assets/headers/goldilocks.png)

### Goldilocks and the Three P-States: Mitigating Hertzbleed with Formal Leakage Guarantees
Inwhan Chun, Christine Guo, Riccardo Paccagnella | Carnegie Mellon University, Princeton University
Hertzbleed 是一类远程计时攻击：处理器碰到功耗或温度上限开始降频时，CPU 频率乃至程序运行时间会随功耗变化，于是能泄露原本被认为计时分析碰不到的秘密。现有的缓解办法（掩码、换密钥、加噪声、关睿频）没有一个能同时做到通用、低开销、可证明安全。Goldilocks 把 Hertzbleed 当成一个信息论信道，通过约束降频发生的时机和方式来限制这个信道能传多少信息，频率保持在对每台机器、每种负载"刚刚好"的水平。==最坏情况下的泄漏量从随执行时间线性增长，降到最低对数增长==，不用改应用软件就能部署在现有处理器上，平均性能损失约 2%。这是 7 篇硬件获奖里唯一一篇做防御的。

## AI|AI 系统（2 篇）

![Your Compiler is Backdooring Your Model 论文题头](assets/headers/compiler-backdoor.png)

### Your Compiler is Backdooring Your Model: Understanding and Exploiting Compilation Inconsistency Vulnerabilities in Deep Learning Compilers
Simin Chen, Jinjun Peng, Yixin He, Junfeng Yang, Baishakhi Ray | Columbia University, University of Southern California
模型部署前通常要经过深度学习编译器优化。这篇问了一个问题：官方的、没被篡改的编译器，会不会在编译时改变模型的行为，甚至引入后门？攻击场景下，作者构造了一个"干净"的模型，触发器对它没有任何作用，4 个最先进的后门检测器也查不出来；==但经过编译之后，它变成了带后门的模型，触发输入下攻击成功率 100%，正常输入上和编译前的预测 100% 一致==。实验覆盖 6 个模型、3 个商用编译器、2 种硬件平台，换编译器、换硬件、换浮点设置都成立。更值得警惕的是非攻击场景：对 Hugging Face 下载量前 100 的模型（其中一个下载量超过 2.2 亿），作者用梯度引导的方法在 31 个模型里找到了天然存在的触发器。编译器本身就是模型供应链里被忽视的一环。

![LLMs in the SOC 论文题头](assets/headers/llms-in-soc.png)

### LLMs in the SOC: An Empirical Study of Human-AI Collaboration in Security Operations Centres
Ronal Singh, Shahroz Tariq, Fatemeh Jalalvand, Mohan Baruwal Chhetri, Surya Nepal, Cecile Paris, Martin Lochner | CSIRO Data61, eSentire
安全运营中心（SOC）的分析师到底怎么用大模型？作者做了一项为期 10 个月的纵向研究，分析了 45 名 SOC 分析师提出的 3090 条真实查询。==分析师把大模型当成随叫随到的"理解助手"，用来解读命令行这类底层遥测数据、润色技术沟通，而不是让它做高风险的判断，决策权始终在人手里==。交互大多只有 1 到 3 轮；93% 的查询能对应到美国 NICE 网络安全能力框架中的具体能力。使用模式也在变化：从偶尔试试，变成一部分分析师的日常固定工具。结论是大模型在 SOC 里是增强而不是替代。

## PRIVACY|隐私与通信（2 篇）

![Auditing Apple's DifferentialPrivacy.framework 论文题头](assets/headers/apple-dp-audit.png)

### Auditing Apple's DifferentialPrivacy.framework: Implementation Bugs, Misconfigurations, and Practical Risks
Rishav Chourasia, Ergute Bao, Uzair Javaid, Xiaokui Xiao | Betterdata.ai, MBZUAI, National University of Singapore
苹果从 2016 年起宣称它收集的设备分析数据受差分隐私保护，覆盖超过 23.5 亿台设备，收集的内容从照片相关信息到新冠疫苗接种状态。但算法从未开源，外界无法验证。作者在 macOS Sonoma 14.2 和 Sequoia 15.6 上逆向了原生二进制，搭出运行接口去执行苹果实际部署的机制，审计覆盖了几乎全部算法。结论：==凡是依赖浮点噪声的算法，全都达不到宣称的差分隐私和零知识证明保证==，原因是用了 2012 年就已知有浮点漏洞的噪声生成器；用于安全聚合的协议还被配置成关闭了本地差分隐私，数据上传时没有任何本地保护。9 个机制里 5 个违反差分隐私，影响 Sonoma 87%、Sequoia 68% 的数据收集。作者在公开网络上找到了泄露的 iPhone 日志，能解码出 Safari 访问过的域名和键盘输入的 emoji。苹果已在披露后弃用相关机制。

![Lost in Translation 论文题头](assets/headers/lost-in-translation.png)

### Lost in Translation: Text Message Spoofing via Email
Sumanth Rao, Ye Shu, Stefan Savage, Aaron Schulman, Geoffrey M. Voelker, Enze Liu | UC San Diego, Carnegie Mellon University
美国的运营商提供"邮件转短信"网关：发一封邮件到特定地址，就会变成一条短信送到手机上。同时，手机自带的短信应用会把 iMessage、RCS、短信彩信，以及邮箱地址、手机号这些不同身份合并显示。作者发现两层的模糊叠加起来，==精心构造的邮件可以让运营商发出伪造的短信，显示成攻击者指定的任意邮箱、手机号或短号码，甚至插进已有的对话线程里==。他们设计了近 125 种伪造手法，在安卓和 iPhone、AT&T、Verizon、T-Mobile、Google Fi 上都验证成功；在 iPhone 上，所有运营商网关都能被用来伪造任意手机号或短号码。

## CRYPTO|密码学（2 篇）


![Nebula 论文信息](assets/headers/card-nebula-proving-machine-executions-via-fo.png)

### Nebula: Proving Machine Executions via Folding Schemes
Arasu Arun, Srinath Setty | New York University, Microsoft Research
零知识虚拟机（zkVM）能证明"某个程序在某种机器上被正确执行了"，但证明者需要的内存随程序步数线性增长，长时间运行的计算几乎没法证明。Nebula 改用折叠方案增量地生成证明，并为此补上两块关键工具：一是"携带承诺的增量可验证计算"，由此得到高效的读写内存论证；二是一种通用的"配电盘"电路，没被调用的指令电路可以整体关掉，证明成本只和实际用到的指令相关。作者实现了一个面向以太坊虚拟机（EVM）的原型，==约束系统比标准内存检查方法小 30 倍，证明一笔标准 ERC-20 转账比基线 Nova 快 260 倍以上==。


![Weighted Batched Threshold Encryption wi 论文信息](assets/headers/card-weighted-batched-threshold-encryption-wi.png)

### Weighted Batched Threshold Encryption with Applications to Mempool Privacy
Amit Agarwal, Kushal Babel, Sourav Das, Babak Poorebrahim Gilkalaye, Arup Mondal, Benny Pinkas, Peter Rindal, Aayush Yadav | Category Labs, Ashoka University, Bar-Ilan University, George Mason University
区块链上的交易在打包前躺在公开的交易池里，容易被抢跑套利（MEV）。批量门限加密让交易先加密进池，由一组服务器只对被选中打包的那一批交易做轻量的门限解密，其他交易保持保密。这篇在已有方案 BEAT-MEV 的基础上做了三点改进：计算成本从批量大小的平方降到准线性；支持按权重（比如权益证明里的质押量）分配解密权，而通信量与权重无关；给出在密文大小和服务器通信之间可调的失败率处理方式。==批量 512 时计算量降约 6 倍；按 Solana 的质押分布、100 个验证者总权重 5000 计算，通信量比朴素做法降约 50 倍==。

## DISCLOSURE|漏洞披露（1 篇）

![Responsible Disclosure is a Two-Way Street 论文题头](assets/headers/responsible-disclosure.png)

### Responsible Disclosure is a Two-Way Street: Empirically Measuring the Responsible Disclosure Contract in the Firmware Ecosystem
Hui Jun Tay, Souradip Nath, Arvind S Raj, Abhay Bhat, Ishan Bansal, Audrey Dutcher, Moritz Schloegel, Adam Doupé, Tiffany Bao, Yan Shoshitaishvili, Ruoyu Wang | Arizona State University, CISPA
负责任披露时，研究者通常只报告自己测到的那几款设备，默认"报一部分总比不报好"。但如果还有大量没被提到的同类设备也受影响，公开的利用代码反而会被拿去打这些"隐形"设备。作者搭了自动化流水线 BucketLeak，把 2010 到 2025 年的 54 个漏洞利用脚本，跑在 566 款路由器和摄像头的 3569 个固件镜像上。==找出 467 个"设备-利用"组合，其中 422 个从未被披露，涉及 290 款仍在流通的设备==；181 款即使升级到最新固件仍然存在漏洞。用 ZoomEye 扫描，这 181 款设备在公网上还有超过 104 万台在线。标题的意思是：披露是双向的契约，厂商也要查清同一漏洞影响了自己的哪些产品。

## TAKEAWAYS|几点判断

#### 一半在打硬件，而且基本是攻击

14 篇里 7 篇做硬件和微架构：内存（Phoenix、GPUBreach）、CPU 隔离与瞬态执行（Enter-Exit、TREVEX）、机密计算（BreakFAST）、GPU 地址随机化、降频侧信道（Goldilocks）。其中 6 篇是攻击或漏洞发现，只有 Goldilocks 做防御。S&P 历来重硬件，但一半的比例在四个安全顶会今年的获奖名单里是最高的：NDSS 10 篇里硬件 3 篇，USENIX Security 9 篇里 2 篇（内存别名和整数溢出），CCS 23 篇里 2 篇。

#### GPU 成了新战场

GPU 的 ASLR、GPU 的 Rowhammer 提权，再加上同年 CCS 的 GPUThor（GPU Rowhammer 打穿 ECC）和 NDSS 的 ModelSpy（GPU 电磁泄漏偷模型），==2026 年四个安全顶会里有 4 篇 Distinguished Paper 以 GPU 为攻击对象==。多伦多大学 Gururaj Saileshwar 团队一年在 S&P 和 CCS 各拿一篇 GPU Rowhammer Distinguished Paper。AI 把 GPU 推成了最值钱的计算资源，它也就成了系统安全研究的新重点。

#### AI 两篇都不碰模型本身

编译器那篇研究的是模型部署链路，SOC 那篇研究的是人怎么用大模型，都不是越狱或提示注入。把四个会放在一起看，2026 年的 Distinguished Paper 里没有一篇是越狱论文。获奖的 AI 工作要么落在 AI 的基础设施上（编译器、GPU），要么落在真实使用场景里（SOC、逆向工程）。

#### 大厂的承诺被逐一检验

苹果的差分隐私、AMD 的机密计算、NVIDIA 的 ASLR、美国运营商的短信网关，都是厂商宣称"已经保护好了"的东西。另一面，大厂也在自己拆自己：Enter-Exit 来自微软，测的是包括 AMD 在内的 CPU 隔离；Phoenix 有 Google 的作者参与。

#### 漏洞披露本身成了主题

一篇因为披露和补丁推迟了一年才发表，一篇专门测量披露做得够不够。获奖论文几乎都伴随 CVE 或厂商确认：AMD 先后为 Enter-Exit 和 BreakFAST 发了 6 个 CVE，NVIDIA 修了驱动，苹果弃用了相关机制。

#### 美国一作 7 篇，国内浙大 1 篇

按第一作者单位：美国 7 篇（微软、哥伦比亚大学、纽约大学、UCSD、Category Labs、亚利桑那州立大学、CMU），欧洲 3 篇（ETH Zurich 2 篇、CISPA 1 篇），加拿大、澳大利亚、新加坡、中国各 1 篇。国内唯一一篇是浙江大学的 GPU ASLR。

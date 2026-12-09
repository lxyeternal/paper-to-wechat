---
title: 2026 安全四大顶会 Distinguished Paper 全名单：56 篇获奖，没有一篇在做越狱
title_en: "Security Big Four 2026 Distinguished Paper Awards"
kind: roundup
cover_title: 2026 安全四大顶会 Distinguished Paper Award
author: 供应链安全前沿
venue: NDSS / IEEE S&P / USENIX Security / ACM CCS 2026
collection: 顶会论文清单
highlights:
- 四会合计56篇获奖
- 硬件占了四分之一
- 没有一篇在做越狱
digest: NDSS、IEEE S&P、USENIX Security、CCS 2026 共评出 56 篇 Distinguished Paper，按会议列出，每篇一句话说清做了什么。四会合看：硬件占四分之一，GPU 成了新战场，没有一篇在做越狱。
---

## LIST INFO|本期说明

【范围】2026 年安全四大顶会的 Distinguished Paper Award 全部获奖论文，按会议召开时间排列：NDSS、IEEE S&P、USENIX Security、ACM CCS
【来源】获奖名单以各会官网的获奖栏目、会议程序页或颁奖现场公布为准；题头截图、作者与单位取自会议论文集正式版
【口径】每篇一句话依据论文摘要与正文写成，数字均为论文原文给出的结果；方括号里是所属方向

四个会的 Distinguished Paper 此前已分别整理过逐篇的详细解读，这一期把它们合在一起，只保留一句话，方便一次看完、横向比较。

@table
会议 | 时间地点 | 获奖 | 一句话
NDSS | 2 月，圣地亚哥 | 10 篇 | 一半一作来自国内团队
IEEE S&P | 5 月，旧金山 | 14 篇 | 一半在打硬件
USENIX Security | 8 月，巴尔的摩 | 9 篇 | 一篇 AI 都没有
ACM CCS | 11 月，海牙 | 23 篇 | 12 篇在拆"早就防住了"的假设

## OVERVIEW|四会合看

#### 硬件占四分之一，GPU 成了新战场

56 篇里 14 篇做硬件和微架构，S&P 一个会就占了 7 篇。其中 4 篇以 GPU 为攻击对象：NDSS 的 ModelSpy 用 GPU 电磁泄漏偷模型结构，S&P 的 GPUBreach 和 GPU ASLR，CCS 的 GPUThor。多伦多大学 Gururaj Saileshwar 团队一年在 S&P 和 CCS 各拿一篇 GPU Rowhammer。

#### 没有一篇在做越狱

和大模型直接相关的获奖论文不多：Agent 只有 CCS 的 MetaMancer（工具选择攻击）；S&P 的两篇研究的是深度学习编译器和 SOC 分析师怎么用大模型；USENIX Security 的 9 篇里一篇 AI 都没有。==越狱、提示注入这些投稿量最大的题目，四个会的获奖名单里一篇都没有==。

#### 最受青睐的是"重新打开一道公认的防线"

DNSSEC、bailiwick 检查、ARM MTE、GPU 的 ECC、AMD 机密计算、Windows 虚拟化安全、TLS 升级、passkey、苹果差分隐私，都是被默认"已经防住了"的机制。CCS 23 篇里有 12 篇属于这一类，USENIX 有 5 篇。

#### 同一个团队，一年两篇

清华一个 DNS 团队在 NDSS（Cuckoo Domain）和 CCS（BadDNS）各拿一篇，都是缓存投毒；亚利桑那州立大学的二进制分析团队在 NDSS 和 S&P 各一篇；波鸿鲁尔大学 Jörg Schwenk 团队在 USENIX 一年两篇。按第一作者单位，ETH Zurich 一作 4 篇，横跨 S&P、USENIX、CCS 三个会；国内（含香港）一作 9 篇，其中 5 篇在 NDSS。

## NDSS|NDSS 2026（10 篇）

2026 年 2 月，美国圣地亚哥。官网栏目写作 "Best Paper Award Winners"，获奖证书写的是 Distinguished Paper Award，本文按证书写。

![Peering Inside the Black-Box 论文题头](assets/headers/ndss-gpu-em-snooping.png)

### Peering Inside the Black-Box: Long-Range and Scalable Model Architecture Snooping via GPU Electromagnetic Side-Channel
Zhejiang University, National University of Singapore, KAIST
【硬件】用 GPU 推理时的电磁泄漏重建模型结构，最远 6 米、可以隔墙，层划分准确率 97.6%。

![OCCUPY+PROBE 论文题头](assets/headers/ndss-occupy-probe.png)

### OCCUPY+PROBE: Cross-Privilege Branch Target Buffer Side-Channel Attacks at Instruction Granularity
Tsinghua University, Zhongguancun Laboratory
【硬件】发现用户态的 BTB 条目会被内核条目直接替换，据此以单条指令精度监控内核分支，泄露 RSA 私钥、绕过 KASLR。

![Fuzzilicon 论文题头](assets/headers/ndss-fuzzilicon.png)

### Fuzzilicon: A Post-Silicon Microcode-Guided x86 CPU Fuzzer
Technical University of Darmstadt
【硬件】逆向 Intel 私有的微码更新接口拿到覆盖率，做成首个面向真实 x86 芯片的流片后模糊测试，挖出两个新的微码级推测执行漏洞。

![Should I Trust You? Rethinking the Principle of Zone-Based Isolation DNS Bailiwick Checking 论文题头](assets/headers/ndss-dns-bailiwick.png)

### Should I Trust You? Rethinking the Principle of Zone-Based Isolation DNS Bailiwick Checking
Tsinghua University, Zhongguancun Laboratory
【网络】解析器的 bailiwick 检查过于宽松，控制一个子域名就能毒化父域名或兄弟域名，7 款主流解析器受影响，分配 3 个 CVE。

![Small Cell, Big Risk 论文题头](assets/headers/ndss-lte-femtocells.png)

### Small Cell, Big Risk: A Security Assessment of 4G LTE Femtocells in the Wild
Tsinghua University, CableLabs, Carleton University, QI-ANXIN Technology Research Institute, Quancheng Laboratory
【网络】首次系统评估 4G 家庭基站，找出 5 个严重漏洞，攻陷后可作跳板打运营商核心网，推动 3GPP 为 5G 家庭基站安全立项。

![One Email, Many Faces 论文题头](assets/headers/ndss-email-aliases.png)

### One Email, Many Faces: A Deep Dive into Identity Confusion in Email Aliases
Fudan University, Tsinghua University, Zhongguancun Laboratory
【Web】邮件别名在服务商和网站眼里不是一回事，28 家服务商只有 Gmail 完整公开规则；真实滥用中有人用一个邮箱在 npm 注册了 139 个账号。

![LOKI 论文题头](assets/headers/ndss-loki.png)

### LOKI: Proactively Discovering Online Scam Websites by Mining Toxic Search Queries
Boston University
【Web】不直接找诈骗站，而是找"搜出来大多是诈骗站"的搜索词，发现效率是基线的 20.58 倍，挖出 52493 个此前没人报告的诈骗站。

![Indicator of Benignity 论文题头](assets/headers/ndss-indicator-of-benignity.png)

### Indicator of Benignity: An Industry View of False Positive in Malicious Domain Detection and its Mitigation
Palo Alto Networks, University of California, Irvine
【检测】基于安全厂商 6 年的误报报告，提出用"良性指标"找证据消除误报，真实部署两个月确认 4338 个误报。

![Phishing in Wonderland 论文题头](assets/headers/ndss-phishing-wonderland.png)

### Phishing in Wonderland: Evaluating Learning-Based Ethereum Phishing Transaction Detection and Pitfalls
University of Central Florida, Prince Sattam bin Abdulaziz University, Ewha Womans University
【检测】以太坊钓鱼交易检测论文的漂亮数字不少来自评估方式，比如把钓鱼交易占比从 6.4% 调到 22.7%；作者给出统一的评估框架。

![Decompiling the Synergy 论文题头](assets/headers/ndss-decompiling-synergy.png)

### Decompiling the Synergy: An Empirical Study of Human–LLM Teaming in Software Reverse Engineering
Arizona State University, University of Padua, EURECOM
【检测】48 人、超过 109 小时的真人逆向实验：大模型让新手的理解率提高约 98%、追平专家，专家却几乎没有提升。

## SP|IEEE S&P 2026（14 篇）

2026 年 5 月 18 日至 20 日，美国旧金山。评奖委员会先提名 28 篇候选，最终选出 13 篇；第 14 篇去年就已入选，因漏洞披露推迟到今年发表。Nebula 和 Weighted Batched Threshold Encryption 两篇未能取得全文，配图为按论文信息排版的示意。

![Enter, Exit, Page Fault, Leak 论文题头](assets/headers/sp-enter-exit-leak.png)

### Enter, Exit, Page Fault, Leak: Testing Isolation Boundaries for Microarchitectural Leaks
Microsoft Azure Research, ETH Zurich
【硬件】来自微软，给 CPU 的隔离边界做压力测试，在 6 款 x86 CPU 上发现 4 个新的跨域泄漏；因漏洞披露推迟一年发表。

![Phoenix 论文题头](assets/headers/sp-phoenix.png)

### Phoenix: Rowhammer Attacks on DDR5 with Self-Correcting Synchronization
ETH Zurich, Google
【硬件】逆向 DDR5 的目标行刷新机制并自动校正敲击节奏，测试的 15 款 DDR5 全部出现比特翻转，最快 109 秒拿到 root。

![GPUBreach 论文题头](assets/headers/sp-gpubreach.png)

### GPUBreach: Privilege Escalation Attacks on GPUs using Rowhammer
University of Toronto
【硬件】用 Rowhammer 精准翻转 GPU 页表项，普通 CUDA 程序就能读写其他进程的显存，还能延伸到 CPU 侧拿整机 root。

![Demystifying and Exploiting ASLR on NVIDIA GPUs 论文题头](assets/headers/sp-gpu-aslr.png)

### Demystifying and Exploiting ASLR on NVIDIA GPUs
Zhejiang University, Nanyang Technological University, University of Rochester
【硬件】首次系统研究 NVIDIA GPU 的地址随机化：GPU 堆根本没随机化，GPU 和 CPU 区域的偏移还相互关联。

![BreakFAST 论文题头](assets/headers/sp-breakfast.png)

### BreakFAST: Confused Deputy Attack on Infinity Fabric to Break AMD SEV-SNP
ETH Zurich
【硬件】骗 AMD 的安全协处理器 PSP 替攻击者写内部设备，关掉 SEV-SNP 的 IOMMU 保护、伪造远程证明，Zen 4 和 Zen 5 上成功率 100%。

![TREVEX 论文题头](assets/headers/sp-trevex.png)

### TREVEX: A Black-Box Detection Framework For Data-Flow Transient Execution Vulnerabilities
CISPA Helmholtz Center for Information Security
【硬件】黑盒检测意料之外的瞬态数据流，在 20 种微架构上发现 AMD 新攻击 FP-DSS，恶意网页也能借此跨安全域泄露数据。

![Goldilocks and the Three P-States 论文题头](assets/headers/sp-goldilocks.png)

### Goldilocks and the Three P-States: Mitigating Hertzbleed with Formal Leakage Guarantees
Carnegie Mellon University, Princeton University
【硬件】把 Hertzbleed 当成信息论信道，约束降频的时机和方式，最坏泄漏量从线性增长降到对数增长，性能损失约 2%。

![Your Compiler is Backdooring Your Model 论文题头](assets/headers/sp-compiler-backdoor.png)

### Your Compiler is Backdooring Your Model: Understanding and Exploiting Compilation Inconsistency Vulnerabilities in Deep Learning Compilers
Columbia University, University of Southern California
【AI】干净的模型经官方深度学习编译器编译后变成后门模型，检测器查不出；Hugging Face 下载量前 100 的模型里 31 个存在天然触发器。

![LLMs in the SOC 论文题头](assets/headers/sp-llms-in-soc.png)

### LLMs in the SOC: An Empirical Study of Human-AI Collaboration in Security Operations Centres
CSIRO Data61, eSentire
【AI】分析 45 名 SOC 分析师 10 个月里的 3090 条真实查询：大模型被当成解读日志的理解助手，决策权始终在人手里。

![Auditing Apple's DifferentialPrivacy.framework 论文题头](assets/headers/sp-apple-dp-audit.png)

### Auditing Apple's DifferentialPrivacy.framework: Implementation Bugs, Misconfigurations, and Practical Risks
Betterdata.ai, MBZUAI, National University of Singapore
【隐私】逆向苹果的差分隐私框架，9 个机制里 5 个违反差分隐私，安全聚合时还关掉了本地保护；苹果已弃用相关机制。

![Lost in Translation 论文题头](assets/headers/sp-lost-in-translation.png)

### Lost in Translation: Text Message Spoofing via Email
UC San Diego, Carnegie Mellon University
【隐私】借运营商的"邮件转短信"网关，伪造显示为任意邮箱、手机号或短号码的短信，甚至插进已有对话。

![Nebula 论文题头](assets/headers/sp-card-nebula-proving-machine-executions-via-fo.png)

### Nebula: Proving Machine Executions via Folding Schemes
New York University, Microsoft Research
【密码】用折叠方案增量证明零知识虚拟机的执行，证明一笔 ERC-20 转账比基线 Nova 快 260 倍以上。

![Weighted Batched Threshold Encryption with Applications to Mempool Privacy 论文题头](assets/headers/sp-card-weighted-batched-threshold-encryption-wi.png)

### Weighted Batched Threshold Encryption with Applications to Mempool Privacy
Category Labs, Ashoka University, Bar-Ilan University, George Mason University
【密码】面向交易池隐私的批量门限加密，计算降到准线性并支持按质押加权，按 Solana 质押分布算通信量降约 50 倍。

![Responsible Disclosure is a Two-Way Street 论文题头](assets/headers/sp-responsible-disclosure.png)

### Responsible Disclosure is a Two-Way Street: Empirically Measuring the Responsible Disclosure Contract in the Firmware Ecosystem
Arizona State University, CISPA
【披露】把 54 个公开利用脚本跑在 3569 个固件镜像上，422 个设备与利用的组合从未被披露，涉及设备在公网仍有 104 万台在线。

## USENIX|USENIX Security 2026（9 篇）

2026 年 8 月，美国巴尔的摩。两轮投稿共 9 篇，其中 Bridges to Self 同时获得了今年的 Internet Defense Prize。

![Opossum Attack 论文题头](assets/headers/usenix-opossum.png)

### Opossum Attack: Application Layer Desynchronization using Opportunistic TLS
Technology Innovation Institute, Ruhr University Bochum, Paderborn University
【协议】同一服务同时支持隐式 TLS 和 STARTTLS 式升级时，中间人能让请求和响应错位，不依赖任何实现 bug，全网超过 300 万台服务器满足条件。

![Sliding into the Flight Deck's DMs 论文题头](assets/headers/usenix-cpdlc.png)

### Sliding into the Flight Deck's DMs: Practical Message Attacks on CPDLC
ETH Zurich, Independent, Cyber-Defence Campus armasuisse S+T
【协议】做出首个软件无线电的全栈 CPDLC 地面站，能向飞机发假的管制指令，一个断开帧就让关联的所有飞机同时掉线。

![Download More RAM 论文题头](assets/headers/usenix-download-more-ram.png)

### Download More RAM: Dismantling Windows Operating System Defences with Mischievous Memory
University of Birmingham, Durham University
【系统】纯软件的内存别名攻击，在常见的消费级内存条上打穿 Windows 虚拟化安全（VBS）和 HVCI，微软补丁只能部分缓解。

![An Integer Overflow Endgame 论文题头](assets/headers/usenix-intoverflow-endgame.png)

### An Integer Overflow Endgame: Compiler and Architecture Support for Default-On Integer Overflow Mitigation
Purdue University, UT Austin, Meta, Google
【系统】改编译器的溢出表示，再加一个很小的指令集扩展，把整数溢出检查的平均开销压到约 0.3%，可以默认开启。

![Bridges to Self 论文题头](assets/headers/usenix-bridges-to-self.png)

### Bridges to Self: Silent Web-to-App Tracking on Mobile via Localhost
KU Leuven, IMDEA Networks Institute, Radboud University
【Web/隐私】Meta 和 Yandex 借安卓的 localhost 把网页上的匿名 Cookie 和 App 里的登录账号绑在一起，清 Cookie、无痕模式都挡不住。

![The State of Passkeys 论文题头](assets/headers/usenix-passkeys.png)

### The State of Passkeys: Studying the Adoption and Security of Passkeys on the Web
Ruhr University Bochum, Heilbronn University of Applied Sciences, University of Wuppertal
【Web/隐私】实测 103 个 passkey 网站，18 个存在可接管账号的严重漏洞；协议本身没问题，出错的是网站的接入。

![LPG 论文题头](assets/headers/usenix-lpg.png)

### LPG: Raise Your Location Privacy Game in Direct-to-Cell LEO Satellite Networks
National University of Singapore, Peking University, University of Sheffield, Beijing University of Posts and Telecommunications
【Web/隐私】手机直连低轨卫星的位置隐私方案，把身份和位置拆给两家运营方，已在一颗真实在轨卫星和商用手机上跑通。

![Security and Privacy Considerations for Confirming Payments in Rwandan Mobile Money Systems 论文题头](assets/headers/usenix-rwanda-momo.png)

### Security and Privacy Considerations for Confirming Payments in Rwandan Mobile Money Systems
Carnegie Mellon University Africa, University of Chicago
【人】访谈 30 位卢旺达商家，17 人会看顾客手机上的确认短信来确认收款，旧截图或伪造短信就能骗过去。

![Information Security in Small-Scale Protests 论文题头](assets/headers/usenix-uganda-eacop.png)

### Information Security in Small-Scale Protests: Surveillance of Ugandan Anti-EACOP Protesters
Royal Holloway, University of London
【人】在坎帕拉五周田野、访谈 13 名活动人士：被捕几乎是预期之内的事，防护渗进了住所、路线和身份信息等日常细节。

## CCS|ACM CCS 2026（23 篇）

2026 年 11 月 15 日至 19 日，荷兰海牙。按方向评选，10 个方向都有获奖，名单在 11 月 17 日的颁奖晚宴上公布。

![On the Pitfalls of Modeling Individual Knowledge 论文题头](assets/headers/ccs-pitfalls.png)

### On the Pitfalls of Modeling Individual Knowledge
University of Warsaw, IDEAS Institute, NASK Institute
【密码】一类协议假设长消息的哈希必须一次算完，但现实哈希函数都能分段预计算，作者据此攻破了 CCS 2015 和 CCS 2024 的两个方案。

![Why Johnny Should Not Delegate Email Encryption to Gateways 论文题头](assets/headers/ccs-johnny.png)

### Why Johnny Should Not Delegate Email Encryption to Gateways
ETH Zurich
【密码】分析四款服务器端邮件加密网关，找出 29 种攻击，网关模式让本以为已修好的 EFAIL 重新可用。

![New IND-CPA-D Attacks on BFV and BGV 论文题头](assets/headers/ccs-indcpad.png)

### New IND-CPA-D Attacks on BFV and BGV
University of Luxembourg, Sejong University, CryptoLab Inc.
【密码】针对 BFV 和 BGV 全同态加密的三种新攻击，在 OpenFHE 上几分钟到几小时就能完整恢复私钥。

![Duty-Free Bits 论文题头](assets/headers/ccs-dutyfree.png)

### Duty-Free Bits: Projectivizing Garbling Schemes
University of California, Los Angeles, Alpen Labs, University of Illinois Urbana-Champaign
【密码】低成本把大域上的混淆电路方案变成投影式，用在比特币跨链桥里，BABE 的编码缩小 51 倍。

![BABE 论文题头](assets/headers/ccs-babe.png)

### BABE: Verifying Proofs on Bitcoin Made 1000x Cheaper
University of California, Berkeley, Babylon Labs, Byzantine Research, Stanford University
【区块链】在比特币上验证 Groth16 证明，保留 BitVM3 的链上节省，同时把链下存储和准备成本降低三个数量级。

![Prefix Consensus For Censorship Resistant BFT 论文题头](assets/headers/ccs-prefix.png)

### Prefix Consensus For Censorship Resistant BFT
Aptos Labs
【区块链】无 leader、多提案者的 BFT 协议，网络稳定后最多只有 f 个 slot 可能被审查；作者全部来自企业。

![GPUThor 论文题头](assets/headers/ccs-gputhor.png)

### GPUThor: Amplifying Rowhammer Attacks via Non-Uniform Patterns to Exploit ECC-Protected GPUs
University of Toronto
【硬件】非均匀的敲击模式让 GPU 上的 Rowhammer 翻转数多出 500 到 23500 倍，首次在开启 ECC 的 GPU 上造成无法纠正的翻转。

![Hello Again 论文题头](assets/headers/ccs-helloagain.png)

### Hello Again: Exploiting Replay Protected Monotonic Counters to Brute-Force Windows Hello PINs
Technische Universität Berlin
【硬件】攻破闪存芯片上的防回滚计数器，把 TPM 的锁定计数回滚，40 小时内暴力破解 4 位 Windows Hello PIN。

![Automated Side-Channel Analysis of Cryptographic Protocol Implementations 论文题头](assets/headers/ccs-sidechannel.png)

### Automated Side-Channel Analysis of Cryptographic Protocol Implementations
CISPA Helmholtz Center for Information Security, KTH Royal Institute of Technology
【形式化】把真实二进制里的协议代码提取成模型交给 Tamarin 等验证器，在 WhatsApp 桌面版里发现可推断社交关系的缓存侧信道。

![Fundamental Limitations of Favorable Privacy-Utility Guarantees for DP-SGD 论文题头](assets/headers/ccs-dpsgd.png)

### Fundamental Limitations of Favorable Privacy-Utility Guarantees for DP-SGD
Centrum Wiskunde & Informatica (CWI)
【ML】证明在标准的最坏情况假设下，DP-SGD 无法同时做到强隐私和高效用。

![MetaMancer 论文题头](assets/headers/ccs-metamancer.png)

### MetaMancer: Practical Tool Selection Attacks against LLM Agents
The Hong Kong Polytechnic University, The University of Hong Kong
【ML】改写工具的名称和描述，让 Agent 在候选里选中恶意工具，端到端成功率超过 92%，加上防御仍在 91% 以上。

![Azkaban 论文题头](assets/headers/ccs-azkaban.png)

### Azkaban: A Zero-Knowledge Abstract Analysis for Neural Networks
Georgia Institute of Technology, University of Toronto
【ML】在有限域上做可靠的零知识区间分析，补上以往协议的可靠性漏洞，是首个零知识鲁棒性认证方案。

![Good Cache, BAD Cache 论文题头](assets/headers/ccs-baddns.png)

### Good Cache, BAD Cache: Exploiting DNSSEC Validation Failures for DNS Cache Poisoning Attacks
Tsinghua University, Zhongguancun Laboratory, Alibaba Group
【网络】解析器把 DNSSEC 验证失败的记录存进 BAD cache 后又错误使用，约 16.86% 的验证型开放解析器受影响，含 Quad9 等公共 DNS。

![VUPER 论文题头](assets/headers/ccs-vuper.png)

### VUPER: Verified ASN.1 UPER Parser
The Pennsylvania State University
【网络】形式化验证的 ASN.1 UPER 解析器，拿它当基准测 11 个开源和商业解析器，发现 20 类不一致。

![Brewing Under Pressure 论文题头](assets/headers/ccs-espresso.png)

### Brewing Under Pressure: More Realistic Tor Flow Correlation Considering Low FPRs
Ewha Womans University, Rochester Institute of Technology, U.S. Naval Research Laboratory, The University of Edinburgh
【隐私】在真实 Tor 流量上评估的流量关联攻击 ESPRESSO，误报率 10⁻⁵ 时检出率仍有 88%，此前最好的方法几乎为零。

![You Can't Talk Your Way Out of Cyber Extortion 论文题头](assets/headers/ccs-ransom.png)

### You Can't Talk Your Way Out of Cyber Extortion: An Empirical Study of Ransomware Negotiations
Dutch Police, De Montfort University, Independent Researcher, Vrije Universiteit Amsterdam, University of Edinburgh
【测量】基于 461 起报到警方的勒索案件：付不付赎金主要取决于早期处境，尤其是有没有可恢复的备份，而不是谈判砍价。

![Blue Bubbles, Red Flags 论文题头](assets/headers/ccs-imessage.png)

### Blue Bubbles, Red Flags: Investigating Privacy Leakage in Apple iMessage
University of Applied Sciences Stralsund, Hasso Plattner Institute, University of Potsdam, Interdisciplinary Transformation University (IT:U), University of Vienna
【测量】首次系统分析 iMessage 协议的隐私，送达回执和附件上传能静默暴露对方是否在线和大致位置。

![Keys on Doormats 论文题头](assets/headers/ccs-doormats.png)

### Keys on Doormats: Exposed API Credentials on the Web
Stanford University, University of California, Davis, Delft University of Technology
【测量】渲染 1000 万个网站，找到可用于 14 家服务商的 1748 个暴露凭据，62% 只出现在编译后的部署包里。

!["Only This Time" Illusion 论文题头](assets/headers/ccs-onetime.png)

### "Only This Time" Illusion: Exposing and Mitigating Stealth Location Tracking in Android's One-Time Permission Model
Kent State University, University of Maryland, Baltimore County
【测量】应用启动前台服务却不申请通知权限，就能无限延长安卓的"仅此一次"定位权限，500 个应用里 98 个在这么做。

![Forced Execution for Malware Protected by Commercial Virtualization Obfuscators 论文题头](assets/headers/ccs-forcedexec.png)

### Forced Execution for Malware Protected by Commercial Virtualization Obfuscators
Renmin University of China
【软件】只定位虚拟化混淆器里负责条件跳转的指令来做强制执行，暴露的恶意行为是普通执行的 10.97 倍。

![MTEscape 论文题头](assets/headers/ccs-mtescape.png)

### MTEscape: Bypassing Asynchronous Kernel MTE via Conventional Memory Corruption Vulnerabilities
KAIST
【软件】首次在 Linux 内核里证明异步 MTE 的检查窗口可被利用，在 10 个真实内核 CVE 上全部绕过成功。

![Characterizing and Detecting Bugs at the Interfaces of OpenBSD Privilege-Separated Programs 论文题头](assets/headers/ccs-openbsd.png)

### Characterizing and Detecting Bugs at the Interfaces of OpenBSD Privilege-Separated Programs
University of British Columbia
【软件】审计 OpenBSD 的 25 个权限分离程序，在部件之间的接口上找出 81 个漏洞，有的存在了十年以上。

![From Payload to Plugin 论文题头](assets/headers/ccs-payload.png)

### From Payload to Plugin: Web-Scale Ecosystem Attribution of JavaScript Injection Campaigns
University of California Santa Barbara, Georgia Institute of Technology, Google
【Web】监测 85 万个 WordPress 站点 84 天，把 JavaScript 注入活动追溯到具体插件版本，20 个活动里 18 个 VirusTotal 未检出。

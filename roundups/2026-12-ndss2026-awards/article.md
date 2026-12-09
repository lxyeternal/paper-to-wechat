---
title: NDSS 2026 Distinguished Paper 全名单：10 篇获奖，一半一作来自国内团队，清华参与 4 篇
title_en: "NDSS 2026 Distinguished Paper Awards"
kind: roundup
cover_title: NDSS 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: NDSS 2026
collection: 顶会论文清单
highlights:
- 一半一作来自国内团队
- 清华参与其中4篇
- AI进了4篇但没有越狱
digest: NDSS 2026 共评出 10 篇 Distinguished Paper。整理每篇做了什么、关键数字是什么。最明显的判断：一半第一作者来自国内团队；AI 出现在 4 篇里，但都是被偷的模型、辅助逆向的工具或被审视的检测方法。
---

## LIST INFO|本期说明

【会议】NDSS Symposium 2026，网络与分布式系统安全研讨会，2026 年 2 月，美国圣地亚哥
【奖项】Distinguished Paper Award，共 10 篇。官网栏目标题写作 "Best Paper Award Winners"，获奖证书和各获奖单位的公告均为 Distinguished Paper Award，本文按证书写
【来源】获奖名单以 ndss-symposium.org 的 2026 Awards 栏目为准；每篇的题头截图、作者与单位取自会议论文集正式版
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

NDSS 的 Distinguished Paper 不分方向评选。下面按研究对象把 10 篇分成四组，每篇先放论文题头，再说它做了什么。同一栏目还公布了 3 篇 Distinguished Artifact Award（评的是开源制品质量），放在文末。

赶时间的话，可以先看这几篇：做 AI 安全的看 **ModelSpy**（隔着墙用 GPU 电磁泄漏偷模型结构）；做网络基础设施的看 **Cuckoo Domain**（控制一个子域名就能毒化父域名）；用大模型做逆向的看 **Decompiling the Synergy**（48 人、109 小时的真人实验）。

## HARDWARE|硬件与侧信道（3 篇）

![Peering Inside the Black-Box 论文题头](assets/headers/gpu-em-snooping.png)

### Peering Inside the Black-Box: Long-Range and Scalable Model Architecture Snooping via GPU Electromagnetic Side-Channel
Rui Xiao, Sibo Feng, Soundarya Ramesh, Jun Han, Jinsong Han | Zhejiang University, National University of Singapore, KAIST
对抗攻击在黑盒条件下效果有限，因为攻击者不知道模型长什么样。这篇提出的 ModelSpy 用 GPU 的电磁泄漏来"看"模型结构：作者观察到，GPU 做推理时会向外辐射远场电磁信号，信号的幅度调制模式和网络结构一一对应。他们设计了分层重建模型，从噪声很大的电磁信号里恢复出层的划分和各层超参数，再用迁移学习适配不断出现的新结构。在五块高端消费级显卡上，==层划分准确率 97.6%，超参数估计准确率 94.0%，最远 6 米、可以隔墙==。重建出的结构性能和原模型相当，拿来做黑盒对抗攻击效果明显提升。

![OCCUPY+PROBE 论文题头](assets/headers/occupy-probe.png)

### OCCUPY+PROBE: Cross-Privilege Branch Target Buffer Side-Channel Attacks at Instruction Granularity
Kaiyuan Rong, Junqi Fang, Haixia Wang, Dapeng Ju, Dongsheng Wang | Tsinghua University, Zhongguancun Laboratory
分支目标缓冲（BTB）记录程序的跳转去向，攻击者和受害者共用时就会成为侧信道。但现有的 BTB 侧信道要么被跨特权隔离挡住、从用户态看不到内核的控制流，要么分辨率太粗。作者逆向了 Intel 处理器上和偏移相关的 BTB 更新机制，发现==用户态建立的 BTB 条目会被内核态条目直接替换，不管替换策略如何、也不管硬件隔离==。据此构造的 Occupy+Probe 不需要和受害者共享条目，就能从用户态以单条指令的精度监控内核分支。案例中，对 Linux 内核密码 API 的端到端攻击以超过 98% 的准确率泄露了 RSA 私钥；它还能提取内核分支的标签值，在 i7-11700K 上以 97.5% 的成功率绕过 KASLR。

![Fuzzilicon 论文题头](assets/headers/fuzzilicon.png)

### Fuzzilicon: A Post-Silicon Microcode-Guided x86 CPU Fuzzer
Johannes Lenzen, Mohamadreza Rostami, Lichao Wu, Ahmad-Reza Sadeghi | Technical University of Darmstadt
商用 CPU 是不公开设计的黑盒，以往的微架构漏洞大多靠繁重的人工逆向才挖出来。Fuzzilicon 是首个面向真实 x86 芯片的"流片后"模糊测试框架，关键在于拿到了覆盖率反馈：作者==逆向了 Intel 私有的微码更新接口==，在微码层插入轻量的插桩，再接上基于虚拟机监控器的测试框架，不需要 RTL 设计也不需要厂商配合。在 Intel Goldmont 微架构上，它有 5 项重要发现，其中包括两个此前未知的微码级推测执行漏洞，还自动复现了以前靠人工发现的 µSpectre 一类漏洞。覆盖率收集开销比基线低最多 31 倍。

## NETWORK|网络基础设施（2 篇）

![Should I Trust You? 论文题头](assets/headers/dns-bailiwick.png)

### Should I Trust You? Rethinking the Principle of Zone-Based Isolation DNS Bailiwick Checking
Yuxiao Wu, Yunyi Zhang, Chaoyi Lu, Baojun Liu | Tsinghua University, Zhongguancun Laboratory
DNS 解析器防缓存投毒的一道关键防线叫 bailiwick 检查：只缓存"管辖范围内"的记录。这套规则建立在"域名自上而下逐级委派"的模型上，可如今大量子域名是第三方服务分给用户的（动态 DNS、CDN），域名归属和委派层级已经对不上。作者发现主流解析器普遍采取"保守原则"：只要记录满足最低限度的约束就缓存，不管它和本次查询有没有直接关系。由此提出 Cuckoo Domain 攻击：==只要控制一个子域名，就能毒化它的父域名或兄弟域名==。BIND9、Microsoft DNS 在内的 7 款主流解析器受影响；测量显示 44.64% 的开放解析器和 21 家主流公共 DNS 存在风险；No-IP、ClouDNS、Akamai 等 7 家服务商提供的上百万个子域名可能被借此劫持。BIND9、Unbound、PowerDNS、Technitium 已确认，分配了 3 个 CVE。

![Small Cell, Big Risk 论文题头](assets/headers/lte-femtocells.png)

### Small Cell, Big Risk: A Security Assessment of 4G LTE Femtocells in the Wild
Yaru Yang, Yiming Zhang, Tao Wan, Haixin Duan, Deliang Chang, Yishen Li, Shujun Tang | Tsinghua University, CableLabs, Carleton University, QI-ANXIN Technology Research Institute, Quancheng Laboratory
家庭基站（femtocell）是运营商部署的小型基站，用来补室内信号，但它直接接进运营商的核心网，等于把攻击面放到了用户家里。这是对 4G LTE 家庭基站的首次系统评估：拆解分析了 4 款商用设备的软硬件，==找出 5 个严重且普遍存在的漏洞==，可导致本地或远程攻陷；全网扫描发现 86108 个疑似家庭基站部署，很多暴露在远程攻击之下。作者还在真实运营商网络里验证了：攻陷一个家庭基站，就能以它为跳板攻击核心网和其他用户。结果报告给 GSMA 和 3GPP 后，3GPP SA3 已为 5G 家庭基站的安全增强立项，并启动了相应安全保障规范（SCAS）的制定。

## WEB|邮件与诈骗（2 篇）

![One Email, Many Faces 论文题头](assets/headers/email-aliases.png)

### One Email, Many Faces: A Deep Dive into Identity Confusion in Email Aliases
Mengying Wu, Geng Hong, Jiatao Chen, Baojun Liu, Mingxuan Liu, Min Yang | Fudan University, Tsinghua University, Zhongguancun Laboratory
Gmail 里 `alice+shop@gmail.com`、`a.lice@gmail.com` 都会送进 `alice@gmail.com` 的邮箱：在邮件服务商眼里它们是同一个人的不同入口，在网站眼里却常常是不同的账号。作者评估了 28 家邮件服务商和 18 个在线平台，发现==只有 Gmail 完整公开了别名规则，另有 11 家悄悄支持未写进文档的别名==；平台要么分不清别名，要么矫枉过正，把带某个符号的邮箱一律拒掉。真实滥用中，攻击者用一个邮箱在 npm 上注册了多达 139 个账号发垃圾包。用户实验里，自认懂别名的参与者有 31.65% 把钓鱼邮件当成了正常的别名邮件，而且越是高学历、男性、技术背景的人越容易上当。作者发布了帮助平台识别别名的工具 OriginMail，并做了漏洞披露。

![LOKI 论文题头](assets/headers/loki.png)

### LOKI: Proactively Discovering Online Scam Websites by Mining Toxic Search Queries
Pujan Paudel, Gianluca Stringhini | Boston University
判断一个网站是不是诈骗站，现有检测系统已经很准；难的是先把候选网站找出来。靠用户举报太慢，拿搜索引擎主动搜又覆盖率低、换个诈骗类型就不灵。LOKI 换了个角度：不直接找网站，而是找"搜出来大部分都是诈骗站"的搜索词。它用特权信息学习（LUPI）给关键词打分，特征来自搜索结果页。在购物、宠物等 10 大类诈骗上，==发现效率比启发式和数据驱动的基线高 20.58 倍==；只用 1663 个已知诈骗站做种子，就挖出了 52493 个此前没人报告过的诈骗站，对没见过的新诈骗类型也有效。

## PRACTICE|检测与分析实践（3 篇）

![Indicator of Benignity 论文题头](assets/headers/indicator-of-benignity.png)

### Indicator of Benignity: An Industry View of False Positive in Malicious Domain Detection and its Mitigation
Daiping Liu, Danyu Sun, Zhenhua Chen, Shu Wang, Zhou Li | Palo Alto Networks, University of California, Irvine
恶意域名检测的论文都在比谁检出得多，但在生产环境里误报有多严重，几乎没人公开过。作者拿到了全球最大安全厂商之一 6 年的误报报告，做了首个测量研究：检测系统普遍用热门域名榜单做白名单，但这远远不够，生产中仍有不少误报。他们认为根源在于整个领域只盯着"恶意指标"（IOC），忽视了"良性指标"（IOB）。==很多误报域名，其实在互联网上就能找到证明它清白的证据==。作者为此提出 IOB 的传递信任模型，实现了借助大模型和思维链来找证据的 IOBHunter：在已核实的误报数据上精确率 99.22%、召回率 68.6%；两个月的真实部署中确认了 4338 个误报，还顺带发现了 2051 个被入侵的域名。

![Phishing in Wonderland 论文题头](assets/headers/phishing-wonderland.png)

### Phishing in Wonderland: Evaluating Learning-Based Ethereum Phishing Transaction Detection and Pitfalls
Ahod Alghuried, David Mohaisen | University of Central Florida, Prince Sattam bin Abdulaziz University, Ewha Womans University
钓鱼占以太坊相关网络犯罪的一半以上，基于机器学习的钓鱼交易检测论文很多，报出来的效果却天差地别：有的 F1 和 AUC 都是 0.97，有的 F1 只有 0.16。作者系统复查了现有方法，问题出在特征选择、类别不平衡处理和评估方式上。比如有的工作为了平衡数据，==把钓鱼交易的占比从 6.4% 调到 22.7%，比原来高出两倍半，已经远离真实分布==；在某个配置里去掉过采样，F1 就掉了约 18%。作者给出了一个从特征、不平衡、鲁棒性到算法调优的统一评估框架。

![Decompiling the Synergy 论文题头](assets/headers/decompiling-synergy.png)

### Decompiling the Synergy: An Empirical Study of Human–LLM Teaming in Software Reverse Engineering
Zion Leonahenahe Basque, Samuele Doria, Ananta Soneji, Wil Gibbs, Adam Doupé, Yan Shoshitaishvili, Eleonora Losiouk, Ruoyu Wang, Simone Aonzo | Arizona State University, University of Padua, EURECOM
大模型到底能不能帮人做逆向？这是首个系统研究。作者先问卷调查了 153 位从业者，再设计了精细的真人实验：48 名参与者（新手和专家各 24 人）在两个接近真实软件的 CTF 二进制上做逆向，全程记录，累计超过 109 小时，总结出 18 条发现。==最突出的一条：大模型缩小了经验差距，新手的理解率提高约 98%，追平专家，专家却几乎没有提升==。识别已知算法的函数最多快 2.4 倍，符号、注释、类型的恢复量至少多 66%；但幻觉、无用建议和无效结果同样存在，会把人带偏。实验插件 DAILA 和数据已开源。

## TAKEAWAYS|几点判断

#### 一半一作来自国内团队，清华参与 4 篇

按第一作者单位：清华 3 篇（OCCUPY+PROBE、Cuckoo Domain、家庭基站），复旦 1 篇（邮件别名），浙大 1 篇（ModelSpy），国内合计 5 篇；美国 4 篇（波士顿大学、亚利桑那州立大学、中佛罗里达大学、Palo Alto Networks），德国 1 篇（达姆施塔特工业大学）。算上合作，清华参与了其中 4 篇。

==最值得注意的是清华刘保君团队==：今年在 NDSS 拿到 Cuckoo Domain，在 CCS 又拿到 BadDNS，两篇都是 DNS 缓存投毒，都在拆一道公认的防线（bailiwick 检查和 DNSSEC），同时还是邮件别名那篇的合作者。一个团队一年在两个顶会凭同一条研究线各拿一篇 Distinguished Paper，并不多见。

#### AI 进了 4 篇，但没有一篇是越狱

ModelSpy 里 AI 是被偷的对象，IOBHunter 里大模型是找证据的工具，Phishing in Wonderland 审视的是机器学习检测的评估方法，Decompiling the Synergy 研究的是人和大模型怎么配合。没有一篇做越狱、提示注入或 Agent 攻击。对比同年：CCS 的 3 篇机器学习获奖里有一篇 Agent 工具选择攻击，USENIX Security 的 9 篇里一篇 AI 都没有。

#### 硬件仍是 NDSS 的强项

10 篇里 3 篇做硬件：电磁侧信道、分支预测侧信道、CPU 微码模糊测试，都在真实商用芯片上完成，不依赖厂商的设计资料。

#### 两篇在反思"检测"本身

IOB 那篇说误报才是生产中的真问题，Phishing in Wonderland 说论文里漂亮的检测数字很多是评估方式造出来的。两篇都不追求更高的检出率，而是问"这些数字在真实世界里还成立吗"。

#### 结果都落到了标准和厂商

家庭基站推动 3GPP 为 5G 家庭基站立项；Cuckoo Domain 拿到 3 个 CVE；IOBHunter 在安全厂商的生产环境跑了两个月；邮件别名做了漏洞披露并发布工具。

## ARTIFACT|附：Distinguished Artifact Award（3 篇）

- Unknown Target: Uncovering and Detecting Novel In-Flight Attacks to Collision Avoidance (TCAS)，CASD Rome、University of Genova
- When Mixnets Fail: Evaluating, Quantifying, and Mitigating the Impact of Adversarial Nodes in Mix Networks，KU Leuven
- Consensus in the Known Participation Model with Byzantine Failures and Sleepy Replicas，山东大学、清华大学

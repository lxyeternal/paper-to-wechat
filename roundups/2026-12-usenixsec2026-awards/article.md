---
title: USENIX Security 2026 Distinguished Paper 全名单：9 篇获奖，没有一篇在研究 AI
title_en: "USENIX Security 2026 Distinguished Paper Awards"
kind: roundup
cover_title: USENIX Security 2026 Distinguished Paper Award
author: 供应链安全前沿
venue: USENIX Security 2026
collection: 顶会论文清单
highlights:
- 9篇获奖无一篇做AI
- 5篇在拆默认可信的地基
- 两篇来自非洲田野调查
digest: USENIX Security 2026 两轮投稿共评出 9 篇 Distinguished Paper。最明显的判断：AI 是今年最热的方向，获奖名单里却一篇都没有；拿奖的是 TLS、Windows、航空数据链这些老地基。
---

## LIST INFO|本期说明

【会议】USENIX Security 2026，第 35 届 USENIX 安全研讨会，2026 年 8 月，美国巴尔的摩
【奖项】Distinguished Paper Award，两轮投稿共 9 篇，第一轮 5 篇、第二轮 4 篇
【来源】获奖名单以 usenix.org 会议程序页上的 "Distinguished Paper Award Winner" 标记为准；每篇的题头截图、作者与单位取自会议论文集正式版
【口径】每篇的介绍依据论文摘要与正文写成，数字均为论文原文给出的结果

USENIX Security 一年两轮投稿，Distinguished Paper 不分方向评选。下面按研究对象把 9 篇分成四组，每篇先放论文题头，再说它做了什么。另外，其中一篇（Bridges to Self）同时拿下了今年的 Internet Defense Prize，奖金 2.5 万美元；大会还公布了 22 篇 runner-up 论文，本文不展开。

赶时间的话，可以先看这几篇：做 Web 隐私的看 **Bridges to Self**（Meta 和 Yandex 借 localhost 把网页身份和 App 账号连上）；做系统安全的看 **Download More RAM**（纯软件打穿 Windows 的虚拟化安全）；做协议的看 **Opossum**（不靠任何实现 bug 让 TLS 连接错位）。

## PROTOCOL|协议与基础设施（2 篇）

![Opossum Attack 论文题头](assets/headers/opossum.png)

### Opossum Attack: Application Layer Desynchronization using Opportunistic TLS
Robert Merget, Nurullah Erinola, Marcel Maehren, Lukas Knittel, Sven Hebrok, Marcus Brinkmann, Juraj Somorovsky, Jörg Schwenk | Technology Innovation Institute, Ruhr University Bochum, Paderborn University
HTTP、SMTP、POP3、FTP 这些协议最早都是明文的，后来补上 TLS 有两条路：一是给加密版本单开一个端口，一连上就握手（隐式 TLS，比如 HTTPS 的 443）；二是沿用原端口，先说明文，再用 STARTTLS 这类命令升级成 TLS（机会式 TLS）。这篇发现，==当同一个服务同时支持这两种方式时，TLS 的认证会被绕开==：纯中间人就能在握手之后影响双方交换的消息，让请求和响应错位。和以往针对 STARTTLS 的攻击不同，它**不依赖任何实现 bug**，只要通信一方支持机会式 TLS 就够了。作者对 HTTP（RFC 2817 的升级机制）给出了四个方向的利用方式。全网 IPv4 扫描显示，同时支持两种方式的服务器超过 300 万台；单看 HTTP，有 20121 台支持机会式升级，其中 539 台用同一域名提供 HTTPS，构成可利用的场景。

![Sliding into the Flight Deck's DMs 论文题头](assets/headers/cpdlc.png)

### Sliding into the Flight Deck's DMs: Practical Message Attacks on CPDLC
Mehdi Ziazi, Khalid Aleem, Harshad Sathaye, Martin Strohmeier | ETH Zurich, Independent, Cyber-Defence Campus armasuisse S+T
CPDLC 是管制员和飞行员之间的数据链通信，用标准化的文字消息下达改高度、改航向、移交频率等指令，在语音难以覆盖的洋区和繁忙空域尤其依赖它，==欧洲空域超过 85% 的商业航班在用，仅 2024 年 6 月就超过 60 万架次==。但它**没有任何加密**，安全主要靠协议复杂、资料不公开。作者做了首个基于软件无线电的全栈 CPDLC 地面站 cpdlc-gs，能冒充地面站向飞机上行发送假指令，也能发起大范围拒绝服务：用广播地址发一个断开帧，就能让当前关联在该地面站上的所有飞机同时掉线。为了验证，他们和空管服务方、航电厂商一起，用 Universal Avionics 的可认证真实设备搭了一套测试环境。按论文估算，一个 25 瓦的流氓地面站覆盖范围约 380 公里，只受视距限制。出于飞行安全考虑，作者没有公开攻击代码。

## SYSTEM|系统与硬件（2 篇）

![Download More RAM 论文题头](assets/headers/download-more-ram.png)

### Download More RAM: Dismantling Windows Operating System Defences with Mischievous Memory
Sam Collins, Tom Chothia, William Burgess, Marius Muench, David Oswald | University of Birmingham, Durham University
Windows 的虚拟化安全（VBS）是现代 Windows 桌面防御的基石：把一个"安全内核"放进虚拟机隔离起来，即使攻击者拿到管理员权限也碰不到它，代码完整性保护（HVCI）、凭据保护等都建在它上面。这篇提出的 Download More RAM 是一种**纯软件的内存别名攻击**，不需要物理接触：在使用最常见消费级内存条的机器上，==管理员可以借此任意读写内存，从安全内核、HVCI 到它保护的一切全部失守==。作者据此做了四个端到端案例，分别打 VBS 保护的进程、Windows Defender、杀毒和 EDR 软件、游戏反作弊，还演示了无需用户交互的一键脚本。受影响的内存厂商有三家，估计占高性能内存市场 55% 以上、游戏内存市场 70% 以上。微软为此分配了 CVE-2026-23670，补丁只能部分缓解。

![An Integer Overflow Endgame 论文题头](assets/headers/intoverflow-endgame.png)

### An Integer Overflow Endgame: Compiler and Architecture Support for Default-On Integer Overflow Mitigation
Zheng Zhang, Qi Ling, Kian Kasad, Brendan Ryan Sweeney, Deepak Gupta, Tal Garfinkel, Kazem Taram | Purdue University, UT Austin, Meta, Google
整数溢出检查在生产环境里几乎都是关着的，因为太贵：在 SPEC CPU 2017 整数测试上，UBSan 的溢出检查平均拖慢 14.9%，最坏情况 2.04 倍。这篇把开销拆成两部分并分别消掉。编译器这一侧，LLVM 用"内建函数加分支"表达溢出语义，会干扰大量中端优化；作者改用元数据记录溢出语义、IR 本身不变，==ARM 上平均开销从 13.9% 降到 3.6%，最坏情况从 95% 降到 10%==。硬件这一侧，现有指令集让"带检查的算术"要用两倍的微操作，作者提出很小的指令集扩展，让它只占一个微操作；在 x86 上配合扩展，SPEC 2017 平均开销约 0.3%，最坏 3.6%。结论是：整数溢出防护完全可以做到便宜到默认开启。

## WEBPRIV|Web、移动与隐私（3 篇）

![Bridges to Self 论文题头](assets/headers/bridges-to-self.png)

### Bridges to Self: Silent Web-to-App Tracking on Mobile via Localhost
Tim Vlummens, Aniketh Girish, Nipuna Weerasekara, Frederik Zuiderveen Borgesius, Gunes Acar, Narseo Vallina-Rodriguez | KU Leuven, IMDEA Networks Institute, Radboud University
浏览器和手机系统都靠沙箱把"网页"和"App"隔开。这篇发现，在安卓上 **Meta 和 Yandex 实际已经打通了这道墙**：网站里嵌的 Meta Pixel、Yandex Metrica 脚本，通过 HTTP、WebSocket、WebRTC 连到手机本机（localhost）上，正在监听的是 Facebook、Instagram 或 Yandex 自家的 App，网页里的匿名 Cookie 就这样和 App 里登录的真实账号绑在一起。清 Cookie、无痕模式、重置广告 ID、开 VPN、安卓工作资料隔离，全都挡不住。从欧盟和美国分别爬取，发现 15819 和 17368 个网站在建立 localhost 连接，其中 99% 以上来自 Meta；==75.8%（欧盟）的网站上，Meta Pixel 在用户点同意 Cookie 之前就发起了连接==，Yandex 是 84.4%。作者还评估了浏览器的修补和即将推出的本地网络访问权限提示，发现借 WebRTC 的 IPv6 地址和 .local 域名解析仍能绕过。论文附了法律分析，这篇同时获得了今年的 Internet Defense Prize。

![The State of Passkeys 论文题头](assets/headers/passkeys.png)

### The State of Passkeys: Studying the Adoption and Security of Passkeys on the Web
Louis Jannett, Andreas Mayer, Maximilian Westers, Vladislav Mladenov, Christian Mainka, Jörg Schwenk | Ruhr University Bochum, Heilbronn University of Applied Sciences, University of Wuppertal
Passkey 基于 FIDO2 和 WebAuthn，号称防钓鱼，越来越多网站在上线，但没人系统查过这些网站实现得怎么样。作者先建了持续更新的数据集 PASSKEYS-RADAR，追踪 2021 年以来 passkey 的部署，分析了 872 个支持 passkey 的网站，发现各家添加和删除 passkey 的流程差异很大，还有网站要求认证器使用已废弃的密码算法。再用自研工具 PASSKEYS-ATTACKER 在协议每一步篡改 WebAuthn 消息，集成 15 类攻击，其中 10 类此前没人测过。==在 103 个测试网站中，18 个存在 CVSS 评分为严重的漏洞，可以接管账号、删掉用户的 passkey 或把用户锁在外面；53 个至少有一个高危问题==。协议本身是安全的，出问题的是网站怎么接入它。

![LPG 论文题头](assets/headers/lpg.png)

### LPG: Raise Your Location Privacy Game in Direct-to-Cell LEO Satellite Networks
Quan Shi, Liying Wang, Prosanta Gope, Qi Liang, Haowen Wang, Qirui Liu, Chenren Xu, Shangguang Wang, Qing Li, Biplab Sikdar | National University of Singapore, Peking University, University of Sheffield, Beijing University of Posts and Telecommunications
手机直连低轨卫星（D2C）正在铺开：用户的身份在运营商手里，位置却被卫星运营方看得一清二楚，两边一拼就是精确的行踪。地面网络的隐私方案又放不进算力有限、高速运动的卫星。LPG 是首个面向直连卫星的协议层位置隐私方案，核心是"身份和位置解耦"：卫星运营方只提供连接、看不到用户是谁；地面运营商负责服务和计费、拿不到精确位置；用户可以自己选择向网络披露到哪一级的地理精度；两家之间的结算也用隐私保护的方式完成。==方案在一颗真实在轨卫星和商用手机上实现==，离线认证带来的额外时延平均约 140 毫秒，加上原本 40 到 300 毫秒的接入时延，仍在 500 毫秒的可接受线内。

## HUMAN|人的因素（2 篇）

![Rwandan Mobile Money 论文题头](assets/headers/rwanda-momo.png)

### Security and Privacy Considerations for Confirming Payments in Rwandan Mobile Money Systems
Oluwole A. Adewusi, Assane Gueye, Wallace S. Msagusa, Jema David Ndibwile, David Nkundineza, Okemawo Obadofin, Wilson Rutaremara, Blase Ur | Carnegie Mellon University Africa, University of Chicago
在卢旺达，买东西用手机移动钱包（MoMo）付款很普遍，付款后系统会给买卖双方各发一条确认短信。作者访谈了 30 位卢旺达商家老板和店员，发现==商家经常不看自己的手机，而是看顾客手机上的确认短信==：30 人里有 17 人至少在某些情况下这样确认收款。原因很现实：短信只发到老板手机、店员收不到；市场太忙；手机不在手边；短信延迟；还有对熟客的信任。问题是手机在顾客手里，翻出一张旧截图或伪造一条短信就能骗过去；而且确认短信里带着顾客的账户余额，隐私也跟着暴露。作者探索了替代流程，最受认可的是重新设计顾客端的确认界面：去掉余额（20 人强烈支持），加上一个只有商家知道的暗号（24 人支持）。

![Surveillance of Ugandan Anti-EACOP Protesters 论文题头](assets/headers/uganda-eacop.png)

### Information Security in Small-Scale Protests: Surveillance of Ugandan Anti-EACOP Protesters
Ntezi Mbabazi, Rikke Bjerg Jensen | Royal Holloway, University of London
东非原油管道（EACOP）在乌干达引发了以学生为主的小规模抗议。作者在坎帕拉做了五周田野调查，深度访谈了 13 名反 EACOP 的活动人士。他们面对的是多层的对手：国家监控、逮捕、信息泄露，以及对被绑架和酷刑的恐惧。==在他们看来，被捕几乎是预期之内的事，也是信息最可能失守的时刻==，所以防护不只是设备和通信层面的，而是渗进了日常生活：住临时住所以免有固定地址，经常换出行路线和交通方式，在公共场所和被捕时报假身份信息。这些决定大多由小团体自主作出，保护的不只是自己，也包括同伴。为保护受访者，研究数据不公开。

## TAKEAWAYS|几点判断

#### AI 最热，获奖为零

9 篇获奖论文里，没有一篇以 AI 或大模型为研究对象。这和同年的 CCS 形成鲜明对照：CCS 2026 的机器学习方向有 3 篇获奖，其中一篇是 Agent 工具选择攻击。USENIX 今年的 runner-up 名单里有 AI 相关的工作（比如 AIxCC 的 SoK），但最终拿奖的一篇都没有。从评委的选择看，USENIX 依然更看重"在真实系统上打出了实际后果"的工作，而 AI 安全论文大多还停留在基准和模型层面的评测。

#### 5 篇在拆"默认可信的地基"

TLS 升级机制（Opossum）、浏览器与 App 的进程隔离（Bridges to Self）、Windows 的虚拟化安全（Download More RAM）、航空数据链（CPDLC）、passkey 的网站接入（The State of Passkeys）。==它们有一个共同点：标准或机制本身没有错，出问题的是部署时的组合==：两种 TLS 方式同时开、localhost 不在隔离范围内、消费级内存条被当成可信硬件、网站接 WebAuthn 时少做了检查。这和 CCS 2026 Distinguished Paper 的主线几乎一致，两个会今年都在奖励"把被当成定论的防线重新打开"。

#### 两篇来自非洲田野，USENIX 的老传统

卢旺达移动支付和乌干达抗议者两篇，研究的都是资源受限、甚至处在国家监控下的人群。这类工作在 USENIX 几乎每年都有获奖：2019 年的人口贩卖幸存者、2021 年的性工作者、2023 年的约旦家庭。它们没有漏洞、没有工具，靠的是扎实的访谈和对具体处境的理解，这是 USENIX 和另外三个顶会最不一样的地方。

#### 防御篇只有两篇，但都上了真东西

整数溢出那篇在真实硬件和 gem5 上把开销压到可以默认开启；LPG 直接在在轨卫星上跑通。其余 7 篇都是攻击或测量。

#### 欧洲一作 5 篇，美国只有 1 篇

按第一作者单位：欧洲 5 篇（KU Leuven、波鸿鲁尔大学、ETH Zurich、伯明翰大学、伦敦大学皇家霍洛威），美国 1 篇（Purdue），亚洲 2 篇（新加坡国立大学、阿布扎比的 TII），非洲 1 篇（CMU Africa）。波鸿鲁尔大学 Jörg Schwenk 团队一年参与两篇（Opossum 和 Passkeys）。LPG 的作者里有北大和北邮。开源方面，4 篇拿到了 artifact 复现徽章；CPDLC 和乌干达两篇出于安全考虑明确不公开代码或数据，同样拿了奖。

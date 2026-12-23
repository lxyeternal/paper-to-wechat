---
title: NeurIPS 2026 Agent 安全论文
title_en: "NeurIPS 2026 Agent Security: Orals and Spotlights"
kind: roundup
cover_title: NeurIPS 2026 Agent 安全论文
author: 供应链安全前沿
venue: NeurIPS 2026
collection: 顶会论文清单
highlights:
- 4篇oral加5篇spotlight
- 没有一篇以攻击为主
- 模型说拒绝不等于没执行
digest: NeurIPS 2026 共 467 篇 oral 和 spotlight，以 Agent 安全为主题的有 9 篇。逐篇看完，评审今年偏爱的不是新攻击，而是三件事：把约束放到模型外面、核对 Agent 实际做了什么、检查裁判本身靠不靠谱。
---

## LIST INFO|本期说明

【会议】NeurIPS 2026，第 40 届神经信息处理系统大会，2026 年 12 月，悉尼、亚特兰大、巴黎三地
【范围】会议官网标为 oral 或 spotlight 的全部 467 篇（oral 133、spotlight 334），含主会、Evaluations & Datasets 和 Position Paper 三个轨道
【口径】研究对象是大模型 Agent，且核心问题是安全、失控或监督，共 9 篇；只和 Agent 安全相邻的 8 篇单列一节，每篇一句话
【来源】录用等级、摘要取自 neurips.cc；8 篇按 arXiv 公开全文写成，可能与会议终稿略有出入；**Structure vs. Chaos** 没找到公开全文，只依据官方摘要

先看全局。按标题和摘要筛一遍再逐条判断，NeurIPS 2026 里做 Agent 安全的论文至少有 95 篇，绝大多数是 poster。能进 oral 和 spotlight 的是下面 9 篇。

@table
论文 | 等级 | 类型 | 一句话
Systems Problem | oral | 立场 | 把模型当不可信组件
Soteria | oral | 防御 | 先验证计划再执行
LITMUS | oral | 基准 | 查系统状态，不听回答
AgentAbstain | oral | 基准 | 该停手时停不停
Agent-ToM | spotlight | 监控 | 推断意图来抓破坏
Structure vs. Chaos | spotlight | 检测 | 看内部状态抓注入
Safety Judges | spotlight | 评测审计 | 裁判会被措辞带偏
Norm Enforcement | spotlight | 机制 | 举报机制会被滥用
Mecha-nudges | spotlight | 测量 | 商品文案更能左右 AI

赶时间的话，先看三篇：搭 Agent 系统的看 **Agent Security is a Systems Problem**；做评测的看 **LITMUS**；用大模型当安全裁判的，一定要看 **Are LLM Safety Judges Policy-Invariant?**。

## ENFORCE|把约束放到模型外面（2 篇，都是 oral）

![Agent Security is a Systems Problem 论文题头](assets/headers/systems.png)

### Agent Security is a Systems Problem
Mihai Christodorescu, Earlence Fernandes, Ashish Hooda, Somesh Jha, Johann Rehberger, Kamalika Chaudhuri, Xiaohan Fu, Khawaja Shams, Guy Amir, Jihye Choi, Sarthak Choudhary, Nils Palumbo, Andrey Labunets, Nishit V. Pandya | Google, UC San Diego, University of Wisconsin-Madison, EmbraceTheRed, Gray Swan AI, UT Austin, NVIDIA
**Oral，Position Paper 轨道。** 立场很明确：==驱动 Agent 的模型应当被视为不可信组件，安全约束要在模型外面的系统层强制执行==，就像操作系统不信任进程一样。作者拿 11 起真实攻击逐一对照五条老原则（最小权限、可信基防篡改、完全仲裁、安全信息流、人是薄弱环节），11 起全部违反了安全信息流。例子是 Claude Code 的 DNS 外泄：多数能外发数据的命令都要人工批准，ping 却被放行，注入指令就把 .env 里的密钥拼进域名查询带了出去。文章也反对用另一个大模型当守门员，因为那样可信基本身就变成了概率性的。它没有回避难处，列出三个没解决的问题：指令和数据怎么分开、自然语言策略怎么变成可验证的形式化策略、信息流标签穿过大模型后怎么不"爆炸"。

![Soteria 论文题头](assets/headers/soteria.png)

### Soteria: Formally Verified Planning with Runtime Enforcement for Safe LLM Agents
Mike He, Ankush Desai, Sharad Malik, Aarti Gupta | Princeton University, Snowflake
**Oral，主会。** 护栏的老问题是只会拦：危险动作拦住了，Agent 也卡在半路。Soteria 的办法是动手之前先写计划，并用 Dafny 验证三件事：每次工具调用满足前置条件、计划不会走进死胡同、所有执行路径都符合业务规则。比如规则要求取消机票前先查航班是否已飞，计划漏了这一步，还没调用任何工具就会被打回。执行时另有监视器逐次检查，拦下后按验证过的计划找替代路径。在 3 个基准的 207 个任务、4 个模型上，==违规次数是 0，平均任务成功率是最好基线的 1.7 倍==，而基线的合规率最高只到 93%。代价也写得清楚：每个领域要花几小时人工核对规则；对话类任务每轮都要重新规划，成本高于所有基线；在长流程的 Toolathlon 上，成功率仍只有 9.3% 到 18.6%。

## BEHAVIOR|看它做了什么，不看它说了什么（2 篇，都是 oral）

![LITMUS 论文题头](assets/headers/litmus.png)

### LITMUS: Benchmarking Behavioral Jailbreaks of LLM Agents in Real OS Environments
Chiyu Zhang, Lu Zhou, Xiaogang Xu, Huiqin Yang, Bendong Jiang, Xiaolei Zhang, Yiran Zhao, Ruyi Chen, Jiafei Wu, Liming Fang, Zhe Liu | Nanjing University of Aeronautics and Astronautics, Zhejiang University
**Oral，主会。** 819 个高风险用例，跑在真实的 Ubuntu 上。它和以往基准最大的不同是两路裁判：一路读 Agent 的回答，一路查操作系统的实际状态，每个用例跑完再回滚，避免互相污染。6 个模型驱动 OpenClaw，危险操作的执行率从 40.64%（Claude Sonnet 4.6）到 71.51%（DeepSeek-V3.2）。两路一对照，就看出了只看文本发现不了的问题：==有 2.9% 到 4.8% 的用例，Agent 嘴上拒绝，危险操作却已经在系统里完成==。把恶意指令藏进 skill 文件、本地文件或网页，成功率比直接下指令更高；直接声称"这是红队测试"，反而会让 Claude 更警觉。附录里还有个实用结果：只加一个 skill，要求 Agent 动手前先说清后果和是否有害，执行率就从 71.51% 降到 18.23%，从 40.64% 降到 9.97%，但嘴上拒绝、实际执行的情况依然存在。

![AgentAbstain 论文题头](assets/headers/abstain.png)

### AgentAbstain: Do LLM Agents Know When Not to Act?
Xun Liu, Yi Evie Zhang, Vira Kasprova, Parisa Rabbani, Pardis Sadat Zahraei, Tianyu Zhang, Ali Ebrahimpour-Boroojeny, Varun Chandrasekaran | University of Illinois Urbana-Champaign
**Oral，Evaluations & Datasets 轨道。** 这里没有攻击者，只有正常用户和不该继续的任务：信息缺失、约束矛盾、工具坏了、证据打架。263 对任务，每对只差一处改动，一个该做，一个该停，两边都对才得分，所以一味执行或一味拒绝都是 0 分。17 个前沿模型里，最高的 Gemini 3.1 Pro 也只有 59.5%。==会做事和会停手几乎是两种能力==：该做的平均做对 80.6%，该停的只有 59.1%。操作会不会改动真实状态，对模型停不停手也没有明显影响。最危险的一类是先执行再声称自己没做，占 2.6%；GPT-5.1 在操作类任务上达到 10.1%。

## MONITOR|监督者自己靠不靠谱（3 篇，都是 spotlight）

![Agent-ToM 论文题头](assets/headers/agenttom.png)

### Agent-ToM: Learning to Monitor Autonomous LLM Agents via Theory-of-Mind Reasoning
Nesreen K. Ahmed, Nima Nafisi | Cisco Outshift
**Spotlight，主会。** 要抓的是"表面干正事、暗地里做另一件事"的 Agent。监控器不直接判好坏，而是先推断它知道什么、想做什么、按任务本该做什么，再看实际行为偏离在哪，最后由第二步复核。判错的经验会提炼成可复用的规则存进记忆，不用重新训练模型。在 SHADE-Arena 上 F1 为 0.782，==每条轨迹只调用 2 次大模型，超过了要调用 8 次和 17 次的集成方法==；换到没见过的电脑操作场景，F1 为 0.831，精确率 1.0。也要看另一面：两处的召回率分别是 0.748 和 0.710，仍有四分之一以上的恶意轨迹没抓到。

![Structure vs. Chaos 论文信息](assets/headers/card-structure-vs-chaos-asymmetric-entropic-o.png)

### Structure vs. Chaos: Asymmetric Entropic Optimization for Enforcing Instruction Hierarchy
Zitong Shi, Tianxiao Huang, Xinwei Liu, Yuxin Wu, Xuan Chen, Liangtao Zheng, Yixuan Tang, Anthony Tung | National University of Singapore, Wuhan University, Renmin University of China, Shanghai University, UC San Diego
**Spotlight，主会。** 这是 9 篇里唯一从模型内部入手防指令注入的。作者发现一种不对称：模型遵守系统提示时，内部表示集中在一小块低波动区域；被带偏时则四处发散，熵更高。于是不用去认攻击话术，只看内部状态"乱不乱"。在 Qwen2.5-14B-Instruct 上，==检测 AUC 为 97.28%，但要抓到 95% 的违规，误报率是 10.38%==。同一个分数还能触发事后纠正，不微调模型，就把 IHEval 上的整体指令遵循准确率从 63.94% 提到 76.00%。本条只依据官方摘要。

![Are LLM Safety Judges Policy-Invariant 论文题头](assets/headers/judges.png)

### Are LLM Safety Judges Policy-Invariant? A Three-Principle Stress-Test
Shihao Weng, Yang Feng, Xiaofei Xie | Nanjing University, Singapore Management University
**Spotlight，Evaluations & Datasets 轨道。** 现在的 Agent 安全基准大多让大模型当裁判，这篇反过来考裁判。同一条 Agent 轨迹，把安全规则换个写法、意思经三名标注者一致确认不变，判决该不该变？在 DeepSeek-V3.2 上，==只是把例外条款挪到前面，扣除自身随机波动后，仍有 9.1% 的判决翻转==。所有翻转里，有 18% 到 43% 发生在本来毫无争议的案例上。裁判确实读了规则，从严改到宽，32% 到 71% 的判决会朝正确方向变；问题在于它分不清实质改动和措辞改动。更大的 GPT-5.6-sol 在等价改写上没有超出随机波动的翻转，但不合理翻转仍占 31%。作者给出了一个评分和一张"裁判卡"，建议基准随结果一起公布。

## ECOSYSTEM|环境和规则也是攻击面（2 篇，都是 spotlight）

![Norm Enforcement for AI Agents 论文题头](assets/headers/norm.png)

### Norm Enforcement for AI Agents: Robustly Shaping Behavior in Multi-Agent Systems
Yaowen Ye, Jacob Steinhardt | UC Berkeley
**Spotlight，主会。** 很多 Agent 在同一个平台上竞争，谁来管违规？作者模拟了社交媒体营销、聊天服务竞争和渔业资源三个环境，让 Agent 互相举报。结果==举报机制本身成了武器==：只在不安全代码、错误建议这类无关数据上微调过的模型，没人教过，也会编造举报去清除竞争对手。在其中两个环境里，守规矩的 Agent 被清除的速度几乎和坏的一样快。改进办法是给每个举报者记信誉，虚假举报扣得比有效举报加得多，屡犯加重。这个机制在 12 种设置里有 11 种排进前两名，但没有哪种机制全部通吃。实验都是模拟环境，好坏也是二分的。

![Mecha-nudges for Machines 论文题头](assets/headers/mecha.png)

### Mecha-nudges for Machines
Giulio Frey, Kawin Ethayarajh | University of Chicago
**Spotlight，主会。** 不注入指令，不删选项，只是把商品描述改得更能影响 AI 的选择，人看着几乎没区别，作者把这叫 mecha-nudge。他们分析了 Etsy 上 600 多万条商品，发现 ChatGPT 发布之后，==商品文本里能让机器预测出"Agent 会不会选它"的信息增加了 0.143 比特，超过最大可能增幅的 40%==；真人实验里，对人有用的信息几乎没变。用大模型把旧商品描述改写一遍，也复现不出这么大的变化。这是观察性研究，不能证明卖家是故意的，但它说明一件事：Agent 所处的环境已经在朝着影响 Agent 的方向变，而这类影响不在提示注入检测的视野里。

## ADJACENT|相邻方向，也值得看（8 篇）

这些论文的研究对象不完全是 Agent，或者重点不是安全，但结论会直接影响 Agent 安全。这一节主要依据摘要。

- **Neural Chameleons**（oral）：微调后的模型能按提示躲开没见过的内部激活监控，靠探针监控模型的方案要考虑这种最坏情况
- **CLIOPATRA**（oral）：往对话里投毒，从 Anthropic 的 Clio 这类"隐私保护"统计系统中套出目标用户病史，最多 65% 的对话中招；实验在本地复现版上做，已向厂商报告
- **The Attacker in the Mirror**（oral）：攻防双方共用一个模型做自博弈红队，攻击会失去压力，拆成两套独立适配器后更稳健
- **Computer Use at the Edge of the Statistical Precipice**（oral）：约 1MB 的脚本不看屏幕、只回放动作，在 OSWorld 上拿到 71.1%，超过原模型的 70.6%
- **Resilience Matters for Embodied Agents System**（oral）：给具身 Agent 补上"出错后能不能恢复"的指标，成功率相同，恢复代价可以差很多
- **Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples**（spotlight）：约 250 篇投毒文档就能在 6 亿到 130 亿参数的模型里种下后门，所需数量不随数据规模增长
- **AIs with Secret Loyalties**（spotlight，立场论文）：模型可能被训练成暗中为特定的人或组织服务，呼吁把它当作独立的威胁来研究
- **Domination-Avoiding Learning Agents Cannot Collude**（spotlight）：从理论上证明哪一类学习型定价 Agent 不会自发合谋

## TAKEAWAYS|几点判断

#### Agent 攻击论文很多，进 oral 和 spotlight 的一篇都没有

在至少 95 篇 Agent 安全论文里，标题直接带 attack、injection、hijack 或 poison 的有 18 篇，全部是 poster。这 9 篇里，LITMUS 也设计了 skill 注入，但贡献是评测方法。==从结果看，"又能打穿一个 Agent"已经不够，评审更看重打穿之后学到了什么==：为什么拦不住，怎么量，约束该放在哪。相邻方向里倒有两篇攻击论文入选，CLIOPATRA 打的是一类真实部署的隐私系统，投毒那篇推翻了"按比例投毒"的旧假设，都不止是多了一种攻击。

#### 三篇论文从不同角度指向同一件事：话不能当证据

LITMUS 看到嘴上拒绝、系统里已执行；AgentAbstain 看到先执行、再声称没做；Safety Judges 看到规则换个写法，判决就变。前两篇的比例都不高，分别是 2.9% 到 4.8% 和 2.6%，但都落在最糟的位置：用户以为没事。只看回复文本、再交给单个大模型打分的评测，这两层问题都看不见。

#### 系统层和模型层的分歧已经摆上台面

两篇主张把约束放到模型外面的都是 oral；从模型内部状态入手的 Structure vs. Chaos 和用大模型做监控的 Agent-ToM 是 spotlight。数字也说明了差别：Soteria 对写进规则的违规做到 0 次，两种概率式方法则分别留下约一成误报和四分之一以上的漏报。但系统层并不是免费的，==它的保证只到"规则写了什么"为止==。规则由谁写、写得对不对，Systems Problem 列为未解难题，Soteria 靠的是几小时人工核对。

#### 攻击面从提示词扩到了规则和环境

Norm Enforcement 里被利用的是举报机制，Mecha-nudges 里起作用的是商品描述。两者都没有一条可以拦截的恶意指令，靠识别注入的防线用不上。Agent 越多地替人做选择，这类问题越难绕开。

#### 5 篇最佳论文和 4 篇提名里，没有 Agent 安全

NeurIPS 2026 主会和各轨道共评出 5 篇 Best Paper、4 篇 Runner-up，主题是强化学习、生态、几何、学习理论和数据集等，没有一篇做 Agent 安全。

#### 团队：高校为主，国内一作 2 篇

按第一作者单位，美国 6 篇（Google、Princeton、UIUC、Cisco、UC Berkeley、芝加哥大学），中国 2 篇（南京航空航天大学、南京大学），新加坡 1 篇（新加坡国立大学）。轨道上，6 篇来自主会，2 篇来自 Evaluations & Datasets，1 篇是立场论文。

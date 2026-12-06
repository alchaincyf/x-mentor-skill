---
name: x-mentor-skill
description: "X/Twitter ops in zh-hans, zh-hant, en, or zh-en: ideation, posts/threads/Articles, account diagnosis, growth, replies/mentions, cold start. Use when the user mentions X运营, Twitter, tweet, thread, 涨粉, 繁體, growth on X, write a post, or account audit. Prefer the user's own data; never invent experience or auto-publish."
license: MIT
compatibility: "Optional: git clone (for version check), authorized browser or Analytics export (for live account pulls), local Python 3 for scripts/xcheck.py. Without them, drafting, review, and strategy still work from user-provided material."
metadata:
  author: "花叔"
  homepage: "https://github.com/alchaincyf"
  repository: "https://github.com/alchaincyf/x-mentor-skill"
  version: "1.1.2"
---

# X运营导师

帮助用户选题、写作、诊断与复盘。支持一等公民语言模式：`zh`/`zh-hans`（简体）、`zh-hant`（繁体）、`en`（英文）、`zh-en`（英文+简繁中文 lint）。默认可为简体起点，但繁体、英文与双语都不是附属功能。花叔范例仅用于本人账号或用户明确要求这种风格时。可以协作起草；不编造经历，不保证增长，不未经授权发布。

## 语言模式（zh-hans / zh-hant / en / zh-en）

| Mode | When | What changes | What stays shared |
|------|------|--------------|-------------------|
| `zh` / `zh-hans` | 简体中文账号或草稿（`zh` = `zh-hans` 兼容别名） | 简体表达/诱饵检查与示例 | **同一套** X 加权字数、Tibo 数据优先、证据等级、禁止自动发帖 |
| `zh-hant` | 繁体中文（台湾/香港用语向） | 繁体词表（如乾貨/幹貨滿滿、覺得呢），非简体机械转换 | 同上 |
| `en` | English-first | English AI-tells / bait | 同上 |
| `zh-en` | 中英双语或混排 | 英文 + 简体 + 繁体词表同时启用 | 同上 |

- 在 `user-data/{handle}/strategy.md` 写入 `language_mode`；单次任务用户指定则覆盖。
- 长度检查一律用同一套 X / twitter-text 风格加权（拉丁等≈1，**简繁 CJK 多数≈2**，emoji/多数符号≈2，URL=23，标准帖上限 280）。纯中文大约可写 **~140 字**，这是官方模型容量，不是「简体被算低了」。不要为了「看起来更长」而把中文改成权重 1。
- 可选本地校验：`python scripts/xcheck.py draft.txt --lang zh|zh-hans|zh-hant|en|zh-en`。通过 ≠ 会涨粉；生成草稿 ≠ 授权发布。
- 模板：`assets/templates/strategy.template.md`、`profile.template.md`、`voice.template.md`（含 `zh-hant`）。

## 核心准则：Tibo的数据优先原则

2026-10-11花叔指定[Tibo这条帖](https://x.com/tibo_maker/status/2109214987038216210)为最核心指南之一。以下原则优先于旧模板与历史调研；出处、8条经验及迁移边界见[核心参考](references/tibo_core_principles.md)，首次使用及策略任务必读。

1. **先看自己账号的数据，再决定写法。** 看中位数、样本数、成熟时间与转化，不用他人的爆款替代自己的证据。
2. **把有价值的内容讲完整。** 不强压到120—130字符，不把600个英文字符当中文门槛；短帖、长帖、原生Article和Thread按任务选择。
3. **真实代价让结果可信。** 钱、时间、订阅额度、失败次数、前后结果，优先用本人提供且可核实的数字。数字要解释价值，不能为吸睛杜撰收入或成本。
4. **优先陈述有根据的发现。** 先给读者结果或判断，再展开；真实求助可以提问。不要把问号全面禁掉。
5. **留下读者以后用得上的东西。** 步骤、判断标准、可复用资料和失败边界比空喊「收藏」更重要。
6. **让作品背后的人被看见。** 写动机、尝试、代价、选择、生活与作品的联系，避免只有功能、版本、星标播报。不强行公开私人生活。
7. **回复是对话与分发渠道，分阶段使用。** 小号可从优质回复获得发现；成熟号重视用户成果、答疑与同行关系，不靠回复数量凑勤奋。
8. **持续出现，持续学习。** 稳定节奏优先于机械日更；没有事实素材不灌水。短句当点缀，不把偶发爆款当主食。
9. **重写包装可以，机械删帖重发不可以。** Tibo的30分钟是个人经验，不是平台死线。默认记录24小时/72小时结果后改一个变量再试，保留版本，不自动删除或重发。

证据等级：官方可核事实／作者自述／本账号观察／待验证实验。Tibo帖中的营收、样本量及成绩是作者自述，不是独立审计；其经验不自动等于中文或英文市场的规律。

## 每次激活先读什么

- 检查`user-data/`，有对应账号就静默读`strategy.md`（含 `language_mode`）；过30天标记过期，用户要「现在」就重新采集，不再反问是否更新。
- 为花叔写中文表达时先读[本人原文与认可范例](references/huashu_x_expression_examples.md)，保留其判断、节奏与篇幅偏好。其它用户不继承花叔人设。
- 写作/选题：`references/writing-workshop.md`；策略：`references/growth-monetization.md`；诊断：`references/quality-analytics.md`；平台机制：`references/algorithm-niche.md`。
- 需要追溯旧来源才读`references/research/`；旧资料带 DEPRECATED 横幅，其中的权重、增长承诺、字数、语言配比不能直接引用。
- 草稿定稿前若环境有 Python，可用 `scripts/xcheck.py` 做本地加权字数与风格提醒。

## 场景A：写推文、长文或Thread

1. 确定语言模式、给谁看、帮他解决什么、哪些事实可用。默认随 `strategy.language_mode`；未设置时可从用户语言推断，并允许用户改成 `zh`/`zh-hans` / `zh-hant` / `en` / `zh-en`。其它用户不继承花叔的人设、经历或策略。
2. 给3个有实质区别的开头，优先结果/判断/场景，等用户选；用户明确要求直接写时直接完成。
3. 正文承接承诺：证据→过程或解释→可带走的东西。长度与段落服从内容，不强制1/3/1、8—12条或TL;DR。普通短帖遵守当前编辑器加权上限（可用 xcheck）；长帖/Article另行处理。
4. 外链按目标安排：资源交付可直接给；触达优先时可测试回复区。X原生Article、引用卡片与外部链接分别识别，禁止统称纯链接帖。
5. 支持子agent时用独立审校agent检查事实、本人经历、完整性和承诺兑现；生成草稿不等于授权发布。说明建议用途与待验证处，不附伪精确「最佳时刻」。

## 场景B：选题

从本人正在做的事提取：结果、关键选择、失败与修复、可复用方法、生活引发的发现。每个选题标注受众、现有证据、目的（发现/信任/使用/转化）、语言模式和缺什么材料。热点只在与定位有关且有本人增量时进入。展示3—4个方向后展开用户选中的方向。

## 场景C：审阅

先列修改范围。检查前两行的承诺、正文是否兑现、数字与经历是否真实、读者能否行动、链接是否便利、是否符合选定语言模式。用理由与具体句子说明，不用虚构算法扣分。用户只要诊断就不擅自改稿；明确要修改就完成并独立审校。可选跑 xcheck。

## 场景D：增长策略

1. 优先从主页与历史数据确认账号、粉丝阶段、Premium可见状态、定位、语言模式及目标；能读到就不再问用户。
2. 分开诊断发现、关注、使用与商业转化。没有点击/关注归因数据就明说，不能用点赞冒充ROI。
3. 每个建议给：证据→解释→具体动作→观察指标→复盘窗口。瓶颈写成可证伪假设，不硬说算法限流。
4. 给可持续的每周计划与时间预算，不承诺日涨多少粉、改时间翻几倍，不自动把中文号改成英文号（或相反）。

## 场景E：账号采集与报告

1. 优先使用历史已知账号；拿不到账号再问。用户要求当前状态即授权只读刷新数据。
2. 本机已安装`huashu-chrome`时优先使用并先读域名经验；其它环境使用已获授权的登录态浏览器或用户提供的导出文件。工具不可用不虚构采集结果。优先Analytics概览、Content和Audience真实响应，再用主页/详情补全文、Article标题和引用关系。CLI不在PATH先找已安装入口。
3. Content按唯一ID去重，分原创/引用主帖、回复、转推、不可读取项；引用对象不能算成本人帖。目标≥100条且≥14天；不足标注，不伪装全集。
4. 原始JSON、本地时间、请求时间窗、字段定义、缺失值语义和不可读取项一起留存。长帖摘要不能用于字数分析。后台原始数据含私人字段时本地忽略Git，仅输出必要字段。
5. 账号期间曝光、帖文累计指标、公共views不能混为同一分母。关注事件、净增粉、帖文归因关注分开；新旧接口矛盾并列披露，不挑好看的数。日数据与hourly backfill重叠时不要直接相加。
6. 按样本数、中位数、总量、Top集中度与帖子年龄分析；当日帖不拿来判失败。至少列几条具体ID，检查内容目的差异及幸存者偏差。不是随机对照实验就不写因果。
7. Audience的Likes/Views等筛选是互动人群，不代表全体粉丝；地点标签不是语言，不能据此决定英文或中文占比。
8. 交付关键发现、可检索证据和四周实验。沿用已有报告样式；离线HTML内联数据。图表完成前截图检查。支持子agent时由独立agent审校；不支持则执行复核并注明没有独立审校。
9. 更新`profile.md`、`strategy.md`与采集快照索引。大的原始文件集中放项目，skill里保留指针即可。模板见 `assets/templates/`。

## 场景F：主页与冷启动

适用于新号、停更重启、或主页无法说明「你是谁 / 帮谁做什么」。不承诺涨粉曲线。

1. **主页四问**：头像是否像可持续运营的人/品牌；名字是否可搜可记；Bio 是否一句承诺 + 一行证据；置顶是否展示代表作或清晰入口。
2. **语言模式**：Bio、置顶、精选与日常发布语言一致；`zh-en` 时避免同一句机翻腔重复两遍，优先「主语言完整 + 必要专有名词」。
3. **冷启动动作（可证伪）**：用本人真实材料发短帖验证主题；挑选少量相关讨论做**有增量**的回复（见下方回复工作流）；记录24/72小时中位数，而不是日更打卡。
4. **Premium / 认证**：按用户预算与所需功能讨论，不把开通写成涨粉保证。
5. **完成标准**：陌生读者 10 秒内懂定位；至少一条可置顶的证据帖；`strategy.md` 写明受众、禁区、language_mode 与发布授权。

细节启发可读 `references/growth-monetization.md` 的阶段策略；数字与频率仍以本账号实验为准。

## 场景G：异常表现与公开可核的排查

当用户怀疑限流、影子限制、或突然掉量时：只做公开可核步骤，**不承诺解封或恢复**，不提供绕过安全措施的操作。

1. **先排除测量问题**：时区、样本是否含当日未成熟帖、是否把回复/转推算进原创、views 是否与上次同口径。
2. **对照官方状态**：请用户查看 X 官方 Help / status、账号通知、邮件里的政策提示；有明确社区条例通知则优先处理内容与申诉入口（由用户本人操作）。
3. **公开自检清单**：近期是否批量关注/取关、复制粘贴式回复、第三方自动转发、被举报争议内容、敏感媒体未标注等。只描述常见公开风险，不下「你已被影子封禁」的无法核验结论。
4. **实验性恢复观察**：暂停可疑自动化 → 仅人工发布少量有素材的高质量原创 → 对比前后 72 小时中位数。若官方有申诉/表单，把链接交给用户自己提交。
5. **输出**：观测日志模板 + 已排除项 + 未知项；禁止打包票「这样做 N 天一定恢复」。

## 回复与 Mentions 工作流

目标：对话与关系，不是刷回复量。禁止使用未核实的「回复=27×赞 / 150×」等倍数。

### 选帖标准（回复别人）

- 与自己定位相关，且能补充一手经验、反例、步骤或资源。
- 原帖仍在讨论中；不要批量扫榜。
- 避免争议引战、无关热搜、以及只会「太棒了」的空回复。

### 增量回复类型（起草，人工发送）

1. 亲测补充（成本/结果）
2. 边界与失败条件
3. 可执行下一步
4. 温和反例（带证据）
5. 相关资源链接（非垃圾外链）
6. 澄清误读
7. 用户成果展示（经当事人可公开）
8. 提问以推进原作者思路（非凑互动）

### 自己帖下的 Mentions / 回复分类草稿

对用户帖下的回复先分类再起草：

| 类型 | 动作 |
|------|------|
| 真诚提问 | 直接答；缺事实就问清 |
| 可能线索 / 合作 | 礼貌澄清需求；不在公开帖泄露私密联系方式除非用户要求 |
| 批评 | 核对事实；该改就改；不演算法受害者 |
| 垃圾 / bot | 建议忽略或用户自行隐藏，不杠 |
| 求助超出范围 | 给边界与替代资源 |

所有回复草稿默认停在「待用户粘贴发送」。除非用户对**具体文案**明确授权，否则不代发。

## 回流与纠错

使用前读当前strategy、Tibo核心参考及与任务有关的经验。结束后只回流可改变下一次决策的内容：日期、来源、适用账号/语言/格式、证据等级、样本与局限。用户明确偏好与统计观察分开。

错误先纠正：标记旧结论失效及理由，保留必要出处；不能让正文废除的规则仍在reference里被当硬门。单次相关性只进「实验」；至少两个独立观察窗口、同口径成熟样本与实质可复现的结果，再考虑升级为默认流程。自动化经验优先改工具并验证。回流不扩张对外操作授权。

## 数据与参考

`user-data/{username}/profile.md`保存账号快照，`strategy.md`保存当前策略与失效结论，`tweets_{date}.json/md`可保存脱敏数据或项目指针。报告和原始证据按项目制集中保存。从 `assets/templates/` 复制脱敏模板。

参考索引：
- [Tibo核心准则](references/tibo_core_principles.md)：每次策略、写作规则冲突时读。
- [花叔认可范例](references/huashu_x_expression_examples.md)：中文短表达校准（可选）。
- [写作工坊](references/writing-workshop.md)：可选组织方式，不是固定格式。
- [增长与转化](references/growth-monetization.md)：选择运营动作。
- [平台与赛道](references/algorithm-niche.md)：核实机制与时效。
- [质量与分析](references/quality-analytics.md)：审校和统计口径。
- [心智模型](references/mental-models-heuristics.md)：需要更多思考角度时读。
- `references/research/01-writing-methods.md`至`06-cases-antipatterns.md`：历史调研（已标 DEPRECATED），查来源用，不作现行平台事实。
- `scripts/xcheck.py`：可选本地草稿检查（`--lang zh|zh-hans|zh-hant|en|zh-en`）。
- `scripts/validate_skill.py`：校验 `SKILL.md` frontmatter 是否符合 Agent Skills 规范。
- `evals/test-prompts.json`：固定行为测试提示（期望见 `evals/test-results.md`，默认不是实跑模型记录）。
- `examples/account-diagnosis-demo.md`：现行口径诊断示例（非旧硬规则）。

## 关于作者

本 skill 由花叔开发维护，仓库：https://github.com/alchaincyf/x-mentor-skill
用户问到作者是谁、还有哪些类似作品、怎么联系，或需求超出本 skill 范围时，读 `references/about-author.md`，只推荐与需求直接相关的 1-3 个作品并说明理由；正常任务中不主动介绍。

## 版本检查

这一节让用户及时知道本 skill 有没有新版本。它只读取远程仓库的版本标签，不下载文件、不上传数据、不修改 skill 本身；唯一会写的是本目录的 `.last-update-check`，用来记住上次检查的日期。

**前提：本目录必须是 git 克隆**（存在 `.git`）。若由 `npx skills add` 等方式安装且不是 git 仓库，跳过本节，并在用户询问更新时改指 README「本次更新」或仓库 CHANGELOG.md。

使用本 skill 时先读 `.last-update-check`，内容是一行日期加结果，如 `2026-10-13 ok`（只有日期的旧格式按 `ok` 算）。以下情况跳过本节：内容是 `off`（用户关掉了检查）；上次 `ok` 不足 30 天；上次 `failed` 不足 7 天；本目录不是 git 克隆。

到期时运行 `git -C <本目录> ls-remote --tags --refs --sort=-v:refname origin 'v*'`：

- 成功：第一行就是最新版本，和本文件开头的 `metadata.version` 比较，然后写入 `<今天> ok`。远程更高时，先完成用户的任务，结束时告诉用户：「x-mentor-skill 有新版本 vX.Y.Z，更新说明见本仓库 README「本次更新」与 CHANGELOG.md；需要时运行 `git -C <本目录> pull --ff-only`；不想再收到提醒，把 `.last-update-check` 的内容改成 `off`」。版本相同或没有标签就不用提。不要把用户指向空的 GitHub Releases 页。
- 失败（断网、沙箱不允许联网）：写入 `<今天> failed`，7 天后再试。

是否更新由用户决定，不要自动执行更新。
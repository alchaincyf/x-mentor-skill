# X导师.skill

<!-- Hero image served from jsDelivr CDN (upstream master). Not bundled in the skill package. -->
<!-- https://cdn.jsdelivr.net/gh/alchaincyf/x-mentor-skill@master/assets/hero.gif -->

![hero](https://cdn.jsdelivr.net/gh/alchaincyf/x-mentor-skill@master/assets/hero.gif)

*动画由 huashu-design skill 制作（展示用；经 CDN 加载，skill 包内不再附带 hero.gif）*

> 用自己账号的数据校正写法，让真实经历与可复用价值成为内容的核心。  
> 语言模式一等公民：**zh-hans（简体，`zh` 别名）/ zh-hant（繁体）/ en / zh-en**（共享同一套 X 加权字数；简繁 CJK 同为权重约 2）。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Standard-green)](https://agentskills.io)
[![skills.sh](https://img.shields.io/badge/skills.sh-Compatible-blue)](https://skills.sh)
[![Multi-Runtime](https://img.shields.io/badge/Runtime-Claude%20Code%20·%20Codex%20·%20Cursor%20·%20OpenClaw%20·%20Hermes-blueviolet)](#安装)
[![Nuwa](https://img.shields.io/badge/Made%20with-女娲.skill-orange)](https://github.com/alchaincyf/nuwa-skill)

**女娲的第一个「非人类」作品。不是蒸馏一个人，是蒸馏一个领域。**

基于 Nicolas Cole、Dickie Bush、Sahil Bloom、Justin Welsh、Dan Koe、Alex Hormozi  
六位创作者的方法论 + Tibo的实战复盘 + X平台一手资料，  
提炼核心心智模型、决策启发式、完整的选题-写作-增长操作手册。

[使用示例](#使用示例) · [语言模式](#语言模式-zh-hans--zh-hant--en--zh-en) · [安装](#安装) · [xcheck](#可选本地检查-xcheck) · [校验与测试](#校验与测试) · [本次更新](#本次更新) · [蒸馏了什么](#蒸馏了什么) · [调研来源](#调研来源)

> 🌐 **官方图文指南 & 安装速查**：[中文指南 →](https://www.huasheng.ai/skills/x-mentor-skill/?utm_source=github&utm_medium=readme&utm_campaign=x-mentor-skill) ｜ [English Guide →](https://www.huasheng.ai/en/skills/x-mentor-skill/?utm_source=github&utm_medium=readme&utm_campaign=x-mentor-skill)

---

## 本次更新

### 2026-12-06（1.2.0）

- 拆成薄路由 `x-mentor-skill` + 子 skill `x-mentor-write` / `x-mentor-diagnose`（共享 `references/`）。
- `assets/hero.gif` 改为 jsDelivr CDN，缩小 skill 包体积。
- 本地目录应命名为 `x-mentor-skill` 以符合 Agent Skills `name` 规范。

### 2026-12-06（1.1.2）

- 增加 12 条固定测试提示（`evals/test-prompts.json`）和期望行为说明（`evals/test-results.md`，并非实跑模型成绩）。
- 增加 `scripts/validate_skill.py`（Agent Skills frontmatter 校验）与 xcheck 用例（`python scripts/test_xcheck.py`）。

### 2026-12-06（1.1.1）

- 新增多模式 **`zh-hant`（繁体）**；`zh` 作为 `zh-hans` 兼容别名保留。
- 加权审计：简繁 CJK 均为权重 2（同长句子加权相同）。纯中文约 ~140 字上限是官方模型容量，**不是**简体被算低；未放宽计数器。
- `xcheck` / README / SKILL / 模板同步繁体词表与说明。

### 2026-12-06（1.1.0）

- Frontmatter `name` 与目录统一为 **`x-mentor-skill`**（符合 [Agent Skills](https://agentskills.io/specification)）。
- 增加 `license: MIT` 与 `compatibility`（无浏览器/Analytics/git 时仍可做文案与策略）。
- **zh / en / zh-en** 三种模式起步；长度共用 X 风格加权计数。
- 新增可选 `scripts/xcheck.py`、`assets/templates/`、场景 F/G、回复与 Mentions 工作流。
- 重写诊断示例；research 文件加 DEPRECATED 横幅；版本提示改指本 README / [CHANGELOG.md](CHANGELOG.md)（不再指向空的 Releases）。

### 2026-10-11

将[Tibo的这次内容复盘](https://x.com/tibo_maker/status/2109214987038216210)纳入核心指南：以自己的数据修正写作习惯，重视完整表达、真实代价、可复用指南、个人经历与持续投入。作者个案和平台事实分别标记，不直接照搬英文市场结果。

- 取消120—130字符、外链必须进回复、默认60%英文、固定Thread长度等硬限制。
- 不再把算法预测概率的权重理解成「一个回复等于多少赞」。
- 30分钟低表现不自动删帖重发；默认按24小时、72小时观察，再测试一个变量。
- 账号诊断区分主帖、回复、原生Article与外链，区分曝光、归因关注、净增粉和使用行为。
- 增加经验回流与失效纠错；花叔表达范例是可选的个人风格参考，不是所有用户的人设。

本次进行了独立规则试跑与统计复核，修复了参考文件中的冲突。它们验证规则一致性与计算口径，不代表已经通过运营实验验证涨粉效果。账号后台原始数据、私有策略文件及本地报告不包含在仓库中；保留公开化的迁移示例与表达范例。

---

## 语言模式（zh-hans / zh-hant / en / zh-en）

一个 skill，多种可选模式（不是分叉仓库）：

| Mode | 适用 | 差异 | 共用 |
|------|------|------|------|
| `zh` / `zh-hans` | 简体为主（`zh`≡`zh-hans`） | 简体风格/诱饵检查 | **同一套** X 加权字数、Tibo、不自动发帖 |
| `zh-hant` | 繁体（台湾/香港用语向） | 繁体词表，非简体机械转换 | 同上 |
| `en` | English-first | English AI-tells / bait | 同上 |
| `zh-en` | 中英双语或混排 | 英文 + 简体 + 繁体词表 | 同上 |

**关于「简体权重很低」：** 审计确认简繁汉字在计数器里都是权重 2（例如「你好」=4，「繁體你好」=8，与同字数简体一致）。标准帖上限 280 加权单位，因此纯中文大约 ~140 字，拉丁字母约 280 字——这是 X/twitter-text 公开模型，不是 bug。不会为了「显得更能写」而把中文改成权重 1。

在 `strategy.md` 里设置 `language_mode`，或在单次任务里指定。默认可以是简体起点，但繁体、英文与双语是一等公民。

---

## 使用示例

「我想写800字中文项目复盘，正文放开源地址。」（`zh-hans`）

「我想用繁體寫一則產品復盤 Thread。」（`zh-hant`）

→ 先核实真实结果与经历，按内容需要讲完整，把链接放在方便使用的位置，不强压成短帖。

「Write a launch post in English from these metrics; do not invent numbers.」（`en`）

→ Keep claims tied to provided evidence; offer three distinct openers; stop at draft.

「发了30分钟不火，要删了重发吗？」

→ 不把30分钟当生死线；记录24/72小时表现，检查开头承诺与正文交付，有新的价值再调整。

「分析我的X账号，给出下个月怎么发。」

→ 使用获授权的后台或导出数据，报告样本、时间窗、统计口径和缺失项，再给具体动作与验证办法，不保证增长。

---

## 安装

本 skill 基于开放的 [Agent Skills](https://agentskills.io) 协议，可在任何 skills-compatible 的 AI agent runtime 中运行（Claude Code、Codex、Cursor、OpenClaw、Hermes Agent、CodeBuddy、Workbuddy、Gemini CLI、OpenCode 等）。

### 方式一：一行命令（推荐，跨 runtime 自动检测）

```bash
npx skills add alchaincyf/x-mentor-skill
```

通用 CLI 安装器（[vercel-labs/skills](https://github.com/vercel-labs/skills)）会自动识别当前 runtime 并把 skill 放到正确目录。需要指定 runtime 时加 `-a claude-code` / `-a codex` / `-a cursor` / `-a openclaw` 等参数。

> 注：`npx skills add` 安装结果常常**不是**完整 git 克隆，此时 skill 内的「版本检查」会跳过；请看本 README「本次更新」或 [CHANGELOG.md](CHANGELOG.md)。

### 方式二：手动安装

<details>
<summary>展开查看各 runtime 的 skills 目录</summary>

| Runtime | 安装路径 |
|---|---|
| Claude Code | `~/.claude/skills/x-mentor-skill/` |
| Codex CLI | `~/.codex/skills/x-mentor-skill/` |
| Cursor | `~/.cursor/skills/x-mentor-skill/` |
| OpenClaw | `~/.openclaw/workspace/skills/x-mentor-skill/` |
| Hermes Agent | 跑该 runtime 的 install 脚本或 clone 到其 skills 目录 |

```bash
git clone https://github.com/alchaincyf/x-mentor-skill <对应路径>
```

</details>

### 方式三：作为参考资料使用

即使 runtime 不支持 Agent Skills 自动加载，你也可以把 `SKILL.md` 的内容粘贴进对话——它本质就是一份 markdown + YAML frontmatter。

### 使用

装好后，告诉你的 agent：「帮我写条推文」「X策略」「推特怎么涨粉」「write an X thread in English」「分析我的X账号」即可激活。需要时声明 `language_mode=zh-hant`、`en` 或 `zh-en`。

---

## 可选本地检查：xcheck

标准库 Python 3，无第三方依赖：

```bash
python scripts/xcheck.py draft.txt --lang zh          # alias of zh-hans
python scripts/xcheck.py draft.txt --lang zh-hans
python scripts/xcheck.py draft.txt --lang zh-hant
python scripts/xcheck.py draft.txt --lang en
python scripts/xcheck.py draft.txt --lang zh-en
echo "Ship the demo, then write the post." | python scripts/xcheck.py --lang en
```

- **共用**：X 风格加权长度（拉丁等≈1，**简繁 CJK 多数≈2**，emoji≈2，URL=23，标准帖上限 280；纯中文约 ~140 字）。
- **按模式**：AI 腔 / 互动诱饵等风格提醒（zh-hans、zh-hant、en、zh-en 词表不同）。
- 通过 ≠ 算法保证；草稿 ≠ 授权发布。

---

## 校验与测试

```bash
python scripts/validate_skill.py --all   # 根路由 + skills/* frontmatter
python scripts/test_xcheck.py        # 加权与 lint 用例（含简繁等权）
```

行为提示词（给 agent 用的固定场景，不是自动打分）在 [`evals/test-prompts.json`](evals/test-prompts.json)，期望见 [`evals/test-results.md`](evals/test-results.md)。


---

## 蒸馏了什么

### 与人物Skill的区别

| 维度 | 人物Skill（如乔布斯.skill） | 主题Skill（X导师.skill） |
|------|---------------------------|------------------------|
| 蒸馏对象 | 一个人的思维方式 | 一个领域的方法论 |
| 信息来源 | 围绕一个人的6维度调研 | 6位顶级从业者 + 平台算法数据 |
| 输出风格 | 模拟该人语气回答 | 中性专业，给操作手册 |
| 核心价值 | 用别人的眼睛看你的问题 | 给你可直接执行的行动计划 |

### 6个核心心智模型

| 模型 | 一句话 | 来源 |
|------|--------|------|
| 精益验证飞轮 | 先发tweet验证，数据好再扩展 | Cole/Bush + Sahil + Hormozi + Welsh |
| 注意力工程 | 前两行说明价值，正文兑现承诺 | Cole + Hormozi(Value Equation) |
| 品类创造 | 不找赛道挤进去，创造只有你的品类 | Cole(Snow Leopard) + Koe(Niche of One) |
| 价值前置 | 把秘密免费给出去，卖执行 | Hormozi + Welsh + Sahil |
| 公开建造 | 把过程变成内容，观众变成利益相关者 | levelsio(Build in Public) + swyx(Learn in Public) |
| 系统化复利 | 用模板替代灵感，让产出可预测 | Welsh(Content OS) + Koe(2 Hour Writer) |

### 核心准则与平台事实

具体规则见[SKILL.md](SKILL.md)、[Tibo核心参考](references/tibo_core_principles.md)和[平台机制](references/algorithm-niche.md)。

X官方说明排序权重作用于预测概率，并非原始互动次数，因此不能将回复兑换成点赞。早期调研文件保留供追溯并标 DEPRECATED，不作当前算法事实；未核实的时段、频率与语言比例均需本账号验证。

---

## 调研来源

### 操作层 references（按职责）

| 文件 | 职责 |
|------|------|
| `references/tibo_core_principles.md` | Tibo 核心准则与迁移边界 |
| `references/huashu_x_expression_examples.md` | 可选的花叔中文表达校准 |
| `references/writing-workshop.md` | 短帖 / Hook / Thread / 选题（可选手法） |
| `references/algorithm-niche.md` | 平台机制速查 + AI 赛道 |
| `references/growth-monetization.md` | 增长与变现启发 |
| `references/quality-analytics.md` | 质量清单、统计口径、报告 |
| `references/mental-models-heuristics.md` | 心智模型与启发式 |
| `references/about-author.md` | 作者与相关作品（按需） |

### 调研层 research（历史资料，已标 DEPRECATED）

| 文件 | 职责 |
|------|------|
| `01-writing-methods.md` … `06-cases-antipatterns.md` | 2026-04 调研底稿，仅追溯来源；禁止当现行平台事实 |

### 核心人物

- **Nicolas Cole** — Ship 30 for 30联创，Lean Writing / 4A / Category Design
- **Dickie Bush** — Atomic Essay / 75-25
- **Sahil Bloom** — 内容飞轮 / 费曼式写作
- **Justin Welsh** — Content OS / 系统化运营
- **Dan Koe** — Niche of One / 2 Hour Writer
- **Alex Hormozi** — Hook-Retain-Reward / Value Equation

信息源已排除知乎/微信公众号/百度百科。

---

## 这个Skill是怎么造出来的

由 [女娲.skill](https://github.com/alchaincyf/nuwa-skill) 生成——但这次不是蒸馏一个人，是蒸馏一个领域。

想蒸馏其他主题？安装女娲：

```bash
npx skills add alchaincyf/nuwa-skill
```

---

## 仓库结构

```
x-mentor-skill/
├── README.md
├── CHANGELOG.md
├── SKILL.md                      # 薄路由（name: x-mentor-skill）
├── LICENSE
├── skills/
│   ├── x-mentor-write/SKILL.md   # 写作子 skill
│   └── x-mentor-diagnose/SKILL.md
├── scripts/
│   ├── xcheck.py
│   ├── validate_skill.py         # 支持 --all 校验根 + skills/*
│   └── test_xcheck.py
├── evals/
├── assets/
│   └── templates/                # hero.gif 已改为 CDN，不在包内
├── references/                   # 子 skill 共享
├── examples/
└── user-data/                    # gitignored
```

---

## 更多.skill

### 人物Skill

| 人物 | 领域 | 安装 |
|------|------|------|
| [乔布斯.skill](https://github.com/alchaincyf/steve-jobs-skill) | 产品/设计/战略 | `npx skills add alchaincyf/steve-jobs-skill` |
| [马斯克.skill](https://github.com/alchaincyf/elon-musk-skill) | 工程/成本/第一性原理 | `npx skills add alchaincyf/elon-musk-skill` |
| [纳瓦尔.skill](https://github.com/alchaincyf/naval-skill) | 财富/杠杆/人生哲学 | `npx skills add alchaincyf/naval-skill` |
| [芒格.skill](https://github.com/alchaincyf/munger-skill) | 投资/多元思维/逆向思考 | `npx skills add alchaincyf/munger-skill` |
| [费曼.skill](https://github.com/alchaincyf/feynman-skill) | 学习/教学/科学思维 | `npx skills add alchaincyf/feynman-skill` |
| [塔勒布.skill](https://github.com/alchaincyf/taleb-skill) | 风险/反脆弱/不确定性 | `npx skills add alchaincyf/taleb-skill` |
| [张雪峰.skill](https://github.com/alchaincyf/zhangxuefeng-skill) | 教育/职业规划/阶层流动 | `npx skills add alchaincyf/zhangxuefeng-skill` |

### 主题Skill

| 主题 | 领域 | 安装 |
|------|------|------|
| **X导师.skill** | X/Twitter运营全栈 | `npx skills add alchaincyf/x-mentor-skill` |

---

## 许可证

MIT — 随便用，随便改，随便蒸馏。

---

## 关于作者

**花叔 Huashu** — AI Native Coder，独立开发者，代表作：小猫补光灯（AppStore 付费榜 Top1）

| 平台 | 链接 |
|------|------|
| 🌐 官网 | [bookai.top](https://bookai.top) · [huasheng.ai](https://www.huasheng.ai) |
| 𝕏 Twitter | [@AlchainHust](https://x.com/AlchainHust) |
| 📺 B站 | [花叔](https://space.bilibili.com/14097567) |
| ▶️ YouTube | [@Alchain](https://www.youtube.com/@Alchain) |
| 📕 小红书 | [花叔](https://www.xiaohongshu.com/user/profile/5abc6f17e8ac2b109179dfdf) |
| 💬 公众号 | 微信搜「花叔」 |

*Your next $10K/hr mentor doesn't need to be human.*

MIT License © [花叔 Huashu](https://github.com/alchaincyf)

Made with [女娲.skill](https://github.com/alchaincyf/nuwa-skill)
---
name: x-mentor-skill
description: "Router for X/Twitter ops (zh-hans, zh-hant, en, zh-en): route writing to x-mentor-write, diagnosis/growth/cold-start to x-mentor-diagnose; replies/mentions and language mode. Use when the user mentions X运营, Twitter, tweet, thread, 涨粉, 繁體, growth on X, write a post, or account audit."
license: MIT
compatibility: "Optional: git clone (version check), authorized browser or Analytics export, Python 3 for scripts/xcheck.py. Bundle also provides skills/x-mentor-write and skills/x-mentor-diagnose."
metadata:
  author: "花叔"
  homepage: "https://github.com/alchaincyf"
  repository: "https://github.com/alchaincyf/x-mentor-skill"
  version: "1.2.0"
---

# X运营导师（路由）

薄路由 skill：先定语言模式与任务类型，再加载对应子 skill。不编造经历，不保证增长，不未经授权发布。花叔范例仅在本人账号或用户明确要求时使用。

## 语言模式（一等公民）

| Mode | 说明 |
|------|------|
| `zh` / `zh-hans` | 简体（`zh` 为兼容别名） |
| `zh-hant` | 繁体（台湾/香港用语向） |
| `en` | English |
| `zh-en` | 英文 + 简繁 lint |

长度一律用同一套 X 风格加权（拉丁≈1，**简繁 CJK≈2**，URL=23，上限 280；纯中文约 ~140 字）。可选：`python scripts/xcheck.py draft.txt --lang …`。

## 路由

| 用户意图 | 加载 |
|----------|------|
| 写推文 / Thread / Article / 选题 / 审阅文案 / 回复与 Mentions 草稿 | [`skills/x-mentor-write/SKILL.md`](skills/x-mentor-write/SKILL.md) |
| 账号诊断 / 增长策略 / 采集报告 / 主页冷启动 / 异常排查 | [`skills/x-mentor-diagnose/SKILL.md`](skills/x-mentor-diagnose/SKILL.md) |
| 只问「这个 skill 是什么 / 怎么装」 | 本文件 + README |

混合任务：先路由主意图，必要时两个子 skill 都读。共享资料在仓库根目录 [`references/`](references/)（含子 skill 通过 `../../references/` 引用）。

## 核心准则（始终有效）

优先遵循 [`references/tibo_core_principles.md`](references/tibo_core_principles.md)：数据优先、证据等级、停用旧硬规则（120–130 字、外链教条、回复=Nx 赞、30 分钟删帖重发等）。生成草稿 ≠ 授权发布。

## 每次激活

1. 读 `user-data/{handle}/strategy.md`（含 `language_mode`）若存在。
2. 按上表路由到子 skill；不要把花叔人设套到其他用户。
3. `references/research/` 仅追溯，已标 DEPRECATED，不作现行平台事实。

## 版本检查

前提：本目录是 git 克隆。非 git（如部分 `npx skills add`）则跳过，改指 README「本次更新」或 [CHANGELOG.md](CHANGELOG.md)。

读 `.last-update-check`；`off` / 近 30 天 `ok` / 近 7 天 `failed` 则跳过。到期运行：

`git -C <本目录> ls-remote --tags --refs --sort=-v:refname origin 'v*'`

远程更高时任务结束后提示：更新见 README / CHANGELOG；`git pull --ff-only`；可把 `.last-update-check` 写成 `off`。不要指向空的 GitHub Releases（上游）。是否更新由用户决定。

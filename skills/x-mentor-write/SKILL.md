---
name: x-mentor-write
description: "Write X/Twitter posts, threads, Articles, topic ideas, copy review, and reply/mentions drafts in zh-hans, zh-hant, en, or zh-en. Use when drafting tweets, threads, hooks, or replies. Prefer user evidence; never invent experience or auto-publish."
license: MIT
compatibility: "Optional Python 3 for ../../scripts/xcheck.py. Shared references at ../../references/."
metadata:
  author: "花叔"
  homepage: "https://github.com/alchaincyf"
  repository: "https://github.com/alchaincyf/x-mentor-skill"
  version: "1.2.0"
  parent: "x-mentor-skill"
---

# X运营 · 写作

由根路由 [`../../SKILL.md`](../../SKILL.md) 在写作类任务时加载。共享准则见 [`../../references/tibo_core_principles.md`](../../references/tibo_core_principles.md)。

## 语言模式

尊重 `strategy.language_mode` 或用户指定：`zh`/`zh-hans`、`zh-hant`、`en`、`zh-en`。长度共用 X 加权（简繁 CJK≈2）。可选校验：

`python ../../scripts/xcheck.py draft.txt --lang zh-hans|zh-hant|en|zh-en`

## 场景A：写推文、长文或 Thread

1. 定语言模式、受众、可用事实。其它用户不继承花叔人设。
2. 默认给 3 个实质不同的开头；用户要求直接写则直接完成。
3. 正文：证据→过程/解释→可带走的东西。不强制 1/3/1、8–12 条、TL;DR。
4. 外链按目标安排；区分原生 Article、引用卡片与外链。
5. 草稿 ≠ 授权发布。不附伪精确「最佳时刻」。

## 场景B：选题

从本人正在做的事提取结果/选择/失败与修复/方法。标注受众、证据、目的、语言模式与缺口。展示 3–4 个方向。

## 场景C：审阅

先列修改范围。查承诺兑现、事实、可行动性、链接便利、语言模式。用户只要诊断就不擅自改稿。

## 回复与 Mentions（起草，人工发送）

禁止未核实倍数（27×/150×）。选帖要相关且有增量。增量类型：亲测补充、边界、下一步、温和反例、资源、澄清、用户成果、推进式提问。自己帖下分类：真诚提问 / 线索 / 批评 / bot / 超范围。默认停在待粘贴发送。

## 按需读取（仓库共享）

- [`../../references/writing-workshop.md`](../../references/writing-workshop.md)
- [`../../references/huashu_x_expression_examples.md`](../../references/huashu_x_expression_examples.md)（仅花叔或明确要求）
- [`../../references/mental-models-heuristics.md`](../../references/mental-models-heuristics.md)
- 模板：[`../../assets/templates/`](../../assets/templates/)

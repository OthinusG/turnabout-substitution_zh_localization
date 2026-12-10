# 修改索引

记录每个已验收批次与术语调整，作为交付审计依据。状态：`pending` / `in-progress` / `accepted`。

## 批次记录

| 批次 | 范围 | 条数 | 状态 | 告警 | 校验 | commit | 日期 |
| --- | --- | ---: | :---: | --- | --- | --- | --- |
| B01 | 系统文本与开场 | 655 | pending | — | — | — | — |
| B02 | scene3judge.talk–scene12judge.talk | 621 | pending | — | — | — | — |
| B03 | scene13.examine–scene23.script | 559 | pending | — | — | — | — |
| B04 | scene24ematestimony1.script–scene33.script | 659 | pending | — | — | — | — |
| B05 | scene34fishertestimony1.script–scene44.script | 688 | pending | — | — | — | — |
| B06 | scene45.script–scene56Strings.move | 621 | pending | — | — | — | — |
| B07 | scene56Strings.present–scene60.talk | 635 | pending | — | — | — | — |
| B08 | scene60a.script–scene70.move | 697 | pending | — | — | — | — |
| B09 | scene70ema.examine–scene77ema.move | 674 | pending | — | — | — | — |
| B10 | scene77ema.present–scene86-presentevidence.script | 614 | pending | — | — | — | — |
| B11 | scene86-witnesscall.script–scene89erlenmeyertestimony3.script | 622 | pending | — | — | — | — |
| B12 | scene89erlenmeyertestimony4.script–scene89erlenmeyertestimony7.script | 580 | pending | — | — | — | — |
| B13 | scene89erlenmeyertestimony9.script–scene98.script | 660 | pending | — | — | — | — |
| B14 | scene99.script–scene103.script | 676 | pending | — | — | — | — |
| B15 | scene104.script–scene116.script | 606 | pending | — | — | — | — |
| B16 | scene117.script–specialendgameover | 165 | pending | — | — | — | — |
| U01 | PSP 程序界面文本 | 168 | pending | — | — | — | — |

验收时填写：实际修改条数、剩余告警数、`validate_corpus.py` 结果、commit 哈希、日期。

## 术语调整记录

格式：日期 · 条目 · 旧 → 新 · 影响范围 · 依据 · 执行批次。

| 日期 | 条目 | 变更 | 影响范围 | 依据 | 批次 |
| --- | --- | --- | --- | --- | --- |
| 2026-12-10 | 初始化 | 建立术语表 v0（含「待确认」项） | — | 04 界面姓名表 + 证物档案 | M0 |

## 结构变更记录

仅记录走 `AGENTS.md` 第 5 节流程的基线重建。初始化除外。

| 日期 | 变更 | 原因 | 基线版本 | commit |
| --- | --- | --- | --- | --- |
| 2026-12-10 | 建立基线 v1（270 单元 / 9,900 条） | 项目初始化 | schema 1 | — |

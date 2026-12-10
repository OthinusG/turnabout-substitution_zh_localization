# 修改索引

记录每个已验收批次与术语调整，作为交付审计依据。状态：`pending` / `in-progress` / `accepted`。

## 批次记录

| 批次 | 范围 | 条数 | 状态 | 告警 | 校验 | commit | 日期 |
| --- | --- | ---: | :---: | --- | --- | --- | --- |
| B01 | 系统文本与开场 | 655 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B02 | scene3judge.talk–scene12judge.talk | 621 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B03 | scene13.examine–scene23.script | 559 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B04 | scene24ematestimony1.script–scene33.script | 659 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B05 | scene34fishertestimony1.script–scene44.script | 688 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B06 | scene45.script–scene56Strings.move | 621 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B07 | scene56Strings.present–scene60.talk | 635 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B08 | scene60a.script–scene70.move | 697 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B09 | scene70ema.examine–scene77ema.move | 674 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B10 | scene77ema.present–scene86-presentevidence.script | 614 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B11 | scene86-witnesscall.script–scene89erlenmeyertestimony3.script | 622 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B12 | scene89erlenmeyertestimony4.script–scene89erlenmeyertestimony7.script | 580 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B13 | scene89erlenmeyertestimony9.script–scene98.script | 660 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B14 | scene99.script–scene103.script | 676 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B15 | scene104.script–scene116.script | 606 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| B16 | scene117.script–specialendgameover | 165 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| U01 | PSP 程序界面文本 | 168 | accepted | 0 | 0 error | HEAD | 2026-12-10 |
| T01 | 全库人名统一（含 04 界面） | 186 | accepted | 117（95 超宽 + 22 既有半角引号） | 0 error | 257a326 | 2026-12-10 |

验收时填写：实际修改条数、剩余告警数、`validate_corpus.py` 结果、commit 哈希、日期。

T01 说明：189 处替换 / 186 条记录 / 83 个文件（04 界面 1 条）；`build_merged.py --check` 通过；仅 `[译文]` 行变化；顺带修复 scene67.examine.txt:20 一处超宽，未新增超宽。

## 术语调整记录

格式：日期 · 条目 · 旧 → 新 · 影响范围 · 依据 · 执行批次。

| 日期 | 条目 | 变更 | 影响范围 | 依据 | 批次 |
| --- | --- | --- | --- | --- | --- |
| 2026-12-10 | 初始化 | 建立术语表 v0（含「待确认」项） | — | 04 界面姓名表 + 证物档案 | M0 |
| 2026-12-10 | Wits（Rhea/Nathan） | 政实→安挞番（通称）；全名去空格/间隔号 | 49 处 + 界面 1 处 | 正文主导称呼、自称「叫我安挞番就行」 | T01 |
| 2026-12-10 | Erlenmeyer | 绍平→罪幸（通称）；保留 Robert/Bobby 用名 3 处 | 44 处 | 原文 Erlenmeyer 指姓；scene60a:74、scene117:229、credits:172 为用名语境 | T01 |
| 2026-12-10 | Strings | 宗先→高旋草（通称）；新增 Gerald＝高旋草青晶 | 19 处 | 证言中「宗先先生」实指姓；保留自称与宗先事务所 | T01 |
| 2026-12-10 | Chambers | 述之卓佳统一（去空格/间隔号/倒序）；述之审判长 | 9 处 | 英文 token 顺序 | T01 |
| 2026-12-10 | Poole / Skye | 直秤秀、宝月茜全名连写；裸「茜」→宝月 | 15 处 | 名仅用于英语用名语境 | T01 |
| 2026-12-10 | Meekins / Fisher / Snow | 原灰进、茗柏寺栽户人、雪见未实 | 11 处 | 姓名顺序与去空格 | T01 |
| 2026-12-10 | Gramarye / Clooney / Flay / Dewinn | 布英该、凤芝、苏·弗莱、达斯汀·德温 | 9 处 | 主流译法统一；地名「剑域凤芝」保留 | T01 |
| 2026-12-10 | Justice / Gavin / Daryan / 罪门 | 王泥喜法介、牙琉响也、大庵、罪门恭介确认 | 3 处 | 全库已一致，仅补空格修正 | T01 |

## 结构变更记录

仅记录走 `AGENTS.md` 第 5 节流程的基线重建。初始化除外。

| 日期 | 变更 | 原因 | 基线版本 | commit |
| --- | --- | --- | --- | --- |
| 2026-12-10 | 建立基线 v1（270 单元 / 9,900 条） | 项目初始化 | schema 1 | — |

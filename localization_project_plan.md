# 润色项目计划

目标：对《逆转的替代》PSP 中文机翻文本完成全量润色，并在不拆包、不回导的前提下交付格式可回写的文本。

- 图例：`[ ]` 未开始 · `[x]` 已完成 · `[~]` 进行中
- 批次清单与文件映射以 `tsv/batch_index.tsv`、`tsv/batch_files.tsv` 为准。
- 每个批次的完成标准见 `localization_standards.md` 第 8 节。

## M0 初始化（2026-12-10）

- [x] 盘点语料：9,900 条 / 269 分场景文件 / 306 汉化剧本 / 209 英文备份。
- [x] 核验中文译文与汉化脚本逐行一致（9,732/9,732）。
- [x] 核验英文原文与英文备份（8,298/8,971 完全一致，其余为结构性差异）。
- [x] 建立可编辑源（分场景 + 04）与合并件生成器，字节级复现 01–03。
- [x] 冻结基线 `analysis/baseline.json`；校验器 0 error。
- [x] 建立批次分解、术语表、规范与索引。
- [x] 发布初始基线到远端仓库。
- [x] 全库人名统一（T01）：18 组姓名/术语，189 处替换、186 条记录；术语表定稿，0 error、117 warning。

## M1 试点批次（B01 子集）

先在一个小范围跑通「润色 → 合并 → 校验 → 索引」闭环，再处理 B01 其余文件。

- [ ] P0 试点子集：`check_ht5files`、`check_psychprofile`、`credits`、`scene1`（154 条）
  - 覆盖：按钮、居中文案、`{center}`/`{next}`/多行、片尾人名表。
  - 完成检查：校验 0 error；按钮文案人工复核；修改索引新增一条试点记录。
- [ ] B01 其余文件（501 条）：`evidence`、`gameover`、`macro*`、`phoneconvo`、`scene2`–`scene3judge.present`。

## M2 剧本批次 B02–B09

| 状态 | 批次 | 范围（分场景文件） | 条数 |
| :---: | --- | --- | ---: |
| [ ] | B02 | scene3judge.talk–scene12judge.talk（33 个文件） | 621 |
| [ ] | B03 | scene13.examine–scene23.script（25 个文件） | 559 |
| [ ] | B04 | scene24ematestimony1.script–scene33.script（10 个文件） | 659 |
| [ ] | B05 | scene34fishertestimony1.script–scene44.script（11 个文件） | 688 |
| [ ] | B06 | scene45.script–scene56Strings.move（21 个文件） | 621 |
| [ ] | B07 | scene56Strings.present–scene60.talk（18 个文件） | 635 |
| [ ] | B08 | scene60a.script–scene70.move（29 个文件） | 697 |
| [ ] | B09 | scene70ema.examine–scene77ema.move（36 个文件） | 674 |

## M3 终盘批次 B10–B16

| 状态 | 批次 | 范围（分场景文件） | 条数 |
| :---: | --- | --- | ---: |
| [ ] | B10 | scene77ema.present–scene86-presentevidence.script（27 个文件） | 614 |
| [ ] | B11 | scene86-witnesscall.script–scene89erlenmeyertestimony3.script（7 个文件） | 622 |
| [ ] | B12 | scene89erlenmeyertestimony4.script–scene89erlenmeyertestimony7.script（4 个文件） | 580 |
| [ ] | B13 | scene89erlenmeyertestimony9.script–scene98.script（10 个文件） | 660 |
| [ ] | B14 | scene99.script–scene103.script（5 个文件） | 676 |
| [ ] | B15 | scene104.script–scene116.script（15 个文件） | 606 |
| [ ] | B16 | scene117.script–specialendgameover（3 个文件） | 165 |

## M4 界面文本 U01

| 状态 | 批次 | 范围 | 条数 |
| :---: | --- | --- | ---: |
| [ ] | U01 | `04_PSP程序界面文本_仅汉化.txt`（full_stage.c / game.c / platform_psp.c） | 168 |

要求：

- 只改 `[译文]`；保留 `%d` 等占位符与按键符号（○×△□、START、L/R）。
- 界面用词与术语表一致（法庭纪录、证言、威慑、指证、出示、设定、附页等）。
- 不修改任何 C 源码；本仓库只交付文本。

## M5 全量终验

- [ ] `python3 scripts/validate_corpus.py`：0 error；告警逐条说明。
- [ ] `python3 scripts/build_merged.py --write` 后 `--check` 通过。
- [ ] 全量人工抽查：每批次随机 10 条对照原文；UI 文本全检；术语全检。
- [ ] 更新修改索引（每批次一条，含条数、告警、commit）。
- [ ] 输出交付说明：交付文件清单（269 分场景 + 01–04 合并件）、格式契约、回写由上游执行。

## 风险与未决项

| 风险 | 影响 | 处置 |
| --- | --- | --- |
| 无游戏内验证 | 文本宽度/显示效果无法实测 | 以 20 全角字/段为硬性写作约束；超宽告警清零或记录 |
| 未闭合引号、`#MC:` 注释 | 不可擅自修复，可能影响解析 | 保持原状，规范第 2 节明文禁止改动 |
| 专名背景（局长、罪门）无本地英文对照 | 术语依据不足 | 已按界面名与现有译文固化写法；不阻塞润色 |
| 既有半角引号 22 处 | 可能截断字符串 | 润色时改为 `“”`；校验器禁止新增 |
| 下游回写工具行为未知 | 交付格式不兼容风险 | 交付保持与上游提取件格式完全一致 |

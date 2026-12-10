# AGENTS.md

本文件定义本仓库的编辑边界、工作流和完成标准。项目背景见 `README.md`，长期决策见 `MEMORY.md`。

## 1. 任务范围

- 唯一任务：润色中文译文，即 `01_润色用提取txt/分场景_txt/` 与 `04_PSP程序界面文本_仅汉化.txt` 中的 `[译文]` 内容。
- 明确不做：拆包、提取、回导/回写、ISO 或 Homebrew 打包、修改 PSP C 源码、存档兼容与 build_id 处理。
- `回导工具/` 不在版本控制内（见 `.gitignore`），不得依赖、执行或修改。
- `02_原剧本文件_汉化版/` 与 `03_原剧本文件_英文原版/` 是只读参考，不编辑。
- 只改 `[译文]` 行。以下内容一律不得改动：`[文件名:行号] <类型>` 头部、`[原文]` 行、文件分隔线与文件顺序、文件编码与换行。

## 2. 格式契约

- UTF-8 无 BOM，CRLF 换行，文件以 CRLF 结尾。
- 非 `{n}` 控制码必须原样保留并保持顺序（`{p60}`、`{c900}`、`{e...}`、`{sfx...}`、`{sound...}`、`{f}`、`{s ...}`、`{center}`、`{next}`、`{delay2}` 等）；`{n}` 可按语感调整位置。
- 对话译文保留首尾 ASCII 双引号；正文内引号使用中文全角 `“”`、`‘’`；禁止新增半角双引号。
- 既有脚本存在未闭合引号与 `#MC:` 注释尾串，均属上游原状，保持不动。
- 选项 `<选项·无result同步原标签>` 保留 `li ` 前缀；按钮保留 `gui Button ` 前缀；界面文本保留 `%d` 等 printf 占位符。
- 对话每段（`{n}` 之间）宽度不超过 20 个全角字（ASCII 计 0.5）。

## 3. 批次工作流

1. 从 `tsv/batch_index.tsv` 领取批次；文件清单见 `tsv/batch_files.tsv`。
2. 润色对应分场景文件（只改 `[译文]`）。
3. `python3 scripts/build_merged.py --write` 重新生成合并件 01–03。
4. `python3 scripts/validate_corpus.py`，必须 0 error；warning 逐条判断，数量记录在修改索引中。
5. 更新 `localization_modification_index.md`（批次、条数、校验结果、commit）并勾选 `localization_project_plan.md`。
6. 提交，信息格式 `polish(B03): <中文摘要>`。

## 4. 完成标准

- 校验器 0 error；`build_merged.py --check` 通过。
- 译文记录数与基线一致，术语与 `tsv/glossary.tsv` 一致；新增术语先改表再改文本。
- 修改索引与计划已同步更新。
- 无游戏内验证步骤（超出范围）；不得声称做过未执行的游戏内检查。

## 5. 例外流程

需要改变结构（例如修正提取错误、调整记录定位）时：

1. 在修改索引与 MEMORY.md 中说明原因和影响范围；
2. 使用 `python3 scripts/validate_corpus.py --write-baseline --force` 重建基线；
3. 单独提交该结构变更，不与润色混在同一提交中。

## 6. 常用命令

```bash
python3 scripts/build_merged.py --check     # 合并件是否与分场景源同步
python3 scripts/build_merged.py --write     # 重新生成 01–03
python3 scripts/validate_corpus.py          # 全量校验（0 error 才算通过）
```

## 7. 禁止事项

- 不提交 `tmp/`、`__pycache__/`、`.DS_Store`、`回导工具/`。
- 不修改 `analysis/baseline.json` 除非走第 5 节例外流程。
- 不批量重排文件、不重命名分场景文件、不改变 04 的分节结构。
- 不存储任何密钥或凭据。

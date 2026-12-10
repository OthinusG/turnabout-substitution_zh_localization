# 《逆转的替代》中文文本润色工程

Turnabout Substitution — Chinese Text Polish (PSP port)

## 项目定位

- 《逆转的替代》（Turnabout Substitution）是 Ping' 制作的《逆转裁判》同人游戏（PyWright 引擎，共四个部分）。
- 本仓库对应其 PSP 移植版中文文本的**人工润色**：清除机翻痕迹、统一术语与人名、修正语气和标点，同时保持脚本格式 100% 可回写。
- **只处理文本。** 不包含拆包、提取、回导、ISO/Homebrew 打包、存档兼容或 build_id 处理。工作区内的 `回导工具/` 来自上游交接包，按项目范围不纳入版本控制。
- 交付物是润色后的提取 txt（269 个分场景文件 + 3 份合并件 + 1 份界面文本）。回写由上游 PSP 工程自行完成。

## 语料规模

| 内容 | 文件 | 条数 |
| --- | --- | ---: |
| 证物与人物档案（中英对照） | `01_证物与人物档案_中英对照.txt` | 82 |
| 全剧本对话与选项（中英对照，208 个脚本） | `02_全剧本对话与选项_中英对照.txt` | 8,911 |
| 无英文原版剧本（60 个脚本） | `03_无原文剧本_仅汉化.txt` | 739 |
| PSP 程序界面与姓名（3 个 C 源文件） | `04_PSP程序界面文本_仅汉化.txt` | 168 |
| 分场景工作副本（269 个文件） | `分场景_txt/` | 9,732 |
| **合计** | | **9,900** |

- 分场景 9,732 条 = 01 + 02 + 03；04 不参与分场景拆分。
- 原剧本：306 个汉化版脚本（269 个含中文 + 37 个纯控制），209 个英文备份（205 份原备份 + 4 份按钮原版）。
- 任务分解：17 个批次（B01–B16 剧本，U01 界面文本），见 [`tsv/batch_index.tsv`](tsv/batch_index.tsv) 与 [`tsv/batch_files.tsv`](tsv/batch_files.tsv)。

## 目录结构

```
01_润色用提取txt/
  01–03 合并件            由分场景文件生成，勿手改
  04_PSP程序界面文本       独立可编辑源（C 源码字符串）
  分场景_txt/             269 个可编辑源文件（润色入口）
02_原剧本文件_汉化版/      只读参考：中文脚本原文（306 个）
03_原剧本文件_英文原版/    只读参考：英文脚本备份（209 个）
analysis/baseline.json    初始化基线（记录定位、原文、控制码、引号状态）
scripts/                  合并与校验工具
tsv/                      批次索引、文件清单、术语表
润色说明.txt              上游交接说明（回导相关段落超出本项目范围）
```

## 工作流

1. 在 `01_润色用提取txt/分场景_txt/` 的对应文件中，只修改 `[译文] ` 之后的内容。
2. 重新生成合并件：`python3 scripts/build_merged.py --write`
3. 校验：`python3 scripts/validate_corpus.py`，必须 0 error。
4. 更新 [`localization_modification_index.md`](localization_modification_index.md)、勾选 [`localization_project_plan.md`](localization_project_plan.md) 中对应批次。
5. 提交（提交信息格式见 [`AGENTS.md`](AGENTS.md)）。

## 校验与基线

- `analysis/baseline.json` 冻结了全部 9,900 条记录的定位、`[原文]`、控制码序列与引号包裹状态。译文可以自由修改；上述结构不可变。
- 初始化基线核验结果：
  - 中文译文与原汉化脚本逐行一致：9,732/9,732。
  - `[原文]` 与英文备份逐行一致：8,298/8,971；600 条在 ±3 行内；73 条超出；22 条为「原版无对应行」占位。这些差异源于英文版与中文版的结构性行数差异，属既有事实，不是提取错误。
  - 文本告警：初始化时 118 条（96 条对话段超过 20 全角字，22 条为既有半角引号缺陷）；完成人名统一（T01）后为 117 条，润色时继续顺带处理。
- **本项目不做游戏内验证**（不打包、不回写）。验收以格式完整性 + 文本质量审查为准，边界见 [`localization_standards.md`](localization_standards.md)。

## 项目文档

| 文档 | 用途 |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | 编辑边界、命令、完成标准与提交规范 |
| [`MEMORY.md`](MEMORY.md) | 长期决策、技术事实与已知问题 |
| [`localization_standards.md`](localization_standards.md) | 翻译质量、术语、数据契约与验收检查 |
| [`localization_project_plan.md`](localization_project_plan.md) | 里程碑与逐批次任务清单 |
| [`localization_modification_index.md`](localization_modification_index.md) | 已完成批次与术语调整记录 |
| [`tsv/glossary.tsv`](tsv/glossary.tsv) | 术语与人名对照表 |

## 声明

非商业同人汉化项目。《逆转裁判》系列版权归 Capcom 所有，《逆转的替代》版权归原作者 Ping' 及制作团队所有；本仓库仅包含翻译文本的润色工作副本，仅供交流学习。

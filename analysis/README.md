# analysis/

## baseline.json

初始化时冻结的语料不变量，由 `scripts/validate_corpus.py --write-baseline` 生成。

- 覆盖 270 个单元：269 个分场景文件 + `04_PSP程序界面文本_仅汉化.txt`。
- 每条记录保存：行号、类型、`[原文]` 的 SHA-256、译文的 SHA-256、非 `{n}` 控制码序列、引号包裹状态、ASCII 引号数量、printf 占位符。

校验器用它判定：

- 记录定位/顺序/类型不可变；
- `[原文]` 不可变；
- 非 `{n}` 控制码序列不可变（以基线译文为准，不以英文原文为准）；
- 引号包裹状态保持；
- 不得新增半角双引号；
- 译文 SHA 变化仅用于统计修改进度，不构成失败。

## 何时重建基线

仅当需要修改语料结构（修正提取错误、调整记录定位）时，按 `AGENTS.md` 第 5 节流程执行：

```bash
python3 scripts/validate_corpus.py --write-baseline --force
```

重建会抹平结构差异检测能力，必须在 `localization_modification_index.md` 的「结构变更记录」中留痕，并单独提交。

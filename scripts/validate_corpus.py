"""Validate the polish corpus against the recorded baseline and format rules.

Usage:
    python3 scripts/validate_corpus.py                 # validate current state
    python3 scripts/validate_corpus.py --write-baseline  # create analysis/baseline.json
    python3 scripts/validate_corpus.py --write-baseline --force  # recreate it

Hard errors: structure changes, changed 原文, dropped/changed control codes,
broken quote framing, encoding/line-ending drift, UI printf tokens, stale merged
files. Warnings: dialogue lines that likely exceed the PSP text box width.

The baseline freezes record locators, source text, control-code sequences and
quote framing at initialization. Translation text may change freely.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import corpus

CODE_SEP = "\x1f"


def unit_paths() -> dict[str, Path]:
    units = {path.name: path for path in corpus.split_files()}
    units[corpus.UI_FILE.name] = corpus.UI_FILE
    return units


def record_fingerprint(record: corpus.Record) -> dict:
    return {
        "line": record.line,
        "kind": record.kind,
        "src": corpus.sha256_text(record.src),
        "tr": corpus.sha256_text(record.tr),
        "src_codes": CODE_SEP.join(corpus.control_codes(record.src)),
        "tr_codes": CODE_SEP.join(corpus.control_codes(record.tr)),
        "quoted": corpus.quote_framing(record.tr or ""),
        "ascii_quotes": corpus.interior_ascii_quotes(record.tr or ""),
        "printf": list(corpus.printf_tokens(record.tr)),
    }


def write_baseline(force: bool) -> int:
    if corpus.BASELINE_PATH.exists() and not force:
        print(f"baseline already exists: {corpus.BASELINE_PATH.relative_to(corpus.ROOT)}")
        print("rerun with --force to replace it")
        return 1
    units = {}
    for name, path in unit_paths().items():
        units[name] = {
            "path": str(path.relative_to(corpus.ROOT)),
            "records": [record_fingerprint(record) for record in corpus.parse_extracted(path)],
        }
    payload = {
        "schema": 1,
        "created": date.today().isoformat(),
        "note": "Frozen at initialization. Translation text is expected to change; locators, 原文, "
                "control codes and quote framing are not.",
        "units": units,
    }
    corpus.BASELINE_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    total = sum(len(unit["records"]) for unit in units.values())
    print(f"wrote {corpus.BASELINE_PATH.relative_to(corpus.ROOT)}: {len(units)} units, {total} records")
    return 0


def check_file_hygiene(path: Path, errors: list[str]) -> None:
    data = path.read_bytes()
    rel = path.relative_to(corpus.ROOT)
    if data.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel}: UTF-8 BOM found")
        return
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{rel}: not valid UTF-8 ({exc})")
        return
    if "\r\n" not in text:
        errors.append(f"{rel}: no CRLF line endings")
    without_crlf = text.replace("\r\n", "")
    if "\r" in without_crlf or "\n" in without_crlf:
        errors.append(f"{rel}: mixed or lone line endings")
    if not text.endswith("\r\n"):
        errors.append(f"{rel}: missing trailing newline")


def check_units(baseline: dict, errors: list[str], warnings: list[str]) -> dict:
    units = unit_paths()
    base_units = baseline["units"]
    missing = sorted(set(base_units) - set(units))
    added = sorted(set(units) - set(base_units))
    for name in missing:
        errors.append(f"missing corpus unit: {name}")
    for name in added:
        errors.append(f"unexpected corpus unit: {name}")

    stats = {"records": 0, "changed": 0, "warnings": 0}
    for name in sorted(set(units) & set(base_units)):
        path = units[name]
        check_file_hygiene(path, errors)
        try:
            records = corpus.parse_extracted(path)
        except ValueError as exc:
            errors.append(f"{path.name}: {exc}")
            continue
        base_records = base_units[name]["records"]
        if len(records) != len(base_records):
            errors.append(f"{path.name}: {len(records)} records, baseline has {len(base_records)}")
        for index, (record, base) in enumerate(zip(records, base_records), start=1):
            where = f"{path.name}#{index} [{record.file}:{record.line}]"
            stats["records"] += 1
            if (record.line, record.kind) != (base["line"], base["kind"]):
                errors.append(f"{where}: locator/kind changed (baseline line {base['line']} <{base['kind']}>)")
            if corpus.sha256_text(record.src) != base["src"]:
                errors.append(f"{where}: [原文] changed")
            current_tr = record.tr or ""
            if corpus.sha256_text(current_tr) != base["tr"]:
                stats["changed"] += 1
            actual_codes = CODE_SEP.join(corpus.control_codes(current_tr))
            if actual_codes != base["tr_codes"]:
                errors.append(
                    f"{where}: control codes changed\n    expected: {base['tr_codes'].replace(CODE_SEP, '')}\n"
                    f"    actual:   {actual_codes.replace(CODE_SEP, '')}"
                )
            if base["quoted"] and not corpus.quote_framing(current_tr):
                errors.append(f"{where}: translation must stay wrapped in ASCII double quotes")
            interior = corpus.interior_ascii_quotes(current_tr)
            if interior > base["ascii_quotes"]:
                errors.append(f"{where}: new ASCII double quotes inside translation will truncate the script string")
            elif interior:
                warnings.append(f"{where}: pre-existing ASCII quote(s) inside translation; replace with “” during polish")
                stats["warnings"] += 1
            if record.kind.startswith("选项") and not current_tr.startswith("li "):
                errors.append(f"{where}: option translation must keep the 'li ' prefix")
            if record.kind == "按钮" and not current_tr.startswith("gui Button "):
                errors.append(f"{where}: button translation must keep the 'gui Button ' prefix")
            if record.kind == "程序界面文本":
                if base.get("printf") and corpus.printf_tokens(current_tr) != tuple(base["printf"]):
                    errors.append(f"{where}: printf placeholders changed")
            if record.kind == "对话":
                core, _ = corpus.split_trailing_comment(current_tr)
                core = core[1:] if core.startswith('"') else core
                core = core[:-1] if core.endswith('"') else core
                for segment in core.split("{n}"):
                    width = corpus.display_width(corpus.strip_codes(segment))
                    if width > 20.0:
                        warnings.append(f"{where}: dialogue segment ~{width:.1f} full-width chars (>20)")
                        stats["warnings"] += 1
    return stats


def check_merged_sync(errors: list[str]) -> None:
    for path_str, expected in corpus.build_merged_texts().items():
        path = Path(path_str)
        current = path.read_bytes().decode("utf-8") if path.exists() else None
        if current != expected:
            errors.append(f"{path.relative_to(corpus.ROOT)}: stale merged file; run scripts/build_merged.py --write")


def source_alignment_stats() -> dict:
    stats = {"checked": 0, "exact": 0, "drift": 0, "unmatched": 0, "placeholders": 0}
    cache: dict[str, list[str]] = {}

    def lines_of(path: Path) -> list[str]:
        if path not in cache:
            cache[path] = [line.rstrip("\r") for line in corpus.read_text(path).split("\n")]
        return cache[path]

    def matches(kind: str, value: str, line: str) -> bool:
        value = value.rstrip()
        line = line.rstrip()
        if kind.startswith("证物/人物"):
            key = kind.split(":", 1)[1].strip() if ":" in kind else ""
            match = re.match(r"^set\s+(\S+)\s+(.*)$", line)
            return bool(match and match.group(1) == key and match.group(2).rstrip() == value)
        return line.strip() == value

    for path in corpus.split_files():
        for record in corpus.parse_extracted(path):
            if record.src is None:
                continue
            if not record.has_source:
                stats["placeholders"] += 1
                continue
            script = corpus.EN_DIR / record.file
            if not script.exists():
                continue
            lines = lines_of(script)
            if record.line > len(lines):
                stats["checked"] += 1
                stats["unmatched"] += 1
                continue
            stats["checked"] += 1
            if matches(record.kind, record.src, lines[record.line - 1]):
                stats["exact"] += 1
                continue
            hit = False
            for delta in range(1, 4):
                for candidate in (record.line - 1 - delta, record.line - 1 + delta):
                    if 0 <= candidate < len(lines) and matches(record.kind, record.src, lines[candidate]):
                        hit = True
                        break
                if hit:
                    break
            stats["drift" if hit else "unmatched"] += 1
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-baseline", action="store_true", help="freeze current corpus as baseline")
    parser.add_argument("--force", action="store_true", help="allow replacing an existing baseline")
    args = parser.parse_args()

    if args.write_baseline:
        return write_baseline(args.force)

    if not corpus.BASELINE_PATH.exists():
        print("no baseline; run with --write-baseline first")
        return 1

    baseline = json.loads(corpus.BASELINE_PATH.read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    stats = check_units(baseline, errors, warnings)
    check_merged_sync(errors)
    align = source_alignment_stats()

    print(f"records checked: {stats['records']}")
    print(f"translations changed vs baseline: {stats['changed']}")
    print(
        "source alignment (advisory): "
        f"{align['exact']}/{align['checked']} exact, {align['drift']} within ±3 lines, "
        f"{align['unmatched']} unmatched, {align['placeholders']} placeholder entries"
    )
    if warnings:
        print(f"warnings: {len(warnings)}")
        for warning in warnings[:20]:
            print(f"  WARN {warning}")
        if len(warnings) > 20:
            print(f"  ... and {len(warnings) - 20} more warnings")
    if errors:
        print(f"errors: {len(errors)}")
        for error in errors[:40]:
            print(f"  FAIL {error}")
        if len(errors) > 40:
            print(f"  ... and {len(errors) - 40} more errors")
        return 1
    print("validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

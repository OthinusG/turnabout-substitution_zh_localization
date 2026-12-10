"""Shared parsing and emitting helpers for the Turnabout Substitution polish corpus.

Canonical editable sources are the per-scene files in 01_润色用提取txt/分场景_txt
plus the PSP UI file 04. The merged files 01-03 are generated artifacts.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTRACT_DIR = ROOT / "01_润色用提取txt"
SPLIT_DIR = EXTRACT_DIR / "分场景_txt"
MERGED_EVIDENCE = EXTRACT_DIR / "01_证物与人物档案_中英对照.txt"
MERGED_BILINGUAL = EXTRACT_DIR / "02_全剧本对话与选项_中英对照.txt"
MERGED_CHINESE = EXTRACT_DIR / "03_无原文剧本_仅汉化.txt"
UI_FILE = EXTRACT_DIR / "04_PSP程序界面文本_仅汉化.txt"
EN_DIR = ROOT / "03_原剧本文件_英文原版"
CN_DIR = ROOT / "02_原剧本文件_汉化版"
BASELINE_PATH = ROOT / "analysis" / "baseline.json"

MERGED_HEADER = (
    "# 《逆转替代》文本润色提取件（UTF-8）",
    "# 规则：只修改 [译文] 后的文本；不要修改 [文件名:行号] 头部；尽量保留 {n}/{p60}/{c900}/{sfx...}/{next} 等控制码。",
    "# 润色完成后可使用 ../回导工具/apply_polished_text.py 一键回写到 PSP 工程。",
)
SEPARATOR = "=" * 80
BILINGUAL_LABEL = "中英对照"
CHINESE_ONLY_LABEL = "无英文原版，仅汉化文本"

HEADER_RE = re.compile(r"^\[([^:\]]+):(\d+)\]\s+<([^>]+)>\s*$")
CODE_RE = re.compile(r"\{[^{}]*\}")
SRC_PREFIX = "[原文] "
TR_PREFIX = "[译文] "
NO_SOURCE_MARKERS = {"(原版无对应行)", "(无原文)"}

SCRIPT_READ_ERRORS: list[str] = []


@dataclass(frozen=True)
class Record:
    file: str
    line: int
    kind: str
    src: str | None
    tr: str | None

    @property
    def has_source(self) -> bool:
        return self.src is not None and self.src not in NO_SOURCE_MARKERS


def read_text(path: Path) -> str:
    """Read UTF-8 with a Latin-1 fallback for known single-byte script files."""
    data = path.read_bytes()
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        SCRIPT_READ_ERRORS.append(f"{path.relative_to(ROOT)}: decoded as latin-1 fallback")
        return data.decode("latin-1")


def sha256_text(text: str | None) -> str | None:
    if text is None:
        return None
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse_extracted(path: Path) -> list[Record]:
    """Parse a per-scene extraction txt into ordered records."""
    lines = read_text(path).splitlines()
    records: list[Record] = []
    i = 0
    while i < len(lines):
        match = HEADER_RE.match(lines[i].strip())
        if not match:
            i += 1
            continue
        file_name = match.group(1)
        line_no = int(match.group(2))
        kind = match.group(3).strip()
        i += 1
        src: str | None = None
        tr: str | None = None
        while i < len(lines):
            current = lines[i]
            if HEADER_RE.match(current.strip()) or current.startswith("===="):
                break
            if current.startswith(SRC_PREFIX):
                src = current[len(SRC_PREFIX):]
            elif current.startswith(TR_PREFIX):
                tr = current[len(TR_PREFIX):]
            elif current.rstrip() == "[译文]":
                tr = ""
            i += 1
        if tr is None:
            raise ValueError(f"{path.name}: record [{file_name}:{line_no}] has no 译文 line")
        records.append(Record(file_name, line_no, kind, src, tr))
    return records


def parse_ui(path: Path) -> list[Record]:
    """Parse the PSP UI extraction file (records carry translations only)."""
    return parse_extracted(path)


def _natural_parts(name: str) -> tuple:
    parts = []
    for token in re.split(r"(\d+)", name):
        if not token:
            continue
        parts.append((0, int(token)) if token.isdigit() else (1, token.casefold()))
    return tuple(parts)


def natural_key(path: Path) -> tuple:
    return _natural_parts(path.name)


def has_english_backup(name: str) -> bool:
    return (EN_DIR / name).exists()


def split_files() -> list[Path]:
    return sorted(SPLIT_DIR.glob("*.txt"), key=natural_key)


def group_for_merged(name: str) -> str:
    if name == "evidence.txt":
        return "evidence"
    return "bilingual" if has_english_backup(name) else "chinese"


def load_split_records() -> dict[str, list[Record]]:
    """Map original script names (e.g. macroht5.mcro) to their records."""
    records_by_file: dict[str, list[Record]] = {}
    for path in split_files():
        records = parse_extracted(path)
        names = {record.file for record in records}
        if len(names) != 1:
            raise ValueError(f"{path.name}: expected one script name, got {sorted(names)}")
        records_by_file[names.pop()] = records
    return records_by_file


def build_merged_texts(records_by_file: dict[str, list[Record]] | None = None) -> dict[str, str]:
    """Render the three merged extraction files from the per-scene sources."""
    if records_by_file is None:
        records_by_file = load_split_records()

    groups: dict[str, list[str]] = {"evidence": [], "bilingual": [], "chinese": []}
    for name in sorted(records_by_file, key=_natural_parts):
        groups[group_for_merged(name)].append(name)

    def render(names: list[str], label: str) -> str:
        out: list[str] = list(MERGED_HEADER) + [""]
        for name in names:
            records = records_by_file[name]
            out.append(SEPARATOR)
            out.append(f"# 文件：{name}（{label}，共 {len(records)} 条）")
            out.append(SEPARATOR)
            out.append("")
            for record in records:
                out.append(f"[{record.file}:{record.line}] <{record.kind}>")
                if record.src is not None:
                    out.append(f"[原文] {record.src}")
                out.append(f"[译文] {record.tr}")
                out.append("")
        while out and out[-1] == "":
            out.pop()
        return "\r\n".join(out) + "\r\n"

    return {
        str(MERGED_EVIDENCE): render(groups["evidence"], BILINGUAL_LABEL),
        str(MERGED_BILINGUAL): render(groups["bilingual"], BILINGUAL_LABEL),
        str(MERGED_CHINESE): render(groups["chinese"], CHINESE_ONLY_LABEL),
    }


def control_codes(text: str | None) -> tuple[str, ...]:
    """Ordered brace codes except {n}, whose position may be adjusted in polish."""
    if text is None:
        return ()
    return tuple(code for code in CODE_RE.findall(text) if code != "{n}")


def strip_codes(text: str) -> str:
    return CODE_RE.sub("", text)


def is_ascii_quoted(text: str) -> bool:
    return len(text) >= 2 and text.startswith('"') and text.endswith('"')


def split_trailing_comment(text: str) -> tuple[str, str]:
    """Split a PyWright line into its quoted core and an optional trailing '#...' comment."""
    index = text.rfind('"')
    if index != -1:
        tail = text[index + 1:]
        if tail.lstrip().startswith("#"):
            return text[:index + 1], tail
    return text, ""


def quote_framing(text: str) -> bool:
    core, _ = split_trailing_comment(text)
    return is_ascii_quoted(core)


def interior_ascii_quotes(text: str) -> int:
    core, _ = split_trailing_comment(text)
    body = core[1:] if core.startswith('"') else core
    body = body[:-1] if body.endswith('"') else body
    return body.count('"')


def display_width(text: str) -> float:
    """Approximate PSP dialogue width: full-width char = 1, ASCII = 0.5."""
    import unicodedata

    width = 0.0
    for char in text:
        width += 1.0 if unicodedata.east_asian_width(char) in ("W", "F") else 0.5
    return width


def printf_tokens(text: str | None) -> tuple[str, ...]:
    if text is None:
        return ()
    return tuple(re.findall(r"%[-+ #0]*\d*(?:\.\d+)?[diouxXeEfFgGcsp%]", text))

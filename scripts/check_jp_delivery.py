#!/usr/bin/env python3
"""Deterministic delivery validator for japanese-feynman-tutor (Win + macOS)."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

WIN_INVALID_CHARS = re.compile(r'[<>:"/\\|?*]')
ABS_PATH_PATTERNS = [
    re.compile(r"/Users/[^\s\"'<>]+"),
    re.compile(r"[A-Za-z]:\\[^\s\"'<>]+"),
    re.compile(r"file:///[^\s\"'<>]+"),
]
FORBIDDEN_PINK_PATTERNS = [
    re.compile(r"#(?:ff69b4|ffc0cb|ffb6c1|ff1493|f472b6|ec4899|fda4af)\b", re.IGNORECASE),
    re.compile(r"\b(?:hotpink|deeppink|lightpink)\b", re.IGNORECASE),
]


def check_win_safe_name(path: Path) -> list[str]:
    """Verify each path component is safe on Windows filesystems."""
    issues: list[str] = []
    for part in path.parts:
        if part in ("/", "\\") or re.fullmatch(r"[A-Za-z]:\\", part) or re.fullmatch(r"[A-Za-z]:", part):
            continue
        norm = unicodedata.normalize("NFC", part)
        if WIN_INVALID_CHARS.search(norm):
            issues.append(f"路径片段含 Windows 非法字符: {part}")
        if norm.endswith((" ", ".")):
            issues.append(f"路径片段不能以空格或点结尾: {part}")
    return issues


def read_utf8(path: Path) -> str:
    """Read file strictly as UTF-8."""
    return path.read_text(encoding="utf-8")


def find_abs_paths(text: str) -> list[str]:
    """Detect hardcoded macOS/Windows/file:// absolute paths."""
    found: list[str] = []
    for pat in ABS_PATH_PATTERNS:
        found.extend(pat.findall(text))
    return sorted(set(found))


def count_md_table_cols(line: str) -> int:
    """Count columns in a Markdown table row while respecting escaped pipes."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    parts = re.split(r"(?<!\\)\|", stripped)
    return len(parts)


def validate_html(html_path: Path, assets_dir: Path | None, mode: str) -> dict[str, Any]:
    """Validate a Japanese Y2K halftone HTML output."""
    errors: list[str] = []
    warnings: list[str] = []
    checks: dict[str, bool] = {}

    if not html_path.is_file():
        return {
            "file": str(html_path),
            "checks": {},
            "errors": [f"HTML 文件不存在: {html_path}"],
            "warnings": [],
        }

    errors.extend(check_win_safe_name(html_path))

    try:
        content = read_utf8(html_path)
        checks["utf8_readable"] = True
    except UnicodeDecodeError as exc:
        return {
            "file": str(html_path),
            "checks": {"utf8_readable": False},
            "errors": [f"HTML 不是有效的 UTF-8 编码: {exc}"],
            "warnings": [],
        }

    # 1. Ruby furigana check
    has_ruby = bool(re.search(r"<ruby>.*?<rt>.*?</rt>.*?</ruby>", content, re.DOTALL))
    checks["has_ruby_furigana"] = has_ruby
    if not has_ruby:
        errors.append("缺少 <ruby>假名</ruby> 日语汉字注音结构")

    # 2. Y2K blue-green palette and forbidden pink check
    has_y2k_palette = all(token in content.lower() for token in ("#d6eeff", "#4a82f2", "#22bfa0"))
    checks["has_y2k_blue_green_palette"] = has_y2k_palette
    if not has_y2k_palette:
        errors.append("缺少蓝绿 Y2K 核心色值（#d6eeff / #4a82f2 / #22bfa0）")

    pink_hits: list[str] = []
    for pat in FORBIDDEN_PINK_PATTERNS:
        pink_hits.extend(pat.findall(content))
    checks["no_forbidden_pink"] = len(pink_hits) == 0
    if pink_hits:
        errors.append(f"检测到禁用粉色色值: {', '.join(sorted(set(pink_hits)))}")

    # 3. Side stickers (7 slots, slot-2 top: 30%, slot-3 scaleX(-1))
    slots_ok = all(f".slot-{i}" in content and f"slot-{i}" in content for i in range(1, 8))
    slot2_ok = bool(re.search(r"\.slot-2\s*\{[^}]*top\s*:\s*30%", content))
    slot3_ok = bool(re.search(r"\.slot-3\s*\{[^}]*scaleX\(-1\)", content))
    checks["has_7_side_slots_locked"] = slots_ok and slot2_ok and slot3_ok
    if not (slots_ok and slot2_ok and slot3_ok):
        errors.append("侧边 7 枚贴纸槽位不完整或缺失 slot-2(top: 30%) / slot-3(scaleX(-1)) 锁定样式")

    # 4. Cross-platform font stack check
    has_mac_font = "PingFang SC" in content or "Hiragino Sans GB" in content
    has_win_font = "Microsoft YaHei" in content
    checks["cross_platform_fonts"] = has_mac_font and has_win_font
    if not (has_mac_font and has_win_font):
        errors.append("字体栈未同时覆盖 macOS (PingFang SC) 与 Windows (Microsoft YaHei)")

    # 5. Absolute path check
    abs_hits = find_abs_paths(content)
    checks["no_hardcoded_abs_paths"] = len(abs_hits) == 0
    if abs_hits:
        errors.append(f"检测到硬编码绝对路径: {', '.join(abs_hits[:5])}")

    # 6. Local ./assets/ references check (allow zero-image pure SVG/CSS fallback with warning)
    resolved_assets = assets_dir if assets_dir is not None else (html_path.parent / "assets")
    asset_refs = sorted(set(re.findall(r"""(?:\./)?assets/([A-Za-z0-9._/-]+)""", content)))
    unsafe_refs = [ref for ref in asset_refs if ".." in Path(ref).parts]
    missing_assets = [ref for ref in asset_refs if ref not in unsafe_refs and not (resolved_assets / ref).is_file()]

    if unsafe_refs:
        checks["assets_references_exist"] = False
        errors.append(f"检测到不安全的上级路径引用: {', '.join(unsafe_refs)}")
    elif not asset_refs:
        has_inline_svg = "<svg" in content
        checks["assets_references_exist"] = has_inline_svg
        if has_inline_svg:
            warnings.append("未引用外部 ./assets/ 文件，已启用纯 CSS/SVG 零外部图片降级模式")
        else:
            errors.append("HTML 既未引用 ./assets/ 素材，也未包含内联 SVG 贴纸装饰")
    elif missing_assets:
        checks["assets_references_exist"] = False
        errors.append(f"引用的贴图文件不存在（检查目录 {resolved_assets}）: {', '.join(missing_assets)}")
    else:
        checks["assets_references_exist"] = True

    # 7. Full-topic mode checks
    effective_mode = mode
    if effective_mode == "auto":
        effective_mode = "full" if "完整专题页" in html_path.name else "single"

    if effective_mode == "full":
        has_nav = "top-nav" in content
        has_snap = bool(re.search(r"scroll-snap-type\s*:\s*y\s+proximity", content))
        has_tips = "tip-popover" in content
        has_footer = "<footer" in content
        has_stepped = "steps(6, end)" in content
        checks["full_page_features"] = has_nav and has_snap and has_tips and has_footer and has_stepped
        if not checks["full_page_features"]:
            missing_parts = [
                name
                for name, flag in (
                    ("顶部导航(.top-nav)", has_nav),
                    ("proximity滚动吸附", has_snap),
                    ("悬停提示(.tip-popover)", has_tips),
                    ("底部页脚(<footer>)", has_footer),
                    ("顿帧滑入(steps(6, end))", has_stepped),
                )
                if not flag
            ]
            errors.append(f"完整专题页缺少必需交互/结构: {', '.join(missing_parts)}")

    return {
        "file": html_path.name,
        "mode": effective_mode,
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
    }


def validate_note(note_path: Path) -> dict[str, Any]:
    """Validate a Japanese Obsidian Step 5 lesson note."""
    errors: list[str] = []
    warnings: list[str] = []
    checks: dict[str, bool] = {}

    if not note_path.is_file():
        return {
            "file": str(note_path),
            "checks": {},
            "errors": [f"Obsidian 笔记文件不存在: {note_path}"],
            "warnings": [],
        }

    errors.extend(check_win_safe_name(note_path))

    try:
        content = read_utf8(note_path)
        checks["utf8_readable"] = True
    except UnicodeDecodeError as exc:
        return {
            "file": str(note_path),
            "checks": {"utf8_readable": False},
            "errors": [f"笔记不是有效的 UTF-8 编码: {exc}"],
            "warnings": [],
        }

    # 1. Frontmatter check
    fm_match = re.match(r"^---\r?\n(.*?)\r?\n---", content, re.DOTALL)
    fm_ok = False
    if fm_match:
        fm_body = fm_match.group(1)
        fm_ok = all(k in fm_body for k in ("tags:", "type:", "block:", "status:", "updated:"))
    checks["has_valid_frontmatter"] = fm_ok
    if not fm_ok:
        errors.append("缺少完整 YAML frontmatter（需包含 tags / type / block / status / updated）")

    # 2. Required sections check
    has_30s = "30 秒" in content
    has_sop = "SOP" in content
    has_warn = "[!warning]" in content or "排雷" in content
    checks["has_required_sections"] = has_30s and has_sop and has_warn
    if not checks["has_required_sections"]:
        errors.append("笔记缺少必需模块（30 秒口播 / 5 步 SOP / 排雷清单）")

    # 3. Markdown table alignment check
    lines = content.splitlines()
    table_blocks: list[list[str]] = []
    cur: list[str] = []
    for line in lines:
        if line.strip().startswith("|") and line.strip().endswith("|"):
            cur.append(line)
        else:
            if cur:
                table_blocks.append(cur)
                cur = []
    if cur:
        table_blocks.append(cur)

    table_ok = len(table_blocks) > 0
    for block in table_blocks:
        if len(block) < 2:
            table_ok = False
            break
        expected = count_md_table_cols(block[0])
        if any(count_md_table_cols(row) != expected for row in block[1:]):
            table_ok = False
            break
    checks["markdown_tables_valid"] = table_ok
    if not table_ok:
        errors.append("笔记缺少 Markdown 表格或表格存在未转义管道符导致的列数不一致")

    # 4. Absolute path check
    abs_hits = find_abs_paths(content)
    checks["no_hardcoded_abs_paths"] = len(abs_hits) == 0
    if abs_hits:
        errors.append(f"笔记含硬编码绝对路径（Win/Mac 不兼容）: {', '.join(abs_hits[:5])}")

    return {
        "file": note_path.name,
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Japanese Feynman Tutor HTML and Obsidian note outputs.")
    parser.add_argument("--html", type=Path, help="Path to generated HTML file")
    parser.add_argument("--note", type=Path, help="Path to generated Obsidian Markdown note")
    parser.add_argument("--assets-dir", type=Path, default=None, help="Path to assets directory (default: <html_dir>/assets)")
    parser.add_argument("--mode", choices=("auto", "single", "full"), default="auto", help="HTML validation mode")
    args = parser.parse_args()

    if args.html is None and args.note is None:
        print(json.dumps({"status": "fail", "error": "至少需要提供 --html 或 --note 参数"}, ensure_ascii=False, indent=2))
        return 1

    results: dict[str, Any] = {"status": "pass", "targets": {}}
    has_error = False

    if args.html is not None:
        html_res = validate_html(args.html, args.assets_dir, args.mode)
        results["targets"]["html"] = html_res
        if html_res["errors"]:
            has_error = True

    if args.note is not None:
        note_res = validate_note(args.note)
        results["targets"]["note"] = note_res
        if note_res["errors"]:
            has_error = True

    if has_error:
        results["status"] = "fail"

    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 1 if has_error else 0


if __name__ == "__main__":
    sys.exit(main())

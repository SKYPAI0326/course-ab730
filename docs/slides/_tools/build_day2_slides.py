#!/usr/bin/env python3
"""Build and validate Day 2 + Sprint visual presentation (M03 + M04 + Sprint + Exam Sandbox).

Usage:
  python3 docs/slides/_tools/build_day2_slides.py          # build + validate
  python3 docs/slides/_tools/build_day2_slides.py --check  # validate existing deck only
"""

from __future__ import annotations

import argparse
import os
import sys
import zipfile
from pathlib import Path

from pptx import Presentation

TOOLS_DIR = Path(__file__).resolve().parent
SLIDES_DIR = TOOLS_DIR.parent
OUT_PPTX = SLIDES_DIR / "AB730_Day2_M03_M04_Sprint.pptx"
TOTAL_PAGES = 36

sys.path.insert(0, str(TOOLS_DIR))
from slide_kit import new_presentation, validate_pptx  # noqa: E402
from day2_part1_m3 import build_part1  # noqa: E402
from day2_part2_m4 import build_part2  # noqa: E402
from day2_part3_sprint import build_part3  # noqa: E402


REQUIRED_KEYWORDS = [
    "Synced",
    "Federated",
    "Microsoft Graph Connector Agent",
    "OAuth 2.0",
    "AutoSave",
    "Ctrl + T",
    "Coaching by Copilot",
    "Legacy",
    "Brand Kit",
    "Interpret & Validate",
    "Prepare for a meeting",
    "Facilitator",
    "Intelligent Recap",
    "Copilot Pages",
    "Filter chats by agents",
    "Analyst",
    "Researcher",
    "Writing Coach",
    "Prompt Coach",
    "Idea Coach",
    "Custom Agent",
    "Copilot Credits",
    "Pause - soft",
    "Pause - hard",
    "Approval Gate",
    "Browser Hand-off",
    "Input & Output folder",
    "SKILL.md",
    "Robustness",
    "Unified audit log",
    "GCC",
    "aka.ms/examdemo",
    "Mark for Review",
]


def build_deck() -> Path:
    prs = new_presentation()
    next_p = build_part1(prs, TOTAL_PAGES)
    next_p = build_part2(prs, next_p, TOTAL_PAGES)
    end_p = build_part3(prs, next_p, TOTAL_PAGES)
    actual = end_p - 1
    if actual != TOTAL_PAGES:
        raise RuntimeError(f"Page count mismatch: expected {TOTAL_PAGES}, built {actual}")
    SLIDES_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    return OUT_PPTX


def audit_content(pptx_path: Path) -> tuple[list[str], list[str]]:
    """Verify OOXML zip integrity and key topic / Day 2 fill-in-the-blank coverage."""
    errors: list[str] = []

    with zipfile.ZipFile(pptx_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            errors.append(f"Corrupted zip entry: {bad}")

    prs = Presentation(str(pptx_path))
    chunks: list[str] = []
    for slide in prs.slides:
        for shp in slide.shapes:
            if shp.has_text_frame:
                chunks.append(shp.text_frame.text)
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        chunks.append(cell.text)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            chunks.append(slide.notes_slide.notes_text_frame.text)
    full_text = "\n".join(chunks)

    missing_kw = [kw for kw in REQUIRED_KEYWORDS if kw not in full_text]
    # Check Day 2 fill-in-the-blank markers: ㊴–㊿ and (51)–(62)
    circled_39_50 = [chr(c) for c in range(0x32B4, 0x32C0)]  # ㊴ (U+32B4) .. ㊿ (U+32BF)
    numbered_51_62 = [f"({n})" for n in range(51, 63)]
    missing_blanks = [m for m in (circled_39_50 + numbered_51_62) if m not in full_text]

    return errors, missing_kw + [f"Blank {b}" for b in missing_blanks]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & validate AB-730 Day 2 + Sprint PPTX deck.")
    parser.add_argument("--check", action="store_true", help="Only validate the existing PPTX without rebuilding.")
    args = parser.parse_args()

    if not args.check:
        path = build_deck()
        size_kb = os.path.getsize(path) / 1024
        print(f"[BUILD] Generated {path} ({size_kb:.1f} KB)")
    else:
        if not OUT_PPTX.exists():
            print(f"[ERROR] Missing deck: {OUT_PPTX}")
            return 1

    issues, stats = validate_pptx(str(OUT_PPTX), min_slides=30, max_slides=45)
    print(
        f"[CHECK] Slides={stats['slides']} | SpeakerNotes={stats['notes_covered']}/{stats['slides']} | "
        f"Shapes={stats['total_shapes']} | Tables={stats['table_slides']} | "
        f"Errors={stats['errors']} | Warnings={stats['warnings']}"
    )
    for iss in issues:
        print(f"  [{iss.severity}] Slide {iss.slide_no:02d}: {iss.message}")

    zip_errs, missing_items = audit_content(OUT_PPTX)
    for err in zip_errs:
        print(f"  [ERROR] {err}")
    for item in missing_items:
        print(f"  [ERROR] Missing required content/blank: {item}")

    total_errors = stats["errors"] + len(zip_errs) + len(missing_items)
    if total_errors > 0:
        return 1
    print(
        f"[PASS] Day 2 + Sprint presentation passed all checks! "
        f"(OOXML OK, {len(REQUIRED_KEYWORDS)}/{len(REQUIRED_KEYWORDS)} keywords, 24/24 Day 2 blanks ㊴–62)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

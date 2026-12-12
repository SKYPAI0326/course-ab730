#!/usr/bin/env python3
"""Build and validate Day 1 visual presentation (Unit 0 + M01 + M02).

Usage:
  python3 docs/slides/_tools/build_day1_slides.py          # build + validate
  python3 docs/slides/_tools/build_day1_slides.py --check  # validate existing deck only
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
SLIDES_DIR = TOOLS_DIR.parent
OUT_PPTX = SLIDES_DIR / "AB730_Day1_Unit0_M01_M02.pptx"
TOTAL_PAGES = 41

sys.path.insert(0, str(TOOLS_DIR))
from slide_kit import new_presentation, validate_pptx  # noqa: E402
from day1_part1_u0_m1 import build_part1  # noqa: E402
from day1_part2_m2_quiz import build_part2  # noqa: E402


def build_deck() -> Path:
    prs = new_presentation()
    next_p = build_part1(prs, TOTAL_PAGES)
    end_p = build_part2(prs, next_p, TOTAL_PAGES)
    actual = end_p - 1
    if actual != TOTAL_PAGES:
        raise RuntimeError(f"Page count mismatch: expected {TOTAL_PAGES}, built {actual}")
    SLIDES_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    return OUT_PPTX


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & validate AB-730 Day 1 PPTX deck.")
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

    issues, stats = validate_pptx(str(OUT_PPTX), min_slides=35, max_slides=50)
    print(
        f"[CHECK] Slides={stats['slides']} | SpeakerNotes={stats['notes_covered']}/{stats['slides']} | "
        f"Shapes={stats['total_shapes']} | Tables={stats['table_slides']} | "
        f"Errors={stats['errors']} | Warnings={stats['warnings']}"
    )
    for iss in issues:
        print(f"  [{iss.severity}] Slide {iss.slide_no:02d}: {iss.message}")

    if stats["errors"] > 0:
        return 1
    print("[PASS] Day 1 presentation passed all structure, speaker-notes, and layout checks!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

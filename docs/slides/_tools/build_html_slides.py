#!/usr/bin/env python3
"""
Exam AB-730 單檔離線講師授課 HTML 投影片建置與驗證腳本（Slidev 教學極簡白板風 v2）

特色：
1. Slidev 教學極簡白板風：深劇院外框＋暖白板畫布（1280×720）、無框大字排版、高留白與柔和高亮色塊。
2. 預設 100% 純淨全畫面無工具列：滑鼠移至螢幕底部浮現微透明控制膠囊（HUD）。
3. 漸進式揭露（Fragments）：按 → / Space 逐點推進、Shift+→ 直接換頁、按 R 揭曉解答。
4. 雙模式講師控制台：支援「獨立副螢幕演講者視窗（S 鍵，window.opener 即時同步）」與「單螢幕右側面板（N 鍵）」。
5. 內建自動化品質守門（--check）：55 頁結構、55/55 備忘稿、4 張 SVG、62/67 填空、41 考點關鍵字、JS 語法、相對連結與「單頁文字密度檢查」。

用法：
  python3 -B docs/slides/_tools/build_html_slides.py
  python3 -B docs/slides/_tools/build_html_slides.py --check
"""
from __future__ import annotations

import html as html_lib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
SLIDES_DIR = TOOLS_DIR.parent
ROOT = SLIDES_DIR.parents[1]
OUTPUT_HTML = SLIDES_DIR / "AB730_講師授課簡報.html"

GLOSSARY_MD = ROOT / "docs" / "student-guide" / "00_零基礎名詞白話詞典與雙語對照.md"
HANDBOOK_MD = ROOT / "docs" / "student-guide" / "01_學員隨堂填空手冊與考前1頁紙.md"
MATRIX_MD = ROOT / "docs" / "knowledge-base" / "07_AB730_高頻情境決策矩陣與易混淆概念對照.md"

sys.path.insert(0, str(TOOLS_DIR))
from html_slides_day1 import get_day1_slides  # noqa: E402
from html_slides_day2 import get_day2_slides  # noqa: E402

CIRCLED_1_TO_50 = (
    "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
    "㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿"
)
CIRCLED_MAP = {ch: str(i) for i, ch in enumerate(CIRCLED_1_TO_50, 1)}

REQUIRED_KEYWORDS = [
    # Day 2 / Module 3 & 4 core terms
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
    # 2026 syllabus detail additions
    "Dynamics 365",
    "Power Platform",
    "Designer / Image Generation",
    "Schedule with Copilot",
    "Teams Rooms",
    "Event-driven tasks",
    "Prebuilt Skills",
    "Plugins > Add > New skill",
]

REQUIRED_UI_IDS = (
    "btnFontDec",
    "btnFontInc",
    "btnOverview",
    "btnGlossary",
    "btnPresenter",
    "btnPopupPresenter",
    "btnTimerToggle",
)


# ---------------------------------------------------------------------------
# 1. SSOT Markdown Parsers
# ---------------------------------------------------------------------------
def _split_md_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _is_sep_row(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in cells if c.strip() != "")


def _parse_md_table(lines: list[str], start_idx: int) -> tuple[list[str], list[list[str]], int]:
    headers = _split_md_row(lines[start_idx])
    idx = start_idx + 1
    if idx < len(lines) and "|" in lines[idx] and _is_sep_row(_split_md_row(lines[idx])):
        idx += 1
    rows: list[list[str]] = []
    while idx < len(lines):
        raw = lines[idx].strip()
        if not raw.startswith("|"):
            break
        cells = _split_md_row(raw)
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows.append(cells[: len(headers)])
        idx += 1
    return headers, rows, idx


def _strip_md_inline(text: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return s.replace("**", "").replace("*", "").replace("`", "").strip()


def parse_glossary() -> dict[str, Any]:
    lines = GLOSSARY_MD.read_text(encoding="utf-8").splitlines()
    foundations: list[dict[str, str]] = []
    terms: list[dict[str, str]] = []
    triggers: list[dict[str, str]] = []
    zones: list[dict[str, str]] = []

    current_zone = ""
    current_zone_title = ""
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("## 使用前先懂"):
            current_zone = "FOUNDATION"
            current_zone_title = "使用前先懂 3 件事"
            i += 1
            continue
        m_zone = re.match(r"^##\s+([A-I])\s*區｜(.+)$", line)
        if m_zone:
            current_zone = m_zone.group(1)
            current_zone_title = m_zone.group(2).strip()
            if current_zone in "ABCDEFGH":
                zones.append({"id": current_zone, "title": f"{current_zone} 區｜{current_zone_title}"})
            i += 1
            continue

        if line.startswith("|") and i + 1 < len(lines) and "---" in lines[i + 1]:
            headers, rows, next_i = _parse_md_table(lines, i)
            if current_zone == "FOUNDATION" and len(headers) == 3:
                for r in rows:
                    foundations.append({"enterprise": r[0], "campus": r[1], "summary": r[2]})
            elif current_zone in "ABCDEFGH" and len(headers) == 5:
                for r in rows:
                    terms.append(
                        {
                            "id": _strip_md_inline(r[0]),
                            "en": _strip_md_inline(r[1]),
                            "zh": _strip_md_inline(r[2]),
                            "analogy": _strip_md_inline(r[3]),
                            "tip": _strip_md_inline(r[4]),
                            "zone": current_zone,
                            "zoneTitle": f"{current_zone} 區｜{current_zone_title}",
                        }
                    )
            elif current_zone == "I" and len(headers) == 3:
                for r in rows:
                    triggers.append({"en": _strip_md_inline(r[0]), "zh": _strip_md_inline(r[1]), "hint": _strip_md_inline(r[2])})
            i = next_i
            continue
        i += 1

    return {
        "foundations": foundations,
        "zones": zones,
        "terms": terms,
        "triggers": triggers,
    }


def parse_handbook_blanks() -> dict[str, Any]:
    text = HANDBOOK_MD.read_text(encoding="utf-8")
    m = re.search(r"##\s*附錄：填空解答\s*\n+(.+)", text)
    if not m:
        raise ValueError("找不到「## 附錄：填空解答」段落")
    ans_line = m.group(1).strip()

    circled_group = "".join(re.escape(c) for c in CIRCLED_1_TO_50)
    marker_re = re.compile(rf"([{circled_group}]|\((?:5[1-9]|6[0-2])\))")
    parts = marker_re.split(ans_line)
    raw_answers: dict[str, str] = {}
    for idx in range(1, len(parts), 2):
        marker = parts[idx]
        val = parts[idx + 1].strip() if idx + 1 < len(parts) else ""
        num_id = CIRCLED_MAP[marker] if marker in CIRCLED_MAP else marker.strip("()")
        raw_answers[num_id] = _strip_md_inline(val)

    if len(raw_answers) != 62:
        raise ValueError(f"填空解答預期 62 題，實際解析 {len(raw_answers)} 題")

    question_stems: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("## 附錄：填空解答"):
            break
        m_q = re.match(r"^\d+\.\s+(.+)$", line)
        if not m_q:
            continue
        q_body = _strip_md_inline(m_q.group(1))
        for m_c in re.finditer(rf"([{circled_group}])", q_body):
            bid = CIRCLED_MAP[m_c.group(1)]
            question_stems[bid] = q_body
        for m_n in re.finditer(r"（(5[1-9]|6[0-2])）", q_body):
            bid = m_n.group(1)
            question_stems[bid] = q_body

    blanks_by_num: dict[str, dict[str, Any]] = {}
    total_slots = 0
    for n in range(1, 63):
        key = str(n)
        ans = raw_answers[key]
        if key == "44":
            slots = [ans, "T (Ctrl+T)"]
        elif key == "60":
            slots = [p.strip() for p in ans.split("；") if p.strip()]
        else:
            slots = [ans]
        total_slots += len(slots)
        blanks_by_num[key] = {
            "num": key,
            "marker": CIRCLED_1_TO_50[n - 1] if n <= 50 else f"({n})",
            "answer": ans,
            "slots": slots,
            "stem": question_stems.get(key, ""),
        }

    return {"byNum": blanks_by_num, "totalBlanks": total_slots}


def parse_traps() -> list[dict[str, str]]:
    lines = MATRIX_MD.read_text(encoding="utf-8").splitlines()
    traps: list[dict[str, str]] = []
    in_traps = False
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#### 3."):
            in_traps = True
            i += 1
            continue
        if in_traps:
            m_trap = re.match(r"^(\d+)\.\s+(.+)$", line)
            if m_trap:
                t_title = m_trap.group(2).strip()
                t_body = ""
                if i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r"^\d+\.", lines[i + 1].strip()):
                    t_body = lines[i + 1].strip()
                    i += 1
                traps.append({"title": t_title, "detail": t_body})
        i += 1
    return traps


# ---------------------------------------------------------------------------
# 2. CSS / HTML / JS Assets (Slidev Minimalist Whiteboard + Zero CDN)
# ---------------------------------------------------------------------------
CSS_CONTENT = r"""
:root {
  --slide-font-scale: 1;
  --stage-scale: 1;
  --cinema-bg: #181a1f;
  --board: #fcfbf8;
  --ink: #2c3543;
  --ink-strong: #161b22;
  --ink-muted: #64748b;
  --rule: #e3e0d7;
  --primary: #3b6e9c;
  --primary-hover: #2d577e;
  --accent: #3d755c;
  --warn: #8c6930;
  --danger: #a14343;
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  font-family: -apple-system, BlinkMacSystemFont, "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", "Segoe UI", sans-serif;
  background: var(--cinema-bg);
  color: var(--ink);
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
}

:focus-visible {
  outline: 2.5px solid #8cb2d4;
  outline-offset: 2px;
}

code.inline-code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.88em;
  background: #efede6;
  color: var(--ink-strong);
  padding: 1px 7px;
  border-radius: 6px;
}

/* Main Workspace: 100% Pure Projection Stage + Optional Collapsed Side Presenter */
.workspace {
  width: 100%;
  height: 100vh;
  display: flex;
  overflow: hidden;
  position: relative;
}

.stage-viewport {
  flex: 1;
  min-width: 0;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  cursor: default;
}

.stage-shell {
  width: 1280px;
  height: 720px;
  transform: scale(var(--stage-scale));
  transform-origin: center center;
  flex-shrink: 0;
}

.slide-canvas {
  width: 1280px;
  height: 720px;
  background: var(--board);
  border-radius: 10px;
  box-shadow: 0 28px 70px rgba(0, 0, 0, 0.48);
  padding: 58px 84px 52px;
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: hidden;
  font-size: calc(22px * var(--slide-font-scale));
  line-height: 1.5;
}

@keyframes slideFadeIn {
  from { opacity: 0.35; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}
.slide-canvas.anim-enter {
  animation: slideFadeIn 0.26s cubic-bezier(0.16, 1, 0.3, 1);
}

/* Corner Minimal Watermarks */
.corner-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  min-height: 26px;
}
.slide-eyebrow {
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 0.9px;
  text-transform: uppercase;
  color: var(--ink-muted);
}
.blank-cue {
  font-size: 13.5px;
  font-weight: 700;
  color: var(--primary);
  border: 1px solid #cbd9e6;
  background: #f3f7fb;
  padding: 2px 11px;
  border-radius: 99px;
}

.slide-h1 {
  margin: 0 0 28px;
  font-size: calc(40px * var(--slide-font-scale));
  line-height: 1.2;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: var(--ink-strong);
}

.slide-canvas.layout-cover .slide-h1 {
  font-size: calc(54px * var(--slide-font-scale));
  margin-bottom: 16px;
}
.slide-canvas.layout-section .slide-h1 {
  font-size: calc(50px * var(--slide-font-scale));
  margin-bottom: 30px;
}

.slide-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 0;
  position: relative;
  z-index: 2;
}
.slide-canvas.layout-table .slide-main,
.slide-canvas.layout-diagram .slide-main {
  justify-content: flex-start;
  padding-top: 4px;
}

.corner-bottom {
  position: absolute;
  right: 36px;
  bottom: 18px;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 14px;
  font-weight: 700;
  color: #94a3b8;
  font-variant-numeric: tabular-nums;
  z-index: 3;
}
.frag-dots {
  display: inline-flex;
  gap: 5px;
  align-items: center;
}
.frag-dot {
  width: 7px;
  height: 7px;
  border-radius: 99px;
  background: #dcd8ce;
  transition: background 0.2s ease, transform 0.2s ease;
}
.frag-dot.on {
  background: var(--primary);
  transform: scale(1.15);
}

.edge-progress {
  position: absolute;
  left: 0;
  bottom: 0;
  height: 3.5px;
  background: var(--primary);
  opacity: 0.72;
  transition: width 0.24s ease;
  z-index: 4;
}

/* Slidev Minimalist Whiteboard Typography & Components */
.hl {
  background: #dceaf8;
  color: #173a5e;
  padding: 2px 10px;
  border-radius: 6px;
  font-weight: 800;
}
.hl-sage {
  background: #dceee5;
  color: #1f4d39;
  padding: 2px 10px;
  border-radius: 6px;
  font-weight: 800;
}
.hl-warn {
  background: #f8e9c8;
  color: #6b4c14;
  padding: 2px 10px;
  border-radius: 6px;
  font-weight: 800;
}
.hl-danger {
  background: #f9dcdc;
  color: #7e2828;
  padding: 2px 10px;
  border-radius: 6px;
  font-weight: 800;
}

.hero-sub {
  font-size: 1.18em;
  color: var(--ink);
  margin: 0 0 18px;
  font-weight: 600;
}
.pill-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 10px;
}
.wb-pill {
  font-size: 0.78em;
  font-weight: 700;
  color: var(--primary);
  border: 1.5px solid #cbd9e6;
  padding: 4px 14px;
  border-radius: 99px;
}

.thin-rule {
  border: none;
  border-top: 1px solid var(--rule);
  margin: 22px 0;
  width: 100%;
}

.sec-watermark {
  position: absolute;
  right: 10px;
  top: -40px;
  font-size: 210px;
  font-weight: 900;
  color: rgba(59, 110, 156, 0.075);
  line-height: 1;
  pointer-events: none;
  user-select: none;
  z-index: 0;
}

.whiteboard-list {
  margin: 0;
  padding-left: 28px;
  list-style: disc;
  font-size: calc(25px * var(--slide-font-scale));
  line-height: 1.55;
  display: flex;
  flex-direction: column;
  gap: 15px;
}
.whiteboard-list li::marker { color: var(--primary); }

.story-list-wb {
  margin: 0;
  padding-left: 34px;
  font-size: calc(25px * var(--slide-font-scale));
  line-height: 1.55;
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.story-list-wb li::marker {
  color: var(--primary);
  font-weight: 800;
}

.big-question {
  font-size: calc(28px * var(--slide-font-scale));
  line-height: 1.48;
  font-weight: 700;
  color: var(--ink-strong);
  margin: 0 0 18px;
}

.split-compare {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 54px;
  align-items: start;
  width: 100%;
  position: relative;
}
.split-compare > div:nth-child(2) {
  border-left: 1px solid var(--rule);
  padding-left: 48px;
}
.col-label {
  font-size: 15px;
  font-weight: 800;
  letter-spacing: 0.7px;
  text-transform: uppercase;
  color: var(--ink-muted);
  margin-bottom: 14px;
}

.step-flow {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 40px;
  align-items: start;
  width: 100%;
}
.step-item {
  border-top: 2px solid var(--rule);
  padding-top: 16px;
}
.step-num {
  font-size: calc(48px * var(--slide-font-scale));
  font-weight: 900;
  color: rgba(59, 110, 156, 0.34);
  line-height: 1.05;
  margin-bottom: 10px;
}
.step-item h3 {
  margin: 0 0 8px;
  font-size: calc(25px * var(--slide-font-scale));
  font-weight: 800;
  color: var(--ink-strong);
}
.step-item p {
  margin: 0;
  font-size: calc(20px * var(--slide-font-scale));
  color: var(--ink);
  line-height: 1.5;
}

.big-num-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 28px;
  width: 100%;
}
.big-stat {
  border-left: 3px solid var(--primary);
  padding: 4px 0 4px 18px;
}
.big-num {
  font-size: calc(52px * var(--slide-font-scale));
  font-weight: 900;
  color: var(--primary);
  line-height: 1.1;
  margin-bottom: 6px;
  letter-spacing: -0.02em;
}
.big-lbl {
  font-size: calc(19px * var(--slide-font-scale));
  color: var(--ink-muted);
  line-height: 1.4;
}

/* Weight Bars (S02) */
.weight-wb {
  display: flex;
  flex-direction: column;
  gap: 20px;
  width: 100%;
}
.weight-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: calc(23px * var(--slide-font-scale));
  font-weight: 700;
  color: var(--ink-strong);
  margin-bottom: 8px;
}
.weight-track {
  height: 14px;
  background: #eceae2;
  border-radius: 99px;
  overflow: hidden;
}
.weight-fill { height: 100%; border-radius: 99px; }
.w-blue { background: #4a7ba6; }
.w-sage { background: #52826c; }
.w-indigo { background: #647194; }
.w-amber { background: #b89149; }

/* Minimal Borderless Whiteboard Table */
table.wb-table {
  width: 100%;
  border-collapse: collapse;
  font-size: calc(21px * var(--slide-font-scale));
  line-height: 1.48;
}
table.wb-table th, table.wb-table td {
  padding: 13px 12px;
  text-align: left;
  vertical-align: middle;
  border-bottom: 1px solid var(--rule);
}
table.wb-table th {
  font-size: 0.82em;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  color: var(--ink-muted);
  border-bottom: 2px solid #2c3543;
}
table.wb-table tr:last-child td { border-bottom: none; }

/* SVG Hero Diagram */
.diagram-hero {
  margin: 0 0 18px;
  width: 100%;
}
.diagram-hero svg {
  display: block;
  width: 100%;
  max-height: 350px;
}
.diagram-caption {
  text-align: center;
  font-size: 16px;
  color: var(--ink-muted);
  margin-top: 10px;
}

.one-line-punch {
  margin: 18px 0 0;
  font-size: calc(25px * var(--slide-font-scale));
  font-weight: 700;
  color: var(--ink-strong);
  text-align: center;
}

.asset-pill {
  display: inline-block;
  color: var(--primary);
  background: #eef4fa;
  border: 1.5px solid #c3d6e8;
  border-radius: 9px;
  padding: 4px 14px;
  font-weight: 800;
  text-decoration: none;
  font-size: 0.9em;
}
.asset-pill:hover { background: #dfecf7; }

/* Progressive Reveal (Fragments) */
.frag {
  opacity: 0;
  transform: translateY(12px);
  pointer-events: none;
  transition: opacity 0.32s cubic-bezier(0.16, 1, 0.3, 1), transform 0.32s cubic-bezier(0.16, 1, 0.3, 1);
}
.frag.visible {
  opacity: 1;
  transform: translateY(0);
  pointer-events: auto;
}

/* Inline Answer Reveal Box */
.reveal-box {
  margin-top: 22px;
  padding-top: 14px;
  border-top: 1px dashed #cbd5df;
}
.reveal-content {
  font-size: calc(22px * var(--slide-font-scale));
  line-height: 1.55;
  color: var(--ink-strong);
  background: #f1f6fb;
  border-left: 4px solid var(--primary);
  padding: 12px 18px;
  border-radius: 0 10px 10px 0;
}
.reveal-content.hidden { display: none; }
.reveal-hint {
  font-size: 15px;
  color: var(--ink-muted);
  cursor: pointer;
  background: none;
  border: none;
  font-family: inherit;
  font-weight: 700;
  padding: 2px 0;
}
.reveal-hint:hover { color: var(--primary); }

/* Auto-Hide Floating Bottom HUD Dock */
.hud-hover-zone {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  height: 84px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
  padding-bottom: 14px;
  z-index: 45;
  pointer-events: none;
}
.hud-dock {
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 99px;
  background: rgba(24, 26, 31, 0.86);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.36);
  color: #f1f5f9;
  opacity: 0;
  transform: translateY(12px);
  transition: opacity 0.22s ease, transform 0.22s ease;
}
.hud-hover-zone:hover .hud-dock,
.hud-dock:focus-within,
.hud-dock.pinned {
  opacity: 1;
  transform: translateY(0);
}

.hud-btn {
  border: none;
  background: transparent;
  color: #e2e8f0;
  border-radius: 99px;
  padding: 5px 10px;
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
  white-space: nowrap;
}
.hud-btn:hover { background: rgba(255, 255, 255, 0.14); color: #fff; }
.hud-btn.active { background: var(--primary); color: #fff; }
.hud-btn:disabled { opacity: 0.35; cursor: not-allowed; }
.hud-sep { width: 1px; height: 16px; background: rgba(255, 255, 255, 0.18); margin: 0 2px; }
.hud-counter {
  font-size: 12.5px;
  font-weight: 700;
  color: #cbd5e1;
  padding: 0 4px;
  font-variant-numeric: tabular-nums;
}

/* Non-intrusive Toast */
.toast-msg {
  position: fixed;
  top: 20px;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(24, 26, 31, 0.92);
  color: #f8fafc;
  padding: 9px 18px;
  border-radius: 99px;
  font-size: 13.5px;
  font-weight: 600;
  z-index: 120;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
}
.toast-msg.hidden { display: none; }

/* Single-Screen Optional Right Presenter Panel (Default Collapsed!) */
.presenter-panel {
  width: 380px;
  flex-shrink: 0;
  background: #faf9f5;
  border-left: 1px solid var(--rule);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  transition: width 0.18s ease, border-width 0.18s ease;
}
.presenter-panel.collapsed {
  width: 0;
  border-left-width: 0;
}
.presenter-scroll {
  flex: 1;
  overflow-y: auto;
  padding: 14px 16px 28px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.p-block {
  background: #fff;
  border: 1px solid var(--rule);
  border-radius: 10px;
  padding: 11px 13px;
}
.p-block-title {
  font-size: 11.5px;
  font-weight: 800;
  color: var(--ink-muted);
  text-transform: uppercase;
  letter-spacing: 0.4px;
  margin-bottom: 7px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.timer-row { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
.timer-display { font-size: 26px; font-weight: 800; font-variant-numeric: tabular-nums; color: var(--ink-strong); }
.timer-display.warn { color: #a16207; }
.timer-display.over { color: var(--danger); }
.session-clock { font-size: 12px; color: var(--ink-muted); font-variant-numeric: tabular-nums; }
.timer-actions { display: flex; gap: 6px; flex-wrap: wrap; }
.mini-btn {
  border: 1px solid var(--rule);
  background: #faf9f5;
  color: var(--ink-strong);
  border-radius: 6px;
  padding: 4px 9px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
}
.mini-btn:hover { background: #efede7; }
.mini-btn.primary { background: var(--primary); border-color: var(--primary); color: #fff; }
.notes-text { font-size: 13.5px; line-height: 1.62; color: var(--ink-strong); white-space: pre-wrap; }
.blank-ans-item {
  font-size: 13px;
  padding: 6px 8px;
  background: #faf9f5;
  border: 1px solid var(--rule);
  border-radius: 7px;
  margin-bottom: 6px;
  line-height: 1.48;
}
.blank-ans-item:last-child { margin-bottom: 0; }
.blank-ans-badge { font-weight: 800; color: var(--primary); margin-right: 4px; }
.p-links { display: flex; flex-direction: column; gap: 6px; }
.p-link {
  display: block;
  text-decoration: none;
  font-size: 13px;
  font-weight: 600;
  color: var(--primary);
  background: #faf9f5;
  border: 1px solid var(--rule);
  padding: 6px 10px;
  border-radius: 7px;
}
.p-link:hover { background: #eef4fa; }
.next-preview { font-size: 13px; color: var(--ink); line-height: 1.5; }

/* Overlays: Overview Grid, Glossary Drawer, Shortcuts Help */
.overlay-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(15, 17, 22, 0.56);
  z-index: 90;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
.overlay-backdrop.hidden { display: none; }
.overview-modal {
  width: min(1160px, 100%);
  max-height: calc(100vh - 48px);
  background: var(--board);
  border-radius: 14px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.4);
}
.modal-head {
  padding: 14px 20px;
  border-bottom: 1px solid var(--rule);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}
.modal-head h2 { margin: 0; font-size: 18px; color: var(--ink-strong); }
.filter-pills { display: flex; gap: 6px; flex-wrap: wrap; }
.filter-pill {
  border: 1px solid var(--rule);
  background: #f5f4ef;
  color: var(--ink);
  border-radius: 99px;
  padding: 4px 12px;
  font-size: 12.5px;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
}
.filter-pill.active { background: var(--primary); border-color: var(--primary); color: #fff; }
.overview-grid {
  padding: 18px 20px;
  overflow-y: auto;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 12px;
}
.ov-card {
  text-align: left;
  border: 1px solid var(--rule);
  background: #fff;
  border-radius: 10px;
  padding: 11px 13px;
  cursor: pointer;
  font-family: inherit;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.ov-card:hover { border-color: var(--primary); background: #f2f6fa; }
.ov-card.current { border: 2px solid var(--primary); background: #f2f6fa; }
.ov-top { display: flex; justify-content: space-between; font-size: 11.5px; font-weight: 800; color: var(--primary); }
.ov-title { font-size: 13.5px; font-weight: 700; color: var(--ink-strong); line-height: 1.4; }
.ov-meta { font-size: 11.5px; color: var(--ink-muted); }

.drawer {
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  width: min(440px, 100vw);
  background: var(--board);
  border-left: 1px solid var(--rule);
  box-shadow: -8px 0 32px rgba(0, 0, 0, 0.25);
  z-index: 95;
  display: flex;
  flex-direction: column;
}
.drawer.hidden { display: none; }
.drawer-head {
  padding: 13px 16px;
  border-bottom: 1px solid var(--rule);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.drawer-search {
  width: 100%;
  padding: 8px 11px;
  border: 1px solid var(--rule);
  border-radius: 8px;
  font-size: 14px;
  font-family: inherit;
  background: #fff;
}
.drawer-body { flex: 1; overflow-y: auto; padding: 12px 16px 24px; }
.term-item { border-bottom: 1px solid var(--rule); padding: 10px 0; }
.term-item-title { font-weight: 800; font-size: 14px; color: var(--ink-strong); }
.term-item-sub { font-size: 13px; color: var(--ink); margin-top: 3px; line-height: 1.5; }
.term-item-tip { font-size: 12px; color: var(--primary); margin-top: 3px; }

.help-card {
  width: min(540px, 100%);
  background: var(--board);
  border-radius: 14px;
  padding: 20px 24px;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.4);
}
.help-grid { display: grid; grid-template-columns: auto 1fr; gap: 8px 14px; font-size: 14px; margin-top: 12px; }
kbd {
  background: #efede6;
  border: 1px solid #d5d1c6;
  border-radius: 5px;
  padding: 2px 7px;
  font-family: ui-monospace, monospace;
  font-size: 12.5px;
  font-weight: 700;
}

/* Print all 55 slides 16:9 with all fragments visible */
.print-deck { display: none; }

@media (max-width: 980px) {
  .presenter-panel { position: fixed; right: 0; top: 0; bottom: 0; z-index: 60; }
}

@media print {
  @page { size: 1280px 720px landscape; margin: 0; }
  html, body { height: auto; overflow: visible; background: #fff; }
  .workspace, .hud-hover-zone, .overlay-backdrop, .drawer, .toast-msg { display: none !important; }
  .print-deck { display: block !important; }
  .print-slide {
    width: 1280px;
    height: 720px;
    page-break-after: always;
    break-after: page;
    border-radius: 0;
    box-shadow: none;
  }
  .print-slide .frag { opacity: 1 !important; transform: none !important; }
  .print-slide .reveal-content.hidden { display: block !important; }
}
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Exam AB-730 講師授課簡報（Slidev 白板極簡版）</title>
  <style>
__CSS__
  </style>
</head>
<body>
  <main class="workspace">
    <section class="stage-viewport" id="stageViewport" aria-label="投影片投影舞台">
      <div class="stage-shell" id="stageShell">
        <article class="slide-canvas" id="slideCanvas"></article>
      </div>
    </section>

    <aside class="presenter-panel collapsed" id="presenterPanel" aria-label="單螢幕講師面板">
      <div class="presenter-scroll">
        <div class="p-block">
          <div class="p-block-title">
            <span>⏱️ 當頁計時器</span>
            <span id="pSlotBadge">09:00–09:05</span>
          </div>
          <div class="timer-row">
            <div class="timer-display" id="timerDisplay">05:00</div>
            <div class="session-clock">累計 <span id="sessionClock">00:00:00</span></div>
          </div>
          <div class="timer-actions">
            <button type="button" class="mini-btn primary" id="btnTimerToggle">▶ 開始 (T)</button>
            <button type="button" class="mini-btn" id="btnTimerReset">↺ 重設</button>
            <button type="button" class="mini-btn" id="btnTimerAdd1">+1 分</button>
          </div>
        </div>

        <div class="p-block">
          <div class="p-block-title"><span>🎙️ 講師口述備忘稿</span></div>
          <div class="notes-text" id="pNotes"></div>
        </div>

        <div class="p-block" id="pBlanksBlock">
          <div class="p-block-title"><span>✏️ 對應學員填空解答</span></div>
          <div id="pBlanksBody"></div>
        </div>

        <div class="p-block" id="pRevealBlock">
          <div class="p-block-title">
            <span>🔓 破冰 / Lab 解答預覽</span>
            <button type="button" class="mini-btn" id="btnSyncReveal">於投影揭曉 (R)</button>
          </div>
          <div class="notes-text" id="pRevealBody"></div>
        </div>

        <div class="p-block">
          <div class="p-block-title"><span>🔗 課堂常用資源</span></div>
          <div class="p-links">
            <a class="p-link" href="../../labs-assets/00_README_素材清單與講師解答.md" target="_blank" rel="noopener noreferrer">🔒 實作素材清單與講師解答</a>
            <a class="p-link" href="../student-guide/AB730_互動式學員講義.html" target="_blank" rel="noopener noreferrer">📘 電子書互動學員講義</a>
            <a class="p-link" href="../../web-quiz-app/index.html" target="_blank" rel="noopener noreferrer">🎯 互動刷題網頁 v2.0</a>
          </div>
        </div>

        <div class="p-block">
          <div class="p-block-title"><span>⏭️ 下一頁預告</span></div>
          <div class="next-preview" id="pNextPreview"></div>
        </div>
      </div>
    </aside>
  </main>

  <!-- Auto-Hide Bottom HUD Capsule -->
  <div class="hud-hover-zone">
    <nav class="hud-dock" id="hudDock" aria-label="簡報控制膠囊">
      <button type="button" class="hud-btn" id="btnHudPrev" title="上一步 (←)">←</button>
      <span class="hud-counter" id="slideCounter">01 / 55</span>
      <button type="button" class="hud-btn" id="btnHudNext" title="下一步 (→ / Space)">→</button>
      <span class="hud-sep"></span>
      <button type="button" class="hud-btn" id="btnFontDec" title="縮小字級 (-)">A-</button>
      <button type="button" class="hud-btn" id="btnFontInc" title="放大字級 (+)">A+</button>
      <span class="hud-sep"></span>
      <button type="button" class="hud-btn" id="btnOverview" title="目錄總覽 (G)">總覽</button>
      <button type="button" class="hud-btn" id="btnGlossary" title="白話詞典 (D)">詞典</button>
      <button type="button" class="hud-btn" id="btnPresenter" title="單螢幕講師側欄 (N)">側欄 N</button>
      <button type="button" class="hud-btn" id="btnPopupPresenter" title="獨立副螢幕演講者視窗 (S)">副螢幕 S</button>
      <span class="hud-sep"></span>
      <button type="button" class="hud-btn" id="btnFullscreen" title="全螢幕 (F)">⛶</button>
      <button type="button" class="hud-btn" id="btnPrintDeck" title="列印 / 匯出 PDF">🖨️</button>
      <button type="button" class="hud-btn" id="btnHelp" title="快捷鍵說明 (?)">?</button>
    </nav>
  </div>

  <div class="toast-msg hidden" id="toastMsg" role="status" aria-live="polite"></div>
  <section class="print-deck" id="printDeck" aria-hidden="true"></section>

  <!-- Overview Grid Modal -->
  <div class="overlay-backdrop hidden" id="overviewBackdrop" role="dialog" aria-modal="true" aria-label="投影片總覽">
    <div class="overview-modal">
      <div class="modal-head">
        <h2>投影片目錄總覽（55 頁）</h2>
        <div class="filter-pills" id="overviewFilters">
          <button type="button" class="filter-pill active" data-filter="all">全部 (55)</button>
          <button type="button" class="filter-pill" data-filter="day1">Day 1 (31)</button>
          <button type="button" class="filter-pill" data-filter="day2">Day 2 (24)</button>
        </div>
        <button type="button" class="mini-btn" id="btnCloseOverview">✕ 關閉 (Esc)</button>
      </div>
      <div class="overview-grid" id="overviewGrid"></div>
    </div>
  </div>

  <!-- Glossary Drawer -->
  <aside class="drawer hidden" id="glossaryDrawer" aria-label="零基礎名詞白話詞典">
    <div class="drawer-head">
      <strong>📖 名詞白話詞典（80 詞＋14 觸發字）</strong>
      <button type="button" class="mini-btn" id="btnCloseGlossary">✕</button>
    </div>
    <div style="padding: 10px 16px; border-bottom: 1px solid var(--rule);">
      <input type="search" class="drawer-search" id="glossarySearch" placeholder="搜尋中英文名詞，例如 EDP、Graph、Cowork..." />
    </div>
    <div class="drawer-body" id="glossaryBody"></div>
  </aside>

  <!-- Shortcuts Help Modal -->
  <div class="overlay-backdrop hidden" id="helpBackdrop" role="dialog" aria-modal="true" aria-label="快捷鍵說明">
    <div class="help-card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h3 style="margin:0;">⌨️ 講師授課快捷鍵</h3>
        <button type="button" class="mini-btn" id="btnCloseHelp">✕</button>
      </div>
      <div class="help-grid">
        <kbd>← / → / Space</kbd><span>逐步推進（先亮出重點，再換下一頁）</span>
        <kbd>Shift + ← / →</kbd><span>直接跳上一頁 ／ 下一頁</span>
        <kbd>S</kbd><span>開啟「獨立副螢幕演講者視窗」（雙向同步）</span>
        <kbd>N / P</kbd><span>開啟／收合 單螢幕右側講師面板</span>
        <kbd>G</kbd><span>開啟／關閉 55 頁目錄總覽</span>
        <kbd>R</kbd><span>於投影幕揭曉／隱藏 當前解答</span>
        <kbd>T</kbd><span>開始／暫停 當頁配速計時器</span>
        <kbd>D</kbd><span>開啟／關閉 名詞白話詞典抽屜</span>
        <kbd>+ / -</kbd><span>放大／縮小 投影片內文字級</span>
        <kbd>F</kbd><span>進入／離開 全螢幕投影</span>
      </div>
    </div>
  </div>

  <script id="slides-data" type="application/json">__SLIDES_JSON__</script>
  <script>
__JS__
  </script>
</body>
</html>
"""

JS_CONTENT = r"""
(function () {
  const DATA = JSON.parse(document.getElementById("slides-data").textContent);
  const SLIDES = DATA.slides;
  const BLANKS = DATA.blanksByNum;
  const GLOSSARY = DATA.glossary;

  const FONT_STEPS = [0.92, 1.0, 1.08, 1.16];
  let fontIdx = 1;
  try {
    const saved = localStorage.getItem("ab730_slides_font_idx");
    if (saved !== null && FONT_STEPS[Number(saved)] !== undefined) fontIdx = Number(saved);
  } catch (e) {}

  let currentIdx = 0;
  let fragStep = 0;
  let presenterOpen = false;
  let revealOpen = false;
  let overviewFilter = "all";
  let speakerWin = null;

  let remainingSec = (SLIDES[0]?.durationMin || 5) * 60;
  let timerRunning = false;
  let sessionSec = 0;
  let toastTimer = null;

  const els = {
    stageViewport: document.getElementById("stageViewport"),
    slideCanvas: document.getElementById("slideCanvas"),
    presenterPanel: document.getElementById("presenterPanel"),
    hudDock: document.getElementById("hudDock"),
    slideCounter: document.getElementById("slideCounter"),
    btnHudPrev: document.getElementById("btnHudPrev"),
    btnHudNext: document.getElementById("btnHudNext"),
    btnFontDec: document.getElementById("btnFontDec"),
    btnFontInc: document.getElementById("btnFontInc"),
    btnOverview: document.getElementById("btnOverview"),
    btnGlossary: document.getElementById("btnGlossary"),
    btnPresenter: document.getElementById("btnPresenter"),
    btnPopupPresenter: document.getElementById("btnPopupPresenter"),
    btnFullscreen: document.getElementById("btnFullscreen"),
    btnPrintDeck: document.getElementById("btnPrintDeck"),
    btnHelp: document.getElementById("btnHelp"),
    toastMsg: document.getElementById("toastMsg"),
    pSlotBadge: document.getElementById("pSlotBadge"),
    timerDisplay: document.getElementById("timerDisplay"),
    sessionClock: document.getElementById("sessionClock"),
    btnTimerToggle: document.getElementById("btnTimerToggle"),
    btnTimerReset: document.getElementById("btnTimerReset"),
    btnTimerAdd1: document.getElementById("btnTimerAdd1"),
    pNotes: document.getElementById("pNotes"),
    pBlanksBlock: document.getElementById("pBlanksBlock"),
    pBlanksBody: document.getElementById("pBlanksBody"),
    pRevealBlock: document.getElementById("pRevealBlock"),
    pRevealBody: document.getElementById("pRevealBody"),
    btnSyncReveal: document.getElementById("btnSyncReveal"),
    pNextPreview: document.getElementById("pNextPreview"),
    printDeck: document.getElementById("printDeck"),
    overviewBackdrop: document.getElementById("overviewBackdrop"),
    overviewFilters: document.getElementById("overviewFilters"),
    overviewGrid: document.getElementById("overviewGrid"),
    btnCloseOverview: document.getElementById("btnCloseOverview"),
    glossaryDrawer: document.getElementById("glossaryDrawer"),
    glossarySearch: document.getElementById("glossarySearch"),
    glossaryBody: document.getElementById("glossaryBody"),
    btnCloseGlossary: document.getElementById("btnCloseGlossary"),
    helpBackdrop: document.getElementById("helpBackdrop"),
    btnCloseHelp: document.getElementById("btnCloseHelp"),
  };

  function pad2(n) { return String(n).padStart(2, "0"); }
  function fmtSec(total) {
    const neg = total < 0;
    const abs = Math.abs(total);
    return (neg ? "-" : "") + pad2(Math.floor(abs / 60)) + ":" + pad2(abs % 60);
  }
  function fmtHMS(total) {
    const h = Math.floor(total / 3600);
    const m = Math.floor((total % 3600) / 60);
    return pad2(h) + ":" + pad2(m) + ":" + pad2(total % 60);
  }

  function showToast(msg) {
    els.toastMsg.textContent = msg;
    els.toastMsg.classList.remove("hidden");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => els.toastMsg.classList.add("hidden"), 3400);
  }

  function applyFontScale() {
    document.documentElement.style.setProperty("--slide-font-scale", String(FONT_STEPS[fontIdx]));
    els.btnFontDec.disabled = fontIdx === 0;
    els.btnFontInc.disabled = fontIdx === FONT_STEPS.length - 1;
    try { localStorage.setItem("ab730_slides_font_idx", String(fontIdx)); } catch (e) {}
  }

  function resizeStage() {
    const rect = els.stageViewport.getBoundingClientRect();
    const padX = 28;
    const padY = 22;
    const scale = Math.min(Math.max(320, rect.width - padX) / 1280, Math.max(200, rect.height - padY) / 720, 1.5);
    document.documentElement.style.setProperty("--stage-scale", scale.toFixed(4));
  }

  function getFragCount() {
    return els.slideCanvas.querySelectorAll(".frag").length;
  }

  function applyFragVisibility() {
    const frags = els.slideCanvas.querySelectorAll(".frag");
    frags.forEach((el, i) => el.classList.toggle("visible", i < fragStep));
    const dots = els.slideCanvas.querySelectorAll(".frag-dot");
    dots.forEach((d, i) => d.classList.toggle("on", i < fragStep));
  }

  function buildSlideMarkup(slide, idx, isPrint) {
    const blankChips = (slide.blanks || []).map((b) => (BLANKS[b] ? BLANKS[b].marker : "(" + b + ")"));
    const blankBadge = blankChips.length ? '<span class="blank-cue">填空 ' + blankChips.join(" ") + "</span>" : "";

    let revealMarkup = "";
    if (slide.revealHtml) {
      const hiddenCls = revealOpen && !isPrint ? "" : " hidden";
      const hintTxt = revealOpen ? "🙈 收合解答 (R)" : "🔓 點擊或按 R 揭曉：" + (slide.revealTitle || "解答");
      revealMarkup =
        '<div class="reveal-box">' +
        (isPrint ? "" : '<button type="button" class="reveal-hint" data-action="toggle-reveal">' + hintTxt + "</button>") +
        '<div class="reveal-content' + hiddenCls + '">' + slide.revealHtml + "</div></div>";
    }

    const temp = document.createElement("div");
    temp.innerHTML = slide.html;
    const fTotal = temp.querySelectorAll(".frag").length;
    const dotsHtml = fTotal && !isPrint
      ? '<span class="frag-dots">' + Array.from({ length: fTotal }, () => '<span class="frag-dot"></span>').join("") + "</span>"
      : "";

    const pct = (((idx + 1) / SLIDES.length) * 100).toFixed(2);

    return (
      '<div class="corner-top">' +
      '<span class="slide-eyebrow">' + slide.kicker + "</span>" +
      blankBadge +
      "</div>" +
      '<h1 class="slide-h1">' + slide.title + "</h1>" +
      '<div class="slide-main">' + slide.html + revealMarkup + "</div>" +
      '<div class="corner-bottom">' + dotsHtml + "<span>" + pad2(idx + 1) + " / " + pad2(SLIDES.length) + "</span></div>" +
      '<div class="edge-progress" style="width:' + pct + '%"></div>'
    );
  }

  function getDeckState() {
    const slide = SLIDES[currentIdx];
    const nextSlide = SLIDES[currentIdx + 1] || null;
    const blanks = (slide.blanks || []).map((bid) => BLANKS[bid]).filter(Boolean);
    return {
      idx: currentIdx,
      total: SLIDES.length,
      fragStep,
      fragTotal: getFragCount(),
      revealOpen,
      timerRunning,
      remainingSec,
      sessionSec,
      slide,
      nextSlide,
      blanks,
    };
  }

  function syncSpeakerWindow() {
    if (!speakerWin || speakerWin.closed) return;
    try {
      if (typeof speakerWin.__syncState === "function") {
        speakerWin.__syncState(getDeckState());
      }
    } catch (e) {}
  }

  function updateTimerUI() {
    els.timerDisplay.textContent = fmtSec(remainingSec);
    els.timerDisplay.classList.toggle("warn", remainingSec > 0 && remainingSec <= 60);
    els.timerDisplay.classList.toggle("over", remainingSec <= 0);
    els.btnTimerToggle.textContent = timerRunning ? "⏸ 暫停 (T)" : "▶ 開始 (T)";
    els.sessionClock.textContent = fmtHMS(sessionSec);
    syncSpeakerWindow();
  }

  function renderPresenter(slide, idx) {
    els.pSlotBadge.textContent = slide.timeSlot + " · " + slide.durationMin + "m";
    els.pNotes.textContent = slide.notes || "";

    const blanks = slide.blanks || [];
    if (!blanks.length) {
      els.pBlanksBlock.style.display = "none";
    } else {
      els.pBlanksBlock.style.display = "";
      els.pBlanksBody.innerHTML = blanks
        .map((bid) => {
          const item = BLANKS[bid];
          if (!item) return "";
          return (
            '<div class="blank-ans-item">' +
            '<span class="blank-ans-badge">' + item.marker + "</span><strong>" + item.answer + "</strong>" +
            (item.stem ? '<div style="color:#64748b;font-size:12px;margin-top:2px;">' + item.stem + "</div>" : "") +
            "</div>"
          );
        })
        .join("");
    }

    if (!slide.revealHtml) {
      els.pRevealBlock.style.display = "none";
    } else {
      els.pRevealBlock.style.display = "";
      els.pRevealBody.innerHTML = slide.revealHtml;
      els.btnSyncReveal.textContent = revealOpen ? "🙈 隱藏投影解答 (R)" : "🔓 於投影揭曉 (R)";
    }

    const nextSlide = SLIDES[idx + 1];
    els.pNextPreview.innerHTML = nextSlide
      ? "<strong>" + nextSlide.id + "｜" + nextSlide.section + "</strong><br>" + nextSlide.title + "（" + nextSlide.durationMin + "m）"
      : "<strong>已達最後一頁（S55）</strong><br>祝全班順利通過 Exam AB-730！";
  }

  function renderCurrentSlide(animate) {
    const slide = SLIDES[currentIdx];
    els.slideCounter.textContent = pad2(currentIdx + 1) + " / " + pad2(SLIDES.length);
    els.btnHudPrev.disabled = currentIdx === 0 && fragStep === 0 && !revealOpen;
    els.btnHudNext.disabled = currentIdx === SLIDES.length - 1 && fragStep >= getFragCount() && (!slide.revealHtml || revealOpen);

    els.slideCanvas.className = "slide-canvas layout-" + (slide.layout || "content") + (animate ? " anim-enter" : "");
    els.slideCanvas.innerHTML = buildSlideMarkup(slide, currentIdx, false);
    applyFragVisibility();
    renderPresenter(slide, currentIdx);
    updateTimerUI();

    const targetHash = "#slide-" + pad2(currentIdx + 1);
    if (location.hash !== targetHash) {
      try { history.replaceState(null, "", targetHash); } catch (e) {}
    }
    syncSpeakerWindow();
  }

  function goToSlide(idx, resetTimer, initialFragEnd) {
    const clamped = Math.max(0, Math.min(SLIDES.length - 1, idx));
    const changed = clamped !== currentIdx;
    currentIdx = clamped;
    if (changed || resetTimer) {
      revealOpen = false;
      remainingSec = (SLIDES[currentIdx].durationMin || 5) * 60;
      timerRunning = false;
    }
    // Render first to count fragments cleanly
    els.slideCanvas.innerHTML = buildSlideMarkup(SLIDES[currentIdx], currentIdx, false);
    const totalFrags = getFragCount();
    fragStep = initialFragEnd ? totalFrags : 0;
    renderCurrentSlide(changed);
  }

  function nextStep() {
    const totalFrags = getFragCount();
    if (fragStep < totalFrags) {
      fragStep += 1;
      applyFragVisibility();
      els.btnHudPrev.disabled = false;
      els.btnHudNext.disabled = currentIdx === SLIDES.length - 1 && fragStep >= totalFrags && (!SLIDES[currentIdx].revealHtml || revealOpen);
      syncSpeakerWindow();
      return;
    }
    if (SLIDES[currentIdx].revealHtml && !revealOpen) {
      toggleReveal();
      return;
    }
    if (currentIdx < SLIDES.length - 1) {
      goToSlide(currentIdx + 1, true, false);
    }
  }

  function prevStep() {
    if (revealOpen) {
      toggleReveal();
      return;
    }
    if (fragStep > 0) {
      fragStep -= 1;
      applyFragVisibility();
      els.btnHudPrev.disabled = currentIdx === 0 && fragStep === 0;
      els.btnHudNext.disabled = false;
      syncSpeakerWindow();
      return;
    }
    if (currentIdx > 0) {
      goToSlide(currentIdx - 1, true, true);
    }
  }

  function togglePresenter(forceState) {
    presenterOpen = forceState !== undefined ? forceState : !presenterOpen;
    els.presenterPanel.classList.toggle("collapsed", !presenterOpen);
    els.btnPresenter.classList.toggle("active", presenterOpen);
    setTimeout(resizeStage, 190);
  }

  function toggleReveal() {
    if (!SLIDES[currentIdx].revealHtml) return;
    revealOpen = !revealOpen;
    renderCurrentSlide(false);
  }

  function openSpeakerPopup() {
    if (speakerWin && !speakerWin.closed) {
      speakerWin.focus();
      syncSpeakerWindow();
      return;
    }
    const win = window.open("", "ab730_speaker_view", "width=1160,height=740,menubar=no,toolbar=no,location=no,status=no");
    if (!win) {
      showToast("瀏覽器已攔截彈窗，請允許彈出視窗或改按 N 使用單螢幕講師面板");
      return;
    }
    speakerWin = win;
    const popupHtml = `<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="UTF-8"><title>AB-730 演講者副螢幕視窗</title>
<style>
  body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Noto Sans TC","PingFang TC",sans-serif;background:#1c1f26;color:#f1f5f9;display:flex;flex-direction:column;height:100vh;}
  header{padding:10px 18px;background:#14161c;border-bottom:1px solid #2d3340;display:flex;justify-content:space-between;align-items:center;gap:12px;}
  .main{flex:1;display:grid;grid-template-columns:1.1fr 0.9fr;gap:16px;padding:16px;min-height:0;}
  .col{display:flex;flex-direction:column;gap:12px;min-height:0;}
  .card{background:#252932;border:1px solid #353b48;border-radius:10px;padding:14px 16px;overflow:auto;}
  .lbl{font-size:11.5px;font-weight:800;color:#94a3b8;text-transform:uppercase;letter-spacing:0.6px;margin-bottom:8px;display:flex;justify-content:space-between;}
  .timer{font-size:38px;font-weight:900;font-variant-numeric:tabular-nums;}
  .timer.warn{color:#fbbf24;} .timer.over{color:#f87171;}
  .btn{border:1px solid #475569;background:#334155;color:#f8fafc;border-radius:7px;padding:6px 12px;font-size:13px;font-weight:700;cursor:pointer;}
  .btn:hover{background:#475569;} .btn.pri{background:#3b6e9c;border-color:#3b6e9c;}
  .notes{font-size:16px;line-height:1.68;white-space:pre-wrap;color:#e2e8f0;}
  .blank{background:#1e222a;border:1px solid #353b48;border-radius:7px;padding:8px 10px;margin-bottom:6px;font-size:14px;}
  .mini-slide{background:#fcfbf8;color:#1e293b;border-radius:8px;padding:14px 18px;font-size:14px;line-height:1.45;}
</style></head><body>
<header>
  <div><strong id="spTitle">S01</strong> <span id="spSub" style="color:#94a3b8;margin-left:8px;"></span></div>
  <div style="display:flex;gap:8px;align-items:center;">
    <button class="btn" id="spPrev">← 上一步</button>
    <button class="btn pri" id="spNext">下一步 (Space) →</button>
    <button class="btn" id="spReveal">揭曉解答 (R)</button>
  </div>
</header>
<div class="main">
  <div class="col">
    <div class="card">
      <div class="lbl"><span>⏱️ 當頁倒數計時</span><span id="spSession">累計 00:00:00</span></div>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;">
        <div class="timer" id="spTimer">05:00</div>
        <div style="display:flex;gap:6px;">
          <button class="btn pri" id="spTimerBtn">▶ 開始</button>
          <button class="btn" id="spResetBtn">↺ 重設</button>
          <button class="btn" id="spAdd1Btn">+1m</button>
        </div>
      </div>
    </div>
    <div class="card" style="flex:1;">
      <div class="lbl"><span>🎙️ 講師口述備忘稿</span><span id="spFragInfo"></span></div>
      <div class="notes" id="spNotes"></div>
    </div>
  </div>
  <div class="col">
    <div class="card">
      <div class="lbl"><span>📺 主舞台目前畫面摘要</span></div>
      <div class="mini-slide"><strong id="spCanvasTitle" style="font-size:16px;"></strong><div id="spRevealPreview" style="margin-top:8px;"></div></div>
    </div>
    <div class="card" style="flex:1;">
      <div class="lbl"><span>✏️ 本頁對應學員填空解答</span></div>
      <div id="spBlanks"></div>
    </div>
    <div class="card">
      <div class="lbl"><span>⏭️ 下一頁預告</span></div>
      <div id="spNextSlide" style="font-size:14px;"></div>
    </div>
  </div>
</div>
<script>
  function pad2(n){return String(n).padStart(2,"0");}
  function fmtSec(t){var neg=t<0,a=Math.abs(t);return (neg?"-":"")+pad2(Math.floor(a/60))+":"+pad2(a%60);}
  function fmtHMS(t){return pad2(Math.floor(t/3600))+":"+pad2(Math.floor((t%3600)/60))+":"+pad2(t%60);}
  window.__syncState = function(st) {
    document.getElementById("spTitle").textContent = st.slide.id + " (" + pad2(st.idx+1) + "/" + pad2(st.total) + ")";
    document.getElementById("spSub").textContent = "Day " + st.slide.day + " · " + st.slide.section + " · " + st.slide.timeSlot;
    document.getElementById("spFragInfo").textContent = "步驟 " + st.fragStep + " / " + st.fragTotal;
    var tm = document.getElementById("spTimer");
    tm.textContent = fmtSec(st.remainingSec);
    tm.className = "timer" + (st.remainingSec <= 0 ? " over" : st.remainingSec <= 60 ? " warn" : "");
    document.getElementById("spSession").textContent = "累計 " + fmtHMS(st.sessionSec);
    document.getElementById("spTimerBtn").textContent = st.timerRunning ? "⏸ 暫停" : "▶ 開始";
    document.getElementById("spNotes").textContent = st.slide.notes || "";
    document.getElementById("spCanvasTitle").textContent = st.slide.title;
    var rev = document.getElementById("spRevealPreview");
    rev.innerHTML = st.slide.revealHtml ? "<div><strong>解答預覽：</strong>" + st.slide.revealHtml + "</div>" : "<span style='color:#64748b'>（本頁無隱藏解答）</span>";
    document.getElementById("spReveal").style.display = st.slide.revealHtml ? "" : "none";
    document.getElementById("spReveal").textContent = st.revealOpen ? "🙈 隱藏解答 (R)" : "🔓 揭曉解答 (R)";
    var bEl = document.getElementById("spBlanks");
    bEl.innerHTML = st.blanks.length ? st.blanks.map(function(b){return '<div class="blank"><strong style="color:#7dd3fc;">'+b.marker+' '+b.answer+'</strong><div style="color:#94a3b8;font-size:12px;margin-top:2px;">'+b.stem+'</div></div>';}).join("") : "<span style='color:#94a3b8;font-size:13px;'>本頁無對應填空題號</span>";
    document.getElementById("spNextSlide").innerHTML = st.nextSlide ? "<strong>"+st.nextSlide.id+"</strong> "+st.nextSlide.title+"（"+st.nextSlide.durationMin+"m）" : "最後一頁";
  };
  function api(){ return window.opener && window.opener.__AB730_DECK__; }
  document.getElementById("spPrev").onclick = function(){ api()?.prevStep(); };
  document.getElementById("spNext").onclick = function(){ api()?.nextStep(); };
  document.getElementById("spReveal").onclick = function(){ api()?.toggleReveal(); };
  document.getElementById("spTimerBtn").onclick = function(){ api()?.toggleTimer(); };
  document.getElementById("spResetBtn").onclick = function(){ api()?.resetTimer(); };
  document.getElementById("spAdd1Btn").onclick = function(){ api()?.addMinute(); };
  document.addEventListener("keydown", function(e){
    if(e.key==="ArrowRight"||e.key===" "){e.preventDefault();api()?.nextStep();}
    else if(e.key==="ArrowLeft"){e.preventDefault();api()?.prevStep();}
    else if(e.key==="r"||e.key==="R"){api()?.toggleReveal();}
    else if(e.key==="t"||e.key==="T"){api()?.toggleTimer();}
  });
` + "</scr" + "ipt></body></html>";
    win.document.open();
    win.document.write(popupHtml);
    win.document.close();
    setTimeout(syncSpeakerWindow, 60);
  }

  function renderOverview() {
    const list = SLIDES.map((s, i) => ({ s, i })).filter(({ s }) => {
      if (overviewFilter === "day1") return s.day === 1;
      if (overviewFilter === "day2") return s.day === 2;
      return true;
    });
    els.overviewGrid.innerHTML = list
      .map(({ s, i }) => {
        const cur = i === currentIdx ? " current" : "";
        const bl = (s.blanks || []).length ? " · 填空 " + s.blanks.length : "";
        return (
          '<button type="button" class="ov-card' + cur + '" data-jump="' + i + '">' +
          '<div class="ov-top"><span>' + s.id + " · Day " + s.day + "</span><span>" + s.durationMin + "m</span></div>" +
          '<div class="ov-title">' + s.title + "</div>" +
          '<div class="ov-meta">' + s.section + bl + "</div>" +
          "</button>"
        );
      })
      .join("");
  }

  function toggleOverview(forceOpen) {
    const shouldOpen = forceOpen !== undefined ? forceOpen : els.overviewBackdrop.classList.contains("hidden");
    els.overviewBackdrop.classList.toggle("hidden", !shouldOpen);
    if (shouldOpen) renderOverview();
  }

  function renderGlossary(query) {
    const q = (query || "").trim().toLowerCase();
    const matchedTerms = (GLOSSARY.terms || []).filter((t) =>
      !q || t.en.toLowerCase().includes(q) || t.zh.toLowerCase().includes(q) || t.analogy.toLowerCase().includes(q) || t.tip.toLowerCase().includes(q)
    );
    const matchedTriggers = (GLOSSARY.triggers || []).filter((tr) =>
      !q || tr.en.toLowerCase().includes(q) || tr.zh.toLowerCase().includes(q) || tr.hint.toLowerCase().includes(q)
    );
    const termsHtml = matchedTerms
      .map((t) => '<div class="term-item"><div class="term-item-title">' + t.id + " · " + t.en + "（" + t.zh + '）</div><div class="term-item-sub">🏫 ' + t.analogy + '</div><div class="term-item-tip">🎯 ' + t.tip + "</div></div>")
      .join("");
    const trigHtml = matchedTriggers.length
      ? '<h4 style="margin:14px 0 6px;color:#3b6e9c;">I 區｜考場觸發字（' + matchedTriggers.length + "）</h4>" +
        matchedTriggers.map((tr) => '<div class="term-item"><div class="term-item-title">' + tr.en + " → " + tr.zh + '</div><div class="term-item-tip">' + tr.hint + "</div></div>").join("")
      : "";
    els.glossaryBody.innerHTML = (termsHtml || '<p style="color:#64748b;">查無符合名詞，請換個關鍵字。</p>') + trigHtml;
  }

  function toggleGlossary(forceOpen) {
    const shouldOpen = forceOpen !== undefined ? forceOpen : els.glossaryDrawer.classList.contains("hidden");
    els.glossaryDrawer.classList.toggle("hidden", !shouldOpen);
    if (shouldOpen) {
      renderGlossary(els.glossarySearch.value);
      els.glossarySearch.focus();
    }
  }

  function buildPrintDeck() {
    if (els.printDeck.childElementCount > 0) return;
    els.printDeck.innerHTML = SLIDES.map(
      (s, i) => '<article class="slide-canvas print-slide layout-' + (s.layout || "content") + '">' + buildSlideMarkup(s, i, true) + "</article>"
    ).join("");
  }

  // Expose API for Speaker Window sync
  window.__AB730_DECK__ = {
    getState: getDeckState,
    nextStep,
    prevStep,
    goToSlide: (i) => goToSlide(i, true, false),
    toggleReveal,
    toggleTimer: () => { timerRunning = !timerRunning; updateTimerUI(); },
    resetTimer: () => { timerRunning = false; remainingSec = (SLIDES[currentIdx].durationMin || 5) * 60; updateTimerUI(); },
    addMinute: () => { remainingSec += 60; updateTimerUI(); },
  };

  // Stage clicks: blank area advances, reveal/links do their own action
  els.slideCanvas.addEventListener("click", (e) => {
    const actEl = e.target.closest("[data-action]");
    if (actEl) {
      if (actEl.getAttribute("data-action") === "toggle-reveal") toggleReveal();
      return;
    }
    if (e.target.closest("a, button")) return;
    nextStep();
  });

  els.btnHudPrev.addEventListener("click", prevStep);
  els.btnHudNext.addEventListener("click", nextStep);
  els.btnFontDec.addEventListener("click", () => { if (fontIdx > 0) { fontIdx -= 1; applyFontScale(); } });
  els.btnFontInc.addEventListener("click", () => { if (fontIdx < FONT_STEPS.length - 1) { fontIdx += 1; applyFontScale(); } });
  els.btnPresenter.addEventListener("click", () => togglePresenter());
  els.btnPopupPresenter.addEventListener("click", openSpeakerPopup);
  els.btnOverview.addEventListener("click", () => toggleOverview());
  els.btnCloseOverview.addEventListener("click", () => toggleOverview(false));
  els.overviewBackdrop.addEventListener("click", (e) => { if (e.target === els.overviewBackdrop) toggleOverview(false); });
  els.overviewFilters.addEventListener("click", (e) => {
    const pill = e.target.closest("[data-filter]");
    if (!pill) return;
    overviewFilter = pill.getAttribute("data-filter");
    els.overviewFilters.querySelectorAll(".filter-pill").forEach((el) => el.classList.toggle("active", el === pill));
    renderOverview();
  });
  els.overviewGrid.addEventListener("click", (e) => {
    const card = e.target.closest("[data-jump]");
    if (!card) return;
    goToSlide(Number(card.getAttribute("data-jump")), true, false);
    toggleOverview(false);
  });

  els.btnGlossary.addEventListener("click", () => toggleGlossary());
  els.btnCloseGlossary.addEventListener("click", () => toggleGlossary(false));
  els.glossarySearch.addEventListener("input", () => renderGlossary(els.glossarySearch.value));

  els.btnHelp.addEventListener("click", () => els.helpBackdrop.classList.toggle("hidden"));
  els.btnCloseHelp.addEventListener("click", () => els.helpBackdrop.classList.add("hidden"));
  els.helpBackdrop.addEventListener("click", (e) => { if (e.target === els.helpBackdrop) els.helpBackdrop.classList.add("hidden"); });

  els.btnFullscreen.addEventListener("click", () => {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(() => {});
    else document.exitFullscreen?.().catch(() => {});
  });
  els.btnPrintDeck.addEventListener("click", () => { buildPrintDeck(); window.print(); });
  window.addEventListener("beforeprint", buildPrintDeck);

  els.btnTimerToggle.addEventListener("click", () => { timerRunning = !timerRunning; updateTimerUI(); });
  els.btnTimerReset.addEventListener("click", () => { timerRunning = false; remainingSec = (SLIDES[currentIdx].durationMin || 5) * 60; updateTimerUI(); });
  els.btnTimerAdd1.addEventListener("click", () => { remainingSec += 60; updateTimerUI(); });
  els.btnSyncReveal.addEventListener("click", toggleReveal);

  // Keyboard shortcuts
  document.addEventListener("keydown", (e) => {
    const tag = (e.target && e.target.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA") {
      if (e.key === "Escape") { toggleGlossary(false); e.target.blur(); }
      return;
    }
    if (e.key === "Escape") {
      toggleOverview(false);
      toggleGlossary(false);
      els.helpBackdrop.classList.add("hidden");
      return;
    }
    if (e.shiftKey && (e.key === "ArrowRight" || e.key === "PageDown")) {
      e.preventDefault();
      if (currentIdx < SLIDES.length - 1) goToSlide(currentIdx + 1, true, false);
    } else if (e.shiftKey && (e.key === "ArrowLeft" || e.key === "PageUp")) {
      e.preventDefault();
      if (currentIdx > 0) goToSlide(currentIdx - 1, true, false);
    } else if (e.key === "ArrowRight" || e.key === "ArrowDown" || e.key === "PageDown" || e.key === " ") {
      e.preventDefault();
      nextStep();
    } else if (e.key === "ArrowLeft" || e.key === "ArrowUp" || e.key === "PageUp") {
      e.preventDefault();
      prevStep();
    } else if (e.key === "Home") {
      e.preventDefault();
      goToSlide(0, true, false);
    } else if (e.key === "End") {
      e.preventDefault();
      goToSlide(SLIDES.length - 1, true, false);
    } else if (e.key === "n" || e.key === "N" || e.key === "p" || e.key === "P") {
      togglePresenter();
    } else if (e.key === "s" || e.key === "S") {
      openSpeakerPopup();
    } else if (e.key === "g" || e.key === "G") {
      toggleOverview();
    } else if (e.key === "r" || e.key === "R") {
      toggleReveal();
    } else if (e.key === "t" || e.key === "T") {
      timerRunning = !timerRunning;
      updateTimerUI();
    } else if (e.key === "d" || e.key === "D") {
      toggleGlossary();
    } else if (e.key === "f" || e.key === "F") {
      els.btnFullscreen.click();
    } else if (e.key === "+" || e.key === "=") {
      els.btnFontInc.click();
    } else if (e.key === "-") {
      els.btnFontDec.click();
    } else if (e.key === "?") {
      els.helpBackdrop.classList.toggle("hidden");
    }
  });

  // Touch swipe navigation
  let touchStartX = null;
  els.stageViewport.addEventListener("touchstart", (e) => { touchStartX = e.changedTouches[0]?.clientX ?? null; }, { passive: true });
  els.stageViewport.addEventListener("touchend", (e) => {
    if (touchStartX === null) return;
    const dx = (e.changedTouches[0]?.clientX ?? touchStartX) - touchStartX;
    touchStartX = null;
    if (Math.abs(dx) > 55) { if (dx < 0) nextStep(); else prevStep(); }
  }, { passive: true });

  function syncFromHash() {
    const m = /^#slide-(\d+)$/.exec(location.hash);
    if (m) {
      const n = Number(m[1]) - 1;
      if (n >= 0 && n < SLIDES.length) goToSlide(n, true, false);
    }
  }
  window.addEventListener("hashchange", syncFromHash);
  window.addEventListener("resize", resizeStage);

  setInterval(() => {
    sessionSec += 1;
    if (timerRunning) remainingSec -= 1;
    updateTimerUI();
  }, 1000);

  applyFontScale();
  syncFromHash();
  renderCurrentSlide(false);
  resizeStage();
})();
"""


# ---------------------------------------------------------------------------
# 3. Build & Automated Validation (with Text Density & Fragment Gate)
# ---------------------------------------------------------------------------
def _plain_slide_text(slide_html: str) -> str:
    """Return visible plain text of slide HTML excluding SVG diagram labels."""
    no_svg = re.sub(r"<svg\b[^>]*>.*?</svg>", "", slide_html, flags=re.S | re.I)
    no_tags = re.sub(r"<[^>]+>", " ", no_svg)
    plain = html_lib.unescape(no_tags)
    return re.sub(r"\s+", " ", plain).strip()


def build_html() -> Path:
    glossary = parse_glossary()
    blanks_data = parse_handbook_blanks()
    traps = parse_traps()

    day1_slides = get_day1_slides(glossary["foundations"])
    day2_slides = get_day2_slides(traps)
    all_slides = day1_slides + day2_slides

    payload = {
        "slides": all_slides,
        "blanksByNum": blanks_data["byNum"],
        "totalBlanks": blanks_data["totalBlanks"],
        "glossary": glossary,
        "traps": traps,
    }
    json_str = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    out_html = (
        HTML_TEMPLATE.replace("__CSS__", CSS_CONTENT.strip())
        .replace("__SLIDES_JSON__", json_str)
        .replace("__JS__", JS_CONTENT.strip())
    )
    OUTPUT_HTML.write_text(out_html, encoding="utf-8")
    return OUTPUT_HTML


def run_checks() -> int:
    issues: list[str] = []

    if not OUTPUT_HTML.exists():
        print(f"❌ [FAIL] 找不到輸出檔：{OUTPUT_HTML}")
        return 1

    raw_html = OUTPUT_HTML.read_text(encoding="utf-8")

    # 1. Zero external CDN dependencies
    for m in re.finditer(r'<(?:script|link)\b[^>]*(?:src|href)="(https?://[^"]+)"', raw_html, flags=re.I):
        issues.append(f"違反零外部 CDN 原則：發現外部資源載入 {m.group(1)}")

    # 2. Required UI control IDs
    for ui_id in REQUIRED_UI_IDS:
        if f'id="{ui_id}"' not in raw_html:
            issues.append(f"缺少必要互動控制項 ID：{ui_id}")

    # 3. Extract JSON payload
    m_json = re.search(r'<script id="slides-data" type="application/json">(.*?)</script>', raw_html, flags=re.S)
    if not m_json:
        issues.append("HTML 中缺少 <script id='slides-data'>")
        slides: list[dict[str, Any]] = []
        payload: dict[str, Any] = {}
    else:
        payload = json.loads(m_json.group(1).replace("<\\/", "</"))
        slides = payload.get("slides", [])

    # 4. Slide count & day split
    if len(slides) != 55:
        issues.append(f"投影片總頁數預期 55，實際 {len(slides)}")
    day1_cnt = sum(1 for s in slides if s.get("day") == 1)
    day2_cnt = sum(1 for s in slides if s.get("day") == 2)
    if day1_cnt != 31 or day2_cnt != 24:
        issues.append(f"雙日頁數預期 Day1=31 / Day2=24，實際 Day1={day1_cnt} / Day2={day2_cnt}")

    # 5. Notes, duration, SVG count, blanks coverage, density & fragments
    svg_count = 0
    covered_blanks: set[str] = set()
    all_slide_chunks: list[str] = []
    char_counts: list[tuple[str, int]] = []
    frag_slides = 0

    for s in slides:
        sid = s.get("id", "?")
        if not isinstance(s.get("notes"), str) or not s["notes"].strip():
            issues.append(f"{sid} 缺少講師備忘稿（notes）")
        dur = s.get("durationMin")
        if not isinstance(dur, int) or dur <= 0:
            issues.append(f"{sid} durationMin 必須為正整數：{dur}")
        s_html = s.get("html", "")
        svg_count += len(re.findall(r'<svg\b[^>]*role="img"', s_html))
        for b in s.get("blanks", []):
            covered_blanks.add(str(b))
        all_slide_chunks.extend([s.get("title", ""), s.get("kicker", ""), s_html, s.get("revealHtml", ""), s.get("notes", "")])

        plain_len = len(_plain_slide_text(s_html))
        char_counts.append((sid, plain_len))
        if plain_len > 210:
            issues.append(f"{sid} 畫面文字過密（{plain_len} 字 > 上限 210 字）")
        if re.search(r'class="[^"]*\bfrag\b', s_html):
            frag_slides += 1

    avg_chars = sum(c for _, c in char_counts) / len(char_counts) if char_counts else 0.0
    max_sid, max_chars = max(char_counts, key=lambda x: x[1]) if char_counts else ("-", 0)
    if avg_chars > 115:
        issues.append(f"全冊平均單頁字數過高（{avg_chars:.1f} 字 > 115 字）")
    if frag_slides < 30:
        issues.append(f"使用漸進揭露（frag）頁數過少（{frag_slides} < 30 頁）")

    if svg_count != 4:
        issues.append(f"內嵌教學 SVG 圖解預期 4 張，實際 {svg_count} 張")

    expected_blanks = {str(i) for i in range(1, 63)}
    missing_blanks = sorted(expected_blanks - covered_blanks, key=int)
    if missing_blanks:
        issues.append(f"投影片 blanks 未覆蓋學員填空題號：{missing_blanks}")

    if payload.get("totalBlanks") != 67 or len(payload.get("blanksByNum", {})) != 62:
        issues.append(f"填空解答解析異常：byNum={len(payload.get('blanksByNum', {}))}, totalBlanks={payload.get('totalBlanks')}")

    # 6. Glossary & traps completeness
    g = payload.get("glossary", {})
    if len(g.get("foundations", [])) != 3 or len(g.get("terms", [])) != 80 or len(g.get("triggers", [])) != 14:
        issues.append(
            f"詞典筆數異常：foundations={len(g.get('foundations', []))}, "
            f"terms={len(g.get('terms', []))}, triggers={len(g.get('triggers', []))}"
        )
    if len(payload.get("traps", [])) != 6:
        issues.append(f"6 大排錯鐵律筆數預期 6，實際 {len(payload.get('traps', []))}")

    # 7. Required syllabus keywords
    decoded_text = html_lib.unescape("\n".join(all_slide_chunks))
    missing_kw = [kw for kw in REQUIRED_KEYWORDS if kw not in decoded_text]
    if missing_kw:
        issues.append(f"投影片遺漏必要考點關鍵字：{missing_kw}")

    # 8. JS syntax validation via node --check
    m_js = re.search(r'</script>\s*<script>\s*(.*?)\s*</script>\s*</body>', raw_html, flags=re.S)
    if not m_js:
        issues.append("無法抽離主 <script> 區塊進行語法檢核")
    else:
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=True) as tmp:
            tmp.write(m_js.group(1))
            tmp.flush()
            proc = subprocess.run(["node", "--check", tmp.name], capture_output=True, text=True, check=False)
            if proc.returncode != 0:
                issues.append(f"JS 語法錯誤：{proc.stderr.strip()}")

    # 9. Local relative href resolution across static HTML and slide HTML
    static_no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", raw_html, flags=re.S | re.I)
    href_sources = [static_no_script] + [s.get("html", "") + "\n" + s.get("revealHtml", "") for s in slides]
    checked_links = 0
    for block in href_sources:
        for m_href in re.finditer(r'href="([^"]+)"', block):
            href = m_href.group(1)
            if href.startswith(("http://", "https://", "#", "mailto:", "data:")):
                continue
            checked_links += 1
            resolved = (OUTPUT_HTML.parent / href).resolve()
            if not resolved.exists():
                issues.append(f"HTML 本地相對連結失效：{href}")

    if issues:
        print("❌ [FAIL] 講師授課 HTML 簡報驗證失敗：")
        for err in issues:
            print(f"  - {err}")
        return 1

    print(
        f"✅ [PASS] {OUTPUT_HTML.relative_to(ROOT)} 驗證全數通過｜"
        f"{len(slides)} 頁（Day 1={day1_cnt} / Day 2={day2_cnt}）・"
        f"均字數 {avg_chars:.1f}（最大 {max_sid}:{max_chars} 字）・Fragments {frag_slides} 頁・"
        f"備忘稿 {len(slides)}/{len(slides)}・4 張柔和 SVG・"
        f"填空 62/62 題（67 格）・詞典 3+80+14・考點 {len(REQUIRED_KEYWORDS)}/{len(REQUIRED_KEYWORDS)}・"
        f"本地連結 {checked_links} 條皆有效・JS 語法 0 誤。"
    )
    return 0


def main() -> int:
    if "--check" in sys.argv:
        return run_checks()
    out = build_html()
    print(f"已建置講師授課 HTML 簡報：{out.relative_to(ROOT)}（{out.stat().st_size:,} bytes）")
    return run_checks()


if __name__ == "__main__":
    raise SystemExit(main())

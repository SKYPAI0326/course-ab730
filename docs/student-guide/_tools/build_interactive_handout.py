#!/usr/bin/env python3
"""
Exam AB-730 電子書長文式互動學員講義建置與驗證腳本（單檔離線版）

特色：
1. 電子書 / 教科書連續長文閱讀體驗（左側固定章節目錄 + Scroll-Spy + 中央 740px 紙本閱讀區）。
2. 從 SSOT Markdown 動態解析：
   - 00_零基礎名詞白話詞典與雙語對照.md（地基 3 件事 + A-H 80 詞 + I 區 14 觸發字）
   - 01_學員隨堂填空手冊與考前1頁紙.md（67 格互動填空按章節嵌入 + 8 項自我檢核 + 23 條考前 1 頁紙）
   - M01–M04（僅抽取學員安全實作素材連結與操作檢核點，徹底排除講師口白與解答檔）
   - 07_AB730_高頻情境決策矩陣與易混淆概念對照.md（6 大考場鐵律）
3. 文中專有名詞點按即顯白話氣泡浮窗（Inline Term Popover），右上角可拉開完整名詞詞典抽屜與閃卡。
4. 支援 --check 驗證（詞條引用、4 張 SVG、無講師口白殘留、無禁用檔、67 格填空、JS 語法與本地連結）。

用法：
  python3 -B docs/student-guide/_tools/build_interactive_handout.py
  python3 -B docs/student-guide/_tools/build_interactive_handout.py --check
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
STUDENT_GUIDE_DIR = ROOT / "docs" / "student-guide"
OUTPUT_HTML = STUDENT_GUIDE_DIR / "AB730_互動式學員講義.html"

GLOSSARY_MD = STUDENT_GUIDE_DIR / "00_零基礎名詞白話詞典與雙語對照.md"
HANDBOOK_MD = STUDENT_GUIDE_DIR / "01_學員隨堂填空手冊與考前1頁紙.md"
MATRIX_MD = ROOT / "docs" / "knowledge-base" / "07_AB730_高頻情境決策矩陣與易混淆概念對照.md"
MODULE_FILES = [
    ("M01", ROOT / "docs" / "modules" / "M01_生成式AI基礎與資料保護.md"),
    ("M02", ROOT / "docs" / "modules" / "M02_提示詞工程與對話管理.md"),
    ("M03", ROOT / "docs" / "modules" / "M03_商務內容分析與會議協作.md"),
    ("M04", ROOT / "docs" / "modules" / "M04_預建代理與CopilotCowork.md"),
]

FORBIDDEN_STUDENT_STRINGS = (
    "00_README_素材清單與講師解答.md",
    "Lab3_標準ExcelTable解答版.xlsx",
    "Lab3_標準ExcelTable解答版",
    "講師講解金句",
    "六角雷達圖：",
    "帶學生把",
    "讓學生舉手表決",
    "IQ80",
    "IQ 80",
    "超白話零負擔",
    "零負擔版",
)

CIRCLED_1_TO_50 = (
    "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
    "㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿"
)
CIRCLED_MAP = {ch: str(i) for i, ch in enumerate(CIRCLED_1_TO_50, 1)}


# ---------------------------------------------------------------------------
# Generic Markdown Helpers
# ---------------------------------------------------------------------------
def split_md_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_separator_row(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in cells if c.strip() != "")


def parse_md_table(lines: list[str], start_idx: int) -> tuple[list[str], list[list[str]], int]:
    headers = split_md_row(lines[start_idx])
    idx = start_idx + 1
    if idx < len(lines) and "|" in lines[idx] and is_separator_row(split_md_row(lines[idx])):
        idx += 1
    rows: list[list[str]] = []
    while idx < len(lines):
        raw = lines[idx].strip()
        if not raw.startswith("|"):
            break
        cells = split_md_row(raw)
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows.append(cells[: len(headers)])
        idx += 1
    return headers, rows, idx


def strip_md_inline(text: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    s = s.replace("**", "").replace("*", "").replace("`", "")
    return s.strip()


def sanitize_student_text(text: str) -> str:
    s = text
    s = re.sub(
        r"｜講師解答：\[`?labs-assets/00_README_素材清單與講師解答\.md`?\]\([^)]+\)",
        "",
        s,
    )
    s = re.sub(
        r"\s*→\s*對答案：\[`?labs-assets/Lab3_標準ExcelTable解答版\.xlsx`?\]\([^)]+\)",
        "",
        s,
    )
    s = s.replace("依解答版「Track B 延伸提示詞」工作表", "依課堂延伸提示詞練習")
    for bad in FORBIDDEN_STUDENT_STRINGS:
        if bad in s:
            raise ValueError(f"偵測到未清理之學員禁用字串：{bad} in {s}")
    return s


# ---------------------------------------------------------------------------
# 1. Glossary Parser (00_零基礎名詞白話詞典與雙語對照.md)
# ---------------------------------------------------------------------------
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
            headers, rows, next_i = parse_md_table(lines, i)
            if current_zone == "FOUNDATION" and len(headers) == 3:
                for r in rows:
                    foundations.append({"enterprise": r[0], "campus": r[1], "summary": r[2]})
            elif current_zone in "ABCDEFGH" and len(headers) == 5:
                for r in rows:
                    terms.append(
                        {
                            "id": strip_md_inline(r[0]),
                            "en": r[1],
                            "zh": r[2],
                            "analogy": r[3],
                            "tip": r[4],
                            "zone": current_zone,
                            "zoneTitle": f"{current_zone} 區｜{current_zone_title}",
                        }
                    )
            elif current_zone == "I" and len(headers) == 3:
                for r in rows:
                    triggers.append({"en": r[0], "zh": r[1], "hint": r[2]})
            i = next_i
            continue
        i += 1

    return {
        "foundations": foundations,
        "zones": zones,
        "terms": terms,
        "triggers": triggers,
    }


# ---------------------------------------------------------------------------
# 2. Handbook & Cheat Sheet Parser (01_學員隨堂填空手冊與考前1頁紙.md)
# ---------------------------------------------------------------------------
def build_aliases(blank_id: str, answer: str) -> list[str]:
    clean = strip_md_inline(answer)
    aliases: list[str] = [clean]

    m_paren = re.match(r"^(.+?)（([^）]+)）$", clean)
    if m_paren:
        left, inner = m_paren.group(1).strip(), m_paren.group(2).strip()
        aliases.extend([left, inner])

    custom_aliases: dict[str, list[str]] = {
        "4": ["50-60", "50~60", "50–60"],
        "5": ["授權", "license", "授權（license）"],
        "6": ["25-30", "25~30", "25–30"],
        "8": ["引用", "Citations", "Citation", "引用來源"],
        "9": ["In-App", "In App", "App 內"],
        "10": ["EU", "歐盟", "EU Data Boundary"],
        "15": ["/", "ContextIQ", "斜線"],
        "21": ["loop", "Loop"],
        "22": ["敏感度", "Sensitivity"],
        "24": ["自動", "自動繼承"],
        "29": ["Notebook", "Notebooks", "Copilot Notebook"],
        "31": ["Web", "網頁", "網頁版"],
        "32": ["Agents", "Agent", "代理"],
        "34": ["Temporary", "暫時", "Temporary Chat"],
        "35": ["Embedded", "SharePoint Embedded"],
        "37": ["整本筆記本", "整本", "整個筆記本"],
        "38": ["訪客", "Guest", "訪客（Guest）", "外部訪客"],
        "42": ["OAuth 2.0", "OAuth2.0", "OAuth"],
        "43": ["AutoSave", "自動儲存"],
        "44": ["Table", "Excel Table", "Table（Ctrl+T）", "表格"],
        "44a": ["T", "t"],
        "45": ["讀者感受", "讀者"],
        "46": ["Legacy", "舊版"],
        "49": ["Recap", "Intelligent Recap"],
        "50": ["Page", "Pages"],
        "52": ["既有", "已寫好的", "既有草稿"],
        "59": ["SKILL.md", "SKILL"],
        "60d": ["不", "不支援", "無法"],
        "62": ["完整計畫", "Plan"],
    }
    aliases.extend(custom_aliases.get(blank_id, []))

    seen: set[str] = set()
    unique: list[str] = []
    for a in aliases:
        k = a.strip()
        if k and k not in seen:
            seen.add(k)
            unique.append(k)
    return unique


def parse_answers_appendix(text: str) -> dict[str, str]:
    answers: dict[str, str] = {}
    m = re.search(r"##\s*附錄：填空解答\s*\n+(.+)", text)
    if not m:
        raise ValueError("找不到「## 附錄：填空解答」段落")
    ans_line = m.group(1).strip()

    circled_group = "".join(re.escape(c) for c in CIRCLED_1_TO_50)
    marker_re = re.compile(rf"([{circled_group}]|\((?:5[1-9]|6[0-2])\))")
    parts = marker_re.split(ans_line)
    for idx in range(1, len(parts), 2):
        marker = parts[idx]
        val = parts[idx + 1].strip() if idx + 1 < len(parts) else ""
        num_id = CIRCLED_MAP[marker] if marker in CIRCLED_MAP else marker.strip("()")
        answers[num_id] = val

    if len(answers) != 62:
        raise ValueError(f"填空解答預期 62 題，實際解析 {len(answers)} 題")

    raw_60 = answers["60"]
    sub_60 = [p.strip() for p in raw_60.split("；")]
    if len(sub_60) != 5:
        raise ValueError(f"第 60 題解答格式異常：{raw_60}")
    answers["60"] = sub_60[0]
    answers["60a"] = re.sub(r"\s*MB$", "", sub_60[1], flags=re.I).strip()
    answers["60b"] = sub_60[2]
    answers["60c"] = re.sub(r"\s*MB$", "", sub_60[3], flags=re.I).strip()
    answers["60d"] = sub_60[4]
    answers["44a"] = "T"

    return answers


def tokenize_blank_line(q_text: str, answers: dict[str, str]) -> list[dict[str, Any]]:
    s = q_text
    circled_group = "".join(re.escape(c) for c in CIRCLED_1_TO_50)
    s = s.replace("`Ctrl+___`", "`Ctrl+`[[BLANK:44a]]")
    s = s.replace(
        "`/Documents/Cowork/skills/<name>/______（59）`",
        "`/Documents/Cowork/skills/<name>/`[[BLANK:59]]",
    )
    s = re.sub(
        rf"_{{2,}}（([{circled_group}])）",
        lambda m: f"[[BLANK:{CIRCLED_MAP[m.group(1)]}]]",
        s,
    )
    s = re.sub(r"_{2,}（(\d{2})）", lambda m: f"[[BLANK:{m.group(1)}]]", s)

    if "[[BLANK:60]]" in s:
        s = s.replace("SKILL.md ≤ ___ MB", "SKILL.md ≤ [[BLANK:60a]] MB")
        s = s.replace("最多 ___ 附件", "最多 [[BLANK:60b]] 附件")
        s = s.replace("總 ≤ ___ MB", "總 ≤ [[BLANK:60c]] MB")
        s = s.replace("Mobile ______ 支援", "Mobile [[BLANK:60d]] 支援")

    if "___" in s:
        raise ValueError(f"題目仍殘留未轉換底線：{s}")

    token_re = re.compile(r"\[\[BLANK:([0-9a-z]+)\]\]")
    parts = token_re.split(s)
    segments: list[dict[str, Any]] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 0:
            if part:
                segments.append({"type": "text", "text": part})
        else:
            bid = part
            ans = answers[bid]
            clean_ans = strip_md_inline(ans)
            first_char = clean_ans[0] if clean_ans else ""
            hint = f"第 1 字「{first_char}」・約 {len(clean_ans)} 字"
            segments.append(
                {
                    "type": "blank",
                    "id": bid,
                    "answer": clean_ans,
                    "aliases": build_aliases(bid, ans),
                    "hint": hint,
                }
            )
    return segments


def map_question_to_chapter(q_num: int) -> str:
    if 1 <= q_num <= 5:
        return "unit0"
    if 6 <= q_num <= 16:
        return "ch1"
    if 17 <= q_num <= 26:
        return "ch2"
    if 27 <= q_num <= 32:
        return "ch3"
    return "ch4"


def parse_handbook() -> dict[str, Any]:
    text = HANDBOOK_MD.read_text(encoding="utf-8")
    answers = parse_answers_appendix(text)
    lines = text.splitlines()

    chapter_blanks: dict[str, list[dict[str, Any]]] = {
        "unit0": [],
        "ch1": [],
        "ch2": [],
        "ch3": [],
        "ch4": [],
    }
    self_checks: list[str] = []
    cheat_sheet: list[dict[str, str]] = []

    in_self_check = False
    in_cheat_sheet = False

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("## ✅ 自我檢核"):
            in_self_check = True
            i += 1
            continue
        if line.startswith("# 🎯 考前 1 頁紙"):
            in_self_check = False
            in_cheat_sheet = True
            i += 1
            continue
        if line.startswith("## 附錄：填空解答"):
            break

        if in_self_check:
            m_chk = re.match(r"^-\s*\[\s*\]\s*(.+)$", line)
            if m_chk:
                self_checks.append(m_chk.group(1).strip())
            i += 1
            continue

        if in_cheat_sheet:
            if line.startswith("|") and i + 1 < len(lines) and "---" in lines[i + 1]:
                _, rows, next_i = parse_md_table(lines, i)
                for r in rows:
                    cheat_sheet.append({"topic": r[0], "mantra": r[1]})
                i = next_i
                continue
            i += 1
            continue

        m_q = re.match(r"^(\d+)\.\s+(.+)$", line)
        if m_q:
            q_num = int(m_q.group(1))
            q_body = m_q.group(2).strip()
            ch_id = map_question_to_chapter(q_num)
            chapter_blanks[ch_id].append({"num": q_num, "segments": tokenize_blank_line(q_body, answers)})

        i += 1

    total_blanks = sum(
        1
        for qlist in chapter_blanks.values()
        for item in qlist
        for seg in item["segments"]
        if seg["type"] == "blank"
    )

    return {
        "byChapter": chapter_blanks,
        "selfChecks": self_checks,
        "cheatSheet": cheat_sheet,
        "totalBlanks": total_blanks,
    }


# ---------------------------------------------------------------------------
# 3. Module Labs & Checkpoints Extractor (M01–M04, Student-Safe Only)
# ---------------------------------------------------------------------------
def parse_module_labs() -> dict[str, Any]:
    result: dict[str, Any] = {}
    for mod_id, path in MODULE_FILES:
        lines = path.read_text(encoding="utf-8").splitlines()
        labs: list[dict[str, Any]] = []
        checkpoints: list[str] = []
        section = ""
        current_lab: dict[str, Any] | None = None
        current_track: str | None = None

        for raw in lines:
            line = raw.strip()
            if line.startswith("## 三、"):
                section = "labs"
                continue
            if line.startswith("## 四、"):
                section = "checkpoints"
                current_lab = None
                continue
            if line.startswith("## "):
                section = "other"
                continue

            if section == "labs":
                if line.startswith("### "):
                    current_lab = {
                        "title": line.lstrip("# ").strip(),
                        "assets": [],
                        "trackA": [],
                        "trackB": [],
                        "checklist": [],
                    }
                    labs.append(current_lab)
                    current_track = None
                    continue
                if current_lab is not None:
                    if line.startswith("- **📁 實作素材**："):
                        clean_line = sanitize_student_text(line)
                        for m_lnk in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", clean_line):
                            label, href = m_lnk.group(1), m_lnk.group(2)
                            if any(bad in href for bad in FORBIDDEN_STUDENT_STRINGS):
                                continue
                            current_lab["assets"].append({"label": strip_md_inline(label), "href": href})
                        continue
                    if line.startswith("- **Track A"):
                        current_track = "A"
                        current_lab["trackAHeading"] = line[2:].strip()
                        continue
                    if line.startswith("- **Track B"):
                        current_track = "B"
                        current_lab["trackBHeading"] = line[2:].strip()
                        if "：" in line and not line.endswith("："):
                            after = line.split("：", 1)[1].strip()
                            if after:
                                current_lab["trackB"].append(sanitize_student_text(after))
                        continue
                    if line.startswith("- **✅ 操作檢核點**"):
                        current_track = "checklist"
                        continue
                    if line.startswith("- **參考解答**"):
                        current_track = "skip"
                        continue
                    if current_track == "skip":
                        if line == "---":
                            current_track = None
                        continue
                    if current_track == "checklist":
                        m_chk = re.match(r"^-\s*\[\s*\]\s*(.+)$", line)
                        if m_chk:
                            current_lab["checklist"].append(sanitize_student_text(m_chk.group(1).strip()))
                        continue
                    if current_track in ("A", "B"):
                        m_step = re.match(r"^(?:\d+\.|-)\s+(.+)$", line)
                        if m_step:
                            lst = current_lab["trackA"] if current_track == "A" else current_lab["trackB"]
                            lst.append(sanitize_student_text(m_step.group(1).strip()))
                        continue

            if section == "checkpoints":
                m_chk = re.match(r"^-\s*\[\s*\]\s*(.+)$", line)
                if m_chk:
                    checkpoints.append(sanitize_student_text(m_chk.group(1).strip()))

        result[mod_id] = {"labs": labs, "checkpoints": checkpoints}
    return result


# ---------------------------------------------------------------------------
# 4. Exam Trap Checklist Parser (07_...md Section 3)
# ---------------------------------------------------------------------------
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
# 5. Interactive Quizzes & 10-sec Scenarios
# ---------------------------------------------------------------------------
def build_extras() -> dict[str, Any]:
    return {
        "labGames": {
            "M01": {
                "options": ["Copilot Chat", "Copilot in M365 Apps", "Copilot Cowork", "Agents"],
                "items": [
                    {
                        "id": "1a-1",
                        "prompt": "1. 剛開完會拿到兩份各 30 頁的廠商合約，想在 1 分鐘內快速比較付款條件差異。",
                        "answer": "Copilot Chat",
                        "explain": "跨文件快速比較問答，屬於對話式思考中樞（Think with Chat）。",
                    },
                    {
                        "id": "1a-2",
                        "prompt": "2. 已經在 PowerPoint 打開提案簡報，想在現有第 5 頁後面直接依據一份 Word 企劃新增三張投影片。",
                        "answer": "Copilot in M365 Apps",
                        "explain": "鎖定當前已開啟之 PPT 畫布進行內容生成（Create in Apps）。",
                    },
                    {
                        "id": "1a-3",
                        "prompt": "3. 業務主管需要每週五自動彙整本週 CRM 與郵件客訴、生成週報存到 OneDrive、並寄信通知區域經理（寄前需審核）。",
                        "answer": "Copilot Cowork",
                        "explain": "跨 App 多步驟委派執行，並於寄信前觸發強制審查閘門（Delegate to Cowork）。",
                    },
                    {
                        "id": "1a-4",
                        "prompt": "4. 人資部門希望做一個只能依據《2026 員工手冊》與 5 份請假規範回答的問答小幫手，發布給全公司 500 名員工使用。",
                        "answer": "Agents",
                        "explain": "嚴格限定知識庫（≤ 20 來源）並標準化規模分發（Scale with Agents）。",
                    },
                ],
            },
            "M02": {
                "items": [
                    {
                        "id": "2b-1",
                        "prompt": "1. 在 Settings > Personalization 設定好「一律用繁體中文條列回答」的自訂指令後，開啟 Researcher 或 Analyst 代理也會自動套用該規則。",
                        "answer": "X",
                        "explain": "錯誤（X）：Memory 與 Custom Instructions 目前皆「不適用於 Agents」。",
                    },
                    {
                        "id": "2b-2",
                        "prompt": "2. 在行動版（Mobile）Copilot App 中可以隨時建立並管理每週一早上的 Scheduled Prompts。",
                        "answer": "X",
                        "explain": "錯誤（X）：Scheduled Prompts 僅限 Web 與 Desktop 版，不含 Mobile。",
                    },
                    {
                        "id": "2b-3",
                        "prompt": "3. 將 Copilot Notebook 分享給同部門同事後，對方除了看到參考文件，也能看到我先前在該筆記本中的提問歷史紀錄。",
                        "answer": "X",
                        "explain": "錯誤（X）：Notebook 內每位成員的 Copilot 對話紀錄彼此私密隔離。",
                    },
                    {
                        "id": "2b-4",
                        "prompt": "4. 若專案筆記本需要引入某份 OneNote 頁面，只分享該單一 OneNote 頁面給同事即可讓對方讀取。",
                        "answer": "X",
                        "explain": "錯誤（X）：必須分享「整個 OneNote 筆記本」，僅分享單一頁面無效。",
                    },
                ],
            },
            "M03": {
                "items": [
                    {
                        "id": "3a-1",
                        "prompt": "情境一：法務要求 ServiceNow 即時客服工單不可複製到 Microsoft Graph 建立索引，但主管要在 Copilot 查詢最新進度。應選 Synced 還是 Federated？驗證機制為何？",
                        "answer": "Federated Connector（聯邦連接器），透過 MCP API ＋ OAuth 2.0 即時查詢，資料不落地索引。",
                    },
                    {
                        "id": "3a-2",
                        "prompt": "情境二：公司地端機房有一套舊版檔案伺服器存著 10 年 SOP，需要讓 Copilot 支援語意搜尋。應選哪種連接器？還需額外安裝哪個元件？",
                        "answer": "Synced Connector（同步連接器），且需於地端部署 Microsoft Graph Connector Agent。",
                    },
                    {
                        "id": "3a-3",
                        "prompt": "情境三：財務實習生把存於 SharePoint 的 Q4_Sales.xlsx 簽出（Checked-out）編輯，資料已轉成 Ctrl+T 表格且有付費授權，為何 Copilot 還是無法點選？",
                        "answer": "檔案處於 SharePoint 簽出（Checked-out）狀態會導致 AutoSave 關閉，違反 Excel 三大硬性前提之二。",
                    },
                    {
                        "id": "3a-4",
                        "prompt": "情境四：總經理在週會第 35 分鐘才剛上線，想低調知道目前決議，同時希望會後能直接跳轉到「有人提到總經理名字」的會議片段。分別用哪兩個工具？",
                        "answer": "會中低調補進度：Teams 側邊欄 Copilot（Real-time catchup，僅自己可見）；會後跳轉點名片段：智慧摘要（Intelligent Recap）的個人化 @提及 標記。",
                    },
                ],
            },
            "M04": {
                "agentOptions": ["Analyst", "Researcher", "Writing Coach", "Prompt Coach", "Idea Coach"],
                "agentItems": [
                    {
                        "id": "4a-1",
                        "prompt": "(a) 將 3 份乾淨的區域銷售 CSV 進行異常值統計並跑 Python 畫出趨勢圖",
                        "answer": "Analyst",
                        "explain": "Analyst 專責跑 Python 深度數據分析與圖表（需乾淨表格）。",
                    },
                    {
                        "id": "4a-2",
                        "prompt": "(b) 新手不會寫結構化指令，想把 15 字想法改寫成標準提示詞範本給團隊複用",
                        "answer": "Prompt Coach",
                        "explain": "Prompt Coach 只負責改寫並優化提示詞，不直接執行任務。",
                    },
                    {
                        "id": "4a-3",
                        "prompt": "(c) 整合公司內部過往簡報與公開新聞，產出 10 頁附引用來源的競品分析報告",
                        "answer": "Researcher",
                        "explain": "Researcher 結合 Work IQ 與公開網頁進行多步驟深度調研並附引用。",
                    },
                    {
                        "id": "4a-4",
                        "prompt": "(d) 已經寫好給董事長的道歉信草稿，想確認語氣是否太強硬、段落是否流暢",
                        "answer": "Writing Coach",
                        "explain": "Writing Coach 針對「既有草稿」優化語氣、結構與流暢度。",
                    },
                    {
                        "id": "4a-5",
                        "prompt": "(e) 準備向創投提案，想先請 AI 扮演反對派挑毛病並做 SWOT 壓力測試",
                        "answer": "Idea Coach",
                        "explain": "Idea Coach 扮演魔鬼代言人（Devil's advocate）進行壓力測試。",
                    },
                ],
                "safetyItems": [
                    {
                        "id": "4a-s1",
                        "prompt": "緊急處置 1：發現 Cowork 抓錯季報年份、正在草擬錯誤的財務分析，想立刻中止該步驟避免浪費 Copilot Credits，應按什麼？",
                        "options": ["軟暫停（Pause - soft）", "硬暫停（Pause - hard）"],
                        "answer": "硬暫停（Pause - hard）",
                        "explain": "硬暫停會立即中斷正在執行到一半的步驟，適合錯誤時緊急止血。",
                    },
                    {
                        "id": "4a-s2",
                        "prompt": "緊急處置 2：Cowork 執行跨站採購比價的瀏覽器任務時，網站跳出 CAPTCHA 驗證與 MFA 驗證，系統會如何處理？",
                        "options": ["觸發瀏覽器接手（Browser Hand-off）交還人類", "自動嘗試辨識圖形並繞過驗證"],
                        "answer": "觸發瀏覽器接手（Browser Hand-off）交還人類",
                        "explain": "遇 MFA、CAPTCHA 或付款確認時，Cowork 絕不嘗試破解，必交還使用者手動完成。",
                    },
                ],
            },
        },
        "wizardScenarios": [
            {
                "id": "w1",
                "label": "Excel 按鈕反灰",
                "trigger": "grayed out / unavailable / Excel 無法點選 Copilot",
                "solution": "依序檢查三大硬性前提：① 檔案存於 OneDrive／SharePoint（非本機）→ ② AutoSave = ON（未處於 SharePoint 簽出 Checked-out）→ ③ 格式化為 Excel Table（Ctrl+T，單一標題列、無空白標題、無合併、無小計）。",
                "avoid": "排除「直接叫 Analyst 讀本機未格式化檔案」或「忽略 Checked-out 狀態」。",
            },
            {
                "id": "w2",
                "label": "即時查 CRM／禁止索引",
                "trigger": "real-time / without indexing / CRM 商機 / IT 工單",
                "solution": "選用 Federated Connector（聯邦連接器），透過 MCP API ＋ OAuth 2.0 即時查詢外部系統，不寫入 Microsoft Graph 索引。",
                "avoid": "排除 Synced Connector（會定期爬取並寫入 Graph 建立語意索引）。",
            },
            {
                "id": "w3",
                "label": "地端檔案＋語意搜尋",
                "trigger": "on-premises / semantic search / SOP 知識庫",
                "solution": "選用 Synced Connector（同步連接器），並於地端部署 Microsoft Graph Connector Agent，定期爬取內容與 ACL 寫入 Graph 建語意索引。",
                "avoid": "排除 Federated Connector（不支援語意索引，且地端檔案須配 Connector Agent）。",
            },
            {
                "id": "w4",
                "label": "開會遲到私下追進度",
                "trigger": "privately / only you can see / 遲到補進度",
                "solution": "使用 Teams 側邊欄 Copilot（Real-time catchup）：會中即時補進度，對話僅提問者本人可見，不打擾全場。",
                "avoid": "絕對排除 @Facilitator（全體公開可見）與 Intelligent Recap（會後才能看）。",
            },
            {
                "id": "w5",
                "label": "外部訪客（Guest）協作",
                "trigger": "external partner / guest / 跨租戶協作",
                "solution": "使用 Copilot Pages（基於 Microsoft Loop 元件，單一 Page 可透過跨租戶訪客權限分享共編）。",
                "avoid": "排除 Copilot Notebooks（嚴格僅限組織內部成員，不支援外部 Guest）與 Scheduled Prompts。",
            },
            {
                "id": "w6",
                "label": "改既有草稿 vs. 改提示詞",
                "trigger": "existing draft vs. rewrite my prompt",
                "solution": "潤飾「既有草稿」選 Writing Coach；把模糊想法改寫成結構化提示詞範本（且不執行任務）選 Prompt Coach。",
                "avoid": "Prompt Coach 絕不會直接執行任務；Writing Coach 不從零查詢內部 CRM 寫報告。",
            },
            {
                "id": "w7",
                "label": "免費版 Entra ID 有無 EDP",
                "trigger": "Entra ID / Basic / 免費版 / 機密外洩疑慮",
                "solution": "免費版 Entra ID Copilot Chat 同樣享有 EDP（企業資料保護），提示詞與回應絕不訓練模型；缺的是跨組織自動 Work IQ 檢索，且受 Fair use limits 限制。",
                "avoid": "排除「免費版就會拿公司資料訓練 AI」或「免費版能自動搜全公司 SharePoint」。",
            },
            {
                "id": "w8",
                "label": "Cowork 遇 MFA / 寄信",
                "trigger": "irreversible / send on behalf / MFA / CAPTCHA / 付款",
                "solution": "寄信・排程・Teams 發文前觸發強制審查閘門（Approval Gate）等待人工核准；遇 MFA、CAPTCHA 或付款時觸發瀏覽器接手（Browser Hand-off）交還人類。",
                "avoid": "永遠刪除「完全交給 AI 自動寄出」或「AI 自動破解驗證碼」的選項。",
            },
            {
                "id": "w9",
                "label": "限定 20 份文件團隊問答",
                "trigger": "restrict answers to specific documents / 規模化分發",
                "solution": "打造 Custom Agent（Agent Builder / Copilot Studio），限定知識庫（最多 20 個來源）並固化 SOP 分發給全團隊；個人／內部小組研究則可用 Copilot Notebook。",
                "avoid": "排除 Memory / Custom Instructions（兩者都不適用於 Agents）。",
            },
            {
                "id": "w10",
                "label": "敏感情境不想進 Memory",
                "trigger": "sensitive draft / 不寫入 Memory / 合規稽核",
                "solution": "開啟 Temporary Chat（暫時對話）：對話不寫入 Memory 也不用於個人化推斷，但 IT 管理員在法定保留期間仍可依合規存取。",
                "avoid": "排除「在對話中打字請 AI 不要記住」或以為 Temporary Chat 連 IT 合規稽核都看不到。",
            },
        ],
    }


# ---------------------------------------------------------------------------
# 6. Editorial Textbook Prose & Embedded Diagrams
# ---------------------------------------------------------------------------
def build_book_html(glossary: dict[str, Any], module_labs: dict[str, Any], traps: list[dict[str, str]]) -> str:
    # Build foundation 3-row table
    found_rows = "\n".join(
        f"<tr><td><strong>{r['enterprise'].replace('**', '')}</strong></td>"
        f"<td>{r['campus'].replace('**', '')}</td>"
        f"<td>{r['summary']}</td></tr>"
        for r in glossary["foundations"]
    )
    # Clean markdown bold inside summary/campus for clean HTML
    def md_to_html_simple(s: str) -> str:
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', s)
        return s

    found_rows_html = "\n".join(
        f"<tr><td>{md_to_html_simple(r['enterprise'])}</td>"
        f"<td>{md_to_html_simple(r['campus'])}</td>"
        f"<td>{md_to_html_simple(r['summary'])}</td></tr>"
        for r in glossary["foundations"]
    )

    traps_html = "\n".join(
        f"<li><strong>{md_to_html_simple(tr['title'])}</strong><br><span class='trap-detail'>{md_to_html_simple(tr['detail'])}</span></li>"
        for tr in traps
    )

    def render_lab_guide_block(mod_id: str, lab_idx: int, label_prefix: str) -> str:
        lab = module_labs[mod_id]["labs"][lab_idx]
        assets_html = ""
        if lab.get("assets"):
            links = " ".join(
                f'<a class="inline-asset-link" href="{a["href"]}" target="_blank" rel="noopener noreferrer">📄 {a["label"]}</a>'
                for a in lab["assets"]
            )
            assets_html = f'<p class="asset-row">實作素材：{links}</p>'
        steps_a = "".join(f"<li>{md_to_html_simple(st)}</li>" for st in lab.get("trackA", []))
        steps_b = "".join(f"<li>{md_to_html_simple(st)}</li>" for st in lab.get("trackB", []))
        checks = "".join(
            f'<label class="inline-chk"><input type="checkbox" data-labchk="{mod_id}-{lab_idx}-{idx}"><span>{md_to_html_simple(c)}</span></label>'
            for idx, c in enumerate(lab.get("checklist", []))
        )
        return f"""
        <div class="practice-block">
          <div class="practice-head">
            <span class="practice-tag">{label_prefix}</span>
            <h4>{md_to_html_simple(lab["title"])}</h4>
          </div>
          {assets_html}
          <div class="track-tabs" data-trackgroup="{mod_id}-{lab_idx}">
            <div class="track-tab-btns">
              <button type="button" class="track-tab-btn active" data-show="A">Track A｜無付費授權（免費 Entra ID）</button>
              <button type="button" class="track-tab-btn" data-show="B">Track B｜有付費 M365 Copilot 授權</button>
            </div>
            <div class="track-pane active" data-pane="A"><ol>{steps_a}</ol></div>
            <div class="track-pane" data-pane="B"><ol>{steps_b}</ol></div>
          </div>
          <div class="chk-list">{checks}</div>
        </div>
        """

    def render_mod_checkpoints(mod_id: str, title: str) -> str:
        cps = module_labs[mod_id]["checkpoints"]
        items = "".join(
            f'<label class="inline-chk"><input type="checkbox" data-modchk="{mod_id}-{idx}"><span>{md_to_html_simple(c)}</span></label>'
            for idx, c in enumerate(cps)
        )
        return f"""
        <div class="checkpoint-strip">
          <div class="checkpoint-title">🏁 {title}｜考前秒殺自我檢核</div>
          {items}
        </div>
        """

    return f"""
    <!-- 序章 -->
    <article id="sec-unit0" class="chapter">
      <div class="chapter-kicker">序章｜Orientation</div>
      <h1>閱讀前先懂的 4 件事與考場規則</h1>
      <p class="lead">
        這份講義專為<strong>沒有企業 IT 背景的大專生</strong>編寫。你不需要先用過公司的行政系統，只要順著章節讀下去——遇到藍色虛線標記的英文專有名詞，<strong>點一下就會就地浮出校園白話比喻</strong>；每章最後附上隨堂填空與實作練習，讀完就能直接上陣模考。
      </p>

      <h2 id="sec-unit0-rules">一、AB-730 考試規格與兩條必背原則</h2>
      <p>
        <strong>Exam AB-730（Microsoft Certified: AI Business Professional）</strong>測驗的是你「在商業情境裡能不能選對 Microsoft Copilot 工具、守住資安與權限紅線」，而不是考你寫程式。整場考試共 <strong>45 分鐘</strong>、約 45–60 題、及格分數為 <strong>700 / 1000</strong>。換算下來，平均每題只有 <strong>50–60 秒</strong>可以作答，因此答題節奏非常明確：<em>先看最後一句問什麼，再回題幹抓觸發字</em>。
      </p>
      <div class="callout callout-info">
        <strong>考場兩條必背鐵律（對齊 2026 年最新考綱）：</strong>
        <ol>
          <li><strong>2026/11/16 更名過渡規則</strong>：微軟已將產品更名為 <strong>Microsoft Copilot</strong>。當考題寫出「Microsoft 365 Copilot」時，<strong>除非題幹明確在談購買或指派授權（<button type="button" class="term-tip" data-term="A4">License</button>），否則一律解讀為產品本身 Microsoft Copilot</strong>。</li>
          <li><strong>不需付費授權也可應考</strong>：正式考試測驗的是觀念判斷與操作邏輯，實作則採「Track A（免費學校／公司 <button type="button" class="term-tip" data-term="A1">Entra ID</button> 帳號）」與「Track B（付費授權）」雙軌並行。</li>
        </ol>
      </div>

      <h2 id="sec-unit0-campus">二、用「大學校園」秒懂企業 IT 世界</h2>
      <p>考題裡常出現「組織、租戶、管理員、授權」等陌生字眼。其實把它們對應到你每天生活的大學，立刻就懂了：</p>
      <table class="book-table">
        <thead><tr><th>企業世界</th><th>學校世界的對應</th><th>一句話白話</th></tr></thead>
        <tbody>{found_rows_html}</tbody>
      </table>

      <div class="blanks-box" data-blank-chapter="unit0"></div>
    </article>

    <hr class="chapter-divider" />

    <!-- 第 1 章 -->
    <article id="sec-ch1" class="chapter">
      <div class="chapter-kicker">第 1 章｜Domain 1（官方佔比 25–30%，全卷最高！）</div>
      <h1>生成式 AI 基礎與企業資料保護</h1>

      <div class="story-box">
        <div class="story-label">📖 開場小故事：實習生小明的兩個擔心</div>
        <p>
          大四實習生小明剛進公司，公司只有配發免費的 <button type="button" class="term-tip" data-term="A1">Entra ID</button> Copilot Chat，還沒幫實習生買付費授權。小明很焦慮：「我用免費版 Copilot Chat 問專案問題，會不會害公司機密被微軟拿去訓練 AI？」同一天，人資主管把一份「高度機密」的部門薪資表放在人資專屬 <button type="button" class="term-tip" data-term="E2">SharePoint</button> 資料夾裡，小明好奇跑去問 Copilot：「請問我們部門的薪資範圍是多少？」——<strong>這兩件事分別會發生什麼結果？</strong>
        </p>
        <details class="story-reveal">
          <summary>想一想，點這裡看答案</summary>
          <p>
            ① <strong>機密不會被拿去訓練 AI</strong>：只要是用工作或學校的 Entra ID 帳號登入，就算是免費版 Copilot Chat 也享有 <strong><button type="button" class="term-tip" data-term="C1">EDP</button>（企業資料保護）</strong>。<br>
            ② <strong>Copilot 不會透露薪資</strong>：小明本來就沒有權限打開人資資料夾，透過 <button type="button" class="term-tip" data-term="B2">Microsoft Graph</button> 的權限繼承把關，Copilot 絕不會越權揭露任何他無權查看的資料。
          </p>
        </details>
      </div>

      <h2 id="sec-ch1-grounding">1.1 Copilot 為什麼不會胡說八道？雙重接地與三大上下文</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>一般 AI 像沒看過課本卻硬背猜題的同學；Copilot 則是先幫你去圖書館查證、檢查你有沒有借閱證，再把答案加上頁碼交給你。</div>
      <p>
        這個先查資料、再回答的機制，叫做<strong>雙重接地（Two-step <button type="button" class="term-tip" data-term="B3">Grounding</button>）</strong>。其中大語言模型（<button type="button" class="term-tip" data-term="B1">LLM</button>）只負責組織文字，真正管資料位置和門禁權限的，是 <strong><button type="button" class="term-tip" data-term="B2">Microsoft Graph</button></strong>。
      </p>
      <p>
        當你送出問題時，請求會先經過 Graph 檢查權限、撈出你能看的文件交給 LLM；回答寫好後，Graph 還會再做一次合規把關，最後附上可點擊查證的引用來源（<button type="button" class="term-tip" data-term="B7">Citations</button>）。
      </p>

      <figure class="diagram-fig">
        <svg viewBox="0 0 760 132" width="100%" role="img" aria-label="雙重接地架構資料流程圖">
          <defs>
            <marker id="arr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#8c96a0"/>
            </marker>
          </defs>
          <rect x="6" y="24" width="112" height="76" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
          <text x="62" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#2d3b48">1. Prompt</text>
          <text x="62" y="75" text-anchor="middle" font-size="11.5" fill="#556372">使用者提問</text>

          <line x1="120" y1="62" x2="146" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr1)"/>

          <rect x="150" y="16" width="152" height="92" rx="10" fill="#eef3f6" stroke="#b6c3cf" stroke-width="1.5"/>
          <text x="226" y="45" text-anchor="middle" font-size="12.5" font-weight="800" fill="#2d3b48">2. Graph 預處理</text>
          <text x="226" y="65" text-anchor="middle" font-size="11" fill="#556372">提取有權限之 Work IQ</text>
          <text x="226" y="83" text-anchor="middle" font-size="11" fill="#556372">第一步接地（守門）</text>

          <line x1="304" y1="62" x2="330" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr1)"/>

          <rect x="334" y="24" width="116" height="76" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
          <text x="392" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">3. LLM 推理</text>
          <text x="392" y="75" text-anchor="middle" font-size="11.5" fill="#556372">大腦組織答案</text>

          <line x1="452" y1="62" x2="478" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr1)"/>

          <rect x="482" y="16" width="144" height="92" rx="10" fill="#f3f6f4" stroke="#9fb6ac" stroke-width="1.5"/>
          <text x="554" y="45" text-anchor="middle" font-size="12.5" font-weight="800" fill="#2d3b48">4. Graph 後處理</text>
          <text x="554" y="65" text-anchor="middle" font-size="11" fill="#556372">合規 / DLP 再把關</text>
          <text x="554" y="83" text-anchor="middle" font-size="11" fill="#556372">第二步接地</text>

          <line x1="628" y1="62" x2="652" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr1)"/>

          <rect x="656" y="24" width="98" height="76" rx="10" fill="#f3f6f4" stroke="#9fb6ac" stroke-width="1.4"/>
          <text x="705" y="54" text-anchor="middle" font-size="12.5" font-weight="800" fill="#2d3b48">5. 回應</text>
          <text x="705" y="75" text-anchor="middle" font-size="11" fill="#556372">＋Citations</text>
        </svg>
        <figcaption>圖 1｜Copilot 雙重接地架構：進去前先過權限，出來前再驗合規。</figcaption>
      </figure>

      <p>在接地的過程中，Copilot 會從<strong>三大上下文來源（Context）</strong>找資料：</p>
      <ul>
        <li><strong><button type="button" class="term-tip" data-term="B4">Work IQ</button>（組織工作智慧層）</strong>：串聯 <strong>Microsoft 365</strong>（Email、行事曆、Teams、雲端檔案）、<strong>Dynamics 365</strong>、<strong>Power Platform（Dataverse）</strong>與外部連接器，掌握你正在做的專案脈絡。</li>
        <li><strong><button type="button" class="term-tip" data-term="B5">Web Data / Bing</button>（公開網頁資料）</strong>：查最新公開資訊。必考細節：送往 Bing 的查詢<strong>不適用歐盟資料邊界（EU Data Boundary）</strong>，但仍受條款保護、<strong>不會訓練基礎模型</strong>。</li>
        <li><strong><button type="button" class="term-tip" data-term="B6">In-App Context</button>（當前 App 內容）</strong>：在 Word、Excel 或 Outlook 開啟側邊欄時，優先鎖定你眼前正開著的那份檔案或信件。</li>
      </ul>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Graph 是門禁守門員，LLM 只是大腦；Bing 查網頁不受歐盟邊界保護，但照樣不訓練模型。</div>

      <h2 id="sec-ch1-experiences">1.2 四大工作介面怎麼選？邊界與免費／付費差異</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>就像做報告一樣：先和朋友討論方向、再打開軟體動手做、忙不過來就請工讀生跑腿，最後把固定雜事交給專屬助教。</div>
      <p>這四個階段，就是考場上最常考的四大體驗階梯——從左到右，任務越來越自動化：</p>

      <figure class="diagram-fig">
        <svg viewBox="0 0 760 116" width="100%" role="img" aria-label="四大工作介面階梯圖">
          <rect x="8" y="14" width="172" height="88" rx="10" fill="#eef3f6" stroke="#b6c3cf" stroke-width="1.4"/>
          <text x="94" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">① Think with Chat</text>
          <text x="94" y="63" text-anchor="middle" font-size="11.5" fill="#2d3b48">Copilot Chat</text>
          <text x="94" y="83" text-anchor="middle" font-size="11" fill="#556372">討論、摘要、跨檔比較</text>

          <rect x="198" y="14" width="172" height="88" rx="10" fill="#f3f6f4" stroke="#9fb6ac" stroke-width="1.4"/>
          <text x="284" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">② Create in Apps</text>
          <text x="284" y="63" text-anchor="middle" font-size="11.5" fill="#2d3b48">Copilot in M365 Apps</text>
          <text x="284" y="83" text-anchor="middle" font-size="11" fill="#556372">在 Word/Excel/PPT 改內容</text>

          <rect x="388" y="14" width="172" height="88" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
          <text x="474" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">③ Delegate to Cowork</text>
          <text x="474" y="63" text-anchor="middle" font-size="11.5" fill="#2d3b48">Copilot Cowork</text>
          <text x="474" y="83" text-anchor="middle" font-size="11" fill="#556372">跨 App 多步驟跑腿代辦</text>

          <rect x="578" y="14" width="174" height="88" rx="10" fill="#f7f4ee" stroke="#ccbda2" stroke-width="1.4"/>
          <text x="665" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">④ Scale with Agents</text>
          <text x="665" y="63" text-anchor="middle" font-size="11.5" fill="#2d3b48">Prebuilt / Custom Agents</text>
          <text x="665" y="83" text-anchor="middle" font-size="11" fill="#556372">專人助教／SOP 規模分發</text>
        </svg>
        <figcaption>圖 2｜四大體驗決策階梯：先想清楚 → 進 App 製作 → 委派 Cowork 執行 → 用 Agents 量產。</figcaption>
      </figure>

      <p>每個軟體裡的 Copilot 都有明確邊界，考題常拿「跨界動作」當陷阱：</p>
      <ul>
        <li><strong>Word Copilot</strong>：負責草擬與改寫文件，<strong>不負責寄信</strong>。</li>
        <li><strong>Outlook Copilot</strong>：負責摘要信串與潤飾草稿，<strong>不直接替你排程會議</strong>（排程屬行事曆或 Cowork）。</li>
        <li><strong>雲端檔案限制</strong>：想在對話用 <code class="inline-code">/</code> 找檔案，檔案必須存放在雲端（OneDrive 或 SharePoint），未同步的本機檔案找不到。</li>
      </ul>
      <p>
        最後記住<strong>免費版（Entra ID）與付費版</strong>的最大差別：<strong>兩者都享有 EDP 資料保護</strong>！免費版缺的是無法跨組織自動翻找你的 Work IQ，只能查網頁或當下手動上傳的單檔，且受 <button type="button" class="term-tip" data-term="F8">Fair use limits</button> 公平使用限制。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>免費版也有 EDP 不訓練模型，只是不能自動搜全公司信件與檔案。</div>

      <h2 id="sec-ch1-rai">1.3 負責任 AI 六大原則、三大風險與 EDP 三把鎖</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>讓 AI 幫忙做事，就像聘請實習生：不能歧視別人、出事要能查證源頭、公司機密不能外洩，最後簽名負責的一定是人類。</div>
      <p>微軟提出六大負責任 AI（Responsible AI）原則，考試最愛比較 <strong>Fairness</strong> 與 <strong>Inclusiveness</strong>：</p>
      <ul>
        <li><strong><button type="button" class="term-tip" data-term="D1">Fairness</button>（公平性）</strong>：AI 輸出不歧視特定性別、種族或群體（模型無偏見）。</li>
        <li><strong><button type="button" class="term-tip" data-term="D4">Inclusiveness</button>（包容性）</strong>：設計無障礙功能，讓身障者與多元族群都能順利使用（如字幕、讀屏）。</li>
        <li><strong><button type="button" class="term-tip" data-term="D2">Reliability &amp; Safety</button></strong>與 <strong><button type="button" class="term-tip" data-term="D3">Privacy &amp; Security</button></strong>：系統穩定安全，且嚴格保護隱私與權限。</li>
        <li><strong><button type="button" class="term-tip" data-term="D5">Transparency</button>（透明度）</strong>：附上可點擊查證的引用來源（Citations），讓人看懂依據。</li>
        <li><strong><button type="button" class="term-tip" data-term="D6">Accountability</button>（當責性）</strong>：人類永遠對最終決策負全部責任。</li>
      </ul>
      <p>遇到 AI 三大常見風險時，考題標準解法很固定：</p>
      <ul>
        <li><strong><button type="button" class="term-tip" data-term="C10">幻覺（Hallucination）</button></strong>：對策是做<strong>引用來源查核（Citation check）</strong>與交叉比對。</li>
        <li><strong><button type="button" class="term-tip" data-term="C9">提示詞注入（Prompt Injection）</button></strong>：外部文件偷藏惡意指令時，靠警覺外部來源＋權限邊界／核准閘門防堵。</li>
        <li><strong><button type="button" class="term-tip" data-term="C11">過度依賴（Over-reliance）</button></strong>：凡對外寄信、財務或人事決策，必經<strong><button type="button" class="term-tip" data-term="C12">人機迴圈（Human-in-the-loop）</button></strong>人工覆核。</li>
      </ul>
      <div class="callout callout-warn">
        <strong>企業資料保護（EDP）的三把鎖：</strong>① <strong>Graph 權限繼承</strong>（你原本無權看的檔案，Copilot 絕不吐出）；② <strong>Purview <button type="button" class="term-tip" data-term="C5">敏感度標籤</button>繼承</strong>（從有標籤檔案衍生的新檔會<strong>自動繼承</strong>該標籤）；③ <strong><button type="button" class="term-tip" data-term="C6">DLP</button> 資料外洩防護</strong>（阻擋機密外傳）。Copilot 找不到某檔案，通常是保護機制正常運作！
      </div>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Fairness＝不歧視、Inclusiveness＝無障礙；有標籤檔案生出的新檔會自動繼承標籤。</div>

      <h2 id="sec-ch1-practice">1.4 本章實作與隨堂練習</h2>
      <div class="mini-quiz-inline" data-quiz-mod="M01"></div>
      {render_lab_guide_block("M01", 1, "Lab 1B 實機診斷")}
      <div class="blanks-box" data-blank-chapter="ch1"></div>
      {render_mod_checkpoints("M01", "第 1 章")}
    </article>

    <hr class="chapter-divider" />

    <!-- 第 2 章 -->
    <article id="sec-ch2" class="chapter">
      <div class="chapter-kicker">第 2 章｜Domain 2（官方佔比 20–25%）</div>
      <h1>提示詞工程、記憶治理與 Copilot Notebooks</h1>

      <div class="story-box">
        <div class="story-label">📖 開場小故事：法務小美與專案經理阿強踩的雷</div>
        <p>
          法務專員小美處理機密併購案，怕 AI 記住敏感細節，在一般對話裡打了一句：「拜託你不要記住這次對話！」另一邊，專案經理阿強把整理好的 <button type="button" class="term-tip" data-term="E8">Copilot Notebook</button> 分享給 3 位組員和 1 位外部廠商，以為大家都能看見他剛剛問 Copilot 的紀錄，也能讓外部廠商一起查資料——<strong>兩人總共踩了幾個考場地雷？</strong>
        </p>
        <details class="story-reveal">
          <summary>想一想，點這裡看答案</summary>
          <p>
            小美應該直接開啟 <strong><button type="button" class="term-tip" data-term="F6">Temporary Chat（暫時對話）</button></strong> 才不會寫入記憶；阿強則一連踩了 <strong>3 個雷</strong>：① Notebook 內每個人的對話紀錄彼此私密隔離 ② 不支援外部 Guest 訪客分享 ③ 分享 Notebook 不會繞過原始檔案權限。
          </p>
        </details>
      </div>

      <h2 id="sec-ch2-prompt">2.1 好提示詞的 GCSE 配方與模型選擇策略</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>交代工作時只說「幫我寫報告」一定會重寫；先講清楚「目標、背景、參考哪幾份資料、要什麼格式」，AI 一次就能做對。</div>
      <p>這套交代工作的公式叫做 <strong>GCSE 四要素</strong>，每次下指令只要順著寫這四項就對了：</p>
      <ul>
        <li><strong>Goal（目標）</strong>：明確說明要產出什麼結果（例如：「列出 5 點摘要」）。</li>
        <li><strong>Context（脈絡）</strong>：說明對象是誰、為什麼要寫（例如：「這份報告要給社團贊助主管看」）。</li>
        <li><strong>Source（來源）</strong>：指定要參考哪幾份檔案或信件，別讓 AI 亂猜。</li>
        <li><strong>Expectations（期望格式）</strong>：規定字數上限、條列或表格、語氣風格。</li>
      </ul>
      <p>
        如果第一輪不滿意，可用四大迭代技巧逐步收斂：任務拆解（先大綱再細節）、格式約束、Few-shot 範例引導，或切換推理深度。
      </p>
      <p>
        在 <button type="button" class="term-tip" data-term="F7">Model Selection</button> 模型選擇器中有三檔可選：<strong>Auto</strong>（自動路由）、<strong>Quick response</strong>（簡單查詢與潤飾，速度快）、<strong>Think deeper</strong>（複雜策略與跨檔比較）。若管理員啟用第三方模型（如 <strong>Anthropic Claude</strong>），切換使用時<strong>同樣受 EDP 企業資料保護</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>好指令＝GCSE 四要素；經管理員啟用的第三方模型（Claude）一樣有 EDP 保護。</div>

      <h2 id="sec-ch2-tools">2.2 斜線參照（/）、Prompt Lab 與排程提示詞</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>在群組打 @ 可以點名同學；在 Copilot 打斜線「/」就能點名特定檔案，寫好的指令還能存進資料夾或設鬧鐘定時跑。</div>
      <p>輸入 <button type="button" class="term-tip" data-term="B8"><code class="inline-code">/</code>（ContextIQ）</button> 點名檔案或信件時，請記住<strong>三大必考限制</strong>：</p>
      <ul>
        <li><strong>檔案必須在雲端</strong>：只找得到 OneDrive 或 SharePoint 裡的檔案，未同步的本機檔案找不到。</li>
        <li><strong>加密與無權限者隱藏</strong>：受密碼加密或你無權閱讀的檔案，不會出現在清單中。</li>
        <li><strong>聚焦特定文件</strong>：只需看少數幾份文件時，用 <code class="inline-code">/</code> 點名或改開 Copilot Notebook 最準。</li>
      </ul>
      <p>
        好用的指令可以放進 <strong><button type="button" class="term-tip" data-term="F2">Prompt Lab</button></strong>，走四步循環：<strong>Explore</strong>（找現成範本）→ <strong>Save</strong>（存進僅自己可見的 <code class="inline-code">Your saved prompts</code>）→ <strong>Edit &amp; Reuse</strong>（代入替換 <code class="inline-code">/</code> 來源）→ <strong>Share</strong>（點 Copy 分享連結）。請牢記：<strong>分享提示詞只分享「指令文字範本」，絕不會外洩你的檔案權限</strong>！
      </p>
      <p>
        想要每週一自動彙整待辦，可設定 <strong><button type="button" class="term-tip" data-term="F3">Scheduled Prompts（排程提示詞）</button></strong>（在左側 <code class="inline-code">Task icon → Scheduled</code> 管理，結果以粗體＋排程圖示顯示於 Chats）。考題必抓兩條紅線：<strong>僅限 Web 與 Desktop 版（不含 Mobile 行動版）</strong>，且<strong>不可未經人工核准就自動對外寄信</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>分享 Prompt 不外洩檔案；排程提示詞沒有 Mobile 版，且不可自動寄外信。</div>

      <h2 id="sec-ch2-memory">2.3 Memory、自訂指令與 Temporary Chat 邊界</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>一般聊天會記得你的習慣，但有些「無痕聊天」不想留紀錄；不過公司的資安監控室在保存期間內還是查得到。</div>
      <p>Copilot 的個人化設定藏著四個極容易掉入陷阱的規則：</p>
      <table class="book-table">
        <thead><tr><th>機制</th><th>運作方式</th><th>考題陷阱與治理規則</th></tr></thead>
        <tbody>
          <tr>
            <td><strong><button type="button" class="term-tip" data-term="F4">Copilot Memory</button></strong></td>
            <td>只有當你明確說「請記住…」時，才寫入長期事實偏好。</td>
            <td><strong>不適用於 Agents</strong>；若關閉「對話紀錄與工作洞察」會刪除推斷記憶，但 <strong>30 天內重開可恢復</strong>。</td>
          </tr>
          <tr>
            <td><strong><button type="button" class="term-tip" data-term="F5">Custom Instructions</button></strong></td>
            <td>在 <code class="inline-code">Settings &gt; Personalization</code> 設定全域預設語氣與格式準則。</td>
            <td>同樣<strong>不適用於 Agents</strong>（只套用於一般對話）。</td>
          </tr>
          <tr>
            <td><strong><button type="button" class="term-tip" data-term="F6">Temporary Chat</button></strong></td>
            <td>隔離視窗，內容不寫入 Memory 也不做個人化推斷，適合敏感草稿。</td>
            <td>雖不留個人記憶，但 <strong>IT 管理員在法定資料保留期間（<button type="button" class="term-tip" data-term="C7">Retention</button>）內仍可合規稽核存取</strong>。</td>
          </tr>
        </tbody>
      </table>
      <p>日常在左側對話清單可執行 Find、Rename、Delete；但刪除個人對話紀錄並不等於抹除企業法規保留期間內的合規稽核副本。</p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Memory 與自訂指令不適用 Agents；關閉洞察 30 天內重開可恢復；敏感草稿用 Temporary Chat。</div>

      <h2 id="sec-ch2-notebooks">2.4 Copilot Notebooks：專案專屬的受控書房</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>一般 Copilot Chat 像搜整座校圖書館；Copilot Notebook 則是只放這次期末專題資料的小書房，不讓其他科目的資料來干擾。</div>
      <p>
        <strong><button type="button" class="term-tip" data-term="E8">Copilot Notebook</button></strong> 儲存在使用者的 <strong><button type="button" class="term-tip" data-term="E6">SharePoint Embedded</button></strong> 容器（管理中心顯示為 Loop）。它只根據你放進來的參考資料回答（Scoped Grounding），標準來源支援 Office、PDF、Pages、圖音與外部 URL；付費授權可再加 Teams、SharePoint/OneDrive 企業檔與內部 URL。
      </p>
      <div class="callout callout-danger">
        <strong>Copilot Notebooks 四大權限陷阱（必背！）：</strong>
        <ol>
          <li><strong>對話紀錄彼此私密隔離</strong>：分享 Notebook 後，組員看得到參考文件，但各自對 Copilot 問的問題只有自己看得到。</li>
          <li><strong>嚴格繼承原檔權限</strong>：不會因為放進同一個 Notebook 就讓你自動看懂原本沒權限的密件。</li>
          <li><strong>OneNote 必須分享整本</strong>：若筆記本連結到 OneNote，不能只分享單一頁面，須分享<strong>整本 OneNote 筆記本</strong>。</li>
          <li><strong>不支援外部訪客（Guest）</strong>：Notebook 僅限組織內部成員使用；需要跟外部廠商共編時，應改用單一 <strong><button type="button" class="term-tip" data-term="E7">Copilot Page</button></strong>。</li>
        </ol>
      </div>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Notebook 對話私密、繼承原權限、OneNote 須分享整本、且不支援外部訪客。</div>

      <h2 id="sec-ch2-practice">2.5 本章實作與隨堂練習</h2>
      {render_lab_guide_block("M02", 0, "Lab 2A 提示詞改寫")}
      <div class="mini-quiz-inline" data-quiz-mod="M02"></div>
      <div class="blanks-box" data-blank-chapter="ch2"></div>
      {render_mod_checkpoints("M02", "第 2 章")}
    </article>

    <hr class="chapter-divider" />

    <!-- 第 3 章 -->
    <article id="sec-ch3" class="chapter">
      <div class="chapter-kicker">第 3 章｜Domain 3（官方佔比 20–25%）</div>
      <h1>商務內容分析、連接器與會議協作</h1>

      <div class="story-box">
        <div class="story-label">📖 開場小故事：反灰的 Excel 與公開的遲到提問</div>
        <p>
          行銷部新人打開剛下載到電腦桌面的 <code class="inline-code">Q4業績.xlsx</code>，準備按 Excel 的 Copilot 按鈕做分析，卻發現按鈕整顆呈現灰色不能按！另一邊，產品設計師開會遲到 20 分鐘，想低調補進度，就在開著 <button type="button" class="term-tip" data-term="H14">Facilitator</button> 的 Teams 會議聊天室打字：<code class="inline-code">@Facilitator, 告訴我剛剛錯過什麼</code>，結果全場主管都看到了他的提問——<strong>這兩個慘劇怎麼解？</strong>
        </p>
        <details class="story-reveal">
          <summary>想一想，點這裡看答案</summary>
          <p>
            ① Excel 反灰要依序檢查<strong>三大硬性前提</strong>（存雲端、開 AutoSave、轉成 <code class="inline-code">Ctrl+T</code> Excel Table）；<br>
            ② 遲到想私密補進度，應該點個人 <strong>Teams 側邊欄 Copilot（<button type="button" class="term-tip" data-term="H16">Real-time catchup</button>）</strong>，對話只有自己看得到！
          </p>
        </details>
      </div>

      <h2 id="sec-ch3-connectors">3.1 外部系統怎麼接？Synced vs. Federated 連接器</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>查外校資料有兩種方法：一種是定期「影印進本校圖書館」慢慢找；另一種是不影印，需要時直接「打電話問對方最新數字」。</div>
      <p>當企業資料不在 Microsoft 365 裡（例如存在 Salesforce、ServiceNow 或機房舊主機），就需要靠 <button type="button" class="term-tip" data-term="G1">Copilot Connectors</button> 接入。考題最常要求你在這兩種架構間二選一：</p>
      <table class="book-table">
        <thead><tr><th>比較維度</th><th><button type="button" class="term-tip" data-term="G2">Synced Connector（同步）</button></th><th><button type="button" class="term-tip" data-term="G3">Federated Connector（聯邦）</button></th></tr></thead>
        <tbody>
          <tr><td><strong>資料落點</strong></td><td>定期爬取內容與權限清單，寫入 Microsoft Graph 建索引。</td><td><strong>不落地索引</strong>，資料留在原系統，發問時才即時擷取。</td></tr>
          <tr><td><strong>語意搜尋</strong></td><td>✅ 支援語意索引（Semantic Index）。</td><td>❌ 不支援語意索引（依賴即時 API）。</td></tr>
          <tr><td><strong>技術與驗證</strong></td><td>租戶或自助配置；接<strong>地端（On-premises）</strong>系統須裝 <strong>Microsoft Graph Connector Agent</strong>。</td><td>透過 <strong><button type="button" class="term-tip" data-term="G4">MCP API</button> ＋ <button type="button" class="term-tip" data-term="G5">OAuth 2.0</button></strong> 驗證；2026/10 起逐步支援寫入動作。</td></tr>
          <tr><td><strong>最佳場景</strong></td><td>SOP 文件庫、Wiki 知識庫、地端檔案伺服器。</td><td>即時性極高或法規禁止落地索引（如 CRM 即時商機、IT 即時工單）。</td></tr>
        </tbody>
      </table>
      <p class="callout callout-info">
        <strong>安全前置作業鐵律</strong>：連接器會完整繼承來源系統的存取清單（<button type="button" class="term-tip" data-term="C2">ACL</button>）。如果原本公司內部的 Wiki 就設成「全員可讀」，接入後 Copilot 也會讓全員查到！因此導入前<strong>務必先清理來源系統權限</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>語意搜尋或地端檔案選 Synced（＋Connector Agent）；即時資料或不落地選 Federated（MCP＋OAuth 2.0）。</div>

      <h2 id="sec-ch3-apps">3.2 跨 App 實戰：Excel 反灰三查、視覺驗證與 Outlook</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>在軟體裡叫 Copilot 幫忙前，先把格式和版本擺對位置：Excel 要存雲端開自動存檔加框線表格，Outlook 要用新版，做好的圖表還要先人工對帳。</div>
      <p><strong>Excel Copilot 按鈕反灰怎麼辦？</strong>照以下順序做「三查」就能 10 秒排錯：</p>
      <ol>
        <li><strong>查位置</strong>：檔案必須存在 <strong><button type="button" class="term-tip" data-term="E1">OneDrive</button> 或 <button type="button" class="term-tip" data-term="E2">SharePoint</button></strong>（<code class="inline-code">.xlsx</code>/<code class="inline-code">.xlsb</code>/<code class="inline-code">.xlsm</code>），存在本機硬碟不行。</li>
        <li><strong>查儲存</strong>：左上角 <strong><button type="button" class="term-tip" data-term="E3">AutoSave</button> 必須為 ON</strong>（如果檔案正被 SharePoint <strong>簽出 Checked-out</strong>，AutoSave 會自動關閉而反灰）。</li>
        <li><strong>查結構</strong>：資料必須轉為正式 <strong><button type="button" class="term-tip" data-term="E4">Excel Table（Ctrl+T）</button></strong>，且符合<strong>單一標題列、無空白標題、無合併儲存格、無小計列</strong>。</li>
      </ol>
      <p>各 App 的創作與視覺工具重點如下：</p>
      <ul>
        <li><strong>Word</strong>：支援 <code class="inline-code">Draft with Copilot</code>（可參照 3 份以上雲端檔）與 <code class="inline-code">Visualize as a table</code> 轉成表格。</li>
        <li><strong>PowerPoint</strong>：可將 Word 一鍵轉簡報並套用企業 <strong><button type="button" class="term-tip" data-term="E10">Brand Kit / OAL</button></strong>（預設僅套用在新生成投影片）。</li>
        <li><strong>視覺生圖（Designer / Image Generation）</strong>：可在 Chat、PPT 或 Word 用自然語言生圖，並指定風格與比例（<strong>16:9 / 1:1</strong>）。</li>
        <li><strong>雙重驗證（Interpret &amp; Validate）</strong>：圖表或分析發布前必核對兩件事：① 數據與引用真實準確；② 對齊商業目標、品牌規範與無障礙可讀性。</li>
      </ul>
      <p>
        善用 <strong>Work IQ</strong> 串聯 Microsoft 365、Dynamics 365、Power Platform 與外部連接器訊號，也能幫你推導跨來源商業洞察——例如比對專案進度報告、CRM 客戶紀錄與近兩週 Teams 討論，提早抓出延誤風險。
      </p>
      <p>
        在 <strong>Outlook</strong> 寫信時，除了可用 <code class="inline-code">Schedule with Copilot</code> 從長郵件串建議與會者與議程，<code class="inline-code">Coaching by Copilot</code> 也會檢查<strong>語氣、清晰度與讀者感受</strong>三維度。請注意：必須使用 <strong>New Outlook / Web / 新版 Mac / Mobile</strong>，<strong>舊版 <button type="button" class="term-tip" data-term="E9">Legacy Outlook</button> 不支援 Copilot</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Excel 反灰查「雲端 → AutoSave → Ctrl+T Table」；舊版 Legacy Outlook 不能用 Copilot。</div>

      <h2 id="sec-ch3-meetings">3.3 會議全生命週期與 Copilot Pages</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>開會要分清「誰看得到」：讓全場一起看會議筆記找記錄員；自己遲到想偷偷問進度，絕對要找私人側邊欄。</div>
      <p>Teams 把會議分成會前、會中、會後四個工具，考題最常拿「公開 vs. 私密」來混淆：</p>

      <figure class="diagram-fig">
        <svg viewBox="0 0 760 138" width="100%" role="img" aria-label="Teams 會議全生命週期四工具時間軸">
          <rect x="8" y="22" width="166" height="96" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
          <text x="91" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#556372">會前準備</text>
          <text x="91" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2d3b48">Prepare for meeting</text>
          <text x="91" y="90" text-anchor="middle" font-size="11" fill="#556372">彙整信件・背景・建議提問</text>

          <rect x="192" y="10" width="182" height="58" rx="10" fill="#f7f4ee" stroke="#ccbda2" stroke-width="1.5"/>
          <text x="283" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#2d3b48">會中公開｜Facilitator</text>
          <text x="283" y="53" text-anchor="middle" font-size="10.8" fill="#556372">排程限定・Loop 筆記＋計時</text>

          <rect x="192" y="76" width="182" height="54" rx="10" fill="#eef3f6" stroke="#b6c3cf" stroke-width="1.5"/>
          <text x="283" y="99" text-anchor="middle" font-size="12" font-weight="800" fill="#2d3b48">會中私密｜側邊欄 Copilot</text>
          <text x="283" y="117" text-anchor="middle" font-size="10.8" fill="#556372">遲到補進度・僅本人可見</text>

          <rect x="392" y="22" width="174" height="96" rx="10" fill="#f3f6f4" stroke="#9fb6ac" stroke-width="1.5"/>
          <text x="479" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#556372">會後覆盤</text>
          <text x="479" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2d3b48">Intelligent Recap</text>
          <text x="479" y="90" text-anchor="middle" font-size="11" fill="#556372">摘要・Action items・@提及</text>

          <rect x="584" y="22" width="168" height="96" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
          <text x="668" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#556372">會後延伸共編</text>
          <text x="668" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2d3b48">Copilot Pages</text>
          <text x="668" y="90" text-anchor="middle" font-size="11" fill="#556372">Loop 畫布・可外部訪客</text>
        </svg>
        <figcaption>圖 3｜Teams 會議與協作分流：對外公開用 Facilitator／Pages，私下補進度用側邊欄。</figcaption>
      </figure>

      <ul>
        <li><strong>會前｜Prepare for a meeting</strong>：彙整與會者背景、往來信件、過往會議紀錄與共用文件，自動產出會前簡報與建議提問清單。</li>
        <li><strong>會中公開｜<button type="button" class="term-tip" data-term="H14">Facilitator</button></strong>：僅支援<strong><button type="button" class="term-tip" data-term="E11">排程會議</button>與 Teams Rooms</strong>（不支援即時會議），須開<button type="button" class="term-tip" data-term="E12">會議轉錄（Transcription）</button>與 Loop；可在聊天室 <code class="inline-code">@Facilitator</code> 設獨立計時器（如 <code class="inline-code">@Facilitator, add a timer for five minutes</code>）。正式文件（如 BRD）改存 <strong>OneDrive</strong>，即時筆記留在 Loop。</li>
        <li><strong>會中私密｜側邊欄 Copilot</strong>：遲到補進度專用，問答<strong>僅自己看得到</strong>。</li>
        <li><strong>會後｜<button type="button" class="term-tip" data-term="H15">Intelligent Recap</button></strong>：看 AI 摘要、待辦項目與個人化 <code class="inline-code">@提及</code> 跳轉標記（影音章節須有錄影且時長達標）。</li>
      </ul>
      <p>
        另外，在 Copilot Chat 點擊 <strong>Edit in Pages</strong> 就會轉成基於 Microsoft Loop 的持久共編畫布 <strong><button type="button" class="term-tip" data-term="E7">Copilot Pages</button></strong>，團隊可同步編輯並隨時 <code class="inline-code">Ask Copilot</code>。關鍵差異：<strong>單一 Copilot Page 可讓外部訪客（Guest）協作，Copilot Notebook 則不行</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Facilitator＝排程會議＋公開；側邊欄＝會中私密；Recap＝會後＋@提及；Pages 可外部訪客。</div>

      <h2 id="sec-ch3-practice">3.4 本章實作與隨堂練習</h2>
      <div class="mini-quiz-inline" data-quiz-mod="M03"></div>
      {render_lab_guide_block("M03", 1, "Lab 3B Excel 髒資料清理實作")}
      <div class="blanks-box" data-blank-chapter="ch3"></div>
      {render_mod_checkpoints("M03", "第 3 章")}
    </article>

    <hr class="chapter-divider" />

    <!-- 第 4 章 -->
    <article id="sec-ch4" class="chapter">
      <div class="chapter-kicker">第 4 章｜Domain 4（官方佔比 20–25%，2026/10/20 改版全新核心！）</div>
      <h1>預建代理與 Microsoft Copilot Cowork</h1>

      <div class="story-box">
        <div class="story-label">📖 開場小故事：派工讀生寄警告信會不會失控？</div>
        <p>
          營運經理交辦給 <button type="button" class="term-tip" data-term="H8">Microsoft Copilot Cowork</button> 一個多步驟任務：「整理遲交貨供應商清單 → 做成檢討簡報存進 OneDrive → 寄出違約警告信給 3 家供應商」。經理出門喝咖啡前超緊張：「Cowork 會不會趁我沒看內容就直接把警告信寄出去？如果中途我發現抓錯年份，能叫它停嗎？」
        </p>
        <details class="story-reveal">
          <summary>想一想，點這裡看答案</summary>
          <p>
            完全不用慌！Cowork 寄信、排程或 Teams 發文前，<strong>必定觸發強制審查閘門（<button type="button" class="term-tip" data-term="H9">Approval Gate</button>）</strong>顯示風險等級並等待人工點擊核准；中途想停則可選 <strong>軟暫停（做完這步停）</strong> 或 <strong>硬暫停（立刻中止）</strong>。
          </p>
        </details>
      </div>

      <h2 id="sec-ch4-agents">4.1 五大預建代理與自訂代理（Custom Agent）分界</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>通用任務直接請現成的「五位專長助教」上場；只有當你要求「只能看某幾本指定規章回答」時，才需要自己打造專屬助教。</div>
      <p>
        2026/10/20 改版後，考試不再考繁瑣的自訂代理建置步驟，重點在從左側 <code class="inline-code">Agents / All agents</code> 選對代理（可用 <code class="inline-code">Filter chats by agents</code> 篩選對話）。先背好五位預建助教的專長與紅線：
      </p>
      <table class="book-table">
        <thead><tr><th>預建代理</th><th>專長與武器</th><th>考試絕不做的事（排除陷阱）</th></tr></thead>
        <tbody>
          <tr><td><strong><button type="button" class="term-tip" data-term="H2">Analyst</button></strong></td><td>跑 <strong>Python</strong> 做異常值統計與圖表。</td><td>不吃雜亂非結構化純文字（需乾淨表格資料）。</td></tr>
          <tr><td><strong><button type="button" class="term-tip" data-term="H3">Researcher</button></strong></td><td>結合 Work IQ＋公開網頁寫深度調研報告（附引用）。</td><td>執行耗時長，不適合秒級簡單問答。</td></tr>
          <tr><td><strong><button type="button" class="term-tip" data-term="H4">Writing Coach</button></strong></td><td>針對<strong>既有草稿</strong>潤飾語氣與結構。</td><td>不主動查詢內部資料庫或從零寫完整專案報告。</td></tr>
          <tr><td><strong><button type="button" class="term-tip" data-term="H5">Prompt Coach</button></strong></td><td>把模糊想法改寫為結構化提示詞範本。</td><td><strong>只改寫提示詞，絕不會直接執行任務！</strong></td></tr>
          <tr><td><strong><button type="button" class="term-tip" data-term="H6">Idea Coach</button></strong></td><td>扮演魔鬼代言人（Devil's advocate）、做 SWOT 壓力測試。</td><td>不會查詢公司內部機密報表或跨 App 執行動作。</td></tr>
        </tbody>
      </table>
      <p>
        當團隊需要將回答<strong>嚴格限定於特定知識來源（最多 20 個來源）</strong>，並固化 SOP 分發給全公司使用時，才改用 <strong><button type="button" class="term-tip" data-term="H7">Custom Agent</button>（Agent Builder / Copilot Studio）</strong>。
      </p>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Prompt Coach 只改指令不執行；限定 ≤ 20 份知識來源＋團隊分發選 Custom Agent。</div>

      <h2 id="sec-ch4-cowork">4.2 Copilot Cowork：三階段生命週期與四大安全控制</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>Cowork 就像幫你跑腿的工讀生——他會先列清單給你看、執行中隨時讓你喊停，遇到刷卡、簽名或寄出重要信件一定先拿單子給你核准。</div>
      <p>
        <strong>Microsoft Copilot Cowork</strong> 能跨 App 實際動手做完工作（發信、設郵件規則、排程、建立檔案、Teams 發文、編輯 OneNote 與瀏覽器任務）。它<strong>預設關閉</strong>，須由管理員啟用，且按用量消耗 <strong><button type="button" class="term-tip" data-term="F9">Copilot Credits</button></strong>；輸入框也可用 <code class="inline-code">/</code> 引入先前的 Copilot 對話或 Teams Chats。
      </p>

      <figure class="diagram-fig">
        <svg viewBox="0 0 760 156" width="100%" role="img" aria-label="Cowork 任務生命週期與四大安全控制">
          <defs>
            <marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#8c96a0"/>
            </marker>
          </defs>
          <rect x="8" y="18" width="170" height="118" rx="10" fill="#eef3f6" stroke="#b6c3cf" stroke-width="1.4"/>
          <text x="93" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">1. Plan（計畫）</text>
          <text x="93" y="68" text-anchor="middle" font-size="11" fill="#2d3b48">拆解多步驟執行計畫</text>
          <text x="93" y="88" text-anchor="middle" font-size="10.8" fill="#556372">GCC 環境執行前必先</text>
          <text x="93" y="105" text-anchor="middle" font-size="10.8" fill="#556372">完整顯示計畫供審查</text>

          <line x1="180" y1="77" x2="206" y2="77" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr2)"/>

          <rect x="210" y="10" width="336" height="134" rx="10" fill="#f7f4ee" stroke="#ccbda2" stroke-width="1.4"/>
          <text x="378" y="34" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">2. Progress（進度與四大安全控制）</text>
          <text x="378" y="54" text-anchor="middle" font-size="11" fill="#556372">即時進度條・執行日誌・Input / Output folder</text>

          <rect x="224" y="66" width="148" height="32" rx="6" fill="#fcfbf9" stroke="#d5cfc2"/>
          <text x="298" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#2d3b48">軟暫停：做完這步停</text>

          <rect x="384" y="66" width="148" height="32" rx="6" fill="#faf3f3" stroke="#cfa7a7"/>
          <text x="458" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#8c4a4a">硬暫停：立刻中止</text>

          <rect x="224" y="104" width="148" height="32" rx="6" fill="#f3f6f4" stroke="#9fb6ac"/>
          <text x="298" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#32473d">Approval Gate 核准卡</text>

          <rect x="384" y="104" width="148" height="32" rx="6" fill="#eef3f6" stroke="#b6c3cf"/>
          <text x="458" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2d3b48">Browser Hand-off 交還人</text>

          <line x1="548" y1="77" x2="574" y2="77" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#arr2)"/>

          <rect x="578" y="18" width="174" height="118" rx="10" fill="#f3f6f4" stroke="#9fb6ac" stroke-width="1.4"/>
          <text x="665" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">3. Results（結果）</text>
          <text x="665" y="68" text-anchor="middle" font-size="11" fill="#2d3b48">Output folder 下載成品</text>
          <text x="665" y="88" text-anchor="middle" font-size="10.8" fill="#556372">Automations 分頁統一</text>
          <text x="665" y="105" text-anchor="middle" font-size="10.8" fill="#556372">管理排程與事件任務</text>
        </svg>
        <figcaption>圖 4｜Cowork 生命週期：凡中/高風險動作必經核准卡，遇 MFA／CAPTCHA／付款必交還人類。</figcaption>
      </figure>

      <p>
        在 <strong>Progress（進度）</strong>畫面中，你會看到 <strong>Progress bar（完成百分比進度條）</strong>、<strong>Step-by-step log（逐步日誌）</strong>、<strong>Input folder</strong>（背景檔）與 <strong>Output folder</strong>（成品）。事後在左側 <strong>Automations 分頁</strong>（或 Task views）可統一管理排程與<strong>事件驅動任務（Event-driven tasks</strong>，如收到特定信件觸發）。
      </p>
      <p>安全與合規邊界共有四條考點：</p>
      <ul>
        <li><strong>權限與稽核</strong>：Cowork 繼承登入者權限與 <button type="button" class="term-tip" data-term="A6">Conditional Access</button>，所有瀏覽器操作均記入 <strong><button type="button" class="term-tip" data-term="C8">Unified audit log</button></strong>。</li>
        <li><strong>瀏覽器接手（<button type="button" class="term-tip" data-term="H11">Browser Hand-off</button>）</strong>：遇到 <button type="button" class="term-tip" data-term="A7">MFA</button>、<button type="button" class="term-tip" data-term="A8">CAPTCHA</button> 或付款時，一律交還人類操作。</li>
        <li><strong>三大不適用高風險場景</strong>：無人工審核且要求 100% 零誤差的<strong>正式法律訴訟文件提交、醫療診斷決策、未經審批的金融交易</strong>。</li>
        <li><strong><button type="button" class="term-tip" data-term="A9">GCC（政府社群雲）</button></strong>：執行前必先顯示完整計畫供審查，且使用者<strong>無法留下評論（Comments）</strong>。</li>
      </ul>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>Cowork 預設關、耗 Credits；軟停等這步完、硬停立刻煞車；中高風險必停核准。</div>

      <h2 id="sec-ch4-skills">4.3 預建技能 vs. 自訂技能（Skills 必背數字！）</h2>
      <div class="one-line-lead"><strong>先懂概念：</strong>通用跑腿能力微軟已經內建好了；如果團隊有自己固定的作業步驟，就寫一份純文字的作業說明書放進指定資料夾。</div>
      <p>
        Cowork 的 <strong><button type="button" class="term-tip" data-term="H12">Skills</button></strong> 分兩類：<strong>預建技能（Prebuilt Skills）</strong>開箱即用（如撰寫寄信、建立簡報、排程會議、深度研究）；團隊專屬流程則透過 <code class="inline-code">Plugins &gt; Add &gt; New skill</code>、對話或手動建檔做成<strong>自訂技能（Custom Skills）</strong>。必背規格如下：
      </p>
      <ul>
        <li><strong>固定存放路徑</strong>：<code class="inline-code">/Documents/Cowork/skills/&lt;skill-name&gt;/SKILL.md</code>（會在每次會話啟動時自動探索）。</li>
        <li><strong>檔頭格式</strong>：<code class="inline-code">SKILL.md</code> 開頭必須包含 <button type="button" class="term-tip" data-term="H13">YAML frontmatter</button> 的 <code class="inline-code">name</code>（須與資料夾名稱一致）與 <code class="inline-code">description</code>。</li>
        <li><strong>容量與數量上限</strong>：單一使用者最多 <strong>50 個</strong>自訂技能；<code class="inline-code">SKILL.md</code> 上限 <strong>1 MB</strong>；最多附加 <strong>20 個</strong>輔助檔；單一技能總容量上限 <strong>10 MB</strong>。</li>
        <li><strong>靜態品質評分（Skill Report）</strong>：系統不執行程式碼，只做靜態檢查，依 <strong>Trigger clarity</strong>、<strong>Instruction specificity</strong>、<strong>Scope boundaries</strong>、<strong>Robustness</strong> 四維度各 25 分、滿分 100 分。</li>
        <li><strong>平台與審查限制</strong>：<strong>行動版（Mobile）不支援自訂技能</strong>；自訂技能未經微軟驗證，產出仍須人工審閱！</li>
      </ul>
      <div class="takeaway-line"><strong>📌 本節記住這 1 句：</strong>自訂技能放 /Documents/Cowork/skills/&lt;name&gt;/SKILL.md，記住「50 個、1 MB、20 附件、10 MB、Mobile 不支援」。</div>

      <h2 id="sec-ch4-practice">4.4 本章實作與隨堂練習</h2>
      <div class="mini-quiz-inline" data-quiz-mod="M04"></div>
      {render_lab_guide_block("M04", 1, "Lab 4B Custom Skill 撰寫")}
      <div class="blanks-box" data-blank-chapter="ch4"></div>
      {render_mod_checkpoints("M04", "第 4 章")}
      <div class="selfcheck-box" id="selfCheckMount"></div>
    </article>

    <hr class="chapter-divider" />

    <!-- 附錄 A -->
    <article id="sec-appa" class="chapter">
      <div class="chapter-kicker">附錄 A｜Exam Trap &amp; 10s Decision</div>
      <h1>考場 10 秒情境快查與 6 大鐵律</h1>
      <p>考前練習時如果看到類似題幹描述卻猶豫該選哪個答案，點選下方情境標籤，立刻看「正確判斷」與「必刪誘答」：</p>
      <div id="wizardMount"></div>

      <h2>考前排錯 6 大鐵律</h2>
      <ol class="traps-list">{traps_html}</ol>
    </article>

    <hr class="chapter-divider" />

    <!-- 附錄 B -->
    <article id="sec-appb" class="chapter print-cheat-section">
      <div class="chapter-kicker no-print">附錄 B｜One-Page Cheat Sheet</div>
      <div class="cheat-header">
        <h1>🎯 考前 1 頁紙（23 條秒殺口訣）</h1>
        <div class="cheat-actions no-print">
          <button type="button" class="tool-btn" id="btnMaskCheat">🙈 遮罩背誦模式</button>
          <button type="button" class="tool-btn primary" id="btnPrintCheat2">🖨️ 列印 A4 單頁</button>
        </div>
      </div>
      <p class="muted no-print">進考場前 10 分鐘專用！開啟「遮罩背誦模式」後，點擊任一列即可翻開抽考自己。</p>
      <div id="cheatSheetMount"></div>
    </article>
    """


# ---------------------------------------------------------------------------
# 7. Styles & Scripts for Editorial Web Textbook
# ---------------------------------------------------------------------------
CSS_CONTENT = r"""
:root {
  --base-font-size: 19px;
  --bg: #f3f2ee;
  --paper: #fcfbf9;
  --ink: #334155;
  --ink-strong: #1e293b;
  --ink-muted: #64748b;
  --border: #e5e3dc;
  --primary: #476b8a;
  --primary-hover: #3b5a75;
  --primary-soft: #f1f5f8;
  --accent: #527366;
  --accent-soft: #f4f6f4;
  --warn-soft: #f8f6f1;
  --danger: #a34f4f;
  --danger-soft: #faf4f4;
  --success: #2f6b50;
  --success-soft: #f2f7f4;
  --indigo: #5c667a;
  --indigo-soft: #f4f5f7;
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", "Segoe UI", sans-serif;
  background: var(--bg);
  color: var(--ink);
  font-size: var(--base-font-size);
  line-height: 1.9;
}

:focus-visible {
  outline: 2.5px solid #9ab0c4;
  outline-offset: 2px;
}

code.inline-code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.86em;
  background: #f1f0ec;
  color: var(--ink-strong);
  padding: 1px 6px;
  border-radius: 5px;
  border: 1px solid #e2dfd7;
}

/* Minimal Sticky Topbar (54px) */
.topbar {
  position: sticky;
  top: 0;
  z-index: 80;
  height: 54px;
  background: rgba(252, 251, 249, 0.96);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  gap: 12px;
}

.read-progress {
  position: fixed;
  top: 54px;
  left: 0;
  width: 0%;
  height: 2px;
  background: var(--primary);
  opacity: 0.65;
  z-index: 85;
  transition: width 0.1s linear;
}

.top-left {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.btn-toc-mobile {
  display: none;
  border: 1px solid var(--border);
  background: var(--paper);
  color: var(--ink-strong);
  border-radius: 8px;
  padding: 5px 9px;
  font-size: 14px;
  cursor: pointer;
}

.brand-mark {
  background: var(--primary);
  color: #fff;
  font-weight: 800;
  font-size: 12.5px;
  padding: 4px 9px;
  border-radius: 7px;
  flex-shrink: 0;
}

.brand-name {
  font-weight: 700;
  font-size: 14.5px;
  color: var(--ink-strong);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.top-tools {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.font-ctrl {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--border);
  background: var(--paper);
  border-radius: 8px;
  overflow: hidden;
}
.font-btn {
  border: none;
  background: transparent;
  color: var(--ink-strong);
  padding: 5px 9px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
}
.font-btn:hover { background: #efede7; }
.font-btn:disabled { opacity: 0.35; cursor: not-allowed; }
.font-label {
  font-size: 12px;
  color: var(--ink-muted);
  padding: 0 5px;
  border-left: 1px solid var(--border);
  border-right: 1px solid var(--border);
  font-variant-numeric: tabular-nums;
}

.tool-btn {
  border: 1px solid var(--border);
  background: var(--paper);
  color: var(--ink-strong);
  border-radius: 8px;
  padding: 6px 12px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-family: inherit;
  transition: background 0.15s ease, border-color 0.15s ease;
}
.tool-btn:hover { background: #efede7; border-color: #d2cfc5; }
.tool-btn.primary {
  background: var(--primary);
  border-color: var(--primary);
  color: #fff;
}
.tool-btn.primary:hover { background: var(--primary-hover); }

/* Book Shell: Left TOC + Central Warm Paper */
.book-shell {
  display: flex;
  max-width: 1220px;
  margin: 0 auto;
  align-items: flex-start;
  gap: 28px;
  padding: 24px 20px 72px;
}

.toc-sidebar {
  width: 256px;
  flex-shrink: 0;
  position: sticky;
  top: 74px;
  max-height: calc(100vh - 94px);
  overflow-y: auto;
  padding-right: 8px;
}

.toc-progress-pill {
  font-size: 12.5px;
  font-weight: 700;
  color: var(--ink-strong);
  background: var(--paper);
  border: 1px solid var(--border);
  padding: 5px 10px;
  border-radius: 8px;
  margin-bottom: 12px;
}

.toc-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.toc-link {
  display: block;
  padding: 5px 10px;
  font-size: 13px;
  color: var(--ink-muted);
  text-decoration: none;
  border-left: 2px solid transparent;
  border-radius: 0 6px 6px 0;
  line-height: 1.45;
  transition: all 0.12s ease;
}
.toc-link.sub {
  padding-left: 20px;
  font-size: 12.5px;
}
.toc-link:hover { color: var(--ink-strong); background: rgba(252, 251, 249, 0.75); }
.toc-link.active {
  color: var(--primary);
  border-left-color: var(--primary);
  font-weight: 700;
  background: var(--paper);
}

/* Central Paper */
.paper {
  flex: 1;
  min-width: 0;
  max-width: 860px;
  background: var(--paper);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 46px 52px;
  box-shadow: 0 2px 16px rgba(30, 41, 59, 0.03);
}

.chapter > * { max-width: 760px; }

.chapter-kicker {
  font-size: 0.72em;
  font-weight: 800;
  color: var(--ink-muted);
  letter-spacing: 0.4px;
  text-transform: uppercase;
  margin-bottom: 6px;
}

.paper h1 {
  margin: 0 0 18px;
  font-size: 1.65em;
  line-height: 1.32;
  color: var(--ink-strong);
  font-weight: 800;
}

.paper h2 {
  margin: 34px 0 12px;
  font-size: 1.2em;
  line-height: 1.4;
  color: var(--ink-strong);
  font-weight: 800;
  padding-bottom: 6px;
  border-bottom: 1px solid var(--border);
  scroll-margin-top: 72px;
}

.paper h3, .paper h4 {
  margin: 20px 0 8px;
  font-size: 1em;
  color: var(--ink-strong);
}

.paper p { margin: 0 0 14px; }
.paper p.lead { font-size: 1.02em; color: var(--ink); }
.paper ul, .paper ol { margin: 0 0 16px; padding-left: 24px; }
.paper li { margin-bottom: 8px; }

.chapter-divider {
  border: none;
  border-top: 1.5px dashed #dcd9cf;
  margin: 44px 0;
}

/* Clean Editorial Tables */
table.book-table {
  width: 100%;
  border-collapse: collapse;
  margin: 16px 0 22px;
  font-size: 0.88em;
  line-height: 1.65;
}
table.book-table th, table.book-table td {
  padding: 10px 12px;
  text-align: left;
  vertical-align: top;
  border-bottom: 1px solid var(--border);
}
table.book-table th {
  font-weight: 800;
  color: var(--ink-strong);
  border-bottom: 2px solid #d5d2c8;
  background: #f5f4ef;
}

/* Low-Contrast Soft Callouts & Stories */
.callout {
  border-left: 3.5px solid #869eb3;
  background: var(--primary-soft);
  padding: 13px 16px;
  border-radius: 0 8px 8px 0;
  margin: 16px 0 20px;
  font-size: 0.92em;
}
.callout.callout-warn { border-left-color: #c4ae86; background: var(--warn-soft); }
.callout.callout-danger { border-left-color: #c49595; background: var(--danger-soft); }
.callout ol, .callout ul { margin: 6px 0 0; }

.story-box {
  border-left: 3.5px solid #bab4a8;
  background: #f7f6f2;
  padding: 14px 18px;
  border-radius: 0 10px 10px 0;
  margin: 16px 0 24px;
}
.story-label {
  font-size: 0.78em;
  font-weight: 800;
  color: var(--ink-muted);
  margin-bottom: 6px;
}
.story-reveal summary {
  cursor: pointer;
  font-size: 0.85em;
  font-weight: 700;
  color: var(--primary);
  margin-top: 6px;
}
.story-reveal p {
  margin: 8px 0 0;
  padding-top: 8px;
  border-top: 1px dashed #d5d2c8;
  font-size: 0.9em;
}

/* Diagrams */
.diagram-fig {
  margin: 20px 0 24px;
  padding: 14px;
  background: #faf9f6;
  border: 1px solid var(--border);
  border-radius: 10px;
}
.diagram-fig figcaption {
  text-align: center;
  font-size: 0.76em;
  color: var(--ink-muted);
  margin-top: 6px;
}

/* Inline Clickable Term Tip */
button.term-tip {
  appearance: none;
  background: none;
  border: none;
  border-bottom: 1.5px dashed #8fa6ba;
  color: var(--primary);
  font: inherit;
  font-weight: 600;
  padding: 0 1px;
  cursor: pointer;
}
button.term-tip:hover {
  background: var(--primary-soft);
  border-bottom-style: solid;
}

/* Floating Term Popover */
.term-popover {
  position: fixed;
  z-index: 120;
  width: min(360px, calc(100vw - 24px));
  background: var(--paper);
  border: 1.5px solid #cbd5df;
  border-radius: 12px;
  padding: 14px 16px;
  box-shadow: 0 10px 28px rgba(30, 41, 59, 0.14);
  font-size: 14.5px;
  line-height: 1.65;
}
.term-popover-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 6px;
}
.term-popover-title { font-weight: 800; color: var(--ink-strong); font-size: 15.5px; }
.term-popover-close {
  border: none;
  background: #efede7;
  border-radius: 6px;
  width: 24px;
  height: 24px;
  cursor: pointer;
  font-weight: 700;
}

.one-line-lead {
  background: #f4f6f4;
  border-left: 3.5px solid #95ada1;
  padding: 10px 14px;
  border-radius: 0 8px 8px 0;
  margin: 12px 0 16px;
  font-size: 0.93em;
  color: #32473d;
}
.takeaway-line {
  background: #f8f6f1;
  border-left: 3.5px solid #c5b18c;
  padding: 9px 14px;
  border-radius: 0 8px 8px 0;
  margin: 16px 0 22px;
  font-size: 0.9em;
  color: #574b38;
}

/* Inline Blanks Box inside Chapter */
.blanks-box {
  margin: 22px 0;
  padding: 18px 20px;
  background: #f7f6f2;
  border: 1px solid var(--border);
  border-radius: 12px;
}
.blanks-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  margin-bottom: 12px;
}
.blanks-head-title { font-weight: 800; font-size: 0.9em; color: var(--ink-strong); }
.word-bank {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  padding: 10px 12px;
  margin-bottom: 12px;
  background: var(--paper);
  border: 1px dashed #d5d2c8;
  border-radius: 10px;
  align-items: center;
}
.word-bank-label {
  font-size: 0.74em;
  font-weight: 700;
  color: var(--ink-muted);
  margin-right: 4px;
}
.word-chip {
  border: 1px solid #cbd5df;
  background: var(--primary-soft);
  color: var(--ink-strong);
  border-radius: 8px;
  padding: 4px 10px;
  font-size: 0.8em;
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
  transition: all 0.12s ease;
}
.word-chip:hover { background: #e3ebf2; }
.word-chip.used {
  background: #f1f0ec;
  border-color: var(--border);
  color: #9aa3ad;
}
.blank-input.is-active-slot {
  border-bottom-color: var(--primary);
  background: var(--primary-soft);
  box-shadow: 0 0 0 2px #d8e1ea;
}
.blank-row {
  padding: 8px 0;
  border-top: 1px dashed #e2dfd7;
  font-size: 0.9em;
  line-height: 2.05;
}
.blank-qnum {
  font-weight: 800;
  color: var(--primary);
  margin-right: 6px;
}
.blank-input {
  border: none;
  border-bottom: 2px solid #a8b0b8;
  background: var(--paper);
  border-radius: 5px 5px 2px 2px;
  padding: 2px 8px;
  font-size: 0.92em;
  font-weight: 700;
  font-family: inherit;
  color: var(--ink-strong);
  min-width: 100px;
  max-width: 210px;
}
.blank-input.short { min-width: 54px; max-width: 85px; text-align: center; }
.blank-input:focus { outline: none; border-bottom-color: var(--primary); background: var(--primary-soft); }
.blank-input.is-correct { border-bottom-color: var(--success); background: var(--success-soft); color: var(--success); }
.blank-input.is-wrong { border-bottom-color: var(--danger); background: var(--danger-soft); color: var(--danger); }
.btn-mini-hint {
  border: 1px solid #d5d2c8;
  background: var(--paper);
  color: var(--ink-muted);
  font-size: 12px;
  padding: 1px 6px;
  border-radius: 4px;
  cursor: pointer;
}
.ans-pill {
  font-size: 0.78em;
  font-weight: 700;
  padding: 1px 6px;
  border-radius: 5px;
  margin-left: 3px;
}
.ans-pill.ok { background: #e6efe9; color: var(--success); }
.ans-pill.ng { background: #f4e8e8; color: var(--danger); }

/* Practice & Mini Quizzes */
.practice-block {
  margin: 18px 0 22px;
  padding: 16px 18px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--paper);
}
.practice-head {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 8px;
}
.practice-head h4 { margin: 0; font-size: 0.96em; }
.practice-tag {
  font-size: 0.72em;
  font-weight: 700;
  background: var(--accent-soft);
  color: var(--accent);
  border: 1px solid #d0dcd5;
  padding: 2px 8px;
  border-radius: 99px;
}
.inline-asset-link {
  display: inline-block;
  font-size: 0.85em;
  font-weight: 700;
  color: var(--primary);
  text-decoration: none;
  margin-right: 10px;
}
.inline-asset-link:hover { text-decoration: underline; }

.track-tab-btns {
  display: flex;
  gap: 6px;
  margin-bottom: 10px;
  flex-wrap: wrap;
}
.track-tab-btn {
  border: 1px solid var(--border);
  background: #f5f4ef;
  padding: 5px 11px;
  border-radius: 8px;
  font-size: 0.8em;
  font-weight: 700;
  color: var(--ink-muted);
  cursor: pointer;
  font-family: inherit;
}
.track-tab-btn.active {
  background: var(--primary-soft);
  color: var(--primary);
  border-color: #c2d0dc;
}
.track-pane { display: none; font-size: 0.9em; }
.track-pane.active { display: block; }

.inline-chk {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 5px 4px;
  font-size: 0.88em;
  cursor: pointer;
}
.inline-chk input { margin-top: 6px; accent-color: var(--success); }

.checkpoint-strip {
  margin-top: 18px;
  padding: 14px 16px;
  background: #f4f7f5;
  border: 1px solid #d5e0d9;
  border-radius: 10px;
}
.checkpoint-title { font-weight: 800; font-size: 0.88em; color: var(--success); margin-bottom: 6px; }

.mini-quiz-inline {
  margin: 16px 0 20px;
  padding: 16px 18px;
  background: #f5f6f8;
  border: 1px solid #dfe2e8;
  border-radius: 12px;
}
.mini-q-item {
  background: var(--paper);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 11px 13px;
  margin-top: 10px;
  font-size: 0.88em;
}
.mini-fb { margin-top: 6px; font-size: 0.82em; font-weight: 700; }
.mini-fb.ok { color: var(--success); }
.mini-fb.ng { color: var(--danger); }
.mini-fb.info { color: var(--primary); }

/* Wizard & Traps */
.wiz-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 12px 0; }
.wiz-chip {
  border: 1px solid var(--border);
  background: #f5f4ef;
  padding: 6px 12px;
  border-radius: 99px;
  font-size: 0.8em;
  font-weight: 700;
  color: var(--ink);
  cursor: pointer;
  font-family: inherit;
}
.wiz-chip.active { background: var(--primary); color: #fff; border-color: var(--primary); }
.wiz-panel {
  border: 1.5px solid #cbd5df;
  background: var(--primary-soft);
  border-radius: 10px;
  padding: 14px 16px;
  font-size: 0.9em;
}
.traps-list li { margin-bottom: 12px; }
.trap-detail { font-size: 0.9em; color: var(--ink); }

/* Cheat Sheet Masking */
.cheat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}
.cheat-actions { display: flex; gap: 8px; }
.mantra-masked .mantra-cell {
  filter: blur(6px);
  user-select: none;
  cursor: pointer;
}
.mantra-masked tr.revealed .mantra-cell {
  filter: none;
  user-select: auto;
}

/* Right Slide-out Glossary Drawer */
.drawer-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(30, 41, 59, 0.25);
  z-index: 100;
}
.drawer {
  position: fixed;
  top: 0;
  right: 0;
  width: min(520px, 100vw);
  height: 100vh;
  background: var(--paper);
  z-index: 110;
  display: flex;
  flex-direction: column;
  box-shadow: -8px 0 28px rgba(30, 41, 59, 0.12);
}
.drawer-head {
  padding: 14px 18px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}
.drawer-body {
  flex: 1;
  overflow-y: auto;
  padding: 16px 18px;
}
.drawer-search {
  width: 100%;
  padding: 9px 12px;
  border: 1.5px solid var(--border);
  border-radius: 9px;
  font-size: 14.5px;
  font-family: inherit;
  background: #fff;
  margin-bottom: 10px;
}
.drawer-term-row {
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
  font-size: 14px;
}
.flashcard-box {
  border: 1.5px solid #cbd5df;
  border-radius: 14px;
  padding: 22px 20px;
  min-height: 210px;
  cursor: pointer;
  background: var(--primary-soft);
}

.hidden { display: none !important; }
.muted { color: var(--ink-muted); font-size: 0.85em; }

/* Responsive */
@media (max-width: 960px) {
  .btn-toc-mobile { display: inline-block; }
  .toc-sidebar {
    position: fixed;
    top: 54px;
    left: 0;
    height: calc(100vh - 54px);
    background: var(--paper);
    z-index: 90;
    padding: 16px;
    border-right: 1px solid var(--border);
    box-shadow: 6px 0 24px rgba(30, 41, 59, 0.1);
    transform: translateX(-105%);
    transition: transform 0.2s ease;
  }
  .toc-sidebar.open { transform: translateX(0); }
  .paper { padding: 26px 20px; }
}

/* Print Styles: Only print 1-page cheat sheet */
@media print {
  body { background: #ffffff; color: #000000; font-size: 9.5pt; line-height: 1.35; }
  .topbar, .read-progress, .toc-sidebar, .no-print, .chapter-divider,
  #sec-unit0, #sec-ch1, #sec-ch2, #sec-ch3, #sec-ch4, #sec-appa, .drawer, .drawer-backdrop, .term-popover {
    display: none !important;
  }
  .book-shell { display: block; padding: 0; margin: 0; max-width: 100%; }
  .paper { border: none; box-shadow: none; padding: 0; max-width: 100%; background: #ffffff; }
  .chapter > * { max-width: 100%; }
  #sec-appb h1 { font-size: 14pt; margin-bottom: 6px; }
  table.book-table th, table.book-table td { padding: 4px 6px; font-size: 9pt; }
  .mantra-masked .mantra-cell { filter: none !important; }
}
"""

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Exam AB-730｜互動式學員講義（電子書長文版 v2.0）</title>
  <style>
__CSS__
  </style>
</head>
<body>
  <header class="topbar">
    <div class="top-left">
      <button type="button" class="btn-toc-mobile" id="btnMobileToc" aria-label="開啟章節目錄">☰ 目錄</button>
      <span class="brand-mark">AB-730</span>
      <span class="brand-name">互動式學員講義 <span style="font-weight:400;color:#64748b;">v2.0</span></span>
    </div>
    <div class="top-tools">
      <div class="font-ctrl" role="group" aria-label="調整字體大小">
        <button type="button" class="font-btn" id="btnFontDec" title="縮小字體">A-</button>
        <span class="font-label" id="fontSizeLabel">19px</span>
        <button type="button" class="font-btn" id="btnFontInc" title="放大字體">A+</button>
      </div>
      <button type="button" class="tool-btn" id="btnOpenGlossary">📖 名詞詞典</button>
      <button type="button" class="tool-btn" id="btnPrintCheat">🖨️ 列印 1 頁紙</button>
      <a class="tool-btn primary" href="../../web-quiz-app/index.html">🚀 60 題刷題網</a>
    </div>
  </header>
  <div class="read-progress" id="readProgress"></div>

  <div class="book-shell">
    <aside class="toc-sidebar" id="tocSidebar" aria-label="講義章節目錄">
      <div class="toc-progress-pill" id="tocBlankProgress">隨堂填空：0 / 67</div>
      <ul class="toc-list" id="tocList">
        <li><a class="toc-link" href="#sec-unit0">序章｜閱讀前先懂的 4 件事</a></li>
        <li><a class="toc-link sub" href="#sec-unit0-rules">考試規格與兩條鐵律</a></li>
        <li><a class="toc-link sub" href="#sec-unit0-campus">企業 vs. 校園對照</a></li>
        <li><a class="toc-link" href="#sec-ch1">第 1 章｜AI 基礎與資料保護</a></li>
        <li><a class="toc-link sub" href="#sec-ch1-grounding">1.1 雙重接地與三大上下文</a></li>
        <li><a class="toc-link sub" href="#sec-ch1-experiences">1.2 四大介面與免費/付費</a></li>
        <li><a class="toc-link sub" href="#sec-ch1-rai">1.3 負責任 AI 與 EDP 三把鎖</a></li>
        <li><a class="toc-link sub" href="#sec-ch1-practice">1.4 本章實作與填空</a></li>
        <li><a class="toc-link" href="#sec-ch2">第 2 章｜提示詞與 Notebooks</a></li>
        <li><a class="toc-link sub" href="#sec-ch2-prompt">2.1 GCSE 與模型選擇</a></li>
        <li><a class="toc-link sub" href="#sec-ch2-tools">2.2 / 參照・Prompt Lab・排程</a></li>
        <li><a class="toc-link sub" href="#sec-ch2-memory">2.3 Memory 與暫時對話</a></li>
        <li><a class="toc-link sub" href="#sec-ch2-notebooks">2.4 Notebooks 四大陷阱</a></li>
        <li><a class="toc-link sub" href="#sec-ch2-practice">2.5 本章實作與填空</a></li>
        <li><a class="toc-link" href="#sec-ch3">第 3 章｜連接器・App・會議</a></li>
        <li><a class="toc-link sub" href="#sec-ch3-connectors">3.1 Synced vs. Federated</a></li>
        <li><a class="toc-link sub" href="#sec-ch3-apps">3.2 Excel 反灰三查與 Outlook</a></li>
        <li><a class="toc-link sub" href="#sec-ch3-meetings">3.3 會議三工具與 Pages</a></li>
        <li><a class="toc-link sub" href="#sec-ch3-practice">3.4 本章實作與填空</a></li>
        <li><a class="toc-link" href="#sec-ch4">第 4 章｜預建代理與 Cowork</a></li>
        <li><a class="toc-link sub" href="#sec-ch4-agents">4.1 五大預建與自訂代理</a></li>
        <li><a class="toc-link sub" href="#sec-ch4-cowork">4.2 Cowork 安全控制機制</a></li>
        <li><a class="toc-link sub" href="#sec-ch4-skills">4.3 Skills 自訂技能規格</a></li>
        <li><a class="toc-link sub" href="#sec-ch4-practice">4.4 實作・填空・自我檢核</a></li>
        <li><a class="toc-link" href="#sec-appa">附錄 A｜10 秒情境快查與鐵律</a></li>
        <li><a class="toc-link" href="#sec-appb">附錄 B｜🎯 考前 1 頁紙</a></li>
      </ul>
      <div style="margin-top:16px;padding-top:12px;border-top:1px solid #e5e3dc;font-size:12px;">
        <a href="https://aka.ms/examdemo" target="_blank" rel="noopener noreferrer" style="color:var(--primary);text-decoration:none;font-weight:700;">🖥️ 官方 Exam Sandbox →</a>
      </div>
    </aside>

    <main class="paper">
__BOOK_HTML__
    </main>
  </div>

  <!-- Inline Term Popover -->
  <div class="term-popover hidden" id="termPopover" role="dialog" aria-label="名詞白話解釋">
    <div class="term-popover-head">
      <div class="term-popover-title" id="tpTitle"></div>
      <button type="button" class="term-popover-close" id="tpClose" aria-label="關閉">×</button>
    </div>
    <div id="tpBody"></div>
  </div>

  <!-- Slide-out Glossary Drawer -->
  <div class="drawer-backdrop hidden" id="drawerBackdrop"></div>
  <aside class="drawer hidden" id="glossaryDrawer" role="dialog" aria-label="雙語白話詞典抽屜">
    <div class="drawer-head">
      <div>
        <strong style="font-size:16px;">📖 零基礎雙語白話詞典</strong>
        <div class="muted" style="font-size:12px;" id="drawerMasterStat">已熟記：0 / 94</div>
      </div>
      <div style="display:flex;gap:6px;">
        <button type="button" class="tool-btn" id="btnDrawerMode">🃏 閃卡</button>
        <button type="button" class="tool-btn" id="btnCloseGlossary">關閉</button>
      </div>
    </div>
    <div class="drawer-body">
      <input type="search" class="drawer-search" id="drawerSearch" placeholder="搜英文、中文、校園比喻或考題觸發字..." />
      <div class="wiz-chips" id="drawerZones" style="margin-top:0;"></div>
      <div id="drawerContent"></div>
    </div>
  </aside>

  <script id="handout-data" type="application/json">__HANDOUT_JSON__</script>
  <script>
__JS__
  </script>
</body>
</html>
"""

JS_CONTENT = r"""
(function () {
  "use strict";

  const STORAGE_KEY = "ab730_textbook_v2";
  const DATA = JSON.parse(document.getElementById("handout-data").textContent);

  const FONT_STEPS = [17, 19, 21, 23];
  const defaultState = {
    fontSize: 19,
    blanks: {},
    blankTapMode: true,
    selfChecks: {},
    modChecks: {},
    labChecklists: {},
    labQuizAnswers: {},
    masteredTerms: {},
    cheatMasked: false,
    wizardActiveId: DATA.extras.wizardScenarios[0].id
  };

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return structuredClone(defaultState);
      return Object.assign(structuredClone(defaultState), JSON.parse(raw));
    } catch (_) {
      return structuredClone(defaultState);
    }
  }

  let state = loadState();
  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
  }

  function applyFontSize() {
    const idx = FONT_STEPS.indexOf(state.fontSize);
    const size = idx === -1 ? 19 : state.fontSize;
    state.fontSize = size;
    document.documentElement.style.setProperty("--base-font-size", size + "px");
    document.getElementById("fontSizeLabel").textContent = size + "px";
    document.getElementById("btnFontDec").disabled = size <= FONT_STEPS[0];
    document.getElementById("btnFontInc").disabled = size >= FONT_STEPS[FONT_STEPS.length - 1];
  }
  applyFontSize();

  document.getElementById("btnFontDec").addEventListener("click", () => {
    const idx = FONT_STEPS.indexOf(state.fontSize);
    if (idx > 0) {
      state.fontSize = FONT_STEPS[idx - 1];
      saveState();
      applyFontSize();
    }
  });
  document.getElementById("btnFontInc").addEventListener("click", () => {
    const idx = FONT_STEPS.indexOf(state.fontSize);
    if (idx < FONT_STEPS.length - 1) {
      state.fontSize = FONT_STEPS[idx + 1];
      saveState();
      applyFontSize();
    }
  });

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderMdInline(text) {
    if (!text) return "";
    const pattern = /(`[^`]+`|\[[^\]]+\]\([^)]+\))/g;
    let out = "";
    let last = 0;
    let m;
    while ((m = pattern.exec(text)) !== null) {
      out += formatSimple(text.slice(last, m.index));
      const tok = m[0];
      if (tok.startsWith("`")) {
        out += '<code class="inline-code">' + escapeHtml(tok.slice(1, -1)) + "</code>";
      } else {
        const ml = tok.match(/^\[([^\]]+)\]\(([^)]+)\)$/);
        if (ml) {
          out += `<a href="${escapeHtml(ml[2])}" target="_blank" rel="noopener noreferrer">${formatSimple(ml[1])}</a>`;
        } else {
          out += escapeHtml(tok);
        }
      }
      last = pattern.lastIndex;
    }
    out += formatSimple(text.slice(last));
    return out;
  }

  function formatSimple(plain) {
    return escapeHtml(plain)
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\*([^*]+)\*/g, "<em>$1</em>");
  }

  function normalizeAns(str) {
    return String(str || "")
      .trim()
      .replace(/[\u3000\s]+/g, " ")
      .replace(/[–—]/g, "-")
      .replace(/^[`"'「『]+|[`"'」』]+$/g, "")
      .toLowerCase();
  }

  function isBlankCorrect(blankObj, val) {
    const u = normalizeAns(val);
    if (!u) return false;
    return blankObj.aliases.some((a) => normalizeAns(a) === u);
  }

  // -------------------------------------------------------------------------
  // 1. Scroll Progress & Scroll-Spy TOC
  // -------------------------------------------------------------------------
  const tocSidebar = document.getElementById("tocSidebar");
  const tocLinks = Array.from(document.querySelectorAll(".toc-link"));
  const sections = tocLinks
    .map((lnk) => document.querySelector(lnk.getAttribute("href")))
    .filter(Boolean);

  function updateScroll() {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docH = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docH > 0 ? Math.min(100, Math.max(0, (scrollTop / docH) * 100)) : 0;
    document.getElementById("readProgress").style.width = pct.toFixed(1) + "%";

    let currentId = sections[0] ? sections[0].id : "";
    for (const sec of sections) {
      if (sec.getBoundingClientRect().top <= 110) currentId = sec.id;
    }
    tocLinks.forEach((lnk) => {
      lnk.classList.toggle("active", lnk.getAttribute("href") === "#" + currentId);
    });
  }

  window.addEventListener("scroll", updateScroll, { passive: true });
  updateScroll();

  document.getElementById("btnMobileToc").addEventListener("click", () => {
    tocSidebar.classList.toggle("open");
  });
  tocLinks.forEach((lnk) => {
    lnk.addEventListener("click", () => tocSidebar.classList.remove("open"));
  });

  // -------------------------------------------------------------------------
  // 2. Inline Term Popover
  // -------------------------------------------------------------------------
  const termMap = Object.fromEntries(DATA.glossary.terms.map((t) => [t.id, t]));
  const popover = document.getElementById("termPopover");

  function openTermPopover(termId, anchorEl) {
    const t = termMap[termId];
    if (!t) return;
    document.getElementById("tpTitle").innerHTML = `${renderMdInline(t.en)} <span style="font-weight:500;color:#526071;">（${escapeHtml(t.zh)}）</span>`;
    document.getElementById("tpBody").innerHTML = `
      <div style="margin-bottom:6px;"><strong>🏫 校園比喻：</strong>${renderMdInline(t.analogy)}</div>
      <div><strong>🎯 考題提示：</strong>${renderMdInline(t.tip)}</div>
    `;
    popover.classList.remove("hidden");
    const rect = anchorEl.getBoundingClientRect();
    const top = Math.min(window.innerHeight - 200, Math.max(62, rect.bottom + 8));
    const left = Math.min(window.innerWidth - 355, Math.max(12, rect.left));
    popover.style.top = top + "px";
    popover.style.left = left + "px";
  }

  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".term-tip");
    if (btn) {
      e.stopPropagation();
      openTermPopover(btn.dataset.term, btn);
      return;
    }
    if (!popover.contains(e.target)) {
      popover.classList.add("hidden");
    }
  });
  document.getElementById("tpClose").addEventListener("click", () => popover.classList.add("hidden"));

  // -------------------------------------------------------------------------
  // 3. Chapter-Embedded Blanks (67 Blanks)
  // -------------------------------------------------------------------------
  const allBlanksList = [];
  Object.values(DATA.handbook.byChapter).forEach((qlist) => {
    qlist.forEach((it) => it.segments.forEach((s) => { if (s.type === "blank") allBlanksList.push(s); }));
  });
  const blankMap = Object.fromEntries(allBlanksList.map((b) => [b.id, b]));

  function updateBlankProgress() {
    const done = allBlanksList.filter((b) => isBlankCorrect(b, state.blanks[b.id] || "")).length;
    document.getElementById("tocBlankProgress").textContent = `隨堂填空：${done} / ${allBlanksList.length}`;
  }

  const chapterShowAns = {};
  const chapterGraded = {};
  const activeBlankByChapter = {};

  function getChapterWordBank(chId, items) {
    const unique = [];
    const seen = new Set();
    items.forEach((it) => {
      it.segments.forEach((seg) => {
        if (seg.type === "blank" && !seen.has(seg.answer)) {
          seen.add(seg.answer);
          unique.push(seg.answer);
        }
      });
    });
    return unique
      .map((word, idx) => ({
        word,
        score: ((idx * 37 + chId.charCodeAt(0) * 13 + word.length * 19) % 97)
      }))
      .sort((a, b) => a.score - b.score)
      .map((x) => x.word);
  }

  function renderChapterBlanks(chId) {
    const mount = document.querySelector(`[data-blank-chapter="${chId}"]`);
    if (!mount) return;
    const items = DATA.handbook.byChapter[chId] || [];
    const showAns = !!chapterShowAns[chId];
    const graded = !!chapterGraded[chId];

    const chBlankSegs = [];
    items.forEach((it) => it.segments.forEach((s) => { if (s.type === "blank") chBlankSegs.push(s); }));
    if (!activeBlankByChapter[chId] || !chBlankSegs.some((s) => s.id === activeBlankByChapter[chId])) {
      const firstOpen = chBlankSegs.find((s) => !isBlankCorrect(s, state.blanks[s.id] || "")) || chBlankSegs[0];
      activeBlankByChapter[chId] = firstOpen ? firstOpen.id : null;
    }

    let wordBankHtml = "";
    if (state.blankTapMode) {
      const bankWords = getChapterWordBank(chId, items);
      const chips = bankWords
        .map((w) => {
          const allUsed = chBlankSegs
            .filter((s) => s.answer === w)
            .every((s) => isBlankCorrect(s, state.blanks[s.id] || ""));
          return `<button type="button" class="word-chip ${allUsed ? "used" : ""}" data-word="${escapeHtml(w)}">${escapeHtml(w)}</button>`;
        })
        .join("");
      wordBankHtml = `<div class="word-bank"><span class="word-bank-label">👇 點空格再點字卡填入：</span>${chips}</div>`;
    }

    const rowsHtml = items
      .map((item) => {
        const segsHtml = item.segments
          .map((seg) => {
            if (seg.type === "text") return renderMdInline(seg.text);
            const val = state.blanks[seg.id] || "";
            const ok = isBlankCorrect(seg, val);
            const hasVal = val.trim().length > 0;
            let cls = "blank-input";
            if (seg.answer.length <= 4) cls += " short";
            if (hasVal && ok) cls += " is-correct";
            else if (hasVal && graded && !ok) cls += " is-wrong";
            if (state.blankTapMode && activeBlankByChapter[chId] === seg.id && !ok) cls += " is-active-slot";

            const tag = /^\d+$/.test(seg.id) ? `(${seg.id})` : "";
            const pill = showAns
              ? `<span class="ans-pill ok">${escapeHtml(seg.answer)}</span>`
              : hasVal && ok
                ? `<span class="ans-pill ok">✓</span>`
                : graded && hasVal && !ok
                  ? `<span class="ans-pill ng">✗ ${escapeHtml(seg.answer)}</span>`
                  : "";

            return `<span style="display:inline-flex;align-items:center;gap:3px;">
              <input class="${cls}" type="text" data-blank="${escapeHtml(seg.id)}" value="${escapeHtml(val)}" placeholder="${tag || "..."}" aria-label="填空 ${escapeHtml(seg.id)}" />
              <button type="button" class="btn-mini-hint" data-hint="${escapeHtml(seg.id)}">?</button>
              ${pill}
            </span>`;
          })
          .join("");
        return `<div class="blank-row"><span class="blank-qnum">${item.num}.</span>${segsHtml}</div>`;
      })
      .join("");

    mount.innerHTML = `
      <div class="blanks-head">
        <span class="blanks-head-title">✏️ 本章隨堂填空筆記（答對自動亮綠）</span>
        <div style="display:flex;gap:6px;flex-wrap:wrap;">
          <button type="button" class="tool-btn" data-toggle-tap="${chId}">${state.blankTapMode ? "⌨️ 改用手打" : "🃏 字卡點選"}</button>
          <button type="button" class="tool-btn" data-grade="${chId}">批改本章</button>
          <button type="button" class="tool-btn" data-toggle-ans="${chId}">${showAns ? "隱藏解答" : "顯示解答"}</button>
        </div>
      </div>
      ${wordBankHtml}
      ${rowsHtml}
    `;

    mount.querySelectorAll("[data-blank]").forEach((inp) => {
      inp.addEventListener("focus", () => {
        activeBlankByChapter[chId] = inp.dataset.blank;
        mount.querySelectorAll(".blank-input").forEach((el) => el.classList.remove("is-active-slot"));
        if (state.blankTapMode && !isBlankCorrect(blankMap[inp.dataset.blank], inp.value)) {
          inp.classList.add("is-active-slot");
        }
      });
      inp.addEventListener("input", () => {
        const bid = inp.dataset.blank;
        state.blanks[bid] = inp.value;
        saveState();
        const ok = isBlankCorrect(blankMap[bid], inp.value);
        inp.classList.toggle("is-correct", ok);
        inp.classList.remove("is-wrong");
        updateBlankProgress();
      });
    });

    mount.querySelectorAll("[data-word]").forEach((chip) => {
      chip.addEventListener("click", () => {
        let targetId = activeBlankByChapter[chId];
        if (!targetId || isBlankCorrect(blankMap[targetId], state.blanks[targetId] || "")) {
          const nextOpen = chBlankSegs.find((s) => !isBlankCorrect(s, state.blanks[s.id] || ""));
          targetId = nextOpen ? nextOpen.id : (chBlankSegs[0] ? chBlankSegs[0].id : null);
        }
        if (!targetId) return;
        state.blanks[targetId] = chip.dataset.word;
        saveState();
        const nextUnsolved = chBlankSegs.find((s) => s.id !== targetId && !isBlankCorrect(s, state.blanks[s.id] || ""));
        activeBlankByChapter[chId] = nextUnsolved ? nextUnsolved.id : targetId;
        chapterGraded[chId] = true;
        renderChapterBlanks(chId);
        updateBlankProgress();
      });
    });

    mount.querySelector(`[data-toggle-tap="${chId}"]`).addEventListener("click", () => {
      state.blankTapMode = !state.blankTapMode;
      saveState();
      ["unit0", "ch1", "ch2", "ch3", "ch4"].forEach(renderChapterBlanks);
    });

    mount.querySelectorAll("[data-hint]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const b = blankMap[btn.dataset.hint];
        if (b) btn.textContent = b.hint;
      });
    });

    mount.querySelector(`[data-grade="${chId}"]`).addEventListener("click", () => {
      chapterGraded[chId] = true;
      renderChapterBlanks(chId);
    });
    mount.querySelector(`[data-toggle-ans="${chId}"]`).addEventListener("click", () => {
      chapterShowAns[chId] = !chapterShowAns[chId];
      renderChapterBlanks(chId);
    });
  }

  ["unit0", "ch1", "ch2", "ch3", "ch4"].forEach(renderChapterBlanks);
  updateBlankProgress();

  // -------------------------------------------------------------------------
  // 4. Inline Lab Mini-Quizzes, Track Tabs & Checklists
  // -------------------------------------------------------------------------
  function renderMiniQuiz(modId) {
    const mount = document.querySelector(`[data-quiz-mod="${modId}"]`);
    if (!mount) return;
    const game = DATA.extras.labGames[modId];
    if (!game) return;

    if (modId === "M01") {
      mount.innerHTML = `<strong>🎮 隨堂小練：為這 4 個需求選對體驗模式</strong>` +
        game.items.map((it) => {
          const val = state.labQuizAnswers[it.id] || "";
          const fb = val
            ? val === it.answer
              ? `<div class="mini-fb ok">✓ 答對了！${escapeHtml(it.explain)}</div>`
              : `<div class="mini-fb ng">✗ 再試試看：${escapeHtml(it.explain)}</div>`
            : "";
          return `<div class="mini-q-item">
            <div style="margin-bottom:6px;">${escapeHtml(it.prompt)}</div>
            <select data-qsel="${it.id}" style="padding:5px 9px;border-radius:7px;border:1px solid #cbd5e1;font-family:inherit;">
              <option value="">-- 請選擇 --</option>
              ${game.options.map((op) => `<option value="${escapeHtml(op)}" ${val === op ? "selected" : ""}>${escapeHtml(op)}</option>`).join("")}
            </select>${fb}
          </div>`;
        }).join("");
    } else if (modId === "M02") {
      mount.innerHTML = `<strong>🎮 Lab 2B｜O / X 權限與隱私診斷（點選判斷）</strong>` +
        game.items.map((it) => {
          const val = state.labQuizAnswers[it.id] || "";
          const fb = val
            ? val === it.answer
              ? `<div class="mini-fb ok">✓ ${escapeHtml(it.explain)}</div>`
              : `<div class="mini-fb ng">✗ ${escapeHtml(it.explain)}</div>`
            : "";
          return `<div class="mini-q-item">
            <div style="margin-bottom:6px;">${escapeHtml(it.prompt)}</div>
            <button type="button" class="tool-btn ${val === "O" ? "primary" : ""}" data-qbtn="${it.id}" data-val="O">⭕ O</button>
            <button type="button" class="tool-btn ${val === "X" ? "primary" : ""}" data-qbtn="${it.id}" data-val="X">❌ X</button>
            ${fb}
          </div>`;
        }).join("");
    } else if (modId === "M03") {
      mount.innerHTML = `<strong>🎮 Lab 3A｜企業 IT 急診室（點擊翻牌看診斷）</strong>` +
        game.items.map((it) => {
          const rev = !!state.labQuizAnswers[it.id];
          return `<div class="mini-q-item">
            <div style="margin-bottom:6px;">${escapeHtml(it.prompt)}</div>
            <button type="button" class="tool-btn" data-qflip="${it.id}">${rev ? "🙈 收合診斷" : "🔍 看診斷解析"}</button>
            ${rev ? `<div class="mini-fb info">${escapeHtml(it.answer)}</div>` : ""}
          </div>`;
        }).join("");
    } else if (modId === "M04") {
      mount.innerHTML = `<strong>🎮 Lab 4A｜五大代理點將 ＋ Cowork 安全處置</strong>` +
        game.agentItems.map((it) => {
          const val = state.labQuizAnswers[it.id] || "";
          const fb = val
            ? val === it.answer
              ? `<div class="mini-fb ok">✓ ${escapeHtml(it.explain)}</div>`
              : `<div class="mini-fb ng">✗ ${escapeHtml(it.explain)}</div>`
            : "";
          return `<div class="mini-q-item">
            <div style="margin-bottom:6px;">${escapeHtml(it.prompt)}</div>
            <select data-qsel="${it.id}" style="padding:5px 9px;border-radius:7px;border:1px solid #cbd5e1;font-family:inherit;">
              <option value="">-- 選擇預建代理 --</option>
              ${game.agentOptions.map((op) => `<option value="${escapeHtml(op)}" ${val === op ? "selected" : ""}>${escapeHtml(op)}</option>`).join("")}
            </select>${fb}
          </div>`;
        }).join("") +
        game.safetyItems.map((it) => {
          const val = state.labQuizAnswers[it.id] || "";
          const fb = val
            ? val === it.answer
              ? `<div class="mini-fb ok">✓ ${escapeHtml(it.explain)}</div>`
              : `<div class="mini-fb ng">✗ ${escapeHtml(it.explain)}</div>`
            : "";
          return `<div class="mini-q-item">
            <div style="margin-bottom:6px;">${escapeHtml(it.prompt)}</div>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              ${it.options.map((op) => `<button type="button" class="tool-btn ${val === op ? "primary" : ""}" data-qbtn="${it.id}" data-val="${escapeHtml(op)}">${escapeHtml(op)}</button>`).join("")}
            </div>${fb}
          </div>`;
        }).join("");
    }

    mount.querySelectorAll("[data-qsel]").forEach((sel) => {
      sel.addEventListener("change", () => {
        state.labQuizAnswers[sel.dataset.qsel] = sel.value;
        saveState();
        renderMiniQuiz(modId);
      });
    });
    mount.querySelectorAll("[data-qbtn]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.labQuizAnswers[btn.dataset.qbtn] = btn.dataset.val;
        saveState();
        renderMiniQuiz(modId);
      });
    });
    mount.querySelectorAll("[data-qflip]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.qflip;
        state.labQuizAnswers[id] = !state.labQuizAnswers[id];
        saveState();
        renderMiniQuiz(modId);
      });
    });
  }

  ["M01", "M02", "M03", "M04"].forEach(renderMiniQuiz);

  // Track A/B tabs inside Labs
  document.querySelectorAll(".track-tabs").forEach((grp) => {
    grp.querySelectorAll(".track-tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.dataset.show;
        grp.querySelectorAll(".track-tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
        grp.querySelectorAll(".track-pane").forEach((p) => p.classList.toggle("active", p.dataset.pane === target));
      });
    });
  });

  // Lab & Module Checklists persistence
  document.querySelectorAll("[data-labchk]").forEach((chk) => {
    chk.checked = !!state.labChecklists[chk.dataset.labchk];
    chk.addEventListener("change", () => {
      state.labChecklists[chk.dataset.labchk] = chk.checked;
      saveState();
    });
  });
  document.querySelectorAll("[data-modchk]").forEach((chk) => {
    chk.checked = !!state.modChecks[chk.dataset.modchk];
    chk.addEventListener("change", () => {
      state.modChecks[chk.dataset.modchk] = chk.checked;
      saveState();
    });
  });

  // 8 Global Self-Checks
  const selfMount = document.getElementById("selfCheckMount");
  selfMount.innerHTML = `<div class="checkpoint-strip" style="background:#eff6ff;border-color:#bfdbfe;">
    <div class="checkpoint-title" style="color:#1d4ed8;">✅ 全課程 8 項核心自我檢核</div>
    ${DATA.handbook.selfChecks.map((txt, idx) => {
      const checked = !!state.selfChecks[String(idx)];
      return `<label class="inline-chk"><input type="checkbox" data-selfchk="${idx}" ${checked ? "checked" : ""}><span>${renderMdInline(txt)}</span></label>`;
    }).join("")}
  </div>`;
  selfMount.querySelectorAll("[data-selfchk]").forEach((chk) => {
    chk.addEventListener("change", () => {
      state.selfChecks[chk.dataset.selfchk] = chk.checked;
      saveState();
    });
  });

  // -------------------------------------------------------------------------
  // 5. Appendix A Wizard & Appendix B Cheat Sheet
  // -------------------------------------------------------------------------
  function renderWizard() {
    const mount = document.getElementById("wizardMount");
    const list = DATA.extras.wizardScenarios;
    const active = list.find((s) => s.id === state.wizardActiveId) || list[0];
    mount.innerHTML = `
      <div class="wiz-chips">
        ${list.map((s) => `<button type="button" class="wiz-chip ${s.id === active.id ? "active" : ""}" data-wiz="${s.id}">${escapeHtml(s.label)}</button>`).join("")}
      </div>
      <div class="wiz-panel">
        <div style="font-size:12.5px;font-weight:800;color:var(--indigo);margin-bottom:4px;">🔍 題幹關鍵線索：${escapeHtml(active.trigger)}</div>
        <div style="margin-bottom:6px;"><strong>✅ 正確判斷：</strong>${escapeHtml(active.solution)}</div>
        <div style="color:var(--danger);font-weight:600;font-size:13.5px;">🚫 必刪誘答：${escapeHtml(active.avoid)}</div>
      </div>
    `;
    mount.querySelectorAll("[data-wiz]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.wizardActiveId = btn.dataset.wiz;
        saveState();
        renderWizard();
      });
    });
  }
  renderWizard();

  function renderCheatSheet() {
    const mount = document.getElementById("cheatSheetMount");
    mount.classList.toggle("mantra-masked", state.cheatMasked);
    document.getElementById("btnMaskCheat").textContent = state.cheatMasked ? "👁️ 顯示全部口訣" : "🙈 遮罩背誦模式";
    mount.innerHTML = `
      <table class="book-table">
        <thead><tr><th style="width:140px;">主題</th><th>秒殺口訣${state.cheatMasked ? "（點擊單列翻開）" : ""}</th></tr></thead>
        <tbody>
          ${DATA.handbook.cheatSheet.map((r) => `<tr><td><strong>${renderMdInline(r.topic)}</strong></td><td class="mantra-cell">${renderMdInline(r.mantra)}</td></tr>`).join("")}
        </tbody>
      </table>
    `;
    mount.querySelectorAll("tbody tr").forEach((tr) => {
      tr.addEventListener("click", () => {
        if (state.cheatMasked) tr.classList.toggle("revealed");
      });
    });
  }
  renderCheatSheet();

  document.getElementById("btnMaskCheat").addEventListener("click", () => {
    state.cheatMasked = !state.cheatMasked;
    saveState();
    renderCheatSheet();
  });
  document.getElementById("btnPrintCheat").addEventListener("click", () => window.print());
  document.getElementById("btnPrintCheat2").addEventListener("click", () => window.print());

  // -------------------------------------------------------------------------
  // 6. Slide-Out Glossary Drawer + Flashcards
  // -------------------------------------------------------------------------
  let drawerZone = "ALL";
  let drawerFlashcard = false;
  let fcIdx = 0;
  let fcFlipped = false;

  const drawer = document.getElementById("glossaryDrawer");
  const backdrop = document.getElementById("drawerBackdrop");

  function toggleDrawer(open) {
    drawer.classList.toggle("hidden", !open);
    backdrop.classList.toggle("hidden", !open);
    if (open) renderDrawer();
  }

  document.getElementById("btnOpenGlossary").addEventListener("click", () => toggleDrawer(true));
  document.getElementById("btnCloseGlossary").addEventListener("click", () => toggleDrawer(false));
  backdrop.addEventListener("click", () => toggleDrawer(false));

  document.getElementById("btnDrawerMode").addEventListener("click", () => {
    drawerFlashcard = !drawerFlashcard;
    fcFlipped = false;
    document.getElementById("btnDrawerMode").textContent = drawerFlashcard ? "📋 列表" : "🃏 閃卡";
    renderDrawer();
  });
  document.getElementById("drawerSearch").addEventListener("input", () => {
    fcIdx = 0;
    renderDrawer();
  });

  function renderDrawer() {
    const totalDict = DATA.glossary.terms.length + DATA.glossary.triggers.length;
    const mastered = Object.values(state.masteredTerms).filter(Boolean).length;
    document.getElementById("drawerMasterStat").textContent = `已熟記：${mastered} / ${totalDict}`;

    const zones = [{ id: "ALL", label: "全部" }, ...DATA.glossary.zones.map((z) => ({ id: z.id, label: z.id + "區" })), { id: "I", label: "I區觸發字" }];
    const zBar = document.getElementById("drawerZones");
    zBar.innerHTML = zones.map((z) => `<button type="button" class="wiz-chip ${drawerZone === z.id ? "active" : ""}" data-dz="${z.id}">${z.label}</button>`).join("");
    zBar.querySelectorAll("[data-dz]").forEach((b) => {
      b.addEventListener("click", () => {
        drawerZone = b.dataset.dz;
        fcIdx = 0;
        fcFlipped = false;
        renderDrawer();
      });
    });

    const q = (document.getElementById("drawerSearch").value || "").trim().toLowerCase();
    const cards = [];
    if (drawerZone === "ALL" || (drawerZone >= "A" && drawerZone <= "H")) {
      DATA.glossary.terms.forEach((t) => {
        if (drawerZone !== "ALL" && t.zone !== drawerZone) return;
        if (q && !`${t.id} ${t.en} ${t.zh} ${t.analogy} ${t.tip}`.toLowerCase().includes(q)) return;
        cards.push({ key: t.id, id: t.id, en: t.en, zh: t.zh, analogy: t.analogy, tip: t.tip });
      });
    }
    if (drawerZone === "ALL" || drawerZone === "I") {
      DATA.glossary.triggers.forEach((tr, idx) => {
        if (q && !`${tr.en} ${tr.zh} ${tr.hint}`.toLowerCase().includes(q)) return;
        cards.push({ key: `I-${idx}`, id: `I${idx + 1}`, en: tr.en, zh: tr.zh, analogy: "考題英文觸發字", tip: tr.hint });
      });
    }

    const content = document.getElementById("drawerContent");
    if (!cards.length) {
      content.innerHTML = `<p class="muted">找不到符合「${escapeHtml(q)}」的詞條。</p>`;
      return;
    }

    if (drawerFlashcard) {
      if (fcIdx >= cards.length) fcIdx = 0;
      const c = cards[fcIdx];
      const isM = !!state.masteredTerms[c.key];
      content.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
          <span class="muted">第 ${fcIdx + 1} / ${cards.length} 張</span>
          <button type="button" class="tool-btn ${isM ? "primary" : ""}" id="btnFcMaster">${isM ? "✅ 已熟記" : "☆ 標記熟記"}</button>
        </div>
        <div class="flashcard-box" id="drawerFcBox">
          <div style="font-size:12px;font-weight:700;color:var(--primary);margin-bottom:6px;">${escapeHtml(c.id)}</div>
          <div style="font-size:20px;font-weight:800;color:var(--ink-strong);">${renderMdInline(c.en)}</div>
          <div style="font-size:15px;color:var(--ink-muted);margin-bottom:10px;">${renderMdInline(c.zh)}</div>
          ${fcFlipped
            ? `<div style="border-top:1px dashed #cbd5e1;padding-top:10px;font-size:13.5px;">
                <div style="margin-bottom:6px;"><strong>🏫 比喻：</strong>${renderMdInline(c.analogy)}</div>
                <div><strong>🎯 考點：</strong>${renderMdInline(c.tip)}</div>
              </div>`
            : `<div class="muted" style="font-size:12.5px;margin-top:16px;">👆 點擊卡片翻面看解答</div>`}
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:10px;">
          <button type="button" class="tool-btn" id="btnFcPrev">← 上一張</button>
          <button type="button" class="tool-btn" id="btnFcNext">下一張 →</button>
        </div>
      `;
      document.getElementById("drawerFcBox").addEventListener("click", () => { fcFlipped = !fcFlipped; renderDrawer(); });
      document.getElementById("btnFcPrev").addEventListener("click", () => { fcIdx = (fcIdx - 1 + cards.length) % cards.length; fcFlipped = false; renderDrawer(); });
      document.getElementById("btnFcNext").addEventListener("click", () => { fcIdx = (fcIdx + 1) % cards.length; fcFlipped = false; renderDrawer(); });
      document.getElementById("btnFcMaster").addEventListener("click", () => {
        state.masteredTerms[c.key] = !isM;
        saveState();
        renderDrawer();
      });
      return;
    }

    content.innerHTML = cards.map((c) => {
      const isM = !!state.masteredTerms[c.key];
      return `<div class="drawer-term-row">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
          <div><strong>${escapeHtml(c.id)}｜${renderMdInline(c.en)}</strong>（${renderMdInline(c.zh)}）</div>
          <button type="button" class="tool-btn" style="padding:2px 8px;font-size:12px;" data-dm="${escapeHtml(c.key)}">${isM ? "✅" : "☆"}</button>
        </div>
        <div class="muted" style="font-size:13px;margin-top:3px;">🏫 ${renderMdInline(c.analogy)}</div>
        <div style="font-size:13px;margin-top:2px;">🎯 ${renderMdInline(c.tip)}</div>
      </div>`;
    }).join("");

    content.querySelectorAll("[data-dm]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const k = btn.dataset.dm;
        state.masteredTerms[k] = !state.masteredTerms[k];
        saveState();
        renderDrawer();
      });
    });
  }
})();
"""


# ---------------------------------------------------------------------------
# 8. Build & Verify Entrypoint
# ---------------------------------------------------------------------------
def assemble_data() -> dict[str, Any]:
    return {
        "glossary": parse_glossary(),
        "handbook": parse_handbook(),
        "traps": parse_traps(),
        "extras": build_extras(),
    }


def build_html() -> Path:
    glossary = parse_glossary()
    handbook = parse_handbook()
    module_labs = parse_module_labs()
    traps = parse_traps()
    extras = build_extras()

    data = {
        "glossary": glossary,
        "handbook": handbook,
        "extras": extras,
    }
    json_str = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    book_html = build_book_html(glossary, module_labs, traps)

    html = (
        HTML_TEMPLATE.replace("__CSS__", CSS_CONTENT.strip())
        .replace("__BOOK_HTML__", book_html.strip())
        .replace("__HANDOUT_JSON__", json_str)
        .replace("__JS__", JS_CONTENT.strip())
    )
    OUTPUT_HTML.write_text(html, encoding="utf-8")
    return OUTPUT_HTML


def run_checks() -> int:
    issues: list[str] = []

    if not OUTPUT_HTML.exists():
        print(f"[FAIL] 找不到輸出檔：{OUTPUT_HTML}")
        return 1

    html = OUTPUT_HTML.read_text(encoding="utf-8")

    # 1. Forbidden strings (instructor cues & answer workbooks)
    for bad in FORBIDDEN_STUDENT_STRINGS:
        if bad in html:
            issues.append(f"學員發放邊界或文體違規：HTML 中出現禁用字串「{bad}」")

    # 2. Zero external CDN dependencies
    for m in re.finditer(r'<(?:script|link)\b[^>]*(?:src|href)="(https?://[^"]+)"', html, flags=re.I):
        issues.append(f"違反零外部 CDN 原則：發現外部資源載入 {m.group(1)}")

    # 3. Verify 4 teaching SVG diagrams exist
    svg_count = len(re.findall(r"<svg\b[^>]*role=\"img\"", html))
    if svg_count != 4:
        issues.append(f"內嵌教學 SVG 圖解預期 4 張，實際 {svg_count} 張")

    # 4. Extract JSON and verify exact counts + term references
    m_json = re.search(r'<script id="handout-data" type="application/json">(.*?)</script>', html, flags=re.S)
    valid_term_ids: set[str] = set()
    if not m_json:
        issues.append("HTML 中缺少 <script id='handout-data'>")
    else:
        data = json.loads(m_json.group(1).replace("<\\/", "</"))
        g = data.get("glossary", {})
        if len(g.get("foundations", [])) != 3:
            issues.append(f"地基 3 件事筆數預期 3，實際 {len(g.get('foundations', []))}")
        if len(g.get("terms", [])) != 80:
            issues.append(f"詞典 A–H 區詞條數預期 80，實際 {len(g.get('terms', []))}")
        if len(g.get("triggers", [])) != 14:
            issues.append(f"詞典 I 區觸發字預期 14，實際 {len(g.get('triggers', []))}")
        valid_term_ids = {t["id"] for t in g.get("terms", [])}

        hb = data.get("handbook", {})
        if hb.get("totalBlanks") != 67:
            issues.append(f"填空總格數預期 67，實際 {hb.get('totalBlanks')}")
        if len(hb.get("selfChecks", [])) != 8:
            issues.append(f"自我檢核項目預期 8，實際 {len(hb.get('selfChecks', []))}")
        if len(hb.get("cheatSheet", [])) != 23:
            issues.append(f"考前 1 頁紙口訣數預期 23，實際 {len(hb.get('cheatSheet', []))}")

        for ch_items in hb.get("byChapter", {}).values():
            for item in ch_items:
                for seg in item.get("segments", []):
                    if seg.get("type") == "text" and "___" in seg.get("text", ""):
                        issues.append(f"填空第 {item['num']} 題仍殘留裸底線：{seg['text']}")

    # 5. Verify all data-term="..." attributes point to valid glossary IDs
    html_no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S | re.I)
    term_refs = re.findall(r'data-term="([^"]+)"', html_no_script)
    if valid_term_ids:
        bad_terms = [tid for tid in term_refs if tid not in valid_term_ids]
        if bad_terms:
            issues.append(f"正文發現無效詞典 ID：{bad_terms}")

    # 6. Validate embedded JS via node --check
    m_js = re.search(r'</script>\s*<script>\s*(.*?)\s*</script>\s*</body>', html, flags=re.S)
    if not m_js:
        issues.append("無法抽離主 <script> 區塊進行語法檢核")
    else:
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=True) as tmp:
            tmp.write(m_js.group(1))
            tmp.flush()
            proc = subprocess.run(["node", "--check", tmp.name], capture_output=True, text=True, check=False)
            if proc.returncode != 0:
                issues.append(f"JS 語法錯誤：{proc.stderr.strip()}")

    # 7. Verify local relative links in static HTML resolve to existing files
    checked_links = 0
    for m_href in re.finditer(r'href="([^"]+)"', html_no_script):
        href = m_href.group(1)
        if href.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        checked_links += 1
        resolved = (OUTPUT_HTML.parent / href).resolve()
        if not resolved.exists():
            issues.append(f"HTML 本地相對連結失效：{href}")

    # 8. Verify the 6 syllabus detail additions exist in HTML prose
    required_syllabus_terms = (
        "Dynamics 365",
        "Power Platform",
        "Designer / Image Generation",
        "Schedule with Copilot",
        "Teams Rooms",
        "Event-driven tasks",
        "Prebuilt Skills",
        "Plugins &gt; Add &gt; New skill",
    )
    missing_syllabus = [kw for kw in required_syllabus_terms if kw not in html_no_script]
    if missing_syllabus:
        issues.append(f"考綱補齊細節缺失：{missing_syllabus}")

    # 9. Verify paragraph readability (every prose <p> inside chapters <= 220 plain chars)
    for m_art in re.finditer(r'<article\b[^>]*class="chapter[^"]*"[^>]*>(.*?)</article>', html_no_script, flags=re.S):
        art_html = m_art.group(1)
        for m_p in re.finditer(r"<p(?:\s+[^>]*)?>(.*?)</p>", art_html, flags=re.S):
            plain_p = re.sub(r"<[^>]+>", "", m_p.group(1))
            plain_p = re.sub(r"\s+", " ", plain_p).strip()
            if len(plain_p) > 220:
                issues.append(f"段落過長（{len(plain_p)} 字 > 220 字）：{plain_p[:50]}...")

    if issues:
        print("❌ [FAIL] 電子書互動講義驗證失敗：")
        for err in issues:
            print(f"  - {err}")
        return 1

    print(
        f"✅ [PASS] {OUTPUT_HTML.relative_to(ROOT)} 驗證全數通過｜"
        f"長文電子書排版・4 張教學 SVG・{len(term_refs)} 處文中名詞浮窗皆有效・"
        f"詞典 3+80+14 筆・填空 67 格・自檢 8 條・1 頁紙 23 條・"
        f"本地連結 {checked_links} 條皆有效・JS 語法 0 誤・無講師口白與禁用解答檔。"
    )
    return 0


def main() -> int:
    if "--check" in sys.argv:
        return run_checks()
    out = build_html()
    print(f"已建置電子書長文式互動講義：{out.relative_to(ROOT)}（{out.stat().st_size:,} bytes）")
    return 0


if __name__ == "__main__":
    sys.exit(main())

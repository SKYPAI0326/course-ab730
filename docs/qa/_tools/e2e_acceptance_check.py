#!/usr/bin/env python3
"""
Exam AB-730 課程專案：Stage 6 端對端自動化總驗收腳本

功能：
1. 跨檔 Markdown 相對連結檢查（0 斷鏈）
2. 非歸檔文件 backtick 實體路徑引用檢查
3. 知識庫（00_INDEX ～ 08）單一事實來源座標一致性檢查
4. 題庫三端同步一致性（questions.json ↔ web-quiz-app/questions-data.js ↔ AB730_60Q_Mock_Exam.md）
5. 刷題網頁靜態資產與 v2.0 關鍵要素檢查
6. 實體實作素材（labs-assets/）↔ 講義（M01–M04）↔ 填空手冊（①–62）↔ 簡報（77 頁）對齊檢查
7. 過時文案（TODO/FIXME/TBD/v1.0/過期狀態）與核心規範（無需付費授權、10/20 考綱、11/16 更名）檢查
8. 串聯執行全專案 5 大既有自動化檢核腳本
9. 倉庫衛生檢查（無暫存鎖檔、__pycache__ 或未忽略雜訊）

用法：
  python3 docs/qa/_tools/e2e_acceptance_check.py
  python3 docs/qa/_tools/e2e_acceptance_check.py --json   # 輸出 JSON 摘要
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for p in sorted(ROOT.rglob("*.md")):
        if ".git" in p.parts or "sources" in p.parts:
            continue
        files.append(p)
    return files


# ---------------------------------------------------------------------------
# 1. Markdown relative links
# ---------------------------------------------------------------------------
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def check_markdown_links() -> dict[str, Any]:
    md_files = iter_markdown_files()
    checked = 0
    broken: list[str] = []

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # Remove fenced code blocks to avoid false positives in code examples
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in MD_LINK_RE.finditer(text_no_code):
            raw_target = m.group(1).strip()
            # Strip optional title: (path "title")
            if " " in raw_target and not (md.parent / unquote(raw_target.split("#", 1)[0])).exists():
                raw_target = raw_target.split(" ", 1)[0]
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:", "javascript:")):
                continue
            path_part = unquote(raw_target.split("#", 1)[0])
            if not path_part:
                continue
            checked += 1
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                broken.append(f"{rel(md)} -> ({raw_target})")

    return {
        "name": "Markdown 跨檔相對連結檢查",
        "passed": len(broken) == 0,
        "summary": f"掃描 {len(md_files)} 份 .md、驗證 {checked} 條相對連結，斷鏈 {len(broken)} 條",
        "issues": broken,
    }


# ---------------------------------------------------------------------------
# 2. Backtick repo path references (active docs)
# ---------------------------------------------------------------------------
BACKTICK_PATH_RE = re.compile(r"`((?:docs|labs-assets|web-quiz-app|sources)/[^`\s]+)`")


def check_backtick_paths() -> dict[str, Any]:
    md_files = [
        p for p in iter_markdown_files()
        if "checkpoints" not in p.parts and p.name != "AB730_50Q_Mock_Exam.md"
    ]
    checked = 0
    missing: list[str] = []

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in BACKTICK_PATH_RE.finditer(text_no_code):
            candidate = m.group(1).rstrip(".,;:)")
            # Skip wildcard, range notation, placeholders, ellipsis
            if any(tok in candidate for tok in ("*", "<", ">", "…", "...", "–", "~", "YYYY", "stageX")):
                continue
            checked += 1
            target = ROOT / candidate
            if not target.exists():
                missing.append(f"{rel(md)} -> `{candidate}`")

    return {
        "name": "非歸檔文件實體路徑引用檢查",
        "passed": len(missing) == 0,
        "summary": f"掃描 {len(md_files)} 份文件、驗證 {checked} 處路徑引用，缺失 {len(missing)} 處",
        "issues": missing,
    }


# ---------------------------------------------------------------------------
# 3. Knowledge base SSOT index & coordinates
# ---------------------------------------------------------------------------
def check_kb_coordinates() -> dict[str, Any]:
    issues: list[str] = []
    kb_dir = ROOT / "docs" / "knowledge-base"
    index_path = kb_dir / "00_INDEX.md"
    if not index_path.exists():
        return {"name": "知識庫 SSOT 座標一致性", "passed": False, "summary": "缺少 00_INDEX.md", "issues": ["缺少 docs/knowledge-base/00_INDEX.md"]}

    actual_kb_files = sorted(p.stem for p in kb_dir.glob("[0-9][0-9]_*.md") if p.name != "00_INDEX.md")
    index_text = index_path.read_text(encoding="utf-8")
    indexed_stems = re.findall(r"^\|\s*(0[1-9]_[^|\s]+)\s*\|", index_text, flags=re.M)

    if actual_kb_files != sorted(indexed_stems):
        issues.append(f"00_INDEX.md 條目與實際檔案不一致：index={indexed_stems} vs actual={actual_kb_files}")

    valid_nums = {s[:2] for s in actual_kb_files}  # {"01", ..., "08"}

    # Check questions.json ref
    q_path = ROOT / "docs" / "exam-bank" / "questions.json"
    questions = json.loads(q_path.read_text(encoding="utf-8"))
    kb_ref_count = 0
    for q in questions:
        kb_ref = q.get("ref", "")
        if not kb_ref:
            issues.append(f"questions.json {q.get('id')} 缺少 ref 知識庫座標")
            continue
        kb_ref_count += 1
        nums = re.findall(r"(?<!\d)(0[1-8])(?!\d)", kb_ref)
        if not nums:
            issues.append(f"questions.json {q.get('id')} 的 ref 無法解析編號：{kb_ref}")
        for n in nums:
            if n not in valid_nums:
                issues.append(f"questions.json {q.get('id')} 引用無效知識庫編號：{n}")

    # Check M01-M04 知識庫座標 filenames exist in docs/knowledge-base/
    mod_citations = 0
    for mod in sorted((ROOT / "docs" / "modules").glob("M0[1-4]_*.md")):
        txt = mod.read_text(encoding="utf-8")
        found_in_mod = re.findall(r"`(?:docs/knowledge-base/)?(0[1-8]_[^`]+\.md)`", txt)
        if not found_in_mod:
            issues.append(f"{rel(mod)} 缺少明確知識庫檔案座標")
        for fname in found_in_mod:
            mod_citations += 1
            if not (kb_dir / fname).exists():
                issues.append(f"{rel(mod)} 引用不存在的知識庫檔案：{fname}")

    return {
        "name": "知識庫 SSOT 座標一致性",
        "passed": len(issues) == 0,
        "summary": f"索引 {len(indexed_stems)}/{len(actual_kb_files)} 檔 1:1 匹配；驗證 {kb_ref_count} 題 ref ＋ {mod_citations} 處講義知識庫座標",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# 4. Exam bank 3-way sync (JSON <-> Web JS <-> 60Q Markdown)
# ---------------------------------------------------------------------------
def check_exam_bank_sync() -> dict[str, Any]:
    issues: list[str] = []
    q_json_path = ROOT / "docs" / "exam-bank" / "questions.json"
    q_js_path = ROOT / "web-quiz-app" / "questions-data.js"
    q_md_path = ROOT / "docs" / "exam-bank" / "AB730_60Q_Mock_Exam.md"

    json_data = json.loads(q_json_path.read_text(encoding="utf-8"))

    # Evaluate questions-data.js via node to parse exact runtime JS object
    node_script = (
        "const fs = require('fs'); const vm = require('vm');"
        "const ctx = { window: {} };"
        f"vm.runInNewContext(fs.readFileSync({json.dumps(str(q_js_path))}, 'utf8'), ctx);"
        "const data = ctx.window.AB730_QUESTIONS || ctx.AB730_QUESTIONS;"
        "process.stdout.write(JSON.stringify(data));"
    )
    proc = subprocess.run(["node", "-e", node_script], capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        issues.append(f"無法載入 web-quiz-app/questions-data.js：{proc.stderr.strip()}")
        js_data = []
    else:
        js_data = json.loads(proc.stdout)

    if len(json_data) != 60:
        issues.append(f"questions.json 題數預期 60，實際 {len(json_data)}")
    if json_data != js_data:
        issues.append(f"questions.json 與 web-quiz-app/questions-data.js 不一致（JSON={len(json_data)} 題 vs JS={len(js_data)} 題）")
        for i in range(min(len(json_data), len(js_data))):
            if json_data[i] != js_data[i]:
                issues.append(f"首筆差異位於索引 {i}（{json_data[i].get('id')} vs {js_data[i].get('id')}）")
                break

    md_text = q_md_path.read_text(encoding="utf-8")
    md_qids = re.findall(r"^###\s+(Q\d{2})\b", md_text, flags=re.M)
    json_qids = [q["id"] for q in json_data]
    if len(md_qids) != len(set(md_qids)) or set(md_qids) != set(json_qids):
        missing_in_md = sorted(set(json_qids) - set(md_qids))
        extra_in_md = sorted(set(md_qids) - set(json_qids))
        issues.append(f"AB730_60Q_Mock_Exam.md 題號與 questions.json 不一致（total={len(md_qids)}, missing={missing_in_md}, extra={extra_in_md}）")

    # Check if deprecated 50Q file still exists without notice
    old_50q = ROOT / "docs" / "exam-bank" / "AB730_50Q_Mock_Exam.md"
    if old_50q.exists():
        head = old_50q.read_text(encoding="utf-8")[:400]
        if "AB730_60Q_Mock_Exam.md" not in head and "棄用" not in head and "歸檔" not in head:
            issues.append("docs/exam-bank/AB730_50Q_Mock_Exam.md 為 Stage 1 舊檔，建議移除或加註歸檔導向至 AB730_60Q_Mock_Exam.md")

    return {
        "name": "題庫三端同步一致性（JSON ↔ Web JS ↔ 60Q MD）",
        "passed": len(issues) == 0,
        "summary": f"JSON={len(json_data)} 題、Web JS={len(js_data)} 題（逐欄位深度比對）、60Q MD={len(md_qids)} 題",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# 5. Web quiz app static assets & v2.0 checks
# ---------------------------------------------------------------------------
def check_web_quiz_app() -> dict[str, Any]:
    issues: list[str] = []
    web_dir = ROOT / "web-quiz-app"
    html_path = web_dir / "index.html"
    html = html_path.read_text(encoding="utf-8")

    # Local href / src checks
    for attr, val in re.findall(r'(href|src)="([^"]+)"', html):
        if val.startswith(("http://", "https://", "#", "mailto:", "data:")):
            continue
        target = (web_dir / val).resolve()
        if not target.exists():
            issues.append(f"web-quiz-app/index.html 引用缺失檔案：{attr}=\"{val}\"")

    if "https://aka.ms/examdemo" not in html:
        issues.append("web-quiz-app/index.html 缺少官方 Exam Sandbox 連結 https://aka.ms/examdemo")

    app_js = (web_dir / "app.js").read_text(encoding="utf-8")
    for qtype in ("single", "multi", "yesno", "match"):
        if f'"{qtype}"' not in app_js and f"'{qtype}'" not in app_js:
            issues.append(f"web-quiz-app/app.js 缺少題型處理邏輯：{qtype}")

    if "enKeywords" not in app_js:
        issues.append("web-quiz-app/app.js 未讀取 enKeywords（雙語提示功能）")

    return {
        "name": "互動刷題網頁 v2.0 靜態完整性",
        "passed": len(issues) == 0,
        "summary": "index.html 本地資產、Exam Sandbox 連結、4 種題型引擎與雙語提示邏輯檢查",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# 6. Labs assets <-> Modules <-> Student guide blanks <-> Slides alignment
# ---------------------------------------------------------------------------
def check_teaching_alignment() -> dict[str, Any]:
    issues: list[str] = []

    # 6a. Lab assets referenced by both README and corresponding module
    lab_checks = [
        ("Lab1_校園創業競賽簡章_含PromptInjection測試.md", "docs/modules/M01_生成式AI基礎與資料保護.md"),
        ("Lab1_校園創業競賽簡章_含PromptInjection測試.txt", "docs/modules/M01_生成式AI基礎與資料保護.md"),
        ("Lab2_社團贊助提案素材與爛提示詞改寫單.md", "docs/modules/M02_提示詞工程與對話管理.md"),
        ("Lab3_待清理行銷報表_髒資料.xlsx", "docs/modules/M03_商務內容分析與會議協作.md"),
        ("Lab3_標準ExcelTable解答版.xlsx", "docs/modules/M03_商務內容分析與會議協作.md"),
        ("Lab4_CustomSkill_SKILL_範本.md", "docs/modules/M04_預建代理與CopilotCowork.md"),
    ]
    lab_readme = (ROOT / "labs-assets" / "00_README_素材清單與講師解答.md").read_text(encoding="utf-8")
    for fname, mod_rel in lab_checks:
        fpath = ROOT / "labs-assets" / fname
        if not fpath.exists():
            issues.append(f"缺少實作素材：labs-assets/{fname}")
        if fname not in lab_readme:
            issues.append(f"labs-assets/00_README_素材清單與講師解答.md 未列出：{fname}")
        mod_txt = (ROOT / mod_rel).read_text(encoding="utf-8")
        if fname not in mod_txt:
            issues.append(f"{mod_rel} 未引用實作素材：{fname}")

    # 6b. Student guide 62 blanks
    guide_path = ROOT / "docs" / "student-guide" / "01_學員隨堂填空手冊與考前1頁紙.md"
    guide_txt = guide_path.read_text(encoding="utf-8")
    circled_1_50 = (
        "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
        "㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱㊲㊳㊴㊵㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿"
    )
    missing_blanks: list[str] = []
    for idx, ch in enumerate(circled_1_50, 1):
        if ch not in guide_txt:
            missing_blanks.append(f"#{idx}({ch})")
    for idx in range(51, 63):
        if f"（{idx}）" not in guide_txt:
            missing_blanks.append(f"#{idx}")
    if missing_blanks:
        issues.append(f"學員填空手冊缺少填空編號：{missing_blanks}")

    # 6c. Slides presence & page count via python-pptx
    from pptx import Presentation

    slide_specs = [
        ("docs/slides/AB730_Day1_Unit0_M01_M02.pptx", 41),
        ("docs/slides/AB730_Day2_M03_M04_Sprint.pptx", 36),
    ]
    total_slides = 0
    total_notes = 0
    for s_rel, expected_n in slide_specs:
        sp = ROOT / s_rel
        if not sp.exists():
            issues.append(f"缺少簡報檔：{s_rel}")
            continue
        prs = Presentation(str(sp))
        n_slides = len(prs.slides)
        n_notes = sum(
            1 for s in prs.slides
            if s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()
        )
        total_slides += n_slides
        total_notes += n_notes
        if n_slides != expected_n:
            issues.append(f"{s_rel} 頁數預期 {expected_n}，實際 {n_slides}")
        if n_notes != n_slides:
            issues.append(f"{s_rel} 講師備忘稿覆蓋不足：{n_notes}/{n_slides}")

    return {
        "name": "素材 × 講義 × 填空手冊 × 簡報 端對端對齊",
        "passed": len(issues) == 0,
        "summary": f"6 份實作素材全對齊 M01–M04；填空 ①–62 完整；雙日簡報 {total_slides} 頁（備忘稿 {total_notes}/{total_slides}）",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# 7. Stale copy & core policy compliance
# ---------------------------------------------------------------------------
def check_freshness_and_policy() -> dict[str, Any]:
    issues: list[str] = []

    stale_patterns = [
        (re.compile(r"目前\s*v1\.0|→\s*Stage\s*[2-6]\s*升級"), "過時版本／階段標記"),
        (re.compile(r"\b(?:TODO|FIXME|TBD)\b"), "未解決標記（TODO/FIXME/TBD）"),
        (re.compile(r"尚未建立|預計於\s*Stage\s*[2-6]"), "過時未完成標記"),
    ]
    active_md = [
        p for p in iter_markdown_files()
        if "checkpoints" not in p.parts
        and p.name not in ("AB730_50Q_Mock_Exam.md", "E2E-ACCEPTANCE-REPORT.md")
    ]
    for md in active_md:
        txt = md.read_text(encoding="utf-8")
        for pat, desc in stale_patterns:
            for m in pat.finditer(txt):
                line_no = txt[: m.start()].count("\n") + 1
                issues.append(f"{rel(md)}:{line_no} 出現{desc}：「{m.group(0)}」")

    # Core policy checks in README.md and COURSE-DESIGN.md
    for doc_rel in ("README.md", "docs/curriculum/COURSE-DESIGN.md"):
        txt = (ROOT / doc_rel).read_text(encoding="utf-8")
        if "10 月 20 日" not in txt and "2026/10/20" not in txt:
            issues.append(f"{doc_rel} 未標註 2026/10/20 官方修訂考綱基準")
        if "11 月 16 日" not in txt and "2026/11/16" not in txt:
            issues.append(f"{doc_rel} 未標註 2026/11/16 Microsoft Copilot 更名過渡規則")
        if "不要求具備付費" not in txt and "不需要付費" not in txt:
            issues.append(f"{doc_rel} 未明確載明「正式考試不需付費授權」原則")

    # Check COURSE-DESIGN.md lists slides & ops checklist
    cd_txt = (ROOT / "docs/curriculum/COURSE-DESIGN.md").read_text(encoding="utf-8")
    if "docs/slides/" not in cd_txt:
        issues.append("docs/curriculum/COURSE-DESIGN.md 第五節尚未列入 Stage 5 視覺化授課簡報（docs/slides/）")

    # Check ROADMAP.md Stage 6 status (informational / strict)
    rm_txt = (ROOT / "docs/ROADMAP.md").read_text(encoding="utf-8")
    if "| **Stage 6** |" in rm_txt and "⏳ 待辦" in rm_txt:
        issues.append("docs/ROADMAP.md 中 Stage 6 狀態仍為「⏳ 待辦」（須於 Stage 6 結案時更新為 ✅ 完成）")

    return {
        "name": "過時文案清理與核心原則合規檢查",
        "passed": len(issues) == 0,
        "summary": f"掃描 {len(active_md)} 份現行文件之過時文案、2026 考綱／更名規則與無付費考照原則",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# 8. Regression suite (existing 5 scripts)
# ---------------------------------------------------------------------------
def check_regression_suite() -> dict[str, Any]:
    commands = [
        ("題庫 60Q Schema／覆蓋率／均衡檢核", ["python3", "-B", "docs/exam-bank/_tools/upgrade_and_validate_bank.py", "--check"]),
        ("Lab 實作素材（.txt / .xlsx）檢核", ["python3", "-B", "labs-assets/_tools/build_lab_assets.py", "--check"]),
        ("刷題系統 JS 語法檢核（app.js）", ["node", "--check", "web-quiz-app/app.js"]),
        ("刷題系統資料語法檢核（questions-data.js）", ["node", "--check", "web-quiz-app/questions-data.js"]),
        ("Day 1 簡報（41 頁）結構與版面檢核", ["python3", "-B", "docs/slides/_tools/build_day1_slides.py", "--check"]),
        ("Day 2＋衝刺簡報（36 頁）結構與版面檢核", ["python3", "-B", "docs/slides/_tools/build_day2_slides.py", "--check"]),
        ("電子書互動學員講義檢核", ["python3", "-B", "docs/student-guide/_tools/build_interactive_handout.py", "--check"]),
        ("講師 HTML 互動簡報檢核", ["python3", "-B", "docs/slides/_tools/build_html_slides.py", "--check"]),
    ]
    issues: list[str] = []
    details: list[str] = []
    for label, cmd in commands:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=False)
        out = (p.stdout.strip() or p.stderr.strip()).splitlines()
        last_line = out[-1] if out else "(no output)"
        if p.returncode != 0:
            issues.append(f"[FAIL] {label}: {last_line}")
        else:
            details.append(f"[PASS] {label}: {last_line}")

    return {
        "name": "全專案既有自動化檢核回歸測試（8 項）",
        "passed": len(issues) == 0,
        "summary": f"{len(commands) - len(issues)}/{len(commands)} 通過",
        "issues": issues,
        "details": details,
    }


# ---------------------------------------------------------------------------
# 9. Repo hygiene
# ---------------------------------------------------------------------------
def check_repo_hygiene() -> dict[str, Any]:
    issues: list[str] = []
    bad_patterns = ("~$*", "*.tmp", "*.bak")
    for pat in bad_patterns:
        for p in ROOT.rglob(pat):
            if ".git" not in p.parts:
                issues.append(f"發現暫存／備份殘留檔：{rel(p)}")

    # Check if git ls-files / status would accidentally include ignored junk
    proc = subprocess.run(
        ["git", "status", "--porcelain", "-uall"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0:
        for line in proc.stdout.splitlines():
            path_str = line[3:].strip()
            if any(bad in path_str for bad in (".DS_Store", "__pycache__", ".pyc", "~$")):
                issues.append(f"Git 工作區包含應忽略雜訊檔：{path_str}")

    return {
        "name": "專案目錄與 Git 版控衛生檢查",
        "passed": len(issues) == 0,
        "summary": "檢查無暫存鎖檔（~$*）、無 .DS_Store / __pycache__ 滲入版控",
        "issues": issues,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> int:
    as_json = "--json" in sys.argv
    checks = [
        check_markdown_links(),
        check_backtick_paths(),
        check_kb_coordinates(),
        check_exam_bank_sync(),
        check_web_quiz_app(),
        check_teaching_alignment(),
        check_freshness_and_policy(),
        check_regression_suite(),
        check_repo_hygiene(),
    ]
    all_passed = all(c["passed"] for c in checks)

    if as_json:
        print(json.dumps({"passed": all_passed, "checks": checks}, ensure_ascii=False, indent=2))
    else:
        print("=" * 72)
        print("Exam AB-730 課程專案｜Stage 6 端對端自動化總驗收結果")
        print("=" * 72)
        for i, c in enumerate(checks, 1):
            icon = "✅ PASS" if c["passed"] else "❌ FAIL"
            print(f"{i}. [{icon}] {c['name']}")
            print(f"   摘要：{c['summary']}")
            for d in c.get("details", []):
                print(f"   - {d}")
            for err in c["issues"]:
                print(f"   ⚠️  {err}")
        print("-" * 72)
        passed_n = sum(1 for c in checks if c["passed"])
        print(f"總計：{passed_n}/{len(checks)} 項通過 | 總判定：{'PASS（達發布標準）' if all_passed else 'NEEDS FIX（尚有待修正項目）'}")
        print("=" * 72)

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

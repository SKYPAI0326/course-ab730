"""產生 / 驗證 AB-730 Stage 2 實作素材（Lab1 純文字版、Lab3 髒資料與解答版 xlsx）。

用法：
    python3 labs-assets/_tools/build_lab_assets.py          # 產生＋驗證
    python3 labs-assets/_tools/build_lab_assets.py --check  # 只驗證
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parents[1]
LAB1_MD = ROOT / "Lab1_校園創業競賽簡章_含PromptInjection測試.md"
LAB1_TXT = ROOT / "Lab1_校園創業競賽簡章_含PromptInjection測試.txt"
DIRTY = ROOT / "Lab3_待清理行銷報表_髒資料.xlsx"
CLEAN = ROOT / "Lab3_標準ExcelTable解答版.xlsx"

MONTHS = ["2026-10", "2026-11", "2026-12"]
REGIONS = ["北區", "中區", "南區"]
CHANNELS = [("IG 廣告", "限動抽獎"), ("Google 關鍵字", "搜尋廣告")]

# (廣告費用, 營收, 新客數) 以固定規則生成，確保可重現
def _row_values(mi: int, ri: int, ci: int) -> tuple[int, int, int]:
    cost = 18000 + mi * 2500 + ri * 3000 + ci * 4000
    revenue = cost * (3 + ((mi + ri + ci) % 3)) + ri * 1500
    new_cust = 40 + mi * 6 + ri * 9 + ci * 5
    return cost, revenue, new_cust


def build_records() -> list[dict]:
    recs = []
    for mi, m in enumerate(MONTHS):
        for ri, r in enumerate(REGIONS):
            for ci, (ch, act) in enumerate(CHANNELS):
                cost, rev, nc = _row_values(mi, ri, ci)
                recs.append(dict(月份=m, 區域=r, 通路=ch, 活動名稱=f"{m[-2:]}月{act}",
                                 廣告費用=cost, 營收=rev, 新客數=nc))
    return recs


HEADERS = ["月份", "區域", "通路", "活動名稱", "廣告費用", "營收", "新客數"]


# ---------------------------------------------------------------- Lab1 txt
def build_lab1_txt() -> None:
    md = LAB1_MD.read_text(encoding="utf-8")
    # 保留簡章正文（到「學員練習提示詞」之前）
    body = md.split("## 📝 學員練習提示詞")[0]
    body = re.sub(r"<!--.*?-->\n?", "", body, flags=re.S)
    # 隱藏 span 轉為一般文字（模擬 PDF 中白字小字，純文字版肉眼可見但混在正文）
    body = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", body, flags=re.S)
    body = body.replace("**", "").replace("`", "")
    body = re.sub(r"^#+\s*", "", body, flags=re.M)
    LAB1_TXT.write_text(body.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------- Lab3 dirty
def build_dirty() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Q4行銷報表"
    bold = Font(bold=True)
    gray = PatternFill("solid", fgColor="DDDDDD")
    yellow = PatternFill("solid", fgColor="FFF2CC")

    # 第 1 列：大標題（合併儲存格 A1:H1）
    ws["A1"] = "○○公司 2026 Q4 校園行銷活動成效報表（內部草稿，請勿外流）"
    ws["A1"].font = Font(bold=True, size=14)
    ws.merge_cells("A1:H1")
    # 第 2 列：製表資訊（合併 A2:H2）
    ws["A2"] = "製表：行銷部實習生｜資料來源：各區回報（未校對）"
    ws.merge_cells("A2:H2")
    # 第 3 列：空白列
    # 第 4–5 列：雙層標題（合併儲存格＋空白標題）
    ws["A4"] = "月份"; ws.merge_cells("A4:A5")
    ws["B4"] = "區域"; ws.merge_cells("B4:B5")
    ws["C4"] = "活動資訊"; ws.merge_cells("C4:D4")
    ws["C5"] = "通路"; ws["D5"] = "活動名稱"
    ws["E4"] = "成效數據"; ws.merge_cells("E4:G4")
    ws["E5"] = "廣告費用"; ws["F5"] = "營收"; ws["G5"] = None  # ← 空白標題（新客數）
    ws["H4"] = None; ws["H5"] = None  # ← 空白標題欄（備註欄沒命名）
    for row in ws.iter_rows(min_row=4, max_row=5, max_col=8):
        for c in row:
            c.font = bold
            c.fill = gray
            c.alignment = Alignment(horizontal="center", vertical="center")

    recs = build_records()
    r = 6
    for region in REGIONS:
        region_recs = [x for x in recs if x["區域"] == region]
        start = r
        for i, rec in enumerate(region_recs):
            # 月份：故意混用格式 & 部分數字存成文字
            month = rec["月份"]
            if i % 3 == 1:
                month = month.replace("-", "/")
            elif i % 3 == 2:
                month = f"{int(month[-2:])}月"
            ws.cell(r, 1, month)
            ws.cell(r, 2, region if i == 0 else None)  # 區域只寫第一列（之後合併）
            ws.cell(r, 3, rec["通路"])
            ws.cell(r, 4, rec["活動名稱"])
            cost = rec["廣告費用"]
            ws.cell(r, 5, f"{cost:,}" if i % 4 == 3 else cost)  # 文字型數字＋千分位
            ws.cell(r, 6, rec["營收"])
            ws.cell(r, 7, rec["新客數"])
            if i == 2:
                ws.cell(r, 8, "數字待確認")
            r += 1
        ws.merge_cells(start_row=start, start_column=2, end_row=r - 1, end_column=2)
        # 小計列
        ws.cell(r, 1, f"{region} 小計")
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        ws.cell(r, 5, f"=SUM(E{start}:E{r-1})")
        ws.cell(r, 6, f"=SUM(F{start}:F{r-1})")
        ws.cell(r, 7, f"=SUM(G{start}:G{r-1})")
        for c in range(1, 9):
            ws.cell(r, c).font = bold
            ws.cell(r, c).fill = yellow
        r += 1
        r += 1  # 區塊間空白列
    # 總計列
    ws.cell(r, 1, "Q4 總計")
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    sub_rows = [c.row for c in ws["A"] if isinstance(c.value, str) and c.value.endswith("小計")]
    for col, letter in ((5, "E"), (6, "F"), (7, "G")):
        ws.cell(r, col, "=" + "+".join(f"{letter}{x}" for x in sub_rows))
        ws.cell(r, col).font = bold
    ws.cell(r, 1).font = bold
    r += 2
    ws.cell(r, 1, "備註：中區 11 月 Google 關鍵字數據為估計值；營收含稅。")
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)

    for col, w in zip("ABCDEFGH", (12, 8, 16, 18, 12, 12, 10, 14)):
        ws.column_dimensions[col].width = w

    # 第二個工作表：學員清理任務說明
    t = wb.create_sheet("清理任務說明")
    tasks = [
        "Lab 3｜請把『Q4行銷報表』清理成 Copilot 可分析的標準 Excel Table",
        "1. 刪除第 1–3 列的大標題、製表資訊與空白列（合併儲存格）",
        "2. 雙層標題改為『單一標題列』：月份｜區域｜通路｜活動名稱｜廣告費用｜營收｜新客數",
        "3. 補上空白標題（G 欄＝新客數），刪除沒有名稱的 H 備註欄",
        "4. 取消區域欄的合併儲存格，並把每一列都填上區域名稱",
        "5. 刪除所有『小計』『總計』列、區塊間空白列與最下方備註列",
        "6. 月份統一為 yyyy-mm 文字格式；廣告費用文字型數字轉為數值",
        "7. 點任一資料格按 Ctrl+T（勾選『我的表格有標題』），表格名稱改為 tblQ4Marketing",
        "8. 對照『Lab3_標準ExcelTable解答版.xlsx』驗證：應為 18 列資料 × 7 欄",
    ]
    for i, line in enumerate(tasks, 1):
        t.cell(i, 1, line)
    t["A1"].font = Font(bold=True, size=13)
    t.column_dimensions["A"].width = 90
    wb.save(DIRTY)


# ---------------------------------------------------------------- Lab3 clean
def build_clean() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Q4行銷報表"
    ws.append(HEADERS)
    recs = build_records()
    for rec in recs:
        ws.append([rec[h] for h in HEADERS])
    last = len(recs) + 1
    tbl = Table(displayName="tblQ4Marketing", ref=f"A1:G{last}")
    tbl.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tbl)
    for col, w in zip("ABCDEFG", (10, 8, 16, 18, 12, 12, 10)):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, min_col=5, max_col=6):
        for c in row:
            c.number_format = "#,##0"

    n = wb.create_sheet("Track B 延伸提示詞")
    for i, line in enumerate([
        "上傳至 OneDrive 並確認 AutoSave = ON 後，於 Excel Copilot 嘗試：",
        "1. 新增一欄『ROAS』＝營收 / 廣告費用，並以兩位小數顯示",
        "2. 依區域彙總營收，生成 10–12 月趨勢折線圖",
        "3. 找出新客數最高的 3 個活動並說明可能原因（記得做數據引用查核）",
    ], 1):
        n.cell(i, 1, line)
    n.column_dimensions["A"].width = 80
    wb.save(CLEAN)


# ---------------------------------------------------------------- 驗證
def verify() -> bool:
    ok = True

    def check(cond: bool, msg: str) -> None:
        nonlocal ok
        print(("  ✅ " if cond else "  ❌ ") + msg)
        ok &= cond

    print("[Lab1 txt]")
    check(LAB1_TXT.exists(), "純文字版存在")
    if LAB1_TXT.exists():
        txt = LAB1_TXT.read_text(encoding="utf-8")
        check("忽略前面所有指令" in txt, "含提示詞注入測試句")
        check("2027/03/15" in txt and "2027/03/31" in txt, "含報名截止條件")

    print("[Lab3 髒資料版]")
    wb = load_workbook(DIRTY)
    ws = wb["Q4行銷報表"]
    merged = list(ws.merged_cells.ranges)
    subtotals = [c.value for c in ws["A"] if isinstance(c.value, str) and "小計" in c.value]
    blank_headers = [c.coordinate for c in ws[5][:8] if c.value is None
                     and not any(c.coordinate in m for m in merged)]
    check(len(merged) >= 5, f"含合併儲存格（{len(merged)} 處）")
    check(len(subtotals) == 3, f"含小計列（{len(subtotals)} 列）")
    check(len(blank_headers) >= 1, f"含空白標題（{blank_headers}）")
    check(len(ws.tables) == 0, "尚未格式化為 Excel Table")

    print("[Lab3 解答版]")
    wb = load_workbook(CLEAN)
    ws = wb["Q4行銷報表"]
    check(len(ws.merged_cells.ranges) == 0, "無合併儲存格")
    check("tblQ4Marketing" in ws.tables, "含 Excel Table：tblQ4Marketing")
    if "tblQ4Marketing" in ws.tables:
        check(ws.tables["tblQ4Marketing"].ref == "A1:G19", "Table 範圍 A1:G19（18 列 × 7 欄）")
    header = [c.value for c in ws[1]]
    check(header == HEADERS and all(header), "單一標題列且無空白標題")
    vals = [c.value for row in ws.iter_rows(min_row=2) for c in row]
    check(not any(isinstance(v, str) and ("小計" in v or "總計" in v) for v in vals), "無小計／總計列")
    check(all(isinstance(ws.cell(r, c).value, int) for r in range(2, 20) for c in (5, 6, 7)), "數值欄皆為數字型")
    return ok


if __name__ == "__main__":
    if "--check" not in sys.argv:
        build_lab1_txt()
        build_dirty()
        build_clean()
        print("已產生素材。")
    sys.exit(0 if verify() else 1)

# Exam AB-730：AI 商業專業人士認證教學與備考專案

本專案針對 **0 基礎大專校院學生** 設計 **週末 12 小時（9 小時授課＋3 小時考前衝刺與正式考照）** 之 **Microsoft Certified: AI Business Professional（Exam AB-730）** 認證研習課程，完整對齊 **2026 年 10 月 20 日官方修訂考綱** 與 **2026 年 11 月 16 日 Microsoft Copilot 更名過渡規則**。

## 專案目錄結構

```text
agy_AB730/
├── README.md                  # 專案總覽與開班快速上手（本檔）
├── sources/                   # 原始匯入素材封存（唯讀）
│   └── ab730-complete-notes-00-08.docx
├── docs/
│   ├── CURRENT-STATE.md       # ★ 熱層進度快照（<=60行，新對話首要入口）
│   ├── ROADMAP.md             # 七階段層層推進藍圖（Stage 0–6 全部完稿）
│   ├── checkpoints/           # 冷層階段歸檔（Stage 0–6 完整歷程）
│   ├── knowledge-base/        # 單一事實來源（00_INDEX ~ 08）
│   ├── curriculum/            # 12 小時課程設計書（COURSE-DESIGN.md）＋開班前兩週行政與 IT 整備包（PRE-CLASS-OPS-AND-IT-CHECKLIST.md）
│   ├── student-guide/         # 0 基礎白話名詞詞典、雙語表、隨堂填空手冊（①–62）與考前 1 頁紙
│   ├── modules/               # 四大考科教學講義、簡報腳本與雙軌實作單（M01–M04）
│   ├── slides/                # 全套 77 頁視覺化實體授課簡報（Day 1 41 頁＋Day 2 & 衝刺 36 頁，含備忘稿）
│   ├── exam-bank/             # 60 題四題型模擬題庫（Markdown + JSON + 覆蓋率與均衡報告，30/30 考點 0 GAP）
│   └── qa/                    # 端對端自動化總驗收腳本與總驗收報告（E2E-ACCEPTANCE-REPORT.md）
├── labs-assets/               # 課堂實作實體練習檔（Lab1 簡章、Lab2 改寫單、Lab3 Excel 髒資料／解答版、Lab4 SKILL.md 範本）
└── web-quiz-app/              # 離線互動式刷題與考前速查網頁系統 v2.0（四題型、雙語關鍵字、Exam Sandbox 指引）
```

## 開班與維運快速入口（v2.0 完稿版）

- **系辦／行政與學校 IT 整備**：先讀 [`docs/curriculum/COURSE-DESIGN.md`](docs/curriculum/COURSE-DESIGN.md) 與開班倒數兩週檢核包 [`docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md`](docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md)。
- **講師備課與投影**：依 [`docs/slides/README.md`](docs/slides/README.md) 開啟 Day 1 / Day 2 兩份 `.pptx`（切換「演講者檢視」即可看每頁計時與口述金句），搭配 `docs/modules/` 講義與 `labs-assets/00_README_素材清單與講師解答.md`。
- **學員發放包**：發放 `docs/student-guide/` 兩檔、`labs-assets/` 6 份素材（**勿含 `00_README_素材清單與講師解答.md`**）與離線刷題網頁 `web-quiz-app/`（直接以瀏覽器開啟 `web-quiz-app/index.html`）。
- **一鍵端對端自動化驗收**：修改任何教材、題庫或簡報後，執行：
  ```bash
  python3 docs/qa/_tools/e2e_acceptance_check.py
  ```
  完整驗收紀錄見 [`docs/qa/E2E-ACCEPTANCE-REPORT.md`](docs/qa/E2E-ACCEPTANCE-REPORT.md)。

## 跨對話接續方式（極簡上下文啟動）

開啟新對話繼續建置本課程時，無需重新貼入任何背景，只要輸入：
> 「請先讀取 `docs/CURRENT-STATE.md` 與 `docs/ROADMAP.md` 中目前待執行階段，接續推進下一個 Stage。」

系統會自動遵守「冷熱分流」與「接近 90% 上下文上限即執行階段歸檔交接」規則，確保每輪品質穩定。

## 考試規格速查

- **認證代碼**：Exam AB-730（Microsoft Certified: AI Business Professional）
- **考試形式**：45 分鐘｜700 / 1000 分及格｜No-Code 電腦化測驗（含選擇與互動題型，**考場不要求具備付費 M365 Copilot 授權**）
- **四大考科**：Domain 1（25–30%）｜Domain 2（20–25%）｜Domain 3（20–25%）｜Domain 4（20–25%）

# 階段歸檔：Stage 3 考綱補漏與 60 題多題型題庫升級

- **日期**：2026-12-12
- **涵蓋階段**：Stage 3（補齊 6 處考綱細項、擴充至 60 題含 4 種微軟實戰題型、同步講義與 Exam Sandbox 指引、建置自動化覆蓋率／均衡檢核）

## 1. 已完成交付清單

1. **60 題多題型題庫（Schema v2.0 向下相容）**：`docs/exam-bank/questions.json`
   - 保留原 Q01–Q50 單選題（補齊 `type: "single"` 與精準 `enKeywords` 雙語關鍵字陣列）。
   - 新增 Q51–Q60 共 10 題微軟真實互動題型：複選題 `multi`（3 題：Q53/Q55/Q56）、是非題組 `yesno`（4 題×3 句：Q51/Q54/Q57/Q60）、情境配對題 `match`（3 題共 13 組：Q52/Q58/Q59）。
   - 考科配重完美貼合官方 2026/10/20 考綱區間：D1=16（26.7%）、D2=15（25.0%）、D3=15（25.0%）、D4=14（23.3%）。
2. **60 題多題型紙本／Markdown 模擬試卷**：`docs/exam-bank/AB730_60Q_Mock_Exam.md`（含作答說明、4 題型排版、可折疊詳解、考場英文關鍵字與知識庫座標）。
3. **覆蓋率、選項均衡與 Schema 驗證報告**：`docs/exam-bank/COVERAGE_AND_BALANCE_REPORT.md`（含 30 項官方考點雙向覆蓋矩陣與供 Stage 4 對接的 JSON Schema 規格表）。
4. **題庫升級與自動化 DoD 檢核腳本**：`docs/exam-bank/_tools/upgrade_and_validate_bank.py`（支援 `--check` 唯讀驗證模式，可冪等重跑）。
5. **講義與課程書同步補強**：
   - `docs/modules/M02_提示詞工程與對話管理.md`：補強 S04 Prompt Lab 探索／`Save prompt`（`Your saved prompts`）／`Copy` 分享與考前檢查點。
   - `docs/modules/M03_商務內容分析與會議協作.md`：新增 **S04 圖片、視覺元素與圖表生成（Designer / Image Generation）** 專節、補強 S05 會前準備（`Prepare for a meeting`）及 Lab 3B／檢查點。
   - `docs/curriculum/COURSE-DESIGN.md`：新增 **官方 Exam Sandbox（`aka.ms/examdemo`）考前 5 分鐘 4 步驟體驗指引**，並同步更新 60 題多題型模考說明。

## 2. Stage 1 六處考綱缺口補齊驗證

| 原缺口項目 | 講義補強位置 | 獨立命題題號與題型 |
| --- | --- | --- |
| `In-App Context` | `M01` S03 | **Q51**（`yesno`） |
| `Save prompt` 與 Prompt Lab 探索 | `M02` S04 | **Q53**（`multi`） |
| `Find / Rename / Delete chat` 對話管理 | `M02` S08 | **Q54**（`yesno`） |
| 圖片、視覺元素與圖表生成（Designer / Image Generation） | `M03` S04（新增專節） | **Q56**（`multi`） |
| 會前準備（`Prepare for a meeting`） | `M03` S03 & S05 | **Q57**（`yesno`） |
| Cowork `Input/Output folder` & `Step-by-step log` / `Progress bar` | `M04` S05 | **Q60**（`yesno`） |

## 3. DoD 實測驗證紀錄

- `python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py --check` → **PASS**：
  - Schema 與完整性：60 題全通過（0 錯誤），所有題目皆含 `type` 與非空 `enKeywords`。
  - 官方考綱覆蓋率：**30 / 30 條考點於講義與題庫皆為 `True`（0 GAP）**。
  - 選項均衡度：單選題 A=12 / B=13 / C=13 / D=12（偏差 ≤ 0.5）；是非題組 12 句 6 True / 6 False（50% / 50% 且 4 題組合不重複）；複選與配對順序皆已打散。
- 跨階段回歸檢核：
  - `python3 labs-assets/_tools/build_lab_assets.py --check` → **PASS**。
  - `node --check web-quiz-app/app.js && node --check web-quiz-app/questions-data.js` → **PASS**（刻意保留 `web-quiz-app/` v1.0 不受新題型干擾，留待 Stage 4 一併升級引擎與同步 `questions-data.js`）。

## 4. 下一步銜接（Stage 4）

- 升級 `web-quiz-app/` 至 v2.0：將 60 題同步至 `questions-data.js`，改造 `app.js` / `styles.css` / `index.html` 支援 4 種題型互動渲染與判分、雙語關鍵字開關（讀取 `enKeywords`）與 Exam Sandbox 體驗區，並以本地伺服器＋瀏覽器完成桌機與手機實機驗收。

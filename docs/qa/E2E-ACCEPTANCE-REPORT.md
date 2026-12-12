# Exam AB-730 課程專案｜Stage 6 端對端自動化總驗收報告

> **驗收日期**：2026-12-12  
> **發布目標版本**：`v2.0-ready-for-class`（0 基礎大專校院週末 12 小時認證課程開班完稿版）  
> **驗收執行腳本**：[`docs/qa/_tools/e2e_acceptance_check.py`](_tools/e2e_acceptance_check.py)（可隨時重跑回歸檢核）  
> **總判定**：**✅ 9 / 9 項全數通過（0 斷鏈、0 缺口、0 錯誤、0 警告）**

---

## 一、全專案七階段（Stage 0 ～ Stage 6）交付物總盤點

| 階段 | 核心交付物 | 實體路徑 | 狀態 |
| --- | --- | --- | --- |
| **Stage 0** | 單一事實來源知識庫（00_INDEX ～ 08）＋ 原始素材唯讀封存 | `docs/knowledge-base/`、`sources/ab730-complete-notes-00-08.docx` | ✅ 通過 |
| **Stage 1** | 12h 雙軌課程設計書 ＋ 四大考科教學講義與簡報腳本（M01–M04） | `docs/curriculum/COURSE-DESIGN.md`、`docs/modules/` | ✅ 通過 |
| **Stage 2** | 0 基礎名詞白話詞典、隨堂填空手冊（①–62＋考前 1 頁紙）與 6 份實作實體素材 | `docs/student-guide/`、`labs-assets/` | ✅ 通過 |
| **Stage 3** | 60 題四題型全真模擬題庫（30/30 官方考點 0 GAP）＋ 覆蓋／均衡報告 | `docs/exam-bank/questions.json`、`AB730_60Q_Mock_Exam.md`、`COVERAGE_AND_BALANCE_REPORT.md` | ✅ 通過 |
| **Stage 4** | 離線互動式刷題與考前速查網頁系統 v2.0（四題型、雙語提示、Exam Sandbox 指引） | `web-quiz-app/`（`index.html`、`app.js`、`questions-data.js`、`styles.css`） | ✅ 通過 |
| **Stage 5** | 全套 77 頁 16:9 視覺化實體授課簡報（Day 1 `41 頁`＋Day 2 & 衝刺 `36 頁`，100% 備忘稿） | `docs/slides/AB730_Day1_Unit0_M01_M02.pptx`、`AB730_Day2_M03_M04_Sprint.pptx` | ✅ 通過 |
| **Stage 6** | 端對端自動化總驗收腳本與報告 ＋ 開班前兩週行政與 IT 整備包 ＋ Git 發布標籤 | `docs/qa/E2E-ACCEPTANCE-REPORT.md`、`docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md` | ✅ 通過 |

---

## 二、九大端對端自動化驗收實測結果

執行指令：`python3 docs/qa/_tools/e2e_acceptance_check.py`

| # | 驗收維度 | 結果 | 實測數據與驗證重點 |
| --- | --- | --- | --- |
| 1 | **Markdown 跨檔相對連結檢查** | ✅ PASS | 掃描全專案 Markdown 文件，所有相對路徑連結 100% 有效（0 斷鏈） |
| 2 | **非歸檔文件實體路徑引用檢查** | ✅ PASS | 驗證所有現行文件之 `docs/`、`labs-assets/`、`web-quiz-app/`、`sources/` 實體路徑引用均存在（0 缺失） |
| 3 | **知識庫 SSOT 座標一致性** | ✅ PASS | `00_INDEX.md` 索引 8/8 檔 1:1 匹配；`questions.json` 全 60 題 `ref` 與 M01–M04 講義 11 處知識庫座標全數有效 |
| 4 | **題庫三端同步一致性** | ✅ PASS | `questions.json`（60 題）↔ `web-quiz-app/questions-data.js`（60 題，逐欄位深度比對 100% 一致）↔ `AB730_60Q_Mock_Exam.md`（60 題無缺漏重複） |
| 5 | **互動刷題網頁 v2.0 靜態完整性** | ✅ PASS | `index.html` 本地資產全數存在；包含 `https://aka.ms/examdemo`、4 種題型（`single`/`multi`/`yesno`/`match`）引擎與 `enKeywords` 雙語提示 |
| 6 | **素材 × 講義 × 填空 × 簡報對齊** | ✅ PASS | `labs-assets/` 6 份素材全對齊 M01–M04 與講師 README；填空手冊 ①–62 全覆蓋；雙日簡報合計 77 頁（備忘稿 77/77） |
| 7 | **過時文案清理與核心原則合規** | ✅ PASS | 0 殘留過時版本／未完成標記；`README.md` 與 `COURSE-DESIGN.md` 均明確載明 2026/10/20 考綱、2026/11/16 更名規則與「考照不需付費授權」原則 |
| 8 | **全專案既有自動化檢核回歸（6 項）** | ✅ PASS | 6/6 全通過（詳見下表） |
| 9 | **專案目錄與 Git 版控衛生檢查** | ✅ PASS | 無暫存鎖檔（`~$*`）、無 `.DS_Store` 或 `__pycache__` 滲入版控 |

### 既有 6 項自動化回歸測試明細

| 回歸項目 | 執行指令 | 實測結果 |
| --- | --- | --- |
| 題庫 Schema／考綱覆蓋／選項均衡 | `python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py --check` | ✅ PASS：60 題（D1=16 / D2=15 / D3=15 / D4=14；`single`=50, `yesno`=4, `match`=3, `multi`=3；單選 A12/B13/C13/D12；Yes/No 6T/6F；**30/30 考點 0 GAP**） |
| 課堂實作素材（`.txt` / `.xlsx`） | `python3 labs-assets/_tools/build_lab_assets.py --check` | ✅ PASS：Lab1 含注入句與 3 截止日；Lab3 髒資料含 14 處合併／3 列小計／2 空白標題；解答版為標準 `tblQ4Marketing`（A1:G19） |
| 刷題引擎語法檢查 | `node --check web-quiz-app/app.js` | ✅ PASS（0 語法錯誤） |
| 刷題資料語法檢查 | `node --check web-quiz-app/questions-data.js` | ✅ PASS（0 語法錯誤） |
| Day 1 簡報結構與爆版檢查 | `python3 docs/slides/_tools/build_day1_slides.py --check` | ✅ PASS：41 頁、41/41 備忘稿、1044 Shapes、6 Tables、**0 錯誤 0 警告** |
| Day 2＋衝刺簡報結構與爆版檢查 | `python3 docs/slides/_tools/build_day2_slides.py --check` | ✅ PASS：36 頁、36/36 備忘稿、955 Shapes、7 Tables、33/33 考點、24/24 Day 2 填空（㊴–62）、**0 錯誤 0 警告** |

---

## 三、Stage 6 驗收期間發現並修復項目清單

在首輪端對端自動掃描中，系統主動偵測並即時完成以下 5 項收斂修復：

1. **`README.md` 目錄樹與版本說明過時**：原第 23 行仍標記 `web-quiz-app/` 為「目前 v1.0 → Stage 4 升級 v2.0」，且未列出 Stage 5 簡報頁數與 Stage 6 行政／QA 交付物 → 已全面更新為 v2.0 完稿版並新增開班快速入口與一鍵驗收指令。
2. **`docs/curriculum/COURSE-DESIGN.md` 第五節配套清單缺漏**：尚未收錄 Stage 5 全套 77 頁 `.pptx` 簡報、Stage 4 刷題網 v2.0 升級細節與 Stage 6 整備包／驗收報告 → 已補齊並於第二節新增 `PRE-CLASS-OPS-AND-IT-CHECKLIST.md` 連結。
3. **`docs/exam-bank/AB730_50Q_Mock_Exam.md` 舊版誤用風險**：Stage 1 遺留之 50 題單選試卷與新版 60 題並存，易造成助教誤印 → 已於檔首加上顯眼「Stage 1 歷史歸檔提示」並導向正式版 `AB730_60Q_Mock_Exam.md`（保留檔案以維持歷史 checkpoint 引用完整）。
4. **`docs/ROADMAP.md` 路徑縮寫與階段狀態**：將「docs/modules/M01」、「docs/modules/M03」等舊縮寫補全為完整實體檔名（`docs/modules/M01_生成式AI基礎與資料保護.md`、`docs/modules/M03_商務內容分析與會議協作.md`），並將 Stage 6 狀態更新為 `✅ 完成`。
5. **新建開班整備與回歸自動化工具**：補齊開班倒數兩週（T-14 ～ T-0）行政／IT／考場／信件範本／突發狀況備援包（`docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md`）與可重複執行之一鍵總驗收腳本（`docs/qa/_tools/e2e_acceptance_check.py`）。

---

## 四、後續維運一鍵回歸驗收指令

凡日後更新考綱、調整題庫、修編講義或重新產生簡報，請於專案根目錄執行以下指令，確保維持 9/9 全數通過後再發布新版本：

```bash
python3 docs/qa/_tools/e2e_acceptance_check.py
```

---

## 五、正式開班發布簽核

- **專案版本標籤**：`v2.0-ready-for-class`
- **適用考綱基準**：Microsoft Exam AB-730（2026/10/20 修訂版考綱 ＋ 2026/11/16 Microsoft Copilot 更名過渡規則）
- **開班就緒結論**：全套教材、實作素材、60 題四題型題庫、離線互動刷題系統 v2.0、77 頁雙日視覺簡報與開班前兩週行政／IT 整備包已達 100% 端對端一致，**可正式交付學校系辦與授課講師開班使用**。

# Exam AB-730 認證課程建置藍圖（分階段層層推進規劃）

> **課程目標**：讓「完全 0 基礎」的大專校院學生，透過 **週末 12 小時（9 小時授課＋3 小時衝刺與考照）** 系統化跟學、跟做，穩定考取 **Microsoft Certified: AI Business Professional（Exam AB-730，700/1000）**。  
> **單一事實來源**：`docs/knowledge-base/00_INDEX.md` ～ `08_*.md`（2026/10/20 官方考綱＋2026/11/16 更名規則）。

---

## 一、上下文視窗與跨對話接續規範（Context Window Protocol）

為避免長對話膨脹造成品質衰退或上下文觸頂，本專案嚴格執行「**冷熱分流＋階段切分＋90% 上限前強制交接**」機制：

1. **新對話極簡啟動原則**：
   - 任何新對話**只需優先讀取** `docs/CURRENT-STATE.md`（≤ 60 行）與本檔對應之「單一目標 Stage」小節。
   - **禁止**一次全量載入 `docs/knowledge-base/01–08` 或完整題庫 JSON；一律先查 `00_INDEX.md` 再按需讀取指定章節。
2. **一階段一聚焦（不急進、不跨期硬塞）**：
   - 每個 Stage 獨立設計、產出並通過「驗收門檻（DoD）」後，才推進至下一個 Stage。
3. **接近 90% 上下文上限／階段結尾強制接續紀錄**：
   - 當對話接近上下文上限（預估達 85–90% 或單段累積大量產出／跨階段切換前），**立刻停止開啟新大任務**，並依序執行：
     1. 將本階段詳細決策、完成清單、驗證結果與未完項歸檔至冷層：`docs/checkpoints/YYYY-MM-DD-stageX-<slug>.md`。
     2. 原地覆寫熱層快照 `docs/CURRENT-STATE.md`（嚴守 **≤ 60 行、≤ 3,600 bytes**，且「下一步」第 1 條須寫明精簡必讀檔案與具體開工動作）。
     3. 主動提醒使用者使用 `/compact` 或直接開啟新對話並輸入：「請讀取 `docs/CURRENT-STATE.md` 接續執行」。

---

## 二、層層推進七階段總覽（Stage 0 ～ Stage 6）

| 階段 | 名稱 | 狀態 | 核心解決的問題 | 建議對話規模 |
| --- | --- | --- | --- | --- |
| **Stage 0** | 專案架構與單一事實來源建置 | ✅ 完成 | 原始筆記封存、拆分 00–08 知識庫、建立冷熱歸檔與藍圖 | 已歸檔 |
| **Stage 1** | 課程基線產出與 0 基礎壓力稽核 | ✅ 完成 | 12h 課程設計書、M01–M04 初稿、50 題單選、刷題網 v1.0、抓出 5 大斷層 | 已歸檔 |
| **Stage 2** | **0 基礎學員入門包與實體實作素材** | ✅ 完成 | 消除術語牆（白話詞典＋雙語表）、隨堂填空手冊、產出 `labs-assets/` 實體檔 | 1 對話（2 小批次） |
| **Stage 3** | **考綱補漏與 60 題多題型題庫升級** | ✅ 完成 | 補齊 6 處考綱漏網細項、擴充至 60 題、新增微軟真實互動題型（Yes/No・多選・配對） | 已歸檔 |
| **Stage 4** | **互動刷題系統 v2.0 與瀏覽器驗收** | ✅ 完成 | 網頁支援 4 種題型引擎、中英關鍵字提示、Exam Sandbox 指引與實機測試 | 已歸檔 |
| **Stage 5** | **視覺化實體授課簡報製作** | ✅ 完成 | 將 Unit 0＋M01–M04＋考前衝刺轉製為可投影簡報（含流程圖與決策樹） | 已歸檔 |
| **Stage 6** | **0 基礎端對端總驗收與開班整備** | ✅ 完成 | 跨檔連結／座標驗證、開班前兩週行政與 IT 檢核包定案、Git 正式發布 `v2.0-ready-for-class` | 已歸檔 |

---

## 三、各待執行階段詳細規格（新對話按需閱讀單節即可開工）

### Stage 2：0 基礎學員入門包與實體實作素材（P0 地基）
- **目標**：讓完全沒進過企業職場的 0 基礎大學生「聽得懂每個名詞、有真實檔案能動手做、邊聽邊記不失神」。
- **最小必讀輸入**：
  - `docs/CURRENT-STATE.md`
  - `docs/modules/M01_生成式AI基礎與資料保護.md` ～ `M04_預建代理與CopilotCowork.md`（僅讀實作單小節）
  - `docs/knowledge-base/00_INDEX.md`
- **交付產出**：
  1. `docs/student-guide/00_零基礎名詞白話詞典與雙語對照.md`（涵蓋 Entra ID、Tenant、Graph、Work IQ、ACL、DLP、Purview、EDP、Loop、SharePoint Embedded、MCP API、OAuth 2.0、OAL、GCC、Unified audit log 等，每詞皆附「校園生活比喻＋英文原文＋考題秒懂提示」）。
  2. `docs/student-guide/01_學員隨堂填空手冊與考前1頁紙.md`（對齊 Day 1 / Day 2 9 小時課堂節奏的挖空筆記＋可列印單頁考前速記卡）。
  3. `labs-assets/` 課堂實作實體素材包：
     - `Lab1_校園創業競賽簡章_含PromptInjection測試.md`（及對應 `.pdf` 或純文字版供免費版上傳測試 Citation check 與提示詞注入辨識）。
     - `Lab2_社團贊助提案素材與爛提示詞改寫單.md`。
     - `Lab3_待清理行銷報表_髒資料.xlsx`（刻意包含合併儲存格、空白標題、小計列）與 `Lab3_標準ExcelTable解答版.xlsx`（供學生親手清理並 `Ctrl+T` 驗證）。
     - `Lab4_CustomSkill_SKILL_範本.md`（符合 YAML frontmatter＋四維 100 分規範之標準範例）。
  4. 更新 `docs/modules/M01–M04` 實作任務單，補上實際檔案相對路徑與一步一步操作檢核點。
- **驗收門檻（DoD）**：
  - `.xlsx` 透過 Python (`openpyxl`) 驗證可正常開啟，髒資料版確含合併儲存格與小計列、解答版確為乾淨 Excel Table。
  - 所有實作單引用路徑均實際存在於 `labs-assets/`。

---

### Stage 3：考綱補漏與 60 題多題型題庫升級（P0 考綱完整度）
- **目標**：達成官方考綱 100% 無漏網覆蓋，並讓題型貼近微軟真實考場（消除只刷單選題進考場慌張的風險）。
- **最小必讀輸入**：
  - `docs/CURRENT-STATE.md`
  - `docs/checkpoints/2026-12-12-stage0-stage1-baseline.md`（6 處缺口清單）
  - `docs/exam-bank/questions.json`（僅檢查現有結構與統計，不需全量讀入對話）
- **交付產出**：
  1. 補齊 6 處考綱漏網細項並擴充至 **60 題**（In-App Context、Save prompt、Find/Rename/Delete chat、圖片與視覺元素生成、會前準備 Prepare for a meeting、Cowork Input/Output folder & Step-by-step log 審查）。
  2. 設計並加入 **3 種微軟真實互動題型**（計入 60 題或獨立 12 題互動專區，確保 `questions.json` Schema 向下相容）：
     - `single`（單選題）
     - `multi`（複選題，例如選 2–3 項必備前提）
     - `yesno`（是非題組，單一情境下 3 句 Yes/No 判斷）
     - `match`（情境配對題，例如 4 需求配對四大體驗、5 場景配對五大預建代理）
  3. 同步更新 `docs/modules/M03_商務內容分析與會議協作.md`（補圖片與視覺元素生成專節）與 `docs/curriculum/COURSE-DESIGN.md`（補官方 Exam Sandbox 考前操作 5 分鐘體驗步驟）。
  4. 重新生成 `docs/exam-bank/AB730_60Q_Mock_Exam.md` 與選項均衡驗證報告。
- **驗收門檻（DoD）**：
  - 跑考綱覆蓋率檢核腳本：所有官方考點在「講義」與「題庫」均為 `True`（0 個 GAP）。
  - 單選題 A/B/C/D 選項維持均衡分佈，所有新題型通過 JSON Schema 驗證。

---

### Stage 4：互動刷題系統 v2.0 與瀏覽器驗收（P0 工具體驗）
- **目標**：升級 `web-quiz-app/` 支援四種真實考場題型，並加入協助 0 基礎與英文版考生的輔助功能。
- **最小必讀輸入**：
  - `docs/CURRENT-STATE.md`
  - `docs/exam-bank/questions.json`（Schema 定義）
  - `web-quiz-app/index.html`、`web-quiz-app/app.js`
- **交付產出**：
  1. 同步最新 60 題多題型至 `web-quiz-app/questions-data.js`。
  2. 升級 `app.js` 與 `styles.css` 支援 `single` / `multi` / `yesno` / `match` 渲染、作答、計分、即時詳解與錯題本重練。
  3. 新增「**雙語考場關鍵字提示**」切換開關與「**微軟官方 Exam Sandbox 體驗指引**」區塊。
  4. 啟動本地伺服器並透過瀏覽器實測桌機與手機版面、模考交卷、錯題本持久化與零 Console 錯誤。
- **驗收門檻（DoD）**：
  - `node --check` 零錯誤、四種題型實測計分與解析正確、無跑版與無 Console 報錯。

---

### Stage 5：視覺化實體授課簡報製作（P1 教學呈現）
- **目標**：將講師文字腳本轉為可直接上台投影的專業視覺簡報，大幅降低 0 基礎學員認知負荷。
- **最小必讀輸入**：
  - `docs/CURRENT-STATE.md`
  - 依子批次逐份讀取 `docs/modules/M01_生成式AI基礎與資料保護.md` ～ `M04_預建代理與CopilotCowork.md`（建議拆為「子批 A：Unit 0 + M01 + M02」與「子批 B：M03 + M04 + 考前衝刺」以避免單輪過長）。
- **交付產出**：
  - `docs/slides/` 授課簡報檔（`.pptx` 或 Google Slides，含架構流程圖、決策樹、紅綠燈檢查表與講師備忘稿）。
- **驗收門檻（DoD）**：
  - 簡報總頁數與 9 小時授課節奏匹配（約每 5–7 分鐘 1 張核心投影片），每張重點清晰無文字爆版。

---

### Stage 6：0 基礎端對端總驗收與開班整備（P2 正式發布）
- **目標**：確認全套教材、實作檔、題庫與刷題網頁彼此零斷鏈、無過時資訊，產出開班行政檢核包並打上版本標籤。
- **交付產出**：
  - 自動化完整性檢查報告（檔案連結、知識庫座標、題庫同步一致性）。
  - 開班前兩週行政與 IT 整備清單定案。
  - Git 乾淨提交與版本標記（`v2.0-ready-for-class`）。

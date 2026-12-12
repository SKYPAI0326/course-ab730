# 階段歸檔：Stage 0 & Stage 1 基線建置與 0 基礎壓力稽核

- **日期**：2026-12-12
- **涵蓋階段**：Stage 0（架構初始化與知識庫拆解）＋ Stage 1（課程設計基線、50 題庫、刷題網頁 v1.0 與 0 基礎覆蓋率稽核）

## 1. 已完成成果與檔案路徑

1. **原始素材封存**：`sources/ab730-complete-notes-00-08.docx`（NotebookLM 匯出原檔，唯讀保存）。
2. **單一事實來源知識庫（9 檔）**：`docs/knowledge-base/00_INDEX.md` ～ `08_AB730_五日衝刺自學路線與實戰模擬題庫.md`（零遺漏拆分，對齊 2026/10/20 官方考綱與 2026/11/16 更名過渡註記）。
3. **12 小時課程設計書**：`docs/curriculum/COURSE-DESIGN.md`（大專週末 12 小時：Day 1 6h 授課 ＋ Day 2 上午 3h 授課 ＋ 下午 3h 易混淆快篩／45 分鐘全真模考／精講／45 分鐘正式考照；含方案 A/B/C 授權規劃）。
4. **四大考科單元講義初稿**：`docs/modules/M01_生成式AI基礎與資料保護.md` ～ `M04_預建代理與CopilotCowork.md`（含職場踩坑破冰、簡報分頁腳本、Track A/B 雙軌實作單）。
5. **50 題全真模擬題庫初版**：`docs/exam-bank/questions.json` 與 `docs/exam-bank/AB730_50Q_Mock_Exam.md`（D1=14, D2=12, D3=12, D4=12；選項均衡 A=12, B=13, C=13, D=12）。
6. **互動網頁刷題系統 v1.0**：`web-quiz-app/index.html`、`styles.css`、`app.js`、`questions-data.js`（已通過 `node --check` 驗證；支援 45 分鐘計時模考、1000 分制診斷、Day1/Day2 15 題檢核、專項練習、localStorage 錯題本與 6 大速查卡）。

## 2. 關鍵決策與官方查證紀錄

- **考照授權結論（已透過微軟官方文件查證）**：Exam AB-730 正式考場為 45 分鐘 No-Code 電腦化測驗（含選擇與互動題型），**考照本身不需持有付費 M365 Copilot 授權**；課堂實作採雙軌設計，學校可依預算選擇零額外採購（方案 A）或分組共用 10–15 組教育版付費授權（方案 B，最推薦）。
- **命名過渡原則**：2026/11/16 起產品更名為「Microsoft Copilot」，考題中出現「Microsoft 365 Copilot」時，僅在明確涉及授權指派時解讀為 `Microsoft 365 Copilot license`。

## 3. 0 基礎壓力稽核發現（驅動 Stage 2–5 藍圖）

透過腳本逐條比對考綱與初學者視角，確認以下 5 項必須在後續階段依序補齊的缺口：
1. **術語牆斷層**：缺 0 基礎名詞白話詞典與中英雙語對照（15+ 企業專有名詞）及隨堂填空手冊 → **排入 Stage 2**。
2. **實體實作素材缺失**：`M01–M04` 實作單提及之模擬簡章、待清理 Excel 髒資料表（合併儲存格＋小計列）、`SKILL.md` 範例檔尚未建立 → **排入 Stage 2**。
3. **6 處考綱細項漏網**：
   - `In-App Context`（題庫未獨立命題）
   - `Save prompt` 儲存提示詞與 Prompt Lab 探索（講義與題庫需補強）
   - `Find / Rename / Delete chat` 對話歷史管理（題庫未命題）
   - `圖片、視覺元素與圖表生成（Designer / Image Generation）`（M03 需補專節＋題庫命題）
   - `Prepare for a meeting` 會前準備（題庫未獨立命題）
   - `Cowork Input/Output folder & Step-by-step log / Progress bar` 介面審查（題庫未獨立命題）
   → **排入 Stage 3**。
4. **題型單一**：目前 50 題全為單選題，缺少微軟真實考場的 Yes/No 是非題組、Multi-select 多選題、情境配對題與 Exam Sandbox 指引 → **排入 Stage 3（題庫）＋ Stage 4（網頁引擎）**。
5. **實體簡報待產出**：`M01–M04` 尚為文字腳本，需轉製為帶流程圖與決策樹的視覺簡報 → **排入 Stage 5**。

## 4. 下一步銜接
- 進入 **Stage 2**：優先產出 `docs/student-guide/`（0 基礎白話詞典＋隨堂填空手冊）與 `labs-assets/` 實體練習檔。

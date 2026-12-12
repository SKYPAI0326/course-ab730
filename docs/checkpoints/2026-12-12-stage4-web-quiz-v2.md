# Stage 4 歸檔：互動刷題系統 v2.0 升級與瀏覽器端對端驗收

> **完成日期**：2026-12-12  
> **目標**：同步 60 題多題型題庫至 `web-quiz-app/`，升級刷題系統 v2.0 支援微軟官方四種題型（`single` / `multi` / `yesno` / `match`）、雙語考場關鍵字開關與官方 Exam Sandbox 5 分鐘體驗指引，並通過桌機／手機瀏覽器端對端實測。

---

## 一、交付產出與檔案異動

1. **自動化題庫同步機制升級**：`docs/exam-bank/_tools/upgrade_and_validate_bank.py`
   - 新增 `render_web_questions_js()`，執行腳本時自動同步 `docs/exam-bank/questions.json` → `web-quiz-app/questions-data.js`。
   - `--check` 唯讀驗證模式同步檢核前端 `questions-data.js` 與單一事實來源 `questions.json` 完全一致。
2. **前端題庫同步**：`web-quiz-app/questions-data.js`
   - 已升級為完整 60 題 v2.0 資料（`single`: 50、`multi`: 3、`yesno`: 4、`match`: 3，含 `type` 與 `enKeywords` 欄位）。
3. **互動刷題系統 v2.0 升級**：
   - `web-quiz-app/index.html`：新增頂部「雙語關鍵字開關」、獨立分頁「考場沙盒指引（`#view-sandbox`）」、首頁 Exam Sandbox 導流卡、「互動題型專攻（10 題）」快捷入口、題型標籤／雙語關鍵字列／確認作答列與成績頁「各題型作答表現摘要」。
   - `web-quiz-app/app.js`：重構四種題型渲染、互動、計分、即時詳解與錯題本引擎；補齊 HTML 安全跳脫 `escapeHtml()`＋行內程式碼 `formatRichText()`（修復原 v1.0 中 `<name>` / `<skill-name>` 被當成 HTML 標籤吞掉的問題）；向下相容舊版 `localStorage`（`ab730_study_state_v1`）。
   - `web-quiz-app/styles.css`：新增複選方框與漏選／誤選徽章、是非題組雙按鈕卡片、配對題候選池（支援拖曳、點擊配對與無障礙下拉選單）、雙語關鍵字晶片、Exam Sandbox 檢核清單與手機版 RWD 樣式（於 `<=640px` 改為非固定頂欄以釋放閱讀空間）。

---

## 二、核心功能與關鍵設計決策

- **四種題型判分與操作體驗**：
  - `single`（單選）：練習模式點選即判分與顯示詳解；模考模式可反覆改選。
  - `multi`（複選）：方框勾選並顯示 `已選 X / N 項`，練習模式選滿後按「確認作答並查看解析」批改，明確標示「✓ 正確／漏選／✗ 誤選」。
  - `yesno`（是非題組）：3 句逐句提供高對比「是 (Yes) / 否 (No)」按鈕，須 3 句全對得分，批改後逐句顯示正誤與多行對照詳解。
  - `match`（情境配對）：同時支援桌機拖曳（Drag-and-Drop）、點擊卡片指派（Tap-to-assign）與 `<select>` 下拉選單，並對重複指派同一項目顯示提醒，兼顧桌機手感、手機單指操作與無障礙相容。
- **雙語考場關鍵字開關（`enKeywords`）**：
  - 全域狀態同步頂部切換鈕、首頁核取方塊、作答頁迷你開關與快捷鍵 `K`，持久化於 `localStorage`，並即時控制作答頁、詳解區、結果檢討與錯題本的英文關鍵字晶片顯示。
- **Exam Sandbox 5 分鐘體驗指引**：
  - 完整對齊 `COURSE-DESIGN.md` 第 4.5 節，內建 `https://aka.ms/examdemo` 連結、4 步驟持久化互動檢核清單、四種題型操作避坑表與一鍵進入本站 10 題互動題型演練。
- **防雙重計次與錯題本持久化**：
  - 透過 `session.revealed` 與 `session.recorded` 追蹤練習／模考批改狀態，確保任何題型答錯皆正確寫入錯題本、重練答對自動移出且不重複計次。

---

## 三、DoD 驗收結果（全數通過）

1. **靜態語法與同步檢查**（`run_checks` 3/3 PASS）：
   - `node --check web-quiz-app/app.js`：PASS
   - `node --check web-quiz-app/questions-data.js`：PASS
   - `python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py --check`：PASS（60 題、30/30 考點 0 GAP、`questions-data.js` 100% 同步）
2. **本地伺服器（`http://127.0.0.1:8730/`）瀏覽器實機驗收**（7/7 PASS，**0 Console 錯誤、0 未捕捉頁面錯誤**）：
   - 桌機 `1280x800`：首頁 60 題統計／組成列、雙語開關全域同步、Exam Sandbox 檢核勾選與重整持久化、速查卡 `<name>` 字面渲染皆通過。
   - 四題型練習與批改：實測 Q01（單選答錯）、Q51（是非全對）、Q52（配對全對）、Q53（複選答錯含漏選標記）、Q54（是非答錯）、Q55（複選全對）、Q58（配對答錯），計分、解析與成績診斷頁（領域條＋題型卡）全數正確。
   - 錯題本與重練：四類錯題皆正確顯示與重整持久化；錯題重練答對 Q01 後錯題數由 4 自動減為 3。
   - 60 題全真模考：倒數計時 45:00 啟動、作答不提前顯示詳解、交卷後正確呈現千分制分數與四領域／四題型診斷。
   - 手機 `390x844`：首頁、沙盒頁、是非題、配對題與成績頁皆 0 水平溢出、無裁切重疊；並依實測回饋於 `<=640px` 解除頂欄 sticky 固定以提升手機閱讀視野。
3. **未完成／遺留事項**：無阻塞項；可無縫進入 Stage 5 視覺化實體授課簡報製作（建議依藍圖拆分子批 A：`Unit 0 + M01 + M02` 與子批 B：`M03 + M04 + 考前衝刺`）。

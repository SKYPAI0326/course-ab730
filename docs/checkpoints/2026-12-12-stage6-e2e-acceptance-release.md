# 階段歸檔：Stage 6 0 基礎端對端總驗收與開班整備（正式發布 `v2.0-ready-for-class`）

- **日期**：2026-12-12
- **涵蓋階段**：Stage 6（全專案端對端跨檔連結／知識庫座標／題庫三端同步／過時文案總驗收、產出開班前兩週行政與 IT 整備檢核包、完成 Git 初始提交與 `v2.0-ready-for-class` 版本標記）

## 1. 已完成交付清單

1. **端對端自動化總驗收腳本**：`docs/qa/_tools/e2e_acceptance_check.py`
   - 單一指令涵蓋 9 大驗收維度：Markdown 相對連結（0 斷鏈）、非歸檔文件實體路徑引用、知識庫 `00_INDEX`～`08` SSOT 座標一致性、題庫三端（JSON ↔ Web JS ↔ 60Q MD）逐欄位深度比對、刷題網 v2.0 靜態完整性、素材×講義×填空（①–62）×雙日簡報（77 頁）對齊、過時文案與 2026 考綱／更名／免付費考照原則合規、6 項既有自動化腳本回歸、Git 版控衛生檢查。
2. **端對端自動化總驗收報告**：`docs/qa/E2E-ACCEPTANCE-REPORT.md`
   - 彙整 Stage 0–6 交付盤點、9/9 實測數據、Stage 6 發現並修復之 5 項問題與日後維運回歸指令。
3. **開班前兩週行政與 IT 整備檢核包**：`docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md`
   - 含開班方案 A/B/C 快速決策表、T-14 ～ T-0 倒數兩週行政與 IT 檢查表（含 Cowork 預設關閉開通、Teams 轉錄＋Loop、New Outlook、防火牆白名單與考場預約）、5 大突發狀況 Plan B 備援手冊、可直接複製寄發之「T-7 學員行前通知信範本」與檔案發放權限分級表（防止 `labs-assets/00_README_素材清單與講師解答.md` 外流）。
4. **跨檔同步與收斂修復**：
   - `README.md`：更新目錄樹為 Stage 0–6 完稿版、移除過時 `v1.0` 標記、補上開班快速入口與一鍵驗收指令。
   - `docs/curriculum/COURSE-DESIGN.md`：第二節補入 `PRE-CLASS-OPS-AND-IT-CHECKLIST.md` 連結；第五節補齊 Stage 5 全套 77 頁簡報、Stage 4 刷題網 v2.0 與 Stage 6 整備／QA 交付物。
   - `docs/exam-bank/AB730_50Q_Mock_Exam.md`：檔首加入顯眼「Stage 1 歷史歸檔提示」並導向正式版 `AB730_60Q_Mock_Exam.md`。
   - `docs/ROADMAP.md`：補全 `docs/modules/M01` 與 `M03` 完整實體檔名，更新 Stage 6 狀態為 `✅ 完成`。

## 2. 驗收實測結果（DoD 全通過）

- `python3 docs/qa/_tools/e2e_acceptance_check.py` → **9 / 9 PASS（0 斷鏈、0 缺口、0 錯誤、0 警告）**：
  - `upgrade_and_validate_bank.py --check`：60 題、30/30 官方考點 0 GAP、單選 A12/B13/C13/D12、Yes/No 6T/6F。
  - `build_lab_assets.py --check`：Lab1 注入句與截止條件、Lab3 髒資料／解答版（`tblQ4Marketing` A1:G19）全通過。
  - `node --check web-quiz-app/app.js && node --check web-quiz-app/questions-data.js`：0 語法錯誤，且 `questions-data.js` 與 `questions.json` 60 題逐欄位 100% 同步。
  - `build_day1_slides.py --check`（41 頁、41/41 備忘稿、0 錯 0 警）＆ `build_day2_slides.py --check`（36 頁、36/36 備忘稿、33/33 考點、24/24 填空 ㊴–62、0 錯 0 警）。

## 3. Git 發布與版本標記

- 分支：`main`（完成全套 Stage 0–6 乾淨初始提交）
- 附註標籤（Annotated Tag）：`v2.0-ready-for-class`
- 工作樹狀態：乾淨（0 未追蹤雜訊、0 未提交變更）

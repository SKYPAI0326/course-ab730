# 目前狀態（CURRENT-STATE）

> 最後更新：2026-12-12｜目前階段：全階段（Stage 0–6）完稿發布 `v2.0-ready-for-class`，可正式開班

## 現況摘要
- 目標：為 **0 基礎大專生** 打造週末 12h（9h 授課＋3h 模考考照）Exam AB-730 課程至開班完稿。
- 已完成：9 檔知識庫、12h 課程書、M01–M04、入門包、6 份 Lab 素材、60 題四題型題庫（0 GAP）、刷題網 v2.0、全套 77 頁雙日簡報（0 錯 0 警）、開班前兩週行政／IT 整備包與 9/9 端對端總驗收。
- Git 狀態：`main` 分支已完成初始提交並標記 `v2.0-ready-for-class`（工作樹乾淨）。

## 下一步（Next Actions）
1. **[開班整備]** 依 `docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md` 啟動 T-14 行政與校方 IT 開通作業；日後更新任何教材後，跑 `python3 docs/qa/_tools/e2e_acceptance_check.py` 確認 9/9 通過。
2. **[選配維護]** 若微軟後續修訂 AB-730 考綱，先更新 `docs/knowledge-base/`（單一事實來源）再同步講義、題庫與簡報並重打版本標籤。

## 最近完成階段（保留近 3–5 筆）
- 2026-12-12：Stage 6 完成，9/9 端對端總驗收、開班整備包與 `v2.0-ready-for-class` 發布 → [stage6](checkpoints/2026-12-12-stage6-e2e-acceptance-release.md)。
- 2026-12-12：Stage 5B 完成，Day 2＋衝刺簡報 36 頁（0 錯 0 警、33/33 考點、填空 ㊴–62）→ [stage5b](checkpoints/2026-12-12-stage5b-day2-slides.md)。
- 2026-12-12：Stage 5A 完成，Day 1 簡報 41 頁與 `slide_kit.py`（0 錯 0 警）→ [stage5a](checkpoints/2026-12-12-stage5a-day1-slides.md)。
- 2026-12-12：Stage 4 完成，刷題系統 v2.0（四題型、雙語提示、Sandbox）實測 0 錯 → [stage4](checkpoints/2026-12-12-stage4-web-quiz-v2.md)。
- 2026-12-12：Stage 3 完成，60 題四題型與 6 缺口補齊（30/30 考點 0 GAP）→ [stage3](checkpoints/2026-12-12-stage3-exam-bank-60q.md)。

## 有效決策與限制
- **一鍵總驗收**：`python3 docs/qa/_tools/e2e_acceptance_check.py`（涵蓋連結、座標、題庫同步、素材、JS 與雙日簡報）。
- **發放邊界**：切勿將 `labs-assets/00_README_素材清單與講師解答.md` 發給學員。
- **授權與命名**：考照不需付費授權；實作 Track A/B；「Microsoft 365 Copilot」除指授權外解讀為「Microsoft Copilot」。

## 深入紀錄索引（冷存檔，按需讀取）
- [Stage 6 端對端總驗收與發布](checkpoints/2026-12-12-stage6-e2e-acceptance-release.md)：9/9 驗收、開班整備包與 Git 標籤。
- [Stage 5B Day 2＋衝刺簡報](checkpoints/2026-12-12-stage5b-day2-slides.md)：36 頁（M03/M04/6 大對照/Sandbox）。
- [Stage 5A Day 1 視覺化簡報](checkpoints/2026-12-12-stage5a-day1-slides.md)：41 頁與 `slide_kit.py`。
- [Stage 4 互動刷題系統 v2.0](checkpoints/2026-12-12-stage4-web-quiz-v2.md)：四題型引擎與實測。
- [Stage 3 考綱補漏與 60 題題庫](checkpoints/2026-12-12-stage3-exam-bank-60q.md)：6 缺口補齊與 DoD。
- [Stage 2 入門包與實作素材](checkpoints/2026-12-12-stage2-student-guide-labs.md)：Lab 數據與 DoD。
- [Stage 0 & 1 基線與稽核](checkpoints/2026-12-12-stage0-stage1-baseline.md)：初版產出與 5 大斷層。

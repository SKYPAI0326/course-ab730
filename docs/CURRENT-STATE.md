# 目前狀態（CURRENT-STATE）

> 最後更新：2026-12-12｜目前階段：Slidev 白板風 HTML 講師簡報與電子書互動學員講義完稿，待確認後提交 Git

## 現況摘要
- 目標：為 **0 基礎大專生** 打造週末 12h Exam AB-730 課程；Stage 0–6 已發布 `v2.0-ready-for-class`。
- 最新完成：Slidev 極簡白板風 [AB730_講師授課簡報.html](slides/AB730_%E8%AC%9B%E5%B8%AB%E6%8E%88%E8%AA%B2%E7%B0%A1%E5%A0%B1.html)（55 頁、均字數 114.2、Fragments 53 頁、預設全畫面＋自動隱藏 HUD、`S` 鍵獨立副螢幕視窗＋`N` 鍵側欄、55/55 備忘稿、62/67 填空解答）。
- 同步交付：單檔電子書互動講義 [AB730_互動式學員講義.html](student-guide/AB730_%E4%BA%92%E5%8B%95%E5%BC%8F%E5%AD%B8%E5%93%A1%E8%AC%9B%E7%BE%A9.html)（30/30 考點、4 張 SVG、75 名詞浮窗、詞典 3+80+14、67 格雙模式填空）。
- 總驗收：`e2e_acceptance_check.py` **9/9 PASS**（含回歸測試 **8/8 PASS**）；相關檔案尚未提交 Git。

## 下一步（Next Actions）
1. **[版控提交]** 視需要提交本次電子書互動學員講義與 Slidev 講師 HTML 授課簡報相關檔案至 `main`。
2. **[開班整備]** 依 `docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md` 啟動課前 LMS 上架與帳號開通作業。

## 最近完成階段（保留近 3–5 筆）
- 2026-12-12：完成 Slidev 極簡白板風 HTML 講師簡報重構（低密度大字、Fragments、獨立副螢幕視窗）→ [html-slides](checkpoints/2026-12-12-html-instructor-slides.md)。
- 2026-12-12：完成電子書互動學員講義與閱讀體驗優化（19px/字級可調/暖紙低對比/字卡填空）→ [handout](checkpoints/2026-12-12-interactive-html-handout.md)。
- 2026-12-12：Stage 6 完成，9/9 驗收、開班整備包與 `v2.0-ready-for-class` 發布 → [stage6](checkpoints/2026-12-12-stage6-e2e-acceptance-release.md)。
- 2026-12-12：Stage 5B 完成，Day 2＋衝刺簡報 36 頁（0 錯 0 警）→ [stage5b](checkpoints/2026-12-12-stage5b-day2-slides.md)。

## 有效決策與限制
- **一鍵總驗收**：`python3 -B docs/qa/_tools/e2e_acceptance_check.py`。
- **發放邊界**：學員版勿含 `labs-assets/00_README_素材清單與講師解答.md` 與 `Lab3_標準ExcelTable解答版.xlsx`。
- **授權與命名**：免付費授權可考照；「Microsoft 365 Copilot」除指授權外解讀為「Microsoft Copilot」。

## 深入紀錄索引（冷存檔，按需讀取）
- [講師授課單檔離線 HTML 簡報](checkpoints/2026-12-12-html-instructor-slides.md)
- [電子書互動學員講義與 HTML 簡報規格](checkpoints/2026-12-12-interactive-html-handout.md)
- [Stage 6 端對端總驗收與發布](checkpoints/2026-12-12-stage6-e2e-acceptance-release.md)
- [Stage 5B Day 2＋衝刺簡報](checkpoints/2026-12-12-stage5b-day2-slides.md)
- [Stage 5A Day 1 視覺化簡報](checkpoints/2026-12-12-stage5a-day1-slides.md)
- [Stage 4 互動刷題系統 v2.0](checkpoints/2026-12-12-stage4-web-quiz-v2.md)
- [Stage 3 考綱補漏與 60 題題庫](checkpoints/2026-12-12-stage3-exam-bank-60q.md)
- [Stage 2 入門包與實作素材](checkpoints/2026-12-12-stage2-student-guide-labs.md)
- [Stage 0 & 1 基線與稽核](checkpoints/2026-12-12-stage0-stage1-baseline.md)

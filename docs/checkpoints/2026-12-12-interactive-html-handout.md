# Checkpoint｜電子書長文式互動學員講義與 HTML 簡報接續規格（2026-12-12）

## 已完成交付
- **電子書互動學員講義**：`docs/student-guide/AB730_互動式學員講義.html`（183,638 bytes，單檔離線可用）
- **SSOT 建置與驗證腳本**：`docs/student-guide/_tools/build_interactive_handout.py`
  - 動態解析 `00_零基礎名詞白話詞典與雙語對照.md`（地基 3 件事＋A–H 80 詞＋I 區 14 觸發字）、`01_學員隨堂填空手冊與考前1頁紙.md`（67 格互動填空＋8 項自我檢核＋23 條考前 1 頁紙）、`M01`–`M04`（僅學員安全素材與操作檢核點，嚴格排除講師解答與 `Lab3_標準ExcelTable解答版.xlsx`）及 `07_AB730_高頻情境決策矩陣與易混淆概念對照.md`（6 大鐵律）。
  - **閱讀與互動設計**：
    - 左側固定目錄（Scroll-Spy）＋ 中央暖紙閱讀區（`760px` 適讀欄寬、低對比護眼色票 `--bg: #f3f2ee`、`--paper: #fcfbf9`、`--primary: #476b8a`）。
    - 預設 `19px` 大字體，頂部提供 `A- / A+` 四段縮放（`17 / 19 / 21 / 23px`）並存於 `localStorage`。
    - 4 張低飽和內嵌 SVG 教學圖解、75 處文中名詞即時白話氣泡浮窗、右側滑出詞典抽屜與閃卡、67 格填空「字卡點選／自行輸入」雙模式、10 秒情境快查與專屬 `@media print` A4 單頁考前 1 頁紙。
    - 每小節採「先懂概念（無英文縮寫引導）→ 短段落條列＋考點 → 本節記住這 1 句」結構，全章 `<p>` 皆 `<= 220` 字且覆蓋 30/30 官方考點。

## 驗證紀錄
- `python3 -B docs/student-guide/_tools/build_interactive_handout.py --check`：**PASS**
- `python3 -B docs/qa/_tools/e2e_acceptance_check.py`：**9/9 PASS**

## 未提交 Git 檔案（待一併提交）
- `docs/student-guide/AB730_互動式學員講義.html`
- `docs/student-guide/_tools/build_interactive_handout.py`
- `docs/checkpoints/2026-12-12-interactive-html-handout.md`
- `docs/CURRENT-STATE.md`

## 下一任務接續規格：講師授課用 HTML 投影片
- **目標產出**：`docs/slides/AB730_講師授課簡報.html` 與建置驗證腳本 `docs/slides/_tools/build_html_slides.py`（支援 `--check`）。
- **內容來源與風格**：以 `docs/student-guide/_tools/build_interactive_handout.py` 的低對比暖紙護眼色系、4 張柔和 SVG 圖解與 30/30 考點結構為基礎，結合 `docs/slides/README.md` 與 `docs/modules/M01`–`M04` 的雙日授課節奏（Unit 0 + M01–M04 + 6 大易混淆對照 + 模考與 Exam Sandbox 指引）。
- **講師互動功能**：單檔離線、16:9 簡報舞台、鍵盤左右/空白鍵翻頁、目錄總覽（G）、`A- / A+` 字級調整、一鍵切換「學員投影／講師備忘稿與計時器面板」（含對應填空題號與破冰/Lab 解答揭示）。

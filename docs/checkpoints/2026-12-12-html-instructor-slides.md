# Checkpoint｜講師授課單檔離線 HTML 投影片（Slidev 白板極簡版 v2｜2026-12-12）

## 已完成交付
- **單檔離線 HTML 講師簡報**：`docs/slides/AB730_講師授課簡報.html`（180,078 bytes，0 外部 CDN 依賴）
- **Slidev 教學極簡白板風重構**：
  - 深劇院外框（`#181a1f`）＋ 暖白板 16:9 畫布（`1280×720`，`#fcfbf8`），無框大字排版（`40–54px` 標題、`48–52px` 大數字、`21–26px` 內文）、大量留白與柔和重點色塊（`.hl` / `.hl-sage` / `.hl-warn` / `.hl-danger`）。
  - **文字密度瘦身**：透過精簡關鍵詞與 `class="frag"` 漸進式揭露（53 頁啟用 Fragments），全冊平均每頁純文字由初版大幅降至 **114.2 字**（最大單頁 S04 為 **171 字**），完整台詞與解說移至講師備忘稿。
  - **純淨全畫面＋自動隱藏 HUD＋雙模式講師控制台**：
    - 預設隱藏頂欄與側欄，滑鼠移至螢幕底部邊緣才浮現半透明控制膠囊（HUD）。
    - 支援 **獨立副螢幕演講者視窗（`S` 鍵，`window.opener` 雙向即時同步）** 與 **單螢幕右側面板（`N` 鍵）**，包含倒數計時器（`T`）、累計碼錶、備忘稿、對應學員填空解答（`1`–`62` / 67 格）、破冰/Lab 解答預覽與同步揭曉（`R`）、55 頁總覽（`G`）、詞典抽屜（`D`）、`A-/A+` 四段字級與 55 頁 16:9 `@media print`。
- **建置與模組化資料腳本**：
  - `docs/slides/_tools/build_html_slides.py`（SSOT 動態解析、Slidev 樣式與互動引擎、`--check` 含文字密度守門檢查）
  - `docs/slides/_tools/html_slides_day1.py`（S01–S31 共 31 頁：Unit 0 ＋ M01 ＋ M02 ＋ Day 1 小測，覆蓋填空 `1`–`38` 與圖 1/2 柔和 SVG）
  - `docs/slides/_tools/html_slides_day2.py`（S32–S55 共 24 頁：Day 2 ＋ M03 ＋ M04 ＋ 6 大快篩 ＋ 6 大鐵律 ＋ 模考/Exam Sandbox/考照，覆蓋填空 `39`–`62` 與圖 3/4 柔和 SVG）
- **文件與總驗收同步**：
  - 更新 `docs/slides/README.md` 與 `docs/qa/_tools/e2e_acceptance_check.py`（回歸測試擴充至 8 項）。

## 驗證紀錄
- `python3 -B docs/slides/_tools/build_html_slides.py --check`：**PASS**（55 頁、均字數 114.2、最大 S04 171 字、Fragments 53 頁、備忘稿 55/55、4 張柔和 SVG、填空 62/62 題 67 格、詞典 3+80+14、考點 41/41、11 條本地連結皆有效、JS 語法 0 誤）
- `python3 -B docs/student-guide/_tools/build_interactive_handout.py --check`：**PASS**
- `python3 -B docs/qa/_tools/e2e_acceptance_check.py`：**9/9 PASS（回歸 8/8 PASS）**

## 待提交 Git 檔案
- `docs/student-guide/AB730_互動式學員講義.html`
- `docs/student-guide/_tools/build_interactive_handout.py`
- `docs/checkpoints/2026-12-12-interactive-html-handout.md`
- `docs/slides/AB730_講師授課簡報.html`
- `docs/slides/_tools/build_html_slides.py`
- `docs/slides/_tools/html_slides_day1.py`
- `docs/slides/_tools/html_slides_day2.py`
- `docs/slides/README.md`
- `docs/qa/_tools/e2e_acceptance_check.py`
- `docs/checkpoints/2026-12-12-html-instructor-slides.md`
- `docs/CURRENT-STATE.md`

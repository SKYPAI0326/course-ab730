# Stage 5 子批 A 歸檔：Day 1 視覺化授課簡報（Unit 0＋M01＋M02）

> **完成日期**：2026-12-12  
> **目標**：將 Day 1（6.0 小時：Unit 0＋Module 1A/1B＋Module 2A/2B＋階段小測）文字腳本轉製為高對比、全原生可編輯的 16:9 視覺化實體授課簡報，並建立可跨子批復用的設計系統與自動爆版檢核器。

---

## 一、交付產出與檔案清單

1. **可復用視覺簡報引擎與檢核器**：`docs/slides/_tools/slide_kit.py`
   - 統一 Microsoft Fluent 教室投影主題色票（高對比淺底內容頁＋深藍封面／章節頁＋紅綠燈安全色系）、`Microsoft JhengHei UI` 繁中／英文雙語排版設定。
   - 內建原生可編輯向量元件：`add_cover_slide`、`add_section_slide`、`add_card`、`add_callout`、`add_styled_table`、`add_traffic_light_row`、`add_arrow`、`add_pill`，供 **Stage 5 子批 B（Day 2）直接匯入復用**。
   - 內建自動化驗證器 `validate_pptx()`：檢核頁數區間、100% 講師備忘稿覆蓋率、所有圖形邊界（不超出 13.333×7.5 吋）與 CJK/Latin 文字盒溢位偵測。
2. **Day 1 模組化建置腳本**：
   - `docs/slides/_tools/day1_part1_u0_m1.py`（Slides 01–21：Unit 0＋Module 1A/1B）
   - `docs/slides/_tools/day1_part2_m2_quiz.py`（Slides 22–41：Module 2A/2B＋階段小測與收官）
   - `docs/slides/_tools/build_day1_slides.py`（一鍵建置＋`--check` 唯讀驗證）
3. **Day 1 實體授課簡報**：`docs/slides/AB730_Day1_Unit0_M01_M02.pptx`（**41 頁**，210.3 KB，1,044 個原生向量形狀、6 張樣式化對照表、41/41 完整講師備忘稿）。
4. **簡報目錄與教學配速指南**：`docs/slides/README.md`（收錄 41 頁節奏表、視覺元件索引、填空題號 ①–㊳ 對應與維護指令）。

---

## 二、視覺化教學架構與重點圖表

- **節奏匹配**：Day 1 實際課堂時間 340 分鐘（扣除 20 分鐘課間休息），41 頁中 33 頁核心授課頁對應約 230 分鐘講授，平均每核心頁 **~6.9 分鐘**，貼合 DoD（每 5–7 分鐘 1 頁）。
- **核心視覺圖表清單**：
  - Unit 0：兩日 12h 作戰地圖＋四大考科配重橫條圖（S02）、2026 兩大改版 KPI 卡（S03）、45 分鐘三步驟秒殺流程圖（S05）。
  - Module 1：更名過渡 VS 卡（S08）、**雙重接地五段式架構流程圖**（S09）、三大上下文卡片（S10）、**四大體驗四階階梯與 10 秒決策樹**（S11）、五大 App 邊界掃雷表（S12）、免費 vs. 付費授權邊界表（S13）、負責任 AI 六原則矩陣（S16）、三大風險→緩解流程（S17）、**EDP 三大保護鎖架構圖**（S18）、**Module 1 紅綠燈合規檢查表**（S19）。
  - Module 2：GCSE 四格拼圖（S24）、爛提示詞 vs. 滿分改寫前後對照（S25）、**模型選擇決策儀表板**（S26）、`/` ContextIQ 三大紅燈限制（S27）、**Prompt Lab 四步循環圖**（S28）、**Scheduled Prompts 紅綠燈檢查**（S29）、Memory／自訂指令／Temporary Chat 三欄對照（S32）、圖書館 vs. 專案書房視覺比喻（S34）、**Copilot Notebooks 四大紅牌警示卡**（S35）、Pages vs. Notebooks vs. Scheduled Prompts 決策表（S36）。
  - 互動演練：含實習生小明／小美與阿強開場踩坑情境、Lab 1A/1B/2A/2B 雙軌操作單與獨立解答揭曉頁，以及 15:30 階段小測引導頁。

---

## 三、DoD 驗收結果（全數通過）

1. **自動化結構與防爆版檢核**（`python3 docs/slides/_tools/build_day1_slides.py --check`）：
   - `Slides=41 | SpeakerNotes=41/41 | Shapes=1044 | Tables=6 | Errors=0 | Warnings=0`（首次建置自動抓出 8 處 CJK 標題／副標折行溢位，微調字級與盒高後歸零通過）。
2. **OOXML 完整性與考點／填空覆蓋稽核**：
   - `zipfile.testzip()`：PASS（無損毀項目）。
   - Day 1 學員隨堂填空手冊題號 `①`–`㊳`：**38/38 完整覆蓋**。
   - 14 項核心關鍵考點（雙重接地、決策樹、紅綠燈、EDP、Fairness/Inclusiveness、GCSE、Anthropic Claude、ContextIQ、Prompt Lab、Scheduled Prompts、Temporary Chat、SharePoint Embedded、OneNote 等）：全數檢出通過。
3. **未完成／交接事項（Stage 5 子批 B）**：
   - 復用 `docs/slides/_tools/slide_kit.py` 產出 `docs/slides/AB730_Day2_M03_M04_Sprint.pptx`（Module 3＋Module 4＋6 大易混淆對照＋Exam Sandbox 引導）並更新 `docs/slides/README.md`。

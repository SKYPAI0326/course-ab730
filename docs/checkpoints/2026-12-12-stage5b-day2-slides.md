# Stage 5 子批 B 歸檔：Day 2＋考前衝刺視覺化簡報（M03＋M04＋Sprint）

> **完成日期**：2026-12-12  
> **目標**：復用 `docs/slides/_tools/slide_kit.py` 設計系統，完成 Day 2（3.0h 正式授課：Module 3 + Module 4）與下午 3.0h 衝刺考照（6 大易混淆對照、全真模考、高錯題秒殺、微軟官方 Exam Sandbox 5 分鐘引導、考照與結業徽章）之高對比 16:9 原生可編輯簡報，達成 Stage 5 全套 77 頁交付。

---

## 一、交付產出與檔案清單

1. **Day 2＋衝刺模組化建置腳本**（全數復用 `docs/slides/_tools/slide_kit.py`）：
   - `docs/slides/_tools/day2_part1_m3.py`（Slides 01–14：Day 2 封面與全日地圖＋Module 3＋Lab 3A/3B＋M3 秒殺檢查點）
   - `docs/slides/_tools/day2_part2_m4.py`（Slides 15–27：Module 4＋Lab 4A/4B＋M4 秒殺檢查點）
   - `docs/slides/_tools/day2_part3_sprint.py`（Slides 28–36：6 大易混淆總複習 1/3–3/3＋全真模考＋6 大排錯秒殺＋Exam Sandbox 5 分鐘體驗＋考前配速數字卡＋結業徽章指引）
   - `docs/slides/_tools/build_day2_slides.py`（一鍵建置＋`--check` 唯讀驗證，含結構、講師備忘稿、文字溢位、OOXML zip、33 項關鍵考點與填空 ㊴–62 自動稽核）
2. **Day 2＋考前衝刺實體授課簡報**：`docs/slides/AB730_Day2_M03_M04_Sprint.pptx`（**36 頁**，196.9 KB，955 個原生向量形狀、7 張樣式化對照表、36/36 完整講師備忘稿）。
3. **簡報索引與維護手冊更新**：`docs/slides/README.md`（新增 Day 2 完整 36 頁節奏表、視覺元件索引、填空 ㊴–62 對應與雙日 `--check` 指令）。
4. **藍圖狀態同步**：`docs/ROADMAP.md` 將 Stage 5 更新為 `✅ 完成`。

---

## 二、視覺化教學架構與重點圖表

- **節奏匹配**：Day 2 上午 3.0 小時授課（扣除 10 分鐘休息為 170 分鐘），S03–S27 共 25 頁（核心講授＋實作頁平均 ~6.8 分鐘/頁），貼合 DoD（5–7 分鐘/核心頁）；下午 3.0 小時以 9 頁高濃度衝刺與操作引導貫穿模考、Sandbox 與正式考照。兩日合計 **77 頁**（Day 1 41 頁＋Day 2 36 頁）。
- **核心視覺圖表清單**：
  - **開場**：認證決勝日封面（S01）、09:00–16:00 五段式全日作戰流程圖（S02）。
  - **Module 3**：Excel 反灰＋`@Facilitator` 社死踩坑情境（S04）、**Synced vs. Federated 連接器對照表＋ACL 紅牌警示**（S05）、**Excel 三大硬性前提三步流程＋紅綠燈**（S06）、Word/PPT/Outlook 三欄實戰卡（S07）、**商務視覺與圖表生成（Designer ＋ Brand Kit ＋ 雙重驗證 Interpret & Validate）**（S08）、**Teams 會議四階段時間軸**（會前 Prepare for a meeting → Facilitator 公開含 2026/07 OneDrive 更新 vs. 側邊欄私密 → Intelligent Recap，S09）、**Copilot Pages 四步共編流程＋外部訪客邊界**（S10）、Lab 3A/3B 與檢核點（S11–S14）。
  - **Module 4**：Cowork 寄警告信焦慮情境（S16）、2026/10 改版對照與 `Filter chats by agents`（S17）、**五大預建代理人物卡與排除紅線**（S18）、**預建 vs. 自訂代理（20 來源）天平**（S19）、**Cowork 跨 App 六格能力版圖＋Credits/預設關閉規格**（S20）、**三階段生命週期（Plan / Progress Input&Output folder & log / Results）＋四大安全控制盾牌**（S21）、**Custom Skills 路徑樹＋規格上限表＋四維 25 分靜態評分**（S22）、**Cowork 治理紅綠燈＋Unified audit log＋GCC 兩大差異**（S23）、Lab 4A/4B 與檢核點（S24–S27）。
  - **下午衝刺與考照**：**6 大易混淆濃縮矩陣（對照一～六，對齊知識庫 07）**（S29–S31）、45 分鐘全真四題型模考指引（S32）、6 大排錯鐵律＋三步驟秒殺法（S33）、**微軟官方 Exam Sandbox 5 分鐘實機體驗（`https://aka.ms/examdemo`、Yes/No 無法回頭警示與 Mark for Review）**（S34）、正式考照報到與《考前 1 頁紙》數字速記卡（S35）、結業與 Microsoft Learn／LinkedIn 徽章領取指引（S36）。

---

## 三、DoD 驗收結果（全數通過）

1. **Day 2 建置與自動化防爆版／內容稽核**（`python3 docs/slides/_tools/build_day2_slides.py --check`）：
   - `Slides=36 | SpeakerNotes=36/36 | Shapes=955 | Tables=7 | Errors=0 | Warnings=0`（首輪自動攔截 S01/S06/S15 共 5 處 CJK 折行溢位，精簡與調整盒高後歸零通過）。
   - OOXML `zipfile.testzip()`：PASS。
   - 33 項核心考點（含圖片生成雙重驗證、Prepare for a meeting、Input/Output folder、GCC、Unified audit log、Exam Sandbox 等）：**33/33 全檢出**。
   - Day 2 學員隨堂填空手冊題號 `㊴`–`62`：**24/24 完整覆蓋**（兩日合計 62/62 全覆蓋）。
2. **Day 1 回歸驗證**（`python3 docs/slides/_tools/build_day1_slides.py --check`）：
   - `Slides=41 | SpeakerNotes=41/41 | Shapes=1044 | Tables=6 | Errors=0 | Warnings=0`（PASS）。
3. **交接事項（Stage 6）**：
   - 推進至 Stage 6：執行全專案自動化完整性總驗收（跨檔連結、知識庫座標、題庫／網頁同步、簡報與素材驗證）、產出開班前兩週行政與 IT 整備檢核包，並完成 Git 乾淨提交與 `v2.0-ready-for-class` 版本標記。

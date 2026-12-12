# Exam AB-730 週末 12 小時認證研習：開班前兩週行政與 IT 整備檢核包

> **適用對象**：大專校院主辦系辦／推廣中心（行政窗口）、學校計資中心／IT 管理員、授課講師與助教  
> **對齊課程規格**：[`COURSE-DESIGN.md`](COURSE-DESIGN.md)（週末 12h ＝ 9h 正式授課 ＋ 3h 衝刺、全真模考與正式考照）  
> **核心授權前提**：**Exam AB-730 正式考照不需要付費 Microsoft 365 Copilot license**（為 45 分鐘無實機操作之監考測驗）；課堂實作可依預算彈性採用方案 A / B / C 雙軌授課。

---

## 一、開班模式與授權方案快速決策（T-14 天前拍板）

| 項目 | 方案 A（零額外採購） | 方案 B（分組體驗，最推薦） | 方案 C（全班滿配） |
| --- | --- | --- | --- |
| **授權需求** | 學生使用既有學校 Entra ID 免費 `Copilot Chat (Basic)`；僅講師自備 1 組付費授權 | 學校採購 **10–15 組教育版付費實習帳號**（每 3–4 人共用 1 組）＋學生個人免費 Entra ID | 每位學員 1 組教育版付費授權 |
| **IT 前置工作量** | 極低（確認學校 Entra ID 與網路可連 `copilot.cloud.microsoft`） | 中（預先指派實習帳號授權＋開啟 Cowork／Teams 轉錄與 Loop） | 中高（全班帳號指派＋群組原則一次開通） |
| **課堂實作軌道** | 全程 Track A（免費版實作＋講師 Live Demo＋情境診斷單） | 個人練習 Track A ＋ 小組輪流操作 Track B | 全班同步執行 Track B |
| **對 AB-730 考照通過率影響** | **無負面影響**（考題為情境判讀與互動配對，不考介面點擊） | 最佳（兼具成本效益與真實體感） | 完整體驗（預算充足時首選） |

---

## 二、倒數兩週（T-14 ～ T-0）行政與 IT 整備檢核表

### 📅 T-14 天（場地、考場預約與 IT 權限工單）

#### 【主辦系辦／行政】
- [ ] **確認開班方案（A / B / C）與人數上限**：建議單班 30–50 人（每 25 人配 1 名助教協助實作與考場登入）。
- [ ] **預約考照場次與 Voucher**：確認採用 **Certiport 校園授權考場** 或 **Pearson VUE 監考機制**，鎖定 **Day 2 15:05–15:50（45 分鐘）** 正式考照時段並預購足額 Exam AB-730 Voucher（含 5% 備用額度）。
- [ ] **確認教室軟硬體條件**：電腦教室（每人 1 機）或 BYOD 筆電教室（確認座位電源插座與 Wi-Fi 併發承載人數 ≥ 1.5 倍班級人數）、16:9 投影設備（建議 1920×1080）與雙螢幕（供講師開 PowerPoint「演講者檢視 Presenter View」）。

#### 【學校 IT／計資中心（方案 B / C 必辦；方案 A 僅核對網路白名單）】
- [ ] **指派教育版付費授權**：確認實習帳號（方案 B）或學員帳號（方案 C）已完成 `Microsoft 365 Copilot license` 指派，且 OneDrive / SharePoint 儲存空間已初始化。
- [ ] **開啟預設關閉之關鍵功能**：
  - [ ] 在 Microsoft 365 Admin Center 開啟 **Copilot Cowork**（⚠️ **官方預設關閉**，未開通將無法示範或演練 M04）。
  - [ ] 確認 Microsoft Teams 會議原則已開啟 **轉錄（Transcription）**、**Microsoft Loop**（供 Copilot Pages 使用）與 **Facilitator** 權限。
  - [ ] 確認已部署 **New Outlook**（⚠️ Legacy Outlook 不支援 Coaching by Copilot）。
- [ ] **網路與防火牆白名單放行**：
  - `https://copilot.cloud.microsoft`（Microsoft Copilot 網頁版入口）
  - `https://aka.ms/examdemo`（Microsoft Learn Exam Sandbox 免費體驗頁）
  - `https://learn.microsoft.com`（官方考綱、學習路徑與考後數位徽章領取）
  - Certiport / Pearson VUE 官方考場連線網域與通訊埠（依考場軟體規格）

---

### 📅 T-7 天（學員事前通知、帳號驗證與教材發放）

#### 【主辦系辦／助教】
- [ ] **寄發「開課前學員通知信」**（可直接套用本檔第四節信件範本），要求學員於 **T-3 前**完成：
  1. 測試登入學校 Entra ID 帳號並開啟 `https://copilot.cloud.microsoft`（確認畫面出現商業資料保護盾牌圖示）。
  2. 建立／確認個人 **Microsoft Learn Profile**（建議使用個人常用 Microsoft Account，避免畢業後學校信箱停用導致國際證照與數位徽章遺失！）。
  3. 依考場通知預先完成 Certiport / Pearson VUE 考生帳號註冊。
- [ ] **上架數位教材至學校 LMS／共用雲端資料夾**（請嚴格依照本檔第五節「發放分級表」，**切勿上傳講師解答檔**）。
- [ ] **安排紙本教材印製**（每人 1 份）：
  - `docs/student-guide/01_學員隨堂填空手冊與考前1頁紙.md`（轉 PDF 雙面列印；注意最後一頁「🎯 考前 1 頁紙」已內建分頁符號，請確保獨立成頁方便學員撕下／對折隨身速記）。
  - 若為方案 A 班級，建議額外列印 `docs/student-guide/00_零基礎名詞白話詞典與雙語對照.md` 供零基礎學員隨時翻查。

---

### 📅 T-3 天（教室實機彩排與 IT 端對端驗收）

#### 【講師＋助教＋IT 現場彩排（約 45 分鐘）】
- [ ] **測試機實操檢核（任選 2 台教室電腦＋1 台測試帳號）**：
  - [ ] 開啟 Microsoft Edge / Chrome，登入學校 Entra ID 免費帳號，成功上傳 `labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.txt` 並測試引用查核。
  - [ ] 開啟 Microsoft Excel（桌面版與網頁版），載入 `labs-assets/Lab3_待清理行銷報表_髒資料.xlsx` 與 `Lab3_標準ExcelTable解答版.xlsx`，確認可正常編輯、`Ctrl+T` 轉 Table 與 AutoSave 運作正常。
  - [ ] 開啟 `web-quiz-app/index.html`（支援離線雙擊開啟或由校內靜態網頁提供），實測：45 分鐘全真模考、4 種題型（單選／複選／是非題組／情境配對）、雙語關鍵字開關、`https://aka.ms/examdemo` 連結與錯題本。
  - [ ] （方案 B/C）確認測試付費帳號可存取 Copilot Notebooks、Excel Copilot 側邊欄（需上傳至 OneDrive 且 AutoSave = ON）、預建代理（Analyst / Researcher / Prompt Coach）與 Cowork 入口。
- [ ] **簡報與雙螢幕彩排**：
  - [ ] 於教室投影機開啟 `docs/slides/AB730_Day1_Unit0_M01_M02.pptx`（41 頁）與 `docs/slides/AB730_Day2_M03_M04_Sprint.pptx`（36 頁），驗證中文字型無跑版、16:9 滿版清晰，且講師端「演講者檢視」可清楚閱讀每頁備忘稿與計時提醒。
- [ ] **考場端點連線預檢**：以監考機或 2 台學生機實測 Certiport / Pearson VUE 系統檢查工具通過。

---

### 📅 T-1 天（資料鎖定與離線備援包）

- [ ] **執行全專案一鍵自動化總驗收**（確保開班前未因臨時編修產生斷鏈或爆版）：
  ```bash
  python3 docs/qa/_tools/e2e_acceptance_check.py
  ```
- [ ] **製作 2 支講師／助教離線備援 USB 隨身碟**，內含：
  - `docs/slides/AB730_Day1_Unit0_M01_M02.pptx` 與 `AB730_Day2_M03_M04_Sprint.pptx`（另存 PDF 備份版各 1 份以防教室電腦未裝 PowerPoint）
  - `web-quiz-app/` 整個資料夾（解壓即離線可用）
  - `labs-assets/` 學員素材 6 檔（不含講師解答）
  - `docs/exam-bank/AB730_60Q_Mock_Exam.md`（若斷網無法開網頁時可轉發紙本／PDF 模考）
- [ ] **確認紙本填空手冊、簽到表、座位表與考場識別證／證件提醒單已裝箱就位**。

---

### 📅 T-0 週末兩日現場執行檢核

#### 【Day 1（週六）：09:00–16:00】
- [ ] **08:30** 教室開機、投影確認、於黑板／白板寫上 Wi-Fi 帳密、LMS 素材下載短網址與刷題網網址。
- [ ] **09:00–09:30** Unit 0 破冰：帶領全班開啟 `web-quiz-app/index.html` 完成 5 題暖身前測，確認每位學員皆能正常開啟離線刷題網。
- [ ] **11:10–12:00 / 13:00–15:30** Lab 1B / Lab 2A 實作時，助教巡場協助 Entra ID 登入與提示詞改寫。
- [ ] **15:30–16:00** Day 1 階段檢核小測（Domain 1 + 2，15 題／12 分鐘，達標 ≥ 75%），收尾前口頭＋群組再次提醒 **Day 2 必帶身分證件與 Microsoft Learn／考場帳密**。

#### 【Day 2（週日）：09:00–16:00】
- [ ] **08:40** 確認 Day 2 簡報、Lab 3 Excel 檔與 Lab 4 `SKILL.md` 範本就緒。
- [ ] **13:00–14:00** 考前衝刺 A：15 分鐘速刷 6 大易混淆矩陣 → 45 分鐘全真四題型計時模考（安全預測線 ≥ 80%）。
- [ ] **14:00–14:45** 考前衝刺 B：高錯題精講 → **14:40–14:45 全班同步開啟 `https://aka.ms/examdemo` 實測 5 分鐘官方 Exam Sandbox**（確認 4 題型操作與 Mark for Review 流程）。
- [ ] **14:45–15:05** 考場報到、證件核驗、清空桌面與登入正式測驗介面。
- [ ] **15:05–15:50** 正式考照 Exam AB-730（45 分鐘，700 / 1000 及格）。
- [ ] **15:50–16:00** 成績確認：引導通過學員登入 Microsoft Learn Profile 查看證書與分享 LinkedIn 數位徽章；未達 700 分學員領取「5 日錯題衝刺計畫」（對應 `docs/knowledge-base/08_AB730_五日衝刺自學路線與實戰模擬題庫.md`）與補考登記說明。

---

## 三、現場突發狀況緊急備援手冊（Plan B Contingency Matrix）

| 突發狀況 | 立即處置步驟（3 分鐘內恢復上課） | 對應備援資產 |
| --- | --- | --- |
| **1. 教室外網異常或防火牆擋住 `copilot.cloud.microsoft`** | ① 刷題改發 USB 內 `web-quiz-app/` 讓學生本機離線開 `index.html`；② 講師改接手機 5G 熱點進行單機 Live Demo；③ 學員 Lab 1–4 切換至本機檔案（`Lab1.txt`、`Lab2.md`、`Lab3.xlsx`、`Lab4.md`）執行 Track A 任務單。 | 備援 USB 離線包、`web-quiz-app/` |
| **2. 校方 IT 未及時開通 Cowork 或付費授權未生效** | 立即無縫降級為 **方案 A**：保留個人免費版實作（Lab 1B / 2A / 3B 清理 / 4B 寫 `SKILL.md`），進階展示改由講師單組付費帳號 Live Demo＋Day 1/2 簡報內建之流程圖與安全控制架構圖講解（**不影響正式考照範圍**）。 | `AB730_Day1/Day2.pptx` 視覺圖表、Track A 任務單 |
| **3. 教室電腦未安裝 PowerPoint 或字型異常跑版** | 直接開啟備援 USB 中的簡報 PDF 備份版全螢幕投影，講師以筆電或平板開啟原始 `.pptx`（演講者檢視）看備忘稿。 | USB 內簡報 PDF 備份 |
| **4. 學員忘記考場帳號密碼或無法開啟 `aka.ms/examdemo`** | ① 14:40 Sandbox 體驗改由講師大螢幕逐步示範 4 種題型介面；② 14:45 報到時由助教帶至考場報到桌協助重設密碼（已預留 20 分鐘緩衝）。 | Day 2 簡報第 34 頁 Sandbox 步驟圖 |
| **5. 學員使用舊版 Legacy Outlook 找不到 Coaching** | 現場改開瀏覽器版 Outlook Web（`outlook.office.com`）或直接切換為現場活教材——帶全班複習考點「Legacy Outlook 不支援 Coaching by Copilot」！ | M03 S03 / 填空 ㊻ |

---

## 四、開課前學員通知信範本（T-7 天寄發，可直接複製）

> **主旨**：【行前通知】Exam AB-730 AI 商業專業人士週末 12 小時認證研習（含免費帳號測試與考照必帶物品）
>
> 同學您好：
>
> 歡迎參加本週末（＿＿月＿＿日～＿＿日 09:00–16:00，地點：＿＿＿＿教室）的 **Microsoft Certified: AI Business Professional（Exam AB-730）週末認證研習**！本課程專為 **0 基礎、無程式背景** 同學設計，週六日兩天帶你從零建立商務 AI 實戰力並於週日下午直接挑戰微軟官方國際證照。
>
> 為確保上課與考照順利，請於 **＿＿月＿＿日（週三）前**完成以下 3 項 5 分鐘行前準備：
> 1. **測試學校微軟帳號登入 Copilot**：開啟瀏覽器前往 `https://copilot.cloud.microsoft`，以學校 Entra ID 帳號密碼登入，確認可正常進入對話畫面（免費版即可參加，**正式考照不需購買任何付費授權**）。
> 2. **準備個人 Microsoft Learn 帳號（證照歸屬用）**：請使用**畢業後仍可長期使用的個人信箱**（如 Gmail / Outlook.com）登入 `https://learn.microsoft.com` 建立 Profile，避免畢業後學校信箱停用而無法領取國際證照與 LinkedIn 數位徽章。
> 3. **下載課前零基礎詞典與刷題練習包**：請至課程平台下載 `00_零基礎名詞白話詞典與雙語對照.md`（不需先背，上課隨時查閱即可）。
>
> **當日必帶物品**：
> - 有效身分證件（身分證＋學生證，供週日下午正式考照監考核驗）
> - 筆電與充電器（若為電腦教室則免帶，可依個人習慣攜帶）與一枝筆（現場發放紙本「隨堂填空手冊與考前 1 頁紙」）
> - 個人 Microsoft Learn 與考場註冊帳號密碼（請先記妥，勿臨場重設）
>
> 期待本週末與大家一起高分拿證！  
> ＿＿大學 ＿＿＿＿系辦／主辦單位 敬上

---

## 五、全套檔案發放權限分級表（避免講師解答外流）

| 分級 | 檔案／資料夾路徑 | 說明與發放時機 |
| --- | --- | --- |
| **🟢 課前／課中發給學員** | `docs/student-guide/00_零基礎名詞白話詞典與雙語對照.md` | 零基礎必備詞典，T-7 上架 LMS |
| **🟢 課前／課中發給學員** | `docs/student-guide/01_學員隨堂填空手冊與考前1頁紙.md` | 紙本列印發放（建議課前發紙本；解答附於文末供自對） |
| **🟢 課前／課中發給學員** | `labs-assets/Lab1_*`、`Lab2_*`、`Lab3_*`、`Lab4_*`（共 6 檔） | 課堂實作素材；`Lab3_標準ExcelTable解答版.xlsx` 可於 Lab 3B 結束後再開放對答案 |
| **🟢 課前／課中發給學員** | `web-quiz-app/`（完整 4 檔：HTML/CSS/JS） | 離線互動刷題系統 v2.0（Day 1 Unit 0 即可提供，供兩日與考後複習） |
| **🟡 考後／複習選發** | `docs/exam-bank/AB730_60Q_Mock_Exam.md` | 60 題四題型完整紙本試卷與詳解（建議於 Day 2 模考結束後開放給需補考或深化複習者） |
| **🟡 考後／複習選發** | `docs/slides/AB730_Day1_*.pptx`、`AB730_Day2_*.pptx`（**不含備忘稿之 PDF 版**） | 建議匯出「無備忘稿」之講義 PDF 供學員課後複習 |
| **🔴 講師／助教專用（勿發給學員）** | `labs-assets/00_README_素材清單與講師解答.md` | 內含 Lab 1B 隱藏注入句位置、Lab 3B 完整問題統計與 Lab 4B 評分重點 |
| **🔴 講師／助教專用（勿發給學員）** | `docs/modules/M01–M04`、原始 `.pptx`（含備忘稿）、`docs/knowledge-base/` | 講師備課腳本、口述金句與單一事實來源知識庫 |
| **🔴 行政／維運內部文件** | `docs/curriculum/`、`docs/qa/`、`docs/checkpoints/`、`*/_tools/` | 課程設計、IT 整備檢核包、驗收腳本與專案紀錄 |

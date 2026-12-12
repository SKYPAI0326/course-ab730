# Exam AB-730 大專校院週末 12 小時認證研習課程設計書

> **對齊基準**：Exam AB-730 官方考綱（2026/10/20 修訂版）＋ 2026/11/16 Microsoft Copilot 產品更名過渡規則  
> **課程定位**：無程式碼（No-Code）商務 AI 應用與微軟官方國際證照衝刺研習  
> **總時數**：12 小時（**9 小時正式授課** ＋ **3 小時考前總複習、全真模考與正式考照**）

---

## 一、課程目標與學員畫像

### 1. 目標對象
- 大專校院不限科系在學學生（商管、人文、資訊、設計皆適用）與職場初學者。
- 具備基本 Office（Word / Excel / PowerPoint）與電子郵件使用經驗即可，**完全不需程式背景**。

### 2. 學習成果（Learning Outcomes）
完成本研習後，學員將能：
1. **建立商務 AI 架構思維**：掌握雙重接地、Work IQ、四大體驗決策樹（Chat / Apps / Cowork / Agents）與企業資料保護（EDP）邊界。
2. **精準駕馭提示詞與知識隔離**：熟練四要素提示詞、模型選擇、`/` ContextIQ、Prompt Lab、Memory／自訂指令／暫時對話與 Copilot Notebooks 權限規則。
3. **強化跨 App 內容產製與會議協作**：判斷 Synced vs. Federated Connectors，排除 Excel 三大硬性前提障礙，並區分 Facilitator、側邊欄即時追進度、Intelligent Recap 與 Copilot Pages。
4. **委派預建代理與 Cowork 安全執行**：正確選用五大預建代理，審查 Copilot Cowork 的 Plan → Progress → Results 生命週期、軟硬暫停、強制審查閘門、瀏覽器交還與 Custom Skills 規範。
5. **穩定考取證照**：在 45 分鐘內完成 AB-730 正式考試並達 700 / 1000 分以上（模考目標 ≥ 800 分）。

---

## 二、考試與授課環境之授權規劃（給學校／系辦的確認指南）

### 1. 官方考試授權確認
- **正式考試不需要付費 M365 Copilot 授權**：Exam AB-730 採監考電腦化測驗（情境選擇與互動配對題，45 分鐘，無實機操作 Lab）。學生僅需使用微軟帳號（MSA / 考場註冊帳號）透過 Pearson VUE 或 Certiport 應試。
- **命名過渡重點提醒**：自 2026/11/16 起產品名稱由「Microsoft 365 Copilot」更名為「Microsoft Copilot」，惟題目涉及**授權指派**時仍稱「Microsoft 365 Copilot license」。

### 2. 課堂實作雙軌授權方案比較（供學校彈性選擇）

| 方案 | 授權配置 | 學生可操作範圍 | 課程因應方式 | 推薦度 |
| --- | --- | --- | --- | --- |
| **方案 A（零額外採購）** | 學生使用學校既有 Microsoft 365 教育版 Entra ID 免費 `Copilot Chat (Basic)`；僅**講師持有 1 組付費授權** | 網頁接地、單檔上傳分析、提示詞四要素與迭代、EDP 驗證 | 進階功能（Work IQ、Excel/PPT/Teams 內嵌、預建代理、Cowork）採 **講師 Live Demo ＋ 學生紙本／互動情境診斷任務單** | ★★★☆（預算最省，考照通過率不受影響） |
| **方案 B（分組體驗，最推薦）** | 學校採購 **10–15 組教育版付費授權**（每 3–4 人共用 1 組實習帳號）＋ 個人免費 Entra ID 帳號 | 小組輪流實操 ContextIQ、Notebooks、Excel Table Copilot、Analyst/Researcher 與 Cowork 核准流程 | 個人練習走免費版，小組實作走付費帳號，兼顧成本與真實體感 | ★★★★★（CP 值最高） |
| **方案 C（全班滿配）** | 學校為每位學員配發 1 組教育版付費授權（並由校方 IT 預先開啟 Cowork 與 Facilitator 權限） | 全功能一對一同步實作 | 直接執行各單元「進階軌（Track B）」完整實作 | ★★★★☆（體驗最完整，需提前 2 週請 IT 開通權限） |

> **開課前 IT 檢核清單（方案 B / C 適用）**：
> - 確認學生電腦已安裝 **New Outlook** 與最新版 Microsoft 365 Apps（或使用 Edge 登入 `copilot.cloud.microsoft` 網頁版）。
> - 確認測試帳號的 OneDrive / SharePoint 已啟用，且管理員已開啟 **Copilot Cowork**（預設關閉）與 Teams **轉錄（Transcription）＋ Loop** 權限。
> - 完整倒數兩週（T-14 至 T-0）行政、IT、考場預約、學員通知信範本與突發狀況備援清單，請見 [`PRE-CLASS-OPS-AND-IT-CHECKLIST.md`](PRE-CLASS-OPS-AND-IT-CHECKLIST.md)。

---

## 三、週末 12 小時總時程規劃（9 小時授課 ＋ 3 小時衝刺與考照）

> 建議排程：**週六 09:00–16:00（6 小時，午休 1 小時）＋ 週日 09:00–16:00（6 小時，午休 1 小時）**

### Day 1（週六）：核心基礎、資料保護與提示詞治理（授課 6.0 小時）

| 時段 | 時長 | 單元主題 | 對應考科與佔比 | 教學活動與雙軌實作 |
| --- | --- | --- | --- | --- |
| 09:00–09:30 | 30 min | **Unit 0：破冰、AB-730 考試規則與學習地圖** | 考綱總覽（01） | 解析 45 分鐘考題節奏、2026/10/20 改版與 11/16 更名規則；開啟互動刷題網頁進行 5 題前測暖身 |
| 09:30–11:00 | 90 min | **Module 1A：生成式 AI 架構、雙重接地與四大體驗決策樹** | Domain 1.1（25–30%） | 講授「Think with Chat → Create in Apps → Delegate to Cowork → Scale with Agents」、三大上下文與五大 App 能力邊界；**Lab 1A**：商務情境選型配對實戰 |
| 11:00–11:10 | 10 min | 課間休息 | — | — |
| 11:10–12:00 | 50 min | **Module 1B：負責任 AI、三大風險與 EDP 權限鐵律** | Domain 1.2（25–30%） | 區辨 Fairness vs. Inclusiveness、幻覺／提示詞注入／過度依賴驗證步驟、EDP 與敏感度標籤繼承、免費版 vs. 付費版授權邊界；**Lab 1B**：資安合規除錯演練 |
| 12:00–13:00 | 60 min | 午休時間（不計入時數） | — | — |
| 13:00–14:20 | 80 min | **Module 2A：提示詞四要素、模型選擇與 Prompt Lab 生命週期** | Domain 2.1（20–25%） | 實作 Goal/Context/Source/Expectations、Auto/Quick/Think deeper 模型切換、`/` ContextIQ 規則、Save/Schedule/Share/Refine；**Lab 2A**：商務提示詞改寫與迭代競賽 |
| 14:20–14:30 | 10 min | 課間休息 | — | — |
| 14:30–15:30 | 60 min | **Module 2B：Memory、自訂指令、暫時對話與 Copilot Notebooks** | Domain 2.1–2.2（20–25%） | 破解 Memory／Custom Instructions／Temporary Chat 陷阱，詳解 Copilot Notebooks 範圍限定接地、對話私密隔離與無外部訪客分享規則；**Lab 2B**：權限與隱私邊界診斷 |
| 15:30–16:00 | 30 min | **Day 1 階段檢核小測（Domain 1 & 2）** | Domain 1 + 2 | 使用網頁刷題系統作答 15 題限時測驗（12 分鐘）＋ 高錯題即時講解（18 分鐘） |

> **Day 1 累計正式授課時數：6.0 小時（含課間緩衝與階段檢核）**

---

### Day 2（週日）：跨 App 協作、代理實戰（授課 3.0 小時）＋ 總複習與正式考照（3.0 小時）

| 時段 | 時長 | 單元主題 | 對應考科與佔比 | 教學活動與雙軌實作 |
| --- | --- | --- | --- | --- |
| 09:00–10:30 | 90 min | **Module 3：連接器架構、跨 M365 App 實戰與會議全生命週期** | Domain 3（20–25%） | 剖析 Synced vs. Federated Connectors；攻克 Excel 三大硬性前提、Word/PPT Brand Kits、Outlook Coaching；對決 Facilitator vs. 側邊欄追進度 vs. Intelligent Recap vs. Copilot Pages；**Lab 3**：排錯清單＋會議場景判讀 |
| 10:30–10:40 | 10 min | 課間休息 | — | — |
| 10:40–12:00 | 80 min | **Module 4：五大預建代理與 Microsoft Copilot Cowork** | Domain 4（20–25%） | 精準區分 Analyst / Researcher / Writing / Prompt / Idea Coach 與自訂代理時機；演練 Cowork Plan→Progress→Results、軟硬暫停、強制審查閘門、瀏覽器交還與 Custom Skills（`/Documents/Cowork/skills/`、50 上限）；**Lab 4**：代理選型與 Cowork 安全審查 |
| 12:00–13:00 | 60 min | 午休時間（不計入時數） | — | — |
| **13:00–14:00** | **60 min** | **【考前衝刺 A】六大易混淆矩陣快篩＋全真計時模考** | 全考科（07 + 題庫） | 15 分鐘速刷「6 組高頻易混淆對照表」→ **45 分鐘全真計時模擬考（含單選、複選、是非題組與配對題）**，完整模擬實戰壓力與配速 |
| **14:00–14:45** | **45 min** | **【考前衝刺 B】高錯題精講、考場秒殺策略與 Exam Sandbox 體驗** | 全考科（錯題檢討） | 系統自動彙整全班／個人弱點領域，講師逐題拆解陷阱選項與「6 大考前排錯秒殺口訣」，並帶全班執行 **5 分鐘官方 Exam Sandbox 實機介面體驗** |
| **14:45–15:05** | **20 min** | **【考照準備】考場報到、身份核驗與系統登入** | 正式考照前置 | 學員休息、確認證件與監考規則、登入 Pearson VUE / Certiport 測驗介面 |
| **15:05–15:50** | **45 min** | **【正式考照】Exam AB-730 國際認證測驗** | 官方認證考 | 正式應試（45 分鐘，及格標準 700 / 1000 分） |
| **15:50–16:00** | **10 min** | **結業、成績確認與數位徽章領取指引** | 結業收尾 | 引導通過學員至 Microsoft Learn Profile 查看證書與 LinkedIn 徽章分享，未達標者說明補考與 5 日錯題衝刺計畫 |

> **Day 2 統計**：正式授課 **3.0 小時**（09:00–12:00）＋ 考前總複習／模考／正式考照 **3.0 小時**（13:00–16:00）。  
> **兩日總計**：**9.0 小時授課 ＋ 3.0 小時模考與考照 ＝ 12.0 小時**。

---

## 四、教學方法與高通過率設計原則

1. **口訣化與矩陣化教學**：大專學生多缺乏企業 IT／M365 實務背景，因此每個考科均將抽象名詞轉化為「場景決策樹＋易混淆對照表」（例如用「共用畫布 vs. 專案書房 vs. 定時鬧鐘」秒懂 Pages / Notebooks / Scheduled Prompts）。
2. **「先情境踩坑、再公佈鐵律」**：每個單元先拋出 1 個貼近真實職場的「出包案例」（如實習生分享 Notebook 給外部廠商失敗、行銷 Excel 按鈕反灰），引發動機後再揭示底層原理。
3. **答題節奏訓練（45 分鐘實戰配速）**：
   - 正式考試約 40–50 題、僅 45 分鐘，平均每題只有 **50–60 秒**。
   - 教導學生「**關鍵字定位法**」：先看問題最後一句問什麼，再回頭掃題幹中的**權限、端點、即時性、公開／私密、授權層級**等觸發字眼，避免陷入長篇商務背景敘述而寫不完。
4. **雙層評量指標**：
   - **形成性評量**：Day 1 結束前完成 Domain 1+2 15 題小測（達標線 ≥ 75%）。
   - **總結性預考**：Day 2 下午全真計時多題型模擬考（由 60 題庫抽測／全刷，**安全過關預測線 ≥ 80% / 800 分**；低於 70% 者於講解時段重點針對弱項領域補救）。
5. **官方 Exam Sandbox 考前 5 分鐘介面體驗（Day 2 14:40–14:45 必做）**：
   - **目的**：微軟正式考場除單選題外，亦包含 **複選題（Multi-select）**、**是非題組（Yes/No statements）** 與 **情境拖曳配對題（Drag-and-drop / Hot area）**；透過免費沙盒預先操作 5 分鐘，消除 0 基礎學員進考場看到非單選介面時的緊張感。
   - **官方沙盒入口**：`https://aka.ms/examdemo`（Microsoft Learn Exam Sandbox，無需登入或付費）。
   - **5 分鐘操作檢核步驟**：
     1. **第 1 分鐘（介面導覽）**：開啟沙盒並確認右上角「剩餘時間倒數」、左下角「字體大小調整／高對比模式」與「計算機／白板」按鈕位置（提醒：正式考場倒數計時**不會**因閱讀說明而暫停，請在題目載入前調整完畢）。
     2. **第 2–3 分鐘（四種題型實作手感）**：依序試答「單選（圓形單選鈕）」、「多選（方形核取方塊，務必看清題幹要求選 2 項或 3 項）」、「Yes/No 是非題組（同一情境下逐句點選 Yes 或 No，且**進入下一頁後通常無法回頭修改**，務必當頁確認）」與「拖曳配對題（從左側拖入右側對應框，留意每個選項是否可重複使用）」。
     3. **第 4 分鐘（標記待回顧）**：練習勾選 **Mark for Review（標記待回顧）**，並在最後的 Review Screen 確認如何一鍵跳回跳過的題目（不確定超過 45 秒先猜一個再標記，絕不留白，答錯不倒扣）。
     4. **第 5 分鐘（交卷與英文關鍵字對照心法）**：確認 `Finish Exam` 雙重確認視窗，並提醒若選擇中文介面仍可對照關鍵英文專有名詞（如 `Work IQ`、`Federated`、`Approval Card`、`Prompt Coach`），避免翻譯差異誤判。

---

## 五、配套教材與工具清單（本專案交付物對應）

- **知識庫（教師備課與學生回查座標）**：`docs/knowledge-base/00_INDEX.md` ～ `08_*.md`
- **各單元講義與雙軌實作單**：
  - `docs/modules/M01_生成式AI基礎與資料保護.md`
  - `docs/modules/M02_提示詞工程與對話管理.md`
  - `docs/modules/M03_商務內容分析與會議協作.md`
  - `docs/modules/M04_預建代理與CopilotCowork.md`
- **0 基礎學員入門包**（Stage 2）：`docs/student-guide/00_零基礎名詞白話詞典與雙語對照.md`、`docs/student-guide/01_學員隨堂填空手冊與考前1頁紙.md`
- **課堂實作實體素材**（Stage 2）：`labs-assets/`（Lab1 簡章 `.md/.txt`、Lab2 贊助改寫單、Lab3 髒資料／解答版 `.xlsx`、Lab4 `SKILL.md` 範本；清單與講師解答見 `labs-assets/00_README_素材清單與講師解答.md`）
- **視覺化實體授課簡報（全套 77 頁，Stage 5 完成）**：`docs/slides/AB730_Day1_Unit0_M01_M02.pptx`（Day 1 共 41 頁）與 `docs/slides/AB730_Day2_M03_M04_Sprint.pptx`（Day 2＋考前衝刺共 36 頁），100% 附完整講師備忘稿並對齊填空題號 ①–62（使用指引見 `docs/slides/README.md`）
- **60 題多題型全真模擬題庫**（Stage 3 完成）：`docs/exam-bank/AB730_60Q_Mock_Exam.md`、`docs/exam-bank/questions.json`（含 `single` 單選 50 題＋`multi` 複選／`yesno` 是非題組／`match` 情境配對 10 題）與覆蓋率／均衡驗證報告 `docs/exam-bank/COVERAGE_AND_BALANCE_REPORT.md`
- **互動式刷題練習系統 v2.0**（Stage 4 完成）：`web-quiz-app/index.html`（支援手機與筆電瀏覽器離線即開即用，內建四種考場題型引擎、45 分鐘全真模考、四大領域專攻、雙語考場關鍵字提示、官方 Exam Sandbox 體驗指引、易混淆速查卡與錯題本）
- **開班前兩週行政與 IT 整備包＋總驗收報告**（Stage 6 完成）：`docs/curriculum/PRE-CLASS-OPS-AND-IT-CHECKLIST.md`、`docs/qa/E2E-ACCEPTANCE-REPORT.md`（一鍵驗收腳本：`docs/qa/_tools/e2e_acceptance_check.py`）

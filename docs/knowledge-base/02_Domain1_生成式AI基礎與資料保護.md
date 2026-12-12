# Domain 1：理解生成式 AI 基礎知識（Understand generative AI fundamentals）｜佔比 25–30%

資料來源：Microsoft Learn AB-730 Study Guide (2026/10/20)、Work IQ Overview (2026/11/19)、Enterprise Data Protection (2026/12/08)

## 1.1 跨 Microsoft 365 體驗的生成式 AI 能力與上下文（Context）

### 一、 上下文（Context）如何影響 Copilot 回應

Copilot 並非單靠基礎大語言模型（LLM）憑空回答，而是透過「雙重接地（Two-step Grounding）」與三大上下文來源結合：
資料流架構（考點必背）：
使用者提示詞（Prompt） → Microsoft Graph 預處理與接地（提取有權限之 Work IQ 脈絡） → LLM 推理生成 → Microsoft Graph 後處理與再接地（驗證準確性與合規性） → 回傳結果與引用來源
三大上下文來源比較：
1. Work IQ（企業工作智慧層）：整合 Microsoft 365（郵件、會議、Teams 聊天、OneDrive/SharePoint 檔案、行事曆與人員協作訊號）、Dynamics 365、Power Platform（Dataverse）以及透過 Copilot Connectors 接入的外部企業系統資料。Work IQ 讓 Copilot 理解「你正在做什麼專案、與誰合作、哪些文件最相關」。
2. 網頁資料（Web Data / Bing）：當啟用 Web Grounding 時，Copilot 透過 Bing 搜尋服務擷取最新公開資訊以補充即時性。注意：送往 Bing 的網頁查詢不適用歐盟資料邊界（EU Data Boundary），但受 Microsoft Product Terms 保護，不會用於訓練基礎模型。
3. 當前應用程式環境（In-App Context）：在特定 App 內開啟的側邊欄 Copilot 會自動鎖定「當前開啟的檔案、信件串或會議視窗」作為首要上下文。

### 二、 四大體驗決策矩陣：何時使用 Chat、Apps、Cowork 或 Agents？

記憶口訣：「Think with Chat → Create in Apps → Delegate to Cowork → Scale with Agents」

| 體驗模式 | 核心定位與運作方式 | 適用商務場景 | 限制與成本特徵 |
| --- | --- | --- | --- |
| Microsoft 365 Copilot Chat | 對話式思考中樞（秒級回應），支援切換 OpenAI 與 Anthropic 模型；可透過 Work IQ 讀取所有有權限的內部資料。 | 快速問答、腦力激盪、摘要信件串/文件、撰寫初稿、分析風險。 | 不適合跨多檔案/多 App 的長時程多步驟自動化任務；無 /skills 指令。 |
| Copilot in M365 Apps | 嵌入式單一應用程式助手（Word、Excel、PowerPoint、Outlook、Teams）。 | 在 Word 改寫段落、在 Excel 分析公式與圖表、在 PPT 依大綱生成簡報、在 Outlook 摘要長信串。 | 專注於單一 App 內的內容創作與編輯（例如 Word 內的 Copilot 不負責排程會議）。 |
| Microsoft Copilot Cowork | 代理式執行模式（Agentic Execution），將需求拆解為多步驟計畫並跨 App 實際執行（發信、建檔、排程、Teams 發文、深度研究）。 | 交付完整成品（如每週客戶狀態報告包）、跨郵件與檔案之深度研究、排程自動化任務（Automations）。 | 執行時間較長、消耗 Copilot Credits（按量計費）；預設關閉須由管理員啟用；中/高風險動作前強制暫停等待人工核准。 |
| Agents（預建／自訂代理） | 針對特定角色、流程或限定知識庫設計的專門化助手（如 Researcher、Analyst、Facilitator 或 Copilot Studio 自訂代理）。 | 重複性標準作業流程（SOP）、限定知識範圍的問答（最多掛載 20 個知識來源）、會議即時引導。 | 預建代理開箱即用；自訂代理用於封裝特定團隊流程並規模化分發。 |

### 三、 各 Microsoft 365 應用程式專屬能力邊界（考題常見混淆點）

Word：擅長草擬、改寫、摘要文件內容與表格轉換；不負責修改系統層級檔案屬性或直接寄出電子郵件。
Excel：擅長分析結構化表格（需為 Excel Table 格式或支援範圍）、生成公式、樞紐分析、條件化格式與圖表；對非結構化散亂儲存格分析能力受限。
PowerPoint：擅長從 Word 文件或提示詞生成簡報大綱與投影片、新增投影片、摘要簡報重點；版面微調仍需人工介入。
Outlook：擅長摘要長電子郵件對話串、草擬回信（可調整語氣與長度）；不直接替你排程會議（排程屬行事曆／Cowork 職責）。
Teams：擅長會議即時追進度（Real-time catchup）、會後智慧摘要（Intelligent recap）與行動項目提取；前提：需開啟會議轉錄（Transcription）或由主辦人啟用 Copilot 權限。
Copilot Chat 檔案存取限制：參照雲端檔案時，該檔案必須儲存在 OneDrive 或 SharePoint 中（本機未同步檔案無法直接透過 / 雲端檢索）。

## 1.2 負責任 AI（Responsible AI）與企業資料保護（EDP）

### 一、 微軟負責任 AI 六大原則（必考概念區辨）

1. 公平性（Fairness）：AI 系統不應對特定群體產生歧視或偏見（模型輸出無偏見）。
2. 可靠性與安全性（Reliability and Safety）：系統在預期與非預期條件下皆能穩定、安全運作。
3. 隱私與安全性（Privacy and Security）：保護個人與企業資料不被未授權存取或外洩。
4. 包容性（Inclusiveness）：系統設計應讓所有能力光譜的使用者皆可使用（如無障礙功能、視障/聽障支援）。考點區辨：Fairness 是「輸出無偏見」，Inclusiveness 是「身心障礙者與多元族群皆可無障礙使用」。
5. 透明度（Transparency）：讓使用者清楚了解 AI 的運作限制與決策依據（例如 Copilot 提供引用來源 Citations 供點擊查核）。
6. 當責性（Accountability）：人類始終對 AI 產出的最終決策與行為負責（Human-in-the-loop）。

### 二、 三大常見風險與標準驗證步驟

| 風險類型 | 定義與表現 | 考題標準緩解與驗證步驟 |
| --- | --- | --- |
| 不準確／虛構（Inaccuracies / Fabrications / Hallucinations） | AI 自信地生成看似合理但事實錯誤的內容（如捏造不存在的公司政策、張冠李戴引用數據）。 | 1. 引用來源查核（Citation checks）：點擊 Copilot 附帶的引用編號，核對原始文件是否確實如此記載。<br>2. 交叉比對（Cross-reference）：重要決策須與原始系統或領域專家（SME）核對。 |
| 提示詞注入（Prompt Injection） | 惡意指令隱藏在外部文件、網頁或電子郵件中（例如白色字體隱藏指令），誘使 Copilot 忽略原指令並外洩機密或執行非預期動作。 | 1. 提高警覺，不盲目讓 AI 處理來源不明的外部文件。<br>2. 依賴 Copilot 的權限邊界與 Cowork 的高風險動作人工確認閘門（Approval card）。 |
| 過度依賴（Over-reliance） | 使用者未經審閱便直接採用、發送或發布 AI 生成結果（「因為 Copilot 這樣寫所以我直接寄出」）。 | 人機迴圈（Human-in-the-loop / Human review）：永遠將 Copilot 產出視為「高品質初稿」，對外發送或決策前必須經人工審閱與負責。 |

### 三、 企業資料保護（Enterprise Data Protection, EDP）與權限限制機制

1. 核心承諾（EDP）：
依據微軟《資料保護附錄（DPA）》與《產品條款（Product Terms）》，使用者的提示詞（Prompts）、回應（Responses）以及透過 Microsoft Graph 存取的資料，絕不會用於訓練基礎大語言模型（無論是 OpenAI 或支援的 Anthropic Claude 模型皆同）。
資料全程加密並受租戶（Tenant）隔離保護。
2. 為何 Copilot 查不到某些資料？（有意為之的保護限制）：
Microsoft Graph 權限繼承：Copilot 嚴格遵守使用者既有的存取權限。使用者原本無權開啟的 SharePoint 網站或資料夾，Copilot 絕對不會在回答中揭露。
敏感度標籤（Sensitivity Labels）與加密：若來源檔案套用了限制性的 Microsoft Purview 敏感度標籤（例如僅限特定群組檢視或禁止提取內容），Copilot 會尊重該標籤限制；當 Copilot 依據含敏感度標籤的文件生成新內容或匯出至 Word/PPT 時，亦會自動繼承或建議套用相同的敏感度標籤。
資料外洩防護（DLP）：組織設定的 DLP 原則會阻擋 Copilot 處理或外傳受保護的機密資訊（如信用卡號、身分證字號）。

# Domain 3：使用 Microsoft 365 Copilot 管理商務內容與協作（Manage business content and collaboration by using Microsoft 365 Copilot）｜佔比 20–25%

資料來源：Microsoft Learn AB-730 Study Guide (2026/10/20)、Copilot Connectors Overview (2026/10/06)、Facilitator in Microsoft Teams Meetings (2026)、Collaborate with Your Team on a Microsoft Copilot Page (2026)

## 3.1 使用 Microsoft 365 Copilot 草擬與分析商務內容

### 一、 Copilot Connectors：Synced 與 Federated 連接器對決（高頻必考）

Copilot Connectors 讓 Microsoft 365 Copilot 與 Work IQ 能夠存取 Microsoft 365 以外的企業外部資料（如 Salesforce、ServiceNow、Jira、Confluence、GitHub、地端檔案伺服器）。考題常要求在兩種架構間做選擇：

| 比較維度 | 同步連接器（Synced Connectors） | 聯邦連接器（Federated Connectors） |
| --- | --- | --- |
| 資料落點與索引 | 將外部內容、中繼資料與存取控制清單（ACL）定期爬取並索引進 Microsoft Graph。 | 不建立索引，資料保留在原始系統中；使用者發問時透過 MCP（Model Context Protocol）API 即時擷取。 |
| 配置模式 | 1. 租戶配置（Tenant config）：IT 管理員於 M365 系統管理中心設定，服務全組織。<br>2. 自助配置（Self-serve config）：管理員啟用後，由使用者自行登入個人帳號同步（僅限該使用者存取）。 | 由微軟提供預設連接器（於系統管理中心顯示為 Ready），驗證採用來源系統之 OAuth 2.0 身份驗證。 |
| 語意索引（Semantic Indexing） | 支援（納入雲端統一搜尋與語意相關性排序）。 | 不支援語意索引（依賴即時查詢）。 |
| 最佳適用場景 | 企業知識庫（Wiki / Confluence）、SOP 文件庫、靜態或定期更新的業務紀錄。 | 即時性高、動態變化快或高度敏感不適合落地索引的資料（例如即時工單狀態、CRM 即時商機）。 |
| 權限與寫回（Write-back） | 嚴格繼承來源系統 ACL；預設為唯讀（Read-only），若需寫回須搭配 Action Connectors 或預建技能。 | 嚴格即時套用來源系統權限（例如 Salesforce 欄位級安全與區域權限）；2026 年 10 月起逐步支援寫入動作（Write actions）。 |

地端資料（On-premises）考點：若要連接地端資料來源，需部署 Microsoft Graph Connector Agent。
安全前置作業提醒：連接器會完整繼承來源系統權限；若原始 Wiki 或 CRM 權限設定過於寬鬆（全員可讀），接入後 Copilot 也會讓全員查到該資料，因此導入前須先清理來源系統權限。

### 二、 跨 Microsoft 365 應用程式生成、視覺化與分析內容

1. 跨 App 內容流轉工作流：
Word → PowerPoint：在 PowerPoint 中透過 Copilot 參照 Word 企劃書（Create presentation from [file]），自動生成結構化投影片大綱、講者備忘稿與配圖。
Excel 數據分析與圖表生成：在 Excel 中使用 Copilot（前提：資料須格式化為 Excel Table 格式或支援的結構化範圍，且檔案儲存於 OneDrive / SharePoint 並開啟自動儲存）進行趨勢分析、公式撰寫、新增公式欄、樞紐分析表與視覺化圖表生成。
圖片與視覺元素生成（Designer / Image Generation）：可在 Copilot Chat、PowerPoint 或 Word 中透過自然語言指令生成商務插圖、簡報視覺或概念圖，並可進一步指定風格、比例或微調元素。
2. 透過 Work IQ 推導洞察與商業目標驗證：
利用 Work IQ 串聯郵件往來、會議決策、檔案版本與外部連接器訊號（如 CRM 客戶紀錄），產出跨來源商業洞察（例如：比對專案進度報告與近兩週 Teams 討論，識別延誤風險）。
解讀與驗證（Interpret and validate）：AI 生成商業分析或圖表後，必須核對兩件事：（1）數據與來源引用是否真實準確（防止計算邏輯誤解或欄位抓錯）；（2）產出是否對齊預設的商業目標與受眾需求。

## 3.2 使用 Microsoft 365 Copilot 管理會議與協作

### 一、 會議全生命週期協作（會前 → 會中 → 會後）

| 階段 | 核心功能 / 工具 | 運作機制與考題重點 |
| --- | --- | --- |
| 會前準備（Prepare for a meeting） | Copilot Chat / Outlook / Teams 會前摘要 | 會議開始前，利用 Copilot 彙整與會者背景、相關往來信件、過往會議紀錄與共用文件，自動生成會前簡報與建議提問清單。 |
| 會中引導（Facilitator 代理） | Facilitator Agent（Teams 會議與 Teams Rooms） | 擔任會議中的即時 AI 筆記員（Note-taker）與議程計時員（Timekeeper）：<br>• 啟用時機：排程會議時於 Options > Copilot and other AI 開啟，或於會議中從 More actions > Turn on Facilitator 開啟（注意：僅支援排程會議，不支援即時會議 Instant meetings；且需啟用會議轉錄與 Loop 元件）。<br>• 議程與計時：自動讀取會議邀請或 Loop 筆記中的議程並隨討論進度打勾，亦可在聊天室 @Facilitator 設定獨立計時器（如 @Facilitator, add a timer for five minutes）。<br>• 筆記儲存：即時筆記存於 Microsoft Loop，所有與會者可同步共編；2026/07/31 更新考點：@Facilitator 生成正式文件（如 BRD）改上傳至 OneDrive（不再生成獨立 Loop 檔案），但即時會議筆記（Live notes）仍正常運作。 |
| 會中補進度（Real-time catchup） | Teams 會議側邊欄 Copilot | 遲到進入會議或短暫離席時，開啟 Copilot 點選摘要指令（如「我錯過了什麼？」、「目前有哪些決議與歧見？」），在不打斷講者的情況下快速掌握討論脈絡。 |
| 會後覆盤（Intelligent recap） | Teams 智慧摘要（Intelligent recap） | 會議結束後於行事曆或會議聊天室的 Recap 分頁查看：自動生成AI 會議摘要、關鍵決策、待辦行動項目（Action items）、講者時間軸標記（Speaker markers）以及個人化 `@提及` 標記（方便直接跳轉至自己被點名的片段）。 |

### 二、 Copilot Pages 協作編輯機制

Copilot Pages 是基於 Microsoft Loop 元件 的持久性動態畫布（Persistent Canvas），專為「人機與團隊多人即時共編」設計：
1. 運作流程：在 Copilot Chat 獲得滿意回應後，點選回應下方的 「在頁面中編輯（Edit in Pages）」，即可將對話內容轉化為獨立的 Copilot Page 並排顯示於右側。
2. 核心優勢與協作特徵：
多人即時同步：將 Page 連結透過 Teams 或 Outlook 分享給同事後，所有人可同時在頁面上直接編輯文字、新增留言（Comments）、插入表格或任務清單，變更即時同步。
持續呼叫 Copilot 共編：在開啟的 Copilot Page 中可隨時輸入指令（Ask Copilot），要求 AI 針對頁面特定段落改寫、新增目錄、轉換為圖表或整合新的參考資料。
與 Copilot Notebooks 的關係：單一 Copilot Page 可獨立分享（支援 Loop 跨租戶訪客權限）；多份 Copilot Pages 則可彙整進同一個 Copilot Notebook 作為專案知識庫的一部分（但 Notebook 本身僅限組織內部成員分享）。

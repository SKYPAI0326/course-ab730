# Domain 4：透過代理推動商務成果（Drive business outcomes by using agents）｜佔比 20–25%

資料來源：Microsoft Learn AB-730 Study Guide (2026/10/20)、Copilot Cowork Overview (2026/11/18)、Use Copilot Cowork (2026/11/25)、Responsible AI FAQ for Copilot Cowork (2026/11/06)、Explore Prebuilt Microsoft Copilot Agents

## 4.1 選用預建 Microsoft 365 Copilot 代理（Prebuilt Agents）

### 一、 五大核心預建代理（Prebuilt Agents）功能與適用場景

在 Microsoft 365 Copilot 體驗中，可從左側導覽列 Agents（或 All agents 商店）選用微軟官方預建代理，亦可透過右側欄或 @ 提及跨體驗套用，並使用 Filter chats by agents 快速篩選特定代理的對話紀錄：

| 預建代理名稱 | 核心能力與特色 | 最佳商務場景 | 重要限制（考題常見選項） |
| --- | --- | --- | --- |
| Analyst（分析師） | 具備多步驟迭代推理能力，可執行 Python 程式碼進行複雜數據查詢、趨勢分析與圖表視覺化（支援檢視推理過程）。 | 銷售報表拆解、異常值偵測、財務試算表深度統計分析。 | 需結構化資料（如乾淨表格）；若輸入雜亂非結構化純文字易失準。 |
| Researcher（研究員） | 整合企業內部 Work IQ 資料與公開網路資訊，執行多步驟深度調查，產出附帶引用來源的結構化報告。 | 競品市場分析、客戶背景深度調查、跨專案文件綜整簡報。 | 執行時間較長，若提示詞過於寬泛會導致研究範圍發散。 |
| Writing Coach（寫作教練） | 針對既有草稿提供語氣（Tone）、結構流暢度、一致性與文法優化建議。 | 潤飾高階主管匯報信件、客戶提案書、跨文化專業商務溝通。 | 專注於文字品質與結構優化，不執行跨系統資料查詢或自動化動作。 |
| Prompt Coach（提示詞教練） | 協助使用者將模糊的初步想法改寫為結構完整（含目標、脈絡、來源、格式）的高效提示詞。 | 團隊導入 Copilot 初期標準化提示詞品質、優化複雜任務指令。 | 僅負責改寫優化提示詞，不會直接執行該提示詞（須將優化後的提示詞貼給 Chat 或其他代理執行）。 |
| Idea Coach（創意教練） | 扮演策略挑戰者與腦力激盪夥伴，主動提出反對意見（Devil's advocate）、SWOT 分析與替代方案。 | 專案規劃前壓力測試、商業模式腦力激盪、預判利害關係人質疑。 | 屬於發散與邏輯辯證工具，不會替你查詢公司內部機密報表。 |

### 二、 決策矩陣：何時選用「預建代理」vs. 改建「自訂代理（Custom Agent）」？

優先選用預建代理（Prebuilt Agent）：
需求屬於通用商務能力（深度研究、數據分析、寫作潤飾、提示詞優化、腦力激盪）。
需要零建置時間、開箱即用，且無需限定於特定私有知識庫。
改建自訂代理（Custom Agent，透過 Agent Builder / Copilot Studio）：
需要將回答嚴格限定於特定知識來源（例如僅能依據特定 SharePoint 人資規章資料夾回答，最多可掛載 20 個知識來源）。
需要固化專屬角色指令（System Instructions）與標準作業流程（SOP）（例如 Teams 頻道內部的 IT 報修分流機器人），並發布給整個部門或組織重複使用。
註：2026/10/20 改版後，AB-730 不再考如何從零動手建立或設定自訂代理的技術步驟，僅考情境判斷與選用決策。

## 4.2 使用 Microsoft Copilot Cowork 執行商務任務

### 一、 Copilot Cowork 核心定位與執行架構

Microsoft Copilot Cowork 是代理式執行（Agentic Execution）工作區，能將複雜商務目標拆解為多步驟計畫，並代表使用者跨 Microsoft 365 應用程式實際執行動作（「不只是告訴你怎麼做，而是替你把工作做完」）：
跨 App 執行範圍：透過 Outlook 寄發/回覆/分類信件與設定郵件規則、管理行事曆與排程會議、建立與編輯 OneDrive/SharePoint 中的 Word / Excel / PowerPoint / PDF 檔案、在 Teams 頻道或聊天室發文、編輯 OneNote 頁面、執行跨組織深度研究與瀏覽器任務。
引用既有脈絡（`/` Context Picker）：在 Cowork 輸入框鍵入 `/`，可選擇 Copilot 分頁引入先前的 Copilot Chat 對話或 Cowork 任務成果（接續思考並轉化為執行），或選擇 Chats 分頁引入 Teams 對話。
計費與啟用：按用量計費，消耗 Copilot Credits；預設狀態為關閉，須由管理員啟用。

### 二、 任務生命週期審查：計畫（Plan）→ 進度（Progress）→ 結果（Results）

1. 計畫（Plan）：
接收到任務後，Cowork 會將需求拆解為逐步執行計畫（在 GCC 環境中會於開始執行前先完整顯示計畫供審查與修改）。
執行期間可隨時透過 暫停控制 介入調整方向：
軟暫停（Pause - soft）：讓 Cowork 完成目前正在執行的這一步驟後再暫停，適合檢視階段性進度。
硬暫停（Pause - hard）：立即中斷（包含執行到一半的步驟），適合發現方向錯誤需緊急止血時。
2. 進度（Progress）：
畫面即時顯示完成百分比進度條（Progress bar）、逐步執行日誌（Step-by-step log，如 Searching OneDrive、Composing email）、Input folder（提供的背景檔案）與 Output folder（產出檔案）。
強制人工核准閘門（Approval Prompts）：在執行重要或不可逆動作（如發送 Email、排程會議、Teams 發文、建立 Outlook 郵件規則、編輯 OneNote 頁面）前，Cowork 必定暫停並跳出核准卡片（Approval Card），顯示完整內容預覽與風險等級標示（中／高風險 Risk level indicator）。使用者可選擇核准（如 Send / Post / Approve once）或點選 Cancel 取消。
3. 結果（Results）與排程管理（Automations）：
任務完成後於 Output folder 檢視、下載產出檔案或要求修改。
自動化排程管理：透過左側導覽的 Automations 分頁（或 Task views），統一檢視所有任務狀態、管理週期性排程提示詞（Scheduled prompts）以及事件驅動任務（Event-driven tasks，如收到特定信件或 Teams 訊息時觸發）。

### 三、 技能機制（Skills）：預建技能 vs. 自訂技能

Cowork 在執行任務時會自動載入對應的 技能（Skills），並在側邊欄顯示目前啟用的技能：
1. 預建技能（Prebuilt Skills）：微軟內建的標準任務能力（如撰寫與發送郵件、建立簡報、排程會議、深度研究、管理收件匣等），開箱即用。
2. 自訂技能（Custom Skills）：將團隊重複性工作流封裝為可重複使用的技能包。
儲存路徑與架構（考題細節）：儲存於個人 OneDrive 的 `/Documents/Cowork/skills/<skill-name>/SKILL.md`（檔案上限 1 MB，包含 YAML frontmatter 的 name 與 description 以及 Markdown 指令；可額外附加最多 20 個輔助參考檔或腳本，單一技能總容量上限 10 MB）。
探索與數量上限：Cowork 在每次會話（Session）啟動時自動探索 /Documents/Cowork/skills/ 內的自訂技能；單一使用者最多可建立 50 個自訂技能。
建立方式與品質評分：可透過 Plugins > Add > New skill 引導介面、對話直接要求建立，或手動於 OneDrive 建立 SKILL.md。Cowork 提供靜態品質檢查（不執行程式碼），依 Trigger clarity（觸發清晰度）、Instruction specificity（指令明確度）、Scope boundaries（範圍邊界）、Robustness（強健性） 四大維度各 25 分（總分 100 分）產出 Skill Report。
平台限制：行動版（Mobile）Cowork 不支援自訂技能。

### 四、 安全考量與已知限制（Responsible AI & Governance）

1. 嚴格權限與合規邊界：Cowork 僅使用登入者既有的 Microsoft 365 憑證與存取權限，無法跨租戶存取資料，亦不會繞過條件式存取（Conditional Access）或 DLP 原則；來源檔案的敏感度標籤會自動繼承至 Cowork 產出的新檔案中。
2. 瀏覽器任務安全規則（Browser Tasks）：
遇到需要人類判斷或安全驗證的步驟（如 MFA 多重要素驗證、CAPTCHA 驗證碼、付款確認）時，Cowork 會將瀏覽器控制權交還給使用者（Hand-off），絕不自行嘗試破解或繞過。
不繞過網站服務條款、不冒充人類與他人互動、所有瀏覽器操作皆寫入統一稽核日誌（Unified audit log）。
3. 高風險場景限制與人工覆核：
不適用於無人工審核且要求 100% 零誤差的關鍵場景（如正式法律訴訟文件提交、醫療診斷決策、未經審批的金融交易）。
自訂技能未經微軟官方驗證，品質取決於撰寫者，所有產出仍須經人工審閱確認。
4. GCC（政府社群雲）環境差異：功能與全球商業版（Worldwide）不同，例如 GCC 環境中在開始執行前會先顯示完整計畫供確認，且使用者無法對回應或文件留下評論（Comments）。

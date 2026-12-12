# Domain 2：使用 Microsoft 365 Copilot 管理提示詞與對話（Manage prompts and chats by using Microsoft 365 Copilot）｜佔比 20–25%

資料來源：Microsoft Learn AB-730 Study Guide (2026/10/20)、Microsoft Support Scheduled Prompts (2026/11)、Personalize Copilot Memory & Custom Instructions (2026/11)、Overview of Copilot Pages and Notebooks Permissions (2026/05)

## 2.1 在 Microsoft 365 Copilot 中建立與管理提示詞

### 一、 有效提示詞四大核心要素（Goal / Context / Source / Expectations）

撰寫高品質商業提示詞時，應包含以下四個要素以減少幻覺並提升精準度：
1. 目標（Goal）：明確指出你要 Copilot 產出什麼結果（例如：「產出 5 點執行摘要」、「建立專案風險評估表」）。
2. 脈絡（Context）：說明任務背景、受眾是誰、商業目的為何（例如：「這份報告要提交給財務長作為 Q4 預算審批依據」）。
3. 來源（Source）：指定 Copilot 應參考哪些檔案、信件、會議或人員（透過 / 參照具體資源，而非讓 AI 泛泛搜尋全租戶資料）。
4. 期望格式與限制（Expectations）：設定語氣、長度、輸出結構或排除條件（例如：「以條列式呈現、不超過 200 字、語氣專業客觀」）。

### 二、 模型選擇（Model Selection）策略（2026 年最新考點）

Copilot Chat 支援依據任務複雜度與時效需求切換推理模式／模型：
Auto（自動路由）：預設模式，系統依據提示詞複雜度自動分配合適的模型與推理深度。
Quick response（快速回應）：適用於事實查詢、簡單摘要、文字潤飾等低延遲任務。
Think deeper（深度推理）：適用於多步驟邏輯推演、複雜商業策略分析、跨文件深度綜合比較；回應時間較長但推理鏈條更嚴謹。
第三方模型支援（如 Anthropic Claude）：若租戶管理員在 Microsoft 365 系統管理中心啟用，使用者亦可在模型選擇器中選用經核准的模型（所有支援模型皆受相同企業資料保護 EDP 規範約束）。

### 三、 資源參照（/ ContextIQ）規則與限制

在 Copilot 提示詞框中輸入 `/`（斜線）可喚起 ContextIQ 選單，將特定企業資源精準綁定為接地來源（Grounding Source）：
可參照資源類型：OneDrive / SharePoint 檔案（Word、Excel、PPT、PDF）、電子郵件（Emails）、會議（Meetings）、人員（People）與 Teams 訊息。
考試常見限制與陷阱：
1. 檔案必須位於 OneDrive 或 SharePoint（純本機硬碟且未同步的檔案無法透過 / 檢索）。
2. 受密碼保護加密或使用者無讀取權限的檔案，不會出現在 / 搜尋清單中。
3. 當單一對話需聚焦於特定幾份核心文件時，優先使用 / 明確點名，或改用 Copilot Notebooks 隔離雜訊。

### 四、 提示詞生命週期管理：儲存、排程、分享與迭代

1. 儲存提示詞（Save a prompt）：將高頻使用的優質提示詞儲存至個人提示詞庫（Copilot Prompt Gallery），方便日後一鍵呼叫重複使用。
2. 排程提示詞（Schedule a prompt / Scheduled tasks）：
設定特定時間與重複頻率自動執行提示詞（例如：「每個工作日早上 8:00 彙整今日待辦、會議準備需求與我欠他人的回覆草稿」）。
考點細節：
排程提示詞執行後，結果會出現在 Copilot 視窗左側的 Chats 清單中（標題為粗體並帶有排程圖示），統一管理入口位於左側邊欄頂部的 Task icon → Scheduled 分頁（可執行 Run now、Edit Schedule、Pause、Delete）。
安全邊界：排程提示詞可用於自動「草擬回覆」或「產出摘要」，但涉及對外發信或修改行事曆等高風險動作時，仍須設定人工核准確認，不可無條件自動寄出。
平台限制：排程功能於 Copilot Chat（網頁版與桌面版）提供，不包含行動版（Mobile）與部分獨立視窗端點，且需具備 Microsoft 365 Copilot 授權。
3. 分享提示詞（Share a prompt）：可將提示詞連結分享給團隊成員，促進組織內最佳實務（Best practices）推廣；注意：分享提示詞僅分享「指令文字範本」，接收者執行時仍只會存取「接收者自己有權限的資料」，不會因此獲得分享者的檔案權限。
4. 迭代優化（Refine prompts）：採用多輪對話漸進式微調（先求大綱與結構 → 再補充細節數據 → 最後調整語氣與排版），並可善用 Prompt Coach 預建代理協助改寫提示詞。

### 五、 Copilot 記憶（Memory）、自訂指令（Instructions）與暫時對話（Temporary Chat）

| 機制名稱 | 運作方式與用途 | 管理路徑與限制（必考點） |
| --- | --- | --- |
| Copilot 記憶（Memory in Work IQ） | 記住使用者明確要求記住的事實與偏好（例如：「請記住我寫報告偏好條列式與清晰標題」）。僅在使用者表達明確記憶意圖時寫入，不會隨意把一般任務指令當成長期記憶。 | 路徑：Settings > Personalization > Copilot Memory（可隨時檢視、編輯或刪除；支援 Purview eDiscovery 稽核）。限制：目前不適用於 Agents。 |
| 自訂指令（Custom Instructions） | 設定全域預設行為準則（例如：「一律使用專業簡潔的商務語氣、回覆優先給結論」），套用於後續所有一般對話。 | 路徑：Settings > Personalization > Custom Instructions。限制：目前不適用於 Agents。 |
| 對話紀錄與工作洞察（Chat history & work insights） | 從過往對話與 M365 工作訊號推斷使用者習慣。若關閉此開關，系統將刪除推斷出的記憶；若在刪除後 30 天內重新開啟，系統會恢復先前刪除的推斷記憶。 | 若要徹底清除特定記憶，須同時在 Memory 設定中刪除該條目並管理 Chat history 設定。 |
| 暫時對話（Temporary Chat） | 開啟不留存紀錄的隔離對話視窗（右上角 Start a new temporary chat），討論內容不會寫入 Copilot Memory，也不用於後續個人化推斷（適合處理高度敏感或一次性草稿）。 | IT 管理員於法定資料保留期間（Retention period）內仍可依合規規範存取。 |

## 2.2 在 Microsoft 365 Copilot 中管理對話與 Notebooks

### 一、 對話歷史管理（Chat Management）

在 Copilot Chat 左側邊欄可進行：搜尋先前對話（Find a previous chat）、重新命名對話（Rename）（建議將重要專案對話重新命名以利日後檢索）、以及刪除對話（Delete）。

### 二、 Copilot Notebooks（受控專案工作區）核心機制與權限規則

Copilot Notebooks 是專為特定專案或主題設計的聚焦型工作區（儲存於使用者擁有的 SharePoint Embedded 容器中，在管理中心對應之應用程式名稱為 Loop）。
1. 核心價值（範圍限定接地 Scoped Grounding）：
相較於 Copilot Chat 會搜尋全租戶所有有權限的資料，Copilot Notebook 只會根據你加入該筆記本內的參考資料（References）與頁面（Pages）進行推理與回答，大幅降低跨專案資料混雜的雜訊。
2. 支援的參考來源類型（依授權區分）：
標準來源（Standard sources）：PDF、Word、Excel、PowerPoint、Copilot Pages、圖片、音訊、外部網頁 URL。
進階來源（Premium sources，僅限具備 Microsoft 365 Copilot 授權者）：Teams 內容、SharePoint / OneDrive 企業內容、內部 URL。
3. 分享與權限機制（考題高頻陷阱！）：
對話隱私隔離：即使你將 Copilot Notebook 分享給團隊成員，筆記本內的 Copilot 對話紀錄（Chats）仍是個人私密的，每位協作者都有自己獨立的對話串，彼此看不到對方的提問紀錄。
檔案權限繼承原則：分享筆記本時，系統會嘗試自動邀請接收者存取筆記本內連結的檔案；但這不會繞過 Microsoft 365 原有的安全控管。如果你本身沒有某份連結檔案的「分享權限」，或是檔案受嚴格敏感度標籤限制，該檔案對接收者仍會保持受限狀態，接收者必須另外申請檔案存取權限。
OneNote 特殊規則：若筆記本中包含 OneNote 節（Section）或頁面（Page），必須分享整個 OneNote 筆記本，接收者才能存取該內容。
外部訪客限制（Guest / External Sharing）：Copilot Notebooks 不支援外部（External / Guest）分享（僅限組織內部成員協作；若需外部協作，僅能針對單一 Copilot Page 透過 Loop 跨租戶訪客存取變通處理）。

# Module 4：預建代理與 Microsoft Copilot Cowork（Domain 4）

- **授課時長**：80 分鐘（Day 2 上午 10:40–12:00）
- **官方考科佔比**：**20–25%**（**2026/10/20 改版全新核心領域！**）
- **知識庫座標**：`docs/knowledge-base/05_Domain4_預建代理與CopilotCowork.md`、`07_AB730_高頻情境決策矩陣與易混淆概念對照.md`（對照四、對照六）

---

## 一、開場破冰「職場踩坑情境」（5 分鐘）

> **情境故事**：新創公司營運經理交辦給 Microsoft Copilot Cowork 一個多步驟任務：「整理本季遲交貨的供應商清單 → 做成檢討簡報存到 OneDrive → 寄出正式違約警告信給 3 家供應商」。經理出門喝咖啡前超擔心：「慘了！Cowork 會不會在我沒看過信件內容之前，就直接把警告信寄給客戶了？如果中途我發現抓錯資料，能不能先讓它把正在做這步做完再停，或是立刻緊急急煞？」

- **答案預告**：完全不用怕！Cowork 執行寄信／排程／Teams 發文等中／高風險動作前，**必定觸發強制審查閘門（Approval Card）**顯示風險等級並等待人工核准；中途調整可用 **軟暫停（做完這步停）** 或 **硬暫停（立刻急煞）**！

---

## 二、簡報分頁腳本（Slide-by-Slide）

| 頁次 | 投影片標題 | 畫面視覺與核心重點 | 講師講解金句與考點提示 |
| --- | --- | --- | --- |
| S01 | **2026/10/20 改版重點提醒** | 新舊對照框：已刪除「動手建立與管理自訂代理」技術步驟；改為聚焦 **「選用預建代理」**、**「判斷何時改建自訂代理」** 與 **「Microsoft Copilot Cowork 代理式執行」** | 提醒學生：從左側導覽列 `Agents / All agents` 選用代理，並可用 **`Filter chats by agents`** 快速篩選特定代理的歷史對話。 |
| S02 | **五大核心預建代理（Prebuilt Agents）功能與紅線** | 五張角色人物卡（對齊 07 對照四）：<br>• **Analyst**：可跑 **Python** 深度數據分析與圖表（需乾淨表格，不吃雜亂純文字）<br>• **Researcher**：結合 Work IQ + 公開網頁多步驟深度調研附引用（耗時長，不適合秒級問答）<br>• **Writing Coach**：潤飾**既有草稿**語氣與結構（不查內部資料庫）<br>• **Prompt Coach**：將模糊想法改寫為結構化提示詞（**只改寫不執行！**）<br>• **Idea Coach**：扮演魔鬼代言人（Devil's advocate）、SWOT 與壓力測試（不查機密報表） | **最高頻陷阱**：`Prompt Coach` 只負責幫你把提示詞寫好，**絕不會直接幫你執行任務**；`Writing Coach` 是改寫既有草稿，不是從零去查 CRM 寫報告！ |
| S03 | **決策矩陣：預建代理 vs. 自訂代理（Custom Agent）** | 左右天平圖：<br>• **選預建**：通用商務能力、零建置、開箱即用<br>• **改建自訂（Agent Builder / Copilot Studio）**：須將回答嚴格限定於特定知識庫（**最多掛載 20 個知識來源**）、固化團隊專屬 SOP 與 System Instructions 並規模化分發 | 看到「僅能依據特定人資規章 SharePoint 資料夾回答」或「最多 20 個來源＋發布給全公司」→ 秒選 **Custom Agent**！ |
| S04 | **Microsoft Copilot Cowork：從「回答」進化到「代辦」** | 架構圖：多步驟跨 App 執行（Outlook 發信/規則、排程會議、OneDrive/SharePoint 建檔、Teams 發文、OneNote 編輯、深度研究、瀏覽器任務）；可用 `/` 引入先前的 `Copilot` 對話或 Teams `Chats` | **必背規格**：按用量消耗 **Copilot Credits**；**預設關閉**，須由管理員啟用。 |
| S05 | **Cowork 任務生命週期與四大安全控制機制** | 三階段：`Plan（計畫）→ Progress（進度條/日誌/Input & Output folder）→ Results（結果與 Automations 分頁）` ＋ 四張安全盾牌卡（對齊 07 對照六） | **必背四大控制**：<br>1. **軟暫停（Pause - soft）**：做完目前這一步再停<br>2. **硬暫停（Pause - hard）**：立刻中斷目前步驟<br>3. **強制審查閘門（Approval Gate）**：中/高風險或不可逆動作前必停，顯示風險等級＋內容預覽等待核准<br>4. **瀏覽器接手（Browser Hand-off）**：遇 **MFA、CAPTCHA、付款** 時交還人類操作，絕不繞過！ |
| S06 | **技能機制（Skills）：預建技能 vs. 自訂技能（必背數字！）** | 檔案樹圖示：OneDrive `/Documents/Cowork/skills/<skill-name>/SKILL.md` | **數字與規範一次背齊**：<br>• 會話啟動時**自動探索**<br>• 單一使用者上限 **50 個**自訂技能<br>• `SKILL.md` 上限 **1 MB**（含 YAML frontmatter `name`/`description`），最多附 **20 個**輔助檔，單一技能總上限 **10 MB**<br>• 靜態品質評分（不執行程式碼）：`Trigger clarity` / `Instruction specificity` / `Scope boundaries` / `Robustness` 各 25 分（滿分 100）<br>• **行動版（Mobile）不支援自訂技能**；自訂技能未經微軟驗證，產出仍須人工審閱！ |
| S07 | **Cowork 治理邊界與 GCC 環境差異** | 安全邊界清單：繼承登入者權限／條件式存取／DLP／敏感度標籤；不適用於 100% 零誤差無人審核的法律訴訟、醫療診斷、未審批金融交易；所有瀏覽器操作記入 **Unified audit log** | **冷門但必考**：**GCC（政府社群雲）**環境會在開始執行前先顯示完整計畫供審查，且使用者**無法對回應或文件留下評論（Comments）**。 |

---

## 三、雙軌課堂實作任務單（Lab 4）

### Lab 4A：五大預建代理精準點將與 Cowork 安全審查模擬（15 分鐘｜雙軌共通）
1. **第一關（五大代理快選）**：為下列情境填入正確代理（`Analyst` / `Researcher` / `Writing Coach` / `Prompt Coach` / `Idea Coach`）：
   - (a) 將 3 份乾淨的區域銷售 CSV 進行異常值統計並跑 Python 畫出趨勢圖 → ________
   - (b) 新手不會寫結構化指令，想把 15 字想法改寫成標準提示詞範本給團隊複用 → ________
   - (c) 整合公司內部過往簡報與公開新聞，產出 10 頁附引用來源的競品分析報告 → ________
   - (d) 已經寫好給董事長的道歉信草稿，想確認語氣是否太強硬、段落是否流暢 → ________
   - (e) 準備向創投提案，想先請 AI 扮演反對派挑毛病並做 SWOT 壓力測試 → ________
2. **第二關（Cowork 緊急處置判讀）**：
   - (a) 發現 Cowork 抓錯季報年份、正在草擬錯誤的財務分析，想立刻中止該步驟避免浪費 Copilot Credits，應按「軟暫停」還是「硬暫停」？
   - (b) Cowork 執行跨站採購比價的瀏覽器任務時，供應商網站跳出「請勾選我不是機器人（CAPTCHA）」與 MFA 驗證，系統會如何處理？

- **參考解答**：
  - 第一關：(a) `Analyst`｜(b) `Prompt Coach`｜(c) `Researcher`｜(d) `Writing Coach`｜(e) `Idea Coach`
  - 第二關：(a) **硬暫停（Pause - hard）**｜(b) 觸發 **瀏覽器控制權交還（Browser Hand-off）**，請使用者手動完成驗證，絕不嘗試破解或繞過。

### Lab 4B：設計你的第一個 Cowork Custom Skill（`SKILL.md` 草擬演練｜10 分鐘）
- **📁 實作素材**：[`labs-assets/Lab4_CustomSkill_SKILL_範本.md`](../../labs-assets/Lab4_CustomSkill_SKILL_範本.md)（主題「社團活動結案報告自動彙整」標準範例＋四維自評表）
- **📖 名詞卡**：Skills、YAML frontmatter、Approval Gate、Pause soft/hard → [學員詞典 H 區](../student-guide/00_零基礎名詞白話詞典與雙語對照.md)
- **Track A（無付費授權／本地 Markdown 撰寫）**：
  1. 閱讀範本，用螢光筆標出四維對應段落：`description`＋When to use（觸發清晰度）、Steps（指令明確度）、When NOT to use（範圍邊界）、Guardrails（強健性）。
  2. 依範本末「學員練習」改寫成自己的主題（如讀書會記錄整理），含 YAML frontmatter `name` 與 `description`。
  3. 標出正確存放路徑 `/Documents/Cowork/skills/<你的-skill-name>/SKILL.md`，與同組互評四維分數。
- **Track B（有付費授權且管理員已啟用 Cowork）**：
  - 透過 `Plugins > Add > New skill` 貼上範本建立自訂技能，檢視系統產出的 **100 分靜態 Skill Report**，並派發一個低風險多步驟任務觀察 `Plan → Progress → Output folder` 與核准卡片介面。
- **✅ 操作檢核點**：
  - [ ] `name` 為小寫英數與 `-`，且與資料夾名稱一致
  - [ ] `description` 同時寫出「何時用＋何時不用」
  - [ ] 至少 3 個 Steps、2 條 Guardrails，且明確「不寄信／不發文」
  - [ ] 能背出規格：50 個／1 MB／20 附件／10 MB／Mobile 不支援

---

## 四、本單元考前秒殺檢查點
- [ ] 五大預建代理分工：`Analyst`（Python 數據）、`Researcher`（Work IQ+Web 深度報告）、`Writing Coach`（潤飾既有草稿）、`Prompt Coach`（只改提示詞不執行）、`Idea Coach`（魔鬼代言人）。
- [ ] Custom Agent：嚴格限定知識庫（最多 20 個來源）＋ 團隊 SOP 規模化分發。
- [ ] Cowork 四大安全機制：軟暫停、硬暫停、強制審查閘門（中/高風險必停）、瀏覽器接手（MFA/CAPTCHA/付款）。
- [ ] Custom Skills 必背參數：`/Documents/Cowork/skills/<name>/SKILL.md`、會話啟動自動探索、上限 50 個、SKILL.md ≤ 1 MB、最多 20 附件（總 ≤ 10 MB）、Mobile 不支援。

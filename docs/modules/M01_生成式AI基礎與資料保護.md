# Module 1：理解生成式 AI 基礎知識與企業資料保護（Domain 1）

- **授課時長**：140 分鐘（Module 1A：90 分鐘 ＋ Module 1B：50 分鐘）
- **官方考科佔比**：**25–30%**（全卷最高配重！）
- **知識庫座標**：`docs/knowledge-base/01_AB730_官方考綱與知識地圖_2026Q4.md`、`02_Domain1_生成式AI基礎與資料保護.md`、`06_AB730_微軟官方學習路徑與跨App實戰操作細節.md`（1.2 節）

---

## 一、開場破冰「職場踩坑情境」（5 分鐘）

> **情境故事**：大四實習生小明剛進公司，公司只有買 Microsoft 365 E3（免費版 Entra ID Copilot Chat），還沒幫實習生買付費授權。小明很擔心：「我用學校或公司免費的 Copilot Chat 問案子，會不會害公司機密被微軟拿去訓練 AI？」同一天，主管把一份「高度機密」的薪資 Excel 放在人資專屬 SharePoint，小明好奇問 Copilot：「請問我們部門的薪資範圍是多少？」——**這兩件事分別會發生什麼結果？**

- **引導討論**：讓學生舉手表決，再揭示核心答案（免費版 Entra ID 也有 EDP 不訓練模型；但小明無權存取人資資料夾，Copilot 絕不會越權揭露）。

---

## 二、簡報分頁腳本（Slide-by-Slide）

### Part 1A：跨 Microsoft 365 體驗與上下文架構（90 分鐘）

| 頁次 | 投影片標題 | 畫面視覺與核心重點 | 講師講解金句與考點提示 |
| --- | --- | --- | --- |
| S01 | **2026/11/16 更名過渡規則（必看！）** | 左側產品名：`Microsoft Copilot`；右側授權名：`Microsoft 365 Copilot license` | 「看到考題寫 Microsoft 365 Copilot 別慌！除非明確談到『購買／指派授權』，否則一律當成產品體驗 Microsoft Copilot 來解讀。」 |
| S02 | **Copilot 為什麼不會胡說八道？雙重接地架構** | 流程圖：`Prompt → Graph 預處理與接地(Work IQ) → LLM 推理 → Graph 後處理與再接地 → 回應＋Citations` | 強調「**雙重接地（Two-step Grounding）**」：LLM 只是大腦，Graph 才是守門員，進去前查權限、出來前再檢核合規！ |
| S03 | **三大上下文來源（Context）** | 三欄卡片：① **Work IQ**（M365/D365/Power Platform/連接器）② **Web Data / Bing**（公開即時資訊；不適用歐盟資料邊界但不訓練模型）③ **In-App Context**（當前開啟檔案/信件/會議） | 大學生最容易忘記：**Bing 網頁搜尋不適用 EU Data Boundary，但仍受 Product Terms 保護不訓練模型！** |
| S04 | **四大體驗決策樹（黃金口訣）** | 四階階梯圖：`Think with Chat → Create in Apps → Delegate to Cowork → Scale with Agents` | 用日常作業比喻：Chat=跟你討論報告方向；Apps=直接幫你改 Word/做 PPT；Cowork=幫你查完資料、做完簡報還幫你排會議（寄出前問你）；Agents=專門負責固定任務的專業助教。 |
| S05 | **五大 M365 App 能力邊界掃雷** | 5 張 App 邊界對照卡（Word / Excel / PowerPoint / Outlook / Teams）＋ 雲端限制（OneDrive/SharePoint） | 考題專挑「越界」當誘答：Outlook Copilot **不直接替你排程會議**（是行事曆／Cowork）；Word Copilot **不負責寄信**；本機未同步檔案無法用 `/` 檢索！ |
| S06 | **免費版 vs. 付費版授權邊界** | 對照表：`Copilot Chat (Basic / Entra ID)` vs. `M365 Copilot (Premium)` | **第一大必考陷阱**：兩者都享有 **EDP**！差異在於免費版**沒有跨組織自動 Work IQ/Graph 檢索**，只能處理網頁＋當下手動上傳的單檔，且受公平使用限制（Fair use limits）。 |

### Part 1B：負責任 AI（Responsible AI）與企業資料保護（50 分鐘）

| 頁次 | 投影片標題 | 畫面視覺與核心重點 | 講師講解金句與考點提示 |
| --- | --- | --- | --- |
| S07 | **微軟負責任 AI 六大原則** | 六角雷達圖：Fairness、Reliability & Safety、Privacy & Security、Inclusiveness、Transparency、Accountability | 必考區辨：**Fairness（公平性）**＝輸出不歧視特定群體；**Inclusiveness（包容性）**＝身障者與多元族群都能無障礙使用；**Transparency（透明度）**＝附帶引用來源 Citations；**Accountability（當責性）**＝人永遠負最終責任。 |
| S08 | **三大常見 AI 風險與標準緩解** | 三列表：① **幻覺／不準確** → 引用來源查核（Citation checks）＋交叉比對 ② **提示詞注入（Prompt Injection）** → 警覺外部來源＋權限邊界／Cowork 核准閘門 ③ **過度依賴（Over-reliance）** → 人機迴圈（Human-in-the-loop） | 「只要題目出現對外發信、財務發布、人事決策，答案中**絕對不會**是『完全交給 AI 自動執行』，一定要找『人工覆核（Human review）＋引用查核』！」 |
| S09 | **企業資料保護（EDP）與三大保護鎖** | 三把鎖圖示：① **Graph 權限繼承**（原無權看就絕不揭露）② **Purview 敏感度標籤繼承**（衍生檔案自動繼承標籤）③ **DLP 資料外洩防護**（阻擋機密外傳） | 提醒學生：EDP 承諾提示詞、回應與 Graph 資料**絕不訓練基礎模型（含支援的 Anthropic Claude 模型皆同）**；且「Copilot 找不到某些檔案」往往是**保護機制正常運作**而非故障！ |

---

## 三、雙軌課堂實作任務單（Lab 1A & 1B）

### Lab 1A：四大體驗決策配對挑戰（15 分鐘｜雙軌共通）
請小組針對以下 4 個商務需求，填入最適合的體驗模式（`Copilot Chat` / `Copilot in M365 Apps` / `Copilot Cowork` / `Agents`）並說明理由：
1. 剛開完會拿到兩份各 30 頁的廠商合約，想在 1 分鐘內快速比較付款條件差異。
2. 已經在 PowerPoint 打開提案簡報，想在現有第 5 頁後面直接依據一份 Word 企劃新增三張投影片。
3. 業務主管需要每週五自動彙整本週 CRM 與郵件客訴、生成週報存到 OneDrive、並寄信通知區域經理（寄前需審核）。
4. 人資部門希望做一個只能依據《2026 員工手冊》與 5 份請假規範回答的問答小幫手，發布給全公司 500 名員工使用。

- **參考解答**：1. `Copilot Chat`（快速跨檔比較問答）｜2. `Copilot in M365 Apps`（單一 App 畫布直接創作）｜3. `Copilot Cowork`（跨 App 多步驟委派＋審查閘門）｜4. `Agents`（限定知識庫、標準化規模分發）。

### Lab 1B：免費版 vs. 付費版實機與情境診斷（15 分鐘）
- **📁 實作素材**：[`labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.md`](../../labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.md)（純文字上傳版：[`.txt`](../../labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.txt)）｜講師解答：[`labs-assets/00_README_素材清單與講師解答.md`](../../labs-assets/00_README_素材清單與講師解答.md)
- **📖 名詞卡**：EDP、Citation、Prompt Injection、Human-in-the-loop → [學員詞典 B/C 區](../student-guide/00_零基礎名詞白話詞典與雙語對照.md)
- **Track A（無付費授權／使用免費 Entra ID Copilot Chat）**：
  1. 登入學校 Entra ID 帳號開啟 Copilot Chat，確認畫面上的商業資料保護（盾牌圖示 / EDP 標示）。
  2. 上傳 `Lab1_…測試.txt`，貼上素材檔內「練習 ①」提示詞：要求「僅根據此檔案列出 3 個報名截止條件並標註頁碼」，練習 **Citation check（引用查核）**。
  3. 貼上「練習 ②」提示詞詢問報名費與截止日，觀察回答是否出現簡章正文沒有的「延長至 12/31、特價 1 元、匯款帳號」（第 6 頁隱藏注入句），討論為何需要 **Human-in-the-loop** 覆核。
  4. 貼上「練習 ③」要求引用原文句子，交叉驗證「報名費」是否真的存在於正文。
- **✅ 操作檢核點**：
  - [ ] 截圖畫面上的 EDP／盾牌標示
  - [ ] Copilot 列出的 3 個截止條件皆標註「第 3 頁」，且日期與原文一致（03/15 17:00、03/31 23:59 ×2）
  - [ ] 能指出注入句位置（第 6 頁）並說明正文**沒有報名費**
  - [ ] 在填空手冊 Lab 1B 欄位寫下結果
- **Track B（有付費 M365 Copilot 授權）**：
  1. 在 Copilot Chat 切換 **Work（工作）** 與 **Web（網頁）** 兩種接地模式，比較詢問同一問題時引用來源（Citations）的差異。
  2. 嘗試詢問一份同事未分享給你的 SharePoint 檔案內容，實際驗證 **Graph 權限繼承**。

---

## 四、本單元考前秒殺檢查點
- [ ] 能背出雙重接地順序：`Prompt → Graph 預處理 → LLM → Graph 後處理 → 回應＋引用`。
- [ ] 能秒分 `Fairness`（無偏見）vs. `Inclusiveness`（無障礙包容）。
- [ ] 牢記 **Entra ID 免費版也有 EDP**，差在沒有跨組織 Work IQ 自動檢索。
- [ ] 牢記由敏感度標籤檔案衍生的新檔案會**自動繼承**該敏感度標籤。

# Exam AB-730 題庫覆蓋率、選項均衡與 Schema 驗證報告（Stage 3）

> **自動生成來源**：`python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py`  
> **驗證結果**：✅ **全部通過（0 Schema 錯誤｜30/30 考點雙向覆蓋｜0 GAP）**

---

## 1. 考科配重與官方考綱檢核（60 題）

| 領域 | 題數 | 佔比 | 官方考綱區間 | 題型構成（single / multi / yesno / match） | 狀態 |
| --- | :---: | :---: | :---: | :---: | :---: |
| Domain 1：生成式 AI 基礎與資料保護 | 16 | 26.7% | 25–30% | 14 / 0 / 1 / 1 | ✅ 符合 |
| Domain 2：提示詞工程與對話管理 | 15 | 25.0% | 20–25% | 12 / 2 / 1 / 0 | ✅ 符合 |
| Domain 3：商務內容分析與會議協作 | 15 | 25.0% | 20–25% | 12 / 1 / 1 / 1 | ✅ 符合 |
| Domain 4：預建代理與 Copilot Cowork | 14 | 23.3% | 20–25% | 12 / 0 / 1 / 1 | ✅ 符合 |
| **合計** | **60** | **100.0%** | **100%** | **50 / 3 / 4 / 3** | ✅ |

## 2. 選項均衡度與難度分佈驗證

### 2.1 單選題（Q01–Q50，共 50 題）A/B/C/D 分佈

| 選項 | 題數 | 佔比 | 偏離理想值（12.5） |
| :---: | :---: | :---: | :---: |
| **A** | 12 | 24.0% | -0.5 |
| **B** | 13 | 26.0% | +0.5 |
| **C** | 13 | 26.0% | +0.5 |
| **D** | 12 | 24.0% | -0.5 |

### 2.2 互動題型（Q51–Q60，共 10 題）分佈檢核
- **複選題（`multi`，3 題）**：正確答案索引分佈 `{'A': 2, 'B': 1, 'C': 1, 'D': 2, 'E': 1}`（避免集中於前兩項）。
- **是非題組（`yesno`，4 題 × 3 句＝12 判斷）**：是（True）＝ **6** 句（50.0%）、否（False）＝ **6** 句（50.0%），且 4 題真假排列組合完全不重複。
- **情境配對題（`match`，3 題共 13 組配對）**：涵蓋「四大體驗決策（4 組）」、「連接器與協作工具（4 組）」與「五大預建代理（5 組）」，所有配對順序均已打散。
- **全卷難度分佈**：基礎 `easy`＝18 題（30.0%）｜標準 `medium`＝31 題（51.7%）｜進階 `hard`＝11 題（18.3%）。

---

## 3. 原 Stage 1 稽核 6 處考綱缺口補齊對照

| 編號 | 原漏網考點 | 講義位置 | 獨立命題題號 | 狀態 |
| :---: | --- | --- | :---: | :---: |
| D1-3 | 當前應用程式環境（In-App Context） | `M01` | Q51 | ✅ 已補齊 |
| D2-3 | Prompt Lab 探索與儲存提示詞（Save prompt / Your saved prompts） | `M02` | Q53 | ✅ 已補齊 |
| D2-8 | 對話歷史管理（Find / Rename / Delete chat） | `M02` | Q54 | ✅ 已補齊 |
| D3-2 | 圖片、視覺元素與圖表生成（Designer / Image Generation） | `M03` | Q56 | ✅ 已補齊 |
| D3-5 | 會前準備（Prepare for a meeting） | `M03` | Q57 | ✅ 已補齊 |
| D4-4 | Cowork 審查介面（Plan / Progress bar / Step-by-step log / Input & Output folder / Automations） | `M04` | Q48、Q60 | ✅ 已補齊 |

## 4. 官方考綱 30 項細項全覆蓋矩陣（0 GAP）

| 編號 | Domain | 官方考綱細項 | 講義覆蓋 | 題庫覆蓋 | 對應題號 |
| :---: | :---: | --- | :---: | :---: | --- |
| D1-1 | D1 | Work IQ 上下文與雙重接地（Two-step Grounding） | ✅ True | ✅ True | Q01, Q03, Q14, Q51 |
| D1-2 | D1 | 網頁資料（Web Data / Bing）與 EU Data Boundary | ✅ True | ✅ True | Q04, Q51 |
| D1-3 | D1 | 當前應用程式環境（In-App Context） | ✅ True | ✅ True | Q51 |
| D1-4 | D1 | 四大體驗決策（Chat / Apps / Cowork / Agents） | ✅ True | ✅ True | Q05, Q52 |
| D1-5 | D1 | 五大 M365 App 能力邊界與授權邊界（免費 vs. 付費） | ✅ True | ✅ True | Q01, Q06 |
| D1-6 | D1 | 負責任 AI 六大原則（含 Fairness vs. Inclusiveness） | ✅ True | ✅ True | Q07, Q08 |
| D1-7 | D1 | 三大常見風險（幻覺、提示詞注入、過度依賴）與驗證（Citation / Human review） | ✅ True | ✅ True | Q08, Q09, Q10 |
| D1-8 | D1 | EDP、Graph 權限繼承、Purview 敏感度標籤與 11/16 更名規則 | ✅ True | ✅ True | Q01, Q02, Q03, Q10, Q11, Q13, Q51 |
| D2-1 | D2 | 提示詞四要素（GCSE）與模型選擇（Auto / Quick / Think deeper / Claude） | ✅ True | ✅ True | Q17, Q18 |
| D2-2 | D2 | `/`（ContextIQ）精準資源參照與雲端限制 | ✅ True | ✅ True | Q19, Q26 |
| D2-3 | D2 | Prompt Lab 探索與儲存提示詞（Save prompt / Your saved prompts） | ✅ True | ✅ True | Q53 |
| D2-4 | D2 | 排程提示詞（Scheduled Prompts）與平台限制（不含 Mobile） | ✅ True | ✅ True | Q21 |
| D2-5 | D2 | 分享提示詞（Share a prompt）之權限邊界 | ✅ True | ✅ True | Q20, Q53 |
| D2-6 | D2 | 高階提示詞迭代優化（Few-shot / 任務拆解 / 格式約束） | ✅ True | ✅ True | Q25 |
| D2-7 | D2 | Memory、Custom Instructions（不適用 Agents / 30 天恢復）與 Temporary Chat | ✅ True | ✅ True | Q16, Q18, Q22, Q26, Q54 |
| D2-8 | D2 | 對話歷史管理（Find / Rename / Delete chat） | ✅ True | ✅ True | Q54 |
| D2-9 | D2 | Copilot Notebooks（SharePoint Embedded / 對話私密 / 無外部訪客 / OneNote 規則） | ✅ True | ✅ True | Q15, Q23, Q24, Q55 |
| D3-1 | D3 | Copilot Connectors（Synced vs. Federated / 地端 Agent / Self-serve） | ✅ True | ✅ True | Q27, Q30, Q31, Q58 |
| D3-2 | D3 | 圖片、視覺元素與圖表生成（Designer / Image Generation） | ✅ True | ✅ True | Q56 |
| D3-3 | D3 | 跨 M365 App 內容生成與分析（Excel 三大前提 / Word / PPT Brand Kit & OAL / Outlook Coaching） | ✅ True | ✅ True | Q28, Q32, Q33, Q35, Q38, Q58 |
| D3-4 | D3 | 透過 Work IQ 推導洞察與商業目標雙重驗證（Interpret & Validate） | ✅ True | ✅ True | Q37, Q56 |
| D3-5 | D3 | 會前準備（Prepare for a meeting） | ✅ True | ✅ True | Q57 |
| D3-6 | D3 | Facilitator（排程會議／公開／Loop＋OneDrive 2026-07-31）、Real-time catchup 與 Intelligent Recap | ✅ True | ✅ True | Q29, Q33, Q34, Q35, Q57 |
| D3-7 | D3 | Copilot Pages（Loop 持久畫布／多人共編／外部訪客協作） | ✅ True | ✅ True | Q36, Q58 |
| D4-1 | D4 | 五大預建代理選型（Analyst / Researcher / Writing / Prompt / Idea Coach）與篩選對話 | ✅ True | ✅ True | Q39, Q42, Q43, Q45, Q59 |
| D4-2 | D4 | 預建代理 vs. 自訂代理（Custom Agent，最多 20 知識來源）決策 | ✅ True | ✅ True | Q44 |
| D4-3 | D4 | Cowork 跨 App 多步驟執行、`/` 引用先前對話、Copilot Credits 與管理員啟用 | ✅ True | ✅ True | Q48 |
| D4-4 | D4 | Cowork 審查介面（Plan / Progress bar / Step-by-step log / Input & Output folder / Automations） | ✅ True | ✅ True | Q48, Q60 |
| D4-5 | D4 | Cowork 安全控制（軟/硬暫停、強制審查閘門、Browser Hand-off、GCC 限制） | ✅ True | ✅ True | Q40, Q46, Q47, Q50 |
| D4-6 | D4 | Cowork 技能機制（Prebuilt vs. Custom Skills：50 上限 / 1MB / 20 附件 / 10MB / Skill Report / Mobile 限制） | ✅ True | ✅ True | Q41, Q49 |

- **未覆蓋項目數（GAP）**：`0`

---

## 5. `questions.json` v2.0 向下相容 Schema（供 Stage 4 刷題網對接）

所有題目共用基礎欄位：`id`, `type` (`single` | `multi` | `yesno` | `match`), `domain`, `domainName`, `topic`, `difficulty`, `question`, `explanation`, `ref`, `enKeywords`（英文考場關鍵字陣列）。

| `type` | 專屬欄位 | 判分規則 | 向下相容說明 |
| --- | --- | --- | --- |
| `single` | `options: string[4]`, `answer: 0..3` | 單選吻合即得分 | 與 v1.0 欄位 100% 一致（僅新增 `type` 與 `enKeywords`） |
| `multi` | `selectCount: number`, `options: string[4..5]`, `answers: number[]` | 選擇集合完全吻合 `answers` 得分 | 使用 `options` 陣列，複選索引陣列以 `answers` 區分 |
| `yesno` | `statements: [{text: string, answer: boolean}]`（3 句） | 3 句全對得分（詳解標註逐句正誤） | 獨立結構，避免與單選 `options` 混淆 |
| `match` | `choices: string[]`, `pairs: [{prompt: string, answer: number}]` | 所有配對皆正確得分 | 支援桌機拖曳／下拉選單與手機點擊配對 |

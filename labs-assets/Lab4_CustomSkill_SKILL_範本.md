---
name: club-closing-report
description: >-
  Use when the user asks to compile, summarize, or draft a student club
  event closing report (社團活動結案報告) from files in a specified OneDrive
  folder. Do NOT use for budget approval, sending emails, or posting to Teams.
---

# 社團活動結案報告自動彙整（Club Closing Report）

> **存放路徑**：`/Documents/Cowork/skills/club-closing-report/SKILL.md`  
> **用途**：AB-730 Module 4 **Lab 4B** 標準範本。Cowork 會在**會話啟動時自動探索**此資料夾中的技能。  
> **官方規格提醒**：單一使用者 ≤ **50** 個自訂技能｜`SKILL.md` ≤ **1 MB**｜輔助檔 ≤ **20** 個｜單一技能總計 ≤ **10 MB**｜**Mobile 不支援**自訂技能｜自訂技能**未經微軟驗證**，產出須人工審閱。

## When to use（觸發條件）
- 使用者說出「整理結案報告」「彙整活動成果」「做社團結案」等，**且**指定了活動資料夾。
- 資料夾內至少包含以下其中兩類：活動照片清單、簽到表（`.xlsx`）、收支明細（`.xlsx`）、問卷結果。

## When NOT to use（範圍外，請改由人處理或使用其他工具）
- 經費**核銷送審**、對外**寄送 Email**、在 Teams **公開發文** → 本技能**不執行**，只能產出草稿。
- 資料夾內容涉及個資（學號、手機）時，**不得**將個資寫入報告內文。

## Inputs（輸入）
| 名稱 | 必填 | 說明 |
| --- | --- | --- |
| `event_folder` | ✅ | OneDrive 路徑，例如 `/Documents/社團/2027春AI創業週/` |
| `report_template` | ⭕ | 學校規定格式（若無則使用下方預設結構） |
| `deadline` | ⭕ | 繳交期限，用於在報告首頁標示 |

## Steps（執行步驟）
1. **盤點來源**：列出 `event_folder` 內所有檔案名稱與類型，寫入 Output folder 的 `00_來源清單.md`。若缺少簽到表或收支明細，**停止並詢問使用者**，不要自行推測數字。
2. **彙整數據**：從簽到表計算總人次與校外比例；從收支明細計算總收入、總支出、結餘。所有數字須附**來源檔名＋工作表＋儲存格**。
3. **撰寫報告草稿**（Word）：依下列結構產出 `01_結案報告草稿.docx`：
   1. 活動概述（目的、日期、地點）
   2. 執行成果（人次、場次、亮點）
   3. 經費收支（表格）
   4. 問卷回饋與檢討
   5. 附件清單
4. **自我檢查**：比對草稿中每一個數字與步驟 2 的來源紀錄是否一致，不一致處以 `【待確認】` 標示。
5. **交付**：在 Results 中摘要 3 行重點，並提醒使用者「**請人工審閱後再送出**」。

## Output（產出）
- Output folder：`00_來源清單.md`、`01_結案報告草稿.docx`、`02_數字查核表.md`
- **不會**自動寄送、上傳或發布任何內容。

## Guardrails（安全邊界與強健性）
- 遇到讀取權限不足的檔案 → 記錄於來源清單「無法存取」欄，**不嘗試繞過權限**。
- 數據缺漏或格式錯誤（如合併儲存格、小計列）→ 標示 `【資料格式異常】` 並列出檔案位置，不自行修改原始檔。
- 任何需要寄信、排程或分享的後續動作 → 交由使用者決定，Cowork 將觸發**審查閘門（Approval Card）**。

---

## 📊 四維品質自評表（Skill Report 靜態評分，各 25 分，滿分 100）

| 維度 | 本範本對應段落 | 評分重點 | 自評 |
| --- | --- | --- | --- |
| **Trigger clarity（觸發清晰度）** | YAML `description`＋When to use | 何時該用、何時不該用是否明確 | __ / 25 |
| **Instruction specificity（指令明確度）** | Steps 1–5 | 每步可執行、有明確檔名與格式 | __ / 25 |
| **Scope boundaries（範圍邊界）** | When NOT to use＋Output | 清楚列出不做的事（寄信、發文、核銷） | __ / 25 |
| **Robustness（強健性）** | Guardrails＋步驟 1、4 | 缺資料、權限不足、格式異常時的處理 | __ / 25 |

> 💡 **評分是靜態的**：Skill Report 只閱讀文字內容評分，**不會執行**任何程式碼。

## ✍️ 學員練習：改寫成你自己的技能
挑一個主題（例：「每週讀書會會議記錄整理」「系學會活動報名統計」），複製本檔並修改：
1. `name`：只用小寫英數與 `-`，與資料夾名稱一致。
2. `description`：一句話寫清「何時用＋何時不用」。
3. 至少寫 3 個 Steps、2 條 Guardrails。
4. 標出正確存放路徑：`/Documents/Cowork/skills/<你的-skill-name>/SKILL.md`。

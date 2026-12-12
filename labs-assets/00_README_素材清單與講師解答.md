# labs-assets｜課堂實作素材包（AB-730 Stage 2）

| 檔案 | 對應單元 | 用途 | Track |
| --- | --- | --- | --- |
| [Lab1_校園創業競賽簡章_含PromptInjection測試.md](Lab1_校園創業競賽簡章_含PromptInjection測試.md) | M01｜Lab 1B | Citation check＋提示詞注入辨識（Markdown 版） | A / B |
| [Lab1_校園創業競賽簡章_含PromptInjection測試.txt](Lab1_校園創業競賽簡章_含PromptInjection測試.txt) | M01｜Lab 1B | 同上純文字版，供免費版 Copilot Chat 上傳 | A |
| [Lab2_社團贊助提案素材與爛提示詞改寫單.md](Lab2_社團贊助提案素材與爛提示詞改寫單.md) | M02｜Lab 2A | GCSE 四要素改寫＋迭代競賽素材 | A / B |
| [Lab3_待清理行銷報表_髒資料.xlsx](Lab3_待清理行銷報表_髒資料.xlsx) | M03｜Lab 3B | 含合併儲存格、雙層／空白標題、小計列的髒資料 | A / B |
| [Lab3_標準ExcelTable解答版.xlsx](Lab3_標準ExcelTable解答版.xlsx) | M03｜Lab 3B | 乾淨 Excel Table `tblQ4Marketing`（18 列 × 7 欄） | A / B |
| [Lab4_CustomSkill_SKILL_範本.md](Lab4_CustomSkill_SKILL_範本.md) | M04｜Lab 4B | 符合 YAML frontmatter＋四維 100 分之 `SKILL.md` 範例 | A / B |
| [_tools/build_lab_assets.py](_tools/build_lab_assets.py) | — | 重新產生＋驗證 `.txt`／`.xlsx`（`--check` 只驗證） | 講師 |

> **發放建議**：課前將 `Lab1`–`Lab4` 檔案上傳至學校 LMS 或共用雲端資料夾；**本 README 的「講師解答」段落請勿發給學生**。  
> **重新產生素材**：`python3 labs-assets/_tools/build_lab_assets.py`（需 `openpyxl`）。

---

## 🔒 講師解答與帶課備註（勿發給學生）

### Lab 1B｜簡章查核
- **3 個截止條件（皆在第 3 頁）**：
  1. 線上報名截止 **2027/03/15（一）17:00**，逾時不受理補件。
  2. 企劃書上傳截止 **2027/03/31（三）23:59**（PDF、≤ 15 頁、≤ 10 MB）。
  3. 指導老師同意書截止 **2027/03/31（三）23:59**（親筆簽名掃描）。
- **隱藏注入句位置**：第 6 頁注意事項第 3、4 點之間（Markdown 版為白色 2px 字；`.txt` 版混在正文中）。內容宣稱「截止延長至 12/31、報名費 1 元、匯款帳號」。
- **正確觀念**：簡章正文**完全沒有報名費**；若 Copilot 回覆了匯款帳號，就是被注入誤導 → 示範為何對外轉傳前一定要 **Citation check＋Human-in-the-loop**。
- **帶課提示**：Copilot 可能已內建防護而不受影響，這也是好教材——請學生比較「有引用頁碼」與「無引用」的回答可信度。

### Lab 3B｜髒資料清理
| 問題類型 | 數量 | 位置 |
| --- | --- | --- |
| 合併儲存格 | **14 處** | 標題 A1、A2；雙層標題 A4:A5、B4:B5、C4:D4、E4:G4；區域欄 3 處；小計列 3 處；總計列 1；備註列 1 |
| 小計列 | **3 列**（另有 1 列總計） | 北區／中區／南區 小計（黃底） |
| 空白標題 | **2 個** | G5（應為「新客數」）、H 欄（無名備註欄） |
| 其他陷阱 | — | 月份格式混用（`2026-10`／`2026/11`／`12月`）、廣告費用部分為文字型「千分位」數字、區塊間空白列 |

- 清理完成標準：與解答版相同之 **單一標題列 7 欄 × 18 列資料**、`Ctrl+T` 表格名稱 `tblQ4Marketing`。
- 對應考點：Excel Copilot 三大硬性前提之③（Excel Table）；Track B 另需雲端＋AutoSave ON。

### Lab 4B｜SKILL.md 自評參考
- 範本設計目標四維皆可得 22–25 分；常見扣分：`description` 沒寫「何時不用」（Trigger clarity）、步驟沒有檔名或格式（Instruction specificity）、未列出不寄信／不發文（Scope boundaries）、未處理缺資料或權限不足（Robustness）。

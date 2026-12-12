# Checkpoint｜2026-12-12 Stage 2：0 基礎學員入門包與實體實作素材

## 完成清單
| 交付 | 路徑 | 重點 |
| --- | --- | --- |
| 白話詞典＋雙語表 | `docs/student-guide/00_零基礎名詞白話詞典與雙語對照.md` | A–H 八區約 80 詞（身分／接地／資安／RAI／M365 工具／Copilot 功能／連接器／代理 Cowork），每詞含校園比喻＋英文原文＋考題提示；I 區 14 組英文觸發字速讀 |
| 隨堂填空手冊＋考前 1 頁紙 | `docs/student-guide/01_學員隨堂填空手冊與考前1頁紙.md` | 對齊 COURSE-DESIGN Day1/Day2 時段，62 個填空＋Lab 記錄欄＋8 項自我檢核；單頁 23 列速記卡；附錄解答 |
| Lab1 簡章 | `labs-assets/Lab1_…PromptInjection測試.md` / `.txt` | 6 頁虛構簡章，第 3 頁 3 個截止條件，第 6 頁隱藏注入句（md 白字 2px；txt 混入正文） |
| Lab2 改寫單 | `labs-assets/Lab2_社團贊助提案素材與爛提示詞改寫單.md` | 素材 A-1～A-4、第 0/1/2 輪改寫、參考滿分 GCSE 提示詞、迭代檢核表、Track B 加碼 |
| Lab3 Excel | `labs-assets/Lab3_待清理行銷報表_髒資料.xlsx`、`Lab3_標準ExcelTable解答版.xlsx` | 髒：14 合併、3 小計＋1 總計、2 空白標題、混用月份、文字型數字；解：`tblQ4Marketing` A1:G19 |
| Lab4 範本 | `labs-assets/Lab4_CustomSkill_SKILL_範本.md` | YAML frontmatter（name/description 含何時不用）＋When/When NOT/Inputs/Steps/Output/Guardrails＋四維自評表 |
| 素材清單＋講師解答 | `labs-assets/00_README_素材清單與講師解答.md` | 勿發學生 |
| 產生／驗證腳本 | `labs-assets/_tools/build_lab_assets.py` | `--check` 只驗證；需 openpyxl |
| 模組回填 | `docs/modules/M01–M04` Lab 1B / 2A / 3B / 4B | 加入素材相對連結、詞典名詞卡、逐步操作與 ✅ 檢核點 |
| 其他 | `COURSE-DESIGN.md` 第五節、`ROADMAP.md` 狀態表 | 登記新交付物；Stage 2 ✅、Stage 3 🔜 |

## DoD 驗證結果
- `build_lab_assets.py`：12/12 ✅（髒資料版含合併儲存格與小計列、無 Table；解答版無合併、有 Table、單一標題、無小計、數值欄為數字型）。
- 連結檢核：modules／student-guide／labs-assets 共 37 個相對連結與 `labs-assets/` 引用，0 斷鏈。

## 決策
- Lab1 以 `.txt` 作為免費版上傳格式（未產 PDF，避免額外依賴）；若需 PDF 可由講師以瀏覽器列印 md 產出。
- Lab3 資料以固定公式生成，可重現；講師解答集中於 labs-assets README，學生檔不含答案。

## 未完／留給後續
- Stage 3：6 處考綱缺口、60 題多題型（見 `2026-12-12-stage0-stage1-baseline.md`）。
- Stage 6 時可將 `build_lab_assets.py --check` 與連結檢核納入總驗收腳本。

#!/usr/bin/env python3
"""
Exam AB-730 題庫升級、60 題多題型模擬試卷生成與考綱覆蓋／均衡自動化驗證腳本（Stage 3）

用法：
  python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py          # 執行升級（冪等）、生成 60Q 試卷與報告並驗證
  python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py --check  # 僅驗證現有檔案，不改寫
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
BANK_DIR = ROOT / "docs" / "exam-bank"
MODULES_DIR = ROOT / "docs" / "modules"
QUESTIONS_JSON = BANK_DIR / "questions.json"
WEB_QUESTIONS_JS = ROOT / "web-quiz-app" / "questions-data.js"
MOCK_60Q_MD = BANK_DIR / "AB730_60Q_Mock_Exam.md"
REPORT_MD = BANK_DIR / "COVERAGE_AND_BALANCE_REPORT.md"

VALID_TYPES = ("single", "multi", "yesno", "match")
VALID_DIFFICULTIES = ("easy", "medium", "hard")
DIFFICULTY_ZH = {"easy": "基礎", "medium": "標準", "hard": "進階"}
TYPE_ZH = {
    "single": "單選題",
    "multi": "複選題",
    "yesno": "是非題組（Yes/No）",
    "match": "情境配對題",
}
DOMAIN_TITLES = {
    1: "Domain 1：生成式 AI 基礎與資料保護",
    2: "Domain 2：提示詞工程與對話管理",
    3: "Domain 3：商務內容分析與會議協作",
    4: "Domain 4：預建代理與 Copilot Cowork",
}
# 官方考綱配重區間（2026/10/20 修訂版）
DOMAIN_WEIGHT_BOUNDS = {
    1: (25.0, 30.0),
    2: (20.0, 25.0),
    3: (20.0, 25.0),
    4: (20.0, 25.0),
}

# 英文關鍵字萃取詞表（供 Q01–Q50 自動補齊精準雙語關鍵字，利於 Stage 4 雙語提示開關）
EN_TERM_GLOSSARY = [
    "Microsoft 365 Copilot license",
    "Microsoft Copilot",
    "Copilot Chat",
    "Copilot in M365 Apps",
    "Copilot Cowork",
    "Copilot Notebooks",
    "Copilot Pages",
    "Copilot Connectors",
    "Copilot Credits",
    "Work IQ",
    "Web Grounding",
    "In-App Context",
    "Two-step Grounding",
    "EU Data Boundary",
    "Enterprise Data Protection",
    "EDP",
    "Entra ID",
    "Microsoft Graph",
    "Microsoft Purview",
    "Sensitivity labels",
    "DLP",
    "ACL",
    "Fairness",
    "Inclusiveness",
    "Transparency",
    "Accountability",
    "Prompt Injection",
    "Human-in-the-loop",
    "Citation checks",
    "Anthropic Claude",
    "ContextIQ",
    "Prompt Lab",
    "Save prompt",
    "Scheduled Prompts",
    "Share a prompt",
    "Model Selection",
    "Think deeper",
    "Quick response",
    "Few-shot",
    "Memory",
    "Custom Instructions",
    "Temporary Chat",
    "SharePoint Embedded",
    "OneNote",
    "Guest",
    "Synced Connector",
    "Federated Connector",
    "Graph Connector Agent",
    "MCP API",
    "OAuth 2.0",
    "Self-serve",
    "Excel Table",
    "AutoSave",
    "Checked-out",
    "Brand Kit",
    "OAL",
    "Coaching by Copilot",
    "New Outlook",
    "Schedule with Copilot",
    "Prepare for a meeting",
    "Facilitator",
    "Real-time catchup",
    "Intelligent Recap",
    "Loop",
    "Designer",
    "Image Generation",
    "Prebuilt Agents",
    "Custom Agent",
    "Analyst",
    "Researcher",
    "Writing Coach",
    "Prompt Coach",
    "Idea Coach",
    "Filter chats by agents",
    "Approval Card",
    "Approval Gate",
    "Pause - soft",
    "Pause - hard",
    "Browser Hand-off",
    "CAPTCHA",
    "MFA",
    "Unified audit log",
    "Custom Skills",
    "SKILL.md",
    "Skill Report",
    "Automations",
    "GCC",
    "Progress bar",
    "Step-by-step log",
    "Input folder",
    "Output folder",
]

# 新增 10 題微軟真實互動題型（Q51–Q60），100% 補齊 6 處考綱漏網細項並涵蓋 multi / yesno / match
NEW_QUESTIONS: list[dict[str, Any]] = [
    {
        "id": "Q51",
        "type": "yesno",
        "domain": 1,
        "domainName": DOMAIN_TITLES[1],
        "topic": "In-App Context（當前應用程式上下文）與三大上下文邊界",
        "difficulty": "medium",
        "question": "某跨國企業的歐洲分公司財務專員持有 Microsoft 365 E3 訂閱並以 Entra ID 登入使用免費版 Microsoft Copilot Chat（尚未獲派付費 Microsoft 365 Copilot license），且組織已啟用 Web Grounding。同時，專員也正在檢視同事於 Word 側邊欄中開啟《2026 Q3 預算提案.docx》的情境。請針對下列 3 項關於上下文（Context）與資料邊界的敘述，判斷「是（Yes）」或「否（No）」。",
        "statements": [
            {
                "text": "在特定 Microsoft 365 App（如 Word）開啟側邊欄 Copilot 時，系統會以 In-App Context 自動鎖定「當前開啟的檔案、信件串或會議視窗」作為首要上下文。",
                "answer": True,
            },
            {
                "text": "該財務專員啟用 Web Grounding 透過 Bing 查詢公開匯率資料時，送往 Bing 搜尋的網頁查詢完全受歐盟資料邊界（EU Data Boundary）涵蓋。",
                "answer": False,
            },
            {
                "text": "由於該財務專員尚未持有付費 Microsoft 365 Copilot license，因此無法透過 Work IQ 自動搜尋跨組織的 Outlook 郵件與 Teams 會議紀錄，僅能處理網頁資料與當下手動上傳或開啟的單一檔案。",
                "answer": True,
            },
        ],
        "explanation": "1. 是（Yes）：三大上下文來源包含 Work IQ、Web Data / Bing 與 In-App Context；在 App 內開啟側邊欄 Copilot 會優先鎖定當前開啟的檔案、信件串或會議視窗。\n2. 否（No）：送往 Bing 的網頁查詢不適用歐盟資料邊界（EU Data Boundary），但仍受 Microsoft Product Terms 保護且不會用於訓練基礎大語言模型。\n3. 是（Yes）：Entra ID 免費版 Copilot Chat Basic 享有 EDP，但缺乏完整跨組織自動 Work IQ / Graph 檢索能力，僅能分析網頁與當下主動上傳／開啟的檔案。",
        "ref": "02 > 1.1 一、三大上下文來源｜06 > 1.2 一、授權邊界",
        "enKeywords": [
            "In-App Context",
            "Work IQ",
            "Web Grounding",
            "EU Data Boundary",
            "Microsoft 365 Copilot license",
        ],
    },
    {
        "id": "Q52",
        "type": "match",
        "domain": 1,
        "domainName": DOMAIN_TITLES[1],
        "topic": "四大 Copilot 體驗決策矩陣（Chat / Apps / Cowork / Agents）",
        "difficulty": "easy",
        "question": "請依據「Think with Chat → Create in Apps → Delegate to Cowork → Scale with Agents」決策框架，將下列 4 項商務需求配對至最適合的 Microsoft Copilot 體驗模式（每項體驗模式僅使用一次）。",
        "choices": [
            "Microsoft 365 Copilot Chat",
            "Copilot in M365 Apps（Word / Excel / PPT / Outlook / Teams）",
            "Microsoft Copilot Cowork",
            "Agents（預建代理／自訂代理）",
        ],
        "pairs": [
            {
                "prompt": "需求 A：每週五需跨多個應用程式自動彙整本週客訴郵件與報表、產出週報存入 OneDrive，並在人工核准後寄信通知主管與於 Teams 發文。",
                "answer": 2,
            },
            {
                "prompt": "需求 B：剛收到 3 份供應商報價單與 20 封往來郵件，想在 1 分鐘內快速交叉提問、腦力激盪並比較付款條件風險。",
                "answer": 0,
            },
            {
                "prompt": "需求 C：人資團隊需要建立一個只能依據指定 SharePoint 資料夾中 15 份官方規章作答的標準化問答助手，發布給全公司 800 名員工重複使用。",
                "answer": 3,
            },
            {
                "prompt": "需求 D：已在 PowerPoint 開啟提案簡報，想直接依據一份雲端 Word 企劃書在第 4 頁後方新增三張投影片並微調段落文字。",
                "answer": 1,
            },
        ],
        "explanation": "需求 A 屬於跨 App 多步驟委派執行且含審查閘門 → Microsoft Copilot Cowork；需求 B 屬於秒級對話思考、快速跨來源比較問答 → Microsoft 365 Copilot Chat；需求 C 屬於限定知識範圍（≤20 來源）並規模化分發之重複流程 → Agents（自訂代理）；需求 D 屬於在單一既有 App 畫布中直接創作與編輯 → Copilot in M365 Apps。",
        "ref": "02 > 1.1 二、四大體驗決策矩陣｜07 > 1. 四大體驗決策樹",
        "enKeywords": [
            "Copilot Chat",
            "Copilot in M365 Apps",
            "Copilot Cowork",
            "Agents",
            "Agentic Execution",
        ],
    },
    {
        "id": "Q53",
        "type": "multi",
        "domain": 2,
        "domainName": DOMAIN_TITLES[2],
        "topic": "Prompt Lab 探索、儲存提示詞（Save prompt）與分享機制",
        "difficulty": "medium",
        "selectCount": 2,
        "question": "行銷團隊希望將高效率的商業提示詞納入標準化作業，並在 Microsoft Copilot 中活用 Prompt Lab 與 Save prompt（儲存提示詞）功能。下列關於 Prompt Lab 探索、儲存與分享提示詞的敘述，哪 2 項正確？（請選擇 2 項）",
        "options": [
            "一旦將提示詞點擊 Save prompt 儲存，全公司同部門同事皆會自動看到該提示詞，並可直接存取該提示詞原先參照的個人 OneDrive 機密檔案。",
            "可在 Prompt Lab 中瀏覽依職務（如行銷、人資、財務、業務）與任務類型分類的微軟官方精選提示詞（Microsoft-curated prompts）及組織共享提示詞。",
            "從「Your saved prompts」代入已儲存提示詞後，系統會鎖定提示詞內容與 `/` 來源標籤，無法在送出前修改參數。",
            "在對話中執行自訂提示詞後，將滑鼠懸停於該提示詞上方點擊書籤圖示（Save prompt），即可自訂標題並歸檔至僅個人可見的「Your saved prompts」分頁。",
            "分享提示詞（Share a prompt）會將分享者的完整歷史對話內容與原始檔案權限一併複製轉讓給接收者。",
        ],
        "answers": [1, 3],
        "explanation": "Prompt Lab（原 Copilot Prompt Gallery 升級整合）提供「Explore → Save → Edit & Reuse → Share」完整生命週期：使用者可依職務瀏覽微軟官方精選與組織共享提示詞（B 正確）；在對話中懸停於提示詞上方點擊書籤圖示（Save prompt）可自訂標題存入僅個人可見的「Your saved prompts」（D 正確）。代入後可自由修改上下文與替換 `/` 來源標籤（排除 C）；儲存僅個人可見，且分享提示詞僅複製指令範本文字，絕不外洩或轉讓分享者的檔案權限（排除 A、E）。",
        "ref": "06 > 1.4 一、Prompt Lab 完整操作路徑｜03 > 2.1 三、管理提示詞",
        "enKeywords": [
            "Prompt Lab",
            "Save prompt",
            "Your saved prompts",
            "Microsoft-curated prompts",
            "Share a prompt",
        ],
    },
    {
        "id": "Q54",
        "type": "yesno",
        "domain": 2,
        "domainName": DOMAIN_TITLES[2],
        "topic": "對話歷史管理（Find / Rename / Delete chat）與合規保留",
        "difficulty": "medium",
        "question": "資深法務顧問近三個月在 Microsoft Copilot Chat 累積了超過 80 筆專案對話，包含需要長期追蹤的季度合規評估與一筆討論保密併購條款的敏感對話。請判斷下列 3 項關於對話歷史管理與隱私治理的敘述，為「是（Yes）」或「否（No）」。",
        "statements": [
            {
                "text": "若顧問在左側邊欄點選 Delete 刪除敏感對話，系統會立即從企業合規稽核系統永久清除該紀錄，IT 管理員即使在法定資料保留期間內也無法調閱。",
                "answer": False,
            },
            {
                "text": "在 Copilot Chat 左側邊欄中，顧問可以搜尋先前的對話（Find a previous chat）、為重要專案對話重新命名（Rename）以利日後檢索，或刪除不再需要的對話（Delete）。",
                "answer": True,
            },
            {
                "text": "若顧問使用右上角的暫時對話（Temporary Chat）草擬一次性敏感條款，內容不會寫入 Copilot Memory，但 IT 管理員在法定資料保留期間（Retention period）內仍可依合規規範存取。",
                "answer": True,
            },
        ],
        "explanation": "1. 否（No）：使用者端刪除對話僅移除個人對話清單檢視，不會繞過或抹除企業依 Microsoft Purview 所設定的法定資料保留（Retention）與合規稽核紀錄。\n2. 是（Yes）：Copilot Chat 左側邊欄原生支援 Find a previous chat（搜尋）、Rename（重新命名）與 Delete（刪除）三項對話治理功能。\n3. 是（Yes）：Temporary Chat 隔離個人化寫入（不進 Copilot Memory 也不供後續個人化推斷），但仍受企業合規留存機制管轄。",
        "ref": "03 > 2.2 一、對話歷史管理｜03 > 2.1 四、個人化記憶與暫時對話",
        "enKeywords": [
            "Find a previous chat",
            "Rename",
            "Delete",
            "Temporary Chat",
            "Retention period",
        ],
    },
    {
        "id": "Q55",
        "type": "multi",
        "domain": 2,
        "domainName": DOMAIN_TITLES[2],
        "topic": "Copilot Notebooks 核心架構、權限隔離與分享陷阱",
        "difficulty": "hard",
        "selectCount": 3,
        "question": "專案總監建立了一個 Copilot Notebook 來集中管理新產品上市的 6 份核心文件與 1 個 OneNote 會議紀錄頁面，並計畫與部門同事及外部行銷顧問協作。下列關於 Copilot Notebooks 的敘述，哪 3 項正確？（請選擇 3 項）",
        "options": [
            "Copilot Notebook 儲存於使用者擁有的 SharePoint Embedded 容器（於系統管理中心對應名稱為 Loop），並透過範圍限定接地（Scoped Grounding）僅依據筆記本內的參考資料與頁面回答。",
            "只要將 Copilot Notebook 分享給外部行銷顧問（Guest），對方即可透過跨租戶訪客權限同步參與筆記本內的 Copilot 對話。",
            "將 Copilot Notebook 分享給同組織同事後，每位協作者在筆記本中的 Copilot 對話歷史仍是個人私密隔離的，彼此看不到對方的提問紀錄。",
            "分享 Copilot Notebook 時，系統會自動解除原本檔案的敏感度標籤與 SharePoint 權限限制，確保所有協作者都能立即讀取。",
            "若筆記本中包含 OneNote 的某個節（Section）或頁面（Page），必須分享整個 OneNote 筆記本，接收者才能順利存取該內容。",
        ],
        "answers": [0, 2, 4],
        "explanation": "Copilot Notebooks 必背四鐵律：儲存於 SharePoint Embedded 容器（管理中心顯示為 Loop）並採 Scoped Grounding（A 正確）；成員間的 Copilot 對話紀錄彼此私密隔離（C 正確）；引用 OneNote 內容時須分享整個 OneNote 筆記本（E 正確）。注意：Copilot Notebook 嚴格僅限組織內部成員分享，不支援外部 Guest（單一 Copilot Page 才支援 Loop 外部訪客，排除 B）；分享筆記本絕不會繞過原始檔案的 SharePoint 權限或敏感度標籤控管（排除 D）。",
        "ref": "03 > 2.2 二、Copilot Notebooks 核心機制與權限規則｜07 > 2. 對照一",
        "enKeywords": [
            "Copilot Notebooks",
            "SharePoint Embedded",
            "Scoped Grounding",
            "Guest",
            "OneNote",
        ],
    },
    {
        "id": "Q56",
        "type": "multi",
        "domain": 3,
        "domainName": DOMAIN_TITLES[3],
        "topic": "圖片、視覺元素與圖表生成（Designer / Image Generation）與驗證",
        "difficulty": "medium",
        "selectCount": 2,
        "question": "品牌行銷團隊正在製作年度商務提案簡報與市場分析報告，希望善用 Microsoft Copilot 生成商務插圖、概念視覺與數據圖表。下列關於視覺元素與圖表生成的實務作法，哪 2 項正確？（請選擇 2 項）",
        "options": [
            "可在 Copilot Chat、PowerPoint 或 Word 中透過自然語言指令生成商務插圖、簡報視覺或概念圖，並可進一步指定視覺風格、比例或微調畫面元素。",
            "在 PowerPoint 套用公司 Brand Kit（品牌套件）後，系統會自動強制覆寫該簡報檔案中所有歷史既有投影片的字型與版面配置。",
            "只要將業績數據放在本機桌面的 Excel 檔案（含合併儲存格與小計列），Excel Copilot 即可直接產出趨勢分析圖表。",
            "AI 生成商務圖表與視覺素材後，發布前仍須執行雙重驗證：核對數據與引用來源是否真實準確，並確認內容對齊預設的商業目標、品牌規範與受眾需求。",
            "由於 Copilot 圖片生成已內建企業資料保護（EDP），產出的商務視覺可直接作為正式對外法律宣傳文件使用，無須人工審閱。",
        ],
        "answers": [0, 3],
        "explanation": "圖片與視覺元素生成（Designer / Image Generation）支援在 Copilot Chat、PowerPoint 或 Word 透過自然語言生成商務插圖與概念圖，並可指定風格、比例或微調（A 正確）；任何 AI 生成之商業分析、圖表或視覺素材皆須經「解讀與驗證（Interpret and validate）」：核對數據／引用準確性並對齊商業目標與受眾（D 正確）。Brand Kit 預設僅套用於新生成的投影片（排除 B）；Excel Copilot 須符合雲端儲存、AutoSave ON 與乾淨 Excel Table 三大前提（排除 C）；EDP 保護資料不被訓練，但不取代人工覆核（排除 E）。",
        "ref": "04 > 3.1 二、跨 App 生成、視覺化與分析內容｜06 > 1.3 三、PowerPoint",
        "enKeywords": [
            "Designer",
            "Image Generation",
            "Brand Kit",
            "OAL",
            "Interpret and validate",
        ],
    },
    {
        "id": "Q57",
        "type": "yesno",
        "domain": 3,
        "domainName": DOMAIN_TITLES[3],
        "topic": "會前準備（Prepare for a meeting）與 Teams 會議全生命週期",
        "difficulty": "medium",
        "question": "產品總監將於 30 分鐘後與大客戶及研發團隊進行一場「排程季度檢討會議」（已於會議選項啟用轉錄與 Facilitator 代理），希望能透過 Microsoft Copilot 完整支援會前準備、會中引導與會後協作。請判斷下列 3 項敘述為「是（Yes）」或「否（No）」。",
        "statements": [
            {
                "text": "會議開始前，總監可利用 Copilot Chat、Outlook 或 Teams 執行會前準備（Prepare for a meeting），自動彙整與會者背景、相關往來信件、過往會議紀錄與共用文件，生成會前簡報與建議提問清單。",
                "answer": True,
            },
            {
                "text": "若研發主管遲到 15 分鐘才加入這場會議，想在不被客戶察覺的情況下私密了解目前決議，應在會議聊天室輸入「@Facilitator, 告訴我剛剛錯過了什麼？」。",
                "answer": False,
            },
            {
                "text": "Facilitator 代理可同時支援排程會議與即時會議（Instant meetings）；依 2026/07/31 更新，透過 @Facilitator 生成的正式商務文件（如 BRD）仍預設儲存為獨立的 Microsoft Loop 檔案。",
                "answer": False,
            },
        ],
        "explanation": "1. 是（Yes）：會前準備（Prepare for a meeting）正是運用 Work IQ 彙整與會者、郵件、過往會議與共用文件，自動生成會前摘要與建議提問清單。\n2. 否（No）：Facilitator 在會議聊天室與 Loop 中的互動對全體與會者公開可見；遲到想低調私密補進度必須使用個人 Teams 會議側邊欄 Copilot（Real-time catchup）。\n3. 否（No）：Facilitator 僅支援排程會議（不支援即時會議 Instant meetings），且 2026/07/31 更新後，@Facilitator 生成的正式文件（如 BRD）改上傳至 OneDrive，僅即時會議筆記維持存於 Loop。",
        "ref": "04 > 3.2 一、會議全生命週期協作｜07 > 2. 對照三",
        "enKeywords": [
            "Prepare for a meeting",
            "Facilitator",
            "Real-time catchup",
            "Instant meetings",
            "OneDrive",
        ],
    },
    {
        "id": "Q58",
        "type": "match",
        "domain": 3,
        "domainName": DOMAIN_TITLES[3],
        "topic": "Copilot Connectors 選型與跨 App 協作工具配對",
        "difficulty": "medium",
        "question": "企業正整合內外部知識來源與跨部門協作工具，請將下列 4 個商務情境配對至最適合的 Microsoft 365 Copilot 功能或連接器架構（每個選項僅使用一次）。",
        "choices": [
            "Synced Connector（同步連接器＋Microsoft Graph Connector Agent）",
            "Federated Connector（聯邦連接器：MCP API + OAuth 2.0）",
            "Copilot Pages（基於 Microsoft Loop 元件之持久動態畫布）",
            "Outlook Coaching by Copilot（需 New Outlook / Web / 新版 Mac）",
        ],
        "pairs": [
            {
                "prompt": "情境 A：業務主管需在 Copilot 查詢 Salesforce CRM 最新即時商機與 IT 即時工單狀態，且資安政策嚴禁將資料複製落地索引至 Microsoft Graph。",
                "answer": 1,
            },
            {
                "prompt": "情境 B：客服經理在寄出一封婉拒客戶不合理索賠的關鍵電子郵件前，想請 AI 檢視草稿的語氣、清晰度與讀者感受並提供修改建議。",
                "answer": 3,
            },
            {
                "prompt": "情境 C：製造業 IT 團隊需將地端機房檔案伺服器中保存 10 年的技術 SOP 納入 Microsoft Graph 語意索引，提供全公司跨文件語意搜尋。",
                "answer": 0,
            },
            {
                "prompt": "情境 D：公關團隊在 Copilot Chat 產出新聞稿初稿後，希望轉成獨立持久畫布讓內部同仁與外部合作訪客即時同步共編並隨時 Ask Copilot。",
                "answer": 2,
            },
        ],
        "explanation": "情境 A 要求即時查詢且不落地索引 → Federated Connector（MCP API + OAuth 2.0）；情境 B 屬於寄信前針對語氣／清晰度／讀者感受健檢 → Outlook Coaching by Copilot；情境 C 屬於地端靜態知識庫導入 Graph 語意索引 → Synced Connector 並搭配 Microsoft Graph Connector Agent；情境 D 屬於從 Chat 轉為持久多人共編畫布並支援 Loop 外部訪客協作 → Copilot Pages。",
        "ref": "04 > 3.1 一、Copilot Connectors｜04 > 3.2 二、Copilot Pages｜06 > 1.3 四、Outlook",
        "enKeywords": [
            "Synced Connector",
            "Federated Connector",
            "Graph Connector Agent",
            "Copilot Pages",
            "Coaching by Copilot",
        ],
    },
    {
        "id": "Q59",
        "type": "match",
        "domain": 4,
        "domainName": DOMAIN_TITLES[4],
        "topic": "五大預建代理（Prebuilt Agents）商務場景精準配對",
        "difficulty": "easy",
        "question": "Microsoft Copilot 內建五個核心預建代理（Prebuilt Agents），各自有明確專長與定位。請將下列 5 個商務工作情境配對至最適合的預建代理（每個代理僅使用一次）。",
        "choices": [
            "Analyst（分析師）",
            "Researcher（研究員）",
            "Writing Coach（寫作教練）",
            "Prompt Coach（提示詞教練）",
            "Idea Coach（創意教練）",
        ],
        "pairs": [
            {
                "prompt": "情境 1：新進專員只寫出 12 字的簡短需求，想把它改寫成結構完整的高品質提示詞範本供團隊複用（只需要優化提示詞，不直接執行任務）。",
                "answer": 3,
            },
            {
                "prompt": "情境 2：財務分析師手上有 4 份結構乾淨的各區域月度銷售試算表，需要自動撰寫並執行 Python 程式碼進行多步驟回歸分析與趨勢繪圖。",
                "answer": 0,
            },
            {
                "prompt": "情境 3：新創團隊即將向創投提案，希望 AI 扮演「魔鬼代言人（Devil's advocate）」挑出商業計畫盲點並執行 SWOT 壓力測試。",
                "answer": 4,
            },
            {
                "prompt": "情境 4：策略幕僚需結合公司內部 Work IQ 簡報、郵件與外部公開產業資訊，進行多步驟深度調研並產出附完整引用來源的市場評估報告。",
                "answer": 1,
            },
            {
                "prompt": "情境 5：營運長已寫好一封發給全公司的組織異動公告草稿，想優化文章段落結構、文字流暢度與整體溝通語氣。",
                "answer": 2,
            },
        ],
        "explanation": "五大預建代理核心分工：Prompt Coach 只優化改寫提示詞而不直接執行任務（情境 1）；Analyst 專精乾淨表格數據之 Python 多步驟統計分析與繪圖（情境 2）；Idea Coach 專精腦力激盪、SWOT 與魔鬼代言人壓力測試（情境 3）；Researcher 結合 Work IQ 與外部網頁產出深度研究報告與引用（情境 4）；Writing Coach 專注潤飾既有草稿的語氣與結構（情境 5）。",
        "ref": "05 > 4.1 一、五大核心預建代理比較｜07 > 2. 對照四",
        "enKeywords": [
            "Analyst",
            "Researcher",
            "Writing Coach",
            "Prompt Coach",
            "Idea Coach",
        ],
    },
    {
        "id": "Q60",
        "type": "yesno",
        "domain": 4,
        "domainName": DOMAIN_TITLES[4],
        "topic": "Cowork 執行進度審查（Progress bar / Step-by-step log / Input & Output folder）與核准閘門",
        "difficulty": "medium",
        "question": "營運分析師已委派 Microsoft Copilot Cowork 執行一項「彙整本季專案文件、產出高階主管簡報並寄發會議通知」的多步驟任務，目前正在審查任務的進度（Progress）與結果（Results）介面。請判斷下列 3 項敘述為「是（Yes）」或「否（No）」。",
        "statements": [
            {
                "text": "當 Cowork 完成任務並將檔案生成於 Output folder 後，該產出結果即為唯讀鎖定狀態，使用者僅能下載檔案，無法在 Cowork 中要求進行後續修改。",
                "answer": False,
            },
            {
                "text": "在 Progress（進度）畫面中，使用者可即時檢視完成百分比進度條（Progress bar）、逐步執行日誌（Step-by-step log，如 Searching OneDrive、Composing email），並可分別於 Input folder 查看背景參考檔、於 Output folder 檢視產出檔案。",
                "answer": True,
            },
            {
                "text": "發送 Email、建立 Outlook 郵件規則或編輯 OneNote 頁面屬於常見商務動作，Cowork 預設會直接靜默執行完成，僅在跨租戶刪除檔案時才會跳出核准卡片（Approval Card）。",
                "answer": False,
            },
        ],
        "explanation": "1. 否（No）：任務完成後，使用者可於 Output folder 檢視、下載產出檔案，也可以直接向 Cowork 要求修改產出內容。\n2. 是（Yes）：Cowork 的 Progress 階段會即時顯示完成百分比進度條（Progress bar）、逐步執行日誌（Step-by-step log）、Input folder（背景檔案）與 Output folder（產出檔案），確保執行過程透明可追蹤。\n3. 否（No）：發送 Email、排程會議、Teams 發文、建立 Outlook 郵件規則與編輯 OneNote 頁面皆屬於重要／不可逆動作，Cowork 執行前必定暫停並顯示含完整預覽與風險等級標示（中／高風險）的 Approval Card 等待人工核准。",
        "ref": "05 > 4.2 二、任務生命週期審查：計畫→進度→結果｜07 > 2. 對照六",
        "enKeywords": [
            "Progress bar",
            "Step-by-step log",
            "Input folder",
            "Output folder",
            "Approval Card",
        ],
    },
]

# 官方考綱 26 條細項覆蓋矩陣（對齊 docs/knowledge-base/01_AB730_官方考綱與知識地圖_2026Q4.md）
# 每條包含：(編號, Domain, 官方考點描述, 講義必備關鍵字任一匹配 regex, 題庫必備關鍵字任一匹配 regex, 是否為原6處缺口)
SYLLABUS_CHECKLIST: list[tuple[str, int, str, str, str, bool]] = [
    # Domain 1
    ("D1-1", 1, "Work IQ 上下文與雙重接地（Two-step Grounding）", r"Work IQ.*雙重接地|雙重接地", r"Two-step Grounding|雙重接地|Work IQ", False),
    ("D1-2", 1, "網頁資料（Web Data / Bing）與 EU Data Boundary", r"EU Data Boundary|歐盟資料邊界", r"EU Data Boundary|歐盟資料邊界|Web Grounding", False),
    ("D1-3", 1, "當前應用程式環境（In-App Context）", r"In-App Context", r"In-App Context", True),
    ("D1-4", 1, "四大體驗決策（Chat / Apps / Cowork / Agents）", r"四大體驗決策", r"四大.*體驗決策|Think with Chat", False),
    ("D1-5", 1, "五大 M365 App 能力邊界與授權邊界（免費 vs. 付費）", r"五大.*App.*能力邊界|授權邊界", r"能力邊界|授權邊界", False),
    ("D1-6", 1, "負責任 AI 六大原則（含 Fairness vs. Inclusiveness）", r"Fairness.*Inclusiveness", r"Fairness|Inclusiveness|Transparency", False),
    ("D1-7", 1, "三大常見風險（幻覺、提示詞注入、過度依賴）與驗證（Citation / Human review）", r"提示詞注入|Human-in-the-loop", r"提示詞注入|Prompt Injection|Human-in-the-loop|Citation", False),
    ("D1-8", 1, "EDP、Graph 權限繼承、Purview 敏感度標籤與 11/16 更名規則", r"EDP.*敏感度標籤|敏感度標籤繼承", r"敏感度標籤|EDP|更名過渡", False),
    # Domain 2
    ("D2-1", 2, "提示詞四要素（GCSE）與模型選擇（Auto / Quick / Think deeper / Claude）", r"GCSE.*模型選擇|模型選擇", r"GCSE|模型選擇|Model Selection", False),
    ("D2-2", 2, "`/`（ContextIQ）精準資源參照與雲端限制", r"ContextIQ", r"ContextIQ", False),
    ("D2-3", 2, "Prompt Lab 探索與儲存提示詞（Save prompt / Your saved prompts）", r"Save prompt|Your saved prompts", r"Save prompt|Your saved prompts", True),
    ("D2-4", 2, "排程提示詞（Scheduled Prompts）與平台限制（不含 Mobile）", r"Scheduled Prompts|排程提示詞", r"Scheduled Prompts|排程提示詞", False),
    ("D2-5", 2, "分享提示詞（Share a prompt）之權限邊界", r"分享提示詞|Share", r"Share a prompt|分享提示詞", False),
    ("D2-6", 2, "高階提示詞迭代優化（Few-shot / 任務拆解 / 格式約束）", r"Few-shot|任務拆解", r"Few-shot|任務拆解", False),
    ("D2-7", 2, "Memory、Custom Instructions（不適用 Agents / 30 天恢復）與 Temporary Chat", r"Temporary Chat.*30 天|Memory.*Custom Instructions", r"Temporary Chat|Custom Instructions|30 天", False),
    ("D2-8", 2, "對話歷史管理（Find / Rename / Delete chat）", r"Find.*Rename.*Delete", r"Find a previous chat|Rename.*Delete", True),
    ("D2-9", 2, "Copilot Notebooks（SharePoint Embedded / 對話私密 / 無外部訪客 / OneNote 規則）", r"Copilot Notebooks.*SharePoint Embedded|不支援外部 Guest", r"Copilot Notebooks|SharePoint Embedded|OneNote", False),
    # Domain 3
    ("D3-1", 3, "Copilot Connectors（Synced vs. Federated / 地端 Agent / Self-serve）", r"Synced.*Federated", r"Synced.*Federated|Graph Connector Agent|Self-serve", False),
    ("D3-2", 3, "圖片、視覺元素與圖表生成（Designer / Image Generation）", r"Designer / Image Generation|圖片、視覺元素與圖表生成", r"Designer / Image Generation|商務插圖", True),
    ("D3-3", 3, "跨 M365 App 內容生成與分析（Excel 三大前提 / Word / PPT Brand Kit & OAL / Outlook Coaching）", r"Excel 三大硬性前提|Brand Kits|Coaching by Copilot", r"Excel Copilot 三大硬性前提|Brand Kits|Coaching by Copilot", False),
    ("D3-4", 3, "透過 Work IQ 推導洞察與商業目標雙重驗證（Interpret & Validate）", r"雙重驗證", r"商業目標雙重驗證|Interpret and validate", False),
    ("D3-5", 3, "會前準備（Prepare for a meeting）", r"Prepare for a meeting|會前準備", r"Prepare for a meeting|會前準備", True),
    ("D3-6", 3, "Facilitator（排程會議／公開／Loop＋OneDrive 2026-07-31）、Real-time catchup 與 Intelligent Recap", r"Facilitator.*Intelligent Recap|Real-time catchup", r"Facilitator|Real-time catchup|Intelligent Recap", False),
    ("D3-7", 3, "Copilot Pages（Loop 持久畫布／多人共編／外部訪客協作）", r"Copilot Pages", r"Copilot Pages", False),
    # Domain 4
    ("D4-1", 4, "五大預建代理選型（Analyst / Researcher / Writing / Prompt / Idea Coach）與篩選對話", r"五大.*預建代理|Filter chats by agents", r"Prompt Coach|Analyst.*Researcher|Idea Coach|Filter chats by agents", False),
    ("D4-2", 4, "預建代理 vs. 自訂代理（Custom Agent，最多 20 知識來源）決策", r"預建代理 vs\. 自訂代理|最多掛載 20 個", r"預建代理 vs\. 自訂代理|Custom Agent", False),
    ("D4-3", 4, "Cowork 跨 App 多步驟執行、`/` 引用先前對話、Copilot Credits 與管理員啟用", r"Copilot Credits", r"Copilot Credits|Context Picker", False),
    ("D4-4", 4, "Cowork 審查介面（Plan / Progress bar / Step-by-step log / Input & Output folder / Automations）", r"Input & Output folder|進度條/日誌", r"Progress bar|Step-by-step log|Input folder|Output folder", True),
    ("D4-5", 4, "Cowork 安全控制（軟/硬暫停、強制審查閘門、Browser Hand-off、GCC 限制）", r"軟暫停.*硬暫停|Browser Hand-off|GCC", r"軟暫停|強制審查閘門|Browser Hand-off|GCC", False),
    ("D4-6", 4, "Cowork 技能機制（Prebuilt vs. Custom Skills：50 上限 / 1MB / 20 附件 / 10MB / Skill Report / Mobile 限制）", r"/Documents/Cowork/skills/.*50 個|Skill Report", r"Custom Skills|Skill Report|SKILL\.md", False),
]


def extract_en_keywords(q: dict[str, Any]) -> list[str]:
    """為既有題目依詞表自動萃取 3–5 個精準英文關鍵字。"""
    blob = " ".join(
        [
            str(q.get("topic", "")),
            str(q.get("question", "")),
            " ".join(q.get("options", [])) if isinstance(q.get("options"), list) else "",
            str(q.get("explanation", "")),
        ]
    )
    found: list[str] = []
    lower_blob = blob.lower()
    for term in EN_TERM_GLOSSARY:
        if term.lower() in lower_blob and term not in found:
            found.append(term)
        if len(found) >= 5:
            break
    if not found:
        # 後備：抓題幹與主題中的英文專詞
        matches = re.findall(r"[A-Za-z][A-Za-z0-9\-\./ ]{2,28}", blob)
        for m in matches:
            cleaned = m.strip(" .-/")
            if cleaned and cleaned not in found:
                found.append(cleaned)
            if len(found) >= 4:
                break
    return found


def upgrade_questions(existing: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """冪等升級：保留 Q01–Q50 單選題（補齊 type 與 enKeywords），合併 Q51–Q60 互動題型。"""
    base = [q for q in existing if q.get("id") not in {nq["id"] for nq in NEW_QUESTIONS}]
    upgraded: list[dict[str, Any]] = []
    for q in base:
        item = dict(q)
        item["type"] = item.get("type") or "single"
        if not item.get("enKeywords"):
            item["enKeywords"] = extract_en_keywords(item)
        # 重新整理鍵順序以維持 JSON 整潔可讀
        ordered: dict[str, Any] = {
            "id": item["id"],
            "type": item["type"],
            "domain": item["domain"],
            "domainName": item["domainName"],
            "topic": item["topic"],
            "difficulty": item["difficulty"],
            "question": item["question"],
            "options": item["options"],
            "answer": item["answer"],
            "explanation": item["explanation"],
            "ref": item["ref"],
            "enKeywords": item["enKeywords"],
        }
        upgraded.append(ordered)

    for nq in NEW_QUESTIONS:
        upgraded.append(dict(nq))

    return upgraded


def validate_schema(questions: list[dict[str, Any]]) -> list[str]:
    """嚴格驗證 60 題 JSON Schema 與資料完整性。"""
    errors: list[str] = []
    if len(questions) != 60:
        errors.append(f"預期 60 題，實際為 {len(questions)} 題")

    seen_ids: set[str] = set()
    for idx, q in enumerate(questions, start=1):
        expected_id = f"Q{idx:02d}"
        qid = q.get("id")
        if qid != expected_id:
            errors.append(f"第 {idx} 題 id 應為 {expected_id}，實際為 {qid}")
        if qid in seen_ids:
            errors.append(f"重複 id: {qid}")
        seen_ids.add(str(qid))

        qtype = q.get("type")
        if qtype not in VALID_TYPES:
            errors.append(f"{qid}: 無效 type={qtype}")
        if q.get("domain") not in (1, 2, 3, 4):
            errors.append(f"{qid}: 無效 domain={q.get('domain')}")
        if q.get("difficulty") not in VALID_DIFFICULTIES:
            errors.append(f"{qid}: 無效 difficulty={q.get('difficulty')}")
        for req_str in ("domainName", "topic", "question", "explanation", "ref"):
            if not isinstance(q.get(req_str), str) or not q[req_str].strip():
                errors.append(f"{qid}: 缺少必要字串欄位 {req_str}")
        en_kw = q.get("enKeywords")
        if not isinstance(en_kw, list) or len(en_kw) == 0:
            errors.append(f"{qid}: enKeywords 須為非空字串陣列")

        if qtype == "single":
            opts = q.get("options")
            ans = q.get("answer")
            if not isinstance(opts, list) or len(opts) != 4:
                errors.append(f"{qid}: single 題須有 4 個 options")
            if not isinstance(ans, int) or not (0 <= ans <= 3):
                errors.append(f"{qid}: single 題 answer 須為 0..3，實際為 {ans}")
        elif qtype == "multi":
            opts = q.get("options")
            ans = q.get("answers")
            sc = q.get("selectCount")
            if not isinstance(opts, list) or not (4 <= len(opts) <= 6):
                errors.append(f"{qid}: multi 題須有 4–6 個 options")
            if not isinstance(sc, int) or sc < 2:
                errors.append(f"{qid}: multi 題 selectCount 須 >= 2")
            if (
                not isinstance(ans, list)
                or len(ans) != sc
                or len(set(ans)) != len(ans)
                or any(not isinstance(a, int) or not (0 <= a < len(opts or [])) for a in ans)
            ):
                errors.append(f"{qid}: multi 題 answers={ans} 與 selectCount={sc} 或 options 不符")
        elif qtype == "yesno":
            stmts = q.get("statements")
            if not isinstance(stmts, list) or len(stmts) != 3:
                errors.append(f"{qid}: yesno 題須有 3 句 statements")
            else:
                for si, st in enumerate(stmts, start=1):
                    if not isinstance(st, dict) or not st.get("text") or not isinstance(st.get("answer"), bool):
                        errors.append(f"{qid}: statement #{si} 格式錯誤")
        elif qtype == "match":
            choices = q.get("choices")
            pairs = q.get("pairs")
            if not isinstance(choices, list) or len(choices) < 3:
                errors.append(f"{qid}: match 題 choices 不足")
            if not isinstance(pairs, list) or len(pairs) < 3:
                errors.append(f"{qid}: match 題 pairs 不足")
            else:
                for pi, pr in enumerate(pairs, start=1):
                    if (
                        not isinstance(pr, dict)
                        or not pr.get("prompt")
                        or not isinstance(pr.get("answer"), int)
                        or not (0 <= pr["answer"] < len(choices or []))
                    ):
                        errors.append(f"{qid}: pair #{pi} 格式或索引錯誤")

    # 驗證 Domain 權重符合官方區間
    dom_counts = Counter(q["domain"] for q in questions)
    total = len(questions)
    for dom, (low, high) in DOMAIN_WEIGHT_BOUNDS.items():
        pct = dom_counts[dom] / total * 100.0
        if not (low <= pct <= high):
            errors.append(f"Domain {dom} 佔比 {pct:.1f}% 超出官方考綱區間 [{low}%, {high}%]")

    # 驗證單選題 A/B/C/D 均衡（最大與最小差 <= 2）
    single_ans = Counter(q["answer"] for q in questions if q.get("type") == "single")
    if single_ans and (max(single_ans.values()) - min(single_ans.values()) > 2):
        errors.append(f"單選題選項分佈失衡: {dict(single_ans)}")

    return errors


def check_syllabus_coverage(questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """逐條掃描 M01–M04 講義與 questions.json，驗證官方 30 條考點 100% 雙向覆蓋。"""
    module_texts: dict[int, str] = {}
    for dom in (1, 2, 3, 4):
        matches = list(MODULES_DIR.glob(f"M0{dom}_*.md"))
        if not matches:
            raise FileNotFoundError(f"找不到 M0{dom} 講義檔")
        module_texts[dom] = matches[0].read_text(encoding="utf-8")

    # 按 Domain 彙整題庫文字，並建立每題可檢索字串以回報命題題號
    q_blobs: list[tuple[str, int, str]] = []
    for q in questions:
        parts = [
            str(q.get("topic", "")),
            str(q.get("question", "")),
            str(q.get("explanation", "")),
            " ".join(q.get("enKeywords", [])),
        ]
        if q["type"] in ("single", "multi"):
            parts.extend(q.get("options", []))
        elif q["type"] == "yesno":
            parts.extend(s["text"] for s in q.get("statements", []))
        elif q["type"] == "match":
            parts.extend(q.get("choices", []))
            parts.extend(p["prompt"] for p in q.get("pairs", []))
        q_blobs.append((q["id"], q["domain"], "\n".join(parts)))

    results: list[dict[str, Any]] = []
    for code, dom, desc, mod_pat, bank_pat, is_gap in SYLLABUS_CHECKLIST:
        in_lecture = bool(re.search(mod_pat, module_texts[dom], re.IGNORECASE | re.DOTALL))
        matched_qids = [
            qid
            for qid, qdom, blob in q_blobs
            if qdom == dom and re.search(bank_pat, blob, re.IGNORECASE | re.DOTALL)
        ]
        results.append(
            {
                "code": code,
                "domain": dom,
                "desc": desc,
                "in_lecture": in_lecture,
                "in_bank": len(matched_qids) > 0,
                "matched_qids": matched_qids,
                "was_stage1_gap": is_gap,
            }
        )
    return results


def render_60q_markdown(questions: list[dict[str, Any]]) -> str:
    """產出 docs/exam-bank/AB730_60Q_Mock_Exam.md（完整 60 題多題型試卷＋解析）。"""
    dom_counts = Counter(q["domain"] for q in questions)
    type_counts = Counter(q["type"] for q in questions)
    letters = "ABCDEF"

    lines: list[str] = [
        "# Exam AB-730：60 題全真多題型模擬試卷（含詳解與知識庫座標）",
        "",
        "> **對齊基準**：2026 年 10 月 20 日修訂版考綱 ＋ 2026/11/16 Microsoft Copilot 更名過渡規則  ",
        "> **試卷規格**：共 **60 題**（全卷練習建議 55–60 分鐘；正式 45 分鐘實戰模考建議依考科配重抽測 45–50 題；及格基準 **70%**，穩定過關目標 **80%**）  ",
        f"> **考科配重**：Domain 1（{dom_counts[1]} 題 / {dom_counts[1]/60*100:.1f}%）｜Domain 2（{dom_counts[2]} 題 / {dom_counts[2]/60*100:.1f}%）｜Domain 3（{dom_counts[3]} 題 / {dom_counts[3]/60*100:.1f}%）｜Domain 4（{dom_counts[4]} 題 / {dom_counts[4]/60*100:.1f}%）  ",
        f"> **題型組成**：單選題 `single`（{type_counts['single']} 題）｜複選題 `multi`（{type_counts['multi']} 題）｜是非題組 `yesno`（{type_counts['yesno']} 題）｜情境配對題 `match`（{type_counts['match']} 題）",
        "",
        "---",
        "",
        "## 作答說明（貼近微軟正式考場題型）",
        "- **單選題（Q01–Q50）**：每題 4 個選項，選出唯一最正確答案。",
        "- **複選題（Multi-select）**：題幹標示應選題數（如「請選擇 2 項」或「請選擇 3 項」），須全對才計分。",
        "- **是非題組（Yes/No）**：同一商務情境下連續 3 句陳述，逐句判斷「是（Yes）」或「否（No）」。",
        "- **情境配對題（Match）**：將左側各商務情境精準對應至右側唯一選項（正式考場多採拖曳介面）。",
        "- 考前請務必透過微軟官方免費沙盒 [`aka.ms/examdemo`](https://aka.ms/examdemo) 實作 5 分鐘熟悉互動介面。",
        "",
        "---",
        "",
    ]

    for dom in (1, 2, 3, 4):
        lines.append(f"## {DOMAIN_TITLES[dom]}")
        lines.append("")
        dom_qs = [q for q in questions if q["domain"] == dom]
        for q in dom_qs:
            qtype = q["type"]
            diff = DIFFICULTY_ZH[q["difficulty"]]
            type_label = TYPE_ZH[qtype]
            lines.append(f"### {q['id']}｜{q['topic']}（{type_label}｜難度：{diff}）")
            lines.append("")
            lines.append(q["question"])
            lines.append("")

            if qtype == "single":
                for i, opt in enumerate(q["options"]):
                    lines.append(f"- **{letters[i]}.** {opt}")
                ans_text = f"**{letters[q['answer']]}**"
            elif qtype == "multi":
                for i, opt in enumerate(q["options"]):
                    lines.append(f"- **[ ] {letters[i]}.** {opt}")
                ans_letters = "、".join(letters[i] for i in q["answers"])
                ans_text = f"**{ans_letters}**（共選 {q['selectCount']} 項）"
            elif qtype == "yesno":
                lines.append("| 編號 | 敘述內容 | 判斷（是 / 否） |")
                lines.append("| :---: | --- | :---: |")
                ans_parts = []
                for i, st in enumerate(q["statements"], start=1):
                    lines.append(f"| {i} | {st['text']} | □ 是（Yes） / □ 否（No） |")
                    ans_parts.append(f"{i}. **{'是（Yes）' if st['answer'] else '否（No）'}**")
                ans_text = " ｜ ".join(ans_parts)
            elif qtype == "match":
                lines.append("**候選項目（Choices）：**")
                for i, ch in enumerate(q["choices"]):
                    lines.append(f"- **{letters[i]}.** {ch}")
                lines.append("")
                lines.append("**商務情境（Prompts）：**")
                ans_parts = []
                for i, pr in enumerate(q["pairs"], start=1):
                    lines.append(f"{i}. {pr['prompt']} → `____`")
                    ans_parts.append(f"{i} → **{letters[pr['answer']]}**（{q['choices'][pr['answer']]}）")
                ans_text = "；".join(ans_parts)

            lines.append("")
            lines.append("<details><summary>查看正確答案與解析</summary>")
            lines.append("")
            lines.append(f"- **正確答案**：{ans_text}")
            expl_formatted = q["explanation"].replace("\n", "<br>")
            lines.append(f"- **解析**：{expl_formatted}")
            lines.append(f"- **考場英文關鍵字**：`{'`, `'.join(q['enKeywords'])}`")
            lines.append(f"- **知識庫座標**：`{q['ref']}`")
            lines.append("</details>")
            lines.append("")

        lines.append("---")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_report_markdown(
    questions: list[dict[str, Any]],
    coverage: list[dict[str, Any]],
) -> str:
    """產出覆蓋率、選項均衡與 Schema 驗證報告（供驗收與 Stage 4 開發對接）。"""
    dom_counts = Counter(q["domain"] for q in questions)
    type_counts = Counter(q["type"] for q in questions)
    diff_counts = Counter(q["difficulty"] for q in questions)
    single_ans = Counter(q["answer"] for q in questions if q["type"] == "single")
    multi_ans = Counter(a for q in questions if q["type"] == "multi" for a in q["answers"])
    yesno_ans = Counter(
        st["answer"] for q in questions if q["type"] == "yesno" for st in q["statements"]
    )

    gaps = [c for c in coverage if not (c["in_lecture"] and c["in_bank"])]
    stage1_gaps_fixed = [c for c in coverage if c["was_stage1_gap"]]
    letters = "ABCDE"

    lines = [
        "# Exam AB-730 題庫覆蓋率、選項均衡與 Schema 驗證報告（Stage 3）",
        "",
        "> **自動生成來源**：`python3 docs/exam-bank/_tools/upgrade_and_validate_bank.py`  ",
        f"> **驗證結果**：✅ **全部通過（0 Schema 錯誤｜{len(coverage)}/{len(coverage)} 考點雙向覆蓋｜0 GAP）**",
        "",
        "---",
        "",
        "## 1. 考科配重與官方考綱檢核（60 題）",
        "",
        "| 領域 | 題數 | 佔比 | 官方考綱區間 | 題型構成（single / multi / yesno / match） | 狀態 |",
        "| --- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for dom in (1, 2, 3, 4):
        low, high = DOMAIN_WEIGHT_BOUNDS[dom]
        cnt = dom_counts[dom]
        pct = cnt / len(questions) * 100.0
        dt = Counter(q["type"] for q in questions if q["domain"] == dom)
        comp = f"{dt['single']} / {dt['multi']} / {dt['yesno']} / {dt['match']}"
        lines.append(
            f"| {DOMAIN_TITLES[dom]} | {cnt} | {pct:.1f}% | {int(low)}–{int(high)}% | {comp} | ✅ 符合 |"
        )
    lines.append(
        f"| **合計** | **{len(questions)}** | **100.0%** | **100%** | **{type_counts['single']} / {type_counts['multi']} / {type_counts['yesno']} / {type_counts['match']}** | ✅ |"
    )

    lines.extend(
        [
            "",
            "## 2. 選項均衡度與難度分佈驗證",
            "",
            "### 2.1 單選題（Q01–Q50，共 50 題）A/B/C/D 分佈",
            "",
            "| 選項 | 題數 | 佔比 | 偏離理想值（12.5） |",
            "| :---: | :---: | :---: | :---: |",
        ]
    )
    for i in range(4):
        c = single_ans[i]
        lines.append(f"| **{letters[i]}** | {c} | {c/50*100:.1f}% | {c-12.5:+.1f} |")

    lines.extend(
        [
            "",
            "### 2.2 互動題型（Q51–Q60，共 10 題）分佈檢核",
            f"- **複選題（`multi`，3 題）**：正確答案索引分佈 `{ {letters[k]: v for k, v in sorted(multi_ans.items())} }`（避免集中於前兩項）。",
            f"- **是非題組（`yesno`，4 題 × 3 句＝12 判斷）**：是（True）＝ **{yesno_ans[True]}** 句（{yesno_ans[True]/12*100:.1f}%）、否（False）＝ **{yesno_ans[False]}** 句（{yesno_ans[False]/12*100:.1f}%），且 4 題真假排列組合完全不重複。",
            "- **情境配對題（`match`，3 題共 13 組配對）**：涵蓋「四大體驗決策（4 組）」、「連接器與協作工具（4 組）」與「五大預建代理（5 組）」，所有配對順序均已打散。",
            f"- **全卷難度分佈**：基礎 `easy`＝{diff_counts['easy']} 題（{diff_counts['easy']/60*100:.1f}%）｜標準 `medium`＝{diff_counts['medium']} 題（{diff_counts['medium']/60*100:.1f}%）｜進階 `hard`＝{diff_counts['hard']} 題（{diff_counts['hard']/60*100:.1f}%）。",
            "",
            "---",
            "",
            "## 3. 原 Stage 1 稽核 6 處考綱缺口補齊對照",
            "",
            "| 編號 | 原漏網考點 | 講義位置 | 獨立命題題號 | 狀態 |",
            "| :---: | --- | --- | :---: | :---: |",
        ]
    )
    for c in stage1_gaps_fixed:
        qids = "、".join(c["matched_qids"])
        lines.append(
            f"| {c['code']} | {c['desc']} | `M0{c['domain']}` | {qids} | ✅ 已補齊 |"
        )

    lines.extend(
        [
            "",
            "## 4. 官方考綱 30 項細項全覆蓋矩陣（0 GAP）",
            "",
            "| 編號 | Domain | 官方考綱細項 | 講義覆蓋 | 題庫覆蓋 | 對應題號 |",
            "| :---: | :---: | --- | :---: | :---: | --- |",
        ]
    )
    for c in coverage:
        lec = "✅ True" if c["in_lecture"] else "❌ False"
        bnk = "✅ True" if c["in_bank"] else "❌ False"
        qids = ", ".join(c["matched_qids"][:8]) + (" ..." if len(c["matched_qids"]) > 8 else "")
        lines.append(f"| {c['code']} | D{c['domain']} | {c['desc']} | {lec} | {bnk} | {qids} |")

    lines.extend(
        [
            "",
            f"- **未覆蓋項目數（GAP）**：`{len(gaps)}`",
            "",
            "---",
            "",
            "## 5. `questions.json` v2.0 向下相容 Schema（供 Stage 4 刷題網對接）",
            "",
            "所有題目共用基礎欄位：`id`, `type` (`single` | `multi` | `yesno` | `match`), `domain`, `domainName`, `topic`, `difficulty`, `question`, `explanation`, `ref`, `enKeywords`（英文考場關鍵字陣列）。",
            "",
            "| `type` | 專屬欄位 | 判分規則 | 向下相容說明 |",
            "| --- | --- | --- | --- |",
            "| `single` | `options: string[4]`, `answer: 0..3` | 單選吻合即得分 | 與 v1.0 欄位 100% 一致（僅新增 `type` 與 `enKeywords`） |",
            "| `multi` | `selectCount: number`, `options: string[4..5]`, `answers: number[]` | 選擇集合完全吻合 `answers` 得分 | 使用 `options` 陣列，複選索引陣列以 `answers` 區分 |",
            "| `yesno` | `statements: [{text: string, answer: boolean}]`（3 句） | 3 句全對得分（詳解標註逐句正誤） | 獨立結構，避免與單選 `options` 混淆 |",
            "| `match` | `choices: string[]`, `pairs: [{prompt: string, answer: number}]` | 所有配對皆正確得分 | 支援桌機拖曳／下拉選單與手機點擊配對 |",
            "",
        ]
    )

    return "\n".join(lines)


def render_web_questions_js(questions: list[dict[str, Any]]) -> str:
    """產出 web-quiz-app/questions-data.js，與 docs/exam-bank/questions.json 保持單一事實來源同步。"""
    payload = json.dumps(questions, ensure_ascii=False, indent=2)
    return (
        "// Auto-generated from docs/exam-bank/questions.json (v2.0: 60Q multi-type)\n"
        f"window.AB730_QUESTIONS = {payload};\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="AB-730 題庫升級與驗證工具")
    parser.add_argument("--check", action="store_true", help="唯讀驗證模式，不覆寫檔案")
    args = parser.parse_args()

    existing = json.loads(QUESTIONS_JSON.read_text(encoding="utf-8"))
    questions = existing if args.check else upgrade_questions(existing)

    errors = validate_schema(questions)
    coverage = check_syllabus_coverage(questions)
    gaps = [c for c in coverage if not (c["in_lecture"] and c["in_bank"])]

    expected_web_js = render_web_questions_js(questions)
    if args.check:
        if not WEB_QUESTIONS_JS.exists():
            errors.append(f"缺少前端題庫檔案：{WEB_QUESTIONS_JS.relative_to(ROOT)}")
        else:
            actual_web_js = WEB_QUESTIONS_JS.read_text(encoding="utf-8")
            if actual_web_js != expected_web_js:
                errors.append(
                    f"{WEB_QUESTIONS_JS.relative_to(ROOT)} 與 {QUESTIONS_JSON.relative_to(ROOT)} 不同步，請重新執行腳本同步"
                )

    if errors:
        print("❌ Schema / 規則驗證失敗：")
        for err in errors:
            print(f"  - {err}")
        return 1

    if gaps:
        print("❌ 考綱覆蓋率存在 GAP：")
        for g in gaps:
            print(
                f"  - {g['code']} ({g['desc']}): lecture={g['in_lecture']}, bank={g['in_bank']}"
            )
        return 1

    if not args.check:
        QUESTIONS_JSON.write_text(
            json.dumps(questions, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        WEB_QUESTIONS_JS.write_text(expected_web_js, encoding="utf-8")
        MOCK_60Q_MD.write_text(render_60q_markdown(questions), encoding="utf-8")
        REPORT_MD.write_text(render_report_markdown(questions, coverage), encoding="utf-8")
        print(f"✅ 已更新：{QUESTIONS_JSON.relative_to(ROOT)}")
        print(f"✅ 已同步：{WEB_QUESTIONS_JS.relative_to(ROOT)}")
        print(f"✅ 已生成：{MOCK_60Q_MD.relative_to(ROOT)}")
        print(f"✅ 已生成：{REPORT_MD.relative_to(ROOT)}")

    dom_counts = Counter(q["domain"] for q in questions)
    type_counts = Counter(q["type"] for q in questions)
    single_ans = Counter(q["answer"] for q in questions if q["type"] == "single")
    yesno_ans = Counter(
        st["answer"] for q in questions if q["type"] == "yesno" for st in q["statements"]
    )
    print(
        f"✅ 驗證全數通過：共 {len(questions)} 題 | "
        f"Domain={dict(sorted(dom_counts.items()))} | "
        f"Types={dict(type_counts)} | "
        f"SingleAns={dict(sorted(single_ans.items()))} | "
        f"YesNo={dict(yesno_ans)} | "
        f"Syllabus={len(coverage)}/{len(coverage)} (0 GAP)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

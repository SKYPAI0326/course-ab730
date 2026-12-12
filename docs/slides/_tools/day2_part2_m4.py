#!/usr/bin/env python3
"""Day 2 Slides Part 2: Module 4 & Lab 4 (S15-S27)."""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from slide_kit import (
    C,
    add_arrow,
    add_bullets,
    add_callout,
    add_card,
    add_footer,
    add_header,
    add_pill,
    add_rect,
    add_section_slide,
    add_styled_table,
    add_textbox,
    add_traffic_light_row,
    blank_slide,
    set_notes,
)

DECK_LABEL = "Exam AB-730 週末 12 小時認證衝刺營｜Day 2：Module 3 ＋ Module 4 ＋ 考前衝刺與考照"


def build_part2(prs, start_page: int, total_pages: int) -> int:
    """Append slides 15..27 to prs and return next page number."""
    p = start_page

    # =========================================================================
    # SLIDE 15: Module 4 Section Divider
    # =========================================================================
    add_section_slide(
        prs,
        section_tag="MODULE 4｜DOMAIN 4",
        title="五大預建代理與\nMicrosoft Copilot Cowork",
        subtitle="2026/10/20 官方考綱全新改版重頭戲！\n從「單純對話回答」進化為「多步驟代理式代辦」與四大安全審查治理",
        objectives=[
            "精準配對五大預建代理（Analyst / Researcher / Writing / Prompt / Idea）",
            "判斷何時選預建代理、何時改建 Custom Agent（最多 20 來源＋SOP）",
            "掌握 Cowork 生命週期與四大安全機制（軟硬暫停／審查閘門／瀏覽器接手）",
            "背齊 Custom Skills 規格（50 個／1 MB／20 附件／10 MB／Mobile ✗）與 GCC",
        ],
        meta_right=[
            ("官方考科佔比", "20–25%（全新改版）"),
            ("授課與實作時長", "80 分鐘（10:40–12:00）"),
            ("對應實作與填空", "Lab 4A/4B｜填空 51–62"),
        ],
        accent=C.PURPLE,
        deck_label=DECK_LABEL,
        page_num=p,
        total_pages=total_pages,
        notes=(
            "【Module 4 開場｜1 分鐘】歡迎回來！這是 2026/10/20 改版後全新登場的核心考區（20–25%）。\n"
            "• 以前舊筆記教大家寫複雜的 Copilot Studio 節點已經全部刪掉了，現在考的是商務人士如何『選對預建代理』以及『安全駕馭 Microsoft Copilot Cowork』！"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 16: Module 4 開場踩坑情境（Cowork 寄警告信焦慮）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜職場踩坑情境", "喝咖啡前的驚魂：Cowork 會不會偷偷把警告信寄出去？", badge="互動討論｜5 min", kicker_fill=C.AMBER_BG, kicker_color=C.AMBER)

    add_card(
        s, 0.55, 1.48, 7.15, 3.65,
        "☕ 情境故事｜新創公司營運經理的多步驟交辦",
        [
            ("交辦任務：", "經理請 Microsoft Copilot Cowork 執行三步驟：「① 整理本季遲交貨供應商清單 → ② 做成檢討簡報存到 OneDrive → ③ 寄出正式違約警告信給 3 家供應商」。"),
            ("焦慮 1：", "「慘了！我出門去買咖啡，Cowork 會不會趁我沒審稿，直接把措辭超硬的警告信寄給客戶？」"),
            ("焦慮 2：", "「如果執行到一半我發現它抓錯季度報表，能不能讓它做完這步停下來，或是立刻緊急急煞？」"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=13.0,
    )
    add_card(
        s, 7.98, 1.48, 4.80, 3.65,
        "🛡️ 兩大考場直覺檢核",
        [
            ("思考 1（外部不可逆動作）：", "寄出正式 Email 屬於中／高風險動作，Cowork 會自動寄出還是強制暫停？"),
            ("思考 2（中途止血）：", "「做完這步再停」vs.「立刻中斷急煞」，對應哪兩種暫停模式？"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=13.0,
    )

    add_callout(
        s, 0.55, 5.42, 12.23, 1.32,
        "答案預告（Cowork 核心安全設計）",
        "完全不用怕！Cowork 在執行寄信／排程／Teams 發文等中／高風險動作前，必定觸發「強制審查閘門（Approval Card）」顯示風險等級並等待人工點核准；中途調整可用「軟暫停（做完這步停）」或「硬暫停（立刻急煞）」！",
        bg=C.GREEN_BG, accent=C.GREEN, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4 破冰｜5 分鐘】先化解 0 基礎同學對『AI 自動幫我做事會不會闖禍』的恐懼。\n"
        "• 讓學生記住微軟的設計哲學：AI 可以自主規劃與草擬，但只要觸及外部世界或不可逆動作，方向盤永遠交回人類（Human-in-the-loop）！",
    )
    p += 1

    # =========================================================================
    # SLIDE 17: [M4-S01] 2026/10/20 改版重點與代理入口導覽
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S01 · 2026 改版焦點", "2026/10/20 考綱改版：不考寫代理，改考「選用與治理」", badge="考前必讀避坑")

    add_card(
        s, 0.55, 1.48, 5.92, 3.55,
        "❌ 舊版考綱（已刪除，別白背！）",
        [
            ("移除內容：", "動手開發、設定觸發器與維運自訂代理（Build & manage custom agents）的技術操作步驟。"),
            ("避坑提醒：", "若在網路上刷到舊題庫要求背 Copilot Studio 細部開發參數，請直接跳過！"),
        ],
        accent=C.RED, header_fill=C.RED, body_size=13.0,
    )
    add_card(
        s, 6.86, 1.48, 5.92, 3.55,
        "✅ 2026/10/20 新版三大核心考點",
        [
            ("1. 精準選用預建代理：", "針對不同商務需求，從五大預建代理中挑對專家。"),
            ("2. 判斷何時改建自訂代理：", "知道預建代理的邊界，何時該請 IT／團隊用自訂代理封裝知識庫與 SOP。"),
            ("3. 駕馭 Copilot Cowork：", "規劃多步驟跨 App 委派、審查日誌、安全閘門、自訂技能與 GCC 邊界。"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.6,
    )

    add_callout(
        s, 0.55, 5.32, 12.23, 1.42,
        "介面操作必背入口（考題細節）",
        "① 在 Copilot 左側導覽列點選「Agents / All agents」即可瀏覽並切換組織開放的預建與自訂代理。\n② 想快速找回先前跟某位代理（如 Analyst 或 Researcher）聊過的紀錄？在左側對話清單使用「Filter chats by agents（依代理篩選對話）」！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S01｜6 分鐘】提醒學生記住兩個 UI 操作名詞：`Agents / All agents` 與 `Filter chats by agents`。\n"
        "• 考題常會考「如何快速找回上週與 Researcher 代理進行過的競品分析對話？」→ 正解就是 `Filter chats by agents`！",
    )
    p += 1

    # =========================================================================
    # SLIDE 18: [M4-S02] 五大核心預建代理功能與紅線（五張人物卡）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S02 · 五大預建代理", "五大預建代理（Prebuilt Agents）角色分工與絕對紅線", badge="知識庫 07 對照四｜填空 51–53")

    agents = [
        ("Analyst", "數據分析師", "可跑 Python ★(51)\n銷售趨勢、異常值偵測、財務統計與圖表", "❌ 不吃雜亂純文字\n（需乾淨結構表格）", C.PRIMARY),
        ("Researcher", "深度調查員", "Work IQ ＋ 公開網頁\n多步驟競品分析、客戶深度調研附引用", "❌ 不適合秒級短問答\n（執行耗時較長）", C.PURPLE),
        ("Writing Coach", "文字編輯教練", "針對「既有草稿」★(52)\n優化高階信件語氣、結構與跨文化表達", "❌ 不主動查內部資料庫\n不從零查 CRM 寫報告", C.TEAL),
        ("Prompt Coach", "提示詞顧問", "把模糊想法改寫為\nGCSE 結構化標準提示詞範本", "❌ 只改寫不執行！★(53)\n絕不替你直接跑任務", C.AMBER),
        ("Idea Coach", "魔鬼代言人", "Devil's advocate、\nSWOT 壓力測試與替代方案腦力激盪", "❌ 不查機密財務報表\n不執行跨 App 動作", C.GREEN),
    ]
    ax = 0.55
    for name, role, good, bad, col in agents:
        w = 2.31
        add_rect(s, ax, 1.45, w, 4.35, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, ax, 1.45, w, 0.54, fill=col, border=None, rounded=False)
        add_textbox(s, ax + 0.08, 1.52, w - 0.16, 0.40, name, size=13.5, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_pill(s, ax + 0.18, 2.10, w - 0.36, 0.32, role, fill=C.SLATE_BG, text_color=col, size=10.8)
        add_textbox(s, ax + 0.12, 2.52, w - 0.24, 1.72, good, size=11.6, color=C.NAVY_TEXT, line_spacing=1.28)
        add_rect(s, ax + 0.10, 4.38, w - 0.20, 1.28, fill=C.RED_BG, border=C.RED, border_pt=1.0, rounded=True)
        add_textbox(s, ax + 0.16, 4.46, w - 0.32, 1.12, bad, size=11.0, color=C.RED, bold=True, line_spacing=1.24, valign=MSO_ANCHOR.MIDDLE)
        ax += w + 0.17

    add_callout(
        s, 0.55, 5.98, 12.23, 0.88,
        "最高頻兩大陷阱（必背！）",
        "① Prompt Coach「只負責把提示詞改好，絕不直接幫你執行任務」！  ② Writing Coach「只潤飾既有草稿，不會主動去撈內部 CRM 幫你生報告」！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S02｜10 分鐘】核對填空手冊第 33 題：(51) Python、(52) 既有、(53) 執行。\n"
        "• 五大預建代理在考場最常以「配對題（Match）」或「單選情境題」出現！\n"
        "• 考前 1 頁紙秒記版：Analyst＝Python｜Researcher＝深度報告｜Writing＝改既有稿｜Prompt＝只改不做｜Idea＝唱反調。",
    )
    p += 1

    # =========================================================================
    # SLIDE 19: [M4-S03] 決策矩陣：預建代理 vs. 自訂代理（Custom Agent）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S03 · 選型決策天平", "什麼時候用預建代理？什麼時候該改建自訂代理？", badge="Domain 4｜填空 54")

    add_card(
        s, 0.55, 1.48, 5.60, 4.10,
        "⚡ 選用「預建代理（Prebuilt Agents）」",
        [
            ("核心特性：", "微軟官方打造、開箱即用、零建置成本。"),
            ("適用需求：", "通用商務專家能力（Python 數據分析、深度市場調研、文案潤飾、提示詞優化、策略辯證）。"),
            ("個人即時用：", "在 `All agents` 點選即用，不需事先設定專屬規則或發佈流程。"),
            ("限制：", "無法鎖死只回答公司特定某個資料夾的內部規章，也不會固化團隊專屬回覆模板。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.5,
    )

    # Center VS badge
    add_rect(s, 6.26, 3.10, 0.80, 0.72, fill=C.BG_DARK, border=None, rounded=True, radius=0.35)
    add_textbox(s, 6.26, 3.18, 0.80, 0.56, "VS", size=18, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(
        s, 7.18, 1.48, 5.60, 4.10,
        "🏗️ 改建「自訂代理（Custom Agent）」",
        [
            ("建置工具：", "Agent Builder（輕量無程式）或 Microsoft Copilot Studio。"),
            ("必背規格 ★(54)：", "可將回答「嚴格限定」於特定知識庫，最多掛載 20 個知識來源（SharePoint 資料夾／網站／檔案）。"),
            ("核心價值：", "固化團隊專屬 SOP、固定 System Instructions 與回覆口徑，並規模化分發給全公司使用。"),
            ("秒殺情境：", "「人資部希望員工問請假規定時，AI 僅能依據 HR 專屬 SharePoint 規章回答」。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.5,
    )

    add_callout(
        s, 0.55, 5.82, 12.23, 1.02,
        "考題觸發字秒殺公式",
        "看到「僅能依據特定知識庫／最多 20 個來源／固化部門 SOP／規模化發布給全體員工」→ 秒選 Custom Agent（Agent Builder / Copilot Studio）！\n注意：自訂代理依然遵循 Microsoft Graph 權限，不會繞過員工原本看不到的機密檔案。",
        bg=C.PURPLE_LIGHT, accent=C.PURPLE, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S03｜7 分鐘】核對填空手冊第 34 題：(54) 20（最多掛載 20 個知識來源）。\n"
        "• 提醒大家與 Day 1 的 Copilot Notebook 做對照：Notebook 是專案小組自己用的受控書房；Custom Agent 是把固定 SOP 與專屬知識庫打包成一個『部門客服機器人』發佈給整個組織規模化使用！",
    )
    p += 1

    # =========================================================================
    # SLIDE 20: [M4-S04] Microsoft Copilot Cowork：從「回答」進化到「代辦」
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S04 · 代理式執行", "Microsoft Copilot Cowork：從「回答」進化到「代辦」", badge="Domain 4｜填空 55 56")

    # Left: capabilities grid
    add_rect(s, 0.55, 1.45, 7.65, 4.20, fill=C.WHITE, border=C.PRIMARY, border_pt=1.5, rounded=True)
    add_rect(s, 0.55, 1.45, 7.65, 0.48, fill=C.PRIMARY, border=None, rounded=False)
    add_textbox(s, 0.72, 1.53, 7.30, 0.34, "🚀 Cowork 跨 App 多步驟自主執行版圖（Agentic Execution）", size=13.5, color=C.WHITE, bold=True)

    caps = [
        ("📧 Outlook", "草擬／寄送郵件、\n建立收件匣郵件規則"),
        ("📅 行事曆排程", "協調與會者時間、\n自動排程檢討會議"),
        ("📁 OneDrive / SP", "建立與整理 Word、\nPPT、Excel 正式檔"),
        ("💬 Teams / OneNote", "於頻道發文通知、\n編輯整理 OneNote"),
        ("🔎 深度研究", "跨多份內部與外部\n來源綜整分析報告"),
        ("🌐 瀏覽器任務", "跨網站執行表單、\n比價與系統資料擷取"),
    ]
    for i, (ct, cd) in enumerate(caps):
        col_i = i % 3
        row_i = i // 3
        cx = 0.78 + col_i * 2.44
        cy = 2.12 + row_i * 1.66
        add_rect(s, cx, cy, 2.28, 1.46, fill=C.BG_LIGHT, border=C.BORDER, rounded=True)
        add_textbox(s, cx + 0.10, cy + 0.10, 2.08, 0.34, ct, size=12.6, color=C.PRIMARY, bold=True)
        add_textbox(s, cx + 0.10, cy + 0.48, 2.08, 0.88, cd, size=11.6, color=C.NAVY_TEXT, line_spacing=1.25)

    # Right: key specs
    add_card(
        s, 8.45, 1.45, 4.33, 4.20,
        "📌 必背 3 大部署與計費規格",
        [
            ("預設狀態 ★(55)：", "預設「關閉（Off）」，必須由組織 IT 管理員主動啟用，員工才能使用。"),
            ("計費單位 ★(56)：", "屬於按用量消耗「Copilot Credits」之高階代理式任務（因此發現方向錯誤要及時硬暫停止血！）。"),
            ("上下文導入：", "可使用「/」直接引入先前的 Copilot 對話紀錄或 Teams Chats 作為任務輸入背景。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )

    add_callout(
        s, 0.55, 5.88, 12.23, 0.96,
        "什麼時候該交給 Cowork？（回顧四大體驗階梯）",
        "需要「拆解成多個步驟並跨多個 App 實際把工作做完」（例：查客戶近況 → 產簡報存 OneDrive → 草擬通知信 → 排檢討會）→ 秒選 Copilot Cowork！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S04｜8 分鐘】核對填空手冊第 35 題：(55) 關閉、(56) Credits（Copilot Credits）。\n"
        "• 考題常考「為什麼公司買了授權，員工卻在介面裡找不到 Copilot Cowork？」→ 因為 Cowork 預設關閉，需要管理員先在後台啟用！",
    )
    p += 1

    # =========================================================================
    # SLIDE 21: [M4-S05] Cowork 任務生命週期與四大安全控制機制
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S05 · 生命週期與安全盾牌", "Cowork 三階段運作流程與四大安全控制機制", badge="知識庫 07 對照六｜填空 57 58")

    # Top: 3-stage lifecycle
    stages = [
        ("1. Plan（任務計畫）", "拆解執行步驟與工具清單，讓使用者先確認方向與輸入範圍。", C.PRIMARY),
        ("2. Progress（進度與稽核）", "即時進度條、Step-by-step 日誌審查、Input & Output folder 追蹤產出檔。", C.TEAL),
        ("3. Results（成果與自動化）", "檢視最終產出檔與完整紀錄；可於 Automations 分頁管理週期性自動化。", C.PURPLE),
    ]
    sx = 0.55
    for idx, (st, sd, col) in enumerate(stages):
        w = 3.74
        add_rect(s, sx, 1.42, w, 1.38, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, sx, 1.42, w, 0.40, fill=col, border=None, rounded=False)
        add_textbox(s, sx + 0.12, 1.46, w - 0.24, 0.32, st, size=12.6, color=C.WHITE, bold=True)
        add_textbox(s, sx + 0.14, 1.90, w - 0.28, 0.82, sd, size=11.6, color=C.NAVY_TEXT, line_spacing=1.22)
        if idx < 2:
            add_arrow(s, sx + w + 0.08, 1.95, 0.34, 0.34, fill=col, direction="right")
        sx += w + 0.50

    # Bottom: 4 security control shields
    shields = [
        ("⏸️ 軟暫停（Pause - soft）", "做完「目前正在執行的這一步」後再暫停。\n👉 適用：想先看階段產出再決定要不要繼續。", C.TEAL, C.TEAL_LIGHT),
        ("🛑 硬暫停（Pause - hard）★(57)", "立刻中斷「執行到一半的步驟」馬上急煞。\n👉 適用：發現抓錯資料／方向錯，立刻止血省 Credits！", C.RED, C.RED_BG),
        ("🛡️ 強制審查閘門（Approval Gate）", "執行中／高風險或不可逆動作（寄信、排程、Teams 發文、設郵件規則、改 OneNote）前必停，顯示風險等級＋預覽等人工核准！", C.AMBER, C.AMBER_BG),
        ("🖐️ 瀏覽器接手（Browser Hand-off）", "遇 MFA 多重要素驗證、CAPTCHA 驗證碼或付款 ★(58) 確認時，絕不繞過，將控制權交還人類手動完成！", C.PURPLE, C.PURPLE_LIGHT),
    ]
    shx = 0.55
    for title, body, col, bg in shields:
        w = 2.91
        add_rect(s, shx, 3.06, w, 3.74, fill=bg, border=col, border_pt=1.5, rounded=True)
        add_rect(s, shx, 3.06, w, 0.54, fill=col, border=None, rounded=False)
        add_textbox(s, shx + 0.10, 3.12, w - 0.20, 0.42, title, size=11.8, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s, shx + 0.14, 3.74, w - 0.28, 2.88, body, size=12.0, color=C.NAVY_TEXT, line_spacing=1.34)
        shx += w + 0.20

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S05｜10 分鐘】核對填空手冊第 36 題：(57) 硬、(58) 付款。\n"
        "• 注意補漏考點：Progress 階段一定要記得「Input & Output folder」與「Step-by-step log」審查，讓使用者隨時查核 Cowork 讀了哪些檔案、產出存在哪裡！\n"
        "• 考題若問「Cowork 瀏覽器任務遇到網站跳出 CAPTCHA 怎麼辦？」→ 絕對選 Browser Hand-off（交還人類手動操作），看到任何『自動辨識繞過』選項一律刪掉！",
    )
    p += 1

    # =========================================================================
    # SLIDE 22: [M4-S06] 技能機制（Skills）：預建技能 vs. 自訂技能（必背數字！）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S06 · Custom Skills 規格", "Cowork 自訂技能（Skills）：路徑、數字上限與 100 分評分", badge="必背數字題｜填空 59–61")

    # Left: File tree + key numbers
    add_rect(s, 0.55, 1.44, 6.20, 5.40, fill=C.WHITE, border=C.PRIMARY, border_pt=1.5, rounded=True)
    add_rect(s, 0.55, 1.44, 6.20, 0.48, fill=C.PRIMARY, border=None, rounded=False)
    add_textbox(s, 0.72, 1.52, 5.85, 0.34, "📂 OneDrive 存放路徑與必背規格上限 ★(59)(60)", size=13.5, color=C.WHITE, bold=True)

    # Code/path box
    add_rect(s, 0.78, 2.08, 5.74, 0.88, fill=C.BG_DARK, border=None, rounded=True)
    add_textbox(
        s, 0.94, 2.16, 5.42, 0.72,
        "/Documents/Cowork/skills/<skill-name>/SKILL.md\n  ├── YAML frontmatter（name + description）\n  └── 輔助檔（參考範本／檢查表，最多 20 個）",
        size=11.0, color=C.WHITE, line_spacing=1.22,
    )

    add_styled_table(
        s, 0.78, 3.12, 5.74, 3.50,
        headers=["檢核項目", "官方硬性規範（必背！）"],
        rows=[
            ["探索時機", "Cowork 會話啟動時「自動探索」"],
            ["單一使用者上限", "最多 50 個自訂技能 ★(60)"],
            ["SKILL.md 上限", "單檔 ≤ 1 MB（含 YAML frontmatter）"],
            ["輔助檔與總容量", "最多 20 個輔助檔；單一技能總計 ≤ 10 MB"],
            ["平台限制", "❌ 行動版（Mobile）不支援自訂技能！"],
            ["安全責任", "未經微軟驗證，產出仍須人工審閱（Human review）"],
        ],
        col_widths=[2.0, 3.74],
        font_size=11.2,
        header_size=11.6,
        header_fill=C.BG_DARK,
    )

    # Right: 4-dimension static quality score
    add_rect(s, 6.98, 1.44, 5.80, 5.40, fill=C.WHITE, border=C.PURPLE, border_pt=1.5, rounded=True)
    add_rect(s, 6.98, 1.44, 5.80, 0.48, fill=C.PURPLE, border=None, rounded=False)
    add_textbox(s, 7.15, 1.52, 5.46, 0.34, "🏅 Skill Report 靜態品質評分（四維各 25 分＝100）", size=13.2, color=C.WHITE, bold=True)

    dims = [
        ("1. Trigger clarity（25 分）", "觸發清晰度：description 與 When to use 清楚說明何時該自動啟用。", C.PRIMARY),
        ("2. Instruction specificity（25 分）", "指令明確度：Steps 步驟具體、可驗證，含輸入與輸出格式要求。", C.TEAL),
        ("3. Scope boundaries（25 分）", "範圍邊界：明確寫出 When NOT to use，避免越權或不當觸發。", C.AMBER),
        ("4. Robustness（25 分）★(61)", "強健性：含 Guardrails 護欄、缺漏資料處理與人工核准防呆。", C.PURPLE),
    ]
    dy = 2.08
    for dt, dd, col in dims:
        add_rect(s, 7.20, dy, 5.36, 0.96, fill=C.BG_LIGHT, border=col, border_pt=1.2, rounded=True)
        add_textbox(s, 7.36, dy + 0.08, 5.04, 0.32, dt, size=12.4, color=col, bold=True)
        add_textbox(s, 7.36, dy + 0.42, 5.04, 0.48, dd, size=11.4, color=C.NAVY_TEXT, line_spacing=1.20)
        dy += 1.08

    add_textbox(s, 7.20, 6.44, 5.36, 0.34, "💡 評分為「靜態文字分析（不實際執行程式碼）」！待會 Lab 4B 實練。", size=11.2, color=C.PURPLE, bold=True)

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S06｜10 分鐘】核對填空手冊第 37–38 題：(59) SKILL.md、(60) 50；1 MB；20；10 MB；不、(61) Robustness。\n"
        "• 數字記憶口訣：『50 個技能、1 MB 主檔、20 附件、10 MB 總重、Mobile 不支援』。\n"
        "• 強調 Skill Report 是『靜態評估（不執行任何程式碼）』，四個維度各 25 分，滿分 100 分。",
    )
    p += 1

    # =========================================================================
    # SLIDE 23: [M4-S07] Cowork 治理邊界、稽核與 GCC 環境差異
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜S07 · 治理與 GCC 邊界", "Cowork 企業治理紅綠燈、稽核日誌與 GCC 必考差異", badge="冷門高分題｜填空 62")

    add_traffic_light_row(
        s, 0.55, 1.46, 12.23, 1.38, "green", "🟢 合規繼承與稽核",
        [
            ("零越權原則：", "Cowork 嚴格繼承登入者既有 Graph 權限、條件式存取（Conditional Access）、DLP 與 Purview 敏感度標籤。"),
            ("全程可稽核：", "所有 Cowork 步驟與瀏覽器操作（Browser tasks）皆完整寫入 Microsoft Purview「Unified audit log（統一稽核日誌）」。"),
        ],
    )
    add_traffic_light_row(
        s, 0.55, 3.00, 12.23, 1.38, "red", "🔴 禁止無人審核高危場景",
        [
            ("不適用場景：", "法律訴訟定案、臨床醫療診斷、未經審批的大額金融交易，或任何要求 100% 零誤差無人覆核的決策。"),
            ("責任歸屬（Accountability）：", "即使交由 Cowork 執行或掛載自訂技能，最終對外成果與合規責任仍由人類使用者承擔！"),
        ],
    )

    # GCC special card
    add_rect(s, 0.55, 4.62, 12.23, 2.20, fill=C.AMBER_BG, border=C.AMBER, border_pt=1.8, rounded=True)
    add_rect(s, 0.55, 4.62, 12.23, 0.48, fill=C.AMBER, border=None, rounded=False)
    add_textbox(s, 0.75, 4.70, 11.8, 0.34, "🏛️ 冷門但必考！GCC（Government Community Cloud，政府社群雲）兩大環境差異 ★(62)", size=13.5, color=C.WHITE, bold=True)
    add_card(
        s, 0.78, 5.26, 5.75, 1.38,
        "差異 1｜執行前先顯示「完整計畫」★(62)",
        "在 GCC 政府雲環境中，Cowork 開始執行任務前會先向使用者完整展示整個執行計畫（Full plan）供事前審查確認。",
        accent=C.AMBER, fill=C.WHITE, top_bar=False, title_size=13.2, body_size=12.0,
    )
    add_card(
        s, 6.80, 5.26, 5.75, 1.38,
        "差異 2｜無法留下評論（No Comments）",
        "GCC 環境下，使用者「無法」對 Cowork 的回應內容或產出文件留下評論（Comments）回饋。",
        accent=C.RED, fill=C.WHITE, top_bar=False, title_size=13.2, body_size=12.0,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4-S07｜7 分鐘】核對填空手冊第 39 題：(62) 完整計畫。\n"
        "• 到這裡，學員填空手冊 ①–62 全部 62 題都已正式授課完畢！恭喜全班！\n"
        "• 特別提醒 GCC（政府社群雲）與 Unified audit log 是很容易拿滿分的送分細節題，請畫上雙星號。",
    )
    p += 1

    # =========================================================================
    # SLIDE 24: Lab 4A 五大代理點將與 Cowork 安全處置（題目頁）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 4A｜小組實戰演練", "第一關：五大預建代理點將 ＋ 第二關：Cowork 緊急處置", badge="雙軌共通｜15 min", kicker_fill=C.PURPLE_LIGHT, kicker_color=C.PURPLE)

    add_card(
        s, 0.55, 1.46, 7.15, 4.35,
        "🎯 第一關｜五大預建代理快選（填入正確代理名稱）",
        [
            ("(a) ", "將 3 份乾淨區域銷售 CSV 進行異常值統計，並跑 Python 畫出趨勢圖 → ________"),
            ("(b) ", "新手不會寫結構化指令，想把 15 字想法改寫成標準提示詞範本給團隊複用 → ________"),
            ("(c) ", "整合公司內部過往簡報與公開新聞，產出 10 頁附引用來源的競品分析報告 → ________"),
            ("(d) ", "已寫好給董事長的道歉信草稿，想確認語氣是否太強硬、段落是否流暢 → ________"),
            ("(e) ", "準備向創投提案，想先請 AI 扮演反對派挑毛病並做 SWOT 壓力測試 → ________"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )
    add_card(
        s, 7.95, 1.46, 4.83, 4.35,
        "🚨 第二關｜Cowork 緊急處置判讀",
        [
            ("(a) 抓錯季報止血：", "發現 Cowork 抓錯季報年份、正在草擬錯誤財務分析，想「立刻中止該步驟」避免浪費 Copilot Credits，應按軟暫停還是硬暫停？"),
            ("(b) 遇到驗證碼與 MFA：", "Cowork 執行跨站採購比價瀏覽器任務時，供應商網站跳出「我不是機器人（CAPTCHA）」與 MFA 驗證，系統會如何處理？"),
        ],
        accent=C.RED, header_fill=C.RED, body_size=12.6,
    )

    add_callout(
        s, 0.55, 6.02, 12.23, 0.84,
        "小組搶答規則（10 分鐘討論 ＋ 5 分鐘揭曉）",
        "第一關 5 題正好模擬官方考場的「情境配對題（Match）」！請確保 5 位代理各歸其位不重複，第二關請寫出完整英文專有名詞。",
        bg=C.PURPLE_LIGHT, accent=C.PURPLE, size=12.4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 4A 題目｜10 分鐘】讓小組討論第一關 (a)–(e) 與第二關 (a)–(b)。\n"
        "• 巡堂特別觀察學生有沒有把 (b) Prompt Coach 與 (d) Writing Coach 搞混，這是全場最常見的錯誤！",
    )
    p += 1

    # =========================================================================
    # SLIDE 25: Lab 4A 解答揭曉
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 4A｜解答揭曉", "五大預建代理點將與 Cowork 緊急處置標準解答", badge="對應 M04 實作單", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_styled_table(
        s, 0.55, 1.45, 7.40, 4.45,
        headers=["題號", "場景關鍵字", "標準代理答案"],
        rows=[
            ["(a)", "乾淨 CSV ＋ 異常值統計 ＋ 跑 Python 畫圖", "✅ Analyst"],
            ["(b)", "15 字想法改寫為標準提示詞範本（不執行）", "✅ Prompt Coach"],
            ["(c)", "內部簡報（Work IQ）＋ 公開新聞 ＋ 10 頁附引用", "✅ Researcher"],
            ["(d)", "既有道歉信草稿 ＋ 調整語氣與段落流暢度", "✅ Writing Coach"],
            ["(e)", "扮演反對派（Devil's advocate）＋ SWOT 壓力測試", "✅ Idea Coach"],
        ],
        col_widths=[0.9, 4.3, 2.2],
        font_size=12.0,
        header_size=12.4,
        header_fill=C.GREEN,
    )

    add_card(
        s, 8.18, 1.45, 4.60, 4.45,
        "✅ 第二關：Cowork 緊急處置解答",
        [
            ("(a) 硬暫停（Pause - hard）：", "因目標是「立刻中止」正在執行到一半的錯誤步驟並節省 Copilot Credits，必須選硬暫停（軟暫停會把這一步跑完才停）。"),
            ("(b) 瀏覽器接手（Browser Hand-off）：", "遇到 CAPTCHA、MFA 或付款確認時，Cowork 絕不嘗試破解或繞過，而是把瀏覽器控制權交還給使用者手動完成！"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.4,
    )

    add_callout(
        s, 0.55, 6.08, 12.23, 0.78,
        "全對加分確認",
        "第一關 5 選 5 全對 ＋ 第二關準確分出 Pause - hard 與 Browser Hand-off，就代表你已把 Domain 4 最核心的兩大情境題徹底拿下！",
        bg=C.GREEN_BG, accent=C.GREEN, size=12.4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 4A 揭曉｜5 分鐘】快速對答並強化『硬暫停＝立刻中斷省 Credits』與『軟暫停＝做完這步停』的區別。",
    )
    p += 1

    # =========================================================================
    # SLIDE 26: Lab 4B 設計你的第一個 Cowork Custom Skill（SKILL.md）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 4B｜雙軌實戰演練", "動手設計你的第一個 Cowork Custom Skill（SKILL.md）", badge="10 min｜labs-assets/Lab4", kicker_fill=C.TEAL_LIGHT, kicker_color=C.TEAL)

    add_card(
        s, 0.55, 1.45, 5.92, 3.85,
        "🅰️ Track A（無付費授權｜本地 Markdown 實作）",
        [
            ("開啟範本：", "labs-assets/Lab4_CustomSkill_SKILL_範本.md（社團活動結案報告自動彙整）。"),
            ("Step 1 拆解四維：", "用螢光筆標出 description/When to use（觸發）、Steps（明確）、When NOT to use（邊界）、Guardrails（強健）。"),
            ("Step 2 改寫：", "依範本末「學員練習」改寫成自己的主題（如讀書會紀錄整理），含 YAML frontmatter name 與 description。"),
            ("Step 3 互評：", "標出正確存放路徑 `/Documents/Cowork/skills/<name>/SKILL.md`，與組員互評四維 100 分！"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.0,
    )
    add_card(
        s, 6.86, 1.45, 5.92, 3.85,
        "🅱️ Track B（有付費授權且 IT 已啟用 Cowork）",
        [
            ("Step 1 建立技能：", "透過 `Plugins > Add > New skill` 貼上範本建立自訂技能。"),
            ("Step 2 檢視評分：", "觀察系統自動產出的「100 分靜態 Skill Report」，確認四維皆拿 25/25 分。"),
            ("Step 3 實機觀察：", "派發一個低風險多步驟任務，親眼確認 `Plan → Progress → Output folder`、Step-by-step log 與 Approval Card 介面！"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )

    add_rect(s, 0.55, 5.50, 12.23, 1.38, fill=C.GREEN_BG, border=C.GREEN, border_pt=1.3, rounded=True)
    add_textbox(s, 0.75, 5.58, 11.8, 0.34, "✅ Lab 4B 操作檢核點（填入填空手冊 Lab 4B 自評分數）", size=13, color=C.GREEN, bold=True)
    add_bullets(
        s, 0.75, 5.95, 11.8, 0.85,
        [
            ("格式檢核：", "YAML `name` 為小寫英數與 `-` 且與資料夾同名；`description` 同時寫出「何時用＋何時不用」。"),
            ("安全與規格：", "至少 3 個 Steps、2 條 Guardrails 且明確「不主動寄信／不發文」；熟背 50 個／1 MB／20 附件／10 MB／Mobile ✗。"),
        ],
        size=12.0, color=C.NAVY_TEXT, lead_color=C.GREEN, bullet_char="☑ ", space_after=4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 4B 實機演練｜10 分鐘】請學員打開 labs-assets/Lab4_CustomSkill_SKILL_範本.md。\n"
        "• 透過親手寫一份 YAML frontmatter 與四維區塊，就算沒有付費 Cowork 帳號的 Track A 學員，也會對 Skill Report 的四維 25 分記憶超深刻！",
    )
    p += 1

    # =========================================================================
    # SLIDE 27: Module 4 考前秒殺檢查點 ＋ 午休預告
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 4｜考前秒殺檢查點", "恭喜完成全部 9 小時正式課程！午休後進入衝刺考照", badge="12:00–13:00 午休", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    checks = [
        ("01", "五大預建代理分工", "Analyst（Python 數據）、Researcher（Work IQ＋Web 深度報告）、Writing Coach（潤飾既有草稿）、Prompt Coach（只改提示詞不執行）、Idea Coach（魔鬼代言人）。", C.PRIMARY),
        ("02", "Custom Agent 決策門檻", "嚴格限定特定知識庫（最多 20 個知識來源）＋ 固化團隊 SOP 並規模化分發；左側用 Filter chats by agents 找歷史對話。", C.PURPLE),
        ("03", "Cowork 規格與四大安全機制", "預設關閉、耗 Copilot Credits；Plan → Progress（Input/Output folder & log）→ Results；軟暫停／硬暫停／強制審查閘門／瀏覽器接手（MFA·CAPTCHA·付款）。", C.TEAL),
        ("04", "Custom Skills 必背參數", "/Documents/Cowork/skills/<name>/SKILL.md；會話啟動自動探索；50 個／1 MB／20 附件／10 MB／Mobile 不支援；四維各 25 分靜態評分。", C.AMBER),
        ("05", "治理稽核與 GCC 差異", "繼承權限／DLP／標籤；瀏覽器操作記入 Unified audit log；GCC 執行前顯示完整計畫且無法留 Comments。", C.GREEN),
    ]
    cy = 1.44
    for num, head, body, col in checks:
        add_rect(s, 0.55, cy, 12.23, 0.94, fill=C.WHITE, border=C.BORDER, rounded=True)
        add_rect(s, 0.55, cy, 0.72, 0.94, fill=col, border=None, rounded=False)
        add_textbox(s, 0.55, cy + 0.22, 0.72, 0.50, num, size=18, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s, 1.44, cy + 0.08, 11.15, 0.34, head, size=13.5, color=col, bold=True)
        add_textbox(s, 1.44, cy + 0.44, 11.15, 0.44, body, size=11.8, color=C.NAVY_TEXT)
        cy += 1.06

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M4 收官與午休｜2 分鐘】恭喜大家！全部 4 大領域（Domain 1–4）與 62 格填空都已圓滿走完！\n"
        "• 請學員確認填空手冊「自我檢核」8 項全部打勾，並撕下或翻到最後一頁《考前 1 頁紙》午休吃飯配著看。\n"
        "• 13:00 準時回到教室，15 分鐘速刷 6 大易混淆對照表，隨即進行 45 分鐘全真計時多題型模擬考！",
    )
    p += 1

    return p

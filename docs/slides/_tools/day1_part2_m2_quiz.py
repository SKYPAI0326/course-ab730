#!/usr/bin/env python3
"""Day 1 Slides Part 2: Module 2A/2B (S22-S39) + Day 1 Quiz & Wrap-up (S40-S41)."""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from slide_kit import (
    C,
    SLIDE_W,
    add_arrow,
    add_bullets,
    add_callout,
    add_card,
    add_footer,
    add_header,
    add_oval,
    add_pill,
    add_rect,
    add_section_slide,
    add_styled_table,
    add_textbox,
    add_traffic_light_row,
    blank_slide,
    set_notes,
)

DECK_LABEL = "Exam AB-730 週末 12 小時認證衝刺營｜Day 1：Unit 0 ＋ Module 1 ＋ Module 2"


def build_part2(prs, start_page: int, total_pages: int) -> int:
    """Append slides 22..41 to prs and return next page number."""
    p = start_page

    # =========================================================================
    # SLIDE 22: Module 2 Section Divider
    # =========================================================================
    add_section_slide(
        prs,
        section_tag="MODULE 2｜DOMAIN 2",
        title="提示詞工程、對話治理\n與 Copilot Notebooks",
        subtitle="Part 2A：GCSE 四要素、模型選擇、`/` ContextIQ 與 Prompt Lab（80 min）\nPart 2B：Memory、自訂指令、暫時對話與 Copilot Notebooks（60 min）",
        objectives=[
            "將 10 字模糊指令改寫為 GCSE 四要素俱全的商業提示詞並迭代優化",
            "精準選擇 Auto / Quick response / Think deeper 與 `/` ContextIQ 規則",
            "掌握 Prompt Lab 儲存分享鐵律、Scheduled Prompts 平台限制與安全紅線",
            "破解 Memory、Temporary Chat 與 Copilot Notebooks 四大權限地雷",
        ],
        meta_right=[
            ("官方考科佔比", "20–25%"),
            ("授課與實作總時長", "140 分鐘（2A 80m＋2B 60m）"),
            ("對應實作任務", "Lab 2A 贊助改寫 ＋ Lab 2B 權限診斷"),
        ],
        accent=C.TEAL,
        deck_label=DECK_LABEL,
        page_num=p,
        total_pages=total_pages,
        notes=(
            "【Module 2 開場｜1 分鐘】歡迎下午回到教室！上午我們打通了底層架構與資安（Domain 1），\n"
            "• 下午的 Domain 2 佔 20–25%，包含超實用的提示詞技巧，以及考場最愛考的 Memory、Temporary Chat 與 Copilot Notebooks 陷阱！"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 23: Module 2 開場踩坑情境（小美 & 阿強）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2｜職場踩坑情境", "午休醒腦找碴：小美與阿強總共踩了幾個地雷？", badge="互動診斷｜5 min", kicker_fill=C.AMBER_BG, kicker_color=C.AMBER)

    add_card(
        s, 0.55, 1.48, 5.92, 3.65,
        "💣 案件 A｜法務專員小美的機密 NDA",
        [
            ("情境：", "小美正在處理高度機密的併購案 NDA，怕 AI 把這些敏感資訊記到個人記憶裡。"),
            ("她的做法：", "於是在一般 Copilot 對話框裡打了一句：「拜託你不要記住這次對話！」"),
            ("❓ 找碴：", "這樣打真的能完全隔離個人化記憶與對話紀錄嗎？她應該改用哪個功能？"),
        ],
        accent=C.RED, header_fill=C.RED, body_size=13.2,
    )
    add_card(
        s, 6.86, 1.48, 5.92, 3.65,
        "💣 案件 B｜專案經理阿強的 Notebook 分享",
        [
            ("情境：", "阿強整理好一份 Copilot Notebook，內含專案機密簡報，準備分享給 3 位組員與 1 位「外部合作廠商」。"),
            ("他的以為：", "① 大家都能看到他剛剛問 Copilot 的紀錄；② 外部廠商也能進來一起查資料；③ 沒權限的組員也能看簡報。"),
            ("❓ 找碴：", "阿強一口氣踩了幾個 AB-730 地雷？"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=13.2,
    )

    add_callout(
        s, 0.55, 5.42, 12.23, 1.32,
        "答案預告（共 4 個必考地雷！）",
        "小美應改開「Temporary Chat（暫時對話）」；阿強踩了 3 個雷：① Notebook 對話紀錄彼此私密隔離 ② 不支援外部 Guest 分享 ③ 分享 Notebook 不會繞過原檔案權限！",
        bg=C.AMBER_BG, accent=C.AMBER, size=13.2,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2 破冰｜5 分鐘】下午剛吃飽容易想睡，用這兩個超真實的出包案例喚醒注意力！\n"
        "• 讓學生先猜總共踩了幾個雷，待會 2B 結尾 Lab 2B 會再回來做一次完整的 O/X 檢核。",
    )
    p += 1

    # =========================================================================
    # SLIDE 24: [M2-S01] 高品質商業提示詞四要素（GCSE 四格拼圖）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S01", "高品質商業提示詞四要素（GCSE 四格拼圖）", badge="Domain 2.1｜填空 ㉕")

    gcse = [
        ("G｜Goal（目標）", "你要 Copilot 做什麼具體產出？", "例：「撰寫一封校園商管競賽企業贊助邀請信」\n避免模糊動詞（如「幫我處理一下」）。", C.PRIMARY, 0.55, 1.45),
        ("C｜Context（脈絡）", "背景、角色、受眾與目的為何？", "例：「你是大學商管社團活動長，收件對象是科技業公關主管，去年活動吸引 1,260 人次參與。」", C.TEAL, 6.85, 1.45),
        ("S｜Source（來源）★填空 ㉕", "要根據哪些特定檔案或資料？", "例：「僅根據 `/2025成果報告.docx` 與下方貼上的 3 種贊助方案表，不可自行捏造數據。」", C.PURPLE, 0.55, 3.82),
        ("E｜Expectations（期望格式）", "語氣、字數、版面結構與限制？", "例：「250 字以內、語氣專業誠懇、附 3 方案比較表格、結尾提出 15 分鐘線上會議邀請。」", C.AMBER, 6.85, 3.82),
    ]
    for title, q, ex, col, x, y in gcse:
        add_rect(s, x, y, 5.93, 2.15, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, x, y, 5.93, 0.48, fill=col, border=None, rounded=False)
        add_textbox(s, x + 0.18, y + 0.08, 5.55, 0.34, title, size=14.5, color=C.WHITE, bold=True)
        add_textbox(s, x + 0.18, y + 0.58, 5.55, 0.38, q, size=13, color=col, bold=True)
        add_textbox(s, x + 0.18, y + 1.00, 5.55, 1.04, ex, size=12.5, color=C.NAVY_TEXT, line_spacing=1.28)

    add_callout(
        s, 0.55, 6.16, 12.23, 0.72,
        "口訣記憶",
        "GCSE ＝ Goal（目標）＋ Context（脈絡）＋ Source（來源）＋ Expectations（期望）——缺少 Source 容易幻覺，缺少 Expectations 格式就失控！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S01｜8 分鐘】核對填空手冊第 17 題：㉕ = Source。\n"
        "• 考題常會給一段寫得很差的提示詞（沒有指定參考檔也沒有指定對象與格式），問你如何改進以獲得最精準的商務回覆 → 鎖定補齊 Context + Source + Expectations！",
    )
    p += 1

    # =========================================================================
    # SLIDE 25: [M2-S01 實戰] 爛提示詞 vs. 滿分 GCSE 改造前後對照
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S01 實戰", "改造示範：從 10 字爛提示詞升級為滿分 GCSE", badge="銜接 Lab 2A 實作")

    # Left: Bad prompt
    add_rect(s, 0.55, 1.48, 4.75, 4.15, fill=C.RED_BG, border=C.RED, border_pt=1.5, rounded=True)
    add_rect(s, 0.55, 1.48, 4.75, 0.50, fill=C.RED, border=None, rounded=False)
    add_textbox(s, 0.72, 1.56, 4.40, 0.36, "❌ 第 0 輪：10 字爛提示詞", size=14.5, color=C.WHITE, bold=True)
    add_rect(s, 0.80, 2.22, 4.25, 0.92, fill=C.WHITE, border=C.RED, rounded=True)
    add_textbox(s, 0.92, 2.34, 4.00, 0.68, "「幫我寫一封拉贊助的信」", size=16, color=C.RED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 0.78, 3.32, 4.30, 2.15,
        [
            ("沒有 Context：", "不知道社團名稱、對象與過往成效"),
            ("沒有 Source：", "AI 只好亂編「去年有 5000 人參加」"),
            ("沒有 Expectations：", "長達 800 字、語氣像垃圾廣告信"),
            ("沒有下一步：", "收件主管看完不知道要回覆什麼"),
        ],
        size=12.5, color=C.NAVY_TEXT, lead_color=C.RED, space_after=6,
    )

    add_arrow(s, 5.45, 3.25, 0.45, 0.52, fill=C.GREEN, direction="right")

    # Right: Gold prompt
    add_rect(s, 6.05, 1.48, 6.73, 4.15, fill=C.GREEN_BG, border=C.GREEN, border_pt=1.5, rounded=True)
    add_rect(s, 6.05, 1.48, 6.73, 0.50, fill=C.GREEN, border=None, rounded=False)
    add_textbox(s, 6.22, 1.56, 6.40, 0.36, "✅ 第 1 輪：滿分 GCSE 提示詞結構", size=14.5, color=C.WHITE, bold=True)
    add_bullets(
        s, 6.25, 2.12, 6.35, 3.38,
        [
            ("[Goal] ", "請撰寫一封 2026 校園商管創新競賽的企業贊助邀請 Email。"),
            ("[Context] ", "我是大學商管社團活動長，寄給台灣科技業公關主管，希望展現品牌曝光與校園人才接觸價值。"),
            ("[Source] ", "嚴格依據以下去年數據（1,260 人次／24 隊／48,000 社群觸及／滿意度 4.6 分）與 3 種贊助方案表，不可虛構數字。"),
            ("[Expectations] ", "正文 ≤ 250 字（不含表格）、專業誠懇、內含 3 方案比較表，結尾提出 15 分鐘線上會議邀請。"),
        ],
        size=12.6, color=C.NAVY_TEXT, lead_color=C.GREEN, bullet_char="▸ ", space_after=7,
    )

    add_callout(
        s, 0.55, 5.86, 12.23, 0.96,
        "檢視標準",
        "滿分提示詞的核心不是「寫得越長越好」，而是「把邊界講清楚」：有真實數據來源、有明確字數格式、有清晰行動呼籲（CTA）！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S01 範例｜6 分鐘】這組數字（1,260 人次、24 隊、48,000 觸及、4.6 分）直接對齊 Lab 2A 素材檔！\n"
        "• 帶學員看一遍，讓大家在待會 Lab 2A 動手做時能馬上有感比較第 0 輪 vs. 第 1 輪的巨大品質差距。",
    )
    p += 1

    # =========================================================================
    # SLIDE 26: [M2-S02] 模型選擇策略（Model Selection 儀表板）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S02 · 決策儀表板", "2026 新考點：模型選擇策略（Model Selection）", badge="填空 ㉖ ㉗｜速度 vs. 深度")

    modes = [
        (
            "Auto（預設自動路由）",
            "⚡ 智慧判斷",
            C.PRIMARY,
            [
                ("運作方式：", "系統自動偵測問題複雜度，在快速回應與深度推理之間切換。"),
                ("適用時機：", "日常多數一般查詢、不確定該選哪種模式時的預設首選。"),
            ],
        ),
        (
            "Quick response（快速回應）",
            "🚀 低延遲優先",
            C.TEAL,
            [
                ("運作方式：", "優先追求秒級回覆速度，精簡推理步驟。"),
                ("適用時機：", "快速查定義、翻譯短句、潤飾簡短 Email、改寫單段文字。"),
            ],
        ),
        (
            "Think deeper（深度思考）",
            "🧠 多步驟推理",
            C.PURPLE,
            [
                ("運作方式：", "投入較長思考時間進行多步驟拆解、邏輯驗證與權衡分析。"),
                ("適用時機：", "複雜策略比較、跨多份文件因果分析、高難度商業方案規劃。"),
            ],
        ),
    ]
    mx = 0.55
    for title, pill, col, items in modes:
        add_rect(s, mx, 1.45, 3.88, 3.85, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, mx, 1.45, 3.88, 0.52, fill=col, border=None, rounded=False)
        add_textbox(s, mx + 0.14, 1.53, 3.60, 0.36, title, size=14, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_pill(s, mx + 1.05, 2.12, 1.78, 0.34, pill, fill=C.SLATE_BG, text_color=col, size=11)
        add_bullets(s, mx + 0.16, 2.62, 3.56, 2.52, items, size=12.6, color=C.NAVY_TEXT, lead_color=col, space_after=8)
        mx += 4.17

    add_callout(
        s, 0.55, 5.56, 12.23, 1.24,
        "必考第三方模型條款（填空 ㉗）",
        "企業若經管理員核准啟用第三方模型（如 Anthropic Claude），使用者在 Copilot 中切換使用 Claude 時，依然受「完全相同的 EDP 企業資料保護」約束——資料絕不用於訓練基礎模型！",
        bg=C.GREEN_BG, accent=C.GREEN, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S02｜8 分鐘】核對填空手冊第 18 題：㉖ deeper、㉗ EDP。\n"
        "• 考題常問：「想快速潤飾一封 3 行信件該選？」→ Quick response；「要做跨季財務風險多步驟策略分析？」→ Think deeper；「切換到管理員核准的 Claude 後資料會不會喪失 EDP？」→ 不會，享相同 EDP！",
    )
    p += 1

    # =========================================================================
    # SLIDE 27: [M2-S03] `/`（ContextIQ）精準資源參照與三大紅燈限制
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S03", "`/`（ContextIQ）精準資源參照與三大紅燈限制", badge="填空 ㉘ ㉙｜實作必會")

    # Left: What `/` can reference
    add_rect(s, 0.55, 1.45, 5.45, 4.15, fill=C.WHITE, border=C.PRIMARY, border_pt=1.5, rounded=True)
    add_rect(s, 0.55, 1.45, 5.45, 0.52, fill=C.PRIMARY, border=None, rounded=False)
    add_textbox(s, 0.72, 1.53, 5.10, 0.36, "輸入 `/` 彈出選單：精準鎖定 5 類工作資源", size=14, color=C.WHITE, bold=True)

    res_items = [
        ("📄 檔案（Files）", "Word、Excel、PowerPoint、PDF（須存於雲端）"),
        ("✉️ 郵件（Emails）", "特定往來信件串或主管寄來的指示信"),
        ("📅 會議（Meetings）", "已排程會議紀錄、轉錄與摘要"),
        ("👤 人員（People）", "與特定同事相關的往來協作與文件"),
        ("💬 Teams 訊息", "指定頻道或聊天室中的專案討論"),
    ]
    ry = 2.15
    for k, v in res_items:
        add_pill(s, 0.75, ry, 1.78, 0.38, k, fill=C.PRIMARY_LIGHT, text_color=C.PRIMARY, size=11)
        add_textbox(s, 2.66, ry + 0.03, 3.15, 0.38, v, size=12, color=C.NAVY_TEXT, valign=MSO_ANCHOR.MIDDLE)
        ry += 0.65

    # Right: 3 Red Restrictions
    add_card(
        s, 6.28, 1.45, 6.50, 1.28,
        "🔴 限制 1｜必須存於 OneDrive 或 SharePoint（填空 ㉘）",
        "只存在筆電桌面、本機硬碟且「尚未同步到雲端」的檔案，輸入 `/` 絕對搜不到！",
        accent=C.RED, fill=C.RED_BG, top_bar=False, title_size=13.5, body_size=12.4,
    )
    add_card(
        s, 6.28, 2.88, 6.50, 1.28,
        "🔴 限制 2｜加密或無讀取權限的檔案不會出現",
        "受密碼加密保護，或你在 Microsoft Graph 裡沒有讀取權限的檔案，ContextIQ 會自動隱藏。",
        accent=C.RED, fill=C.RED_BG, top_bar=False, title_size=13.5, body_size=12.4,
    )
    add_card(
        s, 6.28, 4.31, 6.50, 1.28,
        "🟡 限制 3｜只需聚焦少數特定檔案？（填空 ㉙）",
        "除了用 `/` 逐一指定，若長期只圍繞 3–8 份專案文件反覆追問，改開「Copilot Notebook」更乾淨！",
        accent=C.AMBER, fill=C.AMBER_BG, top_bar=False, title_size=13.5, body_size=12.4,
    )

    add_callout(
        s, 0.55, 5.82, 12.23, 0.98,
        "排錯速查",
        "同學問：「我剛剛輸入 `/` 卻找不到剛下載的報表！」→ 99% 是因為它還躺在電腦的「下載（Downloads）」資料夾，請先拖進 OneDrive 再試！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S03｜8 分鐘】核對填空手冊第 19 題：㉘ SharePoint、㉙ Notebook。\n"
        "• 提醒大家：ContextIQ（`/`）需要跨組織企業資料存取能力，所以是付費授權（Track B）的招牌功能。",
    )
    p += 1

    # =========================================================================
    # SLIDE 28: [M2-S04] Prompt Lab 生命週期流程圖
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S04 · 流程循環圖", "Prompt Lab 提示詞生命週期與分享權限陷阱", badge="填空 ㉚｜考點補齊")

    # 4-step lifecycle pipeline
    loop_steps = [
        ("1. Explore 探索", "依職務角色瀏覽\n微軟官方精選與\n組織共享提示詞", C.PRIMARY),
        ("2. Save 儲存 ★", "滑鼠懸停點書籤圖示\n存入個人專屬\nYour saved prompts", C.TEAL),
        ("3. Edit & Reuse", "一鍵代入對話框\n替換 `/` 參考來源\n套用新任務再執行", C.PURPLE),
        ("4. Share 分享 ★", "點擊 Copy 複製連結\n貼到 Teams / OneNote\n分享給團隊同事", C.GREEN),
    ]
    lx = 0.55
    for idx, (st, desc, col) in enumerate(loop_steps):
        add_rect(s, lx, 1.52, 2.75, 2.48, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, lx, 1.52, 2.75, 0.52, fill=col, border=None, rounded=False)
        add_textbox(s, lx + 0.10, 1.60, 2.55, 0.36, st, size=14, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, lx + 0.14, 2.18, 2.47, 1.68, desc, size=12.6, color=C.NAVY_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.32)
        if idx < 3:
            add_arrow(s, lx + 2.82, 2.54, 0.28, 0.36, fill=col, direction="right")
        lx += 3.16

    # 2 High-frequency traps below
    add_card(
        s, 0.55, 4.30, 5.92, 2.42,
        "🎯 考點 1｜Save prompt 存在哪裡？",
        [
            ("歸檔位置：", "點選書籤圖示儲存後，預設放在個人專屬的 `Your saved prompts`（僅自己可見）。"),
            ("好處：", "每週例行報告不用重打 200 字提示詞，直接叫出微調即可。"),
        ],
        accent=C.TEAL, body_size=12.8,
    )
    add_card(
        s, 6.86, 4.30, 5.92, 2.42,
        "🔴 考點 2｜分享提示詞會不會外洩我的檔案？",
        [
            ("絕對不會！", "點 Copy 分享提示詞，只會分享「純文字指令範本」。"),
            ("權限隔離：", "同事點開執行時，系統只會存取「同事自己有權限的資料」，絕不會看到你的機密檔！"),
        ],
        accent=C.RED, fill=C.RED_BG, body_size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S04｜8 分鐘】核對填空手冊第 20 題：㉚ = Save。\n"
        "• 考題最愛考：「小明把一個包含機密專案檔查詢指令的提示詞分享給新同事，新同事執行後會看到小明的機密資料嗎？」→ 絕對不會！只分享文字範本，資料仍嚴守接收者的 Graph 權限。",
    )
    p += 1

    # =========================================================================
    # SLIDE 29: [M2-S05] 排程提示詞（Scheduled Prompts）規則與紅綠燈
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S05 · 紅綠燈檢查", "排程提示詞（Scheduled Prompts）規則與三大紅線", badge="填空 ㉛｜不含 Mobile！")

    # Top flow bar
    add_rect(s, 0.55, 1.42, 12.23, 0.92, fill=C.BG_DARK, border=None, rounded=True)
    add_textbox(
        s, 0.80, 1.54, 11.73, 0.68,
        "操作入口：左側欄 Task icon → Scheduled 分頁（支援 Run now / Edit Schedule / Pause / Delete）\n"
        "結果查看：定時執行完畢後，自動出現在左側 Chats 清單，並標示「粗體＋排程圖示」",
        size=12.8, color=C.WHITE, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
    )

    add_traffic_light_row(
        s, 0.55, 2.54, 12.23, 1.32, "green",
        "🟢 綠燈｜正確用法",
        [
            "在 Web 版或 Desktop 桌面版設定「每週一 08:30 自動彙整本週重要信件與待辦草稿」",
            "隨時進入 Scheduled 分頁手動按 Run now 測試、修改週期、暫停或刪除排程",
        ],
    )
    add_traffic_light_row(
        s, 0.55, 4.02, 12.23, 1.32, "amber",
        "🟡 黃燈｜必要前提",
        [
            "必須具備 Microsoft 365 Copilot 付費授權（Entra ID 免費版不支援）",
            "屬個人自動化排程任務，僅限組織內部帳號，不支援外部訪客（Guest）",
        ],
    )
    add_traffic_light_row(
        s, 0.55, 5.50, 12.23, 1.32, "red",
        "🔴 紅燈｜兩大絕對禁止",
        [
            "不支援 Mobile 行動版 App 建立與管理（僅限 Web 與 Desktop 版！）",
            "僅能自動「草擬／摘要」，絕對不可在無人工核准下「自動對外寄出 Email」！",
        ],
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S05｜8 分鐘】核對填空手冊第 21 題：㉛ = Web。\n"
        "• 記住超好考的兩句話：「Web/Desktop only（不含 Mobile）」＋「可草擬，不可無核准自動寄外信」。\n"
        "• Lab 2B 第 2 題就會直接考這個 Mobile 陷阱！",
    )
    p += 1

    # =========================================================================
    # SLIDE 30: [M2-S06] 四大高階迭代優化技巧（Prompt Refinement）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2A｜S06", "別把所有需求塞在第一句：四大高階迭代優化技巧", badge="先大綱 → 再數據 → 後潤飾")

    tips = [
        ("1. 任務拆解（多輪漸進）", "不要一次要 AI 寫完整本 20 頁企劃！改成：\n第 1 輪出大綱 → 第 2 輪補數據 → 第 3 輪修語氣。", C.PRIMARY),
        ("2. 格式約束（Format Constraints）", "明確限定輸出結構：Markdown 表格、字數上限（≤250 字）、必含欄位、禁用誇張行銷詞。", C.TEAL),
        ("3. Few-shot 範例引導", "貼上 1–2 個「你最滿意的過去主旨或段落範例」，讓 Copilot 精準模仿風格與口吻。", C.PURPLE),
        ("4. 切換深度推理＋Prompt Coach", "複雜分析切至 Think deeper；若寫不出好指令，召喚預建代理 Prompt Coach 幫你改寫結構！", C.AMBER),
    ]
    positions = [(0.55, 1.45), (6.85, 1.45), (0.55, 3.68), (6.85, 3.68)]
    for (title, body, col), (x, y) in zip(tips, positions):
        add_card(s, x, y, 5.93, 2.02, title, body, accent=col, header_fill=col, body_size=13)

    # Bottom 3-round progression strip
    add_rect(s, 0.55, 5.92, 12.23, 0.90, fill=C.SLATE_BG, border=C.BORDER, rounded=True)
    pills = [
        ("第 1 輪｜先定大綱架構", C.PRIMARY, 0.78),
        ("第 2 輪｜填入真實數據來源", C.TEAL, 4.65),
        ("第 3 輪｜Few-shot 語氣潤飾", C.PURPLE, 8.75),
    ]
    for idx, (txt, col, px) in enumerate(pills):
        add_pill(s, px, 6.13, 3.25, 0.48, txt, fill=col, text_color=C.WHITE, size=12.5)
        if idx < 2:
            add_arrow(s, px + 3.40, 6.22, 0.34, 0.30, fill=C.NAVY_TEXT, direction="right")

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S06｜7 分鐘】提醒學生：考試若出現「第一次回答太籠統或語氣太生硬，下一步該做什麼？」\n"
        "• 正解永遠是「透過多輪對話補充限制條件／Few-shot 範例迭代優化（Refine prompts）」，而不是放棄重開或直接寄出！",
    )
    p += 1

    # =========================================================================
    # SLIDE 31: Lab 2A 商務提示詞改寫與迭代競賽
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 2A｜實作競賽", "商務提示詞 GCSE 改寫與迭代競賽（20 分鐘）", badge="素材：labs-assets/Lab2", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_card(
        s, 0.55, 1.42, 7.15, 3.82,
        "Track A（免費版 Copilot Chat 直接完成｜三輪迭代）",
        [
            ("第 0 輪｜體驗爛指令：", "輸入「幫我寫一封拉贊助的信」，在改寫單記下 4 個缺點。"),
            ("第 1 輪｜GCSE 滿分改寫：", "貼入素材 Part A 數據（1,260 人次／24 隊／48,000 觸及／4.6 分）與 3 方案表，要求 ≤ 250 字、專業誠懇、附比較表與 15 分鐘會談邀請。"),
            ("第 2 輪｜Few-shot 潤飾：", "加入格式約束與 2 個範例主旨，微調為適合「台灣科技業公關主管」閱讀的語氣。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.6,
    )

    add_card(
        s, 7.95, 1.42, 4.83, 1.92,
        "Track B（付費授權加碼）",
        [
            ("`/` 掛載：", "將素材存至 OneDrive 用 `/` 參照，比對 Quick vs. Think deeper。"),
            ("Save & Copy：", "點書籤存入 Your saved prompts 並 Copy 分享給組員。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.2,
    )
    add_card(
        s, 7.95, 3.50, 4.83, 3.28,
        "✅ 迭代驗收檢核點",
        [
            "所有數據皆出自 Part A，零幻覺編造",
            "正文 ≤ 250 字（不含表格）且含 3 方案表",
            "結尾有明確下一步（15 分鐘會談邀請）",
            "能口頭說明「分享提示詞 ≠ 分享檔案權限」",
            "在填空手冊 Lab 2A 記下你的最終字數",
        ],
        accent=C.GREEN, body_size=12.2,
    )

    add_callout(
        s, 0.55, 5.42, 7.15, 1.36,
        "📁 素材檔案與休息預告",
        "請開啟 labs-assets/Lab2_社團贊助提案素材與爛提示詞改寫單.md\n完成後於 14:20–14:30 課間休息 10 分鐘，14:30 進入 Module 2B！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.5,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 2A｜20 分鐘】讓學生實際跑完第 0 輪 → 第 1 輪 → 第 2 輪，並請 1–2 位同學投影分享第 0 輪與第 2 輪的落差。\n"
        "• 14:20–14:30 宣布課間休息 10 分鐘，14:30 準時切入 Module 2B（Memory / Temporary Chat / Notebooks）。",
    )
    p += 1

    # =========================================================================
    # SLIDE 32: [M2-S07] Memory vs. Custom Instructions vs. Temporary Chat
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2B｜S07 · 易混淆對照五", "Memory vs. Custom Instructions vs. Temporary Chat", badge="填空 ㉜–㉞｜4 大超狠考點", kicker_fill=C.PURPLE_LIGHT, kicker_color=C.PURPLE)

    headers = ["比較維度", "Copilot Memory（記憶）", "Custom Instructions（自訂指令）", "Temporary Chat（暫時對話）"]
    rows = [
        ["觸發與作用", "明確表達記憶意圖（如「請記住我偏好條列式」）時寫入長期偏好", "全域預設準則（如「一律用繁中、先講結論」），套用於後續一般對話", "開啟隔離對話視窗，不寫入 Memory，也不用於個人化推斷"],
        ["管理入口", "Settings > Personalization（可檢視／單筆刪除）", "Settings > Personalization", "於對話介面切換開啟 Temporary Chat"],
        ["🔴 適用 Agents 嗎？", "❌ 不適用於 Agents！（填空 ㉜）", "❌ 不適用於 Agents！（填空 ㉜）", "專供一般一次性敏感對話草擬"],
        ["⚠️ 必考保留／恢復規則", "關閉「對話紀錄與工作洞察」會刪推斷記憶，但 30 天內重開可恢復（填空 ㉝）", "修改後即時影響後續一般對話，不溯及既有舊對話", "IT 管理員於法定保留期間（Retention）內仍可依合規稽核存取！"],
    ]
    add_styled_table(s, 0.55, 1.42, 12.23, 4.30, headers, rows, col_widths=[2.2, 3.4, 3.3, 3.3], font_size=11.8, header_size=12.4)

    add_callout(
        s, 0.55, 5.90, 12.23, 0.92,
        "4 大超狠考點一次背",
        "① Memory & 自訂指令「都不適用 Agents」 ② 關閉工作洞察後「30 天內重開可恢復」 ③ 敏感草稿用「Temporary Chat」 ④ IT 於法定保留期間仍可稽核！",
        bg=C.RED_BG, accent=C.RED, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S07｜12 分鐘】核對填空手冊第 22–24 題：㉜ Agents、㉝ 30、㉞ Temporary。\n"
        "• 對應知識庫 07 對照五。特別強調：很多考生誤以為開 Temporary Chat 連公司法務／IT 都查不到 → 錯！企業合規 Retention policy 仍凌駕於前端介面！",
    )
    p += 1

    # =========================================================================
    # SLIDE 33: [M2-S08] 對話治理：Find / Rename / Delete
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2B｜S08", "對話治理：Find / Rename / Delete 與企業合規保留", badge="Domain 2.2｜考點補齊")

    actions = [
        (
            "🔍 Find chat（搜尋舊對話）",
            C.PRIMARY,
            [
                ("用途：", "在左側歷史對話清單透過關鍵字快速找回先前專案討論，無需重複上傳或重打脈絡。"),
                ("進階技巧：", "搭配「依代理篩選（Filter chats by agents）」更快定位 Researcher / Analyst 對話（Day 2 詳談）。"),
            ],
        ),
        (
            "✏️ Rename chat（重新命名）",
            C.TEAL,
            [
                ("用途：", "把系統自動生成的模糊標題（如「幫我摘要檔案」），改成「2026Q2_科技業贊助提案」。"),
                ("實務習慣：", "對重要專案對話立刻改名，讓 Find 搜尋效率提升 5 倍！"),
            ],
        ),
        (
            "🗑️ Delete chat（刪除對話）",
            C.RED,
            [
                ("用途：", "將不再需要或已過期的對話從「個人左側清單」移除，保持工作版面清爽。"),
                ("🔴 合規紅線：", "刪除對話 ≠ 清除企業法定合規保留紀錄（Purview Retention / Unified audit log）！"),
            ],
        ),
    ]
    ax = 0.55
    for title, col, items in actions:
        add_card(s, ax, 1.48, 3.88, 3.92, title, items, accent=col, header_fill=col, title_size=13.8, body_size=12.6)
        ax += 4.17

    add_callout(
        s, 0.55, 5.66, 12.23, 1.12,
        "合規觀念串聯（Temporary Chat ＋ Delete Chat 共通鐵律）",
        "不論是「使用 Temporary Chat」或「手動 Delete 舊對話」，都只是管理「個人介面可見性與個人化記憶」；在企業環境中，IT 管理員仍可依 Purview 法定資料保留政策進行合規稽核！",
        bg=C.AMBER_BG, accent=C.AMBER, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S08｜7 分鐘】對應 Domain 2.2 細項「Find / Delete / Rename chat」。\n"
        "• 考題常問：「員工刪除 Copilot 對話後，法務在法定保留期內是否完全無法稽核？」→ 錯！刪除對話不代表繞過企業 Retention 政策。",
    )
    p += 1

    # =========================================================================
    # SLIDE 34: [M2-S09] Copilot Notebooks 核心機制（圖書館 vs. 書房比喻）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2B｜S09 · 核心架構", "Copilot Notebooks：從「全公司圖書館」搬進「專案專屬書房」", badge="填空 ㉟｜Scoped Grounding")

    # Left vs Right Metaphor
    add_card(
        s, 0.55, 1.45, 5.80, 2.75,
        "🏛️ 一般 Copilot Chat ＝ 全公司大圖書館",
        [
            ("接地方式：", "橫跨整個 Work IQ（信件、會議、Teams、SharePoint）廣泛檢索。"),
            ("痛點：", "專案進行到一半，有時會撈到去年舊版本信件或其他部門的雜訊！"),
        ],
        accent=C.MUTED, header_fill=C.NAVY_TEXT, body_size=12.8,
    )
    add_card(
        s, 6.98, 1.45, 5.80, 2.75,
        "📚 Copilot Notebook ＝ 專案專屬書房",
        [
            ("接地方式：", "Scoped Grounding！「嚴格限定」只根據放進這本 Notebook 的參考資料（References）與頁面回答！"),
            ("底層儲存：", "存於使用者擁有的 SharePoint Embedded 容器（填空 ㉟；管理中心顯示為 Loop）。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, title_size=14, body_size=12.6,
    )
    add_arrow(s, 6.42, 2.60, 0.48, 0.44, fill=C.PRIMARY, direction="right")

    # Bottom: Standard vs Advanced Sources
    add_card(
        s, 0.55, 4.42, 5.92, 2.38,
        "標準來源（Standard Sources）",
        [
            ("支援格式：", "Word / Excel / PowerPoint / PDF、Copilot Pages、圖片、音訊檔與公開外部 URL。"),
            ("用途：", "把單一專案所需背景資料一次集中管理。"),
        ],
        accent=C.TEAL, body_size=12.6,
    )
    add_card(
        s, 6.86, 4.42, 5.92, 2.38,
        "進階來源（Advanced Sources｜需付費授權）",
        [
            ("支援格式：", "Teams 頻道與聊天、SharePoint 網站／資料夾、OneDrive 內部連結與內部 URL。"),
            ("提醒：", "存取進階來源仍須具備 M365 Copilot 付費授權與原檔案權限。"),
        ],
        accent=C.PURPLE, body_size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S09｜10 分鐘】核對填空手冊第 25 題：㉟ = Embedded（SharePoint Embedded 容器，在管理中心顯示為 Loop）。\n"
        "• 考題關鍵字：只要看到「想將 AI 回答嚴格限定在特定幾份專案文件、排除其他無關信件雜訊」→ 首選 Copilot Notebooks（Scoped Grounding）！",
    )
    p += 1

    # =========================================================================
    # SLIDE 35: [M2-S10] Copilot Notebooks 四大權限陷阱紅牌警示卡
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2B｜S10 · 紅牌警示", "Copilot Notebooks 四大權限陷阱（考前必背！）", badge="填空 ㊱–㊳｜必考紅牌", kicker_fill=C.RED_BG, kicker_color=C.RED)

    red_cards = [
        ("🟥 紅牌 1｜對話紀錄彼此「私密隔離」", "填空 ㊱：分享 Notebook 給同事後，大家共用同一組參考資料，但「每個人問 Copilot 的對話歷史完全私密」，彼此看不到！", 0.55, 1.48),
        ("🟥 紅牌 2｜絕不繞過「原檔案權限」", "把機密檔加進 Notebook 並分享 Notebook，不會自動幫同事開權限！原本無權看該檔的組員依然讀不到內容。", 6.85, 1.48),
        ("🟥 紅牌 3｜OneNote 必須分享「整本筆記本」", "填空 ㊲：若 Notebook 參考了 OneNote 內容，只分享單一 OneNote 頁面給同事不夠，必須分享「整個 OneNote 筆記本」！", 0.55, 3.74),
        ("🟥 紅牌 4｜嚴格「不支援外部訪客（Guest）」", "填空 ㊳：Copilot Notebook 嚴格僅限「組織內部成員」協作，不能分享給外部廠商或跨租戶訪客！", 6.85, 3.74),
    ]
    for title, body, x, y in red_cards:
        add_card(s, x, y, 5.93, 2.02, title, body, accent=C.RED, fill=C.RED_BG, header_fill=C.RED, body_size=13)

    add_callout(
        s, 0.55, 5.98, 12.23, 0.86,
        "必比對特例：那要跟外部廠商共編怎麼辦？",
        "單一「Copilot Page」基於 Loop 元件，支援透過跨租戶訪客權限分享給外部人員；但「Copilot Notebook」絕對不行！（下一頁完整對決！）",
        bg=C.GREEN_BG, accent=C.GREEN, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2-S10｜10 分鐘】核對填空手冊第 26 題：㊱ 私密、㊲ 整本筆記本、㊳ 訪客（Guest）。\n"
        "• 這四張紅牌幾乎每年必考 2–3 題，請全班一起朗誦一遍：「私密對話、繼承權限、OneNote 整本、無外部訪客！」",
    )
    p += 1

    # =========================================================================
    # SLIDE 36: 易混淆決策對決（對照一）Pages vs. Notebooks vs. Scheduled Prompts
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2B｜易混淆對照一", "三神器終極對決：Pages vs. Notebooks vs. Scheduled Prompts", badge="對齊知識庫 07 對照一")

    headers = ["比較維度", "Copilot Pages（共用畫布）", "Copilot Notebooks（專案書房）", "Scheduled Prompts（定時鬧鐘）"]
    rows = [
        ["一句話比喻", "基於 Microsoft Loop 元件的「即時多人共編動態畫布」", "專案專屬「受控知識工作區（Scoped Grounding）」", "依固定時間週期「自動定時執行之提示詞任務」"],
        ["接地範圍", "承接該次 Chat 內容，於頁面內持續 Ask Copilot 擴充", "嚴格限定於筆記本內參考資料與頁面，排除全租戶雜訊", "依設定之 Work IQ / 網頁範圍執行，結果見左側 Chats（粗體排程圖示）"],
        ["協作與隱私", "分享連結後，團隊可即時同步編輯同一份畫布並留言", "參考資料共享，但每位成員的 Copilot 對話紀錄彼此私密", "個人自動化排程（Task icon → Scheduled）；不可無核准自動寄外信"],
        ["外部訪客 Guest", "🟢 支援（單一 Page 可透過 Loop 跨租戶外部協作）", "🔴 不支援（僅限組織內部成員）", "🔴 不支援（僅限付費組織內部帳號；不含 Mobile）"],
    ]
    add_styled_table(s, 0.55, 1.45, 12.23, 4.42, headers, rows, col_widths=[2.1, 3.4, 3.4, 3.3], font_size=11.8, header_size=12.4)

    add_callout(
        s, 0.55, 6.04, 12.23, 0.80,
        "1 秒口訣",
        "要多人（含外部廠商）即時共編草稿 → Pages ｜ 要把參考資料鎖在書房裡問 → Notebooks ｜ 要每週一早上自動整理草稿 → Scheduled Prompts！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2 易混淆對決｜6 分鐘】這是六大易混淆矩陣的第一張王牌（對照一）！\n"
        "• 明天下午考前衝刺會把六張對照表全部串起來總複習，今天先把對照一（Pages/Notebooks/Scheduled）與對照五（Memory/Custom Instructions/Temporary Chat）徹底吃透。",
    )
    p += 1

    # =========================================================================
    # SLIDE 37: Lab 2B O/X 權限與隱私診斷挑戰
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 2B｜權限診斷", "Memory / Notebook 權限與隱私 O/X 診斷挑戰（15 分鐘）", badge="雙軌共通｜請判斷 O 或 X", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_textbox(
        s, 0.55, 1.35, 12.23, 0.40,
        "請小組判斷以下 4 個敘述為 正確（O）或 錯誤（X）；若為錯誤，請寫出正確規則（模擬考場 Yes/No 是非題組手感）：",
        size=13.5, color=C.NAVY_TEXT, bold=True,
    )

    ox_qs = [
        ("題目 1", "在 Settings > Personalization 設定好「一律用繁體中文條列回答」的自訂指令後，開啟 Researcher 或 Analyst 代理也會自動套用該規則。", C.PRIMARY),
        ("題目 2", "在行動版（Mobile）Copilot App 中可以隨時建立並管理每週一早上執行的 Scheduled Prompts（排程提示詞）。", C.TEAL),
        ("題目 3", "將 Copilot Notebook 分享給同部門同事後，對方除了看到參考文件，也能看到我先前在該筆記本中的提問歷史紀錄。", C.PURPLE),
        ("題目 4", "若專案筆記本需要引入某份 OneNote 頁面，只分享該「單一 OneNote 頁面」給同事即可讓對方讀取。", C.AMBER),
    ]
    oy = 1.88
    for tag, q_txt, col in ox_qs:
        add_rect(s, 0.55, oy, 12.23, 1.02, fill=C.WHITE, border=col, border_pt=1.3, rounded=True)
        add_pill(s, 0.75, oy + 0.31, 1.25, 0.40, tag, fill=col, text_color=C.WHITE, size=11.5)
        add_textbox(s, 2.18, oy + 0.12, 8.85, 0.78, q_txt, size=13, color=C.NAVY_TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        add_pill(s, 11.20, oy + 0.31, 1.35, 0.40, "O  /  X", fill=C.SLATE_BG, text_color=C.NAVY_TEXT, size=12)
        oy += 1.15

    add_callout(
        s, 0.55, 6.50, 12.23, 0.46,
        "計時 10 分鐘作答＋5 分鐘對答",
        "注意：微軟考場的 Yes/No 題組就是這種長相！務必逐句抓出關鍵字再判斷。",
        bg=C.SLATE_BG, accent=C.NAVY_TEXT, size=12,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 2B｜15 分鐘】刻意讓 4 題全都是考場高頻陷阱（答案全 X），訓練學生不要盲目猜「應該有一半 O、一半 X」！\n"
        "• 提醒大家：微軟官方 Yes/No 題組常常出現 3 題全 No 或全 Yes，絕對只能靠規則判斷，不可用猜測比例作答。",
    )
    p += 1

    # =========================================================================
    # SLIDE 38: Lab 2B 解答揭曉 + 小美與阿強總解析
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 2B｜解答揭曉", "Lab 2B 解答：4 題全 X 拆雷＋開場案例總復盤", badge="切勿用比例猜 Yes/No！", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    headers = ["題號", "答案", "錯誤陷阱點", "AB-730 正確鐵律"]
    rows = [
        ["題目 1", "❌ 錯誤 (X)", "以為自訂指令套用於所有 Agents", "Memory 與 Custom Instructions 目前皆「不適用於 Agents」！"],
        ["題目 2", "❌ 錯誤 (X)", "以為行動版可管排程提示詞", "Scheduled Prompts 僅限「Web 與 Desktop 版」，不含 Mobile！"],
        ["題目 3", "❌ 錯誤 (X)", "以為 Notebook 會共享提問歷史", "Notebook 僅共享參考資料，每位成員的對話紀錄「彼此私密隔離」！"],
        ["題目 4", "❌ 錯誤 (X)", "以為只分享單一 OneNote 頁面即可", "引用 OneNote 時必須分享「整個 OneNote 筆記本」！"],
    ]
    add_styled_table(s, 0.55, 1.45, 12.23, 3.82, headers, rows, col_widths=[1.1, 1.6, 3.6, 5.9], font_size=12.2, header_size=12.8)

    add_callout(
        s, 0.55, 5.52, 12.23, 1.30,
        "回顧開場故事｜小美 & 阿強 4 雷全解",
        "• 法務小美：不該只在一般對話說「別記住」，應改開「Temporary Chat（暫時對話）」隔離記憶（同時知道 IT 在保留期間內仍可稽核）。\n"
        "• PM 阿強：① Notebook 對話私密別人看不到 ② Notebook 不支援外部廠商（Guest）③ 不會繞過原始檔案權限！",
        bg=C.GREEN_BG, accent=C.GREEN, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 2B 對答｜5 分鐘】全班對完 4 題全 X 後，順便強化一個考場心態：\n"
        "• 真實考試的 Yes/No 題組完全可能 3 題全 No，相信你背過的規則，不要被心理預期騙走分數！",
    )
    p += 1

    # =========================================================================
    # SLIDE 39: Module 2 考前秒殺檢查點
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 2｜單元總收斂", "Module 2 考前秒殺檢查點（對應填空 ㉕–㊳）", badge="小測前最後快掃", kicker_fill=C.TEAL_LIGHT, kicker_color=C.TEAL)

    checks = [
        ("01｜提示詞與模型", "GCSE＝Goal / Context / Source / Expectations；模型選 Auto / Quick / Think deeper（核准之 Claude 同受 EDP）；`/` 限雲端＋有權限＋未加密。", C.PRIMARY),
        ("02｜Prompt Lab & 排程", "Explore → Save（存個人 Your saved prompts）→ Share（只分享文字範本不外洩檔案）；Scheduled Prompts 限 Web/Desktop、不含 Mobile、不可無核准自動寄外信。", C.TEAL),
        ("03｜記憶與暫時對話", "Memory & 自訂指令皆「不適用 Agents」；關閉對話洞察後 30 天內重開可恢復；敏感草稿用 Temporary Chat，但 IT 在保留期間內仍可稽核（刪對話亦同）。", C.PURPLE),
        ("04｜Pages vs. Notebooks", "Notebook 存於 SharePoint Embedded（管理中心稱 Loop）：對話私密、繼承原檔權限、OneNote 須分享整本、無外部 Guest；單一 Page 透過 Loop 可支援外部訪客。", C.AMBER),
    ]
    cy = 1.44
    for badge_t, content, col in checks:
        add_rect(s, 0.55, cy, 12.23, 1.18, fill=C.WHITE, border=col, border_pt=1.3, rounded=True)
        add_rect(s, 0.55, cy, 0.14, 1.18, fill=col, border=None, rounded=False)
        add_pill(s, 0.85, cy + 0.39, 2.65, 0.40, badge_t, fill=col, text_color=C.WHITE, size=11.5)
        add_textbox(s, 3.68, cy + 0.08, 8.90, 1.02, content, size=12.8, color=C.NAVY_TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        cy += 1.33

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M2 收尾｜3 分鐘】請學員檢查填空手冊 M2 區（㉕–㊳）是否已全部填滿。\n"
        "• 接著進入 15:30–16:00 的 Day 1 階段檢核小測（Domain 1 & 2），用實戰驗證今天的吸收度！",
    )
    p += 1

    # =========================================================================
    # SLIDE 40: Day 1 階段檢核小測（15 題 / 12 分鐘）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "DAY 1｜階段檢核小測", "15:30–16:00｜Domain 1 & 2 限時小測與精講", badge="15 題 / 12 分鐘｜達標 ≥ 75%", kicker_fill=C.PRIMARY_LIGHT, kicker_color=C.PRIMARY)

    # Left: Steps to run web quiz
    add_card(
        s, 0.55, 1.48, 6.25, 4.05,
        "📱 刷題系統操作步驟（web-quiz-app/index.html）",
        [
            ("步驟 1：", "開啟瀏覽器載入 web-quiz-app/index.html（筆電或手機皆可）。"),
            ("步驟 2：", "點選「領域專攻」→ 依序作答 Domain 1 與 Domain 2（共 15 題，講師統一計時 12 分鐘）。"),
            ("步驟 3：", "系統將混合出現單選、複選、是非題組與配對題；需要時可切換「雙語考場關鍵字提示」。"),
            ("步驟 4：", "交卷後把答對題數填進填空手冊（目標 ≥ 12 / 15 題＝75%），錯題自動收入「錯題本」！"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=13,
    )

    # Right: Pacing & Debrief plan
    add_card(
        s, 7.08, 1.48, 5.70, 1.92,
        "⏱️ 時間分配（共 30 分鐘）",
        [
            ("15:30–15:42（12 min）：", "限時作答 15 題（平均每題 48 秒，訓練考場配速！）"),
            ("15:42–16:00（18 min）：", "全班統計高錯題 TOP 5，講師逐題拆解陷阱選項！"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.6,
    )
    add_card(
        s, 7.08, 3.60, 5.70, 1.93,
        "🎯 自我診斷標準",
        [
            ("🟢 ≥ 12 題（80%+）：", "Day 1 基礎穩固，明天直攻高分！"),
            ("🟡 9–11 題（60–79%）：", "今晚花 10 分鐘重刷錯題本即可達標。"),
            ("🔴 ≤ 8 題（<60%）：", "對照填空手冊 ⑦–㊳ 與白話詞典補齊觀念。"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.4,
    )

    add_callout(
        s, 0.55, 5.80, 12.23, 0.98,
        "考場習慣從現在養成",
        "作答時請確實執行三步驟：先看最後一句 → 找觸發字（權限／EDP／Agents／Mobile／Guest）→ 超過 45 秒先作答標記，絕不留白！",
        bg=C.AMBER_BG, accent=C.AMBER, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Day 1 階段小測｜30 分鐘】\n"
        "• 15:30 開始計時 12 分鐘，計時到立刻請同學交卷並舉手統計分數分布。\n"
        "• 利用剩餘 18 分鐘挑出最多人錯的 4–5 題（通常集中在：Bing 與 EU Data Boundary、Memory 不適用 Agents、Notebook 對話私密、免費版也有 EDP）逐題帶解。",
    )
    p += 1

    # =========================================================================
    # SLIDE 41: Day 1 總結與 Day 2 預告
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "DAY 1｜完美收官", "今日 4 大核心收穫 ＋ 明日 Day 2 決戰預告", badge="已完成 50% 考科戰力！", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    # Left: Today's 4 wins
    add_card(
        s, 0.55, 1.48, 5.95, 3.92,
        "🏆 今天你已經拿下的 4 大能力（Domain 1 & 2）",
        [
            ("1. 架構與選型：", "雙重接地流程＋四大體驗階梯（想→做→託→量產）。"),
            ("2. 資安與合規：", "EDP 三把鎖、免費版也有 EDP、RAI 六原則秒辨、Citation check 抓提示詞注入。"),
            ("3. 精準提示詞：", "GCSE 四要素、模型選擇（含 Claude 同受 EDP）、`/` 限制與 Prompt Lab。"),
            ("4. 對話與工作區：", "Memory／自訂指令／Temporary Chat 邊界，與 Notebooks 四大紅牌權限。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.8,
    )

    # Right: Tomorrow's roadmap
    add_card(
        s, 6.83, 1.48, 5.95, 3.92,
        "🚀 明天 Day 2（週日 09:00–16:00）作戰預告",
        [
            ("09:00–10:30｜Module 3：", "Synced vs. Federated 連接器、Excel 三大反灰排錯（親手清理髒資料 .xlsx！）、會議三神器（Facilitator / 側邊欄 / Recap）。"),
            ("10:40–12:00｜Module 4：", "五大預建代理秒辨＋Microsoft Copilot Cowork 安全閘門與 Custom Skills。"),
            ("13:00–14:45｜考前衝刺：", "6 大易混淆矩陣＋45 分鐘全真模考＋官方 Exam Sandbox 實機體驗。"),
            ("15:05–15:50｜正式考照：", "Exam AB-730 國際認證測驗，一次考取 700+！"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.6,
    )

    add_callout(
        s, 0.55, 5.64, 12.23, 1.18,
        "🌙 今晚只要花 5 分鐘（輕鬆不爆肝）",
        "① 用手機點開 web-quiz-app 把今天錯題本重刷一遍  ② 睡前掃一眼填空手冊背面的「考前 1 頁紙」上半部  ③ 明天記得帶身分證件與微軟帳號密碼，09:00 準時見！",
        bg=C.GREEN_BG, accent=C.GREEN, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Day 1 結語｜3 分鐘】恭喜大家順利完成 Day 1（6 小時）！\n"
        "• 提醒大家明天 09:00 準時開始，且下午就會正式考照，今晚務必早點休息並確認攜帶考照所需證件與帳號登入資訊。",
    )
    p += 1

    return p

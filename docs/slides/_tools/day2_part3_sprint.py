#!/usr/bin/env python3
"""Day 2 Slides Part 3: Exam Sprint, 6 Confusable Comparisons, Mock Exam, Exam Sandbox & Wrap-up (S28-S36)."""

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


def build_part3(prs, start_page: int, total_pages: int) -> int:
    """Append slides 28..36 to prs and return next page number."""
    p = start_page

    # =========================================================================
    # SLIDE 28: 考前衝刺與正式考照 Section Divider
    # =========================================================================
    add_section_slide(
        prs,
        section_tag="AFTERNOON SPRINT｜13:00–16:00",
        title="考前 3 小時衝刺總複習、\nExam Sandbox 與正式考照",
        subtitle="最後一哩路：15 分鐘 6 大易混淆快篩 → 45 分鐘全真多題型模考 → 高錯題拆解\n→ 5 分鐘微軟官方 Exam Sandbox 體驗 → 45 分鐘正式上機認證考！",
        objectives=[
            "一次橫掃知識庫 07「6 組最高頻易混淆概念對照表」徹底封殺混淆題",
            "完成 45 分鐘全真多題型模擬考（單選／複選／是非題組／配對題），衝刺 ≥ 80%",
            "親手操作微軟官方 Exam Sandbox（aka.ms/examdemo），消除考場介面陌生感",
            "帶著《考前 1 頁紙》與 45 秒配速心法進場，穩穩拿下 ≥ 700 / 1000 國際證照！",
        ],
        meta_right=[
            ("13:00–14:45", "衝刺快篩 ＋ 模考 ＋ Sandbox"),
            ("14:45–15:50", "報到核驗 ＋ 45 分鐘正式考"),
            ("及格目標", "700 / 1000（模考 ≥ 80%）"),
        ],
        accent=C.TEAL,
        deck_label=DECK_LABEL,
        page_num=p,
        total_pages=total_pages,
        notes=(
            "【下午衝刺開場｜1 分鐘】歡迎大家午休回來！拿出《01_學員隨堂填空手冊》最後一頁的《考前 1 頁紙》。\n"
            "• 接下來 15 分鐘我們用 3 張高度濃縮的視覺矩陣把全課程最容易考混的 6 組概念一次釘牢，13:15 準時開跑 45 分鐘全真模考！"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 29: 6 大易混淆總複習（1/3）：對照一 ＋ 對照二
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺｜6 大易混淆（1/3）", "對照一（Pages / Notebooks / 排程）＋ 對照二（連接器雙雄）", badge="13:00–13:15｜知識庫 07")

    add_textbox(s, 0.55, 1.34, 12.23, 0.34, "📌 對照一：Copilot Pages vs. Copilot Notebooks vs. Scheduled Prompts", size=13.5, color=C.PRIMARY, bold=True)
    add_styled_table(
        s, 0.55, 1.72, 12.23, 2.38,
        headers=["比較維度", "Copilot Pages（共編畫布）", "Copilot Notebooks（專案書房）", "Scheduled Prompts（定時鬧鐘）"],
        rows=[
            ["核心定位與接地", "Microsoft Loop 元件即時共編畫布；可於頁內持續 Ask Copilot", "嚴格限定範圍接地（Scoped Grounding）；只看筆記本參考資料", "固定排程自動執行；結果顯示於左側 Chats（粗體排程圖示）"],
            ["隱私與協作", "團隊同步編輯與留言，可彙整進 Notebook", "參考檔共享，但「對話紀錄彼此私密隔離」；OneNote 須整本分享", "個人排程（Web/Desktop only、無 Mobile），不可無核准寄外信"],
            ["外部訪客 Guest", "✅ 支援（單一 Page 可透過 Loop 分享）", "❌ 不支援（僅限組織內部成員）", "❌ 不支援（僅限授權內部帳號）"],
        ],
        col_widths=[1.8, 3.45, 3.55, 3.43],
        font_size=10.8,
        header_size=11.4,
        header_fill=C.PRIMARY,
    )

    add_textbox(s, 0.55, 4.28, 12.23, 0.34, "📌 對照二：Synced Connectors vs. Federated Connectors（外部企業資料接入）", size=13.5, color=C.TEAL, bold=True)
    add_styled_table(
        s, 0.55, 4.66, 12.23, 2.16,
        headers=["比較維度", "Synced Connectors（同步連接器）", "Federated Connectors（聯邦連接器）"],
        rows=[
            ["落點與語意索引", "定期爬取內容＋ACL 寫入 Microsoft Graph｜✅ 支援語意索引（Semantic Index）", "不落地索引、留存原系統｜❌ 不支援語意索引，透過 MCP API＋OAuth 2.0 即時查詢"],
            ["適用場景與前提", "Wiki、舊版 SOP、地端檔案伺服器（地端需裝 Microsoft Graph Connector Agent）", "CRM 即時商機、ServiceNow 即時工單、法規禁止落地索引（2026/10 起漸支援寫入）"],
        ],
        col_widths=[1.8, 5.2, 5.23],
        font_size=11.0,
        header_size=11.4,
        header_fill=C.TEAL,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【6 大易混淆 1/3｜5 分鐘】快問快答驗收：\n"
        "• 問全班：「要跟外部廠商共編草稿選誰？」→ Copilot Page！「要語意搜尋地端 SOP 選誰？」→ Synced ＋ Connector Agent！「法規禁止寫入 Graph 索引選誰？」→ Federated！",
    )
    p += 1

    # =========================================================================
    # SLIDE 30: 6 大易混淆總複習（2/3）：對照三 ＋ 對照四
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺｜6 大易混淆（2/3）", "對照三（會議協作三工具）＋ 對照四（五大預建代理紅線）", badge="13:00–13:15｜知識庫 07")

    add_textbox(s, 0.55, 1.34, 12.23, 0.34, "📌 對照三：Facilitator 代理 vs. Teams 側邊欄 Copilot vs. Intelligent Recap", size=13.5, color=C.PURPLE, bold=True)
    add_styled_table(
        s, 0.55, 1.72, 12.23, 2.04,
        headers=["比較維度", "Facilitator 代理（會中公開）", "Teams 側邊欄 Copilot（會中私密）", "Intelligent Recap（會後回顧）"],
        rows=[
            ["介入時機與範圍", "會中｜僅支援「排程會議」與 Teams Rooms（不支援即時會議）", "會中｜遲到加入或短暫離席時 Real-time catchup", "會後｜行事曆或會議聊天室 Recap 分頁（影音章節須有錄影）"],
            ["可見性與功能", "全體公開可見｜即時筆記（Loop）＋計時；正式檔存 OneDrive", "僅提問者本人私密可見｜問「我錯過什麼？」不打斷會議", "依會議權限開放｜AI 摘要、Action items、講者時間軸與 @提及"],
        ],
        col_widths=[1.8, 3.55, 3.45, 3.43],
        font_size=10.8,
        header_size=11.4,
        header_fill=C.PURPLE,
    )

    add_textbox(s, 0.55, 3.92, 12.23, 0.34, "📌 對照四：五大預建代理（Prebuilt Agents）定位與絕對排除紅線", size=13.5, color=C.BG_DARK, bold=True)
    add_styled_table(
        s, 0.55, 4.30, 12.23, 2.58,
        headers=["預建代理", "一句話定位與觸發關鍵字", "絕對不做（排除選項紅線）"],
        rows=[
            ["Analyst", "跑 Python 深度數據分析｜異常值偵測、銷售趨勢、財務圖表", "❌ 不處理雜亂非結構化純文字（須乾淨表格）"],
            ["Researcher", "Work IQ ＋ 公開網頁多步驟深度調研｜競品分析、客戶背調附引用", "❌ 不適合秒級簡單問答（耗時較長）"],
            ["Writing Coach", "優化既有草稿語氣、結構與跨文化表達｜高階主管信件潤飾", "❌ 不主動查詢內部資料庫或從零寫完整專案報告"],
            ["Prompt Coach", "將模糊想法改寫為 GCSE 結構化標準提示詞範本", "❌ 只改寫提示詞，絕不直接替你執行任務！"],
            ["Idea Coach", "魔鬼代言人（Devil's advocate）、SWOT 壓力測試與替代方案", "❌ 不查機密財務報表、不執行跨 App 動作"],
        ],
        col_widths=[1.8, 5.5, 4.93],
        font_size=10.8,
        header_size=11.4,
        header_fill=C.BG_DARK,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【6 大易混淆 2/3｜5 分鐘】快問快答驗收：\n"
        "• 問全班：「即時會議（Meet now）能開 Facilitator 嗎？」→ 不能！「Prompt Coach 會幫我順便跑出分析報告嗎？」→ 不會，它只改提示詞不執行！",
    )
    p += 1

    # =========================================================================
    # SLIDE 31: 6 大易混淆總複習（3/3）：對照五 ＋ 對照六
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺｜6 大易混淆（3/3）", "對照五（記憶與暫時對話）＋ 對照六（Cowork 四大安全控制）", badge="13:00–13:15｜知識庫 07")

    add_textbox(s, 0.55, 1.34, 12.23, 0.34, "📌 對照五：Copilot Memory vs. Custom Instructions vs. Temporary Chat", size=13.5, color=C.PRIMARY, bold=True)
    add_styled_table(
        s, 0.55, 1.72, 12.23, 2.18,
        headers=["機制", "觸發與作用方式", "必考陷阱與治理規則"],
        rows=[
            ["Copilot Memory", "明確表達記憶意圖（如「記住我愛條列摘要」）寫入長期偏好", "❌ 不適用於 Agents｜關閉「對話紀錄與工作洞察」後 30 天內重開可恢復"],
            ["Custom Instructions", "全域預設準則（如「繁中、先講結論」），套用後續一般對話", "❌ 不適用於 Agents｜於 Settings > Personalization 管理"],
            ["Temporary Chat", "隔離對話視窗：不寫入 Memory、不用於個人化推斷", "適合敏感一次性草稿｜⚠️ IT 在法定保留期間（Retention）仍可合規存取！"],
        ],
        col_widths=[2.1, 4.6, 5.53],
        font_size=11.0,
        header_size=11.4,
        header_fill=C.PRIMARY,
    )

    add_textbox(s, 0.55, 4.08, 12.23, 0.34, "📌 對照六：Copilot Cowork 四大安全控制機制（一秒區分）", size=13.5, color=C.RED, bold=True)

    c6 = [
        ("⏸️ 軟暫停\nPause - soft", "做完「目前這一步」後才暫停。\n適合檢視階段產出。", C.TEAL, C.TEAL_LIGHT),
        ("🛑 硬暫停\nPause - hard", "立刻中斷「執行到一半」的步驟。\n抓錯資料緊急止血省 Credits。", C.RED, C.RED_BG),
        ("🛡️ 強制審查閘門\nApproval Gate", "寄信／排程／Teams 發文／郵件規則／改 OneNote 前必停，顯風險等級等核准。", C.AMBER, C.AMBER_BG),
        ("🖐️ 瀏覽器接手\nBrowser Hand-off", "遇 MFA、CAPTCHA 或付款確認時交還人類手動操作，絕不繞過。", C.PURPLE, C.PURPLE_LIGHT),
    ]
    cx = 0.55
    for title, desc, col, bg in c6:
        w = 2.91
        add_rect(s, cx, 4.48, w, 2.38, fill=bg, border=col, border_pt=1.5, rounded=True)
        add_rect(s, cx, 4.48, w, 0.58, fill=col, border=None, rounded=False)
        add_textbox(s, cx + 0.10, 4.52, w - 0.20, 0.50, title, size=11.8, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s, cx + 0.14, 5.16, w - 0.28, 1.58, desc, size=11.4, color=C.NAVY_TEXT, line_spacing=1.28)
        cx += w + 0.20

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【6 大易混淆 3/3｜5 分鐘】把最後兩組釘牢！\n"
        "• 問全班：「Temporary Chat 連 IT 管理員在法定保留期間都查不到嗎？」→ 錯！IT 仍可依合規稽核存取。「Memory 和 Custom Instructions 套用在 Agents 上嗎？」→ 都不適用！\n"
        "• 6 大對照表複習完畢，準備開啟刷題系統進入 45 分鐘全真模考！",
    )
    p += 1

    # =========================================================================
    # SLIDE 32: 全真計時多題型模擬考指引（13:15–14:00）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺 A｜全真模擬考", "45 分鐘全真計時模擬考：四種真實題型實戰演練", badge="13:15–14:00｜45 min", kicker_fill=C.PURPLE_LIGHT, kicker_color=C.PURPLE)

    add_card(
        s, 0.55, 1.46, 6.20, 3.88,
        "💻 啟動互動刷題系統 v2.0（離線即開即用）",
        [
            ("開啟檔案：", "web-quiz-app/index.html（瀏覽器直接開啟）"),
            ("選擇模式：", "點選「全真模擬考（45 分鐘倒數計時）」"),
            ("四種真實題型：", "Single（單選）、Multi（複選）、Yes/No（是非題組）、Match（情境配對），100% 貼齊微軟真實考場！"),
            ("英文輔助開關：", "建議先練習關閉，若卡關可切換「雙語考場關鍵字提示」熟悉英文專有名詞。"),
            ("交卷自動診斷：", "系統立即統計四大領域正確率，並將錯題自動加入「錯題本」供下一節精講！"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )

    # Right: Score benchmark ladder
    add_rect(s, 7.00, 1.46, 5.78, 3.88, fill=C.WHITE, border=C.BORDER, rounded=True)
    add_rect(s, 7.00, 1.46, 5.78, 0.48, fill=C.BG_DARK, border=None, rounded=False)
    add_textbox(s, 7.18, 1.54, 5.42, 0.34, "🎯 模考分數區間與考前補救策略", size=13.5, color=C.WHITE, bold=True)

    tiers = [
        ("≥ 80%（800+ 分）", "🟢 安全過關預測線！維持節奏、微調錯題本即可穩過。", C.GREEN, C.GREEN_BG),
        ("70% – 79%", "🟡 達標邊緣！14:00 講解鎖定失分最多的 Domain 與陷阱題。", C.AMBER, C.AMBER_BG),
        ("< 70%", "🔴 警訊！別慌，聚焦「6 大易混淆＋考前 1 頁紙」針對弱項搶分！", C.RED, C.RED_BG),
    ]
    ty = 2.12
    for score, msg, col, bg in tiers:
        add_rect(s, 7.22, ty, 5.34, 0.94, fill=bg, border=col, border_pt=1.3, rounded=True)
        add_textbox(s, 7.38, ty + 0.08, 5.02, 0.32, score, size=13.2, color=col, bold=True)
        add_textbox(s, 7.38, ty + 0.42, 5.02, 0.46, msg, size=11.6, color=C.NAVY_TEXT)
        ty += 1.06

    add_callout(
        s, 0.55, 5.58, 12.23, 1.24,
        "45 分鐘實戰紀律（當成正式考場來打！）",
        "① 不翻筆記、不查詞典，真實測試每題 50–60 秒配速！  ② 超過 45 秒沒把握就先猜一格＋標記待回顧，絕不留白（答錯不倒扣）！  ③ 14:00 統一交卷，切勿關閉成績診斷頁！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【全真模考執行｜45 分鐘】確認全班皆已開啟 web-quiz-app/index.html 並點選「全真模擬考」。\n"
        "• 計時 45 分鐘（13:15–14:00），期間教室保持正式考場安靜氛圍；剩餘 15 分鐘與 5 分鐘各口頭提醒一次。\n"
        "• 14:00 交卷後先調查全班在 Domain 1–4 哪一區錯最多，下一頁立刻展開精準拆解！",
    )
    p += 1

    # =========================================================================
    # SLIDE 33: 考前排錯與選項秒殺檢查清單（14:00–14:40）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺 B｜高錯題精講", "考前排錯 6 大鐵律 ＋ 三步驟關鍵字秒殺法", badge="14:00–14:40｜知識庫 07", kicker_fill=C.RED_BG, kicker_color=C.RED)

    # Top: 3-step method
    steps = [
        ("STEP 1｜先讀最後一句", "直接看題目問什麼（選工具？排錯？合規做法？），不被長背景拖慢速度。", C.PRIMARY),
        ("STEP 2｜抓出觸發關鍵字", "掃描：權限／即時性／公開或私密／授權層級／外部訪客／不可逆動作。", C.PURPLE),
        ("STEP 3｜秒刪極端選項", "凡出現「完全信任 AI 自動發送」、「繞過權限／驗證碼」一律先劃掉！", C.GREEN),
    ]
    sx = 0.55
    for idx, (st, sd, col) in enumerate(steps):
        w = 3.74
        add_rect(s, sx, 1.42, w, 1.26, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, sx, 1.42, w, 0.38, fill=col, border=None, rounded=False)
        add_textbox(s, sx + 0.12, 1.45, w - 0.24, 0.30, st, size=12.4, color=C.WHITE, bold=True)
        add_textbox(s, sx + 0.14, 1.88, w - 0.28, 0.72, sd, size=11.4, color=C.NAVY_TEXT, line_spacing=1.22)
        if idx < 2:
            add_arrow(s, sx + w + 0.08, 1.90, 0.34, 0.32, fill=col, direction="right")
        sx += w + 0.50

    # Bottom: 6 Exam Trap Checklist in 2x3 cards
    traps = [
        ("1. 命名過渡陷阱（2026/11/16）", "題幹「M365 Copilot」除非明講購買／指派授權，否則一律解讀為產品 Microsoft Copilot。", C.PRIMARY),
        ("2. 免費 Entra ID 授權邊界", "有 EDP、不訓練模型；但無跨組織自動 Work IQ，僅限網頁與當下單檔上傳。", C.TEAL),
        ("3. Excel 按鈕反灰三查", "① OneDrive/SharePoint → ② AutoSave ON（未簽出）→ ③ Ctrl+T Excel Table。", C.PURPLE),
        ("4. Outlook 桌面版排錯", "確認已切換 New Outlook for Windows 或新版 Mac（舊版 Legacy 不支援）。", C.AMBER),
        ("5. 權限與標籤繼承鐵律", "Work IQ、`/`、連接器、Notebook 永不繞過權限；衍生檔自動繼承敏感度標籤。", C.RED),
        ("6. 負責任 AI 驗證必勝選項", "對外溝通、財務、人事、合規 → 必選含 Citation checks 與 Human review！", C.GREEN),
    ]
    for i, (tt, td, col) in enumerate(traps):
        col_i = i % 3
        row_i = i // 3
        tx = 0.55 + col_i * 4.16
        ty = 2.92 + row_i * 1.96
        add_rect(s, tx, ty, 3.92, 1.78, fill=C.WHITE, border=col, border_pt=1.3, rounded=True)
        add_rect(s, tx, ty, 3.92, 0.09, fill=col, border=None, rounded=False)
        add_textbox(s, tx + 0.14, ty + 0.18, 3.64, 0.38, tt, size=12.6, color=col, bold=True)
        add_textbox(s, tx + 0.14, ty + 0.60, 3.64, 1.08, td, size=11.6, color=C.NAVY_TEXT, line_spacing=1.28)

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【高錯題精講｜40 分鐘】搭配全班剛才模考的錯題本與這 6 條鐵律逐題拆解：\n"
        "• 先統計舉手找出全班前 8 大高錯題，帶學員用上方三步驟（最後一句 → 觸發字 → 刪極端項）現場示範如何在 35 秒內鎖定正確選項。\n"
        "• 14:40 準時切到下一頁，全班一起操作 5 分鐘微軟官方 Exam Sandbox！",
    )
    p += 1

    # =========================================================================
    # SLIDE 34: 微軟官方 Exam Sandbox 5 分鐘實機體驗（14:40–14:45）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "考前衝刺 B｜Exam Sandbox 實機預演", "進考場前必做 5 分鐘：微軟官方 Exam Sandbox 介面體驗", badge="14:40–14:45｜aka.ms/examdemo", kicker_fill=C.TEAL_LIGHT, kicker_color=C.TEAL)

    # URL banner
    add_rect(s, 0.55, 1.42, 12.23, 0.62, fill=C.BG_DARK, border=C.PRIMARY, border_pt=1.5, rounded=True)
    add_textbox(
        s, 0.78, 1.50, 11.78, 0.46,
        "🌐 官方免費沙盒入口：https://aka.ms/examdemo（Microsoft Learn Exam Sandbox｜無需登入、無需付費）",
        size=13.5, color=C.WHITE, bold=True, valign=MSO_ANCHOR.MIDDLE,
    )

    # 4-column timeline (Minute 1, 2-3, 4, 5)
    mins = [
        (
            "第 1 分鐘",
            "介面導覽與顯示設定",
            C.PRIMARY,
            [
                ("右上角：", "確認「剩餘時間倒數」位置。"),
                ("左下角：", "調整字體大小、高對比模式與計算機／白板鈕。"),
                ("⚠️ 提醒：", "正式考場倒數計時不會因讀說明暫停，題目載入前先調好！"),
            ],
        ),
        (
            "第 2–3 分鐘",
            "四種真實題型手感",
            C.PURPLE,
            [
                ("單選／多選：", "圓鈕單選、方框複選（看清要選 2 項還是 3 項）。"),
                ("Yes/No 題組：", "同情境逐句選 Yes/No；⚠️ 換頁後通常無法回頭修改！"),
                ("拖曳配對：", "左拖右框，留意選項能否重複使用。"),
            ],
        ),
        (
            "第 4 分鐘",
            "Mark for Review 標記",
            C.AMBER,
            [
                ("45 秒原則：", "卡住超過 45 秒先猜一格並勾選「Mark for Review」。"),
                ("Review 總覽：", "練習在最後總覽畫面一鍵跳回已標記題目。"),
                ("絕不留白：", "AB-730 答錯不倒扣，務必每題都有作答！"),
            ],
        ),
        (
            "第 5 分鐘",
            "交卷確認與中英對照",
            C.GREEN,
            [
                ("Finish Exam：", "熟悉雙重確認交卷視窗，避免誤按提前交卷。"),
                ("雙語對照：", "中文介面考場仍要認得英文核心詞（Work IQ、Federated、Approval Card、Prompt Coach）。"),
            ],
        ),
    ]
    mx = 0.55
    for idx, (m_tag, m_title, col, items) in enumerate(mins):
        w = 2.86
        add_rect(s, mx, 2.22, w, 3.68, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, mx, 2.22, w, 0.48, fill=col, border=None, rounded=False)
        add_textbox(s, mx + 0.12, 2.29, w - 0.24, 0.34, m_tag, size=13.2, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, mx + 0.14, 2.80, w - 0.28, 0.36, m_title, size=12.4, color=col, bold=True, align=PP_ALIGN.CENTER)
        add_bullets(s, mx + 0.12, 3.22, w - 0.24, 2.58, items, size=11.4, color=C.NAVY_TEXT, lead_color=col, space_after=6)
        if idx < 3:
            add_arrow(s, mx + w + 0.03, 3.92, 0.20, 0.30, fill=C.MUTED, direction="right")
        mx += w + 0.26

    add_callout(
        s, 0.55, 6.08, 12.23, 0.78,
        "🔴 最重要考場防雷提醒",
        "部分微軟情境題組（Yes/No series）進入下一頁後系統會鎖定「不能返回修改」，頁面上方會跳提示框，請務必當頁確認清楚再按 Next！",
        bg=C.RED_BG, accent=C.RED, size=12.4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Exam Sandbox 5 分鐘體驗｜14:40–14:45】請全班打開瀏覽器輸入 https://aka.ms/examdemo，講師同步投影帶著走完這 5 分鐘。\n"
        "• 特別讓沒考過微軟證照的 0 基礎同學實際拖曳一次配對題、勾選一次 Mark for Review，並親眼看到 Yes/No 無法回頭的提示對話框，消除進場緊張感！",
    )
    p += 1

    # =========================================================================
    # SLIDE 35: 正式考照前檢核與 45 分鐘配速作戰卡（14:45–15:50）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "正式考照｜14:45–15:50", "考前 10 分鐘黃金檢核：報到清單 ＋ 數字速記總覽", badge="45 分鐘｜700 / 1000 及格", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_card(
        s, 0.55, 1.46, 5.45, 4.18,
        "🪪 14:45–15:05 考場報到與入場檢核",
        [
            ("無需付費 Copilot：", "正式考為監考電腦化測驗，僅需微軟帳號（MSA）登入 Pearson VUE / Certiport。"),
            ("證件與物品：", "備妥有效附照片身份證件，清空桌面、手機關靜音收包。"),
            ("45 分鐘配速表：", "約 40–50 題（每題 50–60 秒）→ 第 20 分鐘應過半、第 38 分鐘進 Review Screen 複查標記題！"),
            ("心理建設：", "考的是商務判斷與安全原則，不是死背冷門設定；相信這兩天練出的直覺！"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.4,
    )

    add_card(
        s, 6.26, 1.46, 6.52, 4.18,
        "🔢 《考前 1 頁紙》必背核心數字一次掃瞄",
        [
            ("700 / 1000｜45 分鐘：", "AB-730 及格線與總測驗時間（Domain 1 佔 25–30% 最高）。"),
            ("30 天：", "關閉「對話紀錄與工作洞察」後，重開可恢復推斷記憶之期限。"),
            ("20 個來源：", "Custom Agent 最多可掛載的專屬知識來源上限。"),
            ("50 / 1 MB / 20 / 10 MB：", "Cowork 自訂技能上限 50 個、SKILL.md ≤ 1 MB、最多 20 附件、總 ≤ 10 MB（Mobile ✗）。"),
            ("25 × 4 ＝ 100 分：", "Skill Report 靜態品質四維評分（Trigger / Specificity / Scope / Robustness）。"),
            ("11/16 與 10/20：", "2026/11/16 產品更名 Microsoft Copilot；2026/10/20 改版新增 Cowork 與預建代理。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.0,
    )

    add_callout(
        s, 0.55, 5.88, 12.23, 0.96,
        "15:05–15:50 正式考照加油！",
        "深呼吸、看清題目最後一句、善用 Mark for Review、絕不留白——預祝全班今天一起把 Microsoft Certified: AI Business Professional 證照抱回家！",
        bg=C.GREEN_BG, accent=C.GREEN, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【考照前最後檢核｜14:45–15:05】請同學先去洗手間、喝口水、收起筆記，依監考人員指示完成身份核驗並登入測驗系統。\n"
        "• 15:05 準時開考，15:50 陸續交卷後切至最後一頁引導領取數位徽章！",
    )
    p += 1

    # =========================================================================
    # SLIDE 36: 結業、成績確認與數位徽章領取指引（15:50–16:00）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "結業收官｜15:50–16:00", "恭喜完訓！證書徽章領取與課後 5 日精進路徑", badge="Exam AB-730 認證班", kicker_fill=C.PRIMARY_LIGHT, kicker_color=C.PRIMARY)

    add_card(
        s, 0.55, 1.48, 5.92, 3.82,
        "🏆 恭喜通過（≥ 700 / 1000）｜3 步領取認證",
        [
            ("Step 1 查成績單：", "登入 Microsoft Learn Profile → Credentials → Certifications 確認成績與認證狀態。"),
            ("Step 2 領證書：", "下載官方 PDF 證書，作為履歷、專題與實習面試加分證明。"),
            ("Step 3 分享徽章：", "點擊 Share → 一鍵新增至 LinkedIn「證照與認證（Licenses & Certifications）」，標記 AI Business Professional！"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.6,
    )
    add_card(
        s, 6.86, 1.48, 5.92, 3.82,
        "🔄 差一點點（< 700）｜5 日精準補考衝刺計畫",
        [
            ("看懂 Score Report：", "別氣餒！立刻看成績單 4 大領域長條圖，鎖定最低分的那 1–2 個 Domain。"),
            ("回刷錯題本：", "開啟 web-quiz-app/index.html 專攻錯題本與弱項領域，連兩次刷到 ≥ 85%。"),
            ("複習配套教材：", "對照《08_五日衝刺自學路線》、《00_白話詞典》與《考前 1 頁紙》，依官方重考規範預約補考，第二次過關率極高！"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.6,
    )

    add_callout(
        s, 0.55, 5.56, 12.23, 1.24,
        "🎓 課後可帶走的完整學習資源包",
        "①《00_零基礎名詞白話詞典與雙語對照》 ②《01_學員隨堂填空手冊與考前 1 頁紙》 ③ labs-assets/ 四大職場實作素材 ④ web-quiz-app/ 60 題四題型離線刷題系統 —— 祝大家把 AI 變成職場最強槓桿！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【結業收官｜15:50–16:00】熱烈恭喜通過考照的同學，現場協助大家登入 Microsoft Learn Profile 確認證書位置！\n"
        "• 對尚未達標或選擇擇日應考的同學給予正向鼓勵，提醒利用離線刷題系統與 5 日衝刺自學路線穩穩補齊弱項，拍攝大合照圓滿結業！",
    )
    p += 1

    return p

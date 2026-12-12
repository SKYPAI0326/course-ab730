#!/usr/bin/env python3
"""Day 2 Slides Part 1: Cover + Roadmap (S01-S02) + Module 3 & Lab 3 (S03-S14)."""

from __future__ import annotations

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

from slide_kit import (
    C,
    SLIDE_W,
    add_arrow,
    add_bullets,
    add_callout,
    add_card,
    add_cover_slide,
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

DECK_LABEL = "Exam AB-730 週末 12 小時認證衝刺營｜Day 2：Module 3 ＋ Module 4 ＋ 考前衝刺與考照"


def build_part1(prs, total_pages: int) -> int:
    """Append slides 01..14 to prs and return next page number."""
    p = 1

    # =========================================================================
    # SLIDE 01: Day 2 Cover Slide
    # =========================================================================
    add_cover_slide(
        prs,
        eyebrow="DAY 2｜週日 09:00–16:00｜認證決勝日",
        title="Microsoft Certified:\nAI Business Professional\nExam AB-730 衝刺與考照",
        subtitle="上午 3.0 小時攻克 Domain 3 & 4：跨 App、預建代理與 Cowork\n下午 3.0 小時衝刺：6 大易混淆 → 模考 → Exam Sandbox → 考照",
        meta_chips=[
            "3.0h 正式授課",
            "3.0h 衝刺與考照",
            "填空 ㊴–62 全覆蓋",
            "目標 ≥ 700 / 1000",
        ],
        right_cards=[
            ("09:00–10:30｜Module 3（Domain 3）", "Synced/Federated 連接器、Excel 三前提、\n視覺生成、Teams 會議四階段與 Pages", C.PRIMARY),
            ("10:40–12:00｜Module 4（Domain 4）", "2026/10 新核心：五大預建代理、自訂代理、\nCowork 四大安全機制與 Custom Skills", C.PURPLE),
            ("13:00–16:00｜考前衝刺與正式考照", "6 大易混淆快篩 → 45 分鐘全真模考\n→ Exam Sandbox 體驗 → 正式認證考", C.TEAL),
        ],
        notes=(
            "【Day 2 開場｜2 分鐘】歡迎大家回到認證決勝日！昨天我們已經打通 Domain 1（架構與資安）與 Domain 2（提示詞與 Notebooks）。\n"
            "• 今天上午把最後兩大領域 Domain 3（20–25%）與 Domain 4（20–25%）一次拿下，中午補充體力後，下午就是全真模考、官方 Exam Sandbox 體驗與 45 分鐘正式考照！\n"
            "• 請大家翻開《01_學員隨堂填空手冊》Day 2 頁面（題號 ㊴–62），並準備好筆電開啟 labs-assets/。"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 02: Day 2 全日作戰地圖與時間軸
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "DAY 2｜全日作戰地圖", "今日 6 小時通關路線：3h 核心實戰 ＋ 3h 衝刺考照", badge="09:00–16:00｜填空 ㊴–62")

    blocks = [
        ("09:00–10:30", "Module 3（90m）", "Domain 3｜20–25%", "連接器、Excel 三前提、\n跨 App、會議與 Pages", "Lab 3A/3B｜填空 ㊴–㊿", C.PRIMARY),
        ("10:40–12:00", "Module 4（80m）", "Domain 4｜20–25%", "五大預建代理、自訂代理\n與 Copilot Cowork 治理", "Lab 4A/4B｜填空 51–62", C.PURPLE),
        ("13:00–14:00", "考前衝刺 A（60m）", "6 大對照＋模考", "15m 易混淆矩陣快篩\n45m 全真計時多題型模考", "目標安全線 ≥ 80%", C.TEAL),
        ("14:00–14:45", "考前衝刺 B（45m）", "精講＋Sandbox", "高錯題拆解＋秒殺口訣\n5m 官方 Exam Sandbox", "aka.ms/examdemo", C.AMBER),
        ("14:45–16:00", "正式考照（75m）", "45m 認證測驗", "報到核驗 → 45m 正式考\n成績確認與徽章領取", "及格線 700 / 1000", C.GREEN),
    ]
    bx = 0.55
    for idx, (t_str, name, tag, desc, foot, col) in enumerate(blocks):
        w = 2.24
        add_rect(s, bx, 1.50, w, 3.65, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, bx, 1.50, w, 0.52, fill=col, border=None, rounded=False)
        add_textbox(s, bx + 0.10, 1.58, w - 0.20, 0.36, t_str, size=13, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, bx + 0.12, 2.12, w - 0.24, 0.38, name, size=14, color=col, bold=True, align=PP_ALIGN.CENTER)
        add_pill(s, bx + 0.22, 2.54, w - 0.44, 0.32, tag, fill=C.SLATE_BG, text_color=col, size=10.5)
        add_textbox(s, bx + 0.12, 2.98, w - 0.24, 1.32, desc, size=12, color=C.NAVY_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.28)
        add_rect(s, bx + 0.14, 4.48, w - 0.28, 0.48, fill=C.BG_LIGHT, border=C.BORDER, rounded=True)
        add_textbox(s, bx + 0.18, 4.56, w - 0.36, 0.34, foot, size=10.8, color=col, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < len(blocks) - 1:
            add_arrow(s, bx + w + 0.04, 3.12, 0.18, 0.32, fill=C.MUTED, direction="right")
        bx += w + 0.26

    add_callout(
        s, 0.55, 5.48, 12.23, 1.32,
        "Day 1 → Day 2 關鍵串接",
        "昨天學的「雙重接地＋EDP 權限繼承＋GCSE＋Notebooks」今天全部派上用場：上午會看到外部資料如何透過連接器接入 Graph、如何套用在 Excel/PPT/Teams，最後進階到「交給代理與 Cowork 自動代辦」並守住安全閘門！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Day 2 作戰地圖｜3 分鐘】快速說明今天 6 小時節奏：\n"
        "• 上午 09:00–10:30 Module 3（90 分鐘）、休息 10 分鐘、10:40–12:00 Module 4（80 分鐘）。\n"
        "• 午休 12:00–13:00 後，下午 13:00 準時開始 6 大易混淆快篩與 45 分鐘全真模考，14:40 全班一起進官方 Exam Sandbox 體驗 5 分鐘，15:05 正式上機考照！",
    )
    p += 1

    # =========================================================================
    # SLIDE 03: Module 3 Section Divider
    # =========================================================================
    add_section_slide(
        prs,
        section_tag="MODULE 3｜DOMAIN 3",
        title="商務內容分析、連接器\n與會議全生命週期協作",
        subtitle="打通外部企業資料接入（Synced vs. Federated）、Excel 三大硬性前提、\nWord/PPT/Outlook 實戰、商務視覺生成，以及 Teams 會議四階段與 Copilot Pages",
        objectives=[
            "10 秒判斷 Synced 與 Federated Connectors 的索引落點、驗證與地端需求",
            "熟背 Microsoft Excel Copilot 按鈕反灰「三大硬性前提」排錯順序",
            "掌握 Word/PPT Brand Kits、Outlook Coaching 與商務視覺生成之雙重驗證",
            "精準區分會前準備、Facilitator、側邊欄追進度、Intelligent Recap 與 Pages",
        ],
        meta_right=[
            ("官方考科佔比", "20–25%"),
            ("授課與實作時長", "90 分鐘（09:00–10:30）"),
            ("對應實作與填空", "Lab 3A/3B｜填空 ㊴–㊿"),
        ],
        accent=C.PRIMARY,
        deck_label=DECK_LABEL,
        page_num=p,
        total_pages=total_pages,
        notes=(
            "【Module 3 開場｜1 分鐘】進入 Domain 3（佔比 20–25%）。\n"
            "• 這個單元最貼近未來進企業每天用的 Microsoft 365 Apps（Excel、Word、PPT、Outlook、Teams），考題幾乎都是『按鈕反灰怎麼辦』、『要選哪種連接器』、『遲到開會該問誰』這類高投報率實戰題！"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 04: Module 3 開場踩坑情境
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜職場踩坑情境", "早安急診室：Excel 按鈕反灰 ＋ 遲到開會全場社死！", badge="互動討論｜5 min", kicker_fill=C.AMBER_BG, kicker_color=C.AMBER)

    add_card(
        s, 0.55, 1.48, 5.92, 3.65,
        "💥 災難 A｜行銷新人的「灰色 Copilot」",
        [
            ("情境：", "行銷部新人把剛下載到「本機桌面」的 Q4 業績報表用桌面版 Excel 打開，準備叫 Copilot 算業績。"),
            ("崩潰現場：", "功能區上的 Copilot 按鈕整顆呈灰色、怎麼點都沒反應！"),
            ("❓ 思考：", "明明帳號有付費授權，究竟卡在哪三個硬性前提？"),
        ],
        accent=C.RED, header_fill=C.RED, body_size=13.2,
    )
    add_card(
        s, 6.86, 1.48, 5.92, 3.65,
        "💥 災難 B｜產品設計師的「公開遲到自爆」",
        [
            ("情境：", "設計師開會遲到 20 分鐘，想低調知道剛才講了什麼，見會議開著 Facilitator 代理。"),
            ("崩潰現場：", "他在會議聊天室打：`@Facilitator, 告訴我剛剛錯過什麼`，結果全場主管都看到了他的提問！"),
            ("❓ 思考：", "想偷偷補進度不打擾大家，應該改用哪個工具？"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=13.2,
    )

    add_callout(
        s, 0.55, 5.42, 12.23, 1.32,
        "答案預告（本單元必考秒殺點）",
        "災難 A → 依序檢查 Excel 三大硬性前提：① 存雲端 OneDrive/SharePoint ② AutoSave = ON（未簽出）③ 轉 Excel Table（Ctrl+T）。\n災難 B → 遲到私密補進度改用「Teams 側邊欄個人 Copilot（Real-time catchup）」，千萬別在公開的 Facilitator 提問！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3 破冰｜5 分鐘】先讓學員笑一下這兩個超真實的職場社死情境。\n"
        "• 詢問舉手：有誰以前用 Excel 沒按過 Ctrl+T 格式化成表格？這正是 AB-730 最高頻考題之一！\n"
        "• 提醒大家把這兩個畫面記在腦裡，接下來 6 頁我們逐一拆解背後的官方規則。",
    )
    p += 1

    # =========================================================================
    # SLIDE 05: [M3-S01] Copilot Connectors 雙雄對決：Synced vs. Federated
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S01 · 外部資料接入", "Copilot Connectors 雙雄對決：Synced vs. Federated", badge="知識庫 07 對照二｜填空 ㊴–㊷")

    add_styled_table(
        s, 0.55, 1.42, 12.23, 3.62,
        headers=["比較維度", "Synced Connectors（同步連接器）★填空 ㊴", "Federated Connectors（聯邦連接器）★填空 ㊶"],
        rows=[
            ["資料落點與索引", "定期爬取外部內容與 ACL，寫入並索引進 Microsoft Graph", "不落地建立索引，資料留存原系統；查詢時即時擷取"],
            ["語意索引支援", "✅ 支援 Semantic Index（語意相關性排序＋企業統一搜尋）", "❌ 不支援語意索引（依賴即時 API 查詢）"],
            ["連線與驗證機制", "分租戶管理／自助配置；連地端須裝 Microsoft Graph Connector Agent ★㊵", "採用微軟預設雲端連接器，透過 MCP API ＋ OAuth 2.0 ★㊷ 即時查詢"],
            ["典型考題場景", "更新頻率較低、需深度語意搜尋：Confluence Wiki、10 年 SOP、地端檔案伺服器", "即時動態變化快或法規禁止落地索引：CRM 即時商機、ServiceNow IT 工單"],
            ["最新寫入能力", "以讀取與語意搜尋為主（隨排程增量同步）", "2026/10 起逐步支援寫入動作（例如更新外部工單／紀錄）"],
        ],
        col_widths=[2.1, 5.0, 5.1],
        font_size=11.8,
        header_size=12.4,
    )

    add_callout(
        s, 0.55, 5.26, 5.95, 1.52,
        "10 秒秒殺口訣",
        "看到「語意搜尋／Wiki／舊版 SOP／地端檔案伺服器」→ 秒選 Synced（＋Connector Agent）！\n看到「即時動態資料／CRM／ServiceNow／法規禁止複製落地索引」→ 秒選 Federated（MCP API ＋ OAuth 2.0）！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.2,
    )
    add_callout(
        s, 6.72, 5.26, 6.06, 1.52,
        "🔴 導入前必考資安前提",
        "接入外部連接器前，IT「務必先清理來源系統既有的權限（ACL）」！否則原本設成「全員可讀」的機密檔案被同步或查詢後，所有員工都會透過 Copilot 搜出機密！",
        bg=C.RED_BG, accent=C.RED, size=12.2,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S01｜10 分鐘】核對填空手冊第 27–28 題：㊴ Synced、㊵ Agent（Microsoft Graph Connector Agent）、㊶ Federated、㊷ OAuth 2.0。\n"
        "• 白話比喻：Synced 像圖書館把分館藏書全部編進「總館目錄」（查得深、支援語意搜尋，但會有同步時間差）；Federated 像「即時打電話問倉庫現在還有幾件庫存」（不留副本、永遠最新）。\n"
        "• 強調資安地雷：連接器忠實繼承來源系統 ACL，所以「事前清理過寬權限（Oversharing）」是必考選項！",
    )
    p += 1

    # =========================================================================
    # SLIDE 06: [M3-S02] Microsoft Excel 三大硬性前提（必考！）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S02 · 紅綠燈查核", "Excel Copilot 按鈕反灰？三大硬性前提 10 秒排錯", badge="最高頻必考｜填空 ㊸ ㊹")

    # 3-step horizontal flow
    steps = [
        ("STEP 1", "檔案必須存在雲端", "OneDrive / SharePoint", "僅支援 .xlsx / .xlsb / .xlsm\n❌ 存在本機桌面／USB 硬碟不行！", C.PRIMARY),
        ("STEP 2", "AutoSave 必須為 ON ★㊸", "左上角自動儲存開啟", "確認雲端同步正常\n❌ SharePoint 簽出（Checked-out）會強制關閉 AutoSave！", C.PURPLE),
        ("STEP 3", "格式化為 Excel Table ★㊹", "快捷鍵 Ctrl + T", "單一標題列、無空白標題\n❌ 禁止合併儲存格、禁止小計／總計雜訊列！", C.TEAL),
    ]
    sx = 0.55
    for idx, (st, title, pill, desc, col) in enumerate(steps):
        w = 3.74
        add_rect(s, sx, 1.48, w, 2.75, fill=C.WHITE, border=col, border_pt=1.8, rounded=True)
        add_rect(s, sx, 1.48, w, 0.52, fill=col, border=None, rounded=False)
        add_textbox(s, sx + 0.14, 1.56, w - 0.28, 0.36, f"{st}｜{title}", size=13.5, color=C.WHITE, bold=True)
        add_pill(s, sx + 0.52, 2.14, w - 1.04, 0.36, pill, fill=C.SLATE_BG, text_color=col, size=12)
        add_textbox(s, sx + 0.16, 2.64, w - 0.32, 1.44, desc, size=12.4, color=C.NAVY_TEXT, line_spacing=1.32)
        if idx < 2:
            add_arrow(s, sx + w + 0.08, 2.66, 0.34, 0.40, fill=col, direction="right")
        sx += w + 0.50

    add_traffic_light_row(
        s, 0.55, 4.42, 12.23, 1.06, "green", "🟢 乾淨表格標準",
        [
            ("結構單純：", "第 1 列為唯一欄位名稱（如：月份｜區域｜通路｜廣告費用｜營收），已按 Ctrl+T 命名表格。"),
            ("可執行任務：", "新增公式欄（如 ROAS）、條件格式化、樞紐分析、趨勢圖表與異常值摘要。"),
        ],
    )
    add_traffic_light_row(
        s, 0.55, 5.60, 12.23, 1.24, "red", "🔴 考場 4 大地雷",
        [
            ("本機檔案（桌面/USB）", "｜未存至 OneDrive / SharePoint 絕對反灰。"),
            ("SharePoint 簽出鎖定", "｜Checked-out 狀態會強制關閉 AutoSave，同樣反灰！"),
            ("髒資料格式", "｜雙層／空白標題、合併儲存格、小計列 → 先清理再 Ctrl+T（Lab 3B 實戰）。"),
        ],
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S02｜10 分鐘】核對填空手冊第 29 題：㊸ AutoSave、㊹ Table（Ctrl+T）。\n"
        "• 考題最愛考的進階陷阱是『檔案已經在 SharePoint、也轉成 Ctrl+T 表格、也有付費授權，為何按鈕還是灰色？』→ 檢查題幹有沒有出現 Checked-out（簽出狀態）或 AutoSave 關閉！\n"
        "• 預告待會 Lab 3B 會讓大家實際打開一份有 14 處合併儲存格＋3 列小計列的髒資料 Excel 親手清理。",
    )
    p += 1

    # =========================================================================
    # SLIDE 07: [M3-S03] Word、PowerPoint 與 Outlook 深度實戰考點
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S03 · 跨 App 實戰", "Word、PowerPoint 與 Outlook 高頻功能與地雷", badge="Domain 3｜填空 ㊺ ㊻")

    add_card(
        s, 0.55, 1.45, 3.88, 4.02,
        "📘 Microsoft Word",
        [
            ("Draft with Copilot：", "可一次參照 3 份以上雲端參考文件（Word/PPT/PDF）起草企劃或合約初稿。"),
            ("Rewrite（改寫）：", "針對選取段落即時調整語氣（更正式／精簡）並比較多版草稿。"),
            ("Visualize as a table：", "一鍵將雜亂文字段落轉為結構化商務表格。"),
            ("⚠️ 邊界：", "Word Copilot 專注文件本身，不負責直接寄送外部 Email。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.4,
    )
    add_card(
        s, 4.72, 1.45, 3.88, 4.02,
        "📙 Microsoft PowerPoint",
        [
            ("Word 一鍵轉簡報：", "從 Word 文件自動拆解章節、大綱、版面與講者備忘稿。"),
            ("Brand Kits / OAL：", "套用企業核准之「組織資產庫（Organization Asset Library）」範本、字型與圖庫。"),
            ("🔴 必考細節：", "Brand Kit 預設僅套用於「新生成投影片」，不會自動覆寫舊投影片。"),
            ("視覺統一：", "確保對外簡報符合企業品牌視覺規範。"),
        ],
        accent=C.AMBER, header_fill=C.AMBER, body_size=12.4,
    )
    add_card(
        s, 8.89, 1.45, 3.89, 4.02,
        "📧 Microsoft Outlook",
        [
            ("Coaching by Copilot：", "寄信前檢查「語氣、清晰度、讀者感受 ★㊺」三維度並給出改寫建議。"),
            ("Schedule / Prepare：", "從長信件串建議與會者與議程（Schedule with Copilot）、產出會前準備。"),
            ("🔴 端點硬性限制：", "僅支援 New Outlook（Win）/ Web / 新版 Mac / Mobile。"),
            ("❌ 舊版不支援：", "Legacy Outlook（舊版經典桌面）★㊻ 無法使用 Copilot！"),
        ],
        accent=C.TEAL, header_fill=C.TEAL, body_size=12.4,
    )

    add_callout(
        s, 0.55, 5.68, 12.23, 1.12,
        "兩大考場排錯陷阱",
        "① 桌面版 Outlook 找不到 Copilot？先檢查是否仍停留在「舊版 Legacy Outlook」（切換至 New Outlook 或 Web 即解決）。\n② 記得 Day 1 邊界：Outlook Copilot 可草擬信件、摘要長信與透過 Schedule with Copilot 建議議程，但不應誤選「幫員工在未審閱下自動群發敏感合約」。",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S03｜10 分鐘】核對填空手冊第 30 題：㊺ 讀者感受（Reader sentiment）、㊻ Legacy。\n"
        "• 提醒學生記憶 Outlook Coaching 三維度：Tone（語氣）、Clarity（清晰度）、Reader sentiment（讀者感受）。\n"
        "• 提醒 PowerPoint OAL（Organization Asset Library，組織資產庫）與 Brand Kit 的英文縮寫，考題常同時出現！",
    )
    p += 1

    # =========================================================================
    # SLIDE 08: [M3-S04] 圖片、視覺元素與圖表生成（Designer / Image Generation）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S04 · 視覺與圖表生成", "商務配圖、視覺元素與數據圖表（含雙重驗證）", badge="考綱補漏重點｜Interpret & Validate")

    add_card(
        s, 0.55, 1.45, 3.90, 3.45,
        "🎨 AI 商務配圖與概念圖",
        [
            ("入口：", "於 Copilot Chat、PowerPoint 或 Word 以自然語言啟動 Designer / Image Generation。"),
            ("可控參數：", "明確指定風格（極簡扁平／商務插畫）、長寬比（16:9 簡報／1:1 社群）與主色調。"),
            ("迭代微調：", "可針對生成圖要求局部調整構圖、背景或元素，直到貼合簡報主題。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )
    add_card(
        s, 4.72, 1.45, 3.90, 3.45,
        "🏢 企業品牌合規素材",
        [
            ("首選原則：", "對外提案、官方公告或客戶簡報，優先選用 Brand Kit / OAL 中經企業核准的範本與圖庫。"),
            ("避免風險：", "防止純 AI 生成圖出現品牌色偏移、錯誤 Logo 或風格不一致。"),
            ("搭配用法：", "內部概念草圖可用 AI 配圖，對外正式版回歸企業核准圖庫與範本。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.4,
    )
    add_card(
        s, 8.89, 1.45, 3.89, 3.45,
        "📊 數據圖表與結構視覺化",
        [
            ("Excel Copilot：", "從乾淨 Excel Table 自動產出趨勢折線圖、長條比較圖與樞紐圖表。"),
            ("Word Copilot：", "透過 `Visualize as a table` 將冗長文字迅速轉成易讀比較表。"),
            ("簡報整合：", "將驗證後的圖表嵌入 PPT 並搭配一句話商業洞察標題。"),
        ],
        accent=C.TEAL, header_fill=C.TEAL, body_size=12.4,
    )

    # Dual verification bar
    add_rect(s, 0.55, 5.14, 12.23, 1.72, fill=C.GREEN_BG, border=C.GREEN, border_pt=1.5, rounded=True)
    add_rect(s, 0.55, 5.14, 12.23, 0.44, fill=C.GREEN, border=None, rounded=False)
    add_textbox(s, 0.75, 5.20, 11.8, 0.34, "✅ 發布前必考雙重驗證（Interpret & Validate Visual Outputs）", size=13.5, color=C.WHITE, bold=True)
    add_bullets(
        s, 0.75, 5.66, 5.75, 1.12,
        [("驗證 1｜數據與來源真實準確：", "核對圖表軸線、數值與引用來源，防止抓錯欄位或視覺比例誤導（防幻覺）。")],
        size=12.4, color=C.NAVY_TEXT, lead_color=C.GREEN, bullet_char="① ",
    )
    add_bullets(
        s, 6.75, 5.66, 5.80, 1.12,
        [("驗證 2｜對齊商業目標與受眾：", "檢查是否符合品牌規範、文化敏感度與無障礙對比可讀性（Inclusiveness）。")],
        size=12.4, color=C.NAVY_TEXT, lead_color=C.GREEN, bullet_char="② ",
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S04｜8 分鐘】這頁補齊官方考綱明確列出的「Create and edit images and visual elements」與「Interpret and validate」考點！\n"
        "• 考題常問：用 Copilot 生成商務圖表或配圖後，在放入對外客戶簡報前最重要的是哪兩步？答案永遠是：① 驗證數據／來源正確無誤；② 確認對齊品牌規範、商業目標與受眾無障礙可讀性。",
    )
    p += 1

    # =========================================================================
    # SLIDE 09: [M3-S05] Teams 會議全生命週期協作（會前 → 會中 → 會後）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S05 · 會議全生命週期", "Teams 會議協作四階段：會前、會中公私分明、會後", badge="知識庫 07 對照三｜填空 ㊼–㊾")

    stages = [
        (
            "① 會前準備",
            "Prepare for a meeting",
            C.TEAL,
            [
                ("入口：", "Copilot Chat / Outlook / Teams 行事曆。"),
                ("功能：", "自動彙整與會者背景、往來信件、過往會議紀錄與共用文件。"),
                ("產出：", "一鍵生成會前簡報與建議提問清單。"),
            ],
        ),
        (
            "② 會中｜公開",
            "Facilitator 代理",
            C.PURPLE,
            [
                ("限制：", "僅支援「排程會議 ★㊼」與 Teams Rooms（不支援即時會議）。"),
                ("角色：", "即時筆記員＋議程計時員，全體公開可見（須開轉錄＋Loop）。"),
                ("2026/07 更新：", "@Facilitator 生成正式文件（如 BRD）改存 OneDrive；即時筆記仍存 Loop。"),
            ],
        ),
        (
            "③ 會中｜私密",
            "側邊欄 Copilot ★㊽",
            C.PRIMARY,
            [
                ("對象：", "遲到加入或短暫離席的與會者本人。"),
                ("功能：", "Real-time catchup 問「我錯過什麼？」「目前決議？」。"),
                ("隱私：", "僅提問者自己可見，完全不打擾會議與主管！"),
            ],
        ),
        (
            "④ 會後回顧",
            "Intelligent Recap ★㊾",
            C.AMBER,
            [
                ("入口：", "行事曆或會議聊天室的 Recap 分頁。"),
                ("功能：", "AI 摘要、Action items、講者時間軸與個人化 @提及標記。"),
                ("前提：", "影音章節需開啟錄影且會議達標時長。"),
            ],
        ),
    ]
    tx = 0.55
    for idx, (st, name, col, items) in enumerate(stages):
        w = 2.86
        add_rect(s, tx, 1.45, w, 4.35, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, tx, 1.45, w, 0.50, fill=col, border=None, rounded=False)
        add_textbox(s, tx + 0.12, 1.52, w - 0.24, 0.36, st, size=13.5, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_pill(s, tx + 0.16, 2.08, w - 0.32, 0.34, name, fill=C.SLATE_BG, text_color=col, size=10.8)
        add_bullets(s, tx + 0.12, 2.52, w - 0.24, 3.16, items, size=11.6, color=C.NAVY_TEXT, lead_color=col, space_after=6)
        if idx < 3:
            add_arrow(s, tx + w + 0.03, 3.45, 0.20, 0.32, fill=C.MUTED, direction="right")
        tx += w + 0.26

    add_callout(
        s, 0.55, 5.98, 12.23, 0.88,
        "必考秒殺口訣",
        "會前要情報 → Prepare for a meeting｜會中公開記議程＋計時 → Facilitator（排程會議限定）｜會中私下問進度 → 側邊欄 Copilot｜會後跳轉 @點名 → Intelligent Recap！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S05｜12 分鐘】核對填空手冊第 31 題：㊼ 排程、㊽ 側邊欄、㊾ Recap。\n"
        "• 特別提醒 2026/07/31 官方更新：@Facilitator 若被要求生成正式文件（例如 BRD 商業需求文件），現在會改上傳至 OneDrive；而會議中的即時共同筆記依然存在 Loop！\n"
        "• 考題若出現「即時會議（Instant / Meet now）」問能否開啟 Facilitator → 答案是「不支援」！",
    )
    p += 1

    # =========================================================================
    # SLIDE 10: [M3-S06] Copilot Pages：多人即時共編動態畫布
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜S06 · 即時共編畫布", "Copilot Pages：把 AI 回覆一鍵變成團隊共編畫布", badge="串接 Day 1｜填空 ㊿")

    # 4-step visual workflow
    flow = [
        ("1. Copilot Chat 生成", "在聊天中請 Copilot\n草擬企劃、大綱或表格", C.PRIMARY),
        ("2. Edit in Pages", "點擊回覆下方按鈕\n「在頁面中編輯」", C.PURPLE),
        ("3. Loop 持久畫布", "轉為可保存、可持續\n編輯之 Microsoft Loop 元件", C.TEAL),
        ("4. 多人共編＋Ask AI", "分享給同事同步編輯\n並隨時在頁內 Ask Copilot", C.GREEN),
    ]
    fx = 0.55
    for idx, (ft, fd, col) in enumerate(flow):
        w = 2.74
        add_rect(s, fx, 1.50, w, 1.72, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, fx, 1.50, w, 0.44, fill=col, border=None, rounded=False)
        add_textbox(s, fx + 0.12, 1.56, w - 0.24, 0.32, ft, size=13, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, fx + 0.14, 2.06, w - 0.28, 1.02, fd, size=12.4, color=C.NAVY_TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
        if idx < 3:
            add_arrow(s, fx + w + 0.08, 2.18, 0.26, 0.34, fill=col, direction="right")
        fx += w + 0.42

    # Pages vs Notebooks critical boundary comparison
    add_card(
        s, 0.55, 3.55, 5.92, 2.22,
        "🟢 單一 Copilot Page（★填空 ㊿）",
        [
            ("底層技術：", "基於 Microsoft Loop 元件，支援多人即時游標同步共編與留言。"),
            ("外部訪客（Guest）：", "✅ 支援！可透過 Loop 跨租戶訪客權限分享給外部合作夥伴。"),
            ("最佳時機：", "和跨部門或外部窗口一起把單份草稿「邊聊邊改」成定稿。"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.4,
    )
    add_card(
        s, 6.86, 3.55, 5.92, 2.22,
        "🟣 Copilot Notebook（複習 Day 1 邊界）",
        [
            ("與 Pages 的關係：", "多份 Copilot Pages 可以收納彙整進同一個專案 Notebook。"),
            ("外部訪客（Guest）：", "❌ 不支援！僅限組織內部成員，且每位成員的 Copilot 對話私密隔離。"),
            ("最佳時機：", "需要鎖定特定專案參考檔（Scoped Grounding）反覆深挖。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.4,
    )

    add_callout(
        s, 0.55, 5.98, 12.23, 0.86,
        "必考關鍵字對決",
        "題幹出現「需要與外部合作廠商／外部訪客（External Guest）即時共編 AI 產出的企劃草稿」→ 絕對選 Copilot Page（Loop），不可選 Copilot Notebook！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3-S06｜7 分鐘】核對填空手冊第 32 題：㊿ Page。\n"
        "• 把 Day 1 的 Notebooks 與今天的 Pages 串起來：兩者最常考的差異就是「外部訪客（Guest）」——單一 Page 可透過 Loop 分享給外部訪客，Notebook 嚴格禁止外部訪客！",
    )
    p += 1

    # =========================================================================
    # SLIDE 11: Lab 3A 企業 IT 急診室（題目頁）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 3A｜小組實戰診斷", "企業 IT 急診室：連接器選型與 Excel / Teams 排錯", badge="雙軌共通｜15 min", kicker_fill=C.PURPLE_LIGHT, kicker_color=C.PURPLE)

    cases = [
        ("情境 1｜法務紅線工單查詢", "公司法務要求 ServiceNow 即時客服工單「不可複製到 Microsoft Graph 建立索引」，但主管要在 Copilot 查詢最新進度。\n❓ 應選 Synced 還是 Federated？驗證機制為何？", C.PRIMARY, 0.55, 1.48),
        ("情境 2｜地端機房 10 年 SOP", "公司地端機房有一套舊版檔案伺服器存著 10 年 SOP，需要讓 Copilot 支援語意搜尋。\n❓ 應選哪種連接器？還需額外安裝哪個元件？", C.TEAL, 6.85, 1.48),
        ("情境 3｜SharePoint 檔案反灰", "財務實習生把存於 SharePoint 的 Q4_Sales.xlsx 簽出（Checked-out）編輯，已轉 Ctrl+T 表格且有付費授權。\n❓ 為何 Excel Copilot 按鈕仍是灰色？", C.RED, 0.55, 3.82),
        ("情境 4｜總經理遲到 ＋ 會後跳轉", "總經理週會遲到 35 分鐘，想低調知道目前決議，並希望會後能直接跳轉到「有人提到總經理名字」的片段。\n❓ 這兩個需求分別要用哪兩個工具？", C.PURPLE, 6.85, 3.82),
    ]
    for title, desc, col, x, y in cases:
        add_rect(s, x, y, 5.93, 2.15, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, x, y, 5.93, 0.46, fill=col, border=None, rounded=False)
        add_textbox(s, x + 0.16, y + 0.08, 5.60, 0.32, title, size=13.5, color=C.WHITE, bold=True)
        add_textbox(s, x + 0.18, y + 0.58, 5.56, 1.44, desc, size=12.6, color=C.NAVY_TEXT, line_spacing=1.32)

    add_callout(
        s, 0.55, 6.14, 12.23, 0.72,
        "小組討論任務（10 分鐘作答 ＋ 5 分鐘揭曉）",
        "請先不要翻下一頁！每組圈出每題的「觸發關鍵字」，寫下 4 題完整診斷處方，待會抽組上台搶答！",
        bg=C.PURPLE_LIGHT, accent=C.PURPLE, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 3A 題目｜10 分鐘】給小組 8–10 分鐘討論這 4 題。\n"
        "• 巡堂引導：提醒組別不是只背名詞，而是把題目中的「不可建立索引」、「地端＋語意搜尋」、「Checked-out」、「低調＋提到名字」四組觸發字圈出來！",
    )
    p += 1

    # =========================================================================
    # SLIDE 12: Lab 3A 解答揭曉
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 3A｜解答揭曉", "企業 IT 急診室：4 題標準診斷與秒殺依據", badge="對應 M03 實作單", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_styled_table(
        s, 0.55, 1.45, 12.23, 4.35,
        headers=["情境", "題幹觸發關鍵字", "標準診斷處方（滿分答案）", "對應必考原則"],
        rows=[
            ["情境 1\nServiceNow", "即時進度 ＋ 法務禁止寫入 Graph 索引", "✅ Federated Connector\n透過 MCP API ＋ OAuth 2.0 即時查詢", "不落地索引、即時資料 → Federated"],
            ["情境 2\n地端 SOP", "地端檔案伺服器 ＋ 10 年 SOP ＋ 語意搜尋", "✅ Synced Connector\n＋ 部署 Microsoft Graph Connector Agent", "語意搜尋／地端系統 → Synced＋Agent"],
            ["情境 3\nExcel 反灰", "SharePoint 檔案處於「簽出（Checked-out）」狀態", "✅ 簽出狀態會強制關閉 AutoSave\n須先簽入（Check-in）並開啟 AutoSave ON", "Excel 三大前提之二：AutoSave ON"],
            ["情境 4\n總經理會議", "會中低調補進度 ＋ 會後跳轉點名片段", "✅ 會中：Teams 側邊欄 Copilot（Real-time catchup）\n✅ 會後：Intelligent Recap（個人化 @提及）", "會中私密 vs. 會後回顧（不可選 Facilitator）"],
        ],
        col_widths=[1.7, 3.0, 4.4, 3.1],
        font_size=12.0,
        header_size=12.5,
        header_fill=C.GREEN,
    )

    add_callout(
        s, 0.55, 6.00, 12.23, 0.86,
        "答題手感檢查",
        "這 4 題幾乎就是 AB-730 Domain 3 最經典的實戰情境題型！4 題全對代表你已經穩拿 Domain 3 超過一半的分數，接著進入 Lab 3B 親手修好髒資料 Excel！",
        bg=C.GREEN_BG, accent=C.GREEN, size=12.6,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 3A 揭曉｜5 分鐘】逐題對答案，特別表揚抓出「Checked-out 導致 AutoSave 關閉」的組別！\n"
        "• 提醒大家：情境 4 若有人誤寫 Facilitator，務必再強調一次「Facilitator 是全場公開可見的，總經理低調補進度要看個人側邊欄」。",
    )
    p += 1

    # =========================================================================
    # SLIDE 13: Lab 3B 實機體驗操作單（Excel 髒資料清理 ＋ 雙軌體驗）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 3B｜雙軌實機操作", "動手修好髒資料 Excel，建立標準 tblQ4Marketing", badge="10 min｜labs-assets/Lab3", kicker_fill=C.TEAL_LIGHT, kicker_color=C.TEAL)

    add_card(
        s, 0.55, 1.45, 5.92, 3.85,
        "🅰️ Track A（無付費授權｜全班必做）",
        [
            ("開啟素材：", "labs-assets/Lab3_待清理行銷報表_髒資料.xlsx"),
            ("Step 1 抓蟲：", "找出合併儲存格、雙層／空白標題、小計列與格式混用，填入填空手冊 Lab 3B。"),
            ("Step 2 清理：", "依「清理任務說明」工作表 8 步驟清理（刪標題與空白列→單一標題列→取消合併補齊→刪小計總計）。"),
            ("Step 3 轉表：", "按 Ctrl+T 建立表格，命名為 tblQ4Marketing，對照解答版 .xlsx。"),
            ("Step 4 觀摩：", "看講師 Live Demo：Word 轉 PPT（Brand Kit）、16:9 商務配圖、Outlook Coaching 與 Edit in Pages。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=11.8,
    )
    add_card(
        s, 6.86, 1.45, 5.92, 3.85,
        "🅱️ Track B（有付費 M365 Copilot 授權）",
        [
            ("Step 1 上雲：", "將清理完的 tblQ4Marketing 上傳至 OneDrive，確認 AutoSave ON（未簽出）使 Copilot 亮燈。"),
            ("Step 2 分析：", "依解答版「Track B 延伸提示詞」工作表，請 Excel Copilot 新增 ROAS 欄並畫出趨勢圖表。"),
            ("Step 3 配圖：", "於 Copilot Chat 以自然語言生成 1 張 16:9 極簡扁平活動配圖並進行 1 次風格微調。"),
            ("Step 4 共編：", "將活動企劃大綱點選「Edit in Pages」分享給同組，同步共編並執行 1 次 Ask Copilot。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.0,
    )

    # Checkpoints bar
    add_rect(s, 0.55, 5.50, 12.23, 1.38, fill=C.GREEN_BG, border=C.GREEN, border_pt=1.3, rounded=True)
    add_textbox(s, 0.75, 5.58, 11.8, 0.34, "✅ Lab 3B 實作驗收檢核點（對答案：Lab3_標準ExcelTable解答版.xlsx）", size=13, color=C.GREEN, bold=True)
    add_bullets(
        s, 0.75, 5.95, 11.8, 0.85,
        [
            ("髒資料抓蟲標準數：", "共 14 處合併儲存格、3 列小計列（＋1 總計列）、2 個空白標題。"),
            ("清理完工標準：", "單一標題列 7 欄 × 18 列乾淨資料，已建立 Excel Table「tblQ4Marketing」（Track B 確認 Copilot 亮燈）。"),
        ],
        size=12.0, color=C.NAVY_TEXT, lead_color=C.GREEN, bullet_char="☑ ", space_after=4,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 3B 實機演練｜10 分鐘】引導學生打開 labs-assets/Lab3_待清理行銷報表_髒資料.xlsx。\n"
        "• 核對填空手冊 Lab 3B 空格：14 處合併儲存格、3 列小計列（＋1 總計）、2 個空白標題。\n"
        "• 講師最後 3 分鐘示範 Track B 的 OneDrive 上傳＋Excel Copilot 亮燈，以及 Copilot Chat 生成 16:9 配圖與 Edit in Pages！",
    )
    p += 1

    # =========================================================================
    # SLIDE 14: Module 3 考前秒殺檢查點 ＋ 課間休息
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 3｜考前秒殺檢查點", "Domain 3 通關 5 大檢核（全部打勾就能下課！）", badge="10:30–10:40 課間休息", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    checks = [
        ("01", "Synced vs. Federated 連接器", "語意搜尋／地端 SOP → Synced（＋Connector Agent）；即時資料／禁止落地索引 → Federated（MCP API ＋ OAuth 2.0）；導入前先清 ACL。", C.PRIMARY),
        ("02", "Excel 按鈕反灰三步查", "① 存雲端 OneDrive/SharePoint（.xlsx/.xlsb/.xlsm）→ ② AutoSave ON（未簽出）→ ③ Ctrl+T 乾淨 Excel Table。", C.PURPLE),
        ("03", "視覺圖表與跨 App 細節", "自然語言生成配圖並對外優先套 Brand Kit / OAL；發布前做「數據準確＋商業受眾對齊」雙重驗證；Outlook 須為 New Outlook（Legacy 不支援）。", C.TEAL),
        ("04", "Teams 會議四階段分工", "會前 Prepare for a meeting → 會中 Facilitator（排程限定、公開、正式檔存 OneDrive）vs. 側邊欄（私密）→ 會後 Intelligent Recap（@提及）。", C.AMBER),
        ("05", "Copilot Pages 協作邊界", "基於 Microsoft Loop 動態畫布；單一 Page 支援外部訪客（Guest）即時共編，Notebook 則僅限組織內部。", C.GREEN),
    ]
    cy = 1.44
    for num, head, body, col in checks:
        add_rect(s, 0.55, cy, 12.23, 0.94, fill=C.WHITE, border=C.BORDER, rounded=True)
        add_rect(s, 0.55, cy, 0.72, 0.94, fill=col, border=None, rounded=False)
        add_textbox(s, 0.55, cy + 0.22, 0.72, 0.50, num, size=18, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s, 1.44, cy + 0.08, 11.15, 0.34, head, size=13.5, color=col, bold=True)
        add_textbox(s, 1.44, cy + 0.44, 11.15, 0.44, body, size=12.0, color=C.NAVY_TEXT)
        cy += 1.06

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M3 收官與休息｜2 分鐘】請學員在填空手冊「自我檢核」勾選第 5、6 條（Synced vs. Federated 與 Excel 三查），並確認填空 ㊴–㊿ 全部補齊。\n"
        "• 休息 10 分鐘（10:30–10:40），回來就是 2026/10/20 改版最重量級的新考科：Module 4 預建代理與 Microsoft Copilot Cowork！",
    )
    p += 1

    return p

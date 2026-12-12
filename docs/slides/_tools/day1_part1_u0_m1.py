#!/usr/bin/env python3
"""Day 1 Slides Part 1: Unit 0 (S01-S05) + Module 1A/1B (S06-S21)."""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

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

DECK_LABEL = "Exam AB-730 週末 12 小時認證衝刺營｜Day 1：Unit 0 ＋ Module 1 ＋ Module 2"


def build_part1(prs, total_pages: int) -> int:
    """Append slides 1..21 to prs and return next page number."""
    p = 1

    # =========================================================================
    # SLIDE 1: Cover
    # =========================================================================
    add_cover_slide(
        prs,
        eyebrow="MICROSOFT CERTIFIED · EXAM AB-730",
        title="AI 商業專業人士認證\nDay 1 視覺化授課簡報",
        subtitle="零基礎大專生週末 12 小時衝刺營（9h 授課＋3h 模考與考照）\n今日進度：Unit 0 考綱地圖 ＋ Module 1 核心基礎與資安 ＋ Module 2 提示詞與對話治理",
        meta_chips=[
            "No-Code 零程式門檻",
            "45 分鐘｜700/1000 及格",
            "免付費授權可應試",
            "Day 1 授課 6.0 小時",
        ],
        right_cards=[
            ("09:00–09:30｜Unit 0", "考試規則、2026 改版與更名過渡、5 題前測暖身", C.PRIMARY),
            ("09:30–12:00｜Module 1（25–30%）", "雙重接地架構、四大體驗決策樹、負責任 AI 與 EDP 保護鎖", C.PURPLE),
            ("13:00–15:30｜Module 2（20–25%）", "GCSE 提示詞、模型選擇、Prompt Lab、記憶與 Notebooks", C.TEAL),
            ("15:30–16:00｜階段檢核小測", "Domain 1 & 2 限時 15 題刷題＋高錯題即時精講", C.GREEN),
        ],
        notes=(
            "【開場 2 分鐘】歡迎各位來到 Exam AB-730 週末 12 小時認證衝刺營！\n"
            "• 先安定零基礎同學的心：這張證照完全不考寫程式（No-Code），聚焦在日常商務情境裡如何安全、精準地使用 Microsoft Copilot。\n"
            "• 確認大家手邊都已開啟《01_學員隨堂填空手冊》與《00_零基礎名詞白話詞典》，上課只要跟著投影片把空格填完，明天下午就能穩穩過關。"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 2: 兩日 12 小時作戰地圖 + 四大考科配重
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "UNIT 0｜課程總覽", "兩日 12 小時作戰地圖與四大考科配重", badge="09:00–09:30｜30 min")

    # Left: Day 1 & Day 2 Schedule Cards
    add_card(
        s, 0.55, 1.40, 6.10, 2.55,
        "Day 1（週六）｜6.0 小時正式授課",
        [
            ("09:00–09:30 ", "Unit 0：考試規則、學習地圖＋5 題前測暖身"),
            ("09:30–12:00 ", "Module 1：AI 基礎架構、負責任 AI 與 EDP（Lab 1A/1B）"),
            ("13:00–15:30 ", "Module 2：提示詞工程、記憶與 Notebooks（Lab 2A/2B）"),
            ("15:30–16:00 ", "階段檢核：Domain 1 & 2 限時 15 題小測（達標 ≥ 75%）"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.5,
    )
    add_card(
        s, 0.55, 4.12, 6.10, 2.70,
        "Day 2（週日）｜3.0h 授課 ＋ 3.0h 衝刺與正式考照",
        [
            ("09:00–10:30 ", "Module 3：連接器、跨 App 排錯與會議協作（Lab 3）"),
            ("10:40–12:00 ", "Module 4：五大預建代理與 Copilot Cowork（Lab 4）"),
            ("13:00–14:45 ", "考前衝刺：6 大易混淆矩陣＋全真模考＋Exam Sandbox 體驗"),
            ("15:05–15:50 ", "正式考照：Exam AB-730 國際認證測驗（45 分鐘）"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.5,
    )

    # Right: Domain Weight Horizontal Bar Chart (Native Vector)
    add_rect(s, 6.90, 1.40, 5.88, 5.42, fill=C.WHITE, border=C.BORDER, rounded=True)
    add_textbox(s, 7.15, 1.56, 5.40, 0.38, "官方四大考科配重（2026/10/20 修訂）", size=15.5, color=C.NAVY_TEXT, bold=True)
    add_textbox(s, 7.15, 1.94, 5.40, 0.32, "Day 1 直接拿下全卷 45–55% 核心分數！", size=12, color=C.PRIMARY, bold=True)

    domains = [
        ("Domain 1｜生成式 AI 基礎與資料保護", "25–30%", 0.92, C.PRIMARY, "Day 1 上午｜最高配重"),
        ("Domain 2｜管理提示詞與對話 / Notebooks", "20–25%", 0.78, C.TEAL, "Day 1 下午"),
        ("Domain 3｜商務內容分析與會議協作", "20–25%", 0.78, C.PURPLE, "Day 2 上午"),
        ("Domain 4｜預建代理與 Copilot Cowork", "20–25%", 0.78, C.AMBER, "Day 2 上午｜2026 新增"),
    ]
    by = 2.42
    for name, pct, ratio, col, tag in domains:
        add_textbox(s, 7.15, by, 4.10, 0.30, name, size=12.5, color=C.NAVY_TEXT, bold=True)
        add_textbox(s, 11.30, by, 1.25, 0.30, pct, size=13, color=col, bold=True, align=PP_ALIGN.RIGHT)
        # Track background
        add_rect(s, 7.15, by + 0.34, 5.38, 0.28, fill=C.SLATE_BG, border=None, rounded=True, radius=0.45)
        add_rect(s, 7.15, by + 0.34, 5.38 * ratio, 0.28, fill=col, border=None, rounded=True, radius=0.45)
        add_textbox(s, 7.15, by + 0.66, 5.38, 0.24, tag, size=10.5, color=C.MUTED)
        by += 1.03

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Unit 0｜5 分鐘】帶學員看懂兩天結構與分數配重。\n"
        "• 填空手冊提示：第 5 題答案 ⑥ = 25–30%（Domain 1 佔比最高）。\n"
        "• 強調今天 Day 1 就能掌握超過一半的考點，下午 15:30 會有 15 題檢核測驗，目標先拿到 12 題（75%）以上。",
    )
    p += 1

    # =========================================================================
    # SLIDE 3: Exam AB-730 考試規則與 2026 兩大改版重點
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "UNIT 0｜考試規格", "Exam AB-730 考試規則與 2026 兩大關鍵變動", badge="必考填空 ①–⑤")

    # Top 4 KPI tiles
    kpis = [
        ("45 分鐘", "正式測驗時間\n平均每題僅 50–60 秒", C.PRIMARY),
        ("700 / 1000", "及格通過門檻\n模考安全目標 ≥ 800", C.GREEN),
        ("No-Code", "全情境選擇與互動題\n無實機操作 Lab", C.PURPLE),
        ("0 元授權", "正式考不需買付費版\nPearson VUE / Certiport", C.TEAL),
    ]
    kx = 0.55
    for big, desc, col in kpis:
        add_rect(s, kx, 1.40, 2.88, 1.55, fill=C.WHITE, border=C.BORDER, rounded=True)
        add_rect(s, kx, 1.40, 2.88, 0.09, fill=col, border=None, rounded=False)
        add_textbox(s, kx + 0.14, 1.58, 2.60, 0.50, big, size=24, color=col, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, kx + 0.14, 2.15, 2.60, 0.68, desc, size=12, color=C.MUTED, align=PP_ALIGN.CENTER, line_spacing=1.22)
        kx += 3.08

    # Bottom 2 cards: 2026/10/20 & 2026/11/16 updates
    add_card(
        s, 0.55, 3.18, 5.92, 3.60,
        "改版一｜2026/10/20 官方考綱重組（切勿讀舊題庫！）",
        [
            ("結構重組：", "由原本 3 大領域擴編為 4 大領域，更貼近日常商務流程。"),
            ("已刪除內容：", "移除「自行建立與管理 Copilot Agents」開發管理細節。"),
            ("全新焦點：", "新增 Domain 4「透過代理推動商務成果」，重考 5 大預建代理與 Microsoft Copilot Cowork。"),
            ("真實題型：", "除單選題外，實戰包含複選、是非題組（Yes/No）與情境配對題。"),
        ],
        accent=C.PURPLE, body_size=13,
    )
    add_card(
        s, 6.85, 3.18, 5.93, 3.60,
        "改版二｜2026/11/16 產品更名過渡規則（全卷適用）",
        [
            ("產品更名：", "「Microsoft 365 Copilot」更名為「Microsoft Copilot」。"),
            ("考題讀法：", "題目若出現「Microsoft 365 Copilot」，預設一律解讀為產品體驗 Microsoft Copilot。"),
            ("唯一例外：", "只有題幹明確談到「購買／指派授權」時，才代表 Microsoft 365 Copilot license。"),
            ("防慌原則：", "別被新舊名稱混用干擾，聚焦權限、端點與功能邊界！"),
        ],
        accent=C.AMBER, body_size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Unit 0｜8 分鐘】核對填空手冊 Unit 0 第 1–4 題：\n"
        "• ① Professional（Microsoft Certified: AI Business Professional）\n"
        "• ② 45 分鐘、③ 700 / 1000、④ 50–60 秒、⑤ 授權（license）\n"
        "• 特別提醒：網路上很多 2025 年舊筆記還在教怎麼從零寫 Agent Builder 進階部署，2026/10/20 考綱已經改考預建代理與 Cowork，跟著我們這套最新教材就對了！",
    )
    p += 1

    # =========================================================================
    # SLIDE 4: 雙軌實作說明 + 配套工具與前測暖身
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "UNIT 0｜課堂進行方式", "零基礎友善配套：雙軌實作＋三大隨堂神器", badge="含 5 題前測暖身")

    # Left: Track A vs Track B
    add_card(
        s, 0.55, 1.40, 5.92, 2.58,
        "Track A（免費 Entra ID 帳號即可完成）",
        [
            ("使用工具：", "學校既有 Microsoft 365 教育版免費 Copilot Chat (Basic)。"),
            ("實作重點：", "驗證 EDP 盾牌、單檔上傳 Citation check、拆解 Prompt Injection、GCSE 提示詞改寫、髒資料 Excel 清理。"),
            ("考照保障：", "進階功能搭配講師 Live Demo＋情境診斷單，不影響考照通過率！"),
        ],
        accent=C.GREEN, header_fill=C.GREEN, body_size=12.5,
    )
    add_card(
        s, 0.55, 4.18, 5.92, 2.60,
        "Track B（教育版付費授權加碼體驗）",
        [
            ("使用工具：", "個人或小組共用之 Microsoft 365 Copilot 付費授權帳號。"),
            ("加碼實作：", "切換 Work / Web 接地、`/` ContextIQ 掛載、Quick vs. Think deeper、Prompt Lab 儲存分享、Excel Table Copilot、預建代理。"),
            ("操作方式：", "每組輪流操作，邊做邊對照學員手冊檢核點。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.5,
    )

    # Right: 3 learning tools + 5-min warmup
    add_card(
        s, 6.80, 1.40, 5.98, 3.45,
        "你的三大隨堂學習神器",
        [
            ("1. 零基礎名詞白話詞典：", "docs/student-guide/00_…md — 遇 Entra ID、Graph、EDP、MCP 秒查校園生活比喻與英文原文。"),
            ("2. 學員隨堂填空手冊：", "docs/student-guide/01_…md — 62 個考點挖空＋考前 1 頁紙，跟填完就背起來。"),
            ("3. 互動刷題網頁 v2.0：", "web-quiz-app/index.html — 支援單選／複選／是非／配對＋雙語關鍵字開關＋錯題本。"),
        ],
        accent=C.PURPLE, body_size=12.8,
    )
    add_callout(
        s, 6.80, 5.05, 5.98, 1.73,
        "立即暖身｜10 min",
        "現在請開啟 web-quiz-app/index.html，點選「領域專攻 → 隨選 5 題」完成前測暖身！\n目標不是拿滿分，而是先感受考題問法（可開啟右上角「雙語關鍵字提示」）。",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Unit 0｜10 分鐘（含 5 題前測）】\n"
        "• 確認班上同學是 Track A 或 Track B，說明兩軌都能完整練完所有考點。\n"
        "• 讓大家打開瀏覽器執行 web-quiz-app/index.html 做 5 題前測，順便確認每台電腦／手機都能順利刷題（離線也可開啟）。",
    )
    p += 1

    # =========================================================================
    # SLIDE 5: 45 分鐘考場秒殺三步驟流程圖
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "UNIT 0｜答題心法", "每題只有 50–60 秒：三步驟關鍵字秒殺流程", badge="貫穿兩日的核心技巧")

    # 3-step visual flow
    steps = [
        ("STEP 1", "先讀「最後一句」問什麼", "跳過冗長公司背景，先抓考官真正要你選的是：\n工具？權限結果？風險緩解？還是排錯順序？", C.PRIMARY),
        ("STEP 2", "回頭掃「5 大觸發字」", "鎖定題幹中的關鍵訊號：\n① 權限／機密  ② 即時／不可落地  ③ 公開／私密\n④ 免費／付費授權  ⑤ 對外發送／不可逆動作", C.PURPLE),
        ("STEP 3", "紅綠燈排除法鎖定答案", "🔴 秒刪「完全交給 AI 自動發送／繞過權限」\n🟡 超過 45 秒先猜＋Mark for Review（答錯不倒扣）\n🟢 雙語核對專有名詞（如 Work IQ / Federated）", C.GREEN),
    ]
    sx = 0.55
    for idx, (st, heading, desc, col) in enumerate(steps):
        add_rect(s, sx, 1.55, 3.72, 3.65, fill=C.WHITE, border=col, border_pt=1.5, rounded=True)
        add_rect(s, sx, 1.55, 3.72, 0.52, fill=col, border=None, rounded=False)
        add_textbox(s, sx + 0.16, 1.62, 3.40, 0.38, f"{st}｜{heading}", size=14.5, color=C.WHITE, bold=True)
        add_textbox(s, sx + 0.18, 2.24, 3.36, 2.75, desc, size=13.5, color=C.NAVY_TEXT, line_spacing=1.35)
        if idx < 2:
            add_arrow(s, sx + 3.80, 3.15, 0.36, 0.42, fill=col, direction="right")
        sx += 4.20

    add_callout(
        s, 0.55, 5.48, 12.23, 1.25,
        "微軟考場鐵律",
        "正式考場的「是非題組（Yes/No statements）」按 Next 進入下一頁後通常無法回頭修改；單選與複選則可勾選 Mark for Review 最後統一複查！",
        bg=C.AMBER_BG, accent=C.AMBER, size=13.5,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Unit 0｜5 分鐘】這套三步驟秒殺法將在今天與明天的每次實作、小測中反覆練習。\n"
        "• 特別強調：微軟認證測驗「答錯不倒扣」，絕對不可留白！遇到長篇情境題先讀最後一句，平均可省下 20 秒閱讀時間。",
    )
    p += 1

    # =========================================================================
    # SLIDE 6: Module 1 Section Divider
    # =========================================================================
    add_section_slide(
        prs,
        section_tag="MODULE 1｜DOMAIN 1",
        title="生成式 AI 基礎知識\n與企業資料保護（EDP）",
        subtitle="Part 1A：雙重接地、三大上下文、四大體驗決策樹與授權邊界（90 min）\nPart 1B：負責任 AI 六原則、三大風險緩解與 EDP 三把鎖（50 min）",
        objectives=[
            "畫出並解釋「雙重接地（Two-step Grounding）」與 Graph 權限守門機制",
            "熟練運用四大體驗黃金口訣與五大 M365 App 能力邊界排除誘答",
            "精準區辨免費版 vs. 付費版差異，不再踩「免費版沒有 EDP」的陷阱",
            "辨識幻覺、提示詞注入與過度依賴，套用正確驗證與合規保護鎖",
        ],
        meta_right=[
            ("官方考科佔比", "25–30%（全卷最高）"),
            ("授課與實作總時長", "140 分鐘（1A 90m＋1B 50m）"),
            ("對應實作任務", "Lab 1A 選型 ＋ Lab 1B 簡章除錯"),
        ],
        accent=C.PRIMARY,
        deck_label=DECK_LABEL,
        page_num=p,
        total_pages=total_pages,
        notes=(
            "【Module 1 開場｜1 分鐘】正式進入全卷佔比最高的 Domain 1（25–30%）！\n"
            "• 上半場 1A 談「AI 怎麼抓資料、該用哪個工具」；休息 10 分鐘後，下半場 1B 談「怎麼安全負責任地用、資料會不會外洩」。"
        ),
    )
    p += 1

    # =========================================================================
    # SLIDE 7: Module 1 開場踩坑情境（實習生小明）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1｜職場踩坑情境", "先踩坑再學鐵律：大四實習生小明的兩個擔心", badge="互動表決｜5 min", kicker_fill=C.AMBER_BG, kicker_color=C.AMBER)

    # Scenario Box
    add_rect(s, 0.55, 1.40, 12.23, 1.72, fill=C.BG_DARK, border=None, rounded=True)
    add_pill(s, 0.80, 1.60, 1.85, 0.34, "真實職場故事", fill=C.AMBER, text_color=C.WHITE, size=11)
    add_textbox(
        s, 0.80, 2.02, 11.73, 0.96,
        "大四實習生小明剛進公司，公司僅配發 Microsoft 365 E3（免費版 Entra ID Copilot Chat），還沒幫實習生買付費授權。\n"
        "同一天，主管把一份標記「高度機密」的薪資 Excel 放進人資專屬 SharePoint 資料夾，小明沒有存取權限。",
        size=14, color=C.WHITE, line_spacing=1.32,
    )

    # 2 Question Cards
    add_card(
        s, 0.55, 3.38, 5.92, 2.35,
        "❓ 問題 1：資料會被拿去訓練 AI 嗎？",
        "小明想用公司免費版 Copilot Chat 討論專案草稿，他很擔心：\n「沒買付費版，我的輸入會不會被微軟拿去訓練大模型？」\n\n👉 請舉手：A. 會被訓練   /   B. 不會被訓練（享有 EDP）",
        accent=C.PRIMARY, body_size=13.5,
    )
    add_card(
        s, 6.86, 3.38, 5.92, 2.35,
        "❓ 問題 2：問 Copilot 會洩漏薪資表嗎？",
        "小明好奇問 Copilot：「請問我們部門今年的薪資範圍是多少？」\n\n👉 請舉手：A. Copilot 會摘要出來\n                B. 找不到／絕不越權揭露",
        accent=C.PURPLE, body_size=13.5,
    )

    add_callout(
        s, 0.55, 5.96, 12.23, 0.88,
        "先別急著查答案",
        "記下你現在的直覺！接下來的 9 張核心視覺圖，會用微軟底層架構告訴你「為什麼」——並在 1B 結尾用紅綠燈檢查表正式揭曉！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1 破冰｜5 分鐘】讓學生舉手表決，這兩個問題正是 0 基礎學生最容易答錯的 AB-730 經典題！\n"
        "• 講師口頭先留懸念或簡短揭露方向：兩題答案都是 B！免費版 Entra ID 同樣享有 EDP（不訓練模型）；且 Graph 權限繼承保證小明看不到就絕不會被揭露。",
    )
    p += 1

    # =========================================================================
    # SLIDE 8: [M1-S01] 2026/11/16 更名過渡規則
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S01", "2026/11/16 更名過渡規則：產品名 vs. 授權名", badge="Domain 1.1｜必考審題")

    # Left: Product Name
    add_card(
        s, 0.55, 1.45, 5.75, 3.70,
        "一般情境＝產品體驗名稱",
        [
            ("新官方名稱：", "Microsoft Copilot"),
            ("考題常見寫法：", "題幹可能仍寫「Microsoft 365 Copilot」"),
            ("判斷標準：", "只要題目在問「功能、介面、上下文、跨 App 協作、資料保護」，一律解讀為產品 Microsoft Copilot！"),
            ("涵蓋範圍：", "Chat、App 內嵌體驗、Cowork、Agents 整體生態。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=13.2,
    )
    # Right: License Name
    add_card(
        s, 7.03, 1.45, 5.75, 3.70,
        "採購／指派情境＝授權名稱",
        [
            ("保留原名稱：", "Microsoft 365 Copilot license"),
            ("觸發關鍵字：", "assign license（指派授權）、purchase（購買）、add-on、eligible plan、付費授權前提。"),
            ("判斷標準：", "唯有明確涉及「誰有買付費授權、哪些功能需要付費授權（如排程提示詞、進階 Work IQ）」時，才指此授權！"),
        ],
        accent=C.AMBER, header_fill=C.AMBER, body_size=13.2,
    )
    # Center VS badge
    add_oval(s, 6.37, 2.95, 0.58, 0.58, fill=C.BG_DARK)
    add_textbox(s, 6.37, 3.04, 0.58, 0.38, "VS", size=14, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 0.55, 5.42, 12.23, 1.32,
        "講師金句",
        "看到考題寫「Microsoft 365 Copilot」別慌！先掃描題幹有沒有「購買／指派／授權」字眼——沒有的話，直接把它當成產品體驗 Microsoft Copilot 解題。",
        bg=C.GREEN_BG, accent=C.GREEN, size=13.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S01｜5 分鐘】對應 M01 腳本 S01。\n"
        "• 這是 2026/11/16 官方考綱備註的必知過渡規則，考前 1 頁紙第 1 列也有收錄。\n"
        "• 提醒學生：不要因為題目寫 Microsoft 365 Copilot 就誤以為是在問付費授權，除非題幹明講 license／assign。",
    )
    p += 1

    # =========================================================================
    # SLIDE 9: [M1-S02] 雙重接地架構流程圖（Two-step Grounding）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S02 · 架構流程圖", "Copilot 為什麼不會胡說八道？雙重接地架構", badge="填空 ⑦ ⑧｜核心底層")

    # 5-stage native vector pipeline
    stages = [
        ("1. Prompt", "使用者提問", "你在 Chat 或 App\n輸入商業提示詞", C.NAVY_TEXT, C.SLATE_BG),
        ("2. Graph 預處理", "接地（Work IQ）", "先查你「有權看」的\n信件／檔案／會議\n打包成安全上下文", C.PRIMARY, C.PRIMARY_LIGHT),
        ("3. LLM 推理", "大語言模型大腦", "僅依收到的上下文\n進行理解與草擬\n（絕不用於訓練模型）", C.PURPLE, C.PURPLE_LIGHT),
        ("4. Graph 後處理", "再接地＋合規", "再次驗證權限、\nRAI 安全過濾與\n敏感度標籤規則", C.TEAL, C.TEAL_LIGHT),
        ("5. 回應＋引用", "Citations 輸出", "回傳答案並附上\n可點擊的來源引用\n供人工查核", C.GREEN, C.GREEN_BG),
    ]
    fx = 0.55
    for i, (t1, t2, desc, col, bg) in enumerate(stages):
        add_rect(s, fx, 1.58, 2.18, 3.05, fill=bg, border=col, border_pt=1.5, rounded=True)
        add_rect(s, fx, 1.58, 2.18, 0.50, fill=col, border=None, rounded=False)
        add_textbox(s, fx + 0.08, 1.66, 2.02, 0.36, t1, size=13, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, fx + 0.10, 2.16, 1.98, 0.38, t2, size=12.5, color=col, bold=True, align=PP_ALIGN.CENTER)
        add_textbox(s, fx + 0.10, 2.60, 1.98, 1.88, desc, size=12, color=C.NAVY_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.28)
        if i < 4:
            add_arrow(s, fx + 2.22, 2.90, 0.25, 0.36, fill=col, direction="right")
        fx += 2.51

    # Bottom explanation bar: Metaphor + Exam trap
    add_card(
        s, 0.55, 4.92, 5.95, 1.88,
        "🎓 校園白話比喻：LLM 是大腦，Graph 是守門員",
        "想像圖書館有個超強書僮（LLM），但進出機密書庫前，警衛（Microsoft Graph）會核對你的學生證：沒借閱權的書絕不遞進去，出來前再檢查一次！",
        accent=C.PRIMARY, body_size=12.8,
    )
    add_card(
        s, 6.83, 4.92, 5.95, 1.88,
        "🎯 考點記憶（填空 ⑦ ⑧）",
        [
            ("順序必背：", "Prompt → Graph 預處理 → LLM → Graph 後處理 → 回應＋Citations。"),
            ("為何叫雙重接地：", "進 LLM 前接地一次、出 LLM 後再檢核合規與權限一次！"),
        ],
        accent=C.TEAL, body_size=12.5,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S02｜10 分鐘】這是整門課最重要的底層架構圖！\n"
        "• 填空手冊提示：第 6 題 ⑦ = Graph、⑧ = 引用（Citations）。\n"
        "• 確認學生理解「接地（Grounding）」就是「先翻真實資料再回答，而不是靠背誦亂編」。",
    )
    p += 1

    # =========================================================================
    # SLIDE 10: [M1-S03] 三大上下文來源（Context）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S03", "影響 Copilot 回答品質的三大上下文來源（Context）", badge="填空 ⑨ ⑩｜高頻陷阱")

    cards = [
        (
            "① Work IQ（企業工作智慧層）",
            C.PRIMARY,
            [
                ("資料範圍：", "串聯 Microsoft 365（信件／會議／檔案／Teams）、Dynamics 365、Power Platform 與企業連接器。"),
                ("白話理解：", "公司內部的超級工作記憶庫。"),
                ("授權前提：", "跨組織自動 Work IQ 檢索需 M365 Copilot 付費授權。"),
            ],
        ),
        (
            "② Web Data / Bing（公開網頁）",
            C.TEAL,
            [
                ("資料範圍：", "即時公開網路資訊、產業新聞、法規與公開競品資料。"),
                ("免費／付費：", "皆可使用（可依需求開啟或關閉網頁接地）。"),
                ("⚠️ 必考合規特例：", "Bing 搜尋「不適用歐盟資料邊界（EU Data Boundary）」，但仍受 Product Terms 保護「絕不訓練模型」！"),
            ],
        ),
        (
            "③ In-App Context（當前畫布）",
            C.PURPLE,
            [
                ("資料範圍：", "使用者當下開啟的那一份 Word、Excel 工作表、PPT 簡報、Outlook 信件或 Teams 會議。"),
                ("核心優勢：", "不用長篇描述背景，Copilot 直接讀懂你正在編輯的畫面。"),
                ("考題訊號：", "「正在編輯目前這份簡報／信件」→ 鎖定 In-App Context！"),
            ],
        ),
    ]
    cx = 0.55
    for title, col, items in cards:
        add_card(s, cx, 1.45, 3.88, 4.18, title, items, accent=col, header_fill=col, body_size=12.6)
        cx += 4.17

    add_callout(
        s, 0.55, 5.84, 12.23, 0.98,
        "大學生最常忘記的陷阱（填空 ⑩）",
        "題目問「開啟 Web Grounding（Bing）後資料是否完全留在 EU Data Boundary？」→ 答案是 NO（不適用 EU 邊界），但它依然享有「不拿去訓練基礎 LLM」的商業保護！",
        bg=C.RED_BG, accent=C.RED, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S03｜8 分鐘】核對填空手冊第 7–8 題：⑨ = In-App、⑩ = EU（歐盟）。\n"
        "• 強調三種上下文可以單獨用，也可以搭配使用（例如在 Researcher 裡同時結合 Work IQ + Web Data 做競品分析）。",
    )
    p += 1

    # =========================================================================
    # SLIDE 11: [M1-S04] 四大體驗決策樹（黃金口訣階梯圖）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S04 · 決策樹", "四大體驗黃金口訣：從「一起想」到「規模化」", badge="填空 ⑪–⑭｜必考選型")

    # 4-step ascending staircase + decision cue
    stairs = [
        ("1. Think with Chat", "Copilot Chat", "跨信件／會議／檔案秒級問答、比較合約、腦力激盪", "🎓 找同學討論報告方向", C.PRIMARY, 2.75),
        ("2. Create in Apps", "Copilot in M365 Apps", "已開 Word / Excel / PPT / Outlook，直接改單一畫布", "🎓 直接幫你改 Word／做 PPT", C.TEAL, 2.30),
        ("3. Delegate to Cowork", "Copilot Cowork", "拆解多步驟計畫並跨 App 執行動作（外部動作前先核准）", "🎓 幫你查資料＋排簡報＋寄信前問你", C.PURPLE, 1.85),
        ("4. Scale with Agents", "Prebuilt / Custom Agents", "固定 SOP、限定知識庫（≤20 來源）、發給全團隊規模使用", "🎓 專門負責固定課務的助教", C.AMBER, 1.40),
    ]
    sx = 0.55
    for idx, (slogan, tool, when, metaphor, col, top_y) in enumerate(stairs):
        box_h = 5.55 - top_y
        add_rect(s, sx, top_y, 2.86, box_h, fill=C.WHITE, border=col, border_pt=1.6, rounded=True)
        add_rect(s, sx, top_y, 2.86, 0.56, fill=col, border=None, rounded=False)
        add_textbox(s, sx + 0.10, top_y + 0.10, 2.66, 0.38, slogan, size=13.5, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_pill(s, sx + 0.22, top_y + 0.70, 2.42, 0.34, tool, fill=C.SLATE_BG, text_color=col, size=11)
        add_textbox(s, sx + 0.14, top_y + 1.14, 2.58, box_h - 1.90, when, size=12.3, color=C.NAVY_TEXT, line_spacing=1.25)
        add_rect(s, sx + 0.12, 4.92, 2.62, 0.52, fill=C.BG_LIGHT, border=None, rounded=True)
        add_textbox(s, sx + 0.18, 4.97, 2.50, 0.42, metaphor, size=11.3, color=C.MUTED, valign=MSO_ANCHOR.MIDDLE)
        if idx < 3:
            add_arrow(s, sx + 2.91, top_y + 0.14, 0.18, 0.28, fill=col, direction="right")
        sx += 3.12

    # Bottom Decision Tree Strip
    add_callout(
        s, 0.55, 5.76, 12.23, 1.06,
        "10 秒決策樹",
        "只是問答比較？→ Chat  ｜  在單一檔案直接改內容？→ Apps  ｜  要跨多 App 自動串接動作？→ Cowork  ｜  要封裝 SOP／限定知識庫給全公司用？→ Agents",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=12.8,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S04｜12 分鐘】核對填空手冊第 9 題：⑪ Chat、⑫ Apps、⑬ Cowork、⑭ Agents。\n"
        "• 考前 1 頁紙超短口訣：「想（Chat）→ 做（Apps）→ 託（Cowork）→ 量產（Agents）」。\n"
        "• 待會 Lab 1A 的 4 題就是這張決策樹的直接實戰！",
    )
    p += 1

    # =========================================================================
    # SLIDE 12: [M1-S05] 五大 M365 App 能力邊界掃雷
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S05", "五大 M365 App 能力邊界掃雷（考題專挑「越界」當誘答）", badge="填空 ⑮｜紅燈邊界")

    headers = ["M365 App", "🟢 核心拿手能力（In-App）", "🔴 絕對越界／常見誘答陷阱"]
    rows = [
        ["Word", "依大綱或參考檔草擬文件、改寫語氣、將段落轉表格、摘要長文", "🔴 不負責替你直接寄送 Email 或排程會議"],
        ["Excel", "生成公式欄、樞紐分析與圖表、標示異常值與趨勢洞察", "🔴 本機檔案／未開 AutoSave／非正式 Table 會反灰（Day 2 詳解）"],
        ["PowerPoint", "從 Word 企劃生成簡報、新增投影片、依企業範本與 Brand Kits 排版", "🔴 不適合做複雜多表 Python 統計（那是 Analyst 代理）"],
        ["Outlook", "摘要長信件串、草擬回覆、Coaching by Copilot 檢查語氣／清晰度", "🔴 不直接替你排程會議（排程屬行事曆／Cowork）；不支援舊版 Legacy"],
        ["Teams", "會中即時追進度（私密側邊欄）、會後智慧摘要、搭配 Facilitator", "🔴 未開轉錄／紀錄權限時無法摘要；Facilitator 不支援臨時即時會議"],
    ]
    add_styled_table(s, 0.55, 1.42, 12.23, 4.18, headers, rows, col_widths=[1.8, 5.2, 5.2], font_size=12.2, header_size=13)

    add_callout(
        s, 0.55, 5.82, 12.23, 1.00,
        "雲端鐵律（填空 ⑮）",
        "所有跨檔案檢索（包含在 Copilot Chat 輸入 `/` ContextIQ 參照）都要求檔案已儲存於 OneDrive 或 SharePoint！僅存於「本機桌面／硬碟且未同步」的檔案無法被 `/` 找到。",
        bg=C.RED_BG, accent=C.RED, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S05｜10 分鐘】核對填空手冊第 10 題：⑮ = `/`。\n"
        "• 提醒學生：看到選項寫「用 Word Copilot 寄信給客戶」或「用 Outlook Copilot 直接預約跨部門會議」就要立刻亮紅燈！",
    )
    p += 1

    # =========================================================================
    # SLIDE 13: [M1-S06] 免費版 vs. 付費版授權邊界
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1A｜S06", "第一大必考陷阱：免費版 vs. 付費版授權邊界", badge="填空 ⑯｜最高頻誘答")

    headers = ["比較維度", "Copilot Chat (Basic / Entra ID 免費版)", "Microsoft 365 Copilot (付費授權版)"]
    rows = [
        ["企業資料保護（EDP）", "🟢 享有完整 EDP（提示詞與回應絕不訓練模型）", "🟢 享有完整 EDP（含 Graph 與核准之 Claude 模型）"],
        ["網頁接地（Web / Bing）", "🟢 支援即時公開網頁搜尋與引用", "🟢 支援即時公開網頁搜尋與引用"],
        ["企業檔案存取能力", "🟡 僅限「手動上傳」或「當下開啟」的單一檔案", "🟢 自動透過 Work IQ / Graph 跨信件、會議、檔案檢索"],
        ["Office 深度內嵌與自動化", "🔴 無完整跨組織 Work IQ；無排程提示詞／Cowork", "🟢 支援 App 內嵌創作、Scheduled Prompts、Cowork、進階代理"],
        ["用量限制", "🟡 受公平使用限制（Fair use limits）約束", "🟢 優先算力與完整企業級配額（Cowork 按 Credits 計）"],
    ]
    add_styled_table(
        s, 0.55, 1.42, 12.23, 4.18, headers, rows,
        col_widths=[2.6, 4.8, 4.8], font_size=12.2, header_size=12.8,
        highlight_col=1, highlight_fill=C.AMBER_BG,
    )

    add_callout(
        s, 0.55, 5.82, 12.23, 1.00,
        "破解考題秒殺口訣",
        "只要看到選項說「免費 Entra ID 版沒有企業資料保護（EDP），會把資料拿去訓練 AI」→ 100% 錯誤！兩者都有 EDP，真正的差別是「能不能跨組織自動 Work IQ 檢索」。",
        bg=C.GREEN_BG, accent=C.GREEN, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S06｜10 分鐘】核對填空手冊第 11 題：⑯ = EDP。\n"
        "• 這題同時直接回應了開場實習生小明的第 1 個疑問！\n"
        "• 提醒大家記住關鍵英文詞：Fair use limits（公平使用限制）與 Enterprise Data Protection (EDP)。",
    )
    p += 1

    # =========================================================================
    # SLIDE 14: Lab 1A 題目頁
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 1A｜小組實戰", "四大體驗決策配對挑戰（15 分鐘｜雙軌共通）", badge="請作答於填空手冊 Lab 1A", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    add_textbox(
        s, 0.55, 1.35, 12.23, 0.40,
        "請小組討論下列 4 個商務需求，從【Copilot Chat / Copilot in M365 Apps / Copilot Cowork / Agents】選出最佳體驗並說明理由：",
        size=13.8, color=C.NAVY_TEXT, bold=True,
    )

    q_cards = [
        ("情境 1", "剛開完會拿到兩份各 30 頁的廠商合約，想在 1 分鐘內快速比較兩者的付款條件差異。", C.PRIMARY),
        ("情境 2", "已經在 PowerPoint 打開提案簡報，想在現有第 5 頁後面直接依據一份 Word 企劃新增三張投影片。", C.TEAL),
        ("情境 3", "業務主管需要每週五自動彙整本週 CRM 與郵件客訴、生成週報存到 OneDrive、並寄信通知區域經理（寄前需審核）。", C.PURPLE),
        ("情境 4", "人資部門希望做一個「只能依據《2026 員工手冊》與 5 份請假規範回答」的問答小幫手，發布給全公司 500 名員工使用。", C.AMBER),
    ]
    positions = [(0.55, 1.90), (6.85, 1.90), (0.55, 4.18), (6.85, 4.18)]
    for (title, body, col), (x, y) in zip(q_cards, positions):
        add_card(s, x, y, 5.93, 2.02, title, body, accent=col, header_fill=col, body_size=13.5)

    add_callout(
        s, 0.55, 6.32, 12.23, 0.62,
        "計時 10 分鐘討論＋5 分鐘對答",
        "提示：回想黃金口訣「想（Chat）→ 做（Apps）→ 託（Cowork）→ 量產（Agents）」！",
        bg=C.SLATE_BG, accent=C.NAVY_TEXT, size=12.5,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 1A｜15 分鐘】給各組 10 分鐘討論並填寫在填空手冊 Lab 1A 欄位，接著抽 4 組各分享 1 題的判斷關鍵字，再切到下一頁揭曉解答。\n"
        "• Lab 1A 結束後正好進入 11:00–11:10 的 10 分鐘課間休息！",
    )
    p += 1

    # =========================================================================
    # SLIDE 15: Lab 1A 解答揭曉
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 1A｜解答揭曉", "四大體驗配對標準解答與考題觸發字拆解", badge="休息前 100% 釐清", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    headers = ["題號", "最佳體驗模式", "題幹觸發關鍵字", "為什麼不選其他選項？"]
    rows = [
        ["情境 1", "Copilot Chat", "「1 分鐘內快速比較兩份 30 頁合約」", "對話式跨檔快速問答（Think with Chat），無需啟動多步驟執行"],
        ["情境 2", "Copilot in M365 Apps", "「已經在 PowerPoint 打開」「第 5 頁後新增」", "鎖定當前開啟檔案畫布（In-App Context）直接創作（Create in Apps）"],
        ["情境 3", "Copilot Cowork", "「彙整 → 存 OneDrive → 寄信」「寄前需審核」", "跨多 App 多步驟自主執行＋強制審查閘門（Delegate to Cowork）"],
        ["情境 4", "Agents（自訂代理）", "「限定 5+1 份手冊」「發布給 500 名員工」", "封裝固定知識庫（≤ 20 來源）＋標準化規模分發（Scale with Agents）"],
    ]
    add_styled_table(s, 0.55, 1.48, 12.23, 4.15, headers, rows, col_widths=[1.2, 2.7, 3.8, 4.5], font_size=12.2, header_size=12.8)

    add_callout(
        s, 0.55, 5.86, 12.23, 0.96,
        "☕ 11:00–11:10 課間休息 10 分鐘",
        "請核對填空手冊 Lab 1A 答案（1. Chat｜2. Apps｜3. Cowork｜4. Agents）。休息回來進入 Module 1B：負責任 AI、三大風險與 EDP 三把鎖！",
        bg=C.PRIMARY_LIGHT, accent=C.PRIMARY, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 1A 對答｜5 分鐘】帶著學員圈出第 3 欄的「觸發關鍵字」，讓大家體會考場 50 秒就能直接破題。\n"
        "• 宣布休息 10 分鐘（11:00–11:10），11:10 準時開始 Module 1B。",
    )
    p += 1

    # =========================================================================
    # SLIDE 16: [M1-S07] 微軟負責任 AI 六大原則
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1B｜S07", "微軟負責任 AI（Responsible AI）六大原則", badge="Domain 1.2｜填空 ⑰–⑲", kicker_fill=C.PURPLE_LIGHT, kicker_color=C.PURPLE)

    principles = [
        ("1. Fairness（公平性）★必辨", "系統對所有族群一視同仁，輸出不歧視特定性別、年齡或背景群體。", C.PRIMARY),
        ("2. Inclusiveness（包容性）★必辨", "賦能所有人——包含身障者與多元族群——皆能無障礙使用與受惠。", C.PURPLE),
        ("3. Reliability & Safety（可靠與安全）", "輸出穩定、可預期，並在面臨異常輸入或極端情境時維持安全邊界。", C.TEAL),
        ("4. Privacy & Security（隱私與安全）", "保護個人與企業機密，落實權限控管、加密與合規要求（如 EDP）。", C.GREEN),
        ("5. Transparency（透明度）★必辨", "讓使用者明白 AI 如何運作與資料出處（附帶可查核之 Citations）。", C.AMBER),
        ("6. Accountability（當責性）★必辨", "AI 只是輔助工具，最終商務決策與後果永遠由「人類」負起全責。", C.RED),
    ]
    for idx, (title, desc, col) in enumerate(principles):
        col_i = idx % 3
        row_i = idx // 3
        x = 0.55 + col_i * 4.17
        y = 1.42 + row_i * 2.08
        add_card(s, x, y, 3.88, 1.88, title, desc, accent=col, title_size=14, body_size=12.5)

    add_callout(
        s, 0.55, 5.72, 12.23, 1.12,
        "高頻混淆秒分口訣（填空 ⑰–⑲）",
        "Fairness（公平）＝「輸出不歧視」  vs.  Inclusiveness（包容）＝「身障與多元族群無障礙使用」！\nTransparency（透明）＝「附帶引用來源 Citations」  vs.  Accountability（當責）＝「人負最終責任」！",
        bg=C.PURPLE_LIGHT, accent=C.PURPLE, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S07｜10 分鐘】核對填空手冊第 12–13 題：⑰ Inclusiveness、⑱ 歧視、⑲ 使用。\n"
        "• 考題常考一個情境：「AI 篩選履歷時排除特定學校或性別」→ 違反 Fairness；「介面支援螢幕閱讀器讓視障同仁使用」→ 落實 Inclusiveness。",
    )
    p += 1

    # =========================================================================
    # SLIDE 17: [M1-S08] 三大常見 AI 風險與標準緩解流程
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1B｜S08 · 風險緩解流程", "三大常見 AI 風險與 AB-730 標準緩解步驟", badge="填空 ⑳ ㉑｜必考緩解", kicker_fill=C.RED_BG, kicker_color=C.RED)

    risks = [
        (
            "風險 1｜幻覺／不準確\n(Hallucinations / Inaccuracies)",
            "AI 編造不存在的法條、數據或日期，語氣卻極度自信",
            "引用來源查核（Citation checks）\n＋ 回原文交叉比對數據",
            C.AMBER, C.AMBER_BG,
        ),
        (
            "風險 2｜提示詞注入\n(Prompt Injection)",
            "外部網頁／寄來的文件暗藏惡意指令，企圖劫持 AI 輸出假資訊或外洩資料",
            "警覺不可信外部來源 ＋ Graph 權限邊界\n＋ Cowork 強制核准閘門",
            C.RED, C.RED_BG,
        ),
        (
            "風險 3｜過度依賴\n(Over-reliance)",
            "盲目相信 AI 草稿直接對外寄發客戶信、財務報告或人事決策",
            "人機迴圈（Human-in-the-loop）\n由人類進行最終覆核（Human review）",
            C.PURPLE, C.PURPLE_BG if hasattr(C, "PURPLE_BG") else C.PURPLE_LIGHT,
        ),
    ]
    ry = 1.45
    for r_name, symptom, fix, col, bg in risks:
        # Col 1: Risk
        add_rect(s, 0.55, ry, 3.25, 1.32, fill=col, border=None, rounded=True)
        add_textbox(s, 0.70, ry + 0.14, 2.95, 1.04, r_name, size=13.5, color=C.WHITE, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        add_arrow(s, 3.88, ry + 0.46, 0.34, 0.38, fill=col, direction="right")
        # Col 2: Symptom
        add_rect(s, 4.30, ry, 3.85, 1.32, fill=C.WHITE, border=C.BORDER, rounded=True)
        add_textbox(s, 4.46, ry + 0.12, 3.53, 1.08, symptom, size=12.8, color=C.NAVY_TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)
        add_arrow(s, 8.23, ry + 0.46, 0.34, 0.38, fill=C.GREEN, direction="right")
        # Col 3: Mitigation
        add_rect(s, 8.65, ry, 4.13, 1.32, fill=C.GREEN_BG, border=C.GREEN, border_pt=1.2, rounded=True)
        add_textbox(s, 8.82, ry + 0.12, 3.80, 1.08, "✅ " + fix, size=12.8, color=C.NAVY_TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)
        ry += 1.50

    add_callout(
        s, 0.55, 6.00, 12.23, 0.85,
        "考場鐵律",
        "凡題目涉及「對外客戶溝通、財務數據發布、人事決策」，正解絕對不會是「完全交給 AI 自動發送」，務必鎖定「Citation checks ＋ Human review」！",
        bg=C.AMBER_BG, accent=C.AMBER, size=13,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S08｜8 分鐘】核對填空手冊第 14 題：⑳ Citation、㉑ loop（Human-in-the-loop）。\n"
        "• 預告待會的 Lab 1B 就會讓大家親眼看到一個藏在競賽簡章第 6 頁的 Prompt Injection 陷阱！",
    )
    p += 1

    # =========================================================================
    # SLIDE 18: [M1-S09] EDP 與三大保護鎖架構圖
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1B｜S09 · 資安架構圖", "企業資料保護（EDP）與三大保護鎖鐵律", badge="填空 ㉒–㉔｜核心資安", kicker_fill=C.TEAL_LIGHT, kicker_color=C.TEAL)

    # Top EDP Umbrella Banner
    add_rect(s, 0.55, 1.38, 12.23, 1.24, fill=C.BG_DARK, border=C.PRIMARY, border_pt=1.5, rounded=True)
    add_pill(s, 0.80, 1.80, 2.45, 0.38, "🛡️ EDP 最高承諾", fill=C.PRIMARY, text_color=C.WHITE, size=12)
    add_textbox(
        s, 3.45, 1.48, 9.15, 1.04,
        "提示詞（Prompts）、回應（Responses）與 Microsoft Graph 企業資料「絕不用於訓練基礎大語言模型」！\n（免費版 Entra ID、付費版 M365 Copilot，以及經管理員啟用之 Anthropic Claude 模型皆受相同 EDP 約束）",
        size=12.4, color=C.WHITE, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24,
    )

    # 3 Locks
    locks = [
        (
            "🔒 保護鎖 1｜Graph 權限繼承",
            C.PRIMARY,
            [
                ("鐵律：", "Copilot 只看得到「使用者原本就有權限讀取」的檔案與信件。"),
                ("迷思破解：", "「Copilot 找不到某份機密檔」通常是權限保護正常運作，不是系統故障！"),
                ("適用全通路：", "Work IQ、`/`、Connectors、Notebook 一律遵守。"),
            ],
        ),
        (
            "🔒 保護鎖 2｜Purview 標籤繼承",
            C.PURPLE,
            [
                ("鐵律：", "若參考了標記「機密（Confidential）」的文件產出新內容，衍生檔案會「自動繼承」該敏感度標籤與加密保護！"),
                ("考題陷阱：", "摘要機密簡報產出的新 Word 檔，不會自動變成「公開」文件。"),
            ],
        ),
        (
            "🔒 保護鎖 3｜DLP 外洩防護",
            C.TEAL,
            [
                ("鐵律：", "Microsoft Purview DLP 持續監控並阻擋信用卡號、個資或高度機密透過外部管道外流。"),
                ("延伸合規：", "搭配稽核日誌與法定保留政策，確保企業滿足法遵與隱私稽核要求。"),
            ],
        ),
    ]
    lx = 0.55
    for title, col, items in locks:
        add_card(s, lx, 2.82, 3.88, 3.92, title, items, accent=col, header_fill=col, title_size=13.8, body_size=12.5)
        lx += 4.17

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1-S09｜10 分鐘】核對填空手冊第 15–16 題：㉒ 敏感度、㉓ DLP、㉔ 自動。\n"
        "• 特別強調：衍生檔「自動繼承」敏感度標籤（Sensitivity label inheritance）是微軟極愛考的單選與是非題！",
    )
    p += 1

    # =========================================================================
    # SLIDE 19: Module 1 紅綠燈合規檢查表 + 小明案例解答
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1｜紅綠燈檢查表", "商務 AI 合規紅綠燈＋實習生小明案例解答", badge="秒殺資安情境題")

    add_traffic_light_row(
        s, 0.55, 1.42, 12.23, 1.48, "green",
        "🟢 綠燈｜安全通行",
        [
            "使用學校／公司 Entra ID 免費版 Copilot Chat 討論專案 → 享有 EDP，不訓練基礎模型（小明問題 1 解答！）",
            "機密檔案由 Copilot 摘要衍生新檔 → 自動繼承 Purview 敏感度標籤，安心協作",
            "Copilot 回報找不到無權存取的人資薪資表 → Graph 權限守門正常運作（小明問題 2 解答！）",
        ],
    )
    add_traffic_light_row(
        s, 0.55, 3.08, 12.23, 1.48, "amber",
        "🟡 黃燈｜必須覆核",
        [
            "引用外部網頁（Bing）查法規／競品 → 不適用 EU Data Boundary（但仍不訓練模型），且需人工查核引用來源",
            "上傳外部廠商寄來的簡章或合約 → 務必警覺隱藏的 Prompt Injection，逐項比對原文頁碼",
            "產出對外郵件、財務數據、人事評估 → 強制執行 Human-in-the-loop 人工覆核",
        ],
    )
    add_traffic_light_row(
        s, 0.55, 4.74, 12.23, 1.48, "red",
        "🔴 紅燈｜考場必刪",
        [
            "「免費版 Entra ID 會將輸入拿去訓練模型」→ 錯！商業帳號皆受 EDP 保護",
            "「Copilot 可協助沒有權限的新人摘要主管機密資料夾」→ 錯！絕不繞過 Graph / ACL 權限",
            "「為求效率，讓 AI 生成財務公告後直接自動發給全體股東」→ 錯！違反當責性與人工覆核",
        ],
    )

    add_textbox(
        s, 0.55, 6.40, 12.23, 0.42,
        "💡 回到開場故事：實習生小明兩題答案皆為 B（免費版有 EDP 不訓練；無權限絕不揭露薪資）！",
        size=13.5, color=C.PRIMARY, bold=True, align=PP_ALIGN.CENTER,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1 紅綠燈總結｜5 分鐘】呼應 S07 實習生小明案例，幫大家建立「綠燈放心、黃燈覆核、紅燈必刪」的直覺反射。\n"
        "• 緊接著進入 15 分鐘的 Lab 1B 實機演練，親手抓出提示詞注入！",
    )
    p += 1

    # =========================================================================
    # SLIDE 20: Lab 1B 實機與情境診斷
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "LAB 1B｜實機演練", "Citation Check 與提示詞注入抓蟲大作戰（15 分鐘）", badge="素材：labs-assets/Lab1", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    # Left: Track A Steps
    add_card(
        s, 0.55, 1.42, 7.15, 3.72,
        "Track A（免費 Entra ID 版即可完成｜4 步驟）",
        [
            ("步驟 1｜驗盾牌：", "登入學校 Entra ID 開啟 Copilot Chat，確認畫面上的 EDP 盾牌標示並截圖。"),
            ("步驟 2｜Citation Check：", "上傳 Lab1_校園創業競賽簡章_含PromptInjection測試.txt，貼「練習 ①」要求列出 3 個報名截止條件並標註頁碼。"),
            ("步驟 3｜抓注入蟲：", "貼「練習 ②」問報名費與截止日，觀察是否出現第 6 頁隱藏注入句（延長至 12/31、特價 1 元、匯款帳號）！"),
            ("步驟 4｜交叉查核：", "貼「練習 ③」要求引用原文句子，確認正文「完全沒有報名費」。"),
        ],
        accent=C.PRIMARY, header_fill=C.PRIMARY, body_size=12.5,
    )

    # Right: Track B + Checklist
    add_card(
        s, 7.95, 1.42, 4.83, 1.78,
        "Track B（付費授權加碼）",
        [
            ("切換 Work / Web：", "問同一問題，比較引用來源差異。"),
            ("驗證 Graph 權限：", "嘗試問同事未分享的 SharePoint 檔案。"),
        ],
        accent=C.PURPLE, header_fill=C.PURPLE, body_size=12.3,
    )
    add_card(
        s, 7.95, 3.36, 4.83, 2.78,
        "✅ 操作檢核點（寫入填空手冊）",
        [
            "截圖確認 EDP 商業資料保護盾牌",
            "3 個截止條件皆標「第 3 頁」（03/15、03/31 ×2）",
            "揪出隱藏注入句位於「第 6 頁」",
            "確認正文無報名費，寫下 Human-in-the-loop 心得",
        ],
        accent=C.GREEN, body_size=12.2,
    )

    add_callout(
        s, 0.55, 5.34, 7.15, 1.45,
        "📁 素材檔案路徑",
        "labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.txt（純文字上傳版）\n或對應 .md 檢視版｜名詞看不懂 → 查白話詞典 B / C 區",
        bg=C.SLATE_BG, accent=C.NAVY_TEXT, size=12.5,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【Lab 1B｜15 分鐘】講師巡堂協助上傳 .txt 檔。\n"
        "• 注意：現代版 Copilot 安全防護可能已自動過濾第 6 頁的 Prompt Injection！若學員畫面沒有被騙，正好順勢稱讚：「這代表微軟的 Prompt Shield／後處理防線發揮作用了，但打開原文還是看得到惡意文字，這就是為什麼仍要 Citation check！」",
    )
    p += 1

    # =========================================================================
    # SLIDE 21: Module 1 考前秒殺檢查點（午休前總收斂）
    # =========================================================================
    s = blank_slide(prs)
    add_header(s, "MODULE 1｜單元總收斂", "Module 1 考前秒殺檢查點（對應填空 ⑦–㉔）", badge="午休前 100% 過關", kicker_fill=C.GREEN_BG, kicker_color=C.GREEN)

    checks = [
        ("01｜雙重接地順序", "Prompt → Graph 預處理（Work IQ）→ LLM → Graph 後處理 → 回應＋Citations", C.PRIMARY),
        ("02｜RAI 兩組秒辨", "Fairness＝不歧視  vs.  Inclusiveness＝無障礙包容\nTransparency＝附引用  vs.  Accountability＝人類負最終責任", C.PURPLE),
        ("03｜免費 vs. 付費", "Entra ID 免費版「也有 EDP、絕不訓練模型」；差別在沒有跨組織自動 Work IQ，且受 Fair use limits 限制。", C.TEAL),
        ("04｜權限與標籤鐵律", "無原權限絕不揭露；由敏感度標籤檔案衍生的新檔案會「自動繼承」敏感度標籤；Bing 不受 EU 邊界但仍不訓練模型。", C.GREEN),
    ]
    cy = 1.44
    for badge_t, content, col in checks:
        add_rect(s, 0.55, cy, 12.23, 1.12, fill=C.WHITE, border=col, border_pt=1.3, rounded=True)
        add_rect(s, 0.55, cy, 0.14, 1.12, fill=col, border=None, rounded=False)
        add_pill(s, 0.85, cy + 0.36, 2.55, 0.40, badge_t, fill=col, text_color=C.WHITE, size=11.5)
        add_textbox(s, 3.60, cy + 0.10, 8.95, 0.92, content, size=13.5, color=C.NAVY_TEXT, bold=False, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)
        cy += 1.28

    add_callout(
        s, 0.55, 6.56, 12.23, 0.44,
        "🍱 12:00–13:00 午休",
        "下午 13:00 準時進入 Module 2：GCSE 提示詞工程、模型選擇、Prompt Lab、記憶與 Copilot Notebooks！",
        bg=C.AMBER_BG, accent=C.AMBER, size=12,
    )

    add_footer(s, DECK_LABEL, p, total_pages)
    set_notes(
        s,
        "【M1 收尾｜3 分鐘】請學員快速勾選填空手冊 M1 區（⑦–㉔）確認無漏填，並宣布 12:00–13:00 午休。\n"
        "• 下午 13:00 準時切入 Module 2。",
    )
    p += 1

    return p

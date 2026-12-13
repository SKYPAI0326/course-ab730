#!/usr/bin/env python3
"""Day 2 + Sprint HTML slides data module (S32-S55) — Slidev minimalist whiteboard style."""

from __future__ import annotations

import re
from typing import Any


def _md_inline(s: str) -> str:
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', s)
    return s


def get_day2_slides(traps: list[dict[str, str]]) -> list[dict[str, Any]]:
    """Return low-density Slidev-style slide definitions S32..S55 for Day 2 + Sprint."""
    trap_titles = "\n".join(
        f"<li class=\"frag\"><strong>{_md_inline(tr['title'].rstrip('：:'))}</strong></li>"
        for tr in traps
    )
    trap_notes_detail = "\n".join(
        f"• {tr['title']} {tr['detail']}"
        for tr in traps
    )

    svg_meetings = """
    <figure class="diagram-hero">
      <svg viewBox="0 0 760 138" width="100%" role="img" aria-label="Teams 會議全生命週期四工具時間軸">
        <rect x="8" y="22" width="166" height="96" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
        <text x="91" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#556372">會前準備</text>
        <text x="91" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2d3b48">Prepare for meeting</text>
        <text x="91" y="90" text-anchor="middle" font-size="11" fill="#556372">信件・背景・建議提問</text>
        <rect x="192" y="10" width="182" height="58" rx="10" fill="#f8efe0" stroke="#cfb68a" stroke-width="1.5"/>
        <text x="283" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#6b4e1e">會中公開｜Facilitator</text>
        <text x="283" y="53" text-anchor="middle" font-size="10.8" fill="#8c6930">排程限定・Loop 筆記＋計時</text>
        <rect x="192" y="76" width="182" height="54" rx="10" fill="#e6eff7" stroke="#9ab5ce" stroke-width="1.5"/>
        <text x="283" y="99" text-anchor="middle" font-size="12" font-weight="800" fill="#1e3a5f">會中私密｜側邊欄 Copilot</text>
        <text x="283" y="117" text-anchor="middle" font-size="10.8" fill="#476b8a">遲到補進度・僅本人可見</text>
        <rect x="392" y="22" width="174" height="96" rx="10" fill="#e7f3ec" stroke="#97bba7" stroke-width="1.5"/>
        <text x="479" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#244f3c">會後覆盤</text>
        <text x="479" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#244f3c">Intelligent Recap</text>
        <text x="479" y="90" text-anchor="middle" font-size="11" fill="#2f6b50">摘要・待辦・@提及</text>
        <rect x="584" y="22" width="168" height="96" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
        <text x="668" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#556372">會後延伸共編</text>
        <text x="668" y="68" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2d3b48">Copilot Pages</text>
        <text x="668" y="90" text-anchor="middle" font-size="11" fill="#556372">Loop 畫布・可外部訪客</text>
      </svg>
      <figcaption class="diagram-caption">圖 3｜公開筆記用 Facilitator／Pages，私密補進度用側邊欄 Copilot</figcaption>
    </figure>
    """

    svg_cowork = """
    <figure class="diagram-hero">
      <svg viewBox="0 0 760 156" width="100%" role="img" aria-label="Cowork 任務生命週期與四大安全控制">
        <defs>
          <marker id="slideArr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#8c96a0"/>
          </marker>
        </defs>
        <rect x="8" y="18" width="170" height="118" rx="10" fill="#e6eff7" stroke="#9ab5ce" stroke-width="1.5"/>
        <text x="93" y="46" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a5f">1. Plan（計畫）</text>
        <text x="93" y="70" text-anchor="middle" font-size="11.5" fill="#2d3b48">拆解多步驟清單</text>
        <text x="93" y="92" text-anchor="middle" font-size="10.8" fill="#476b8a">GCC 必先顯示完整計畫</text>
        <line x1="180" y1="77" x2="206" y2="77" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr2)"/>
        <rect x="210" y="10" width="336" height="134" rx="10" fill="#f8efe0" stroke="#cfb68a" stroke-width="1.5"/>
        <text x="378" y="34" text-anchor="middle" font-size="13" font-weight="800" fill="#6b4e1e">2. Progress（四大安全控制）</text>
        <text x="378" y="54" text-anchor="middle" font-size="10.8" fill="#8c6930">Progress bar・Step-by-step log・Input &amp; Output folder</text>
        <rect x="224" y="66" width="148" height="32" rx="6" fill="#fcfbf9" stroke="#d5cfc2"/>
        <text x="298" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#2d3b48">Pause - soft 軟暫停</text>
        <rect x="384" y="66" width="148" height="32" rx="6" fill="#f9e6e6" stroke="#d49e9e"/>
        <text x="458" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#8c3b3b">Pause - hard 硬暫停</text>
        <rect x="224" y="104" width="148" height="32" rx="6" fill="#e7f3ec" stroke="#97bba7"/>
        <text x="298" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#244f3c">Approval Gate 核准</text>
        <rect x="384" y="104" width="148" height="32" rx="6" fill="#e6eff7" stroke="#9ab5ce"/>
        <text x="458" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1e3a5f">Browser Hand-off</text>
        <line x1="548" y1="77" x2="574" y2="77" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr2)"/>
        <rect x="578" y="18" width="174" height="118" rx="10" fill="#e7f3ec" stroke="#97bba7" stroke-width="1.5"/>
        <text x="665" y="46" text-anchor="middle" font-size="13" font-weight="800" fill="#244f3c">3. Results（結果）</text>
        <text x="665" y="70" text-anchor="middle" font-size="11.5" fill="#2d3b48">Output folder 下載</text>
        <text x="665" y="92" text-anchor="middle" font-size="10.8" fill="#2f6b50">Automations 管排程</text>
      </svg>
      <figcaption class="diagram-caption">圖 4｜中/高風險必經 Approval Gate；遇 MFA/CAPTCHA/付款交還人類</figcaption>
    </figure>
    """

    return [
        # S32 Day 2 Section
        {
            "id": "S32",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:00–09:05",
            "durationMin": 5,
            "title": "Day 2 決勝日｜內容協作、Agents 與取證",
            "kicker": "DAY 2｜DOMAIN 3 & 4 ＋ SPRINT ＋ EXAM",
            "layout": "section",
            "blanks": [],
            "html": """
            <div class="sec-watermark">D2</div>
            <ul class="whiteboard-list">
              <li class="frag"><span class="hl">09:00–10:30</span> Module 3｜連接器・Excel 三查・會議</li>
              <li class="frag"><span class="hl-sage">10:40–12:00</span> Module 4｜五大代理・Cowork・Skills</li>
              <li class="frag"><span class="hl-warn">13:00–16:00</span> 6 大快篩 → 45m 模考 → 正式考照</li>
            </ul>
            """,
            "notes": (
                "【Day 2 開場｜5 分鐘】快速回顧 Day 1 重點（Graph、EDP、GCSE、Notebooks），準備填寫手冊 ㊴–62。"
            ),
        },
        # S33
        {
            "id": "S33",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:05–09:13",
            "durationMin": 8,
            "title": "兩個早上常見的慘劇：怎麼救？",
            "kicker": "MODULE 3｜開場破冰",
            "layout": "statement",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li>桌面打開 <code class="inline-code">Q4業績.xlsx</code>，Excel Copilot 按鈕卻<span class="hl-danger">整顆反灰</span>！</li>
              <li class="frag">開會遲到 20 分鐘，在聊天室打 <code class="inline-code">@Facilitator</code> 補進度，結果<span class="hl-warn">全場主管都看到了</span>！</li>
            </ol>
            """,
            "revealTitle": "雙慘劇標準解法",
            "revealHtml": (
                '① <strong>Excel 三查</strong>：存雲端 → <strong>AutoSave ON</strong> → <strong><code class="inline-code">Ctrl+T</code> Excel Table</strong>。<br>'
                '② <strong>遲到私密補進度</strong>：點個人 <strong>Teams 側邊欄 Copilot</strong>（只有自己看得到）。'
            ),
            "notes": (
                "【故事互動｜8 分鐘】讓大家先猜原因，按 R 揭曉後正式進入 Module 3。"
            ),
        },
        # S34
        {
            "id": "S34",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:13–09:27",
            "durationMin": 14,
            "title": "外部系統連接器：Synced vs. Federated",
            "kicker": "MODULE 3｜COPILOT CONNECTORS",
            "layout": "compare",
            "blanks": ["39", "40", "41", "42"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">Synced（同步）</span></div>
                <ul class="whiteboard-list">
                  <li>進 <strong>Graph 建索引</strong></li>
                  <li>✅ 語意搜尋</li>
                  <li>地端裝 <strong>Connector Agent</strong></li>
                  <li>SOP・Wiki・地端</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-sage">Federated（聯邦）</span></div>
                <ul class="whiteboard-list">
                  <li><span class="hl-warn">不落地索引</span></li>
                  <li><strong>MCP API ＋ OAuth 2.0</strong></li>
                  <li>❌ 無語意索引</li>
                  <li>CRM・即時工單</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 3｜14 分鐘】填空對答：㊴ = Synced、㊵ = Agent（Microsoft Graph Connector Agent）、㊶ = Federated、㊷ = OAuth 2.0。\n"
                "• 重要前置鐵律：連接器會完整繼承來源系統的 ACL 權限，導入前務必先清理來源系統權限！"
            ),
        },
        # S35
        {
            "id": "S35",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:27–09:40",
            "durationMin": 13,
            "title": "Excel 反灰三查排錯順序",
            "kicker": "MODULE 3｜EXCEL COPILOT",
            "layout": "steps",
            "blanks": ["43", "44"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">01</div>
                <h3>檔案在雲端</h3>
                <p>OneDrive / SharePoint<br>（本機檔不可用）</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">02</div>
                <h3>AutoSave = ON</h3>
                <p><span class="hl-warn">未被 SharePoint 簽出</span><br>（Checked-out 關閉）</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">03</div>
                <h3>Excel Table</h3>
                <p><span class="hl"><code class="inline-code">Ctrl + T</code></span><br>無合併・無空標・無小計</p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 3｜13 分鐘】填空對答：㊸ = AutoSave、㊹ = Table（Ctrl+T）、44a = T。\n"
                "• 特別強調：檔案在 SharePoint 若處於 Checked-out（簽出鎖定）狀態，AutoSave 會關閉導致反灰。"
            ),
        },
        # S36
        {
            "id": "S36",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:40–09:54",
            "durationMin": 14,
            "title": "Word / PPT / Outlook 與視覺雙重驗證",
            "kicker": "MODULE 3｜跨 APP 實戰",
            "layout": "steps",
            "blanks": ["45", "46"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">W/P</div>
                <h3>品牌與生圖</h3>
                <p><strong>Brand Kit</strong><br><strong>Designer / Image Generation</strong></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">🔍</div>
                <h3>Interpret &amp; Validate</h3>
                <p><span class="hl">數據真實＋無障礙</span></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">✉️</div>
                <h3>Outlook 輔助</h3>
                <p>Schedule / <strong>Coaching by Copilot</strong><br><span class="hl-danger">Legacy 不支援</span></p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 3｜14 分鐘】填空對答：㊺ = 讀者感受（Coaching by Copilot 三維度：語氣、清晰度、讀者感受）、㊻ = Legacy。\n"
                "• 細節提醒：Designer / Image Generation 可指定 16:9 或 1:1；Word 支援 Draft with Copilot（參照 ≥ 3 雲端檔）。"
            ),
        },
        # S37
        {
            "id": "S37",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "09:54–10:08",
            "durationMin": 14,
            "title": "Teams 會議四階段：公開 vs. 私密",
            "kicker": "MODULE 3｜MEETING LIFECYCLE",
            "layout": "diagram",
            "blanks": ["47", "48", "49"],
            "html": f"""
            {svg_meetings}
            <p class="one-line-punch frag"><span class="hl-warn">Facilitator</span>（排程／Teams Rooms・公開）｜ <span class="hl">側邊欄</span>（私密）｜ <span class="hl-sage">Intelligent Recap</span>（會後 @提及）</p>
            """,
            "notes": (
                "【Module 3｜14 分鐘】填空對答：㊼ = 排程、㊽ = 側邊欄、㊾ = Recap。\n"
                "• 口述補齊：會前 Prepare for a meeting 彙整與會者背景與建議提問；Facilitator 支援排程會議與 Teams Rooms，不支援即時會議，可 @Facilitator 設獨立計時器，正式文件改存 OneDrive。"
            ),
        },
        # S38
        {
            "id": "S38",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "10:08–10:15",
            "durationMin": 7,
            "title": "Copilot Pages：唯一支援外部訪客共編",
            "kicker": "MODULE 3｜COPILOT PAGES",
            "layout": "compare",
            "blanks": ["50"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl-sage">Copilot Pages</span></div>
                <ul class="whiteboard-list">
                  <li>Chat → <strong>Edit in Pages</strong></li>
                  <li>Microsoft Loop 持久畫布</li>
                  <li><span class="hl-sage">✅ 支援外部 Guest 訪客</span></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-danger">Copilot Notebooks</span></div>
                <ul class="whiteboard-list">
                  <li>專案多檔受控書房</li>
                  <li>對話紀錄各自私密</li>
                  <li><span class="hl-danger">❌ 限組織內部成員</span></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 3｜7 分鐘】填空對答：㊿ = Page。\n"
                "• 考題出現「要與外部廠商同步共編 AI 內容」→ 秒選 Copilot Pages！"
            ),
        },
        # S39 Lab 3
        {
            "id": "S39",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "10:15–10:26",
            "durationMin": 11,
            "title": "🧪 Lab 3B｜Excel 髒資料清理急診室",
            "kicker": "LAB 3A & 3B｜實機排錯 11m",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ul class="whiteboard-list">
              <li>開啟素材：<a class="asset-pill" href="../../labs-assets/Lab3_待清理行銷報表_髒資料.xlsx" target="_blank" rel="noopener noreferrer">📊 Lab3_待清理行銷報表_髒資料.xlsx</a></li>
              <li class="frag">抓出：<strong>合併儲存格、空白標題、小計列</strong>，轉為 <code class="inline-code">Ctrl+T</code> 表格</li>
              <li class="frag"><strong>Lab 3A 快問</strong>：地端 SOP 語意搜尋選？遲到私密問進度選？</li>
            </ul>
            """,
            "revealTitle": "Lab 3A / 3B 解答揭曉",
            "revealHtml": (
                '• <strong>Lab 3A</strong>：Synced ＋ Connector Agent；Teams 側邊欄 Copilot。<br>'
                '• <strong>Lab 3B 盤點</strong>：<strong>14 處</strong>合併・<strong>3 列</strong>小計（＋1 總計）・<strong>2 個</strong>空白標題 → 清為 7 欄×18 列 <code class="inline-code">tblQ4Marketing</code>。'
            ),
            "notes": (
                "【Lab 3｜11 分鐘】不發給學生解答版 Excel，請他們親自清出 14 處合併與 3 列小計，按 R 對答案。"
            ),
        },
        # S40
        {
            "id": "S40",
            "day": 2,
            "section": "Module 3",
            "timeSlot": "10:26–10:30",
            "durationMin": 4,
            "title": "Module 3 秒殺 4 句口訣（課間休息）",
            "kicker": "MODULE 3｜CHECKPOINT",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li>語意地端 → <span class="hl">Synced</span>；即時不落地 → <span class="hl-sage">Federated</span>（先清 ACL）</li>
              <li class="frag">Excel 反灰三查：雲端 → <strong>AutoSave</strong> → <strong>Ctrl+T</strong></li>
              <li class="frag">舊版 <strong>Legacy Outlook</strong> 不支援；<strong>Pages</strong> 可外部訪客</li>
            </ol>
            """,
            "notes": (
                "【Module 3 收官｜4 分鐘】快速朗讀後休息 10 分鐘（10:30–10:40），回來進入 2026 新考綱核心 Module 4！"
            ),
        },
        # S41 Section M4
        {
            "id": "S41",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "10:40–10:43",
            "durationMin": 3,
            "title": "Module 4｜預建代理與 Copilot Cowork",
            "kicker": "DOMAIN 4｜官方配重 20–25%（2026 全新核心）",
            "layout": "section",
            "blanks": [],
            "html": """
            <div class="sec-watermark">04</div>
            <ul class="whiteboard-list">
              <li class="frag"><span class="hl">Agents</span> 五大預建代理紅線 ＋ Custom Agent（≤ 20 來源）</li>
              <li class="frag"><span class="hl-warn">Cowork</span> 三階段生命週期・四大安全控制・GCC 差異</li>
              <li class="frag"><span class="hl-sage">Skills</span> <code class="inline-code">SKILL.md</code> 數字規格 ＋ Lab 4A &amp; 4B</li>
            </ul>
            """,
            "notes": (
                "【Module 4 開場｜3 分鐘】強調本單元佔比 20–25%，且全數是 2026/10/20 新考綱核心，舊題庫完全沒考過。"
            ),
        },
        # S42
        {
            "id": "S42",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "10:43–10:50",
            "durationMin": 7,
            "title": "交辦 Cowork 寄違約警告信：會失控嗎？",
            "kicker": "MODULE 4｜安全護欄破冰",
            "layout": "statement",
            "blanks": [],
            "html": """
            <p class="big-question">經理指派 <strong>Copilot Cowork</strong>：整理遲交清單 → 做簡報 → <span class="hl-danger">寄違約警告信</span></p>
            <ol class="story-list-wb">
              <li class="frag">① Cowork 會趁沒看內容時，就擅自把信寄出去嗎？</li>
              <li class="frag">② 做到一半發現抓錯年份，能立刻喊停省額度嗎？</li>
            </ol>
            """,
            "revealTitle": "Cowork 兩道安全鎖",
            "revealHtml": (
                "① <strong>絕不擅自寄信</strong>：寄信/排程/發文必觸發 <strong>Approval Gate</strong> 等人工核准。<br>"
                "② <strong>隨時喊停</strong>：可選 <strong>Pause - soft</strong>（做完這步停）或 <strong>Pause - hard</strong>（立刻中止）。"
            ),
            "notes": (
                "【故事互動｜7 分鐘】先問大家直覺，按 R 揭曉答案，帶出「AI 跑腿但人類握緊方向盤」。"
            ),
        },
        # S43
        {
            "id": "S43",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "10:50–11:04",
            "durationMin": 14,
            "title": "五大預建代理角色卡與排除紅線",
            "kicker": "MODULE 4｜PREBUILT AGENTS",
            "layout": "table",
            "blanks": ["51", "52", "53"],
            "html": """
            <table class="wb-table">
              <thead><tr><th style="width:28%">代理</th><th style="width:36%">專長</th><th>紅線（❌）</th></tr></thead>
              <tbody>
                <tr><td><strong>Analyst</strong></td><td><strong>Python</strong> 統計圖</td><td>不吃純文字</td></tr>
                <tr class="frag"><td><strong>Researcher</strong></td><td>Work IQ＋網頁調研</td><td>非秒級問答</td></tr>
                <tr class="frag"><td><strong>Writing Coach</strong></td><td>改<strong>既有草稿</strong></td><td>不從零寫</td></tr>
                <tr class="frag"><td><strong>Prompt Coach</strong></td><td>改寫提示詞</td><td><span class="hl-danger">只改不做！</span></td></tr>
                <tr class="frag"><td><strong>Idea Coach</strong></td><td>SWOT 辯證</td><td>不跨 App</td></tr>
              </tbody>
            </table>
            <p class="one-line-punch frag"><code class="inline-code">Filter chats by agents</code></p>
            """,
            "notes": (
                "【Module 4｜14 分鐘】填空對答：(51) = Python、(52) = 既有、(53) = 執行。\n"
                "• 考場必殺：看到 Prompt Coach，記得它「只幫你寫好提示詞，絕對不會幫你完成任務」。"
            ),
        },
        # S44
        {
            "id": "S44",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:04–11:12",
            "durationMin": 8,
            "title": "預建代理 vs. Custom Agent（20 來源紅線）",
            "kicker": "MODULE 4｜CUSTOM AGENT",
            "layout": "compare",
            "blanks": ["54"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">Prebuilt Agents</span></div>
                <ul class="whiteboard-list">
                  <li>通用商務能力</li>
                  <li><strong>開箱即用</strong>免維護</li>
                  <li>免建置知識邊界</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-warn">Custom Agent</span></div>
                <ul class="whiteboard-list">
                  <li>嚴格限定 <span class="hl-warn">≤ 20 個知識來源</span></li>
                  <li>固定 SOP 分發全團隊</li>
                  <li>Agent Builder / Studio</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 4｜8 分鐘】填空對答：(54) = 20。\n"
                "• 考題觸發字：看到「只能看指定 5 份規範回答、規模化發布給全公司」→ 選 Custom Agent。"
            ),
        },
        # S45
        {
            "id": "S45",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:12–11:20",
            "durationMin": 8,
            "title": "Copilot Cowork：跨 App 能力與計費規格",
            "kicker": "MODULE 4｜AGENTIC EXECUTION",
            "layout": "compare",
            "blanks": ["55", "56"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">跨 App 執行</span></div>
                <ul class="whiteboard-list">
                  <li>信件・排程・建檔・Teams・瀏覽器</li>
                  <li><code class="inline-code">/</code> 帶入歷史對話</li>
                  <li><strong>Automations</strong>：<span class="hl-sage">Event-driven tasks</span></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-warn">開通與計費</span></div>
                <ul class="whiteboard-list">
                  <li><span class="hl-danger">預設關閉</span>（管理員開）</li>
                  <li>消耗 <span class="hl-warn">Copilot Credits</span></li>
                  <li>錯方向快按硬暫停</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 4｜8 分鐘】填空對答：(55) = 關閉、(56) = Credits。\n"
                "• 補齊 2026 考綱細節：Automations 分頁統一管理排程與事件驅動任務（Event-driven tasks）。"
            ),
        },
        # S46
        {
            "id": "S46",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:20–11:32",
            "durationMin": 12,
            "title": "Cowork 三階段生命週期與四大安全控制",
            "kicker": "MODULE 4｜安全架構",
            "layout": "diagram",
            "blanks": ["57", "58"],
            "html": f"""
            {svg_cowork}
            <p class="one-line-punch frag"><span class="hl">軟停</span>＝做完這步 ｜ <span class="hl-danger">硬停</span>＝立刻中止 ｜ <strong>Browser Hand-off</strong> 交還 <strong>MFA / CAPTCHA / 付款</strong></p>
            """,
            "notes": (
                "【Module 4｜12 分鐘】填空對答：(57) = 硬、(58) = 付款。\n"
                "• 強調 Progress 介面元素：Progress bar、Step-by-step log、Input & Output folder；高風險或不可逆動作必先經 Approval Gate。"
            ),
        },
        # S47
        {
            "id": "S47",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:32–11:40",
            "durationMin": 8,
            "title": "Cowork 三大禁區與 GCC 兩大差異",
            "kicker": "MODULE 4｜合規與政府雲",
            "layout": "compare",
            "blanks": ["62"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl-danger">🚫 三大不適用高風險場景</span></div>
                <ul class="whiteboard-list">
                  <li>1. 正式法律訴訟文件提交</li>
                  <li>2. 醫療診斷決策</li>
                  <li>3. 未經審批的金融交易</li>
                  <li class="frag"><span class="hl">Unified audit log</span> 記錄瀏覽器操作</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-warn">🏛️ GCC（政府社群雲）差異</span></div>
                <ul class="whiteboard-list">
                  <li>1. 執行前必先顯示<strong>完整計畫</strong></li>
                  <li>2. 使用者<span class="hl-danger">無法留下 Comments</span></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 4｜8 分鐘】填空對答：(62) = 完整計畫。\n"
                "• 補充：Cowork 繼承使用者 Conditional Access 條件存取原則，所有瀏覽器動作皆寫入 Unified audit log。"
            ),
        },
        # S48
        {
            "id": "S48",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:40–11:50",
            "durationMin": 10,
            "title": "Prebuilt Skills vs. Custom Skills（必背數字）",
            "kicker": "MODULE 4｜SKILLS 規格",
            "layout": "compare",
            "blanks": ["59", "60", "61"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">Prebuilt vs. Custom</span></div>
                <ul class="whiteboard-list">
                  <li><strong>Prebuilt Skills</strong> 開箱用</li>
                  <li><code class="inline-code">Plugins &gt; Add &gt; New skill</code></li>
                  <li><code class="inline-code">.../skills/&lt;name&gt;/SKILL.md</code></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-warn">上限與評分</span></div>
                <ul class="whiteboard-list">
                  <li><span class="hl-warn">50 個｜1M｜20 附｜10M</span></li>
                  <li><span class="hl-danger">Mobile 不支援</span>・必人審</li>
                  <li>100 分：… / <strong>Robustness</strong></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 4｜10 分鐘】填空對答：(59) = SKILL.md、(60) = 50；1 MB；20；10 MB；不、(61) = Robustness。\n"
                "• 四維靜態檢查各 25 分（不執行程式碼）：Trigger clarity、Instruction specificity、Scope boundaries、Robustness。"
            ),
        },
        # S49 Lab 4
        {
            "id": "S49",
            "day": 2,
            "section": "Module 4",
            "timeSlot": "11:50–12:00",
            "durationMin": 10,
            "title": "🧪 Lab 4A & 4B｜代理點將與 SKILL.md 自評",
            "kicker": "LAB 4A & 4B｜午餐前實戰 10m",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ul class="whiteboard-list">
              <li><strong>4A(1)</strong>：Python（?）/ 改寫（?）/ 調研（?）/ 改草稿（?）/ SWOT（?）</li>
              <li class="frag"><strong>4A(2)</strong>：立刻止血（?）/ 遇 CAPTCHA 與 MFA（?）</li>
              <li class="frag"><strong>4B</strong>：<a class="asset-pill" href="../../labs-assets/Lab4_CustomSkill_SKILL_範本.md" target="_blank" rel="noopener noreferrer">📄 SKILL.md 範本</a>（自評 4 維）</li>
            </ul>
            """,
            "revealTitle": "Lab 4A 解答與 4B 常見扣分",
            "revealHtml": (
                "• <strong>4A</strong>：(a) Analyst (b) Prompt Coach (c) Researcher (d) Writing Coach (e) Idea Coach｜<strong>硬暫停</strong>｜<strong>Browser Hand-off</strong>。<br>"
                "• <strong>4B 常見扣分</strong>：未寫何時不用、缺檔名格式、未禁寄外信、缺錯誤處理。"
            ),
            "notes": (
                "【Lab 4｜10 分鐘】對完答案確認手冊 1–62 全數填妥，宣布午餐休息至 13:00。"
            ),
        },
        # S50 Section Sprint
        {
            "id": "S50",
            "day": 2,
            "section": "考前衝刺",
            "timeSlot": "13:00–13:03",
            "durationMin": 3,
            "title": "考前 3 小時衝刺：快篩 → 模考 → 取證",
            "kicker": "FINAL SPRINT｜13:00–16:00",
            "layout": "section",
            "blanks": [],
            "html": """
            <div class="sec-watermark">GO</div>
            <div class="step-flow">
              <div class="step-item"><div class="step-num">13:00</div><h3>6 大快篩</h3><p>易混淆矩陣＋6 鐵律</p></div>
              <div class="step-item frag"><div class="step-num">13:15</div><h3>45m 全真模考</h3><p>＋ Exam Sandbox</p></div>
              <div class="step-item frag"><div class="step-num">15:05</div><h3>正式考照</h3><p>Exam AB-730 拿徽章</p></div>
            </div>
            """,
            "notes": (
                "【衝刺開場｜3 分鐘】請同學翻開手冊最後一頁《考前 1 頁紙》，用 12 分鐘做最後高頻易混淆快篩。"
            ),
        },
        # S51
        {
            "id": "S51",
            "day": 2,
            "section": "考前衝刺",
            "timeSlot": "13:03–13:08",
            "durationMin": 5,
            "title": "6 大易混淆快篩（上）：畫布 × 連接器 × 會議",
            "kicker": "SPRINT｜對照一、二、三",
            "layout": "steps",
            "blanks": [],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">1</div>
                <h3>畫布 / 書房 / 排程</h3>
                <p><span class="hl-sage">Pages 可 Guest</span><br>Notebook 私密・排程無手機</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">2</div>
                <h3>Synced / Federated</h3>
                <p>語意 → <span class="hl">Synced</span><br>即時不落地 → <strong>Federated</strong></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">3</div>
                <h3>會議三工具</h3>
                <p>公開 → <strong>Facilitator</strong><br>私密 → 側邊欄｜後 → Recap</p>
              </div>
            </div>
            """,
            "notes": (
                "【易混淆快篩上｜5 分鐘】口頭抽問確認：外部訪客共編選誰？（Pages）即時不落地選誰？（Federated）遲到私密補進度選誰？（側邊欄）"
            ),
        },
        # S52
        {
            "id": "S52",
            "day": 2,
            "section": "考前衝刺",
            "timeSlot": "13:08–13:12",
            "durationMin": 4,
            "title": "6 大易混淆快篩（下）：五代理 × 記憶 × Cowork",
            "kicker": "SPRINT｜對照四、五、六",
            "layout": "steps",
            "blanks": [],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">4</div>
                <h3>五代理</h3>
                <p><span class="hl-danger">Prompt 只改不做</span><br>Analyst 跑 Python</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">5</div>
                <h3>記憶治理</h3>
                <p>不適用 Agents<br>關洞察 <strong>30 天</strong>復原</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">6</div>
                <h3>Cowork 安全</h3>
                <p>軟停做完・硬停立刻<br>MFA/付款交還人</p>
              </div>
            </div>
            """,
            "notes": (
                "【易混淆快篩下｜4 分鐘】快速抽問：Temporary Chat 公司 IT 在 Retention 期間查得到嗎？（查得到！）"
            ),
        },
        # S53 Dynamic Traps
        {
            "id": "S53",
            "day": 2,
            "section": "考前衝刺",
            "timeSlot": "13:12–13:15",
            "durationMin": 3,
            "title": "考前排錯 6 大鐵律（知識庫 07 同步）",
            "kicker": "SPRINT｜EXAM TRAP CHECKLIST",
            "layout": "table",
            "blanks": [],
            "html": f"""
            <ol class="story-list-wb">{trap_titles}</ol>
            """,
            "notes": (
                "【6 大鐵律詳細口述（與知識庫 07 同步）】\n" + trap_notes_detail
            ),
        },
        # S54 Mock Exam + Sandbox
        {
            "id": "S54",
            "day": 2,
            "section": "考前衝刺",
            "timeSlot": "13:15–14:45",
            "durationMin": 90,
            "title": "45 分鐘全真模考 ＋ Exam Sandbox 實機體驗",
            "kicker": "SPRINT｜MOCK EXAM & AKA.MS/EXAMDEMO",
            "layout": "compare",
            "blanks": [],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">13:15｜45m 模考</span></div>
                <ul class="whiteboard-list">
                  <li>四題型・目標 <span class="hl-sage">≥ 80%</span></li>
                  <li><a class="asset-pill" href="../../web-quiz-app/index.html" target="_blank" rel="noopener noreferrer">🎯 全真模考網頁</a></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-warn">14:40｜Sandbox</span></div>
                <ul class="whiteboard-list">
                  <li>練習 <strong>Mark for Review</strong></li>
                  <li><a class="asset-pill" href="https://aka.ms/examdemo" target="_blank" rel="noopener noreferrer">🧪 aka.ms/examdemo</a></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【模考與 Sandbox｜90 分鐘】13:15–14:00 計時 45 分鐘全真作答；14:00–14:40 錯題逐題解析；14:40–14:45 開啟 aka.ms/examdemo 熟悉考試 UI。"
            ),
        },
        # S55 Official Exam & Badge
        {
            "id": "S55",
            "day": 2,
            "section": "正式考照",
            "timeSlot": "15:05–16:00",
            "durationMin": 55,
            "title": "核心數字總速記卡 ＋ 正式取證領徽章",
            "kicker": "CERTIFICATION｜15:05–16:00 祝高分通過！",
            "layout": "steps",
            "blanks": [],
            "html": """
            <div class="big-num-grid">
              <div class="big-stat"><div class="big-num">45 / 700</div><div class="big-lbl">分鐘 / 及格</div></div>
              <div class="big-stat"><div class="big-num">20 / 30</div><div class="big-lbl">來源 / 復原天</div></div>
              <div class="big-stat"><div class="big-num">50·1M·20·10M</div><div class="big-lbl">Skills 上限</div></div>
              <div class="big-stat"><div class="big-num">100</div><div class="big-lbl">Report 滿分</div></div>
            </div>
            <hr class="thin-rule"/>
            <p class="one-line-punch frag">卡題先選＋<strong>Mark for Review</strong> ｜ 考後赴 <strong>Microsoft Learn</strong> 領徽章 🎉</p>
            """,
            "notes": (
                "【正式考照與結業｜55 分鐘】15:05 準時開考 45 分鐘；15:50–16:00 協助通過學員於 Microsoft Learn Profile 領取「Microsoft Certified: AI Business Professional」徽章並分享至 LinkedIn。"
            ),
        },
    ]

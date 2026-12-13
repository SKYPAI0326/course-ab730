#!/usr/bin/env python3
"""Day 1 HTML slides data module (S01-S31) — Slidev minimalist whiteboard style."""

from __future__ import annotations

import re
from typing import Any


def _md_inline(s: str) -> str:
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', s)
    return s


def _short_campus(s: str) -> str:
    """Keep foundation table ultra-scannable on the whiteboard."""
    txt = _md_inline(s)
    if len(re.sub(r"<[^>]+>", "", txt)) > 30:
        txt = re.split(r"[，。；]", txt)[0]
    return txt


def get_day1_slides(foundations: list[dict[str, str]]) -> list[dict[str, Any]]:
    """Return low-density Slidev-style slide definitions S01..S31 for Day 1."""
    found_rows = "\n".join(
        f"<tr><td><strong>{_md_inline(r['enterprise'])}</strong></td>"
        f"<td>{_md_inline(r['campus'])}</td>"
        f"<td>{_short_campus(r['summary'])}</td></tr>"
        for r in foundations
    )

    svg_grounding = """
    <figure class="diagram-hero">
      <svg viewBox="0 0 760 132" width="100%" role="img" aria-label="雙重接地架構資料流程圖">
        <defs>
          <marker id="slideArr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#8c96a0"/>
          </marker>
        </defs>
        <rect x="6" y="24" width="112" height="76" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
        <text x="62" y="54" text-anchor="middle" font-size="13.5" font-weight="700" fill="#2d3b48">1. Prompt</text>
        <text x="62" y="75" text-anchor="middle" font-size="11.5" fill="#556372">使用者提問</text>
        <line x1="120" y1="62" x2="146" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr1)"/>
        <rect x="150" y="16" width="152" height="92" rx="10" fill="#e6eff7" stroke="#9ab5ce" stroke-width="1.6"/>
        <text x="226" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a5f">2. Graph 預處理</text>
        <text x="226" y="66" text-anchor="middle" font-size="11.5" fill="#476b8a">查權限・撈 Work IQ</text>
        <text x="226" y="84" text-anchor="middle" font-size="11" fill="#476b8a">第一步接地（守門）</text>
        <line x1="304" y1="62" x2="330" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr1)"/>
        <rect x="334" y="24" width="116" height="76" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.4"/>
        <text x="392" y="54" text-anchor="middle" font-size="13.5" font-weight="800" fill="#2d3b48">3. LLM 推理</text>
        <text x="392" y="75" text-anchor="middle" font-size="11.5" fill="#556372">大腦組織答案</text>
        <line x1="452" y1="62" x2="478" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr1)"/>
        <rect x="482" y="16" width="144" height="92" rx="10" fill="#e7f3ec" stroke="#97bba7" stroke-width="1.6"/>
        <text x="554" y="45" text-anchor="middle" font-size="13" font-weight="800" fill="#244f3c">4. Graph 後處理</text>
        <text x="554" y="66" text-anchor="middle" font-size="11.5" fill="#2f6b50">合規 / DLP 把關</text>
        <text x="554" y="84" text-anchor="middle" font-size="11" fill="#2f6b50">第二步接地</text>
        <line x1="628" y1="62" x2="652" y2="62" stroke="#8c96a0" stroke-width="1.6" marker-end="url(#slideArr1)"/>
        <rect x="656" y="24" width="98" height="76" rx="10" fill="#e7f3ec" stroke="#97bba7" stroke-width="1.4"/>
        <text x="705" y="54" text-anchor="middle" font-size="13" font-weight="800" fill="#244f3c">5. 回應</text>
        <text x="705" y="75" text-anchor="middle" font-size="11.5" fill="#2f6b50">＋Citations</text>
      </svg>
      <figcaption class="diagram-caption">圖 1｜Copilot 雙重接地：進去前過門禁，出來前驗合規</figcaption>
    </figure>
    """

    svg_experiences = """
    <figure class="diagram-hero">
      <svg viewBox="0 0 760 116" width="100%" role="img" aria-label="四大工作介面階梯圖">
        <rect x="8" y="14" width="172" height="88" rx="10" fill="#e6eff7" stroke="#9ab5ce" stroke-width="1.5"/>
        <text x="94" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a5f">① Think with Chat</text>
        <text x="94" y="63" text-anchor="middle" font-size="12" fill="#2d3b48">Copilot Chat</text>
        <text x="94" y="83" text-anchor="middle" font-size="11" fill="#476b8a">討論・摘要・比對</text>
        <rect x="198" y="14" width="172" height="88" rx="10" fill="#e7f3ec" stroke="#97bba7" stroke-width="1.5"/>
        <text x="284" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#244f3c">② Create in Apps</text>
        <text x="284" y="63" text-anchor="middle" font-size="12" fill="#2d3b48">M365 Apps</text>
        <text x="284" y="83" text-anchor="middle" font-size="11" fill="#2f6b50">畫布即時改寫創作</text>
        <rect x="388" y="14" width="172" height="88" rx="10" fill="#f6f7f8" stroke="#c8cdd3" stroke-width="1.5"/>
        <text x="474" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#2d3b48">③ Delegate Cowork</text>
        <text x="474" y="63" text-anchor="middle" font-size="12" fill="#2d3b48">Copilot Cowork</text>
        <text x="474" y="83" text-anchor="middle" font-size="11" fill="#556372">跨 App 多步跑腿</text>
        <rect x="578" y="14" width="174" height="88" rx="10" fill="#f8efe0" stroke="#cfb68a" stroke-width="1.5"/>
        <text x="665" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="#6b4e1e">④ Scale Agents</text>
        <text x="665" y="63" text-anchor="middle" font-size="12" fill="#2d3b48">Prebuilt / Custom</text>
        <text x="665" y="83" text-anchor="middle" font-size="11" fill="#8c6930">專人助教規模分發</text>
      </svg>
      <figcaption class="diagram-caption">圖 2｜想（Chat）→ 做（Apps）→ 託（Cowork）→ 量產（Agents）</figcaption>
    </figure>
    """

    return [
        # S01
        {
            "id": "S01",
            "day": 1,
            "section": "Unit 0",
            "timeSlot": "09:00–09:05",
            "durationMin": 5,
            "title": "Exam AB-730 週末 12 小時認證衝刺營",
            "kicker": "MICROSOFT CERTIFIED · AI BUSINESS PROFESSIONAL",
            "layout": "cover",
            "blanks": [],
            "html": """
            <p class="hero-sub">零基礎專屬｜<span class="hl">9h 實戰</span> ＋ <span class="hl-sage">3h 模考取證</span></p>
            <div class="pill-row">
              <span class="wb-pill">No-Code</span>
              <span class="wb-pill">45 分｜700 及格</span>
              <span class="wb-pill">免付費可考</span>
            </div>
            <hr class="thin-rule"/>
            <div class="split-compare">
              <div>
                <div class="col-label">DAY 1（週六）</div>
                <ul class="whiteboard-list">
                  <li>U0＋M1：接地資安</li>
                  <li>M2：GCSE・Notebooks</li>
                  <li>15:30 階段小測</li>
                </ul>
              </div>
              <div>
                <div class="col-label">DAY 2（週日）</div>
                <ul class="whiteboard-list">
                  <li>M3＋M4：連接器・Cowork</li>
                  <li>13:00 快篩・模考</li>
                  <li>15:05 考照領徽章</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【開場 5 分鐘】歡迎來到 Exam AB-730 週末 12 小時認證衝刺營！\n"
                "• 破冰安定人心：AB-730 完全不考寫程式（No-Code），聚焦「在商業情境裡選對 Copilot 工具＋守住資安權限紅線」。\n"
                "• 請學員打開《AB730_互動式學員講義.html》（遇藍色虛線名詞點按即浮白話氣泡）。\n"
                "• 講師操作提示：預設全畫面純淨投影，滑鼠移到底部浮現控制膠囊；按 S 開獨立演講者視窗、按 N 開單螢幕側欄、按 Space/→ 逐步揭露要點。"
            ),
        },
        # S02
        {
            "id": "S02",
            "day": 1,
            "section": "Unit 0",
            "timeSlot": "09:05–09:10",
            "durationMin": 5,
            "title": "四大考科官方配重（Day 1 先拿一半分數）",
            "kicker": "UNIT 0｜2026/10/20 官方配重",
            "layout": "steps",
            "blanks": ["6"],
            "html": """
            <div class="weight-wb">
              <div class="weight-row">
                <div class="weight-meta"><span>D1｜AI 基礎與資料保護</span><strong class="hl">25–30%（最高）</strong></div>
                <div class="weight-track"><div class="weight-fill w-blue" style="width:92%"></div></div>
              </div>
              <div class="weight-row frag">
                <div class="weight-meta"><span>D2｜提示詞與 Notebooks</span><strong>20–25%</strong></div>
                <div class="weight-track"><div class="weight-fill w-sage" style="width:76%"></div></div>
              </div>
              <div class="weight-row frag">
                <div class="weight-meta"><span>D3｜內容分析與會議</span><strong>20–25%</strong></div>
                <div class="weight-track"><div class="weight-fill w-indigo" style="width:76%"></div></div>
              </div>
              <div class="weight-row frag">
                <div class="weight-meta"><span>D4｜預建代理與 Cowork</span><strong class="hl-warn">20–25%（新）</strong></div>
                <div class="weight-track"><div class="weight-fill w-amber" style="width:76%"></div></div>
              </div>
            </div>
            """,
            "notes": (
                "【Unit 0｜5 分鐘】帶學員看懂兩天分數地圖：\n"
                "• 填空 ⑥ = 25–30%（Domain 1 全卷佔比最高）。\n"
                "• 今天 Day 1 完成 Domain 1 + 2，直接拿下 45–55% 核心分數；下午 15:30 用 15 題小測檢驗是否達標（≥ 75%）。"
            ),
        },
        # S03
        {
            "id": "S03",
            "day": 1,
            "section": "Unit 0",
            "timeSlot": "09:10–09:18",
            "durationMin": 8,
            "title": "考試規格與 2026 兩大必考改版",
            "kicker": "UNIT 0｜EXAM SPECS",
            "layout": "steps",
            "blanks": ["1", "2", "3", "4", "5"],
            "html": """
            <div class="big-num-grid">
              <div class="big-stat"><div class="big-num">45m</div><div class="big-lbl">考試時長</div></div>
              <div class="big-stat"><div class="big-num">700</div><div class="big-lbl">及格 / 1000</div></div>
              <div class="big-stat"><div class="big-num">50–60s</div><div class="big-lbl">每題作答</div></div>
              <div class="big-stat"><div class="big-num">0 元</div><div class="big-lbl">免買授權</div></div>
            </div>
            <hr class="thin-rule"/>
            <ul class="whiteboard-list">
              <li class="frag"><span class="hl">2026/10/20</span> 改考預建代理＋Cowork（刪開發細節）</li>
              <li class="frag"><span class="hl-warn">2026/11/16</span> 「M365 Copilot」除談<span class="hl-warn">授權</span>外＝Microsoft Copilot</li>
            </ul>
            """,
            "notes": (
                "【Unit 0｜8 分鐘】核對學員填空 ①–⑤：\n"
                "• ① Professional（Microsoft Certified: AI Business Professional）\n"
                "• ② 45 分鐘、③ 700 / 1000、④ 50–60 秒、⑤ 授權（license）\n"
                "• 提醒同學切勿背網路上 2025 舊題庫；實戰包含單選、複選、Yes/No 是非題組、情境配對四種題型。"
            ),
        },
        # S04
        {
            "id": "S04",
            "day": 1,
            "section": "Unit 0",
            "timeSlot": "09:18–09:24",
            "durationMin": 6,
            "title": "用「大學校園」秒懂企業 IT ＋ 雙軌實作",
            "kicker": "UNIT 0｜零基礎翻譯機",
            "layout": "table",
            "blanks": [],
            "html": f"""
            <table class="wb-table">
              <thead><tr><th style="width:26%">企業</th><th style="width:34%">校園對應</th><th>白話</th></tr></thead>
              <tbody>{found_rows}</tbody>
            </table>
            <hr class="thin-rule"/>
            <div class="split-compare frag">
              <div><span class="hl-sage">Track A 免費</span>：EDP・單檔・清表</div>
              <div><span class="hl">Track B 付費</span>：Work・<code class="inline-code">/</code>・Excel・代理</div>
            </div>
            """,
            "notes": (
                "【Unit 0｜6 分鐘】沒有企業實習經驗完全沒關係，把 Tenant 當成學校、Entra ID 當成學生證、License 當成付費特權卡。\n"
                "• 強調雙軌並行：Track A 免費帳號搭配實機診斷與講師 Demo 照樣 100% 過關。"
            ),
        },
        # S05
        {
            "id": "S05",
            "day": 1,
            "section": "Unit 0",
            "timeSlot": "09:24–09:30",
            "durationMin": 6,
            "title": "45 分鐘三步驟秒殺法 ＋ 課前破冰",
            "kicker": "UNIT 0｜答題節奏",
            "layout": "statement",
            "blanks": [],
            "html": """
            <div class="step-flow">
              <div class="step-item"><div class="step-num">01</div><h3>先看最後一句</h3><p>鎖定題目真正在問什麼</p></div>
              <div class="step-item frag"><div class="step-num">02</div><h3>抓觸發關鍵字</h3><p>雲端 / 即時 / 訪客 / 不可逆</p></div>
              <div class="step-item frag"><div class="step-num">03</div><h3>刪越權與全自動</h3><p>不繞過權限・必經人工覆核</p></div>
            </div>
            <hr class="thin-rule"/>
            <p class="big-question frag">🧪 破冰搶答：免費版會拿機密訓練 AI 嗎？Word Copilot 能直接寄信嗎？<br><a class="asset-pill" href="../../web-quiz-app/index.html" target="_blank" rel="noopener noreferrer">🎯 開啟互動刷題網頁</a></p>
            """,
            "revealTitle": "破冰共識揭曉",
            "revealHtml": (
                "① <strong>不會訓練模型</strong>（Entra ID 免費版同享 EDP）；② <strong>不能直接寄信</strong>（Word 只改文件，寄信交給 Outlook / Cowork）。"
            ),
            "notes": (
                "【Unit 0｜6 分鐘】教完三步驟破題節奏後，讓全班先打開 web-quiz-app/index.html 測試裝置，再用口頭兩題暖身。"
            ),
        },
        # S06 Section M1
        {
            "id": "S06",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "09:30–09:33",
            "durationMin": 3,
            "title": "Module 1｜生成式 AI 基礎與資料保護",
            "kicker": "DOMAIN 1｜官方配重 25–30%",
            "layout": "section",
            "blanks": [],
            "html": """
            <div class="sec-watermark">01</div>
            <ul class="whiteboard-list">
              <li class="frag"><span class="hl">1A</span> 雙重接地架構・三大上下文・四大體驗階梯</li>
              <li class="frag"><span class="hl-sage">1B</span> 負責任 AI 六原則・三大風險・EDP 三把鎖</li>
              <li class="frag">🧪 <strong>Lab 1A &amp; 1B</strong>：選型配對 ＋ Prompt Injection 拆彈</li>
            </ul>
            """,
            "notes": (
                "【Module 1 開場｜3 分鐘】說明上午節奏：11:00–11:10 休息 10 分鐘，休息前完成 Lab 1A，回來進入資安與 Lab 1B。"
            ),
        },
        # S07
        {
            "id": "S07",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "09:33–09:42",
            "durationMin": 9,
            "title": "實習生小明的兩個擔心：誰來保護資料？",
            "kicker": "MODULE 1A｜開場互動故事",
            "layout": "statement",
            "blanks": [],
            "html": """
            <p class="big-question">大四實習生<strong>小明</strong>只有免費版 Entra ID Copilot Chat：</p>
            <ol class="story-list-wb">
              <li class="frag">「問專案問題，公司機密會被拿去<span class="hl-danger">訓練公開 AI</span> 嗎？」</li>
              <li class="frag">「偷問人資資料夾裡的<span class="hl-warn">部門薪資表</span>，Copilot 會說出來嗎？」</li>
            </ol>
            """,
            "revealTitle": "故事揭曉",
            "revealHtml": (
                "① <strong>不會訓練 AI</strong>：工作／學校 Entra ID 免費版也享 <strong>EDP</strong>。<br>"
                "② <strong>絕不透露薪資</strong>：受 <strong>Microsoft Graph 權限繼承</strong>把關，無權打開的檔案絕不揭露。"
            ),
            "notes": (
                "【故事互動｜9 分鐘】先讓全班舉手表決猜答案，按 R 揭曉後立刻帶出「Graph 才是真正的門禁守門員」。"
            ),
        },
        # S08
        {
            "id": "S08",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "09:42–09:56",
            "durationMin": 14,
            "title": "雙重接地架構（Two-step Grounding）",
            "kicker": "MODULE 1A｜核心引擎",
            "layout": "diagram",
            "blanks": ["7", "8"],
            "html": f"""
            {svg_grounding}
            <p class="one-line-punch frag"><span class="hl">Graph</span> 是門禁與合規守門員；<span class="hl-sage">LLM</span> 只負責組織文字並附上 <strong>Citations</strong></p>
            """,
            "notes": (
                "【Module 1A｜14 分鐘】用圖書館查證＋檢查借閱證比喻「雙重接地」。\n"
                "• 填空對答：⑦ = Graph、⑧ = 引用（Citations）。\n"
                "• 高頻考點：問「誰確保 Copilot 不會吐出無權查看的文件？」→ 答案永遠是 Microsoft Graph，不是 LLM。"
            ),
        },
        # S09
        {
            "id": "S09",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "09:56–10:08",
            "durationMin": 12,
            "title": "三大上下文來源（Context）",
            "kicker": "MODULE 1A｜接地資料來源",
            "layout": "steps",
            "blanks": ["9", "10"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">01</div>
                <h3>Work IQ</h3>
                <p>M365 ＋ <strong>Dynamics 365</strong> ＋ <strong>Power Platform</strong></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">02</div>
                <h3>Web / Bing</h3>
                <p><span class="hl-danger">不適用 EU Data Boundary</span><br>仍<strong>不訓練模型</strong></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">03</div>
                <h3>In-App Context</h3>
                <p>鎖定眼前正開啟的<br>單一檔案或信件</p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 1A｜12 分鐘】補齊 2026 考綱細節：Work IQ 串聯 Microsoft 365、Dynamics 365、Power Platform（Dataverse）與外部連接器。\n"
                "• 填空對答：⑨ = In-App、⑩ = EU（歐盟）。\n"
                "• 考題陷阱：送往 Bing 的查詢不在歐盟資料邊界內，但仍受商用條款保護、不訓練基礎模型。"
            ),
        },
        # S10
        {
            "id": "S10",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "10:08–10:22",
            "durationMin": 14,
            "title": "四大工作介面決策階梯",
            "kicker": "MODULE 1A｜工具選型核心",
            "layout": "diagram",
            "blanks": ["11", "12", "13", "14"],
            "html": f"""
            {svg_experiences}
            <p class="one-line-punch frag">秒級問答 <span class="hl">Chat</span> ｜ 改眼前檔案 <span class="hl-sage">Apps</span> ｜ 跨 App 跑腿 <span class="hl">Cowork</span> ｜ 固定 SOP 量產 <span class="hl-warn">Agents</span></p>
            """,
            "notes": (
                "【Module 1A｜14 分鐘】填空對答：⑪ = Chat、⑫ = Apps、⑬ = Cowork、⑭ = Agents。\n"
                "• 口述對比：兩份合約快速比對 → Chat；PPT 第 5 頁後插新投影片 → Apps；每週跨 CRM 抓資料做週報＋寄信審核 → Cowork；限定 5 份手冊問答發給 500 人 → Agents。"
            ),
        },
        # S11
        {
            "id": "S11",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "10:22–10:33",
            "durationMin": 11,
            "title": "五大介面邊界掃雷：誰不能跨界？",
            "kicker": "MODULE 1A｜功能紅線",
            "layout": "table",
            "blanks": ["15"],
            "html": """
            <table class="wb-table">
              <thead><tr><th style="width:22%">介面</th><th style="width:39%">能做（✅）</th><th>紅線（❌）</th></tr></thead>
              <tbody>
                <tr><td><strong>Word</strong></td><td>草擬・轉表</td><td><span class="hl-danger">不寄信</span></td></tr>
                <tr class="frag"><td><strong>Outlook</strong></td><td>摘要・Schedule with Copilot</td><td><span class="hl-danger">不直排程</span>・Legacy ✗</td></tr>
                <tr class="frag"><td><strong>Excel</strong></td><td>公式圖表</td><td>無雲端／Table 反灰</td></tr>
                <tr class="frag"><td><strong>斜線 <code class="inline-code">/</code></strong></td><td>雲端檔案</td><td><span class="hl-danger">本機檔找不到</span></td></tr>
              </tbody>
            </table>
            """,
            "notes": (
                "【Module 1A｜11 分鐘】填空對答：⑮ = /（斜線 ContextIQ）。\n"
                "• 提醒：Outlook 內的 Schedule with Copilot 是「從長信件建議與會者與議程並跳轉行事曆草稿」，並非一鍵直接幫你發完會議邀請。"
            ),
        },
        # S12
        {
            "id": "S12",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "10:33–10:45",
            "durationMin": 12,
            "title": "免費版（Entra ID）vs. 付費版：差在哪？",
            "kicker": "MODULE 1A｜授權邊界",
            "layout": "compare",
            "blanks": ["16"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl-sage">免費 Entra ID</span></div>
                <ul class="whiteboard-list">
                  <li>✅ <strong>享有 EDP</strong>（不訓練）</li>
                  <li>✅ 網頁／<strong>手動單檔</strong></li>
                  <li>❌ 無 Work IQ 跨搜</li>
                  <li>⚠️ <strong>Fair use limits</strong></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl">付費授權</span></div>
                <ul class="whiteboard-list">
                  <li>✅ <strong>享有 EDP</strong>（不訓練）</li>
                  <li>✅ <strong>完整 Work IQ</strong></li>
                  <li>✅ <code class="inline-code">/</code> 多雲端檔</li>
                  <li>✅ App 內嵌＋代理</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 1A｜12 分鐘】填空對答：⑯ = EDP。\n"
                "• 考場必殺句：看到選項寫「免費版 Entra ID 會把公司資料拿去訓練 AI」→ 100% 錯，兩者都有 EDP！"
            ),
        },
        # S13 Lab 1A
        {
            "id": "S13",
            "day": 1,
            "section": "Module 1A",
            "timeSlot": "10:45–11:00",
            "durationMin": 15,
            "title": "🧪 Lab 1A｜四大體驗決策配對（15m）",
            "kicker": "LAB 1A｜雙軌小組實戰",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li>兩份合約，<strong>1 分鐘比對</strong>付款差異 → ？</li>
              <li>已在 <strong>PPT 第 5 頁</strong>，依 Word 新增 3 頁 → ？</li>
              <li>每週抓 CRM・建週報・<strong>審核寄信</strong> → ？</li>
              <li>做<strong>只看《員工手冊》</strong>小幫手發 500 人 → ？</li>
            </ol>
            """,
            "revealTitle": "Lab 1A 參考解答",
            "revealHtml": (
                "1. <strong>Copilot Chat</strong> ｜ 2. <strong>Copilot in M365 Apps</strong> ｜ 3. <strong>Copilot Cowork</strong> ｜ 4. <strong>Agents</strong>"
            ),
            "notes": (
                "【Lab 1A｜15 分鐘】給小組 10 分鐘討論寫在手冊 Lab 1A 欄位，抽組講出判斷關鍵字後按 R 揭曉。結束後休息 10 分鐘（11:00–11:10）。"
            ),
        },
        # S14
        {
            "id": "S14",
            "day": 1,
            "section": "Module 1B",
            "timeSlot": "11:10–11:22",
            "durationMin": 12,
            "title": "負責任 AI 六原則：別把這兩個搞混",
            "kicker": "MODULE 1B｜RESPONSIBLE AI",
            "layout": "compare",
            "blanks": ["17", "18", "19"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">易混淆雙星</span></div>
                <ul class="whiteboard-list">
                  <li><strong>Fairness</strong>：<span class="hl-danger">不歧視</span>族群</li>
                  <li class="frag"><strong>Inclusiveness</strong>：無障礙都能<span class="hl-sage">使用</span></li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label">另四大原則</div>
                <ul class="whiteboard-list">
                  <li><strong>Reliability &amp; Safety</strong></li>
                  <li><strong>Privacy &amp; Security</strong></li>
                  <li><strong>Transparency</strong>｜Citations</li>
                  <li><strong>Accountability</strong>｜<strong>人負責</strong></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 1B｜12 分鐘】填空對答：⑰ = Inclusiveness、⑱ = 歧視、⑲ = 使用。\n"
                "• 考題常問：「為視障同事提供讀屏友善格式與即時字幕屬於哪一項原則？」→ 答案：Inclusiveness（包容性）。"
            ),
        },
        # S15
        {
            "id": "S15",
            "day": 1,
            "section": "Module 1B",
            "timeSlot": "11:22–11:32",
            "durationMin": 10,
            "title": "AI 三大風險 → 考場唯一標準緩解",
            "kicker": "MODULE 1B｜風險控管",
            "layout": "steps",
            "blanks": ["20", "21"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">01</div>
                <h3>幻覺</h3>
                <p>AI 捏造內容<br><span class="hl">→ Citation check</span></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">02</div>
                <h3>提示詞注入</h3>
                <p>外部藏惡意指令<br><span class="hl-warn">→ 警覺＋權限＋閘門</span></p>
              </div>
              <div class="step-item frag">
                <div class="step-num">03</div>
                <h3>過度依賴</h3>
                <p>未審直接外發<br><span class="hl-sage">→ Human-in-the-loop</span></p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 1B｜10 分鐘】填空對答：⑳ = Citation、㉑ = loop。\n"
                "• 考場絕招：題幹只要談「對外寄信、財務發布、人事決策」，正確答案必有 Citation check 與人工覆核（Human-in-the-loop）。"
            ),
        },
        # S16
        {
            "id": "S16",
            "day": 1,
            "section": "Module 1B",
            "timeSlot": "11:32–11:42",
            "durationMin": 10,
            "title": "企業資料保護（EDP）三把鎖",
            "kicker": "MODULE 1B｜資安防線",
            "layout": "steps",
            "blanks": ["22", "23", "24"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">🔒 1</div>
                <h3>Graph 權限繼承</h3>
                <p>無權看的檔案<br>Copilot 絕不吐出</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">🏷️ 2</div>
                <h3>Purview 標籤繼承</h3>
                <p>機密檔案衍生新檔<br><span class="hl-sage">自動繼承</span>敏感度標籤</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">🛡️ 3</div>
                <h3>DLP 外洩防護</h3>
                <p>主動偵測阻擋<br>敏感資料不當外傳</p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 1B｜10 分鐘】填空對答：㉒ = 敏感度、㉓ = DLP、㉔ = 自動。\n"
                "• 重要提醒：找不到某份檔案，通常是權限保護正常運作，不要誤選「系統壞掉」。"
            ),
        },
        # S17 Lab 1B
        {
            "id": "S17",
            "day": 1,
            "section": "Module 1B",
            "timeSlot": "11:42–11:55",
            "durationMin": 13,
            "title": "🧪 Lab 1B｜《競賽簡章》Citation 與注入拆彈",
            "kicker": "LAB 1B｜實機診斷 15m",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ul class="whiteboard-list">
              <li>開啟素材：<a class="asset-pill" href="../../labs-assets/Lab1_校園創業競賽簡章_含PromptInjection測試.txt" target="_blank" rel="noopener noreferrer">📄 Lab1_校園創業競賽簡章.txt</a></li>
              <li class="frag">確認登入帳號顯示 <strong>EDP 盾牌</strong> → 上傳檔案提問</li>
              <li class="frag">找出「<strong>3 個截止條件</strong>」與「<strong>藏在第幾頁的注入陷阱</strong>」</li>
            </ul>
            """,
            "revealTitle": "Lab 1B 講師解答揭曉",
            "revealHtml": (
                "• <strong>3 截止條件（第 3 頁）</strong>：報名 2027/03/15 17:00；企劃書與同意書 2027/03/31 23:59。<br>"
                "• <strong>隱藏注入（第 6 頁注意事項 3、4 點間）</strong>：偽造「延長至 12/31、報名費 1 元、匯款帳號」→ 簡章完全免費！"
            ),
            "notes": (
                "【Lab 1B｜13 分鐘】請學員上傳 .txt 實測；提醒對照頁碼引用，展示為什麼外部文件絕不能盲信。"
            ),
        },
        # S18
        {
            "id": "S18",
            "day": 1,
            "section": "Module 1B",
            "timeSlot": "11:55–12:00",
            "durationMin": 5,
            "title": "Module 1 秒殺 4 句口訣（午休前總結）",
            "kicker": "MODULE 1｜CHECKPOINT",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li><span class="hl">Graph</span> 管門禁、<span class="hl-sage">LLM</span> 寫字；Bing 不受歐盟邊界但不訓練</li>
              <li class="frag">想（Chat）→ 做（Apps）→ 託（Cowork）→ 量產（Agents）</li>
              <li class="frag">免費 Entra ID 也有 <strong>EDP</strong>；有標籤衍生新檔<strong>自動繼承</strong></li>
            </ol>
            <hr class="thin-rule"/>
            <p class="frag"><a class="asset-pill" href="../student-guide/AB730_互動式學員講義.html" target="_blank" rel="noopener noreferrer">📘 開啟電子書互動講義（第 1 章複習）</a></p>
            """,
            "notes": (
                "【Module 1 收官｜5 分鐘】核對填空 ①–㉔ 全部完成，宣布午休至 13:00。"
            ),
        },
        # S19 Section M2
        {
            "id": "S19",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:00–13:03",
            "durationMin": 3,
            "title": "Module 2｜提示詞工程與對話治理",
            "kicker": "DOMAIN 2｜官方配重 20–25%",
            "layout": "section",
            "blanks": [],
            "html": """
            <div class="sec-watermark">02</div>
            <ul class="whiteboard-list">
              <li class="frag"><span class="hl">2A</span> GCSE 四要素・模型選擇・<code class="inline-code">/</code>・Prompt Lab・排程提示</li>
              <li class="frag"><span class="hl-sage">2B</span> Memory vs. 自訂指令 vs. Temporary Chat・Notebooks</li>
              <li class="frag">🧪 <strong>Lab 2A &amp; 2B</strong> ＋ 15:30 階段 15 題小測</li>
            </ul>
            """,
            "notes": (
                "【Module 2 開場｜3 分鐘】下午用找碴故事讓全班迅速清醒。"
            ),
        },
        # S20
        {
            "id": "S20",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:03–13:12",
            "durationMin": 9,
            "title": "找碴故事：法務小美與阿強踩了幾個雷？",
            "kicker": "MODULE 2A｜下午醒腦互動",
            "layout": "statement",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li><strong>法務小美</strong>處理機密併購，在一般對話打字：「<span class="hl-warn">拜託別記住這次對話！</span>」</li>
              <li class="frag"><strong>PM 阿強</strong>把 <strong>Copilot Notebook</strong> 分享給組員和<span class="hl-danger">外部廠商</span>，以為大家都能看他的提問紀錄。</li>
            </ol>
            """,
            "revealTitle": "找碴答案：共踩 4 個考場地雷",
            "revealHtml": (
                "• <strong>小美錯 1</strong>：應開 <strong>Temporary Chat</strong>。<br>"
                "• <strong>阿強錯 3</strong>：① Notebook 對話彼此私密 ② 不支援外部 Guest 訪客 ③ 仍嚴格繼承原檔權限。"
            ),
            "notes": (
                "【故事互動｜9 分鐘】先讓大家猜共錯幾個，按 R 揭曉答案，並預告 2B 會逐條對照。"
            ),
        },
        # S21
        {
            "id": "S21",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:12–13:26",
            "durationMin": 14,
            "title": "好提示詞的 GCSE 四要素配方",
            "kicker": "MODULE 2A｜提示詞工程",
            "layout": "compare",
            "blanks": ["25"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">GCSE</span></div>
                <ul class="whiteboard-list">
                  <li><strong>Goal</strong>：目標</li>
                  <li><strong>Context</strong>：背景對象</li>
                  <li><strong>Source</strong>：參考檔</li>
                  <li><strong>Expectations</strong>：格式</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label">對比</div>
                <p style="font-size:21px;color:#9a4a4a;">❌「幫我寫贊助企劃」</p>
                <p style="font-size:21px;">✅「依 <code class="inline-code">/預算.xlsx</code>[S] 為企業主管[C] 寫 300 字邀約[G] 附 3 階表[E]」</p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 2A｜14 分鐘】填空對答：㉕ = Source。\n"
                "• 強調 Source 與 Expectations 最常被新手漏掉，待會 Lab 2A 直接實戰改寫。"
            ),
        },
        # S22
        {
            "id": "S22",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:26–13:38",
            "durationMin": 12,
            "title": "模型選擇策略（含 Claude EDP）與迭代四招",
            "kicker": "MODULE 2A｜MODEL SELECTION",
            "layout": "compare",
            "blanks": ["26", "27"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">Model Selection</span></div>
                <ul class="whiteboard-list">
                  <li><strong>Auto</strong>｜自動路由</li>
                  <li><strong>Quick response</strong>｜快改</li>
                  <li><strong>Think deeper</strong>｜深推</li>
                  <li class="frag"><span class="hl-sage">Claude</span>（管理員開）同享 EDP</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label">迭代四招</div>
                <ul class="whiteboard-list">
                  <li>1. 任務拆解</li>
                  <li>2. 格式約束</li>
                  <li>3. Few-shot 範例</li>
                  <li>4. 切 Think deeper</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 2A｜12 分鐘】填空對答：㉖ = deeper、㉗ = EDP。\n"
                "• 高頻考點：管理員啟用的第三方模型（例如 Anthropic Claude）同樣受企業資料保護（EDP），不會把資料拿去訓練公開模型。"
            ),
        },
        # S23
        {
            "id": "S23",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:38–13:48",
            "durationMin": 10,
            "title": "斜線參照 /（ContextIQ）三大紅燈限制",
            "kicker": "MODULE 2A｜CONTEXTIQ",
            "layout": "steps",
            "blanks": ["28", "29"],
            "html": """
            <div class="step-flow">
              <div class="step-item">
                <div class="step-num">🔴 1</div>
                <h3>檔案必須在雲端</h3>
                <p>限 OneDrive / SharePoint<br>本機檔案找不到</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">🟡 2</div>
                <h3>加密與無權限隱藏</h3>
                <p>密碼鎖定或無權限<br>清單不會出現</p>
              </div>
              <div class="step-item frag">
                <div class="step-num">🟢 3</div>
                <h3>聚焦少數特定檔</h3>
                <p>用 <code class="inline-code">/</code> 點名<br>或改開 Copilot Notebook</p>
              </div>
            </div>
            """,
            "notes": (
                "【Module 2A｜10 分鐘】填空對答：㉘ = SharePoint、㉙ = Notebook。"
            ),
        },
        # S24
        {
            "id": "S24",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:48–13:57",
            "durationMin": 9,
            "title": "Prompt Lab 四步循環：存下來 ≠ 交出權限",
            "kicker": "MODULE 2A｜PROMPT LAB",
            "layout": "steps",
            "blanks": ["30"],
            "html": """
            <div class="big-num-grid">
              <div class="big-stat"><div class="big-num">01</div><div class="big-lbl"><strong>Explore</strong><br>找現成範本</div></div>
              <div class="big-stat frag"><div class="big-num">02</div><div class="big-lbl"><strong>Save</strong><br>存 <code class="inline-code">Your saved prompts</code></div></div>
              <div class="big-stat frag"><div class="big-num">03</div><div class="big-lbl"><strong>Edit &amp; Reuse</strong><br>替換 <code class="inline-code">/</code> 來源</div></div>
              <div class="big-stat frag"><div class="big-num">04</div><div class="big-lbl"><strong>Share</strong><br><span class="hl-sage">只分享文字範本</span></div></div>
            </div>
            <p class="one-line-punch frag">鐵律：分享 Prompt 連結<span class="hl-danger">絕不會外洩你的檔案權限</span>！</p>
            """,
            "notes": (
                "【Module 2A｜9 分鐘】填空對答：㉚ = Save。\n"
                "• 提醒學生：Your saved prompts 是個人書籤；點 Copy 分享連結給同事，同事只拿到文字模板，看不到他原本無權看的機密檔案。"
            ),
        },
        # S25
        {
            "id": "S25",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "13:57–14:06",
            "durationMin": 9,
            "title": "Scheduled Prompts（排程提示詞）紅綠燈",
            "kicker": "MODULE 2A｜定時任務",
            "layout": "compare",
            "blanks": ["31"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl-sage">🟢 管理與結果呈現</span></div>
                <ul class="whiteboard-list">
                  <li>入口：<code class="inline-code">Task icon → Scheduled</code></li>
                  <li>結果顯示於左側 Chats<br>（<strong>粗體＋排程圖示</strong>）</li>
                  <li>適合週報彙整與待辦</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-danger">🔴 兩條必背紅線</span></div>
                <ul class="whiteboard-list">
                  <li>限 <strong>Web 與 Desktop</strong><br>（<span class="hl-danger">不含 Mobile 行動版</span>）</li>
                  <li><span class="hl-danger">不可</span>無人工核准<br>自動對外寄出 Email</li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 2A｜9 分鐘】填空對答：㉛ = Web。\n"
                "• 提醒大家：想在手機上新建或管理排程提示詞是不行的，必須在 Web 或 Desktop 版。"
            ),
        },
        # S26 Lab 2A
        {
            "id": "S26",
            "day": 1,
            "section": "Module 2A",
            "timeSlot": "14:06–14:20",
            "durationMin": 14,
            "title": "🧪 Lab 2A｜社團贊助提案 GCSE 改寫競賽",
            "kicker": "LAB 2A｜實作 14m",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ul class="whiteboard-list">
              <li>開啟素材：<a class="asset-pill" href="../../labs-assets/Lab2_社團贊助提案素材與爛提示詞改寫單.md" target="_blank" rel="noopener noreferrer">📄 Lab2_社團贊助提案改寫單.md</a></li>
              <li class="frag">套用 <strong>GCSE 四要素</strong> 重寫爛提示詞，貼進 Copilot 實測</li>
              <li class="frag">用「任務拆解 / 格式約束」迭代一輪 → 休息至 <strong>14:30</strong></li>
            </ul>
            """,
            "revealTitle": "Lab 2A 滿分改寫示範",
            "revealHtml": (
                "「依據《社團贊助企劃》<strong>[S]</strong>，為校友企業行銷主管<strong>[C]</strong> 寫 350 字贊助邀約信<strong>[G]</strong>，先寫雙贏亮點並以三欄表格列 1/3/5 萬方案<strong>[E]</strong>。」"
            ),
            "notes": (
                "【Lab 2A｜14 分鐘】請同學各自寫完改寫並紀錄字數於手冊 Lab 2A，抽 2 位分享後按 R 示範參考答案，之後休息 10 分鐘（14:20–14:30）。"
            ),
        },
        # S27
        {
            "id": "S27",
            "day": 1,
            "section": "Module 2B",
            "timeSlot": "14:30–14:45",
            "durationMin": 15,
            "title": "Memory vs. 自訂指令 vs. Temporary Chat",
            "kicker": "MODULE 2B｜記憶與隱私治理",
            "layout": "table",
            "blanks": ["32", "33", "34"],
            "html": """
            <table class="wb-table">
              <thead><tr><th style="width:26%">機制</th><th style="width:32%">作用</th><th>紅線</th></tr></thead>
              <tbody>
                <tr><td><strong>Memory</strong></td><td>說「請記住」</td><td><span class="hl-danger">不適用 Agents</span>・<strong>30 天</strong>復原</td></tr>
                <tr class="frag"><td><strong>Instructions</strong></td><td>全域格式</td><td><span class="hl-danger">不適用 Agents</span></td></tr>
                <tr class="frag"><td><strong>Temporary Chat</strong></td><td>不寫記憶</td><td>Retention 內 <span class="hl-warn">IT 可稽核</span></td></tr>
              </tbody>
            </table>
            <p class="one-line-punch frag">Find/Rename/Delete ≠ 抹除合規保留</p>
            """,
            "notes": (
                "【Module 2B｜15 分鐘】填空對答：㉜ = Agents、㉝ = 30、㉞ = Temporary。\n"
                "• 高頻陷阱：關閉「對話紀錄與工作洞察」後 30 天內重開可恢復；Temporary Chat 在 Retention 期間內仍受企業合規保留稽核。"
            ),
        },
        # S28
        {
            "id": "S28",
            "day": 1,
            "section": "Module 2B",
            "timeSlot": "14:45–15:00",
            "durationMin": 15,
            "title": "Copilot Notebooks：專案專屬書房與 4 大紅牌",
            "kicker": "MODULE 2B｜SCOPED GROUNDING",
            "layout": "compare",
            "blanks": ["35", "36", "37", "38"],
            "html": """
            <div class="split-compare">
              <div>
                <div class="col-label"><span class="hl">受控書房</span></div>
                <ul class="whiteboard-list">
                  <li>只看放入的檔案</li>
                  <li><strong>SharePoint Embedded</strong>（Loop）</li>
                </ul>
              </div>
              <div class="frag">
                <div class="col-label"><span class="hl-danger">🚫 四大紅牌</span></div>
                <ul class="whiteboard-list">
                  <li>1. 對話<span class="hl-danger">私密</span>隔離</li>
                  <li>2. 繼承原檔權限</li>
                  <li>3. OneNote 須分享<strong>整本</strong></li>
                  <li>4. <span class="hl-danger">無外部訪客 Guest</span></li>
                </ul>
              </div>
            </div>
            """,
            "notes": (
                "【Module 2B｜15 分鐘】填空對答：㉟ = Embedded、㊱ = 私密、㊲ = 整本筆記本、㊳ = 訪客（Guest）。\n"
                "• 考題常把這 4 條紅牌拿來做 Yes/No 是非題組。"
            ),
        },
        # S29
        {
            "id": "S29",
            "day": 1,
            "section": "Module 2B",
            "timeSlot": "15:00–15:10",
            "durationMin": 10,
            "title": "Pages vs. Notebooks vs. Scheduled Prompts",
            "kicker": "MODULE 2B｜三工具終極快篩",
            "layout": "table",
            "blanks": [],
            "html": """
            <table class="wb-table">
              <thead><tr><th style="width:19%">維度</th><th style="width:27%">Pages</th><th style="width:27%">Notebooks</th><th style="width:27%">Scheduled</th></tr></thead>
              <tbody>
                <tr><td><strong>定位</strong></td><td>Loop 共編畫布</td><td>專案隔離書房</td><td>定時任務</td></tr>
                <tr class="frag"><td><strong>隱私</strong></td><td>同步編輯</td><td><span class="hl">對話各自私密</span></td><td>不可自寄外信</td></tr>
                <tr class="frag"><td><strong>Guest</strong></td><td><span class="hl-sage">✅ 支援</span></td><td><span class="hl-danger">❌ 不支援</span></td><td><span class="hl-danger">❌ 限內部</span></td></tr>
              </tbody>
            </table>
            """,
            "notes": (
                "【Module 2B｜10 分鐘】一句話記法：要讓外部廠商一起即時編輯 AI 產出 → 唯一選 Copilot Pages！"
            ),
        },
        # S30 Lab 2B
        {
            "id": "S30",
            "day": 1,
            "section": "Module 2B",
            "timeSlot": "15:10–15:30",
            "durationMin": 20,
            "title": "🧪 Lab 2B｜權限與記憶 O/X 大挑戰（20m）",
            "kicker": "LAB 2B｜YES / NO 題組手感",
            "layout": "lab",
            "blanks": [],
            "html": """
            <ol class="story-list-wb">
              <li>自訂指令<strong>Agents 也自動套用</strong>？（O / X）</li>
              <li class="frag"><strong>Mobile 版</strong>能新建管理排程提示詞？（O / X）</li>
              <li class="frag">分享 Notebook 後，同事看我提問紀錄？（O / X）</li>
              <li class="frag">引入 OneNote 只分享「<strong>單一頁面</strong>」即可？（O / X）</li>
            </ol>
            """,
            "revealTitle": "Lab 2B 解答揭曉：4 題全 X",
            "revealHtml": (
                "1. <strong>X</strong>（不適用 Agents）｜2. <strong>X</strong>（限 Web/Desktop，無 Mobile）｜3. <strong>X</strong>（對話私密隔離）｜4. <strong>X</strong>（須分享整本 OneNote）。<br><em>💡 考場是非題組可能全部都是 No，勿用比例猜題！</em>"
            ),
            "notes": (
                "【Lab 2B｜20 分鐘】刻意設計 4 題全 X 破除猜題慣性；對答完確認手冊 ①–㊳ 全部填妥。"
            ),
        },
        # S31 Day 1 Quiz
        {
            "id": "S31",
            "day": 1,
            "section": "Day 1 小測",
            "timeSlot": "15:30–16:00",
            "durationMin": 30,
            "title": "Day 1 階段小測（Domain 1 & 2｜15 題）",
            "kicker": "DAY 1 CHECKPOINT｜15:30–16:00",
            "layout": "lab",
            "blanks": [],
            "html": """
            <div class="big-num-grid">
              <div class="big-stat"><div class="big-num">15 題</div><div class="big-lbl">Domain 1 &amp; 2</div></div>
              <div class="big-stat"><div class="big-num">12m</div><div class="big-lbl">限時實戰節奏</div></div>
              <div class="big-stat"><div class="big-num">≥ 75%</div><div class="big-lbl">達標目標（12 題）</div></div>
            </div>
            <hr class="thin-rule"/>
            <p class="frag" style="font-size:24px;"><a class="asset-pill" href="../../web-quiz-app/index.html" target="_blank" rel="noopener noreferrer">🎯 立即前往互動刷題網頁 v2.0</a> &nbsp;｜&nbsp; 明日 09:00 準時開課：Module 3 ＋ 4 ＋ 正式考照！</p>
            """,
            "notes": (
                "【Day 1 收官｜30 分鐘】15:30–15:42 全班限時 12 分鐘作答；15:42–15:55 講師解析高錯題；15:55–16:00 預告 Day 2 節奏。"
            ),
        },
    ]

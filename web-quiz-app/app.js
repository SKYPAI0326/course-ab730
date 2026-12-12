(() => {
  const QUESTIONS = (window.AB730_QUESTIONS || []).map(q => ({
    ...q,
    type: q.type || "single",
    enKeywords: Array.isArray(q.enKeywords) ? q.enKeywords : []
  }));

  const LETTERS = ["A", "B", "C", "D", "E", "F"];
  const STORAGE_KEY = "ab730_study_state_v1";

  const TYPE_META = {
    single: { label: "單選題", short: "單選" },
    multi: { label: "複選題", short: "複選" },
    yesno: { label: "是非題組", short: "是非" },
    match: { label: "情境配對題", short: "配對" }
  };

  const DIFF_MAP = { easy: "基礎", medium: "標準", hard: "進階" };

  const DOMAINS = [
    {
      id: 1,
      title: "Domain 1：理解生成式 AI 基礎知識",
      weight: "25–30%",
      desc: "雙重接地、Work IQ / Web / In-App Context、四大體驗決策、負責任 AI 六原則、三大風險與 EDP 權限繼承。"
    },
    {
      id: 2,
      title: "Domain 2：管理提示詞與對話",
      weight: "20–25%",
      desc: "提示詞四要素、模型選擇、/ ContextIQ、Prompt Lab 與 Save prompt、對話治理、Memory/暫時對話與 Copilot Notebooks。"
    },
    {
      id: 3,
      title: "Domain 3：商務內容與協作管理",
      weight: "20–25%",
      desc: "Synced vs. Federated Connectors、視覺元素生成、Excel 三大前提、Word/PPT/Outlook、會前準備、Facilitator/Recap 與 Copilot Pages。"
    },
    {
      id: 4,
      title: "Domain 4：透過代理推動商務成果",
      weight: "20–25%",
      desc: "五大預建代理選型、自訂代理決策、Copilot Cowork 審查介面（Plan/Progress/Log/Input & Output folder）、安全控制與 Custom Skills。"
    }
  ];

  const SANDBOX_STEPS = [
    {
      id: "step1",
      time: "第 1 分鐘",
      title: "介面導覽與顯示調整",
      desc: "開啟 aka.ms/examdemo，確認右上角「剩餘時間倒數」、左下角「字體大小／高對比模式」以及「計算機／白板」按鈕位置。注意：正式考場倒數不會因閱讀說明而暫停，請在題目開始前調整完畢。"
    },
    {
      id: "step2",
      time: "第 2–3 分鐘",
      title: "實作四種考場互動題型手感",
      desc: "依序試答「單選（圓形鈕）」、「複選（方形核取方塊，看清選 2 或 3 項）」、「Yes/No 是非題組（換頁後通常無法回頭修改，當頁務必確認）」與「拖曳配對題（留意每個選項是否可重複使用）」。"
    },
    {
      id: "step3",
      time: "第 4 分鐘",
      title: "練習 Mark for Review 標記與配速",
      desc: "練習勾選 Mark for Review（標記待回顧）並於 Review Screen 快速跳回。牢記配速原則：單題思考超過 45 秒先猜一個再標記，答錯不倒扣、絕不留白。"
    },
    {
      id: "step4",
      time: "第 5 分鐘",
      title: "交卷確認與雙語關鍵字對照心法",
      desc: "確認 Finish Exam 雙重確認視窗流程，並養成辨識英文核心詞（如 Work IQ、Federated、Approval Card、Prompt Coach）的習慣，避免翻譯名詞落差造成誤判。"
    }
  ];

  const CHEATSHEETS = [
    {
      title: "對照一：Copilot Pages vs. Copilot Notebooks vs. Scheduled Prompts",
      headers: ["比較維度", "Copilot Pages", "Copilot Notebooks", "Scheduled Prompts"],
      rows: [
        ["核心定位", "基於 Microsoft Loop 元件之即時多人共編畫布", "專案專屬受控知識工作區（Scoped Grounding）", "依固定週期自動定時執行之提示詞任務"],
        ["協作與隱私", "分享連結後團隊即時共編與留言", "共享參考資料，但每位成員的對話紀錄彼此私密隔離", "個人排程（Task icon → Scheduled），不可無核准自動寄信"],
        ["外部訪客 (Guest)", "支援（單一 Page 可透過 Loop 跨租戶訪客協作）", "不支援（僅限組織內部成員）", "不支援（且不含行動版 Mobile）"]
      ]
    },
    {
      title: "對照二：Synced Connectors vs. Federated Connectors",
      headers: ["比較維度", "Synced Connectors（同步連接器）", "Federated Connectors（聯邦連接器）"],
      rows: [
        ["資料落點與索引", "定期爬取內容與 ACL 寫入並索引進 Microsoft Graph", "不建立索引，留存原系統；透過 MCP API + OAuth 2.0 即時查詢"],
        ["語意索引", "支援（納入企業統一語意搜尋）", "不支援（依賴即時 API 查詢）"],
        ["最佳場景與前提", "Wiki / Confluence / SOP / 地端檔案（地端需 Graph Connector Agent）", "CRM 即時商機、IT 即時工單、法規禁止落地索引之敏感資料"]
      ]
    },
    {
      title: "對照三：Facilitator 代理 vs. Teams 側邊欄 Copilot vs. 智慧摘要",
      headers: ["比較維度", "Facilitator 代理", "Teams 側邊欄（Real-time catchup）", "智慧摘要（Intelligent Recap）"],
      rows: [
        ["介入時機", "會中（僅限排程會議與 Teams Rooms；不支援即時會議）", "會中（遲到或短暫離席快速補進度）", "會後（行事曆或會議聊天室 Recap 分頁）"],
        ["可見性", "全體與會者公開可見（即時筆記存 Loop；正式文件存 OneDrive）", "僅限提問者本人私密可見", "依會議紀錄權限開放給與會者"],
        ["核心功能", "即時筆記員＋議程計時員（@Facilitator 可設獨立計時器）", "回答「我錯過了什麼？」不打斷討論", "AI 摘要、行動項目、講者時間軸、個人化 @提及 跳轉"]
      ]
    },
    {
      title: "對照四：五大預建代理（Prebuilt Agents）功能與紅線",
      headers: ["預建代理", "一句話定位", "絕對不做的事（排除陷阱）"],
      rows: [
        ["Analyst", "具 Python 執行能力之深度數據分析與圖表視覺化", "不吃雜亂非結構化純文字（需乾淨表格）"],
        ["Researcher", "結合 Work IQ + 公開網頁的多步驟深度調查報告", "不適合秒級簡單問答（耗時較長）"],
        ["Writing Coach", "潤飾既有草稿之語氣、結構流暢度與一致性", "不主動查詢企業資料庫或從零產出專案計畫"],
        ["Prompt Coach", "將模糊想法改寫為四要素完整之標準提示詞範本", "只負責改寫提示詞，絕不直接執行該任務！"],
        ["Idea Coach", "魔鬼代言人（Devil's advocate）、SWOT 與策略壓力測試", "不會查詢公司內部機密報表或執行跨 App 動作"]
      ]
    },
    {
      title: "對照五：Memory vs. Custom Instructions vs. Temporary Chat",
      headers: ["機制", "觸發與用途", "高頻考點與限制"],
      rows: [
        ["Copilot Memory", "僅在使用者表達明確記憶意圖時寫入長期偏好", "不適用於 Agents；關閉對話洞察刪除之推斷記憶 30 天內重開可恢復"],
        ["Custom Instructions", "全域預設行為準則（Settings > Personalization）", "不適用於 Agents"],
        ["Temporary Chat", "隔離對話視窗，不寫入 Memory 也不影響個人化", "適合敏感草稿；IT 管理員於法定 Retention 期間內仍可合規稽核"]
      ]
    },
    {
      title: "對照六：Copilot Cowork 安全控制與 Custom Skills 必背數字",
      headers: ["項目", "核心機制與考點規格"],
      rows: [
        ["軟暫停 / 硬暫停", "軟暫停（Pause-soft）：做完當前步驟後停；硬暫停（Pause-hard）：立刻中斷執行中步驟"],
        ["強制審查閘門", "發信、排程、Teams 發文、設郵件規則、編 OneNote 前必停並顯示風險等級＋預覽等待核准"],
        ["瀏覽器接手", "遇 MFA、CAPTCHA 或付款確認時交還人類控制權（Browser Hand-off），操作記入 Unified audit log"],
        ["Custom Skills", "路徑：OneDrive `/Documents/Cowork/skills/<name>/SKILL.md`｜會話啟動自動探索｜每人上限 50 個｜SKILL.md ≤ 1 MB、最多 20 附件（總 ≤ 10 MB）｜4×25 分靜態評分｜Mobile 不支援"]
      ]
    },
    {
      title: "考前六大排錯與秒殺口訣（Exam Trap Checklist）",
      headers: ["考場情境", "秒殺標準答案"],
      rows: [
        ["2026/11/16 更名陷阱", "題幹出現 Microsoft 365 Copilot 一律視為產品 Microsoft Copilot，唯明確指涉授權時才是 license"],
        ["免費版 Entra ID 邊界", "享有 EDP（不訓練模型），但無跨組織 Work IQ 自動檢索（僅網頁＋當下手動上傳單檔）"],
        ["Excel Copilot 按鈕反灰", "三步排錯：① 存於 OneDrive/SharePoint → ② AutoSave = ON（非簽出）→ ③ 轉為 Excel Table"],
        ["Outlook 無法用 Copilot", "必須使用 New Outlook for Windows、新版 Outlook for Mac、Web 或 Mobile（不支援舊版 Legacy）"],
        ["權限與標籤繼承鐵律", "永遠遵守 Graph 權限、來源 ACL 與 Purview 敏感度標籤；衍生新檔會自動繼承原標籤"],
        ["負責任 AI 驗證原則", "對外發送、財務、人事或合規決策必選「引用來源查核 (Citation checks) + 人工覆核 (Human review)」"]
      ]
    }
  ];

  // Persistent state & active quiz state
  let store = loadStore();
  let session = null;
  let timerHandle = null;
  let pickedMatchChoice = null; // For tap-to-assign in match questions

  // ---------- Utilities ----------
  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatRichText(str) {
    return escapeHtml(str).replace(/`([^`]+)`/g, '<code class="inline-code">$1</code>');
  }

  function formatParagraphs(str) {
    return String(str ?? "")
      .split(/\n+/)
      .filter(line => line.trim().length > 0)
      .map(line => `<p>${formatRichText(line)}</p>`)
      .join("");
  }

  function loadStore() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        const prefs = parsed.prefs || {};
        return {
          history: parsed.history || {},
          mistakes: Array.isArray(parsed.mistakes) ? parsed.mistakes : [],
          bestMockScore: parsed.bestMockScore ?? null,
          prefs: {
            showEnKeywords: prefs.showEnKeywords !== undefined ? Boolean(prefs.showEnKeywords) : true,
            sandboxChecks: Array.isArray(prefs.sandboxChecks) ? prefs.sandboxChecks : []
          }
        };
      }
    } catch (_) {}
    return {
      history: {},
      mistakes: [],
      bestMockScore: null,
      prefs: { showEnKeywords: true, sandboxChecks: [] }
    };
  }

  function saveStore() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
    } catch (_) {}
  }

  function shuffleArray(arr) {
    const copy = arr.slice();
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  // ---------- Question Type Helpers & Grading ----------
  function getTypeLabel(q) {
    if (q.type === "multi") return `複選題（選 ${q.selectCount} 項）`;
    if (q.type === "yesno") return `是非題組（${q.statements.length} 句）`;
    if (q.type === "match") return `情境配對（${q.pairs.length} 組）`;
    return "單選題";
  }

  function isAnswerComplete(q, ans) {
    if (ans === undefined || ans === null) return false;
    if (q.type === "single") return typeof ans === "number";
    if (q.type === "multi") return Array.isArray(ans) && ans.length === q.selectCount;
    if (q.type === "yesno") {
      return (
        Array.isArray(ans) &&
        ans.length === q.statements.length &&
        ans.every(v => typeof v === "boolean")
      );
    }
    if (q.type === "match") {
      return (
        Array.isArray(ans) &&
        ans.length === q.pairs.length &&
        ans.every(v => typeof v === "number")
      );
    }
    return false;
  }

  function isAnswerPartial(q, ans) {
    if (ans === undefined || ans === null || isAnswerComplete(q, ans)) return false;
    if (q.type === "multi") return Array.isArray(ans) && ans.length > 0;
    if (q.type === "yesno") return Array.isArray(ans) && ans.some(v => typeof v === "boolean");
    if (q.type === "match") return Array.isArray(ans) && ans.some(v => typeof v === "number");
    return false;
  }

  function isAnswerCorrect(q, ans) {
    if (!isAnswerComplete(q, ans)) return false;
    if (q.type === "single") return ans === q.answer;
    if (q.type === "multi") {
      const expected = q.answers.slice().sort((a, b) => a - b);
      const actual = ans.slice().sort((a, b) => a - b);
      return expected.length === actual.length && expected.every((v, i) => v === actual[i]);
    }
    if (q.type === "yesno") {
      return q.statements.every((st, i) => ans[i] === st.answer);
    }
    if (q.type === "match") {
      return q.pairs.every((pr, i) => ans[i] === pr.answer);
    }
    return false;
  }

  function getIncompleteHint(q, ans) {
    if (q.type === "multi") {
      const cur = Array.isArray(ans) ? ans.length : 0;
      const remain = Math.max(0, q.selectCount - cur);
      return remain === 0
        ? `已選滿 ${q.selectCount} 項，可確認作答`
        : `已選 ${cur} / ${q.selectCount} 項（還需選 ${remain} 項）`;
    }
    if (q.type === "yesno") {
      const done = Array.isArray(ans) ? ans.filter(v => typeof v === "boolean").length : 0;
      const total = q.statements.length;
      return done === total
        ? `全部 ${total} 句皆已判斷，可確認作答`
        : `已判斷 ${done} / ${total} 句（尚有 ${total - done} 句未選）`;
    }
    if (q.type === "match") {
      const done = Array.isArray(ans) ? ans.filter(v => typeof v === "number").length : 0;
      const total = q.pairs.length;
      return done === total
        ? `全部 ${total} 組皆已配對，可確認作答`
        : `已配對 ${done} / ${total} 組（尚有 ${total - done} 組未配對）`;
    }
    return "";
  }

  function renderEnKeywordsHtml(keywords, prefix = "考場英文關鍵字：") {
    if (!store.prefs.showEnKeywords || !Array.isArray(keywords) || keywords.length === 0) {
      return "";
    }
    const chips = keywords
      .map(kw => `<span class="en-kw-chip">${escapeHtml(kw)}</span>`)
      .join("");
    return `<span class="en-kw-label">${escapeHtml(prefix)}</span>${chips}`;
  }

  function renderCorrectAnswerOnlyHtml(q) {
    if (q.type === "single") {
      return `<div><strong>正確答案：${LETTERS[q.answer]}.</strong> ${formatRichText(q.options[q.answer])}</div>`;
    }
    if (q.type === "multi") {
      const items = q.answers
        .slice()
        .sort((a, b) => a - b)
        .map(i => `<li><strong>${LETTERS[i]}.</strong> ${formatRichText(q.options[i])}</li>`)
        .join("");
      return `<div><strong>正確答案（共 ${q.selectCount} 項）：</strong><ul class="review-sublist">${items}</ul></div>`;
    }
    if (q.type === "yesno") {
      const items = q.statements
        .map((st, i) => {
          const yn = st.answer ? "是（Yes）" : "否（No）";
          return `<li><strong>句 ${i + 1}：${yn}</strong> — ${formatRichText(st.text)}</li>`;
        })
        .join("");
      return `<div><strong>正確判斷：</strong><ul class="review-sublist">${items}</ul></div>`;
    }
    if (q.type === "match") {
      const items = q.pairs
        .map((pr, i) => {
          const ch = q.choices[pr.answer];
          return `<li><strong>${i + 1}.</strong> ${formatRichText(pr.prompt)} → <strong>${LETTERS[pr.answer]}. ${formatRichText(ch)}</strong></li>`;
        })
        .join("");
      return `<div><strong>正確配對：</strong><ul class="review-sublist">${items}</ul></div>`;
    }
    return "";
  }

  function renderComparisonHtml(q, chosen) {
    if (q.type === "single") {
      const chosenText =
        typeof chosen === "number"
          ? `${LETTERS[chosen]}. ${formatRichText(q.options[chosen])}`
          : "未作答";
      return `
        <div><strong>你的答案：</strong>${chosenText}</div>
        <div><strong>正確答案：</strong>${LETTERS[q.answer]}. ${formatRichText(q.options[q.answer])}</div>
      `;
    }
    if (q.type === "multi") {
      const actual = Array.isArray(chosen) && chosen.length > 0
        ? chosen
            .slice()
            .sort((a, b) => a - b)
            .map(i => `${LETTERS[i]}. ${formatRichText(q.options[i])}`)
            .join("；")
        : "未作答";
      const expected = q.answers
        .slice()
        .sort((a, b) => a - b)
        .map(i => `${LETTERS[i]}. ${formatRichText(q.options[i])}`)
        .join("；");
      return `
        <div><strong>你的選擇：</strong>${actual}</div>
        <div><strong>正確答案（${q.selectCount} 項）：</strong>${expected}</div>
      `;
    }
    if (q.type === "yesno") {
      const rows = q.statements
        .map((st, i) => {
          const userVal = Array.isArray(chosen) ? chosen[i] : null;
          const userStr =
            typeof userVal === "boolean" ? (userVal ? "是 (Yes)" : "否 (No)") : "未作答";
          const corrStr = st.answer ? "是 (Yes)" : "否 (No)";
          const ok = userVal === st.answer;
          return `<li>
            <span class="${ok ? "review-sub-ok" : "review-sub-ng"}">${ok ? "✓" : "✗"} 句 ${i + 1}：</span>
            你答「${userStr}」｜正解「<strong>${corrStr}</strong>」
            <div class="muted">${formatRichText(st.text)}</div>
          </li>`;
        })
        .join("");
      return `<div><strong>逐句判斷對照：</strong><ul class="review-sublist">${rows}</ul></div>`;
    }
    if (q.type === "match") {
      const rows = q.pairs
        .map((pr, i) => {
          const userIdx = Array.isArray(chosen) ? chosen[i] : null;
          const userStr =
            typeof userIdx === "number"
              ? `${LETTERS[userIdx]}. ${formatRichText(q.choices[userIdx])}`
              : "未配對";
          const corrStr = `${LETTERS[pr.answer]}. ${formatRichText(q.choices[pr.answer])}`;
          const ok = userIdx === pr.answer;
          return `<li>
            <span class="${ok ? "review-sub-ok" : "review-sub-ng"}">${ok ? "✓" : "✗"} 項目 ${i + 1}：</span>
            <div>${formatRichText(pr.prompt)}</div>
            <div>你配對：${userStr}｜正確配對：<strong>${corrStr}</strong></div>
          </li>`;
        })
        .join("");
      return `<div><strong>逐組配對對照：</strong><ul class="review-sublist">${rows}</ul></div>`;
    }
    return "";
  }

  // ---------- Bilingual Preference Sync ----------
  function syncBilingualUI() {
    const on = store.prefs.showEnKeywords;
    const globalBtn = document.getElementById("btnGlobalBilingual");
    const globalLabel = document.getElementById("globalBilingualLabel");
    if (globalBtn && globalLabel) {
      globalBtn.classList.toggle("active", on);
      globalBtn.setAttribute("aria-pressed", String(on));
      globalLabel.textContent = on ? "雙語關鍵字：開" : "雙語關鍵字：關";
    }

    const chkHome = document.getElementById("chkBilingualHome");
    if (chkHome) chkHome.checked = on;

    const quizBtn = document.getElementById("btnQuizBilingual");
    if (quizBtn) {
      quizBtn.classList.toggle("active", on);
      quizBtn.textContent = on ? "🔤 英文關鍵字：開" : "🔤 英文關鍵字：關";
    }
  }

  function setBilingualEnabled(enabled) {
    store.prefs.showEnKeywords = Boolean(enabled);
    saveStore();
    syncBilingualUI();

    const activeView = document.querySelector(".view.active");
    if (!activeView) return;
    if (activeView.id === "view-quiz" && session) renderQuestion();
    else if (activeView.id === "view-result" && session && session.resultDetails) {
      renderResultReview(session.lastReviewWrongOnly !== false);
    } else if (activeView.id === "view-mistakes") {
      renderMistakes();
    }
  }

  // ---------- Navigation ----------
  function showView(viewId) {
    document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
    const target = document.getElementById(`view-${viewId}`);
    if (target) target.classList.add("active");

    document.querySelectorAll(".nav-btn").forEach(b => {
      b.classList.toggle("active", b.dataset.view === viewId);
    });

    if (viewId === "home") renderHome();
    if (viewId === "sandbox") renderSandboxGuide();
    if (viewId === "mistakes") renderMistakes();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  // ---------- Home View ----------
  function renderHome() {
    const totalQ = QUESTIONS.length;
    const attemptedIds = Object.keys(store.history).filter(id =>
      QUESTIONS.some(q => q.id === id)
    );
    let totalRight = 0;
    let totalWrong = 0;
    attemptedIds.forEach(id => {
      totalRight += store.history[id].correct || 0;
      totalWrong += store.history[id].wrong || 0;
    });
    const totalTries = totalRight + totalWrong;
    const acc = totalTries > 0 ? Math.round((totalRight / totalTries) * 100) : null;

    const typeCounts = { single: 0, multi: 0, yesno: 0, match: 0 };
    QUESTIONS.forEach(q => {
      if (q.type in typeCounts) typeCounts[q.type] += 1;
    });

    document.getElementById("statAttempted").textContent = `${attemptedIds.length} / ${totalQ}`;
    document.getElementById("statAccuracy").textContent = acc === null ? "--%" : `${acc}%`;
    document.getElementById("statBestScore").textContent =
      store.bestMockScore === null ? "-- / 1000" : `${store.bestMockScore} / 1000`;
    document.getElementById("statMistakes").textContent = String(store.mistakes.length);
    document.getElementById("navMistakeCount").textContent = String(store.mistakes.length);
    document.getElementById("statTypesBar").textContent =
      `題庫組成（共 ${totalQ} 題）：單選 ${typeCounts.single} ・ 複選 ${typeCounts.multi} ・ 是非題組 ${typeCounts.yesno} ・ 情境配對 ${typeCounts.match}`;

    const btnMock = document.getElementById("btnStartMock");
    btnMock.textContent = `開始 45 分鐘全真模考（${totalQ} 題）`;
    const interactiveCount = QUESTIONS.filter(q => q.type !== "single").length;
    const btnInteractive = document.getElementById("btnStartInteractive");
    btnInteractive.textContent = `互動題型專攻（多選・是非・配對｜${interactiveCount} 題）`;

    const grid = document.getElementById("domainGrid");
    grid.innerHTML = "";
    DOMAINS.forEach(d => {
      const dQs = QUESTIONS.filter(q => q.domain === d.id);
      let dRight = 0;
      let dTries = 0;
      const dt = { single: 0, multi: 0, yesno: 0, match: 0 };
      dQs.forEach(q => {
        if (q.type in dt) dt[q.type] += 1;
        const h = store.history[q.id];
        if (h) {
          dRight += h.correct || 0;
          dTries += (h.correct || 0) + (h.wrong || 0);
        }
      });
      const dAccText = dTries > 0 ? `正確率 ${Math.round((dRight / dTries) * 100)}%` : "尚未練習";
      const typeChips = Object.entries(dt)
        .filter(([, count]) => count > 0)
        .map(([k, count]) => `<span class="domain-type-chip">${TYPE_META[k].short} ${count}</span>`)
        .join("");

      const card = document.createElement("div");
      card.className = "domain-card";
      card.innerHTML = `
        <div>
          <div class="domain-top">
            <h3>${escapeHtml(d.title)}</h3>
            <span class="domain-weight">佔比 ${escapeHtml(d.weight)}</span>
          </div>
          <p class="domain-desc">${escapeHtml(d.desc)}</p>
          <div class="domain-type-chips">${typeChips}</div>
        </div>
        <div class="domain-meta">
          <span>共 ${dQs.length} 題｜${dAccText}</span>
          <button class="btn btn-primary btn-sm" data-domain="${d.id}">開始專項練習</button>
        </div>
      `;
      card.querySelector("button").addEventListener("click", () => {
        startQuiz({
          mode: "practice",
          title: `${d.title} 專項練習`,
          questions: dQs,
          timedMinutes: 0
        });
      });
      grid.appendChild(card);
    });
  }

  // ---------- Sandbox Guide View ----------
  function renderSandboxGuide() {
    const container = document.getElementById("sandboxSteps");
    const badge = document.getElementById("sandboxProgressBadge");
    const checkedSet = new Set(store.prefs.sandboxChecks || []);

    badge.textContent = `已完成 ${checkedSet.size} / ${SANDBOX_STEPS.length} 步`;
    container.innerHTML = "";

    SANDBOX_STEPS.forEach(step => {
      const done = checkedSet.has(step.id);
      const label = document.createElement("label");
      label.className = `sandbox-step${done ? " done" : ""}`;
      label.innerHTML = `
        <input type="checkbox" ${done ? "checked" : ""} data-step-id="${step.id}" />
        <div>
          <div class="sandbox-step-title">
            <span class="sandbox-step-time">${escapeHtml(step.time)}</span>
            ${escapeHtml(step.title)}
          </div>
          <p class="sandbox-step-desc">${escapeHtml(step.desc)}</p>
        </div>
      `;
      label.querySelector("input").addEventListener("change", e => {
        const next = new Set(store.prefs.sandboxChecks || []);
        if (e.target.checked) next.add(step.id);
        else next.delete(step.id);
        store.prefs.sandboxChecks = Array.from(next);
        saveStore();
        renderSandboxGuide();
      });
      container.appendChild(label);
    });
  }

  // ---------- Cheatsheet View ----------
  function renderCheatsheet() {
    const grid = document.getElementById("cheatGrid");
    grid.innerHTML = "";
    CHEATSHEETS.forEach(sheet => {
      const card = document.createElement("div");
      card.className = "cheat-card";
      const ths = sheet.headers.map(h => `<th>${escapeHtml(h)}</th>`).join("");
      const trs = sheet.rows
        .map(row => `<tr>${row.map(cell => `<td>${formatRichText(cell)}</td>`).join("")}</tr>`)
        .join("");
      card.innerHTML = `
        <h3>${escapeHtml(sheet.title)}</h3>
        <table class="cheat-table">
          <thead><tr>${ths}</tr></thead>
          <tbody>${trs}</tbody>
        </table>
      `;
      grid.appendChild(card);
    });
  }

  // ---------- Mistakes View ----------
  function renderMistakes() {
    document.getElementById("navMistakeCount").textContent = String(store.mistakes.length);
    const list = document.getElementById("mistakeList");
    const btnPractice = document.getElementById("btnPracticeMistakes");
    const mistakeQs = store.mistakes
      .map(id => QUESTIONS.find(q => q.id === id))
      .filter(Boolean);

    btnPractice.disabled = mistakeQs.length === 0;

    if (mistakeQs.length === 0) {
      list.innerHTML = `
        <div class="card-panel" style="text-align:center; padding: 40px 20px;">
          <h3>目前沒有待複習的錯題！</h3>
          <p class="muted">開始一場全真模考、互動題型專攻或分領域練習，系統會自動收集各題型答錯的題目。</p>
        </div>
      `;
      return;
    }

    list.innerHTML = "";
    mistakeQs.forEach(q => {
      const item = document.createElement("div");
      item.className = "review-item ng";
      const kwHtml = renderEnKeywordsHtml(q.enKeywords);
      item.innerHTML = `
        <div class="q-meta" style="margin-bottom:6px;">
          <span class="q-domain-tag">${escapeHtml(q.id)}・Domain ${q.domain}</span>
          <span class="q-type-tag type-${escapeHtml(q.type)}">${escapeHtml(getTypeLabel(q))}</span>
          <span class="q-topic-tag">${escapeHtml(q.topic)}</span>
          <button class="btn btn-ghost btn-sm" style="margin-left:auto;" data-remove="${escapeHtml(q.id)}">移出錯題本</button>
        </div>
        <div class="review-q">${formatRichText(q.question)}</div>
        ${kwHtml ? `<div class="en-keywords-bar">${kwHtml}</div>` : ""}
        <div class="review-ans">${renderCorrectAnswerOnlyHtml(q)}</div>
        <div class="review-exp">
          ${formatParagraphs(q.explanation)}
          <div class="exp-ref">知識庫座標：${escapeHtml(q.ref)}</div>
        </div>
      `;
      item.querySelector("[data-remove]").addEventListener("click", () => {
        store.mistakes = store.mistakes.filter(id => id !== q.id);
        saveStore();
        renderMistakes();
      });
      list.appendChild(item);
    });
  }

  // ---------- Quiz Session Lifecycle ----------
  function startQuiz({ mode, title, questions, timedMinutes, isMistakeMode = false }) {
    if (!questions || questions.length === 0) return;
    stopTimer();
    pickedMatchChoice = null;
    const shouldShuffle = document.getElementById("chkShuffle").checked;
    const list = shouldShuffle ? shuffleArray(questions) : questions.slice();

    session = {
      mode, // "mock" | "practice"
      title,
      isMistakeMode,
      questions: list,
      index: 0,
      answers: {},
      revealed: new Set(),
      recorded: new Set(),
      flags: new Set(),
      remainingSec: timedMinutes > 0 ? timedMinutes * 60 : 0,
      isTimed: timedMinutes > 0,
      startedAt: Date.now(),
      resultDetails: null,
      lastReviewWrongOnly: true
    };

    document.getElementById("quizModeBadge").textContent = title;
    const timerBox = document.getElementById("timerBox");
    if (session.isTimed) {
      timerBox.classList.remove("hidden", "urgent");
      updateTimerDisplay();
      timerHandle = setInterval(() => {
        session.remainingSec -= 1;
        updateTimerDisplay();
        if (session.remainingSec <= 0) {
          stopTimer();
          alert("時間到！系統將自動為你交卷並產生診斷報告。");
          finishQuiz(true);
        }
      }, 1000);
    } else {
      timerBox.classList.add("hidden");
    }

    showView("quiz");
    renderQuestion();
  }

  function stopTimer() {
    if (timerHandle) {
      clearInterval(timerHandle);
      timerHandle = null;
    }
  }

  function updateTimerDisplay() {
    const box = document.getElementById("timerBox");
    const m = Math.floor(Math.max(0, session.remainingSec) / 60);
    const s = Math.max(0, session.remainingSec) % 60;
    box.textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    box.classList.toggle("urgent", session.remainingSec <= 300);
  }

  function countCompletedAnswers() {
    if (!session) return 0;
    return session.questions.reduce(
      (acc, q, idx) => acc + (isAnswerComplete(q, session.answers[idx]) ? 1 : 0),
      0
    );
  }

  // ---------- Quiz Question Rendering ----------
  function renderQuestion() {
    const q = session.questions[session.index];
    const total = session.questions.length;
    const answeredCount = countCompletedAnswers();
    const chosen = session.answers[session.index];
    const isLocked = session.mode === "practice" && session.revealed.has(session.index);

    document.getElementById("quizProgressText").textContent =
      `第 ${session.index + 1} / ${total} 題（已完成 ${answeredCount} 題）`;
    document.getElementById("quizProgressBar").style.width =
      `${Math.round(((session.index + 1) / total) * 100)}%`;

    document.getElementById("qDomainTag").textContent = `Domain ${q.domain} (${q.id})`;
    const typeTag = document.getElementById("qTypeTag");
    typeTag.textContent = getTypeLabel(q);
    typeTag.className = `q-type-tag type-${q.type}`;

    document.getElementById("qTopicTag").textContent = q.topic;
    document.getElementById("qDiffTag").textContent = `難度：${DIFF_MAP[q.difficulty] || q.difficulty}`;
    syncBilingualUI();

    const flagBtn = document.getElementById("btnFlagQuestion");
    const isFlagged = session.flags.has(session.index);
    flagBtn.classList.toggle("flagged", isFlagged);
    flagBtn.textContent = isFlagged ? "★ 已標記待確認" : "☆ 標記待確認";

    document.getElementById("qTitle").innerHTML = formatRichText(q.question);

    // Bilingual keywords bar
    const kwBar = document.getElementById("qEnKeywordsBar");
    const kwHtml = renderEnKeywordsHtml(q.enKeywords);
    if (kwHtml) {
      kwBar.innerHTML = kwHtml;
      kwBar.classList.remove("hidden");
    } else {
      kwBar.innerHTML = "";
      kwBar.classList.add("hidden");
    }

    // Type-specific instruction & footer shortcut hint
    const instEl = document.getElementById("qInstruction");
    const footerHint = document.getElementById("qFooterHint");
    const optionsList = document.getElementById("optionsList");
    optionsList.innerHTML = "";

    if (q.type === "single") {
      instEl.classList.add("hidden");
      footerHint.textContent = "快捷鍵：A–D / 1–4 選答｜←/→ 換題｜F 標記｜K 雙語";
      renderSingleQuestion(q, chosen, isLocked, optionsList);
    } else if (q.type === "multi") {
      const selCount = Array.isArray(chosen) ? chosen.length : 0;
      instEl.classList.remove("hidden");
      instEl.innerHTML = `<span>請勾選 <strong>${q.selectCount}</strong> 個正確選項（全對才計分）</span><span>目前：<strong>${selCount} / ${q.selectCount}</strong></span>`;
      footerHint.textContent = "快捷鍵：A–E / 1–5 勾選｜Enter 確認｜←/→ 換題｜F 標記｜K 雙語";
      renderMultiQuestion(q, chosen, isLocked, optionsList);
    } else if (q.type === "yesno") {
      const doneCount = Array.isArray(chosen) ? chosen.filter(v => typeof v === "boolean").length : 0;
      instEl.classList.remove("hidden");
      instEl.innerHTML = `<span>請逐句判斷「<strong>是（Yes）</strong>」或「<strong>否（No）</strong>」（${q.statements.length} 句全對計分）</span><span>目前：<strong>${doneCount} / ${q.statements.length}</strong></span>`;
      footerHint.textContent = "快捷鍵：←/→ 換題｜Enter 確認｜F 標記｜K 雙語";
      renderYesNoQuestion(q, chosen, isLocked, optionsList);
    } else if (q.type === "match") {
      const doneCount = Array.isArray(chosen) ? chosen.filter(v => typeof v === "number").length : 0;
      instEl.classList.remove("hidden");
      instEl.innerHTML = `<span>桌機可<strong>拖曳</strong>上方項目卡片（或點選卡片再點下方情境），亦可使用<strong>下拉選單</strong>配對</span><span>目前：<strong>${doneCount} / ${q.pairs.length}</strong></span>`;
      footerHint.textContent = "快捷鍵：←/→ 換題｜Enter 確認｜F 標記｜K 雙語";
      renderMatchQuestion(q, chosen, isLocked, optionsList);
    }

    // Practice confirm button (for multi / yesno / match before reveal)
    const confirmRow = document.getElementById("practiceConfirmRow");
    const confirmBtn = document.getElementById("btnConfirmAnswer");
    const confirmStatus = document.getElementById("confirmStatusText");
    if (session.mode === "practice" && q.type !== "single" && !isLocked) {
      const complete = isAnswerComplete(q, chosen);
      confirmRow.classList.remove("hidden");
      confirmBtn.disabled = !complete;
      confirmStatus.textContent = getIncompleteHint(q, chosen);
    } else {
      confirmRow.classList.add("hidden");
    }

    // Explanation box (practice mode once revealed)
    const expBox = document.getElementById("explanationBox");
    if (isLocked) {
      const isRight = isAnswerCorrect(q, chosen);
      expBox.classList.remove("hidden", "is-correct", "is-wrong");
      expBox.classList.add(isRight ? "is-correct" : "is-wrong");
      document.getElementById("expHeader").textContent = buildExpHeader(q, chosen, isRight);
      document.getElementById("expBody").innerHTML = formatParagraphs(q.explanation);

      const expKw = document.getElementById("expKeywords");
      const expKwHtml = renderEnKeywordsHtml(q.enKeywords, "關鍵字速記：");
      if (expKwHtml) {
        expKw.innerHTML = expKwHtml;
        expKw.classList.remove("hidden");
      } else {
        expKw.innerHTML = "";
        expKw.classList.add("hidden");
      }
      document.getElementById("expRef").textContent = `知識庫座標：${q.ref}`;
    } else {
      expBox.classList.add("hidden");
    }

    document.getElementById("btnPrev").disabled = session.index === 0;
    const isLast = session.index === total - 1;
    document.getElementById("btnNext").classList.toggle("hidden", isLast);
    document.getElementById("btnSubmitExam").classList.toggle("hidden", !isLast);

    renderPalette();
  }

  function buildExpHeader(q, chosen, isRight) {
    if (q.type === "single") {
      return isRight
        ? `✓ 答對了！正確答案為 ${LETTERS[q.answer]}`
        : `✗ 答錯了！你選了 ${LETTERS[chosen]}，正確答案為 ${LETTERS[q.answer]}`;
    }
    if (q.type === "multi") {
      const ansLetters = q.answers
        .slice()
        .sort((a, b) => a - b)
        .map(i => LETTERS[i])
        .join("、");
      const userLetters = (chosen || [])
        .slice()
        .sort((a, b) => a - b)
        .map(i => LETTERS[i])
        .join("、");
      return isRight
        ? `✓ 完全正確！正確選項為 ${ansLetters}`
        : `✗ 複選未全對！你選了 ${userLetters || "未選"}，正確選項為 ${ansLetters}`;
    }
    if (q.type === "yesno") {
      const rightCount = q.statements.filter((st, i) => chosen && chosen[i] === st.answer).length;
      return isRight
        ? `✓ 3 句判斷全對！`
        : `✗ 判斷對了 ${rightCount} / ${q.statements.length} 句（是非題組須全對計分，請核對下方逐句解析）`;
    }
    if (q.type === "match") {
      const rightCount = q.pairs.filter((pr, i) => chosen && chosen[i] === pr.answer).length;
      return isRight
        ? `✓ 全部 ${q.pairs.length} 組情境配對正確！`
        : `✗ 配對正確 ${rightCount} / ${q.pairs.length} 組（請對照上方紅框項目修正觀念）`;
    }
    return isRight ? "✓ 答對了！" : "✗ 答錯了！";
  }

  function renderSingleQuestion(q, chosen, isLocked, container) {
    q.options.forEach((optText, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "option-btn";
      if (isLocked) {
        btn.disabled = true;
        if (idx === q.answer) btn.classList.add("correct");
        else if (idx === chosen && chosen !== q.answer) btn.classList.add("wrong");
      } else if (chosen === idx) {
        btn.classList.add("selected");
      }

      btn.innerHTML = `
        <span class="option-letter">${LETTERS[idx]}</span>
        <span class="option-text">${formatRichText(optText)}</span>
      `;
      btn.addEventListener("click", () => handleSingleSelect(idx));
      container.appendChild(btn);
    });
  }

  function renderMultiQuestion(q, chosen, isLocked, container) {
    const selected = Array.isArray(chosen) ? chosen : [];
    const correctSet = new Set(q.answers);

    q.options.forEach((optText, idx) => {
      const isSelected = selected.includes(idx);
      const isRightOpt = correctSet.has(idx);
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "option-btn multi-opt";
      let badgeHtml = "";

      if (isLocked) {
        btn.disabled = true;
        if (isSelected && isRightOpt) {
          btn.classList.add("correct");
          badgeHtml = '<span class="option-badge ok">✓ 正確</span>';
        } else if (!isSelected && isRightOpt) {
          btn.classList.add("missed");
          badgeHtml = '<span class="option-badge miss">漏選</span>';
        } else if (isSelected && !isRightOpt) {
          btn.classList.add("wrong");
          badgeHtml = '<span class="option-badge ng">✗ 誤選</span>';
        }
      } else if (isSelected) {
        btn.classList.add("selected");
      }

      const mark = isSelected ? "☑" : "☐";
      btn.innerHTML = `
        <span class="option-letter">${mark} ${LETTERS[idx]}</span>
        <span class="option-text">${formatRichText(optText)}</span>
        ${badgeHtml}
      `;
      btn.addEventListener("click", () => handleMultiToggle(idx));
      container.appendChild(btn);
    });
  }

  function renderYesNoQuestion(q, chosen, isLocked, container) {
    const vals = Array.isArray(chosen) ? chosen : Array(q.statements.length).fill(null);
    const wrap = document.createElement("div");
    wrap.className = "yesno-list";

    q.statements.forEach((st, stIdx) => {
      const userVal = vals[stIdx];
      const row = document.createElement("div");
      row.className = "yesno-row";
      let feedbackHtml = "";

      if (isLocked) {
        const ok = userVal === st.answer;
        row.classList.add(ok ? "correct" : "wrong");
        const corrText = st.answer ? "是 (Yes)" : "否 (No)";
        feedbackHtml = ok
          ? `<div class="yn-feedback ok">✓ 判斷正確</div>`
          : `<div class="yn-feedback ng">✗ 正解：${corrText}</div>`;
      }

      const yesClasses = ["yn-btn"];
      const noClasses = ["yn-btn"];
      if (isLocked) {
        if (st.answer === true) yesClasses.push("correct");
        else if (userVal === true) yesClasses.push("wrong");
        if (st.answer === false) noClasses.push("correct");
        else if (userVal === false) noClasses.push("wrong");
      } else {
        if (userVal === true) yesClasses.push("selected");
        if (userVal === false) noClasses.push("selected");
      }

      row.innerHTML = `
        <div class="yesno-stmt">
          <span class="yesno-num">${stIdx + 1}</span>
          <span>${formatRichText(st.text)}</span>
        </div>
        <div class="yesno-controls">
          <div class="yesno-btn-group">
            <button type="button" class="${yesClasses.join(" ")}" data-st="${stIdx}" data-val="true" ${isLocked ? "disabled" : ""}>是 (Yes)</button>
            <button type="button" class="${noClasses.join(" ")}" data-st="${stIdx}" data-val="false" ${isLocked ? "disabled" : ""}>否 (No)</button>
          </div>
          ${feedbackHtml}
        </div>
      `;

      if (!isLocked) {
        row.querySelectorAll(".yn-btn").forEach(btn => {
          btn.addEventListener("click", () => {
            const val = btn.dataset.val === "true";
            handleYesNoSelect(stIdx, val);
          });
        });
      }
      wrap.appendChild(row);
    });

    container.appendChild(wrap);
  }

  function renderMatchQuestion(q, chosen, isLocked, container) {
    const vals = Array.isArray(chosen) ? chosen : Array(q.pairs.length).fill(null);
    const wrap = document.createElement("div");
    wrap.className = "match-wrap";

    // Track usage counts for duplicate hint and chip status
    const usage = {};
    vals.forEach(v => {
      if (typeof v === "number") usage[v] = (usage[v] || 0) + 1;
    });
    const hasDuplicate = Object.values(usage).some(c => c > 1);

    // 1. Choices Pool (draggable on desktop + clickable for tap-to-match)
    const pool = document.createElement("div");
    pool.className = "match-pool";
    pool.innerHTML = `<div class="match-pool-title">候選項目（Choices）${!isLocked ? " — 可拖曳至下方情境，或點選項目後再點情境" : ""}</div>`;
    const chipsDiv = document.createElement("div");
    chipsDiv.className = "match-chips";

    q.choices.forEach((choiceText, chIdx) => {
      const chip = document.createElement("div");
      const isUsed = (usage[chIdx] || 0) > 0;
      const isPicked = !isLocked && pickedMatchChoice === chIdx;
      chip.className = `match-chip${isUsed ? " used" : ""}${isPicked ? " active-pick" : ""}${isLocked ? " locked" : ""}`;
      chip.draggable = !isLocked;
      chip.innerHTML = `
        <span class="match-chip-letter">${LETTERS[chIdx]}</span>
        <span>${formatRichText(choiceText)}</span>
        ${isUsed ? '<span class="match-chip-used-tag">已配對</span>' : ""}
      `;

      if (!isLocked) {
        chip.addEventListener("dragstart", e => {
          e.dataTransfer.setData("text/plain", String(chIdx));
          e.dataTransfer.effectAllowed = "copyMove";
        });
        chip.addEventListener("click", () => {
          pickedMatchChoice = pickedMatchChoice === chIdx ? null : chIdx;
          renderQuestion();
        });
      }
      chipsDiv.appendChild(chip);
    });

    pool.appendChild(chipsDiv);
    wrap.appendChild(pool);

    if (hasDuplicate && !isLocked) {
      const warn = document.createElement("div");
      warn.className = "match-dup-warn";
      warn.textContent = "提醒：有部分候選項目被重複指派至多個情境，請確認題幹是否規定「每個選項僅使用一次」。";
      wrap.appendChild(warn);
    }

    // 2. Pairs (each with drop target + accessible select dropdown)
    const pairsDiv = document.createElement("div");
    pairsDiv.className = "match-pairs";

    q.pairs.forEach((pr, pairIdx) => {
      const curVal = vals[pairIdx];
      const row = document.createElement("div");
      row.className = "match-pair-row";
      if (!isLocked && pickedMatchChoice !== null) row.classList.add("pick-ready");

      let feedbackHtml = "";
      if (isLocked) {
        const ok = curVal === pr.answer;
        row.classList.add(ok ? "correct" : "wrong");
        feedbackHtml = ok
          ? `<div class="match-feedback ok">✓ 配對正確</div>`
          : `<div class="match-feedback ng">✗ 正確配對：${LETTERS[pr.answer]}. ${formatRichText(q.choices[pr.answer])}</div>`;
      }

      const optsHtml = [
        `<option value="">— 請選擇配對項目 —</option>`,
        ...q.choices.map(
          (ch, ci) =>
            `<option value="${ci}" ${curVal === ci ? "selected" : ""}>${LETTERS[ci]}. ${escapeHtml(ch)}</option>`
        )
      ].join("");

      row.innerHTML = `
        <div class="match-prompt">
          <span class="yesno-num">${pairIdx + 1}</span>
          <span>${formatRichText(pr.prompt)}</span>
        </div>
        <div class="match-select-row">
          <select class="match-select${typeof curVal === "number" ? " has-value" : ""}" aria-label="配對項目 ${pairIdx + 1}" ${isLocked ? "disabled" : ""}>
            ${optsHtml}
          </select>
          ${!isLocked && typeof curVal === "number" ? `<button type="button" class="btn btn-ghost btn-sm" data-clear-pair="${pairIdx}">清除</button>` : ""}
        </div>
        ${feedbackHtml}
      `;

      if (!isLocked) {
        const selectEl = row.querySelector("select");
        selectEl.addEventListener("change", e => {
          const raw = e.target.value;
          handleMatchSelect(pairIdx, raw === "" ? null : Number(raw));
        });

        const clearBtn = row.querySelector("[data-clear-pair]");
        if (clearBtn) {
          clearBtn.addEventListener("click", e => {
            e.stopPropagation();
            handleMatchSelect(pairIdx, null);
          });
        }

        // Drag and Drop support
        row.addEventListener("dragover", e => {
          e.preventDefault();
          row.classList.add("drag-over");
        });
        row.addEventListener("dragleave", () => {
          row.classList.remove("drag-over");
        });
        row.addEventListener("drop", e => {
          e.preventDefault();
          row.classList.remove("drag-over");
          const data = e.dataTransfer.getData("text/plain");
          const idx = Number(data);
          if (!Number.isNaN(idx) && idx >= 0 && idx < q.choices.length) {
            handleMatchSelect(pairIdx, idx);
          }
        });

        // Tap-to-assign when a chip is active
        row.addEventListener("click", e => {
          if (pickedMatchChoice === null) return;
          if (e.target.tagName === "SELECT" || e.target.tagName === "BUTTON") return;
          const assigned = pickedMatchChoice;
          pickedMatchChoice = null;
          handleMatchSelect(pairIdx, assigned);
        });
      }

      pairsDiv.appendChild(row);
    });

    wrap.appendChild(pairsDiv);
    container.appendChild(wrap);
  }

  // ---------- Answer Handlers ----------
  function handleSingleSelect(optIdx) {
    if (!session) return;
    const q = session.questions[session.index];
    if (q.type !== "single") return;
    if (session.mode === "practice" && session.revealed.has(session.index)) return;

    session.answers[session.index] = optIdx;
    if (session.mode === "practice") {
      revealAndRecordCurrent();
    } else {
      renderQuestion();
    }
  }

  function handleMultiToggle(optIdx) {
    if (!session) return;
    const q = session.questions[session.index];
    if (q.type !== "multi") return;
    if (session.mode === "practice" && session.revealed.has(session.index)) return;

    const current = Array.isArray(session.answers[session.index])
      ? session.answers[session.index].slice()
      : [];
    const pos = current.indexOf(optIdx);
    if (pos >= 0) {
      current.splice(pos, 1);
    } else {
      if (current.length >= q.selectCount) {
        // Replace oldest or block? Blocking with clear status prevents accidental deselection.
        const instEl = document.getElementById("qInstruction");
        if (instEl) {
          instEl.style.borderColor = "#f59e0b";
          setTimeout(() => {
            instEl.style.borderColor = "";
          }, 450);
        }
        return;
      }
      current.push(optIdx);
    }
    current.sort((a, b) => a - b);
    session.answers[session.index] = current;
    renderQuestion();
  }

  function handleYesNoSelect(stmtIdx, val) {
    if (!session) return;
    const q = session.questions[session.index];
    if (q.type !== "yesno") return;
    if (session.mode === "practice" && session.revealed.has(session.index)) return;

    const current = Array.isArray(session.answers[session.index])
      ? session.answers[session.index].slice()
      : Array(q.statements.length).fill(null);
    current[stmtIdx] = val;
    session.answers[session.index] = current;
    renderQuestion();
  }

  function handleMatchSelect(pairIdx, choiceIdx) {
    if (!session) return;
    const q = session.questions[session.index];
    if (q.type !== "match") return;
    if (session.mode === "practice" && session.revealed.has(session.index)) return;

    const current = Array.isArray(session.answers[session.index])
      ? session.answers[session.index].slice()
      : Array(q.pairs.length).fill(null);
    current[pairIdx] = choiceIdx;
    session.answers[session.index] = current;
    renderQuestion();
  }

  function revealAndRecordCurrent() {
    if (!session || session.mode !== "practice") return;
    const idx = session.index;
    const q = session.questions[idx];
    const ans = session.answers[idx];
    if (!isAnswerComplete(q, ans)) return;

    session.revealed.add(idx);
    if (!session.recorded.has(idx)) {
      session.recorded.add(idx);
      recordAnswer(q.id, isAnswerCorrect(q, ans), session.isMistakeMode);
    }
    pickedMatchChoice = null;
    renderQuestion();
  }

  function renderPalette() {
    const grid = document.getElementById("paletteGrid");
    grid.innerHTML = "";
    session.questions.forEach((q, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pal-btn";
      btn.textContent = String(idx + 1);
      btn.title = `第 ${idx + 1} 題｜${q.id}（${TYPE_META[q.type]?.short || "單選"}）`;

      const ans = session.answers[idx];
      const complete = isAnswerComplete(q, ans);
      const partial = isAnswerPartial(q, ans);

      if (session.mode === "practice" && session.revealed.has(idx)) {
        btn.classList.add(isAnswerCorrect(q, ans) ? "correct" : "wrong");
      } else if (complete) {
        btn.classList.add("answered");
      } else if (partial) {
        btn.classList.add("partial");
      }

      if (session.flags.has(idx)) btn.classList.add("flagged");
      if (idx === session.index) btn.classList.add("current");

      btn.addEventListener("click", () => {
        pickedMatchChoice = null;
        session.index = idx;
        renderQuestion();
      });
      grid.appendChild(btn);
    });
  }

  function recordAnswer(qId, isRight, removeFromMistakesOnRight) {
    if (!store.history[qId]) store.history[qId] = { correct: 0, wrong: 0 };
    if (isRight) {
      store.history[qId].correct += 1;
      if (removeFromMistakesOnRight) {
        store.mistakes = store.mistakes.filter(id => id !== qId);
      }
    } else {
      store.history[qId].wrong += 1;
      if (!store.mistakes.includes(qId)) store.mistakes.push(qId);
    }
    saveStore();
    document.getElementById("navMistakeCount").textContent = String(store.mistakes.length);
  }

  // ---------- Finish & Results ----------
  function finishQuiz(autoTimeout = false) {
    if (!session) return;
    const total = session.questions.length;
    const completedCount = countCompletedAnswers();
    if (!autoTimeout && completedCount < total) {
      const ok = confirm(
        `你還有 ${total - completedCount} 題尚未完整作答，確定要直接交卷並結算嗎？`
      );
      if (!ok) return;
    }

    stopTimer();
    pickedMatchChoice = null;

    let correctCount = 0;
    const domainStats = {
      1: { right: 0, total: 0 },
      2: { right: 0, total: 0 },
      3: { right: 0, total: 0 },
      4: { right: 0, total: 0 }
    };
    const typeStats = {
      single: { right: 0, total: 0 },
      multi: { right: 0, total: 0 },
      yesno: { right: 0, total: 0 },
      match: { right: 0, total: 0 }
    };

    const details = session.questions.map((q, idx) => {
      const chosen = session.answers[idx];
      const isRight = isAnswerCorrect(q, chosen);
      if (isRight) correctCount += 1;
      domainStats[q.domain].total += 1;
      if (isRight) domainStats[q.domain].right += 1;
      if (q.type in typeStats) {
        typeStats[q.type].total += 1;
        if (isRight) typeStats[q.type].right += 1;
      }

      if (session.mode === "mock") {
        if (!session.recorded.has(idx)) {
          session.recorded.add(idx);
          recordAnswer(q.id, isRight, false);
        }
      } else if (isAnswerComplete(q, chosen) && !session.recorded.has(idx)) {
        session.recorded.add(idx);
        recordAnswer(q.id, isRight, session.isMistakeMode);
      }

      return { q, idx, chosen, isRight };
    });

    const pct = Math.round((correctCount / total) * 100);
    const scaledScore = Math.round((correctCount / total) * 1000);
    const passed = scaledScore >= 700;

    if (session.mode === "mock" && total >= 40) {
      if (store.bestMockScore === null || scaledScore > store.bestMockScore) {
        store.bestMockScore = scaledScore;
        saveStore();
      }
    }

    const elapsedSec = Math.round((Date.now() - session.startedAt) / 1000);
    const elapsedMin = Math.floor(elapsedSec / 60);
    const elapsedRemSec = elapsedSec % 60;

    const ring = document.querySelector(".score-ring");
    ring.classList.remove("pass", "fail");
    ring.classList.add(passed ? "pass" : "fail");
    document.getElementById("resScoreNum").textContent = String(scaledScore);

    const statusBadge = document.getElementById("resStatusBadge");
    statusBadge.className = `result-status ${passed ? "pass" : "fail"}`;
    statusBadge.textContent =
      scaledScore >= 800
        ? "穩健過關區間（≥ 800 分）"
        : passed
          ? "通過官方及格線（≥ 700 分）"
          : "尚未達及格線（目標 700 分）";

    document.getElementById("resHeadline").textContent = `答對 ${correctCount} / ${total} 題（正確率 ${pct}%）`;
    document.getElementById("resSubtext").textContent =
      `本次測驗：${session.title}｜作答耗時 ${elapsedMin} 分 ${elapsedRemSec} 秒。` +
      (scaledScore >= 800
        ? "表現非常亮眼！建議考前再跑一次 5 分鐘 Exam Sandbox 並看過速查卡即可安心應試。"
        : passed
          ? "已跨過 700 分門檻，建議補強下方得分較低的領域與互動題型，衝上 800 分安全線。"
          : "別灰心！系統已自動將本次錯題收入「錯題本」，請針對下方弱項領域與互動題型重點複習後再戰。");

    // Domain bars
    const bars = document.getElementById("resDomainBars");
    bars.innerHTML = "";
    DOMAINS.forEach(d => {
      const st = domainStats[d.id];
      if (st.total === 0) return;
      const dPct = Math.round((st.right / st.total) * 100);
      const cls = dPct >= 80 ? "good" : dPct >= 70 ? "warn" : "bad";
      const row = document.createElement("div");
      row.className = "dbar-row";
      row.innerHTML = `
        <div class="dbar-label">
          <span>${escapeHtml(d.title)}</span>
          <span>${st.right} / ${st.total} 題（${dPct}%）</span>
        </div>
        <div class="dbar-track"><div class="dbar-fill ${cls}" style="width:${dPct}%"></div></div>
      `;
      bars.appendChild(row);
    });

    // Question type breakdown
    const typeGrid = document.getElementById("resTypeStats");
    typeGrid.innerHTML = "";
    Object.entries(typeStats).forEach(([tKey, st]) => {
      if (st.total === 0) return;
      const tPct = Math.round((st.right / st.total) * 100);
      const card = document.createElement("div");
      card.className = "type-stat-card";
      card.innerHTML = `
        <div class="type-stat-name"><span class="q-type-tag type-${tKey}">${TYPE_META[tKey].label}</span></div>
        <div class="type-stat-val">${tPct}%</div>
        <div class="type-stat-sub">答對 ${st.right} / ${st.total} 題</div>
      `;
      typeGrid.appendChild(card);
    });

    session.resultDetails = details;
    renderResultReview(true);
    showView("result");
  }

  function renderResultReview(wrongOnly) {
    session.lastReviewWrongOnly = wrongOnly;
    const list = document.getElementById("reviewList");
    const details = session.resultDetails || [];
    const filtered = wrongOnly ? details.filter(d => !d.isRight) : details;
    document.getElementById("reviewSectionTitle").textContent = wrongOnly
      ? `本次錯題檢討（共 ${filtered.length} 題）`
      : `全部題目詳解（共 ${filtered.length} 題）`;

    if (filtered.length === 0) {
      list.innerHTML = `<p class="muted" style="text-align:center;padding:20px;">太神了！本次測驗完全沒有錯題！</p>`;
      return;
    }

    list.innerHTML = "";
    filtered.forEach(({ q, idx, chosen, isRight }) => {
      const item = document.createElement("div");
      item.className = `review-item ${isRight ? "ok" : "ng"}`;
      const kwHtml = renderEnKeywordsHtml(q.enKeywords);
      item.innerHTML = `
        <div class="q-meta" style="margin-bottom:6px;">
          <span class="q-domain-tag">第 ${idx + 1} 題・${escapeHtml(q.id)}・Domain ${q.domain}</span>
          <span class="q-type-tag type-${escapeHtml(q.type)}">${escapeHtml(getTypeLabel(q))}</span>
          <span class="q-topic-tag">${escapeHtml(q.topic)}</span>
          <span class="q-diff-tag" style="color:${isRight ? "#15803d" : "#dc2626"}">${isRight ? "✓ 正確" : "✗ 錯誤"}</span>
        </div>
        <div class="review-q">${formatRichText(q.question)}</div>
        ${kwHtml ? `<div class="en-keywords-bar">${kwHtml}</div>` : ""}
        <div class="review-ans">${renderComparisonHtml(q, chosen)}</div>
        <div class="review-exp">
          ${formatParagraphs(q.explanation)}
          <div class="exp-ref">知識庫座標：${escapeHtml(q.ref)}</div>
        </div>
      `;
      list.appendChild(item);
    });
  }

  // ---------- Event Bindings ----------
  function confirmLeaveActiveQuiz() {
    if (session && document.getElementById("view-quiz").classList.contains("active")) {
      if (!confirm("確定離開目前進行中的測驗嗎？")) return false;
      stopTimer();
    }
    return true;
  }

  document.querySelectorAll(".nav-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      if (!confirmLeaveActiveQuiz()) return;
      showView(btn.dataset.view);
    });
  });

  const brandEl = document.getElementById("brandHome");
  brandEl.addEventListener("click", () => {
    if (!confirmLeaveActiveQuiz()) return;
    showView("home");
  });
  brandEl.addEventListener("keydown", e => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      if (!confirmLeaveActiveQuiz()) return;
      showView("home");
    }
  });

  document.getElementById("btnGlobalBilingual").addEventListener("click", () => {
    setBilingualEnabled(!store.prefs.showEnKeywords);
  });
  document.getElementById("chkBilingualHome").addEventListener("change", e => {
    setBilingualEnabled(e.target.checked);
  });
  document.getElementById("btnQuizBilingual").addEventListener("click", () => {
    setBilingualEnabled(!store.prefs.showEnKeywords);
  });

  document.getElementById("btnGoSandbox").addEventListener("click", () => showView("sandbox"));
  document.getElementById("btnSandboxPracticeInteractive").addEventListener("click", () => {
    const interactiveQs = QUESTIONS.filter(q => q.type !== "single");
    startQuiz({
      mode: "practice",
      title: `互動題型專攻（多選・是非・配對｜${interactiveQs.length} 題）`,
      questions: interactiveQs,
      timedMinutes: 0
    });
  });

  document.getElementById("btnStartMock").addEventListener("click", () => {
    startQuiz({
      mode: "mock",
      title: `45 分鐘全真模擬考（${QUESTIONS.length} 題）`,
      questions: QUESTIONS,
      timedMinutes: 45
    });
  });

  document.getElementById("btnStartInteractive").addEventListener("click", () => {
    const interactiveQs = QUESTIONS.filter(q => q.type !== "single");
    startQuiz({
      mode: "practice",
      title: `互動題型專攻（多選・是非・配對｜${interactiveQs.length} 題）`,
      questions: interactiveQs,
      timedMinutes: 0
    });
  });

  document.getElementById("btnStartQuick15").addEventListener("click", () => {
    const pool = shuffleArray(QUESTIONS.filter(q => q.domain === 1 || q.domain === 2)).slice(0, 15);
    startQuiz({
      mode: "practice",
      title: "Day 1 階段檢核（Domain 1 & 2｜15 題）",
      questions: pool,
      timedMinutes: 15
    });
  });

  document.getElementById("btnStartQuick15D2").addEventListener("click", () => {
    const pool = shuffleArray(QUESTIONS.filter(q => q.domain === 3 || q.domain === 4)).slice(0, 15);
    startQuiz({
      mode: "practice",
      title: "Day 2 階段檢核（Domain 3 & 4｜15 題）",
      questions: pool,
      timedMinutes: 15
    });
  });

  document.getElementById("btnQuitQuiz").addEventListener("click", () => {
    if (confirm("確定要結束目前測驗並返回首頁嗎？")) {
      stopTimer();
      showView("home");
    }
  });

  document.getElementById("btnFlagQuestion").addEventListener("click", () => {
    if (!session) return;
    if (session.flags.has(session.index)) session.flags.delete(session.index);
    else session.flags.add(session.index);
    renderQuestion();
  });

  document.getElementById("btnConfirmAnswer").addEventListener("click", revealAndRecordCurrent);

  document.getElementById("btnPrev").addEventListener("click", () => {
    if (session && session.index > 0) {
      pickedMatchChoice = null;
      session.index -= 1;
      renderQuestion();
    }
  });

  document.getElementById("btnNext").addEventListener("click", () => {
    if (session && session.index < session.questions.length - 1) {
      pickedMatchChoice = null;
      session.index += 1;
      renderQuestion();
    }
  });

  document.getElementById("btnSubmitExam").addEventListener("click", () => finishQuiz(false));
  document.getElementById("btnSubmitSide").addEventListener("click", () => finishQuiz(false));

  document.getElementById("btnReviewWrongOnly").addEventListener("click", () => renderResultReview(true));
  document.getElementById("btnReviewAll").addEventListener("click", () => renderResultReview(false));
  document.getElementById("btnBackHomeFromResult").addEventListener("click", () => showView("home"));

  document.getElementById("btnPracticeMistakes").addEventListener("click", () => {
    const qs = store.mistakes.map(id => QUESTIONS.find(q => q.id === id)).filter(Boolean);
    startQuiz({
      mode: "practice",
      title: `錯題專攻重練（${qs.length} 題）`,
      questions: qs,
      timedMinutes: 0,
      isMistakeMode: true
    });
  });

  document.getElementById("btnClearMistakes").addEventListener("click", () => {
    if (store.mistakes.length === 0) return;
    if (confirm("確定要清空所有錯題紀錄嗎？")) {
      store.mistakes = [];
      saveStore();
      renderMistakes();
    }
  });

  document.getElementById("btnResetStats").addEventListener("click", () => {
    if (confirm("確定要重置所有練習進度、最高分、錯題本與沙盒檢核進度嗎？")) {
      store = {
        history: {},
        mistakes: [],
        bestMockScore: null,
        prefs: { showEnKeywords: store.prefs.showEnKeywords, sandboxChecks: [] }
      };
      saveStore();
      renderHome();
    }
  });

  // Keyboard shortcuts during quiz
  document.addEventListener("keydown", e => {
    if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA" || e.target.tagName === "SELECT") {
      return;
    }
    const key = e.key.toLowerCase();

    if (key === "k" && !e.metaKey && !e.ctrlKey && !e.altKey) {
      setBilingualEnabled(!store.prefs.showEnKeywords);
      return;
    }

    if (!session || !document.getElementById("view-quiz").classList.contains("active")) return;

    const q = session.questions[session.index];
    const letterMap = { a: 0, b: 1, c: 2, d: 3, e: 4, "1": 0, "2": 1, "3": 2, "4": 3, "5": 4 };

    if (key in letterMap) {
      const idx = letterMap[key];
      if (q.type === "single" && idx < q.options.length) {
        handleSingleSelect(idx);
      } else if (q.type === "multi" && idx < q.options.length) {
        handleMultiToggle(idx);
      }
    } else if (e.key === "Enter" && session.mode === "practice" && q.type !== "single") {
      if (!session.revealed.has(session.index) && isAnswerComplete(q, session.answers[session.index])) {
        revealAndRecordCurrent();
      }
    } else if (e.key === "ArrowRight") {
      if (session.index < session.questions.length - 1) {
        pickedMatchChoice = null;
        session.index += 1;
        renderQuestion();
      }
    } else if (e.key === "ArrowLeft") {
      if (session.index > 0) {
        pickedMatchChoice = null;
        session.index -= 1;
        renderQuestion();
      }
    } else if (key === "f") {
      if (session.flags.has(session.index)) session.flags.delete(session.index);
      else session.flags.add(session.index);
      renderQuestion();
    }
  });

  // Init
  syncBilingualUI();
  renderCheatsheet();
  renderSandboxGuide();
  renderHome();
})();

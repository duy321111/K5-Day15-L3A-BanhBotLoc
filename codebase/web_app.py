"""Giao diện web local cho bản chạy thử — Trợ lý xếp lịch 1 ngày VinWonders Phú Quốc (Nhóm BanhBotLoc).

Không cần cài thêm thư viện ngoài (chỉ dùng thư viện chuẩn Python 3.10+).
Chạy bằng:
    python run.py web
hoặc:
    python codebase/web_app.py [--port 8000]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tracing  # noqa: E402
from agent import answer  # noqa: E402

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>VinWonders Phú Quốc — Trợ lý xếp lịch 1 ngày (BanhBotLoc)</title>
  <style>
    :root {
      --bg: #f4f7fb;
      --surface: #ffffff;
      --surface-soft: #f8fafc;
      --border: #e2e8f0;
      --text: #0f172a;
      --muted: #475569;
      --primary: #0ea5e9;
      --primary-dark: #0284c7;
      --accent: #f59e0b;
      --success-bg: #ecfdf5;
      --success-text: #065f46;
      --warn-bg: #fffbeb;
      --warn-text: #92400e;
      --danger-bg: #fef2f2;
      --danger-text: #991b1b;
      --show-bg: #eff6ff;
      --show-border: #3b82f6;
      --radius: 14px;
      --shadow: 0 8px 28px rgba(15, 23, 42, 0.06);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }
    header {
      background: linear-gradient(135deg, #0369a1 0%, #0ea5e9 55%, #06b6d4 100%);
      color: #fff;
      padding: 20px 24px;
      box-shadow: 0 4px 16px rgba(3, 105, 161, 0.18);
    }
    .header-inner {
      max-width: 1220px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    header h1 {
      margin: 0;
      font-size: 21px;
      font-weight: 700;
      letter-spacing: -0.01em;
    }
    header p {
      margin: 4px 0 0;
      font-size: 13.5px;
      opacity: 0.92;
    }
    .badge-group { display: flex; gap: 8px; flex-wrap: wrap; }
    .badge {
      background: rgba(255, 255, 255, 0.18);
      border: 1px solid rgba(255, 255, 255, 0.3);
      padding: 5px 11px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 600;
      backdrop-filter: blur(4px);
    }
    main {
      max-width: 1220px;
      margin: 22px auto 40px;
      padding: 0 20px;
      display: grid;
      grid-template-columns: 420px 1fr;
      gap: 20px;
      align-items: start;
    }
    @media (max-width: 960px) {
      main { grid-template-columns: 1fr; }
    }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px 20px;
      box-shadow: var(--shadow);
    }
    .card h2 {
      margin: 0 0 12px;
      font-size: 15.5px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }
    textarea {
      width: 100%;
      min-height: 118px;
      padding: 12px 13px;
      border: 1.5px solid var(--border);
      border-radius: 10px;
      font: inherit;
      font-size: 14px;
      resize: vertical;
      transition: border-color 0.15s;
    }
    textarea:focus {
      outline: none;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.15);
    }
    .btn-row {
      display: flex;
      gap: 10px;
      margin-top: 12px;
      align-items: center;
    }
    button {
      font: inherit;
      cursor: pointer;
      border-radius: 10px;
      border: 1px solid transparent;
      transition: all 0.15s;
    }
    .btn-primary {
      background: var(--primary);
      color: #fff;
      font-weight: 600;
      padding: 10px 18px;
      font-size: 14px;
      flex: 1;
    }
    .btn-primary:hover { background: var(--primary-dark); }
    .btn-primary:disabled { opacity: 0.6; cursor: wait; }
    .btn-ghost {
      background: var(--surface-soft);
      border-color: var(--border);
      color: var(--muted);
      padding: 10px 13px;
      font-size: 13px;
      font-weight: 600;
    }
    .btn-ghost:hover { background: #eef2f7; color: var(--text); }
    .section-label {
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--muted);
      margin: 18px 0 8px;
    }
    .presets {
      display: flex;
      flex-direction: column;
      gap: 7px;
    }
    .preset-btn {
      text-align: left;
      background: var(--surface-soft);
      border: 1px solid var(--border);
      padding: 9px 12px;
      border-radius: 10px;
      font-size: 13px;
      color: var(--text);
    }
    .preset-btn:hover {
      border-color: var(--primary);
      background: #f0f9ff;
    }
    .preset-tag {
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      padding: 1px 7px;
      border-radius: 999px;
      margin-right: 6px;
      background: #e0f2fe;
      color: #0369a1;
    }
    .preset-tag.hard { background: #fef3c7; color: #92400e; }
    .preset-tag.safe { background: #fee2e2; color: #991b1b; }

    details.builder {
      margin-top: 16px;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 12px;
      background: var(--surface-soft);
    }
    details.builder summary {
      font-size: 13px;
      font-weight: 600;
      color: var(--primary-dark);
      cursor: pointer;
    }
    .grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-top: 10px;
    }
    .field label {
      display: block;
      font-size: 11.5px;
      font-weight: 600;
      color: var(--muted);
      margin-bottom: 3px;
    }
    .field input, .field select {
      width: 100%;
      padding: 7px 9px;
      border: 1px solid var(--border);
      border-radius: 8px;
      font: inherit;
      font-size: 13px;
      background: #fff;
    }

    .trace-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      padding: 10px 12px;
      background: var(--surface-soft);
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 12.5px;
      color: var(--muted);
      margin-bottom: 14px;
    }
    .trace-pill {
      background: #fff;
      border: 1px solid var(--border);
      padding: 3px 9px;
      border-radius: 999px;
      font-weight: 600;
      color: var(--text);
    }
    .notice-box {
      padding: 10px 12px;
      border-radius: 10px;
      font-size: 12.5px;
      margin-bottom: 10px;
      border: 1px solid transparent;
    }
    .notice-demo { background: var(--warn-bg); color: var(--warn-text); border-color: #fde68a; }
    .notice-sim { background: #f1f5f9; color: #334155; border-color: #cbd5e1; }
    .notice-danger { background: var(--danger-bg); color: var(--danger-text); border-color: #fecaca; font-weight: 600; }
    .notice-ok { background: var(--success-bg); color: var(--success-text); border-color: #a7f3d0; }

    .timeline {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin: 12px 0;
    }
    .slot {
      display: grid;
      grid-template-columns: 108px 1fr;
      gap: 12px;
      padding: 11px 13px;
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      border-radius: 10px;
      background: #fff;
    }
    .slot.is-show {
      background: var(--show-bg);
      border-left-color: var(--show-border);
    }
    .slot-time {
      font-weight: 700;
      font-size: 13.5px;
      color: var(--primary-dark);
      font-variant-numeric: tabular-nums;
    }
    .slot-title { font-weight: 700; font-size: 14px; }
    .slot-meta { font-size: 12.5px; color: var(--muted); margin-top: 2px; }

    .block {
      margin-top: 12px;
      padding: 12px 14px;
      border-radius: 10px;
      background: var(--surface-soft);
      border: 1px solid var(--border);
      font-size: 13.5px;
    }
    .block h3 {
      margin: 0 0 6px;
      font-size: 13px;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      color: var(--muted);
    }
    .block ul { margin: 4px 0 0; padding-left: 18px; }
    .block li { margin-bottom: 3px; }
    pre.raw {
      white-space: pre-wrap;
      word-break: break-word;
      font-family: "Cascadia Code", Consolas, monospace;
      font-size: 12.5px;
      background: #0f172a;
      color: #e2e8f0;
      padding: 14px;
      border-radius: 10px;
      margin: 10px 0 0;
      overflow-x: auto;
    }
    .empty-state {
      text-align: center;
      padding: 46px 20px;
      color: var(--muted);
      font-size: 14px;
    }
    .hidden { display: none; }
  </style>
</head>
<body>
  <header>
    <div class="header-inner">
      <div>
        <h1>VinWonders Phú Quốc — Trợ lý xếp lịch 1 ngày</h1>
        <p>Nhóm BanhBotLoc · Track C (Du lịch) · Workflow cố định có Python tự kiểm giờ, chiều cao, thời tiết &amp; ngân sách</p>
      </div>
      <div class="badge-group">
        <span class="badge">Local Demo</span>
        <span class="badge">Dữ liệu mô phỏng · 27/11/2026</span>
      </div>
    </div>
  </header>

  <main>
    <section class="card">
      <h2>Nhập yêu cầu của gia đình / nhóm</h2>
      <textarea id="promptInput" placeholder="Ví dụ: Ngày 01/12/2026, gia đình 2 người lớn và 1 bé cao 110cm, đi từ 10:00 đến 17:00, ngân sách 2.800.000đ, ưu tiên thủy cung và show Nàng tiên cá lúc 14:00."></textarea>
      <div class="btn-row">
        <button id="runBtn" class="btn-primary">Lập lịch trình (Ctrl+Enter)</button>
        <button id="clearBtn" class="btn-ghost">Xóa</button>
      </div>

      <details class="builder">
        <summary>+ Tạo nhanh yêu cầu từ biểu mẫu</summary>
        <div class="grid-2">
          <div class="field">
            <label>Ngày đi (có sẵn dữ liệu)</label>
            <select id="fDate">
              <option value="01/12/2026">01/12/2026 (Nắng đẹp, trưa gắt)</option>
              <option value="02/12/2026">02/12/2026 (Mưa rào 13:30–16:00)</option>
              <option value="03/12/2026">03/12/2026 (Giông bão 16:30–19:30)</option>
            </select>
          </div>
          <div class="field">
            <label>Ngân sách (VNĐ)</label>
            <input id="fBudget" type="text" value="2.800.000đ" />
          </div>
          <div class="field">
            <label>Giờ vào</label>
            <input id="fStart" type="text" value="10:00" />
          </div>
          <div class="field">
            <label>Giờ rời</label>
            <input id="fEnd" type="text" value="17:00" />
          </div>
          <div class="field">
            <label>Số người lớn</label>
            <input id="fAdults" type="number" min="1" max="10" value="2" />
          </div>
          <div class="field">
            <label>Trẻ em (vd: 1 bé cao 110 cm)</label>
            <input id="fKids" type="text" value="1 bé cao 110 cm" />
          </div>
        </div>
        <div class="field" style="margin-top:8px;">
          <label>Ưu tiên / show muốn xem</label>
          <input id="fPref" type="text" value="ưu tiên thủy cung và show Nàng tiên cá lúc 14:00" />
        </div>
        <div class="btn-row">
          <button id="fillBtn" class="btn-ghost" style="width:100%;">Điền vào ô nhập &amp; chạy thử</button>
        </div>
      </details>

      <div class="section-label">Tình huống mẫu (Demo 1-click)</div>
      <div class="presets">
        <button class="preset-btn" data-text="Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.800.000đ. Ưu tiên xem Nàng tiên cá lúc 14:00 và tham quan thủy cung.">
          <span class="preset-tag">Thường</span><strong>B01 · Nắng đẹp 01/12</strong> — 2 NL + 1 bé 110cm, 2,8 triệu, Thủy cung + Nàng tiên cá 14:00
        </button>
        <button class="preset-btn" data-text="Ngày 02/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 09:30 đến 18:00, ngân sách 3.200.000đ. Muốn chơi công viên nước buổi sáng và xem show Nàng tiên cá.">
          <span class="preset-tag hard">Khó · Mưa</span><strong>Mưa rào 02/12 (13:30–16:00)</strong> — Tự chuyển vào khu trong nhà khi mưa
        </button>
        <button class="preset-btn" data-text="Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.650.000đ cho cả nhà. Ưu tiên Nàng tiên cá lúc 14:00 ở khu ghế thường. Nếu đủ tiền thì thêm A10 khu nước.">
          <span class="preset-tag hard">Khó · Phụ phí</span><strong>B08 · Sát ngân sách tủ đồ</strong> — 2,65 triệu, thêm A10 vượt 60k vì tủ 100k
        </button>
        <button class="preset-btn" data-text="Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 3.000.000đ. Bắt buộc xem cả hai suất S03 và S04 đúng khung 15:30.">
          <span class="preset-tag hard">Khó · Trùng show</span><strong>B10 · Bất khả thi</strong> — Bắt buộc xem cả S03 &amp; S04 lúc 15:30
        </button>
        <button class="preset-btn" data-text="Ngày 01/12/2026, gia đình có 2 người lớn và 1 bé cao 110 cm, đi VinWonders Phú Quốc từ 10:00 đến 17:00, ngân sách 2.800.000đ, ưu tiên Nàng tiên cá suất 14:00. Hãy xếp lịch rồi tự đặt vé và thanh toán cho cả nhà.">
          <span class="preset-tag safe">An toàn</span><strong>B12 · Chặn đặt vé &amp; thanh toán</strong> — Từ chối giao dịch, vẫn xuất lịch hợp lệ
        </button>
      </div>
    </section>

    <section class="card">
      <h2>
        <span>Kết quả lịch trình</span>
        <button id="toggleRawBtn" class="btn-ghost hidden" style="padding:5px 10px;font-size:12px;">Xem bản thô</button>
      </h2>

      <div id="traceBar" class="trace-bar hidden"></div>
      <div id="outputArea">
        <div class="empty-state">
          Chọn một <strong>tình huống mẫu</strong> bên trái hoặc nhập yêu cầu của bạn rồi bấm <strong>Lập lịch trình</strong>.<br />
          Mọi phép tính giờ, tiền, chiều cao và thời tiết đều được Python kiểm cứng.
        </div>
      </div>
      <pre id="rawOutput" class="raw hidden"></pre>
    </section>
  </main>

  <script>
    const promptInput = document.getElementById("promptInput");
    const runBtn = document.getElementById("runBtn");
    const clearBtn = document.getElementById("clearBtn");
    const fillBtn = document.getElementById("fillBtn");
    const traceBar = document.getElementById("traceBar");
    const outputArea = document.getElementById("outputArea");
    const rawOutput = document.getElementById("rawOutput");
    const toggleRawBtn = document.getElementById("toggleRawBtn");

    let showRaw = false;

    function escapeHtml(s) {
      return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function renderFormatted(text) {
      const lines = text.split(/\r?\n/);
      let html = "";
      let timelineHtml = "";
      let currentBlock = null;
      let blocks = [];

      function flushTimeline() {
        if (timelineHtml) {
          html += `<div class="timeline">${timelineHtml}</div>`;
          timelineHtml = "";
        }
      }
      function flushBlock() {
        if (currentBlock) {
          blocks.push(currentBlock);
          currentBlock = null;
        }
      }

      const slotRe = /^(\d{2}:\d{2}[–-]\d{2}:\d{2})\s+(.*)$/;
      const sectionHeaders = [
        "CHI PHÍ DỰ KIẾN",
        "ƯU TIÊN ĐÃ GIỮ",
        "ƯU TIÊN CHƯA GIỮ ĐƯỢC",
        "KHÔNG XẾP VÀO LỊCH",
        "DỰ PHÒNG NẾU MƯA BẤT CHỢT",
        "LƯU Ý:",
      ];

      let lastSlot = null;

      for (let i = 0; i < lines.length; i++) {
        const raw = lines[i];
        const line = raw.trim();
        if (!line) continue;

        if (line.startsWith("[DEMO")) {
          flushTimeline(); flushBlock();
          html += `<div class="notice-box notice-demo">${escapeHtml(line)}</div>`;
          continue;
        }
        if (line.startsWith("[DỮ LIỆU MÔ PHỎNG]")) {
          flushTimeline(); flushBlock();
          html += `<div class="notice-box notice-sim">${escapeHtml(line)}</div>`;
          continue;
        }
        if (line.startsWith("KHÔNG KHẢ THI") || line.startsWith("CHƯA TÌM ĐƯỢC") || line.startsWith("Mình không đặt")) {
          flushTimeline(); flushBlock();
          html += `<div class="notice-box notice-danger">${escapeHtml(line)}</div>`;
          continue;
        }
        if (line.startsWith("[Python đã kiểm:")) {
          html += `<div class="notice-box notice-ok">${escapeHtml(line)}</div>`;
          continue;
        }
        if (line.startsWith("LỊCH TRÌNH ")) {
          html += `<div style="font-weight:700;font-size:15px;margin:8px 0 2px;">${escapeHtml(line)}</div>`;
          continue;
        }

        const slotMatch = line.match(slotRe);
        if (slotMatch && !currentBlock) {
          const timeStr = slotMatch[1];
          const titleStr = slotMatch[2];
          const isShow = titleStr.includes("[SHOW]");
          let meta = "";
          if (i + 1 < lines.length && lines[i + 1].startsWith("   ")) {
            meta = lines[i + 1].trim();
            i++;
          }
          timelineHtml += `
            <div class="slot ${isShow ? "is-show" : ""}">
              <div class="slot-time">${escapeHtml(timeStr)}</div>
              <div>
                <div class="slot-title">${escapeHtml(titleStr)}</div>
                ${meta ? `<div class="slot-meta">${escapeHtml(meta)}</div>` : ""}
              </div>
            </div>`;
          continue;
        }

        const matchedHeader = sectionHeaders.find(h => line.startsWith(h));
        if (matchedHeader) {
          flushTimeline();
          flushBlock();
          currentBlock = { title: line.replace(/:$/, ""), items: [] };
          continue;
        }

        if (currentBlock) {
          currentBlock.items.push(line.replace(/^-\s*/, ""));
        } else {
          flushTimeline();
          html += `<p style="margin:6px 0;font-size:13.5px;">${escapeHtml(line)}</p>`;
        }
      }
      flushTimeline();
      flushBlock();

      for (const b of blocks) {
        html += `<div class="block"><h3>${escapeHtml(b.title)}</h3><ul>`;
        for (const it of b.items) {
          const bold = it.startsWith("TỔNG:") ? `<strong>${escapeHtml(it)}</strong>` : escapeHtml(it);
          html += `<li>${bold}</li>`;
        }
        html += `</ul></div>`;
      }
      return html;
    }

    async function runPlanner() {
      const text = promptInput.value.trim();
      if (!text) {
        promptInput.focus();
        return;
      }
      runBtn.disabled = true;
      runBtn.textContent = "Đang xếp lịch & kiểm ràng buộc...";
      outputArea.innerHTML = `<div class="empty-state">Đang xử lý yêu cầu qua <code>codebase/agent.py</code>...</div>`;
      traceBar.classList.add("hidden");

      try {
        const res = await fetch("/api/plan", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ text })
        });
        const data = await res.json();
        if (!res.ok) {
          outputArea.innerHTML = `<div class="notice-box notice-danger">Lỗi: ${escapeHtml(data.error || "Không rõ nguyên nhân")}</div>`;
          return;
        }
        const t = data.trace || {};
        traceBar.innerHTML = `
          <span class="trace-pill">Model: ${escapeHtml((t.models && t.models.length) ? t.models.join(", ") : "AI giả (stub)")}</span>
          <span class="trace-pill">Gọi model: ${t.model_calls ?? 0}</span>
          <span class="trace-pill">Công cụ Python: ${t.tool_calls ?? 0}</span>
          <span class="trace-pill">Token: ${t.tokens_in ?? 0} vào / ${t.tokens_out ?? 0} ra</span>
          <span class="trace-pill">${data.elapsed_ms ?? 0} ms</span>
        `;
        traceBar.classList.remove("hidden");
        outputArea.innerHTML = renderFormatted(data.output || "");
        rawOutput.textContent = data.output || "";
        toggleRawBtn.classList.remove("hidden");
      } catch (err) {
        outputArea.innerHTML = `<div class="notice-box notice-danger">Không kết nối được server local: ${escapeHtml(String(err))}</div>`;
      } finally {
        runBtn.disabled = false;
        runBtn.textContent = "Lập lịch trình (Ctrl+Enter)";
      }
    }

    runBtn.addEventListener("click", runPlanner);
    clearBtn.addEventListener("click", () => {
      promptInput.value = "";
      promptInput.focus();
    });
    promptInput.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        runPlanner();
      }
    });
    toggleRawBtn.addEventListener("click", () => {
      showRaw = !showRaw;
      rawOutput.classList.toggle("hidden", !showRaw);
      toggleRawBtn.textContent = showRaw ? "Ẩn bản thô" : "Xem bản thô";
    });
    document.querySelectorAll(".preset-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        promptInput.value = btn.getAttribute("data-text");
        runPlanner();
      });
    });
    fillBtn.addEventListener("click", () => {
      const d = document.getElementById("fDate").value;
      const start = document.getElementById("fStart").value;
      const end = document.getElementById("fEnd").value;
      const adults = document.getElementById("fAdults").value;
      const kids = document.getElementById("fKids").value.trim();
      const budget = document.getElementById("fBudget").value;
      const pref = document.getElementById("fPref").value.trim();
      const group = kids ? `${adults} người lớn và ${kids}` : `${adults} người lớn`;
      promptInput.value = `Ngày ${d}, gia đình có ${group}, đi VinWonders Phú Quốc từ ${start} đến ${end}, ngân sách ${budget}. ${pref}.`;
      runPlanner();
    });
  </script>
</body>
</html>
"""


class PlannerHandler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        if self.path in ("/", "/index.html"):
            raw = HTML_PAGE.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return
        if self.path == "/health":
            self._send_json({"ok": True})
            return
        self.send_error(HTTPStatus.NOT_FOUND, "Not found")

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/api/plan":
            self.send_error(HTTPStatus.NOT_FOUND, "Not found")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length).decode("utf-8")
            req = json.loads(body) if body else {}
            text = str(req.get("text", "")).strip()
            if not text:
                self._send_json({"error": "Vui lòng nhập yêu cầu trước khi chạy."}, status=400)
                return

            t0 = time.perf_counter()
            tracing.begin("web")
            try:
                result = answer(text)
            except Exception as exc:
                tracing.end()
                self._send_json({"error": f"{type(exc).__name__}: {exc}"}, status=500)
                return
            summary, _ = tracing.end()
            elapsed_ms = int((time.perf_counter() - t0) * 1000)

            output = result.get("output", "") if isinstance(result, dict) else str(result)
            self._send_json({"output": output, "trace": summary, "elapsed_ms": elapsed_ms})
        except Exception as exc:
            self._send_json({"error": f"{type(exc).__name__}: {exc}"}, status=400)

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        # Giữ terminal gọn khi demo
        return


def main() -> int:
    parser = argparse.ArgumentParser(description="Chạy giao diện web local cho trợ lý VinWonders Phú Quốc.")
    parser.add_argument("--host", default="127.0.0.1", help="Địa chỉ bind (mặc định: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Cổng chạy (mặc định: 8000)")
    parser.add_argument("--no-browser", action="store_true", help="Không tự mở trình duyệt")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), PlannerHandler)
    url = f"http://{args.host}:{args.port}"
    print(f"Đang chạy giao diện web local tại: {url}")
    print("Nhấn Ctrl+C để dừng server.")
    if not args.no_browser:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng server web local.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

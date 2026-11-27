/* Reusable Travel & Technical UI Components — BanhBotLoc */
(function (global) {
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[c]));

  const fmtNum = n => Number(n || 0).toLocaleString('vi-VN');
  const fmtVnd = n => Number(n || 0).toLocaleString('vi-VN') + ' đ';

  const WEATHER_INFO = {
    sunny_mild: { icon: 'sun', label: 'Nắng dịu' },
    hot_sun: { icon: 'sun', label: 'Nắng gắt' },
    rain: { icon: 'cloudRain', label: 'Mưa rào' },
    storm: { icon: 'cloudLightning', label: 'Giông gió' },
    cloudy: { icon: 'cloud', label: 'Nhiều mây' },
  };

  const CATEGORY_META = {
    play: { icon: 'compass', label: 'Vui chơi' },
    show: { icon: 'ticket', label: 'Biểu diễn' },
    food: { icon: 'utensils', label: 'Ẩm thực' },
  };

  function toMin(hhmm) {
    const [h, m] = String(hhmm || '09:00').split(':').map(Number);
    return h * 60 + m;
  }

  function formatDuration(min) {
    const m = Math.max(0, Number(min || 0));
    const h = Math.floor(m / 60);
    const r = m % 60;
    if (!h) return `${r} phút`;
    return r ? `${h} giờ ${r} phút` : `${h} giờ`;
  }

  function safeImg(src, alt, cls) {
    return `<img class="${cls}" src="${esc(src)}" alt="${esc(alt)}" loading="lazy" onerror="this.onerror=null;this.src=Media.FALLBACK_SVG;" />`;
  }

  function renderStateBox({ iconName, title, description, tone }) {
    const color = tone === 'error' ? 'var(--color-error)' : 'var(--color-primary)';
    const bg = tone === 'error' ? 'var(--color-error-bg)' : 'var(--color-primary-soft)';
    return `
      <div class="state-box">
        <div class="state-icon" style="color:${color};background:${bg}">
          ${Icons.icon(iconName || 'compass', 22)}
        </div>
        <div class="state-title">${esc(title)}</div>
        <div class="state-desc">${esc(description)}</div>
      </div>`;
  }

  function renderLoadingSkeleton() {
    return `
      <div class="skeleton-stack" aria-busy="true" aria-label="Đang tạo lịch trình">
        <div class="skeleton-line" style="width:45%"></div>
        <div class="skeleton-line" style="width:100%;height:64px"></div>
        <div class="skeleton-line" style="width:100%;height:84px"></div>
        <div class="skeleton-line" style="width:94%;height:84px"></div>
      </div>`;
  }

  function classifyPeriod(hhmm) {
    const m = toMin(hhmm);
    if (m < 11 * 60 + 30) return 'morning';
    if (m < 14 * 60) return 'noon';
    if (m < 17 * 60 + 30) return 'afternoon';
    return 'evening';
  }

  const PERIODS = [
    { key: 'morning', label: 'Buổi sáng', icon: 'sunrise' },
    { key: 'noon', label: 'Buổi trưa', icon: 'sun' },
    { key: 'afternoon', label: 'Buổi chiều', icon: 'sunset' },
    { key: 'evening', label: 'Buổi tối', icon: 'moon' },
  ];

  function renderTravelItinerary(trip, workflow) {
    if (!trip) {
      return renderStateBox({
        iconName: 'info',
        title: (workflow && workflow.label) || 'Cần bổ sung thông tin chuyến đi',
        description: 'Xem tin nhắn của hướng dẫn viên BanhBotLoc ở cột bên cạnh để bổ sung thông tin còn thiếu hoặc điều chỉnh ràng buộc.',
      });
    }

    const totalCost = (trip.chi_phi && trip.chi_phi.tong) || 0;
    const budget = trip.ngan_sach;
    const warnings = trip.canh_bao || [];
    const [yy, mm, dd] = (trip.ngay || '').split('-');
    const dateVn = dd ? `${dd}/${mm}/${yy}` : (trip.ngay || '');

    // 1. Travel Day-Pass Graphic Banner
    const dayPassHtml = `
      <div class="day-pass-banner">
        <div class="day-pass-top">
          <div>
            <div class="day-pass-kicker">THẺ HÀNH TRÌNH 1 NGÀY · VINWONDERS PHÚ QUỐC</div>
            <div class="day-pass-date">Ngày ${esc(dateVn)} · ${esc(trip.gio_bat_dau)} – ${esc(trip.gio_ket_thuc)}</div>
            <div class="day-pass-party">${esc(trip.doan || '')}</div>
          </div>
          <div class="day-pass-price">
            <span>TỔNG DỰ TOÁN</span>
            <strong>${fmtVnd(totalCost)}</strong>
          </div>
        </div>
        <div class="day-pass-stats">
          <div class="dp-stat"><span>Trải nghiệm</span><strong>${trip.lich.length} chặng</strong></div>
          <div class="dp-stat"><span>Thời lượng</span><strong>${formatDuration(trip.total_duration_min)}</strong></div>
          <div class="dp-stat"><span>Về tới cổng</span><strong>${esc(trip.ve_toi_cong || '—')}</strong></div>
          <div class="dp-stat"><span>Di chuyển</span><strong>${trip.xe_dien ? 'Xe điện nội khu' : 'Đi bộ'}</strong></div>
        </div>
      </div>`;

    // 2. Visual 09:00 -> 19:30 Day Timeline Bar Graphic
    const dayStart = 9 * 60, daySpan = 19.5 * 60 - dayStart;
    const catColor = { play: '#0C6B97', show: '#D97706', food: '#C25934' };
    const timelineBlocks = (trip.lich || []).map((item, idx) => {
      const st = toMin(item.bat_dau), en = toMin(item.ket_thuc);
      const left = Math.max(0, Math.min(98, ((st - dayStart) / daySpan) * 100));
      const width = Math.max(2.5, Math.min(100 - left, ((en - st) / daySpan) * 100));
      const bg = catColor[item.category] || '#0C6B97';
      return `<div class="day-bar-seg" style="left:${left.toFixed(1)}%;width:${width.toFixed(1)}%;background:${bg}" title="${esc(item.bat_dau)}–${esc(item.ket_thuc)}: ${esc(item.ten)}">${idx + 1}</div>`;
    }).join('');

    const visualTimelineHtml = `
      <div class="day-bar-wrap">
        <div class="day-bar-head">
          <span>Bản đồ thời gian trong ngày</span>
          <div class="day-bar-legend">
            <span><i style="background:#0C6B97"></i>Vui chơi</span>
            <span><i style="background:#D97706"></i>Biểu diễn</span>
            <span><i style="background:#C25934"></i>Ẩm thực</span>
          </div>
        </div>
        <div class="day-bar-track">${timelineBlocks}</div>
        <div class="day-bar-ticks"><span>09:00</span><span>11:30</span><span>14:00</span><span>16:30</span><span>19:30</span></div>
      </div>`;

    const warningsHtml = warnings.length ? `
      <div class="notice notice-warning">
        ${Icons.icon('alertTriangle', 18)}
        <div>
          <strong style="font-weight:600;display:block;margin-bottom:2px">Lưu ý thời tiết &amp; ràng buộc</strong>
          ${warnings.map(w => `<div>${esc(w)}</div>`).join('')}
        </div>
      </div>` : '';

    let weatherHtml = '';
    if (trip.thoi_tiet && trip.thoi_tiet.slots) {
      weatherHtml = `
        <div class="weather-strip">
          ${trip.thoi_tiet.slots.map(s => {
            const w = WEATHER_INFO[s.condition] || { icon: 'cloud', label: s.condition };
            const restricted = !s.outdoor_allowed;
            return `
              <div class="weather-pill ${restricted ? 'restricted' : ''}">
                ${Icons.icon(w.icon, 16)}
                <div>
                  <div style="font-weight:600;color:var(--color-text)">${esc(s.start)}–${esc(s.end)} · ${esc(w.label)}</div>
                  <div style="color:var(--color-text-secondary)">${restricted ? 'Tạm ngưng trò ngoài trời' : 'Hoạt động ngoài trời thuận lợi'}</div>
                </div>
              </div>`;
          }).join('')}
        </div>`;
    }

    // 3. Connected Numbered Route grouped by Period
    const grouped = { morning: [], noon: [], afternoon: [], evening: [] };
    (trip.lich || []).forEach((item, idx) => {
      grouped[classifyPeriod(item.bat_dau)].push(Object.assign({}, item, { _stepNum: idx + 1 }));
    });

    const periodsHtml = PERIODS.filter(p => grouped[p.key].length > 0).map(p => `
      <div class="period-group">
        <div class="period-header period-${p.key}">
          ${Icons.icon(p.icon, 16)}
          <span>${p.label}</span>
          <span class="period-count">${grouped[p.key].length} chặng</span>
        </div>
        <div class="route-list">
          ${grouped[p.key].map(item => {
            const cat = CATEGORY_META[item.category] || CATEGORY_META.play;
            const imgUrl = Media.getImageForItem(item.id, item.khu);
            const transit = trip.xe_dien ? `Xe điện ${item.di_chuyen} phút` : `Đi bộ ${item.di_chuyen} phút`;
            const fee = Number(item.estimated_cost_vnd || 0);
            const stepLabel = String(item._stepNum).padStart(2, '0');
            return `
              <article class="route-stop cat-${item.category || 'play'}">
                <div class="route-rail">
                  <span class="route-badge">${stepLabel}</span>
                  <span class="route-line"></span>
                </div>
                <div class="route-card">
                  <div class="route-card-main">
                    ${safeImg(imgUrl, item.ten, 'itin-thumb')}
                    <div style="flex:1;min-width:0">
                      <div class="itin-head">
                        <div>
                          <div class="route-time-pill">${esc(item.bat_dau)} – ${esc(item.ket_thuc)} · ${item.duration_min || 0} phút</div>
                          <div class="itin-title">${esc(item.ten)}</div>
                        </div>
                        <span class="tag tag-ocean">${Icons.icon(cat.icon, 13)} ${cat.label}</span>
                      </div>
                      <div class="itin-meta">
                        <span>${Icons.icon('mapPin', 14)} ${esc(item.khu)}</span>
                        <span>${Icons.icon('footprints', 14)} ${transit}</span>
                        <span>${item.trong_nha ? 'Trong nhà' : 'Ngoài trời'}</span>
                        ${fee > 0 ? `<span style="color:var(--color-ocean);font-weight:500">${Icons.icon('wallet', 14)} ${fmtVnd(fee)}</span>` : ''}
                      </div>
                      ${item.notes ? `<p class="itin-note">${esc(item.notes)}</p>` : ''}
                    </div>
                  </div>
                </div>
              </article>`;
          }).join('')}
        </div>
      </div>`).join('');

    const returnHtml = `
      <div class="notice" style="margin-top:8px;margin-bottom:0">
        ${Icons.icon('flag', 18)}
        <div><strong style="font-weight:600">Kết thúc hành trình:</strong> Về tới cổng Đại lộ Châu Âu khoảng <strong>${esc(trip.ve_toi_cong)}</strong> · Đoàn: ${esc(trip.doan || '')}.</div>
      </div>`;

    // 4. Stacked Visual Cost Breakdown
    const rows = (trip.chi_phi && trip.chi_phi.dong) || [];
    const segColors = ['#14364C', '#0C6B97', '#C25934', '#D97706', '#2D7D5E'];
    const costVisualBar = totalCost > 0 ? `
      <div class="cost-stacked-bar">
        ${rows.filter(d => d.thanh_tien > 0).map((d, i) => {
          const pct = Math.max(3, (d.thanh_tien / totalCost) * 100);
          return `<div style="width:${pct.toFixed(1)}%;background:${segColors[i % segColors.length]}" title="${esc(d.muc)}: ${fmtVnd(d.thanh_tien)}"></div>`;
        }).join('')}
      </div>` : '';

    let budgetBar = '';
    if (budget) {
      const pct = Math.min(100, Math.round((totalCost / budget) * 100));
      const diff = budget - totalCost;
      const tone = diff < 0 ? 'error' : pct > 90 ? 'warning' : 'success';
      budgetBar = `
        <div style="margin-bottom:14px">
          <div class="progress-head">
            <span>Ngân sách dự kiến: ${fmtVnd(budget)}</span>
            <span style="font-weight:600;color:${diff >= 0 ? 'var(--color-success)' : 'var(--color-error)'}">
              ${diff >= 0 ? 'Còn dư ' + fmtVnd(diff) : 'Vượt ' + fmtVnd(-diff)}
            </span>
          </div>
          <div class="progress-track"><div class="progress-fill ${tone}" style="width:${pct}%"></div></div>
        </div>`;
    }

    const costHtml = `
      <div class="cost-breakdown">
        <div class="section-head" style="margin-bottom:12px">
          <div>
            <h3 class="section-title" style="font-size:17px">Dự toán chi phí chuyến đi</h3>
            <div class="section-sub">Vé cổng tính theo chiều cao thực tế cùng phụ phí ăn uống &amp; tiện ích</div>
          </div>
        </div>
        ${budgetBar}
        ${costVisualBar}
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Hạng mục</th><th class="num-col">SL</th><th class="num-col">Đơn giá</th><th class="num-col">Thành tiền</th></tr>
            </thead>
            <tbody>
              ${rows.map((d, i) => `
                <tr>
                  <td><span class="cost-dot" style="background:${segColors[i % segColors.length]}"></span>${esc(d.muc)}</td>
                  <td class="num-col">${fmtNum(d.so_luong)}</td>
                  <td class="num-col">${fmtVnd(d.don_gia)}</td>
                  <td class="num-col">${fmtVnd(d.thanh_tien)}</td>
                </tr>`).join('')}
              <tr>
                <td colspan="3" style="font-weight:600">Tổng chi phí dự kiến</td>
                <td class="num-col" style="font-weight:600">${fmtVnd(totalCost)}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>`;

    return dayPassHtml + visualTimelineHtml + warningsHtml + weatherHtml + periodsHtml + returnHtml + costHtml;
  }

  function renderAttractionCard(a, filterHeightCm) {
    const imgUrl = Media.getImageForItem(a.id, a.zone);
    const isMaint = a.status !== 'open';
    const tooShort = filterHeightCm && (a.min_height_cm || 0) > filterHeightCm;
    const fee = Number(a.extra_fee_vnd || 0);
    return `
      <article class="dest-card">
        <div class="dest-card-img-wrap">
          ${safeImg(imgUrl, a.name, 'dest-card-img')}
          <span class="dest-card-zone">${esc(a.zone)}</span>
        </div>
        <div class="dest-card-body">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
            <h3 class="dest-card-title">${esc(a.name)}</h3>
            ${isMaint
              ? `<span class="tag tag-error">Bảo trì</span>`
              : tooShort
                ? `<span class="tag tag-warning">Cần ≥ ${a.min_height_cm}cm</span>`
                : `<span class="tag tag-success">Mở cửa</span>`}
          </div>
          <div class="dest-card-meta">
            <span>${Icons.icon('clock', 14)} ${a.wait_min_normal + a.duration_min} phút (${esc(a.open_time)}–${esc(a.close_time)})</span>
            <span>${Icons.icon('ruler', 14)} ${a.min_height_cm ? `Từ ${a.min_height_cm}cm` : 'Mọi chiều cao'}</span>
            <span>${a.indoor ? 'Trong nhà' : 'Ngoài trời'}</span>
            ${fee > 0 ? `<span>${Icons.icon('wallet', 14)} ${fmtVnd(fee)}</span>` : ''}
          </div>
          <p class="dest-card-note">${esc(a.notes || '')}</p>
        </div>
      </article>`;
  }

  function renderWorkflowSteps(stage) {
    const steps = [
      { n: 1, code: 'B1', name: 'Kiểm phạm vi', desc: 'Chặn ngoài phạm vi' },
      { n: 2, code: 'B2', name: 'Đọc yêu cầu', desc: 'Hỏi mục còn thiếu' },
      { n: 3, code: 'B3', name: 'Tra dữ liệu', desc: '5 công cụ @tool' },
      { n: 4, code: 'B4', name: 'AI đề xuất', desc: 'Chọn mã & thứ tự' },
      { n: 5, code: 'B5', name: 'Python kiểm', desc: 'Giờ, cao, mưa, tiền' },
      { n: 6, code: 'B6', name: 'Trình bày', desc: 'Xuất lịch hợp lệ' },
    ];
    return `
      <div class="workflow-steps">
        ${steps.map(s => {
          let cls = '';
          if (stage) {
            if (s.n < stage || (s.n === stage && stage === 6)) cls = 'done';
            else if (s.n === stage) cls = 'stopped';
          }
          return `
            <div class="wf-step ${cls}">
              <div class="wf-step-code">${s.code}</div>
              <div class="wf-step-name">${s.name}</div>
              <div class="wf-step-desc">${s.desc}</div>
            </div>`;
        }).join('')}
      </div>`;
  }

  function renderTraceWaterfall(events, totalSec) {
    if (!events || !events.length) {
      return renderStateBox({
        iconName: 'activity',
        title: 'Chưa có sự kiện trace',
        description: 'Tạo một lịch trình hoặc chọn tệp trace JSONL để xem chi tiết từng lần gọi công cụ và model.',
      });
    }
    const maxT = Math.max(totalSec || 0.01, ...events.map(e => (e.t || 0) + (e.latency_s || 0)), 0.01);
    return `<div class="trace-list">` + events.map(e => {
      const kind = e.error ? 'error' : (e.kind || 'note');
      const lat = Number(e.latency_s || 0);
      const startPct = Math.min(95, Math.max(0, ((Number(e.t || 0) - lat) / maxT) * 100));
      const widthPct = Math.max(3, (lat / maxT) * 100);
      const meta = e.kind === 'model'
        ? `${e.model || 'model'} · in ${e.tokens_in || 0} / out ${e.tokens_out || 0} · ${lat}s`
        : e.kind === 'tool' ? `${lat}s` : `t=${e.t}s`;
      const detail = e.error ? `Lỗi: ${e.error}` : (e.text || e.output || e.input || '');
      return `
        <div class="trace-row">
          <div class="trace-head">
            <strong>${esc(e.name || e.kind)}</strong>
            <span style="color:var(--color-text-secondary)">${esc(meta)}</span>
          </div>
          <div class="trace-track">
            <div class="trace-bar ${kind}" style="left:${startPct.toFixed(1)}%;width:${Math.min(100 - startPct, widthPct).toFixed(1)}%"></div>
          </div>
          ${detail ? `<div class="trace-detail">${esc(detail)}</div>` : ''}
        </div>`;
    }).join('') + `</div>`;
  }

  function renderProgressRow({ label, valueText, percent, tone }) {
    const p = Math.min(100, Math.max(0, percent || 0));
    return `
      <div style="margin-bottom:12px">
        <div class="progress-head">
          <span>${esc(label)}</span>
          <span style="font-family:var(--font-mono);color:var(--color-text-secondary)">${esc(valueText)}</span>
        </div>
        <div class="progress-track"><div class="progress-fill ${tone || ''}" style="width:${p}%"></div></div>
      </div>`;
  }

  global.UI = {
    esc, fmtNum, fmtVnd, WEATHER_INFO, safeImg, toMin,
    renderStateBox, renderLoadingSkeleton, renderTravelItinerary,
    renderAttractionCard, renderWorkflowSteps, renderTraceWaterfall, renderProgressRow,
  };
})(window);

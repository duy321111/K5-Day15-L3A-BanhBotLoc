/* Tropical Travel Landing Page Controller — BanhBotLoc (VinWonders Phú Quốc) */
(function () {
  const STATE = {
    overview: null,
    history: [],
    selectedTurnId: null,
    loading: false,
    parkCategory: 'all',
  };

  function hydrateIconsAndHeroes() {
    const brandIcon = document.getElementById('brandIcon');
    if (brandIcon) brandIcon.innerHTML = Icons.icon('compass', 20);
    const guideAvatar = document.getElementById('guideAvatar');
    if (guideAvatar) guideAvatar.innerHTML = Icons.guideMascot();
    document.querySelectorAll('[data-icon]').forEach(el => {
      el.innerHTML = Icons.icon(el.dataset.icon, 16);
    });
    const heroImg = document.getElementById('plannerHeroImg');
    if (heroImg) {
      heroImg.src = Media.PHOTOS.hero;
      heroImg.onerror = () => { heroImg.onerror = null; heroImg.src = Media.FALLBACK_SVG; };
    }
    const p1 = document.getElementById('polaroidImg1');
    if (p1) {
      p1.src = Media.PHOTOS.aquarium;
      p1.onerror = () => { p1.onerror = null; p1.src = Media.FALLBACK_SVG; };
    }
    const p2 = document.getElementById('polaroidImg2');
    if (p2) {
      p2.src = Media.PHOTOS.onceShow;
      p2.onerror = () => { p2.onerror = null; p2.src = Media.FALLBACK_SVG; };
    }
  }

  // ==================== NAVIGATION & SMOOTH SCROLL ====================
  const mobileDrawer = document.getElementById('mobileDrawer');
  const drawerBackdrop = document.getElementById('drawerBackdrop');
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const pageLanding = document.getElementById('page-landing');
  const pageTech = document.getElementById('page-tech');

  function closeDrawer() {
    mobileDrawer.classList.remove('open');
    drawerBackdrop.classList.remove('open');
    mobileMenuBtn.setAttribute('aria-expanded', 'false');
  }

  mobileMenuBtn.addEventListener('click', () => {
    const open = !mobileDrawer.classList.contains('open');
    mobileDrawer.classList.toggle('open', open);
    drawerBackdrop.classList.toggle('open', open);
    mobileMenuBtn.setAttribute('aria-expanded', String(open));
  });
  drawerBackdrop.addEventListener('click', closeDrawer);
  document.getElementById('drawerCloseBtn').addEventListener('click', closeDrawer);

  function setActiveNav(navKey) {
    document.querySelectorAll('[data-nav]').forEach(btn => {
      const active = btn.dataset.nav === navKey;
      btn.classList.toggle('active', active);
      if (active) btn.setAttribute('aria-current', 'page');
      else btn.removeAttribute('aria-current');
    });
  }

  function showLandingAndScroll(targetId, navKey) {
    pageLanding.classList.add('active');
    pageTech.classList.remove('active');
    setActiveNav(navKey || 'planner');
    closeDrawer();
    if (targetId === 'top') {
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return;
    }
    const el = document.getElementById(targetId);
    if (el) {
      const y = el.getBoundingClientRect().top + window.scrollY - 82;
      window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
    }
  }

  function showTechHub() {
    pageLanding.classList.remove('active');
    pageTech.classList.add('active');
    setActiveNav('tech');
    closeDrawer();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  document.querySelectorAll('[data-scroll-target]').forEach(btn => {
    btn.addEventListener('click', () => showLandingAndScroll(btn.dataset.scrollTarget, btn.dataset.nav));
  });
  document.querySelectorAll('[data-page="tech"]').forEach(btn => {
    btn.addEventListener('click', showTechHub);
  });

  // Technical sub-tabs
  document.querySelectorAll('.subtab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const target = btn.dataset.subtab;
      document.querySelectorAll('.subtab-btn').forEach(b => b.classList.toggle('active', b === btn));
      document.querySelectorAll('.subtab-panel').forEach(p => p.classList.toggle('active', p.id === 'subtab-' + target));
    });
  });

  // Mobile result switcher
  const resultsLayout = document.getElementById('sec-itinerary');
  const mobTabItinerary = document.getElementById('mobTabItinerary');
  const mobTabChat = document.getElementById('mobTabChat');
  function setMobileTab(tab) {
    resultsLayout.classList.toggle('mobile-tab-itinerary', tab === 'itinerary');
    resultsLayout.classList.toggle('mobile-tab-chat', tab === 'chat');
    mobTabItinerary.className = tab === 'itinerary' ? 'btn btn-primary-sm' : 'btn';
    mobTabChat.className = tab === 'chat' ? 'btn btn-primary-sm' : 'btn';
    mobTabItinerary.setAttribute('aria-selected', String(tab === 'itinerary'));
    mobTabChat.setAttribute('aria-selected', String(tab === 'chat'));
  }
  mobTabItinerary.addEventListener('click', () => setMobileTab('itinerary'));
  mobTabChat.addEventListener('click', () => setMobileTab('chat'));

  // ==================== CLEAR SESSION MODAL ====================
  const clearModal = document.getElementById('clearModal');
  function openClearModal() {
    clearModal.classList.add('open');
    document.getElementById('btnClearCancel').focus();
  }
  function closeClearModal() { clearModal.classList.remove('open'); }
  document.getElementById('btnClearOpen').addEventListener('click', openClearModal);
  document.getElementById('btnClearMob').addEventListener('click', () => { closeDrawer(); openClearModal(); });
  document.getElementById('btnClearCancel').addEventListener('click', closeClearModal);
  clearModal.addEventListener('click', e => { if (e.target === clearModal) closeClearModal(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { closeClearModal(); closeDrawer(); } });
  document.getElementById('btnClearConfirm').addEventListener('click', async () => {
    closeClearModal();
    await fetch('/api/history/clear', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' });
    STATE.history = [];
    STATE.selectedTurnId = null;
    renderChatAndItinerary();
    await loadAll();
  });

  // ==================== PLANNER FORM ====================
  const inputDate = document.getElementById('inputDate');
  const inputBudget = document.getElementById('inputBudget');
  const budgetHint = document.getElementById('budgetHint');
  const inputChildrenCount = document.getElementById('inputChildrenCount');
  const childrenHeightsWrap = document.getElementById('childrenHeightsWrap');
  const childrenHeightsGrid = document.getElementById('childrenHeightsGrid');

  function syncDatePresets() {
    document.querySelectorAll('.preset-btn').forEach(b => b.classList.toggle('active', b.dataset.date === inputDate.value));
  }
  document.querySelectorAll('.preset-btn').forEach(b => {
    b.addEventListener('click', () => { inputDate.value = b.dataset.date; syncDatePresets(); });
  });
  inputDate.addEventListener('change', syncDatePresets);

  inputBudget.addEventListener('input', () => {
    const v = Number(inputBudget.value);
    budgetHint.textContent = v > 0 ? UI.fmtVnd(v) : 'Không giới hạn ngân sách';
  });

  function describeHeightTicket(cm) {
    const h = Number(cm || 0);
    if (h < 100) return 'Miễn phí vé cổng (<100cm)';
    if (h < 140) return 'Vé trẻ em 710.000 đ';
    return 'Vé người lớn 950.000 đ';
  }

  function renderChildHeights() {
    const count = Math.max(0, Math.min(8, Number(inputChildrenCount.value || 0)));
    const existing = [...childrenHeightsGrid.querySelectorAll('input')].map(i => i.value);
    childrenHeightsWrap.hidden = count === 0;
    if (!count) { childrenHeightsGrid.innerHTML = ''; return; }
    const defaults = [115, 130, 105, 125, 110, 120, 100, 135];
    childrenHeightsGrid.innerHTML = Array.from({ length: count }, (_, i) => {
      const val = existing[i] || defaults[i] || 115;
      return `
        <div class="field">
          <label class="field-label" for="childHeight${i}">Bé ${i + 1} (cm)</label>
          <input class="input" type="number" id="childHeight${i}" min="50" max="200" value="${val}" required />
          <span class="child-ticket-meta" id="childTicket${i}">${describeHeightTicket(val)}</span>
        </div>`;
    }).join('');
    childrenHeightsGrid.querySelectorAll('input').forEach((inp, idx) => {
      inp.addEventListener('input', () => {
        const meta = document.getElementById('childTicket' + idx);
        if (meta) meta.textContent = describeHeightTicket(inp.value);
      });
    });
  }
  inputChildrenCount.addEventListener('input', renderChildHeights);

  // Interactive 3D Hero Hotspots
  document.querySelectorAll('#heroHotspots .hotspot').forEach(hs => {
    const dot = hs.querySelector('.hotspot-dot');
    const addBtn = hs.querySelector('.hotspot-add');
    dot.addEventListener('click', e => {
      e.stopPropagation();
      const wasOpen = hs.classList.contains('open');
      document.querySelectorAll('#heroHotspots .hotspot').forEach(x => x.classList.remove('open'));
      if (!wasOpen) hs.classList.add('open');
    });
    addBtn.addEventListener('click', () => {
      const targetPrompt = hs.dataset.hsPref;
      const card = document.querySelector(`#prefGrid .pref-card[data-pref-prompt="${targetPrompt}"]`);
      if (card) card.setAttribute('aria-pressed', 'true');
      hs.classList.remove('open');
      showLandingAndScroll('sec-planner', 'planner');
    });
  });
  document.addEventListener('click', () => {
    document.querySelectorAll('#heroHotspots .hotspot').forEach(x => x.classList.remove('open'));
  });

  // Live Weather Switcher right inside Itinerary
  document.querySelectorAll('#liveWeatherSwitcher .ws-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const targetDate = btn.dataset.wsDate;
      inputDate.value = targetDate;
      syncDatePresets();
      document.querySelectorAll('#liveWeatherSwitcher .ws-btn').forEach(b => b.classList.toggle('active', b === btn));
      const res = composeTripPrompt();
      if (res.prompt) sendPrompt(res.prompt, false);
    });
  });

  function renderPreferenceCards() {
    const grid = document.getElementById('prefGrid');
    grid.innerHTML = Media.PREFERENCES.map(p => `
      <button type="button" class="pref-card" data-pref-prompt="${UI.esc(p.prompt)}" aria-pressed="${p.defaultOn ? 'true' : 'false'}">
        ${UI.safeImg(p.img, p.label, 'pref-thumb')}
        <span class="pref-label">${UI.esc(p.label)}</span>
        <span class="pref-check">${Icons.icon('check', 13)}</span>
      </button>`).join('');
    grid.querySelectorAll('.pref-card').forEach(card => {
      card.addEventListener('click', () => {
        const cur = card.getAttribute('aria-pressed') === 'true';
        card.setAttribute('aria-pressed', String(!cur));
      });
    });
  }

  function renderGuideSuggestions() {
    const suggestions = [
      { label: 'Thử ngày mưa chiều 02/12', text: 'Ngày 02/12/2026, từ 09:00 đến 19:30, 2 người lớn, 2 trẻ em cao 115cm, 130cm, ngân sách 4 triệu, ưu tiên thủy cung và show ONCE.' },
      { label: 'Lịch tiết kiệm 3,5 triệu', text: 'Ngày 01/12/2026, từ 09:00 đến 18:30, 2 người lớn, 1 trẻ em cao 110cm, ngân sách 3,5 triệu, ưu tiên thủy cung và khu trong nhà.' },
      { label: 'Đoàn có ông bà + xe điện', text: 'Ngày 01/12/2026, từ 09:00 đến 19:30, 2 người lớn, 1 người lớn tuổi, 1 trẻ cao 105cm, thuê xe điện nội khu, thích thủy cung và show ONCE.' },
    ];
    const box = document.getElementById('guideSuggestions');
    box.innerHTML = suggestions.map((s, idx) =>
      `<button type="button" class="suggest-btn" data-sg="${idx}">${UI.esc(s.label)}</button>`
    ).join('');
    box.querySelectorAll('.suggest-btn').forEach(btn => {
      btn.addEventListener('click', () => sendPrompt(suggestions[Number(btn.dataset.sg)].text, false));
    });
  }

  function composeTripPrompt() {
    const dateIso = inputDate.value;
    const start = document.getElementById('inputStart').value || '09:00';
    const end = document.getElementById('inputEnd').value || '19:30';
    const adults = Math.max(0, Number(document.getElementById('inputAdults').value || 0));
    const seniors = Math.max(0, Number(document.getElementById('inputSeniors').value || 0));
    const heights = [...childrenHeightsGrid.querySelectorAll('input')].map(i => Number(i.value)).filter(v => v >= 50 && v <= 220);
    const budget = Number(inputBudget.value || 0);
    const prefs = [...document.querySelectorAll('#prefGrid .pref-card[aria-pressed="true"]')].map(c => c.dataset.prefPrompt);

    if (!dateIso) return { error: 'Vui lòng chọn ngày tham quan.' };
    if (adults + seniors + heights.length === 0) return { error: 'Vui lòng nhập ít nhất 1 thành viên trong đoàn.' };
    if (UI.toMin(end) - UI.toMin(start) < 60) return { error: 'Thời gian tham quan cần tối thiểu 1 giờ.' };

    const [y, m, d] = dateIso.split('-');
    const parts = [`Ngày ${d}/${m}/${y}`, `từ ${start} đến ${end}`];
    if (adults > 0) parts.push(`${adults} người lớn`);
    if (seniors > 0) parts.push(`${seniors} người lớn tuổi`);
    if (heights.length > 0) parts.push(`${heights.length} trẻ em cao ${heights.map(h => h + 'cm').join(', ')}`);
    if (budget > 0) parts.push(`ngân sách ${UI.fmtNum(budget)} đồng`);
    if (prefs.length > 0) parts.push(`ưu tiên ${prefs.join(', ')}`);
    return { prompt: parts.join(', ') + '.' };
  }

  document.getElementById('plannerForm').addEventListener('submit', e => {
    e.preventDefault();
    const msgEl = document.getElementById('formValidationMsg');
    const res = composeTripPrompt();
    if (res.error) {
      msgEl.textContent = res.error;
      msgEl.style.color = 'var(--color-error)';
      return;
    }
    msgEl.textContent = 'Dữ liệu mô phỏng hỗ trợ thời tiết và lịch show các ngày 01/12, 02/12 và 03/12/2026.';
    msgEl.style.color = '';
    sendPrompt(res.prompt, true);
  });

  // ==================== DATA LOADING ====================
  async function loadAll() {
    try {
      const [ovRes, hiRes] = await Promise.all([fetch('/api/overview'), fetch('/api/history')]);
      STATE.overview = await ovRes.json();
      STATE.history = (await hiRes.json()).history || [];
      renderAllViews();
      renderChatAndItinerary();
      if (STATE.overview.eval_runs.length) loadEvalFile(STATE.overview.eval_runs[0].file);
      else loadEvalFile('benchmark.csv');
    } catch (err) {
      document.getElementById('itineraryContainer').innerHTML = UI.renderStateBox({
        iconName: 'alertTriangle',
        title: 'Không thể tải dữ liệu máy chủ',
        description: String(err),
        tone: 'error',
      });
    }
  }

  function renderAllViews() {
    const ov = STATE.overview;
    if (!ov) return;
    document.getElementById('brandTeam').textContent = ov.teams.team_name || 'BanhBotLoc';

    const plannerNotice = document.getElementById('plannerNotice');
    const techNotice = document.getElementById('techNotice');
    if (ov.load_error) {
      const html = `${Icons.icon('alertTriangle', 18)}<div><strong style="font-weight:600">Lỗi nạp codebase:</strong> ${UI.esc(ov.load_error)}</div>`;
      [plannerNotice, techNotice].forEach(el => { el.hidden = false; el.className = 'notice notice-error'; el.innerHTML = html; });
    } else if (ov.runtime.is_fake) {
      const html = `${Icons.icon('info', 18)}<div><strong style="font-weight:600">Chế độ Demo (AI giả &amp; dữ liệu mô phỏng):</strong> Thứ tự điểm chơi đang dùng thuật toán mẫu <code>ai_gia.py</code>; giờ chơi, điều kiện chiều cao, thời tiết và chi phí vẫn được kiểm bằng code trên bộ dữ liệu mô phỏng (27/11/2026).</div>`;
      [plannerNotice, techNotice].forEach(el => { el.hidden = false; el.className = 'notice notice-warning'; el.innerHTML = html; });
    } else {
      plannerNotice.hidden = true;
      techNotice.hidden = true;
    }

    document.getElementById('techRuntimeBadge').textContent = `${ov.runtime.is_fake ? 'Demo AI giả' : ov.runtime.provider} · ${ov.runtime.model} · Python ${ov.runtime.python}`;

    renderExploreSection();
    renderEvalTab();
    renderCostTab();
    renderTechTab();
  }

  // ==================== CHAT & ITINERARY ====================
  function renderChatAndItinerary() {
    const chatBox = document.getElementById('chatMessages');
    const itinBox = document.getElementById('itineraryContainer');
    const statusTag = document.getElementById('itineraryStatusTag');

    if (STATE.loading) {
      itinBox.innerHTML = UI.renderLoadingSkeleton();
      statusTag.innerHTML = `<span class="tag tag-ocean">Đang xếp lịch</span>`;
    }

    if (!STATE.history.length) {
      chatBox.innerHTML = UI.renderStateBox({
        iconName: 'compass',
        title: 'Xin chào, mình là hướng dẫn viên BanhBotLoc',
        description: 'Chọn thông tin chuyến đi ở trên rồi nhấn "Tạo lịch trình của tôi", hoặc chọn một gợi ý nhanh bên trên.',
      });
      if (!STATE.loading) {
        itinBox.innerHTML = UI.renderStateBox({
          iconName: 'calendar',
          title: 'Hành trình của bạn sẽ hiển thị tại đây',
          description: 'Lịch trình theo buổi sáng, trưa, chiều, tối kèm ảnh địa điểm, thời tiết và dự toán ngân sách sẽ được tạo ngay.',
        });
        statusTag.innerHTML = '';
        document.getElementById('itinerarySubtitle').textContent = 'Lịch trình cá nhân hóa theo buổi, thời tiết và ngân sách';
      }
      return;
    }

    if (!STATE.selectedTurnId) STATE.selectedTurnId = STATE.history[STATE.history.length - 1].id;

    chatBox.innerHTML = STATE.history.map(r => {
      const sel = r.id === STATE.selectedTurnId ? 'selected' : '';
      const errCls = r.error ? 'error' : '';
      const foot = r.trip ? `${r.trip.lich.length} điểm · ${UI.fmtVnd(r.trip.chi_phi.tong)}` : ((r.workflow && r.workflow.label) || '');
      return `
        <div class="chat-msg user">${UI.esc(r.input)}</div>
        <div class="chat-msg assistant ${sel} ${errCls}" data-turn-id="${r.id}" tabindex="0" role="button">
          <div>${UI.esc(r.error || r.output)}</div>
          <div class="chat-msg-foot"><span>Lượt #${r.id} · ${UI.esc(r.timestamp)}</span><span>${UI.esc(foot)}</span></div>
        </div>`;
    }).join('');
    chatBox.scrollTop = chatBox.scrollHeight;

    chatBox.querySelectorAll('.chat-msg.assistant').forEach(el => {
      const pick = () => selectTurn(Number(el.dataset.turnId));
      el.addEventListener('click', pick);
      el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } });
    });

    if (!STATE.loading) selectTurn(STATE.selectedTurnId);
  }

  function selectTurn(id) {
    STATE.selectedTurnId = id;
    const rec = STATE.history.find(h => h.id === id);
    if (!rec) return;

    document.querySelectorAll('.chat-msg.assistant').forEach(el => {
      el.classList.toggle('selected', Number(el.dataset.turnId) === id);
    });

    const itinBox = document.getElementById('itineraryContainer');
    const statusTag = document.getElementById('itineraryStatusTag');
    const sub = document.getElementById('itinerarySubtitle');

    if (rec.error) {
      statusTag.innerHTML = `<span class="tag tag-error">Lỗi xử lý</span>`;
      sub.textContent = `Lượt #${rec.id} · ${rec.timestamp}`;
      itinBox.innerHTML = UI.renderStateBox({ iconName: 'alertTriangle', title: 'Không thể tạo lịch trình', description: rec.error, tone: 'error' });
    } else if (rec.trip) {
      const [y, m, d] = (rec.trip.ngay || '').split('-');
      sub.textContent = `Ngày ${d}/${m}/${y} · ${rec.trip.gio_bat_dau}–${rec.trip.gio_ket_thuc} · ${rec.trip.doan}`;
      statusTag.innerHTML = `<span class="tag tag-success">${Icons.icon('check', 13)} Lịch trình hợp lệ</span>`;
      itinBox.innerHTML = UI.renderTravelItinerary(rec.trip, rec.workflow);
      document.querySelectorAll('#liveWeatherSwitcher .ws-btn').forEach(b => {
        b.classList.toggle('active', b.dataset.wsDate === rec.trip.ngay);
      });
    } else {
      sub.textContent = `Lượt #${rec.id} · ${rec.timestamp}`;
      statusTag.innerHTML = `<span class="tag tag-warning">Cần bổ sung</span>`;
      itinBox.innerHTML = UI.renderTravelItinerary(null, rec.workflow);
    }

    document.getElementById('sysWorkflowTag').textContent = (rec.workflow && rec.workflow.label) || 'Hoàn tất';
    document.getElementById('sysWorkflowSteps').innerHTML = UI.renderWorkflowSteps(rec.workflow ? rec.workflow.stage : 6);
    document.getElementById('sysLiveTraceSub').textContent = `Lượt #${rec.id} · ${rec.total_latency_s}s`;
    document.getElementById('sysLiveTrace').innerHTML = UI.renderTraceWaterfall(rec.events, rec.total_latency_s);
  }

  async function sendPrompt(text, scrollToResult) {
    text = (text || '').trim();
    if (!text || STATE.loading) return;
    STATE.loading = true;
    const btnCreate = document.getElementById('btnCreateItinerary');
    const btnSend = document.getElementById('btnChatSend');
    btnCreate.disabled = true;
    btnSend.disabled = true;
    btnCreate.textContent = 'Đang tạo lịch trình...';
    renderChatAndItinerary();
    if (scrollToResult) showLandingAndScroll('sec-itinerary', 'itinerary');

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });
      const data = await res.json();
      if (data.record) {
        STATE.history.push(data.record);
        STATE.selectedTurnId = data.record.id;
        if (STATE.overview) STATE.overview.session_stats = data.session_stats;
        renderTechStats();
      }
    } finally {
      STATE.loading = false;
      btnCreate.disabled = false;
      btnSend.disabled = false;
      btnCreate.textContent = 'Tạo lịch trình của tôi';
      renderChatAndItinerary();
    }
  }

  document.getElementById('chatForm').addEventListener('submit', e => {
    e.preventDefault();
    const inp = document.getElementById('chatInput');
    const val = inp.value;
    inp.value = '';
    sendPrompt(val, false);
  });

  // ==================== EXPLORE PARK SECTION ====================
  function renderExploreSection() {
    renderParkCatalog();
    renderShowsList();
    const weather = ((STATE.overview && STATE.overview.park) || {}).weather || {};
    document.getElementById('homeWeatherGrid').innerHTML = Object.entries(weather).map(([iso, info]) => {
      const [y, m, d] = iso.split('-');
      return `
        <div style="border:1px solid var(--color-border);border-radius:var(--radius-md);padding:14px;background:var(--color-surface-subtle)">
          <div style="font-weight:600;margin-bottom:4px">Ngày ${d}/${m}/${y}</div>
          <div style="font-size:13px;color:var(--color-text-secondary);margin-bottom:10px">${UI.esc(info.summary)}</div>
          <div style="display:flex;flex-direction:column;gap:6px">
            ${(info.slots || []).map(s => {
              const w = UI.WEATHER_INFO[s.condition] || { icon: 'cloud', label: s.condition };
              return `<div class="weather-pill ${!s.outdoor_allowed ? 'restricted' : ''}">
                ${Icons.icon(w.icon, 16)}
                <div><strong>${UI.esc(s.start)}–${UI.esc(s.end)}</strong> · ${UI.esc(w.label)}</div>
              </div>`;
            }).join('')}
          </div>
        </div>`;
    }).join('');
  }

  function renderParkCatalog() {
    const attrs = ((STATE.overview && STATE.overview.park) || {}).attractions || [];
    const h = Number(document.getElementById('parkHeightFilter').value || 0);
    const cat = STATE.parkCategory;
    const filtered = cat === 'all' ? attrs : attrs.filter(a => {
      const tags = a.tags || [];
      if (cat === 'indoor') return a.indoor;
      if (cat === 'kids') return tags.includes('kids') || tags.includes('family');
      return tags.includes(cat);
    });
    const grid = document.getElementById('parkCatalogGrid');
    grid.innerHTML = filtered.length
      ? filtered.map(a => UI.renderAttractionCard(a, h)).join('')
      : UI.renderStateBox({ iconName: 'map', title: 'Không có địa điểm phù hợp bộ lọc', description: 'Thử chọn danh mục khác.' });
  }

  document.querySelectorAll('#parkCategoryFilters .filter-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      STATE.parkCategory = btn.dataset.cat;
      document.querySelectorAll('#parkCategoryFilters .filter-btn').forEach(b => b.classList.toggle('active', b === btn));
      renderParkCatalog();
    });
  });
  document.getElementById('parkHeightFilter').addEventListener('input', renderParkCatalog);

  function renderShowsList() {
    const park = (STATE.overview && STATE.overview.park) || {};
    const shows = park.shows || [];
    const day = document.getElementById('showDaySelect').value;
    const slots = ((park.weather || {})[day] || {}).slots || [];
    const dayStart = 9 * 60, daySpan = 19.5 * 60 - dayStart;

    document.getElementById('parkShowsList').innerHTML = shows.map(s => {
      const st = UI.toMin(s.start_time), en = UI.toMin(s.end_time);
      const left = Math.max(0, ((st - dayStart) / daySpan) * 100);
      const width = Math.max(3, ((en - st) / daySpan) * 100);
      let cancelReason = '';
      for (const k of slots) {
        if (UI.toMin(k.start) < en && st < UI.toMin(k.end)) {
          if (k.condition === 'rain' && s.cancel_on_rain) cancelReason = `Huỷ do mưa (${k.start}–${k.end})`;
          if (k.condition === 'storm' && (s.cancel_on_storm || s.cancel_on_rain)) cancelReason = `Huỷ do giông (${k.start}–${k.end})`;
        }
      }
      return `
        <div class="gantt-row">
          <div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center">
            <div>
              <strong style="font-weight:600">${UI.esc(s.name)}</strong>
              <span style="color:var(--color-text-secondary);margin-left:8px;font-size:13px">${UI.esc(s.zone)}</span>
            </div>
            <div style="display:flex;align-items:center;gap:8px;font-size:13px">
              <span style="font-family:var(--font-mono)">${UI.esc(s.start_time)}–${UI.esc(s.end_time)}</span>
              <span class="tag">${s.indoor ? 'Trong nhà' : 'Ngoài trời'}</span>
              ${cancelReason ? `<span class="tag tag-error">${UI.esc(cancelReason)}</span>` : `<span class="tag tag-success">Diễn bình thường</span>`}
            </div>
          </div>
          <div class="gantt-track"><div class="gantt-bar ${cancelReason ? 'cancelled' : ''}" style="left:${left.toFixed(1)}%;width:${width.toFixed(1)}%"></div></div>
        </div>`;
    }).join('');
  }
  document.getElementById('showDaySelect').addEventListener('change', renderShowsList);

  // ==================== TECHNICAL HUB ====================
  function renderTechStats() {
    const ov = STATE.overview;
    if (!ov) return;
    const st = ov.session_stats;
    document.getElementById('sysTurns').textContent = UI.fmtNum(st.turns);
    document.getElementById('sysCalls').textContent = `${st.model_calls} model · ${st.tool_calls} tool`;
    document.getElementById('sysLatency').textContent = `${Number(st.avg_latency_s || 0).toFixed(2)}s`;
    document.getElementById('sysTokens').textContent = UI.fmtNum(st.tokens_in + st.tokens_out);
    document.getElementById('sysTokenSplit').textContent = `Vào: ${UI.fmtNum(st.tokens_in)} · Ra: ${UI.fmtNum(st.tokens_out)}`;
    document.getElementById('sysCost').textContent = `$${Number(st.total_cost_usd || 0).toFixed(5)}`;
    document.getElementById('sysRuntimeDetail').textContent = `${ov.runtime.is_fake ? 'AI giả' : ov.runtime.provider} · ${ov.runtime.model}`;
  }

  function renderTechTab() {
    const ov = STATE.overview;
    if (!ov) return;
    renderTechStats();
    document.getElementById('sysWorkflowSteps').innerHTML = UI.renderWorkflowSteps(0);
    if (!STATE.history.length) document.getElementById('sysLiveTrace').innerHTML = UI.renderTraceWaterfall([], 0);

    document.getElementById('sysReadinessTag').textContent = `${ov.readiness.done}/${ov.readiness.total} (${ov.readiness.percent}%)`;
    document.getElementById('sysReadinessList').innerHTML = ov.readiness.checks.map(c => `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--color-border)">
        <div style="display:flex;align-items:center;gap:8px">
          <span class="tag ${c.done ? 'tag-success' : ''}">${UI.esc(c.cp)}</span>
          <span style="font-size:13px">${UI.esc(c.label)}</span>
        </div>
        <span style="font-size:12px;color:var(--color-text-secondary);font-family:var(--font-mono)">${UI.esc(c.detail || (c.done ? 'Đạt' : 'Chưa xong'))}</span>
      </div>`).join('');

    document.getElementById('sysToolsCount').textContent = `${ov.tools.length} công cụ`;
    document.getElementById('sysToolsTable').innerHTML = ov.tools.map(t => `
      <tr><td style="font-family:var(--font-mono);white-space:nowrap">${UI.esc(t.name)}</td><td>${UI.esc(t.doc.split('\n')[0])}</td></tr>`).join('');

    document.getElementById('sysTeamSub').textContent = `${ov.teams.team_name} · Lớp ${ov.teams.class_name} · Track ${ov.teams.track}`;
    document.getElementById('sysMembersTable').innerHTML = (ov.teams.members || []).map(m => `
      <tr><td style="font-weight:500">${UI.esc(m.name)}</td><td style="font-family:var(--font-mono)">${UI.esc(m.code)}</td><td>${UI.esc(m.role)}</td><td>${UI.esc(m.task)}</td></tr>`).join('');
    document.getElementById('sysCanvasTable').innerHTML = (ov.canvas || []).map(r => `
      <tr><td style="font-family:var(--font-mono)">${UI.esc(r.num)}</td><td style="font-weight:500">${UI.esc(r.label)}</td><td>${r.filled ? UI.esc(r.value) : '<span style="color:var(--color-text-secondary)">Chưa điền</span>'}</td></tr>`).join('');

    const sel = document.getElementById('traceFileSelect');
    sel.innerHTML = (ov.traces || []).length
      ? ov.traces.map(t => `<option value="${UI.esc(t.file)}">${UI.esc(t.file)} (${t.events} sự kiện)</option>`).join('')
      : `<option value="">Chưa có tệp trace</option>`;
  }

  document.getElementById('btnLoadTrace').addEventListener('click', async () => {
    const f = document.getElementById('traceFileSelect').value;
    if (!f) return;
    const data = await (await fetch('/api/trace?file=' + encodeURIComponent(f))).json();
    document.getElementById('sysFileTrace').innerHTML = UI.renderTraceWaterfall(data.events, 0);
  });

  function renderEvalTab() {
    const ov = STATE.overview;
    if (!ov) return;
    const b = ov.benchmark;
    document.getElementById('evalTotalTag').textContent = `${b.total} câu`;
    document.getElementById('evalCompositionBars').innerHTML = [
      { label: 'Tổng số câu thử (CP3 ≥ 20)', valueText: `${b.total} / 20`, percent: (b.total / 20) * 100 },
      { label: 'Câu thường (thuong)', valueText: `${b.by_type.thuong || 0}`, percent: ((b.by_type.thuong || 0) / 13) * 100 },
      { label: 'Câu khó (kho ≥ 5)', valueText: `${b.by_type.kho || 0} / 5`, percent: ((b.by_type.kho || 0) / 5) * 100 },
      { label: 'Câu từ chối (tu_choi ≥ 2)', valueText: `${b.by_type.tu_choi || 0} / 2`, percent: ((b.by_type.tu_choi || 0) / 2) * 100 },
    ].map(UI.renderProgressRow).join('');

    document.getElementById('evalRunsBars').innerHTML = ov.eval_runs.length
      ? ov.eval_runs.slice(0, 6).map(r => UI.renderProgressRow({
          label: `${r.file} (${r.mtime})`,
          valueText: r.pass_rate !== null ? `${r.pass_rate}% (${r.passed}/${r.passed + r.failed})` : `${r.total} câu · chưa chấm`,
          percent: r.pass_rate || 0,
          tone: r.pass_rate !== null ? 'success' : '',
        })).join('')
      : UI.renderStateBox({ iconName: 'sliders', title: 'Chưa có lượt đánh giá', description: 'Nhấn "Chạy eval --try 3" để chạy thử.' });

    const sel = document.getElementById('evalFileSelect');
    sel.innerHTML = ov.eval_runs.length
      ? ov.eval_runs.map(r => `<option value="${UI.esc(r.file)}">${UI.esc(r.file)} (${r.mtime})</option>`).join('') + `<option value="benchmark.csv">benchmark.csv</option>`
      : `<option value="benchmark.csv">benchmark.csv</option>`;
  }

  async function loadEvalFile(fname) {
    const data = await (await fetch('/api/eval?file=' + encodeURIComponent(fname))).json();
    document.getElementById('evalTableBody').innerHTML = data.rows.map(r => {
      const pv = (r.pass || '').trim();
      const st = r.error ? `<span class="tag tag-error">Lỗi</span>` : pv === '1' ? `<span class="tag tag-success">Đạt</span>` : pv === '0' ? `<span class="tag tag-error">Trượt</span>` : `<span class="tag">Chưa chấm</span>`;
      return `<tr><td style="font-family:var(--font-mono)">${UI.esc(r.id)}</td><td><span class="tag">${UI.esc(r.type || '—')}</span></td><td>${UI.esc(r.input)}</td><td>${UI.esc((r.output || r.expected || '').slice(0, 220))}</td><td>${st}</td><td class="num-col">${r.tokens_in !== undefined ? `${r.tokens_in || 0}/${r.tokens_out || 0} · ${r.latency_s || 0}s` : UI.esc(r.source || '—')}</td></tr>`;
    }).join('');
  }
  document.getElementById('evalFileSelect').addEventListener('change', e => loadEvalFile(e.target.value));

  function renderCostTab() {
    const ov = STATE.overview;
    if (!ov) return;
    const cfg = ov.cost_config || {};
    const usersMap = cfg.users || { low: 300, base: 700, high: 1000 };
    const personas = cfg.personas || [];
    const prices = cfg.prices || [];
    const sc = document.getElementById('costScenarioSelect').value;
    const users = Number(usersMap[sc] || 0);
    const tokIn = Number(document.getElementById('costTokIn').value || 0);
    const tokOut = Number(document.getElementById('costTokOut').value || 0);

    let turnsMo = 0;
    personas.forEach(p => { turnsMo += users * Number(p.share || 0) * Number(p.uses_per_month || 0) * Number(p.turns_per_session || 1); });
    document.getElementById('costTurnsOut').value = `${UI.fmtNum(Math.round(turnsMo))} lượt (${UI.fmtNum(users)} người dùng)`;

    const latest = (ov.eval_runs || []).find(r => r.pass_rate !== null);
    const passRate = latest ? Math.max(1, latest.pass_rate) / 100 : 1.0;
    const vndRate = Number((cfg.usd_to_vnd && cfg.usd_to_vnd.rate) || 25500);

    document.getElementById('costModelTable').innerHTML = prices.map(p => {
      const cTurn = (tokIn / 1e6) * Number(p.input || 0) + (tokOut / 1e6) * Number(p.output || 0);
      const cMo = cTurn * turnsMo;
      return `<tr><td style="font-weight:500">${UI.esc(p.model)}</td><td class="num-col">$${p.input}/$${p.output}</td><td class="num-col">$${cMo.toFixed(2)}</td><td class="num-col">${UI.fmtVnd(Math.round(cMo * vndRate))}</td><td class="num-col">$${(cTurn / passRate).toFixed(5)}</td></tr>`;
    }).join('');

    document.getElementById('costPersonaTable').innerHTML = personas.map(p => `
      <tr><td style="font-weight:500">${UI.esc(p.name)}</td><td class="num-col">${Math.round(Number(p.share || 0) * 100)}%</td><td class="num-col">${UI.fmtNum(p.uses_per_month)}</td><td class="num-col">${UI.fmtNum(p.turns_per_session)}</td></tr>`).join('');
  }
  ['costScenarioSelect', 'costTokIn', 'costTokOut'].forEach(id => document.getElementById(id).addEventListener('input', renderCostTab));

  document.querySelectorAll('[data-action]').forEach(btn => {
    btn.addEventListener('click', async () => {
      const action = btn.dataset.action;
      const term = document.getElementById(action.startsWith('sim') ? 'costTerminal' : 'evalTerminal');
      term.classList.add('show');
      term.textContent = `Đang chạy (${action})...`;
      btn.disabled = true;
      try {
        const res = await fetch('/api/run-action', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action }) });
        const data = await res.json();
        term.textContent = (data.stdout || '') + (data.stderr ? '\n[stderr]\n' + data.stderr : '') || data.error || 'Hoàn tất.';
        await loadAll();
      } finally { btn.disabled = false; }
    });
  });

  document.getElementById('btnRefresh').addEventListener('click', loadAll);
  document.getElementById('btnRefreshMob').addEventListener('click', () => { closeDrawer(); loadAll(); });

  // Boot
  hydrateIconsAndHeroes();
  renderChildHeights();
  renderPreferenceCards();
  renderGuideSuggestions();
  loadAll();
})();

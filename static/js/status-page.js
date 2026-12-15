/* SmartCare status page — loaded after DOM via defer */
(function () {
  'use strict';
  const bootEl = document.getElementById('status-boot');
  if (!bootEl) return;
  const CFG = JSON.parse(bootEl.textContent || '{}');

const TOKEN = CFG.token;
const LOGGED_IN = CFG.logged_in;
const AI_AVAILABLE = CFG.ai_available;
const MIB = 1024 * 1024;
const LIMITS = Object.assign({
  phase_max_bytes: 8 * MIB,
  min_bytes: 1 * MIB,
  target_seconds: 0.8,
  min_phase_seconds: 0.25,
}, CFG.limits || {});
const BOUNDS = CFG.bounds;

function locOk(loc) {
  return !!(loc && typeof loc.latitude === 'number' && typeof loc.longitude === 'number' && !loc.error);
}


/** Keep the device's real coordinates — never snap to a fake Hail center. */
function realLocation(loc) {
  if (!locOk(loc) && !(loc && typeof loc.lat === 'number' && typeof loc.lon === 'number')) {
    return null;
  }
  const lat = Number(loc.latitude != null ? loc.latitude : loc.lat);
  const lon = Number(loc.longitude != null ? loc.longitude : loc.lon);
  if (!Number.isFinite(lat) || !Number.isFinite(lon)) return null;
  // Clamp accuracy: coarse IP fixes can be 100km+ and used to trip server 422.
  const rawAcc = Number(loc.accuracy);
  const rawLoc = Number(loc.location_accuracy_m);
  const picked = Number.isFinite(rawAcc) && rawAcc > 0
    ? rawAcc
    : (Number.isFinite(rawLoc) && rawLoc > 0 ? rawLoc : 50);
  const acc = Math.max(1, Math.min(picked, 50000));
  return {
    latitude: lat,
    longitude: lon,
    lat,
    lon,
    location_accuracy_m: acc,
    accuracy: acc,
    exact: acc <= 2000,
  };
}

function mapShareLocation(loc) {
  const fixed = realLocation(loc);
  if (!fixed) return null;
  return {
    latitude: fixed.latitude,
    longitude: fixed.longitude,
    location_accuracy_m: fixed.location_accuracy_m,
  };
}

function rememberExactMapPoint(lat, lon, accuracy) {
  try {
    sessionStorage.setItem(
      'smartcare_exact_fix',
      JSON.stringify({
        lat: Number(Number(lat).toFixed(7)),
        lon: Number(Number(lon).toFixed(7)),
        accuracy: Number(accuracy) || 25,
        ts: Date.now(),
      })
    );
  } catch (_) {}
}

function mapLinkWithExactPoint(lat, lon, accuracy) {
  const base = CFG.mapUrl;
  // 7 decimals ≈ 1.1 cm — keep the true GPS point, never a cell center.
  let href =
    base +
    '?focus=mine&exact=1&lat=' + encodeURIComponent(Number(lat).toFixed(7)) +
    '&lon=' + encodeURIComponent(Number(lon).toFixed(7));
  if (accuracy != null && Number.isFinite(Number(accuracy))) {
    href += '&accuracy=' + encodeURIComponent(Math.max(1, Math.round(Number(accuracy))));
  }
  return href;
}

/** Show the GPS point itself — never invent a city/neighborhood name from OSM. */
function locationPinLabel(lat, lon, accuracy) {
  const acc = accuracy != null && Number.isFinite(Number(accuracy))
    ? (' · ±' + Math.round(Number(accuracy)) + ' m')
    : '';
  return T('موقعك الحالي') + acc;
}

function locationPinHtml(lat, lon, accuracy) {
  const href = mapLinkWithExactPoint(lat, lon, accuracy);
  const acc = accuracy != null && Number.isFinite(Number(accuracy))
    ? (' <span class="muted">· ±' + Math.round(Number(accuracy)) + ' m</span>')
    : '';
  return (
    '<a class="loc-pin-link" href="' + href + '">' + escHtml(T('موقعك الحالي')) + '</a>' + acc +
    '<br><small dir="ltr">' + Number(lat).toFixed(5) + ', ' + Number(lon).toFixed(5) + '</small>'
  );
}

/** Prominent "your current location" card → opens map on exact GPS. */
function showMyLocationCard(lat, lon, accuracy) {
  const el = document.getElementById('myLocationCard');
  if (!el || lat == null || lon == null) return;
  rememberExactMapPoint(lat, lon, accuracy);
  const href = mapLinkWithExactPoint(lat, lon, accuracy);
  const accTxt = accuracy != null && Number.isFinite(Number(accuracy))
    ? (' · ±' + Math.round(Number(accuracy)) + ' m')
    : '';
  el.hidden = false;
  el.innerHTML =
    '<strong>' + escHtml(T('موقعك الحالي')) + '</strong>' +
    '<p class="muted" style="margin:0.35rem 0">' +
      escHtml(T('تم تحديد موقع الجهاز (GPS) — اضغط لفتح الخريطة عند نقطتك الحقيقية')) +
    '</p>' +
    '<p class="muted" style="margin:0.2rem 0" dir="ltr">' +
      Number(lat).toFixed(7) + ', ' + Number(lon).toFixed(7) + accTxt +
    '</p>' +
    '<a class="primary loc-pin-btn" href="' + href + '">' +
      escHtml(T('موقعك الحالي — افتح على الخريطة')) +
    '</a>';
}
const headers = TOKEN
  ? {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json', 'X-Lang': (window.LANG || 'ar')}
  : {'Content-Type': 'application/json', 'X-Lang': (window.LANG || 'ar')};
let lastStatus = null;
let lastAiPayload = null;

function aiAnalyzeBody(text) {
  return JSON.stringify({ text: text, lang: window.LANG || 'ar' });
}

function escHtml(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function toneForDl(v) {
  if (v >= 50) return 'ok';
  if (v >= 20) return 'mid';
  if (v >= 8) return 'warn';
  return 'bad';
}
function toneForUl(v) {
  if (v >= 20) return 'ok';
  if (v >= 8) return 'mid';
  if (v >= 3) return 'warn';
  return 'bad';
}
function toneForPing(v) {
  if (v <= 40) return 'ok';
  if (v <= 80) return 'mid';
  if (v <= 140) return 'warn';
  return 'bad';
}

function enrichInline(html) {
  return html
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/(\d+(?:\.\d+)?)\s*(Mbps|mbps|ميجا|ميغابت)/gi, '<em class="ai-num ai-num-speed">$1 $2</em>')
    .replace(/(\d+(?:\.\d+)?)\s*(ms|مللي|ملّي)/gi, '<em class="ai-num ai-num-ping">$1 $2</em>')
    .replace(/(ممتاز|excellent)/gi, '<span class="ai-tag ok">$1</span>')
    .replace(/(جيد|good)/gi, '<span class="ai-tag mid">$1</span>')
    .replace(/(متوسط|fair|moderate)/gi, '<span class="ai-tag warn">$1</span>')
    .replace(/(ضعيف|سيئ|poor|weak|bad)/gi, '<span class="ai-tag bad">$1</span>');
}

function formatAnalysisHtml(raw) {
  const text = String(raw || '').trim();
  if (!text) return '<p class="ai-empty">' + escHtml(T('لا توجد نتيجة')) + '</p>';
  const lines = text.replace(/\r\n/g, '\n').split('\n');
  const blocks = [];
  let cur = { title: '', lines: [] };
  const flush = () => {
    if (!cur.title && !cur.lines.length) return;
    blocks.push(cur);
    cur = { title: '', lines: [] };
  };
  lines.forEach((line) => {
    const h = line.match(/^\s{0,3}#{1,3}\s+(.+)$/) || line.match(/^\s*(?:#{1,3}\s*)?([^\n:]{2,40})\s*:\s*$/);
    const boldH = line.match(/^\s*\*\*([^*]+)\*\*\s*:?\s*$/);
    if (h || boldH) {
      flush();
      cur.title = ((h && h[1]) || (boldH && boldH[1]) || '').replace(/[:：]+$/, '').trim();
      return;
    }
    cur.lines.push(line);
  });
  flush();
  if (blocks.length === 1 && !blocks[0].title) {
    const paras = blocks[0].lines.join('\n').split(/\n{2,}/).map((p) => p.trim()).filter(Boolean);
    return paras.map((p) => {
      if (/^\s*[-*•]/.test(p) || p.split('\n').every((l) => /^\s*([-*\d.•]|）|\))/.test(l) || !l.trim())) {
        const items = p.split('\n').map((l) => l.replace(/^\s*[-*•]\s*/, '').replace(/^\s*\d+[.)]\s*/, '').trim()).filter(Boolean);
        return '<ul class="ai-list">' + items.map((i) => '<li>' + enrichInline(escHtml(i)) + '</li>').join('') + '</ul>';
      }
      return '<p class="ai-p">' + enrichInline(escHtml(p).replace(/\n/g, '<br>')) + '</p>';
    }).join('');
  }
  const palette = ['tone-a', 'tone-b', 'tone-c', 'tone-d'];
  return blocks.map((b, idx) => {
    const bodyLines = b.lines.map((l) => l.trim()).filter(Boolean);
    let body = '';
    if (!bodyLines.length) body = '';
    else if (bodyLines.every((l) => /^[-*•]/.test(l) || /^\d+[.)]/.test(l))) {
      body = '<ul class="ai-list">' + bodyLines.map((l) => {
        const t = l.replace(/^[-*•]\s*/, '').replace(/^\d+[.)]\s*/, '');
        return '<li>' + enrichInline(escHtml(t)) + '</li>';
      }).join('') + '</ul>';
    } else {
      body = '<p class="ai-p">' + enrichInline(escHtml(bodyLines.join('\n')).replace(/\n/g, '<br>')) + '</p>';
    }
    const title = b.title || T('ملاحظة');
    return `<article class="ai-sec ${palette[idx % palette.length]}">
      <h3><span class="ai-sec-dot" aria-hidden="true"></span>${escHtml(title)}</h3>
      ${body}
    </article>`;
  }).join('');
}

function openAiModal(opts) {
  const modal = document.getElementById('aiModal');
  const title = document.getElementById('aiModalTitle');
  const sub = document.getElementById('aiModalSub');
  const badge = document.getElementById('aiModalBadge');
  const kpis = document.getElementById('aiModalKpis');
  const body = document.getElementById('aiModalBody');
  lastAiPayload = opts || {};
  title.textContent = opts.title || T('نتيجة التحليل');
  sub.textContent = opts.sub || '';
  badge.textContent = opts.badge || T('تحليل ذكي');
  if (opts.metrics) {
    const m = opts.metrics;
    kpis.hidden = false;
    kpis.innerHTML = `
      <div class="ai-kpi ${toneForDl(m.download)}"><b>${m.download.toFixed(1)}</b><span>${T('تحميل Mbps')}</span></div>
      <div class="ai-kpi ${toneForUl(m.upload)}"><b>${m.upload.toFixed(1)}</b><span>${T('رفع Mbps')}</span></div>
      <div class="ai-kpi ${toneForPing(m.ping)}"><b>${m.ping.toFixed(0)}</b><span>${T('بنق ms')}</span></div>`;
  } else {
    kpis.hidden = true;
    kpis.innerHTML = '';
  }
  if (opts.loading) {
    body.innerHTML = `
      <div class="ai-loading-rich">
        <div class="analysis-ring" aria-hidden="true"><span class="analysis-ring-core"></span></div>
        <p>${escHtml(T('جارٍ التحليل الذكي…'))}</p>
        <small>${escHtml(opts.place ? (T('الموقع') + ': ' + opts.place) : T('نجهّز تقريرًا مرتبًا من نتيجة فحصك'))}</small>
        <ul class="ai-loading-steps" id="aiLoadingSteps">
          <li class="is-active" data-ai-step="read"><span class="analysis-dot"></span><span>${escHtml(T('قراءة نتيجة الفحص'))}</span></li>
          <li data-ai-step="net"><span class="analysis-dot"></span><span>${escHtml(T('تحليل مؤشرات الشبكة'))}</span></li>
          <li data-ai-step="write"><span class="analysis-dot"></span><span>${escHtml(T('صياغة التقرير الرسمي'))}</span></li>
        </ul>
      </div>`;
    let aiStep = 0;
    const order = ['read', 'net', 'write'];
    clearInterval(window.__aiLoadTimer);
    window.__aiLoadTimer = setInterval(() => {
      const box = document.getElementById('aiLoadingSteps');
      if (!box || modal.hidden) {
        clearInterval(window.__aiLoadTimer);
        return;
      }
      aiStep = Math.min(aiStep + 1, order.length - 1);
      box.querySelectorAll('li').forEach((li, idx) => {
        li.classList.toggle('is-done', idx < aiStep);
        li.classList.toggle('is-active', idx === aiStep);
      });
      if (aiStep >= order.length - 1) clearInterval(window.__aiLoadTimer);
    }, 1200);
  } else if (opts.error) {
    body.innerHTML = `<div class="ai-error"><strong>${escHtml(T('تعذر التحليل الذكي'))}</strong><p>${escHtml(opts.error)}</p></div>`;
  } else {
    body.innerHTML = formatAnalysisHtml(opts.analysis);
  }
  modal.hidden = false;
  document.body.classList.add('ai-modal-open');
  document.getElementById('aiModalDone').focus();
}

function closeAiModal() {
  const modal = document.getElementById('aiModal');
  modal.hidden = true;
  document.body.classList.remove('ai-modal-open');
}

document.getElementById('aiModalClose').onclick = closeAiModal;
document.getElementById('aiModalDone').onclick = closeAiModal;
document.getElementById('aiModal').addEventListener('click', (e) => {
  if (e.target.id === 'aiModal') closeAiModal();
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !document.getElementById('aiModal').hidden) closeAiModal();
});

const VERDICT_UI = {
  network_issue: { label: T('مشكلة شبكة'), cls: 'bad' },
  device_likely: { label: T('غالبًا الجهاز'), cls: 'warn' },
  healthy: { label: T('الشبكة طبيعية'), cls: 'ok' },
  unclear: { label: T('غير محسوم'), cls: 'flat' },
};

function geoErrorCode(err) {
  const code = err && err.code;
  return code === 1 ? 'denied' : code === 3 ? 'timeout' : 'unavailable';
}

function readGeoPosition(pos) {
  return {
    lat: pos.coords.latitude,
    lon: pos.coords.longitude,
    latitude: pos.coords.latitude,
    longitude: pos.coords.longitude,
    accuracy: pos.coords.accuracy || 9999,
  };
}

/** Haversine distance in meters between two WGS84 points. */
function metersBetween(a, b) {
  const R = 6371000;
  const toRad = (d) => (d * Math.PI) / 180;
  const p1 = toRad(a.latitude);
  const p2 = toRad(b.latitude);
  const dphi = toRad(b.latitude - a.latitude);
  const dlmb = toRad(b.longitude - a.longitude);
  const x =
    Math.sin(dphi / 2) ** 2 +
    Math.cos(p1) * Math.cos(p2) * Math.sin(dlmb / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(x)));
}

/**
 * Device GPS only (not Wi‑Fi/cell network location).
 * Browsers do not expose the provider, so we reject coarse accuracy (>~50–80m),
 * which is typical of network/IP geolocation.
 */
function getPosition(opts) {
  const detailed = !!(opts && opts.detailed);
  const requireExact = !!(opts && opts.requireExact);
  const deviceGpsOnly = !!(opts && opts.deviceGpsOnly) || requireExact;
  const targetAcc = (opts && opts.targetAccuracy) || (deviceGpsOnly ? 25 : 150);
  const maxWaitMs = (opts && opts.maxWaitMs) || (deviceGpsOnly ? 45000 : 12000);
  // Network/IP fixes are commonly hundreds–thousands of meters.
  const maxAcceptAcc = (opts && opts.maxAcceptAccuracy) || (deviceGpsOnly ? 50 : 50000);
  const geoOpts = {
    enableHighAccuracy: true,
    maximumAge: 0,
    timeout: maxWaitMs,
  };
  return new Promise((resolve) => {
    if (!navigator.geolocation) {
      return resolve(detailed || deviceGpsOnly ? { error: 'unsupported' } : null);
    }
    let best = null;
    let goodSamples = [];
    let watchId = null;
    let done = false;
    const finish = (value) => {
      if (done) return;
      done = true;
      if (watchId != null) {
        try { navigator.geolocation.clearWatch(watchId); } catch (_) {}
      }
      if (value && !value.error && deviceGpsOnly && value.accuracy > maxAcceptAcc) {
        resolve({ error: 'coarse' });
        return;
      }
      resolve(value);
    };
    const consider = (pos) => {
      const cur = readGeoPosition(pos);
      // Ignore obvious network/IP-class readings while hunting for GPS.
      if (deviceGpsOnly && cur.accuracy > Math.max(maxAcceptAcc * 4, 200)) {
        return;
      }
      if (!best || cur.accuracy < best.accuracy) best = cur;
      if (cur.accuracy <= maxAcceptAcc) {
        goodSamples.push(cur);
        if (goodSamples.length > 6) goodSamples = goodSamples.slice(-6);
      }
      // Prefer a stable GPS lock: two close samples under target accuracy.
      if (cur.accuracy <= targetAcc && goodSamples.length >= 2) {
        const prev = goodSamples[goodSamples.length - 2];
        if (metersBetween(prev, cur) <= 25) {
          finish(cur.accuracy <= prev.accuracy ? cur : prev);
          return;
        }
      }
      if (best && best.accuracy <= targetAcc && goodSamples.length >= 1) {
        finish(best);
      }
    };
    // Do not use a cached/network getCurrentPosition as the answer —
    // only seed the watch, then require a GPS-quality fix.
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        consider(pos);
        if (done) return;
        watchId = navigator.geolocation.watchPosition(
          (p) => consider(p),
          () => finish(best || (detailed || deviceGpsOnly ? { error: 'unavailable' } : null)),
          geoOpts
        );
        setTimeout(
          () => finish(best || (detailed || deviceGpsOnly ? { error: 'timeout' } : null)),
          maxWaitMs
        );
      },
      (err) => {
        // Still try watch — some devices fail the first shot then lock GPS.
        watchId = navigator.geolocation.watchPosition(
          (p) => consider(p),
          () => finish(detailed || deviceGpsOnly ? { error: geoErrorCode(err) } : null),
          geoOpts
        );
        setTimeout(
          () => finish(best || (detailed || deviceGpsOnly ? { error: geoErrorCode(err) } : null)),
          maxWaitMs
        );
      },
      geoOpts
    );
  });
}

/** Keep watching device GPS during the speed test; return best fix so far. */
function startGpsWatchDuringTest() {
  const state = {
    best: null,
    watchId: null,
    stop() {
      if (this.watchId != null) {
        try { navigator.geolocation.clearWatch(this.watchId); } catch (_) {}
        this.watchId = null;
      }
    },
    snapshot() {
      return this.best ? Object.assign({}, this.best) : null;
    },
  };
  if (!navigator.geolocation) return state;
  state.watchId = navigator.geolocation.watchPosition(
    (pos) => {
      const cur = readGeoPosition(pos);
      if (cur.accuracy > 200) return; // skip network-class noise
      if (!state.best || cur.accuracy < state.best.accuracy) state.best = cur;
    },
    () => {},
    { enableHighAccuracy: true, maximumAge: 0, timeout: 60000 }
  );
  return state;
}

const LiveModal = {
  root: null,
  stageEl: null,
  placeEl: null,
  pctEl: null,
  listEl: null,
  badgeEl: null,
  titleEl: null,
  order: [],
  open(opts) {
    this.root = document.getElementById('liveModal');
    this.stageEl = document.getElementById('liveModalStage');
    this.placeEl = document.getElementById('liveModalPlace');
    this.pctEl = document.getElementById('liveModalPct');
    this.listEl = document.getElementById('liveModalList');
    this.badgeEl = document.getElementById('liveModalBadge');
    this.titleEl = document.getElementById('liveModalTitle');
    if (!this.root) return;
    this.order = (opts && opts.steps) || [];
    this.badgeEl.textContent = (opts && opts.badge) || T('فحص مباشر');
    this.titleEl.textContent = (opts && opts.title) || T('جاري الفحص والتحليل');
    this.placeEl.textContent = (opts && opts.place) || T('بانتظار الموقع…');
    this.listEl.innerHTML = this.order.map((s) =>
      `<li data-step="${escHtml(s.id)}"><span class="analysis-dot"></span><span>${escHtml(s.label)}</span></li>`
    ).join('');
    this.root.hidden = false;
    this.root.classList.remove('is-done');
    document.body.classList.add('live-modal-open');
    if (this.order[0]) this.setStep(this.order[0].id, this.order[0].active || this.order[0].label, 6);
  },
  setStep(step, stageText, pct) {
    if (!this.root || this.root.hidden) return;
    if (stageText) this.stageEl.textContent = stageText;
    if (pct != null) this.pctEl.textContent = Math.round(pct) + '%';
    const ids = this.order.map((s) => s.id);
    const cur = ids.indexOf(step);
    this.listEl.querySelectorAll('li').forEach((li) => {
      const idx = ids.indexOf(li.getAttribute('data-step'));
      li.classList.toggle('is-done', idx >= 0 && idx < cur);
      li.classList.toggle('is-active', li.getAttribute('data-step') === step);
    });
  },
  setPlace(name) {
    if (!this.placeEl) return;
    this.placeEl.textContent = name || T('موقعك هنا');
  },
  setPlaceHtml(html) {
    if (!this.placeEl) return;
    this.placeEl.innerHTML = html || escHtml(T('موقعك هنا'));
  },
  finish(msg) {
    if (!this.root) return;
    const last = this.order[this.order.length - 1];
    if (last) this.setStep(last.id, msg || T('اكتمل التحليل'), 100);
    this.root.classList.add('is-done');
  },
  fail(msg) {
    if (!this.root) return;
    this.stageEl.textContent = msg || T('تعذر الفحص');
    this.pctEl.textContent = '—';
    this.root.classList.remove('is-done');
  },
  close() {
    if (!this.root) return;
    this.root.hidden = true;
    document.body.classList.remove('live-modal-open');
  },
  hideSoon(ms) {
    setTimeout(() => this.close(), ms == null ? 700 : ms);
  },
};

const AnalysisTheater = {
  start() {
    LiveModal.open({
      badge: T('تشخيص موقعي'),
      title: T('جاري الفحص والتحليل'),
      steps: [
        { id: 'locate', label: T('تحديد الموقع'), active: T('جاري تحديد موقعك…') },
        { id: 'place', label: T('تثبيت نقطة الموقع'), active: T('جاري تثبيت نقطة موقعك…') },
        { id: 'network', label: T('تحليل الشبكة في موقعك'), active: T('جاري تحليل الشبكة في موقعك…') },
        { id: 'ai', label: T('إعداد التقرير الذكي'), active: T('جاري إعداد التقرير الذكي…') },
        { id: 'done', label: T('عرض النتيجة'), active: T('اكتمل التحليل') },
      ],
    });
    const result = document.getElementById('statusResult');
    if (result) result.hidden = true;
    const theater = document.getElementById('analysisTheater');
    if (theater) theater.hidden = true;
  },
  setStep(step, stageText, pct) { LiveModal.setStep(step, stageText, pct); },
  setPlace(name) { LiveModal.setPlace(name); },
  setPlaceHtml(html) { LiveModal.setPlaceHtml(html); },
  finish() { LiveModal.finish(T('اكتمل التحليل')); },
  fail(msg) { LiveModal.fail(msg); },
  hideSoon() { LiveModal.hideSoon(850); },
};

async function runStatus(coords) {
  const line = document.getElementById('statusLine');
  const fixed = realLocation(coords);
  if (!fixed) {
    throw new Error(T('تعذر الحصول على الموقع. اسمح بالإذن من المتصفح وأعد الفحص.'));
  }
  coords = Object.assign({}, coords, {
    lat: fixed.lat,
    lon: fixed.lon,
    latitude: fixed.latitude,
    longitude: fixed.longitude,
    accuracy: fixed.accuracy,
  });
  AnalysisTheater.setStep('place', T('جاري تثبيت نقطة موقعك…'), 28);
  line.textContent = T('تثبيت نقطة الموقع…');
  // Always pin the device GPS point — never a network/cell substitute.
  const pinLat = coords.lat;
  const pinLon = coords.lon;
  const pinAcc = coords.accuracy;
  const place = T('موقعك الحالي');
  coords.place = place;
  showMyLocationCard(pinLat, pinLon, pinAcc);
  AnalysisTheater.setPlaceHtml(locationPinHtml(pinLat, pinLon, pinAcc));
  AnalysisTheater.setStep('network', T('جاري تحليل الشبكة في موقعك…'), 55);
  line.textContent = T('جاري التحليل…') +
    (pinAcc != null ? ' · ±' + Math.round(pinAcc) + ' m' : '');
  let url = '/api/my-network-status?lat=' + encodeURIComponent(pinLat) +
    '&lon=' + encodeURIComponent(pinLon);
  if (pinAcc != null) url += '&accuracy=' + encodeURIComponent(pinAcc);
  url += '&place=' + encodeURIComponent(place);
  const res = await fetch(url, { headers, credentials: 'same-origin' });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || T('تعذر الفحص'));
  lastStatus = data;
  // Keep map deep-link on the real device point, not any server-adjusted coords.
  showMyLocationCard(pinLat, pinLon, pinAcc);
  AnalysisTheater.setPlaceHtml(locationPinHtml(pinLat, pinLon, pinAcc));
  AnalysisTheater.setStep('ai', T('جاري إعداد التقرير الذكي…'), 78);
  const ui = VERDICT_UI[data.verdict] || VERDICT_UI.unclear;
  const box = document.getElementById('statusResult');
  box.hidden = false;
  const badge = document.getElementById('verdictBadge');
  badge.textContent = ui.label;
  badge.className = 'status-verdict ' + ui.cls;
  document.getElementById('verdictHeadline').textContent = data.headline || '';
  let detail = data.detail || '';
  if (data.location && data.location.coarse) {
    detail = (detail ? detail + ' ' : '') +
      T('ملاحظة: دقة الموقع تقريبية (±{meters} م) — النتيجة تعتمد على أقرب حي متاح.', {
        meters: Math.round(data.location.accuracy_m || pinAcc || 0),
      });
  }
  document.getElementById('verdictDetail').textContent = detail;
  const loc = data.location || {};
  const area = data.area || {};
  const accTxt = pinAcc != null ? ('±' + Math.round(pinAcc) + ' m') : '—';
  document.getElementById('statusMeta').innerHTML =
    `<span>${T('دقة GPS')}: <b>${accTxt}</b></span>` +
    `<span>${T('خلية')}: <b>${loc.cell_id || '—'}</b></span>` +
    `<span>${T('عينات الحي')}: <b>${area.samples_7d ?? 0}</b></span>` +
    (area.avg_download_mbps != null ? `<span>↓ <b>${area.avg_download_mbps}</b> Mbps</span>` : '') +
    (area.avg_ping_ms != null ? `<span>ping <b>${area.avg_ping_ms}</b> ms</span>` : '');
  const work = document.getElementById('statusWork');
  if (data.work_status) {
    work.hidden = false;
    document.getElementById('workStatusText').textContent = data.work_status;
  } else {
    work.hidden = true;
  }
  document.getElementById('diagList').innerHTML = (data.diagnostics || []).map(s => `<li>${s}</li>`).join('');
  const btnSub = document.getElementById('btnSubscribe');
  const btnUn = document.getElementById('btnUnsubscribe');
  document.getElementById('subStatus').textContent = '';
  if (!LOGGED_IN) {
    btnSub.hidden = false;
    btnSub.textContent = T('سجّل الدخول للاشتراك بالتنبيه');
    btnUn.hidden = true;
  } else if (data.subscribed) {
    btnSub.hidden = true;
    btnUn.hidden = false;
  } else {
    btnSub.hidden = false;
    btnSub.textContent = T('اشترك بتنبيه هذا الحي');
    btnUn.hidden = true;
  }
  line.textContent = T('تم التحليل');
}

function localStatusAnalysis(data) {
  const ui = VERDICT_UI[data.verdict] || VERDICT_UI.unclear;
  const loc = data.location || {};
  const area = data.area || {};
  const steps = (data.diagnostics || []).map((s) => '- ' + s).join('\n');
  return (
    '## ' + T('التقييم العام') + '\n' +
    '**' + ui.label + '** — ' + (data.headline || '') + '\n\n' +
    '## ' + T('ملخص المشكلة') + '\n' +
    (data.detail || T('لا توجد نتيجة')) + '\n\n' +
    '## ' + T('الاستخدام اليومي') + '\n' +
    T('القطاع') + ': ' + (loc.sector || '—') + '\n' +
    T('خلية') + ': ' + (loc.cell_id || '—') + '\n' +
    T('عينات الحي') + ': ' + (area.samples_7d ?? 0) + '\n' +
    (area.avg_download_mbps != null ? ('↓ ' + area.avg_download_mbps + ' Mbps\n') : '') +
    (area.avg_ping_ms != null ? ('ping ' + area.avg_ping_ms + ' ms\n') : '') +
    '\n## ' + T('الخطوات') + '\n' +
    (steps || '- —') +
    (data.work_status ? ('\n\n## ' + T('حالة العمل') + '\n' + data.work_status) : '')
  );
}

async function analyzeStatusWithAi(data) {
  const loc = data.location || {};
  const placeName = (loc.lat != null && loc.lon != null)
    ? locationPinLabel(loc.lat, loc.lon, loc.accuracy_m)
    : T('موقعك هنا');
  const base = {
    title: T('تحليل فحص الشبكة'),
    sub: T('الموقع') + ': ' + placeName,
    badge: T('بعد فحص الموقع'),
    place: placeName,
  };
  const metrics = (data.area && data.area.avg_download_mbps != null)
    ? {
        download: Number(data.area.avg_download_mbps) || 0,
        upload: Number(data.area.avg_upload_mbps) || 0,
        ping: Number(data.area.avg_ping_ms) || 0,
      }
    : null;
  AnalysisTheater.setStep('ai', T('جاري إعداد التقرير الذكي…'), 88);
  openAiModal(Object.assign({}, base, { metrics, loading: true }));
  const localText = localStatusAnalysis(data);
  if (!(LOGGED_IN && AI_AVAILABLE && TOKEN)) {
    AnalysisTheater.finish();
    openAiModal(Object.assign({}, base, {
      metrics,
      badge: T('اكتمل التحليل'),
      analysis: localText + '\n\n## ' + T('نصيحة عملية') + '\n' +
        T('سجّل الدخول ثم فعّل ChatGPT من الإدارة لتوسيع التحليل الذكي.'),
    }));
    AnalysisTheater.hideSoon();
    return;
  }
  try {
    const ui = VERDICT_UI[data.verdict] || VERDICT_UI.unclear;
    const area = data.area || {};
    const prompt =
      T('حلّل نتيجة فحص شبكة لموقع المستخدم في حائل:') + '\n' +
      T('التقييم العام') + ': ' + ui.label + '\n' +
      (data.headline || '') + '\n' +
      (data.detail || '') + '\n' +
      T('الموقع') + ': ' + T('موقعك هنا') + '\n' +
      (loc.lat != null ? (T('الإحداثيات') + ': ' + loc.lat + ', ' + loc.lon + '\n') : '') +
      (loc.accuracy_m != null ? (T('دقة GPS') + ': ±' + Math.round(loc.accuracy_m) + ' m\n') : '') +
      T('خلية') + ': ' + (loc.cell_id || '—') + '\n' +
      T('عينات الحي') + ': ' + (area.samples_7d ?? 0) + '\n' +
      (area.avg_download_mbps != null ? (T('تحميل Mbps') + ': ' + area.avg_download_mbps + '\n') : '') +
      (area.avg_ping_ms != null ? (T('بنق ms') + ': ' + area.avg_ping_ms + '\n') : '') +
      (data.work_status ? (T('حالة العمل') + ': ' + data.work_status + '\n') : '') +
      T('الخطوات') + ':\n' + (data.diagnostics || []).map((s) => '- ' + s).join('\n') + '\n\n' +
      T('اكتب بالعربية فقط وبهذا الشكل حرفيًا (عناوين ## ثم نقاط قصيرة):') + '\n' +
      '## ' + T('التقييم العام') + '\n' +
      '## ' + T('التشخيص المحتمل') + '\n' +
      '## ' + T('الاستخدام اليومي') + '\n' +
      '## ' + T('نصيحة عملية');
    const res = await fetch('/api/ai/analyze', {
      method: 'POST',
      credentials: 'same-origin',
      headers: {
        'Authorization': 'Bearer ' + TOKEN,
        'Content-Type': 'application/json',
        'X-Lang': window.LANG || 'ar',
      },
      body: aiAnalyzeBody(prompt),
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(out.detail || T('فشل التحليل'));
    AnalysisTheater.finish();
    openAiModal(Object.assign({}, base, {
      metrics,
      badge: T('اكتمل التحليل'),
      analysis: out.analysis || localText,
    }));
  } catch (err) {
    AnalysisTheater.finish();
    openAiModal(Object.assign({}, base, {
      metrics,
      badge: T('اكتمل التحليل'),
      analysis: localText + '\n\n## ' + T('نصيحة عملية') + '\n' +
        (err.message || String(err)),
    }));
  }
  AnalysisTheater.hideSoon();
}

document.getElementById('btnCheckStatus').onclick = async () => {
  const btn = document.getElementById('btnCheckStatus');
  const myCard = document.getElementById('myLocationCard');
  btn.disabled = true;
  if (myCard) {
    myCard.hidden = true;
    myCard.innerHTML = '';
  }
  AnalysisTheater.start();
  document.getElementById('statusLine').textContent = T('جاري تحديد موقعك…');
  try {
    const coords = await getPosition({
      detailed: true,
      deviceGpsOnly: true,
      requireExact: true,
      targetAccuracy: 25,
      maxAcceptAccuracy: 50,
      maxWaitMs: 45000,
    });
    if (!coords || coords.error) {
      const err = coords && coords.error;
      throw new Error(
        err === 'denied'
          ? T('المتصفح رفض إذن الموقع. من أيقونة القفل بجانب الرابط اسمح بالموقع ثم أعد الفحص.')
          : err === 'timeout'
            ? T('انتهت مهلة GPS. اخرج لمكان مفتوح وفعّل الموقع الدقيق ثم أعد الفحص.')
            : err === 'coarse'
              ? T('ظهر موقع شبكة تقريبي وليس GPS الجهاز. ألغِ الاعتماد على الشبكة: فعّل الموقع الدقيق/GPS على الجوال وفي مكان مفتوح.')
              : T('تعذر الحصول على GPS الجهاز. اسمح بالإذن من المتصفح وأعد الفحص.')
      );
    }
    const fixed = realLocation(coords);
    if (!fixed || fixed.accuracy > 50) {
      throw new Error(T('يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة.'));
    }
    // Show the map button as soon as GPS is locked — before network analysis.
    showMyLocationCard(fixed.lat, fixed.lon, fixed.accuracy);
    AnalysisTheater.setStep('locate', T('تم تحديد موقعك'), 18);
    AnalysisTheater.setPlaceHtml(locationPinHtml(fixed.lat, fixed.lon, fixed.accuracy));
    document.getElementById('statusLine').textContent =
      T('تم تحديد موقعك') + ' · ±' + Math.round(fixed.accuracy) + ' m';
    await runStatus(fixed);
    document.getElementById('statusLine').textContent = T('تم التحليل') + ' • ' + T('جارٍ التحليل الذكي…');
    await analyzeStatusWithAi(lastStatus);
    document.getElementById('statusLine').textContent = T('تم التحليل — اضغط «موقعك الحالي» لفتح الخريطة');
  } catch (e) {
    AnalysisTheater.fail(e.message || String(e));
    document.getElementById('statusLine').textContent = e.message || String(e);
  } finally {
    btn.disabled = false;
  }
};

document.getElementById('btnSubscribe').onclick = async () => {
  if (!LOGGED_IN) {
    location.href = CFG.loginUrl;
    return;
  }
  if (!lastStatus || !lastStatus.location) return;
  const st = document.getElementById('subStatus');
  st.textContent = T('جارٍ الاشتراك…');
  try {
    const res = await fetch('/api/alert-subscriptions', {
      method: 'POST', headers,
      body: JSON.stringify({
        cell_id: lastStatus.location.cell_id,
        latitude: lastStatus.location.lat,
        longitude: lastStatus.location.lon
      })
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.detail || T('تعذر الاشتراك'));
    st.textContent = T('تم الاشتراك — سنُظهر تنبيهًا عند تدهور هذه الخلية.');
    document.getElementById('btnSubscribe').hidden = true;
    document.getElementById('btnUnsubscribe').hidden = false;
  } catch (e) {
    st.textContent = e.message || String(e);
  }
};

document.getElementById('btnUnsubscribe').onclick = async () => {
  if (!lastStatus || !lastStatus.location) return;
  const st = document.getElementById('subStatus');
  try {
    const res = await fetch('/api/alert-subscriptions', {
      method: 'DELETE', headers,
      body: JSON.stringify({ cell_id: lastStatus.location.cell_id })
    });
    if (!res.ok && res.status !== 204) {
      const data = await res.json().catch(() => ({}));
      throw new Error(data.detail || T('تعذر الإلغاء'));
    }
    st.textContent = T('تم إلغاء الاشتراك');
    document.getElementById('btnSubscribe').hidden = false;
    document.getElementById('btnSubscribe').textContent = T('اشترك بتنبيه هذا الحي');
    document.getElementById('btnUnsubscribe').hidden = true;
  } catch (e) {
    st.textContent = e.message || String(e);
  }
};



if (CFG.logged_in && CFG.speed_available) {
async function speedApi(path, opts = {}) {
  const hdrs = Object.assign(
    {'Authorization': 'Bearer ' + TOKEN, 'X-Lang': window.LANG || 'ar'},
    opts.headers || {}
  );
  const res = await fetch(path, Object.assign({}, opts, {headers: hdrs, credentials: 'same-origin'}));
  if (!res.ok) {
    let detail = T('فشل الطلب');
    try { detail = (await res.json()).detail || detail; } catch (_) {}
    throw new Error(detail);
  }
  if (res.status === 204) return null;
  const ct = res.headers.get('content-type') || '';
  if (ct.includes('application/json')) return res.json();
  return res.arrayBuffer();
}

document.getElementById('runSpeed').onclick = async () => {
  const btn = document.getElementById('runSpeed');
  const status = document.getElementById('speedStatus');
  const metrics = document.getElementById('metrics');
  const saveInfo = document.getElementById('saveInfo');
  const aiBox = document.getElementById('speedAiBox');
  const reopenAi = document.getElementById('btnReopenSpeedAi');
  const wantShare = document.getElementById('shareLoc').checked;
  if (btn.disabled) return;
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner" aria-hidden="true"></span> ' + T('جارٍ الفحص…');
  status.textContent = T('بدء الجلسة…');
  saveInfo.hidden = true;
  aiBox.hidden = true;
  if (reopenAi) reopenAi.hidden = true;
  LiveModal.open({
    badge: T('فحص السرعة'),
    title: T('جاري الفحص والتحليل'),
    steps: [
      { id: 'locate', label: T('تحديد الموقع'), active: T('جاري تحديد موقعك…') },
      { id: 'ping', label: T('قياس البنق'), active: T('قياس البنق…') },
      { id: 'down', label: T('قياس التحميل'), active: T('تحميل…') },
      { id: 'up', label: T('قياس الرفع'), active: T('رفع…') },
      { id: 'save', label: T('حفظ ورسم النتيجة'), active: T('حفظ النتيجة…') },
      { id: 'ai', label: T('تحليل الشبكة بالتقرير الذكي'), active: T('جارٍ التحليل الذكي…') },
      { id: 'done', label: T('عرض النتيجة'), active: T('اكتمل التحليل') },
    ],
  });
  let gpsWatch = null;
  try {
    let loc = null;
    let placeName = '';
    if (wantShare) {
      LiveModal.setStep('locate', T('جاري قفل GPS الجهاز…'), 10);
      status.textContent = T('قفل موقع الجهاز (GPS) — بدون موقع الشبكة…');
      // Device GPS only — reject Wi‑Fi/cell network geolocation.
      loc = await getPosition({
        detailed: true,
        deviceGpsOnly: true,
        requireExact: true,
        targetAccuracy: 25,
        maxAcceptAccuracy: 50,
        maxWaitMs: 45000,
      });
      if (!locOk(loc)) {
        const why = (loc && loc.error) || 'unavailable';
        const tip = why === 'denied'
          ? T('المتصفح رفض إذن الموقع. من أيقونة القفل بجانب الرابط اسمح بالموقع ثم أعد الفحص.')
          : why === 'timeout'
          ? T('انتهت مهلة GPS. اخرج لمكان مفتوح وفعّل الموقع الدقيق ثم أعد الفحص.')
          : why === 'coarse'
          ? T('ظهر موقع شبكة تقريبي وليس GPS الجهاز. ألغِ الاعتماد على الشبكة: فعّل الموقع الدقيق/GPS على الجوال وفي مكان مفتوح.')
          : T('تعذر الحصول على GPS الجهاز. اسمح بالإذن من المتصفح وأعد الفحص.');
        saveInfo.hidden = false;
        saveInfo.textContent = tip + ' ' + T('يمكنك إلغاء «مشاركة الموقع» للمتابعة بدون خريطة.');
        throw new Error(T('يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة.'));
      }
      const real = realLocation(loc);
      if (!real || real.accuracy > 50) {
        throw new Error(T('يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة.'));
      }
      loc = Object.assign({}, loc, real);
      // Keep listening during the speed test so the pin is where the test ran.
      gpsWatch = startGpsWatchDuringTest();
      rememberExactMapPoint(loc.latitude, loc.longitude, loc.accuracy);
      placeName = locationPinLabel(loc.latitude, loc.longitude, loc.accuracy);
      LiveModal.setPlaceHtml(
        locationPinHtml(loc.latitude, loc.longitude, loc.accuracy) +
        '<br><small>' + escHtml(T('مصدر الموقع: GPS الجهاز')) + '</small>'
      );
      status.textContent = T('تم قفل GPS') + ' · ±' + Math.round(loc.accuracy) + ' m • ' + T('بدء الجلسة…');
    } else {
      LiveModal.setPlace(T('بدون مشاركة موقع'));
      LiveModal.setStep('ping', T('بدء الجلسة…'), 18);
    }

    const session = await speedApi('/api/speed/sessions', {method: 'POST'});
    const sid = session.session_id;
    const h = {'X-Test-Session': sid, 'Cache-Control': 'no-store'};
    LiveModal.setStep('ping', T('قياس البنق…'), 28);
    status.textContent = T('قياس البنق…');
    const pings = [];
    for (let i = 0; i < 3; i++) {
      const t0 = performance.now();
      await speedApi('/api/speed/ping', {headers: h});
      pings.push(performance.now() - t0);
    }
    const ping = pings.length > 1
      ? pings.slice(1).reduce((a,b)=>a+b,0) / (pings.length - 1)
      : pings[0];
    const chunkBytes = Math.min(MIB, 1 * MIB);
    const payload = new Uint8Array(chunkBytes);
    for (let off = 0; off < payload.length; off += 65536) {
      crypto.getRandomValues(payload.subarray(off, Math.min(off + 65536, payload.length)));
    }
    async function transfer(down) {
      let bytes = 0;
      const t0 = performance.now();
      const elapsed = () => (performance.now() - t0) / 1000;
      while (bytes < LIMITS.phase_max_bytes &&
             (elapsed() < LIMITS.target_seconds || bytes < LIMITS.min_bytes)) {
        if (down) {
          const buf = await speedApi('/api/speed/download?size=' + chunkBytes, {headers: h});
          bytes += buf.byteLength;
        } else {
          const r = await speedApi('/api/speed/upload', {
            method: 'POST', headers: Object.assign({'Content-Type': 'application/octet-stream'}, h),
            body: payload
          });
          bytes += r.received_bytes;
        }
      }
      const seconds = elapsed();
      if (seconds < LIMITS.min_phase_seconds) {
        throw new Error(T('الاتصال أسرع من أن يُقاس بدقة ضمن حد البيانات؛ النتيجة غير حاسمة ولم تُحفظ.'));
      }
      return [bytes, seconds];
    }
    LiveModal.setStep('down', T('تحميل…'), 48);
    status.textContent = T('تحميل…');
    const [downBytes, dSec] = await transfer(true);
    LiveModal.setStep('up', T('رفع…'), 68);
    status.textContent = T('رفع…');
    const [upBytes, uSec] = await transfer(false);
    const download = downBytes * 8 / dSec / 1e6;
    const upload = upBytes * 8 / uSec / 1e6;

    // Refresh pin from GPS watched during the test (where speed was measured).
    if (wantShare && gpsWatch) {
      const during = gpsWatch.snapshot();
      gpsWatch.stop();
      gpsWatch = null;
      if (during && during.accuracy <= 50) {
        const refreshed = realLocation(during);
        if (refreshed && refreshed.accuracy <= 50) {
          loc = Object.assign({}, loc, refreshed);
        }
      }
    }

    const body = {
      session_id: sid,
      download_mbps: Number(download.toFixed(4)),
      upload_mbps: Number(upload.toFixed(4)),
      ping_ms: Number(ping.toFixed(3)),
      download_seconds: Number(dSec.toFixed(4)),
      upload_seconds: Number(uSec.toFixed(4)),
      download_bytes: Math.round(downBytes),
      upload_bytes: Math.round(upBytes),
      connection_type: 'unknown',
      connection_source: 'unavailable',
      share_location: false,
      measurement_time: Date.now() / 1000,
      test_status: 'completed'
    };
    const share = wantShare ? mapShareLocation(loc) : null;
    if (wantShare && (!share || share.location_accuracy_m > 50)) {
      throw new Error(T('يلزم موقع الجهاز (GPS) فقط — لا يُقبل موقع الشبكة.'));
    }
    if (share) {
      body.share_location = true;
      body.latitude = share.latitude;
      body.longitude = share.longitude;
      body.location_accuracy_m = share.location_accuracy_m;
      placeName = locationPinLabel(share.latitude, share.longitude, share.location_accuracy_m);
      LiveModal.setPlaceHtml(
        locationPinHtml(share.latitude, share.longitude, share.location_accuracy_m) +
        '<br><small>' + escHtml(T('نقطة قياس السرعة على الخريطة (GPS الجهاز)')) + '</small>'
      );
    }

    LiveModal.setStep('save', T('حفظ النتيجة…'), 82);
    status.textContent = T('حفظ النتيجة…');
    const saved = await speedApi('/api/network-tests', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(body)
    });

    metrics.hidden = false;
    document.getElementById('dl').textContent = download.toFixed(1);
    document.getElementById('ul').textContent = upload.toFixed(1);
    document.getElementById('pg').textContent = ping.toFixed(0);

    saveInfo.hidden = false;
    if (saved.shared && locOk(loc)) {
      const pinLat = (saved.lat != null) ? saved.lat : loc.latitude;
      const pinLon = (saved.lon != null) ? saved.lon : loc.longitude;
      const pinAcc = (saved.accuracy_m != null) ? saved.accuracy_m : loc.accuracy;
      rememberExactMapPoint(pinLat, pinLon, pinAcc);
      const mapHref = mapLinkWithExactPoint(pinLat, pinLon, pinAcc);
      saveInfo.innerHTML =
        '<div class="loc-pin-card">' +
          '<strong>' + escHtml(T('موقع قياس السرعة (GPS الجهاز)')) + '</strong>' +
          '<p class="muted" style="margin:0.35rem 0">' +
            escHtml(T('رُسم من أين قِيس الفحص — بدون موقع الشبكة')) +
          '</p>' +
          '<p class="muted" style="margin:0.2rem 0" dir="ltr">' +
            Number(pinLat).toFixed(7) + ', ' + Number(pinLon).toFixed(7) +
            ' · ±' + Math.round(pinAcc) + ' m' +
          '</p>' +
          '<a class="primary loc-pin-btn" href="' + mapHref + '">' +
            escHtml(T('اضغط لعرض موقعك على الخريطة')) +
          '</a>' +
        '</div>';
      status.textContent = T('تم الحفظ ورُسم موقع الجهاز على الخريطة');
    } else if (wantShare && !locOk(loc)) {
      saveInfo.textContent = T('تم الحفظ بدون موقع — اسمح بإذن الموقع ثم أعد الفحص للرسم على الخريطة.');
      status.textContent = T('تم الحفظ بدون موقع');
    } else {
      saveInfo.textContent = T('تم الحفظ بدون مشاركة موقع. فعّل الخيار أعلاه للرسم على الخريطة.');
      status.textContent = T('تم الحفظ على الخادم');
    }

    const complaintBox = document.getElementById('complaintBox');
    const complaintStatus = document.getElementById('complaintStatus');
    const btnComplaint = document.getElementById('btnComplaint');
    // Only offer a fault report when the measurement itself is weak.
    const weak = download < 15 || ping > 120;
    complaintBox.hidden = !weak;
    complaintStatus.textContent = '';
    btnComplaint.disabled = false;
    btnComplaint.onclick = async () => {
      if (!(download < 15 || ping > 120)) {
        complaintStatus.textContent = T('القياس قوي — لا حاجة لبلاغ ضعف على هذه النتيجة.');
        return;
      }
      btnComplaint.disabled = true;
      complaintStatus.textContent = T('جارٍ إرسال البلاغ…');
      try {
        const payload = {
          category: download < 5 ? 'outage' : 'slow',
          severity: download < 5 || ping > 200 ? 4 : (download < 15 || ping > 120 ? 3 : 1),
          note: T('بلاغ تلقائي بعد فحص سرعة: ↓{dl} ↑{ul} بنق {pg}', {
            dl: download.toFixed(1), ul: upload.toFixed(1), pg: ping.toFixed(0)
          }),
        };
        if (locOk(loc)) {
          payload.latitude = loc.latitude;
          payload.longitude = loc.longitude;
        } else if (saved.cell_id) {
          payload.cell_id = saved.cell_id;
        }
        await speedApi('/api/complaints', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify(payload),
        });
        complaintStatus.textContent = T('تم تسجيل البلاغ في رادار الأعطال.');
      } catch (err) {
        complaintStatus.textContent = err.message || String(err);
        btnComplaint.disabled = false;
      }
    };

    LiveModal.setStep('ai', T('جارٍ التحليل الذكي…'), 92);
    status.textContent = (status.textContent || '') + ' • ' + T('جارٍ التحليل الذكي…');
    const metricPack = { download, upload, ping };
    LiveModal.finish(T('اكتمل القياس'));
    LiveModal.hideSoon(500);
    openAiModal({
      title: T('تحليل فحص السرعة'),
      sub: placeName
        ? (T('الموقع') + ': ' + placeName)
        : T('تقرير ذكي مبني على قياسك الحقيقي عبر الخادم'),
      badge: T('بعد الفحص'),
      place: placeName || '',
      metrics: metricPack,
      loading: true,
    });
    aiBox.hidden = false;
    try {
      const prompt =
        T('حلّل نتيجة فحص سرعة شبكة للمستخدم في حائل/الموقع الحالي:') + '\n' +
        T('- التحميل: {value} Mbps', {value: download.toFixed(1)}) + '\n' +
        T('- الرفع: {value} Mbps', {value: upload.toFixed(1)}) + '\n' +
        T('- البنق: {value} ms', {value: ping.toFixed(0)}) + '\n' +
        (saved.shared
          ? T('- رُسم على خلية: {cell}', {cell: saved.cell_id}) + '\n'
          : T('- لم تُشارك إحداثيات على الخريطة') + '\n') +
        T('اكتب بالعربية فقط وبهذا الشكل حرفيًا (عناوين ## ثم نقاط قصيرة):') + '\n' +
        '## ' + T('التقييم العام') + '\n' +
        T('حكم واضح: ممتاز أو جيد أو متوسط أو ضعيف، مع جملة واحدة.') + '\n' +
        '## ' + T('الاستخدام اليومي') + '\n' +
        T('كيف تناسب النتيجة التصفح / المكالمات / الفيديو / الألعاب.') + '\n' +
        '## ' + T('التشخيص المحتمل') + '\n' +
        T('هل الأرجح الشبكة أم الجهاز أم الموقع؟ بجمل قصيرة.') + '\n' +
        '## ' + T('نصيحة عملية') + '\n' +
        T('نصيحة واحدة واضحة يمكن تنفيذها الآن.');
      const ai = await speedApi('/api/ai/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json', 'X-Lang': window.LANG || 'ar'},
        body: aiAnalyzeBody(prompt)
      });
      openAiModal({
        title: T('تحليل فحص السرعة'),
        sub: T('تقرير ذكي مبني على قياسك الحقيقي عبر الخادم'),
        badge: T('اكتمل التحليل'),
        metrics: metricPack,
        analysis: ai.analysis || T('لا توجد نتيجة'),
      });
      if (reopenAi) {
        reopenAi.hidden = false;
        reopenAi.onclick = () => openAiModal(lastAiPayload);
      }
      status.textContent = saved.shared
        ? T('اكتمل: حفظ + خريطة + تحليل ذكي')
        : T('اكتمل: حفظ + تحليل ذكي');
    } catch (aiErr) {
      openAiModal({
        title: T('تحليل فحص السرعة'),
        sub: T('تقرير ذكي مبني على قياسك الحقيقي عبر الخادم'),
        badge: T('تعذر التحليل'),
        metrics: metricPack,
        error: (aiErr.message || String(aiErr)) + ' — ' + T('(تأكد أن المدير حفظ مفتاح OpenAI في لوحة الإدارة)'),
      });
    }
  } catch (e) {
    if (gpsWatch) {
      try { gpsWatch.stop(); } catch (_) {}
      gpsWatch = null;
    }
    LiveModal.fail(e.message || String(e));
    setTimeout(() => LiveModal.close(), 1600);
    status.textContent = e.message || String(e);
  } finally {
    if (gpsWatch) {
      try { gpsWatch.stop(); } catch (_) {}
      gpsWatch = null;
    }
    btn.disabled = false;
    btn.textContent = T('بدء الفحص');
  }
};
}

if (CFG.logged_in && CFG.ai_available) {
document.getElementById('runAi').onclick = async () => {
  const btn = document.getElementById('runAi');
  const text = document.getElementById('aiText').value.trim();
  const msg = document.getElementById('aiMsg');
  msg.hidden = true;
  if (text.length < 3) {
    msg.hidden = false;
    msg.textContent = T('اكتب وصفًا أطول قليلاً');
    return;
  }
  if (btn.disabled) return;
  btn.disabled = true;
  btn.innerHTML = '<span class="spinner" aria-hidden="true"></span> ' + T('جارٍ التحليل…');
  openAiModal({
    title: T('التحليل الذكي'),
    sub: T('قراءة وصفية لمشكلتك عبر ChatGPT على الخادم'),
    badge: T('تحليل مخصص'),
    loading: true,
  });
  try {
    const structured =
      text + '\n\n' +
      T('اكتب بالعربية فقط وبهذا الشكل حرفيًا (عناوين ## ثم نقاط قصيرة):') + '\n' +
      '## ' + T('ملخص المشكلة') + '\n' +
      '## ' + T('الأسباب المحتملة') + '\n' +
      '## ' + T('خطوات مقترحة') + '\n' +
      '## ' + T('نصيحة عملية');
    const res = await fetch('/api/ai/analyze', {
      method: 'POST',
      credentials: 'same-origin',
      headers: {
        'Authorization': 'Bearer ' + TOKEN,
        'Content-Type': 'application/json',
        'X-Lang': window.LANG || 'ar'
      },
      body: aiAnalyzeBody(structured)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || T('فشل التحليل'));
    openAiModal({
      title: T('التحليل الذكي'),
      sub: T('قراءة وصفية لمشكلتك عبر ChatGPT على الخادم'),
      badge: T('اكتمل التحليل'),
      analysis: data.analysis || T('لا توجد نتيجة'),
    });
  } catch (e) {
    closeAiModal();
    msg.hidden = false;
    msg.textContent = e.message || String(e);
  } finally {
    btn.disabled = false;
    btn.textContent = T('حلّل الآن');
  }
};
}

if (location.hash) {
  const el = document.querySelector(location.hash);
  if (el) setTimeout(() => el.scrollIntoView({ behavior: 'smooth', block: 'start' }), 80);
}

})();

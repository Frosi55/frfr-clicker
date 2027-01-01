const ICONS = {
  cursor: '<path d="M5 3.5 18.5 10l-6 1.8-2.6 6.2z"/><path d="m12.6 11.9 5.4 5.6"/>',
  mouse: '<rect x="6" y="3" width="12" height="18" rx="6"/><path d="M12 7v4"/>',
  keyboard: '<rect x="2.5" y="6" width="19" height="12" rx="2"/><path d="M6.5 10h.01M10 10h.01M14 10h.01M17.5 10h.01M7.5 14h9"/>',
  bolt: '<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>',
  target: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>',
  timer: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9.5 2.5h5"/>',
  shield: '<path d="M12 3 5 6v5c0 4.5 3 8.5 7 10 4-1.5 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
  alert: '<circle cx="12" cy="12" r="9"/><path d="M12 8v4M12 16h.01"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
  auto: '<circle cx="12" cy="12" r="9"/><path d="M12 3v18"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>',
  play: '<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>',
  stop: '<rect x="6" y="6" width="12" height="12" rx="2" fill="currentColor"/>',
  mini: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 15h18"/>',
  expand: '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
  check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
  pin: '<path d="M9 4h6l-1 6 3 3H7l3-3z"/><path d="M12 13v8"/>',
  open: '<path d="M12 6H6a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6M11 13l9-9M15 4h5v5"/>',
  tiktok: '<path fill="currentColor" stroke="none" d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.2v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.8 5.8 0 1 0 5 5.7V9.2a7.4 7.4 0 0 0 4.3 1.4V7.4a4.3 4.3 0 0 1-3.2-1.6z"/>',
  instagram: '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
  github: '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5a3.9 3.9 0 0 1 1-2.7 3.6 3.6 0 0 1 .1-2.7s.8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .4 1 .4 2 .1 2.7a3.9 3.9 0 0 1 1 2.7c0 3.9-2.3 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2z"/>'
};

const svg = name => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICONS[name] || ''}</svg>`;
const $ = id => document.getElementById(id);
const api = () => window.pywebview && window.pywebview.api;
const media = window.matchMedia('(prefers-color-scheme: dark)');

let S = null;
let theme = 'auto';
let lang = 'en';
let view = 'clicker';
let accountsKey = '';
let timer = null;

const T = () => TEXT[lang];

function get(path) {
  return path.split('.').reduce((o, k) => (o ? o[k] : undefined), T());
}

function paintIcons(root) {
  root.querySelectorAll('[data-icon]').forEach(el => { el.innerHTML = svg(el.dataset.icon); });
}

function num(n, digits = 2) {
  return Number(n || 0).toLocaleString('en-US', { maximumFractionDigits: digits });
}

function ltr(s) {
  return `\u2066${s}\u2069`;
}

function duration(sec) {
  sec = Number(sec) || 0;
  if (sec < 60) return ltr(`${sec.toFixed(1)} s`);
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return ltr(`${m}:${String(s).padStart(2, '0')}`);
}

function gapText(sec) {
  if (sec < 1) return ltr(`${num(sec * 1000)} ms`);
  if (sec < 60) return ltr(`${num(sec)} s`);
  return ltr(`${num(sec / 60)} min`);
}

function applyTheme(mode) {
  theme = mode;
  const dark = mode === 'dark' || (mode === 'auto' && media.matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.querySelectorAll('[data-theme]').forEach(b => b.classList.toggle('on', b.dataset.theme === mode));
}

function applyLang(code) {
  lang = TEXT[code] ? code : 'en';
  document.documentElement.lang = lang;
  document.documentElement.dir = T().dir;
  document.querySelectorAll('[data-t]').forEach(el => { el.textContent = get(el.dataset.t); });
  document.querySelectorAll('[data-tt]').forEach(el => { el.title = get(el.dataset.tt); });
  document.querySelectorAll('[data-lang]').forEach(b => b.classList.toggle('on', b.dataset.lang === lang));
  $('lang').textContent = T().langSwitch;
  accountsKey = '';
  render();
}

function setLang(code) {
  applyLang(code);
  api() && api().set_lang(code);
}

function setTheme(mode) {
  applyTheme(mode);
  api() && api().set_theme(mode);
}

async function send(patch) {
  if (!api()) return;
  S = await api().set_settings(patch);
  render();
}

async function call(name, ...args) {
  if (!api()) return;
  S = await api()[name](...args);
  render();
  schedule();
}

function value(v) {
  if (v === 'true') return true;
  if (v === 'false') return false;
  return v;
}

function renderSettings() {
  const s = S.settings;
  const busy = S.phase !== 'stopped';
  document.querySelectorAll('.seg[data-key]').forEach(seg => {
    seg.querySelectorAll('button').forEach(b => {
      b.classList.toggle('on', String(s[seg.dataset.key]) === b.dataset.v);
    });
  });
  document.querySelectorAll('input[data-key], select[data-key]').forEach(el => {
    if (document.activeElement !== el) el.value = s[el.dataset.key];
  });
  document.querySelectorAll('[data-show]').forEach(el => {
    const [k, v] = el.dataset.show.split(':');
    el.classList.toggle('hidden', String(s[k]) !== v);
  });
  $('cards').classList.toggle('locked', busy);

  const t = T();
  const gap = S.interval;
  $('rateHint').textContent = t.speed.gap(gapText(gap));
  $('intervalHint').textContent = t.speed.rateOf(ltr(num(1 / gap)));

  const hold = s.hotkey_mode === 'hold';
  $('hotkeyDesc').textContent = hold ? t.hotkey.descHold : t.hotkey.descToggle;
  const capHot = S.capture === 'hotkey';
  $('hotkeyBox').textContent = capHot ? t.hotkey.press : S.hotkey_name;
  $('hotkeyBox').classList.toggle('waiting', capHot);
  $('hotkeyBtn').textContent = capHot ? t.hotkey.cancel : t.hotkey.change;

  const keyboard = s.kind === 'keyboard';
  $('typeDesc').textContent = keyboard ? t.type.descKey : t.type.descMouse;
  const capKey = S.capture === 'key';
  $('keyBox').textContent = capKey ? t.type.press : S.key_name;
  $('keyBox').classList.toggle('waiting', capKey);
  $('keyBtn').textContent = capKey ? t.type.cancel : t.type.change;

  $('whereCard').classList.toggle('dim', keyboard);
  $('whereDesc').textContent = keyboard ? t.where.descKey : s.where === 'point' ? t.where.descPoint : t.where.descCursor;
  $('pickBtn').textContent = S.picking ? t.where.picking : t.where.pick;
  $('pickBtn').classList.toggle('waiting', S.picking);

  $('limitDesc').textContent = { off: t.limit.descOff, clicks: t.limit.descClicks, time: t.limit.descTime }[s.limit];

  const stops = t.safety.stops(ltr(S.hotkey_name));
  $('stops').innerHTML = stops.map(() => `<li>${svg('check')}<span></span></li>`).join('');
  $('stops').querySelectorAll('span').forEach((el, i) => { el.textContent = stops[i]; });
  $('stops2').innerHTML = $('stops').innerHTML;
}

function renderState() {
  const t = T();
  const phase = S.phase;
  const keys = S.settings.kind === 'keyboard';
  const label = t.state[phase];
  const sub = (keys ? t.state.subKeys : t.state.sub)(ltr(num(S.count, 0)), duration(S.elapsed));
  document.body.dataset.phase = phase;

  $('stateText').textContent = label;
  $('stateSub').textContent = phase === 'starting' ? t.state.startIn : S.blocked ? (keys ? t.state.blockedKeys : t.state.blocked) : phase === 'stopped' && S.reason && t.reasons[S.reason] ? `${sub} · ${t.reasons[S.reason]}` : sub;
  $('statePill').lastElementChild.textContent = label;
  $('statePill').className = `pill ${phase}`;
  $('stopHint').textContent = (S.settings.hotkey_mode === 'hold' ? t.stopHintHold : t.stopHint)(ltr(S.hotkey_name));

  const running = phase !== 'stopped';
  for (const id of ['go', 'miniGo']) {
    const b = $(id);
    b.className = `btn ${running ? 'danger' : 'primary'}${id === 'go' ? ' big' : ''}`;
    b.firstElementChild.innerHTML = svg(running ? 'stop' : 'play');
    b.lastElementChild.textContent = running ? t.go.stop : t.go.start;
  }

  const note = (S.notice && t.notices[S.notice]) || (phase === 'stopped' && t.notices[S.reason]);
  $('notice').classList.toggle('hidden', !note);
  if (note) $('notice').textContent = note;

  $('miniText').textContent = label;
  $('miniSub').textContent = sub;
  const s = S.settings;
  const miniSpeed = $('miniSpeed');
  if (document.activeElement !== miniSpeed) miniSpeed.value = s.mode === 'rate' ? s.rate : s.interval;
  miniSpeed.disabled = running;
  $('miniSpeedUnit').textContent = s.mode === 'rate'
    ? `${t.speed.per} ${t.units[s.rate_unit === 's' ? 'second' : 'minute']}`
    : t.units[s.interval_unit];
  const action = $('miniAction');
  const actionKey = [lang, s.kind, s.button, S.key_name, running].join('|');
  if (action.dataset.k !== actionKey) {
    action.dataset.k = actionKey;
    if (s.kind === 'keyboard') {
      action.innerHTML = `${svg('keyboard')}<b class="ltr-name"></b>`;
      action.querySelector('b').textContent = S.key_name;
    } else {
      const names = { left: t.type.left, middle: t.type.middle, right: t.type.right };
      action.innerHTML = `${svg('mouse')}<div class="seg small-seg"></div>`;
      const seg = action.querySelector('.seg');
      for (const b of ['left', 'middle', 'right']) {
        const el = document.createElement('button');
        el.textContent = names[b];
        el.className = s.button === b ? 'on' : '';
        el.disabled = running;
        el.addEventListener('click', () => send({ button: b }));
        seg.appendChild(el);
      }
    }
  }
  $('miniHotkey').textContent = S.hotkey_name;
  $('miniMode').textContent = s.hotkey_mode === 'hold' ? t.hotkey.hold : t.hotkey.toggle;
  $('miniPin').classList.toggle('on', S.on_top);
}

function renderAccounts() {
  const key = lang + JSON.stringify(S.links);
  if (key === accountsKey) return;
  accountsKey = key;
  const box = $('accounts');
  box.innerHTML = '';
  for (const link of S.links) {
    const card = document.createElement('div');
    card.className = 'account';
    card.innerHTML = `<div class="acc-icon ${link.id}">${svg(link.id)}</div><div class="info"><b></b><div class="muted small ltr-name"></div></div><button class="btn small">${svg('open')}<span></span></button>`;
    card.querySelector('b').textContent = T().acc.names[link.id];
    card.querySelector('.muted').textContent = link.handle || '';
    card.querySelector('button span').textContent = T().acc.open;
    card.querySelector('button').addEventListener('click', () => api().open_link(link.id));
    box.appendChild(card);
  }
}

function render() {
  if (!S) return;
  renderSettings();
  renderState();
  renderAccounts();
  $('version').textContent = T().set.version(S.version);
  $('full').classList.toggle('hidden', S.mini);
  $('mini').classList.toggle('hidden', !S.mini);
}

function schedule() {
  clearTimeout(timer);
  const fast = S && (S.phase !== 'stopped' || S.capture || S.picking);
  timer = setTimeout(tick, fast ? 120 : 400);
}

async function tick() {
  try {
    const first = !S;
    S = await api().state();
    if (first) {
      applyTheme(S.theme);
      applyLang(S.lang);
    } else {
      render();
    }
  } catch (e) {}
  schedule();
}

paintIcons(document);
media.addEventListener('change', () => applyTheme(theme));

document.querySelectorAll('#theme button, #themeRow button').forEach(b => b.addEventListener('click', () => setTheme(b.dataset.theme)));
document.querySelectorAll('#langRow button').forEach(b => b.addEventListener('click', () => setLang(b.dataset.lang)));
$('lang').addEventListener('click', () => setLang(lang === 'en' ? 'ar' : 'en'));

document.querySelectorAll('#nav button').forEach(b => b.addEventListener('click', () => {
  view = b.dataset.view;
  document.querySelectorAll('#nav button').forEach(x => x.classList.toggle('on', x === b));
  $('viewClicker').classList.toggle('hidden', view !== 'clicker');
  $('viewSettings').classList.toggle('hidden', view !== 'settings');
  $('viewAccounts').classList.toggle('hidden', view !== 'accounts');
}));

document.querySelectorAll('.seg[data-key]').forEach(seg => {
  seg.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    send({ [seg.dataset.key]: value(b.dataset.v) });
  }));
});

document.querySelectorAll('input[data-key], select[data-key]').forEach(el => {
  el.addEventListener('change', () => {
    if (el.tagName === 'INPUT' && el.value === '') { render(); return; }
    send({ [el.dataset.key]: el.tagName === 'INPUT' ? Number(el.value) : el.value });
  });
  if (el.tagName === 'INPUT') el.addEventListener('keydown', e => { if (e.key === 'Enter') el.blur(); });
});

$('miniSpeed').addEventListener('change', () => {
  const v = Number($('miniSpeed').value);
  if (!$('miniSpeed').value || !S) { render(); return; }
  send(S.settings.mode === 'rate' ? { rate: v } : { interval: v });
});
$('miniSpeed').addEventListener('keydown', e => { if (e.key === 'Enter') $('miniSpeed').blur(); });

function goClick() {
  if (!S) return;
  call(S.phase === 'stopped' ? 'start' : 'stop');
}

$('go').addEventListener('click', goClick);
$('miniGo').addEventListener('click', goClick);
$('hotkeyBtn').addEventListener('click', () => call(S.capture === 'hotkey' ? 'cancel_capture' : 'capture', 'hotkey'));
$('keyBtn').addEventListener('click', () => call(S.capture === 'key' ? 'cancel_capture' : 'capture', 'key'));
$('pickBtn').addEventListener('click', () => call(S.picking ? 'cancel_pick' : 'pick'));
$('toMini').addEventListener('click', () => call('set_mini', true));
$('toFull').addEventListener('click', () => call('set_mini', false));
$('miniPin').addEventListener('click', () => call('set_on_top', !S.on_top));

window.addEventListener('pywebviewready', tick);

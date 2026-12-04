/* Routing, events, dialogs, the knowledge map and celebrations. */
'use strict';
let R = null;                       // result of the exam that was just submitted
const $ = (s, root = document) => root.querySelector(s);
const view = $('#view'), rail = $('#rail'), layer = $('#layer'), toasts = $('#toasts');
const reduced = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- routing ---------- */
function route() {
  const [name = '', a = '', b = '', ...rest] = location.hash.replace(/^#\/?/, '').split('/').map(decodeURIComponent);
  return { name, a, b, c: rest.join('/') };
}
const navFor = { '': '#/', roadmap: '#/roadmap', module: '#/roadmap', assessments: '#/assessments', exam: '#/assessments', practice: '#/practice', interview: '#/interview', projects: '#/projects', project: '#/projects', achievements: '#/achievements', journal: '#/journal', data: '#/data' };
function render(keep) {
  const { name, a, b, c } = route();
  let html, title = '';
  const missing = () => `<div class="empty"><b>This page does not exist.</b><a class="btn" href="#/">Go to the dashboard</a></div>`;
  if (name === 'module' && MOD[a]) {
    if (c && TOPIC[c]) F.open.add('m' + MOD[a].subs[TOPIC[c].sub].id);
    else if (!MOD[a].subs.some(s => F.open.has('m' + s.id))) F.open.add('m' + (MOD[a].subs.find(s => { const x = subState(s); return x.reqDone < x.req; }) || MOD[a].subs[0]).id);
    html = viewModule(MOD[a], ['learn', 'practice', 'interview', 'overview'].includes(b) ? b : 'learn'); title = `Module ${a}: ${MOD[a].title}`;
  } else if (name === 'exam' && (MOD[a] || a === 'mix')) { html = viewExam(a); title = 'Exam'; }
  else if (name === 'practice' && a) { const p = PRACTICE[a]; if (p) { if (P.id !== a) Object.assign(P, { id: a, sol: false, text: '', diff: null, crit: new Set() }); html = viewPracticeItem(p); title = p.title; } else html = missing(); }
  else if (name === 'project' && PROJECT[a]) { html = viewProject(PROJECT[a]); title = `Project ${a}: ${PROJECT[a].title}`; }
  else { const pages = { '': [viewDashboard, ''], roadmap: [() => viewRoadmap(a), 'Roadmap'], assessments: [viewAssessments, 'Assessments'], practice: [viewPractice, 'Practice'], interview: [viewInterview, 'Interview'], projects: [viewProjects, 'Projects'], achievements: [viewAchievements, 'Achievements'], journal: [viewJournal, 'Journal'], data: [viewData, 'Data & settings'] }; const p = pages[name]; html = p ? p[0]() : missing(); title = p ? p[1] : 'Not found'; }
  const y = scrollY, focus = document.activeElement && document.activeElement.id;
  hideTip();
  view.innerHTML = (storageOk || name === 'data' ? '' : '<div class="note warn" style="margin-bottom:1.5rem"><b>Your progress is not being saved.</b> This browser blocks local storage for this page. <a href="#/data">What you can do</a></div>') + html;
  drawShell();
  document.title = (title ? title + ' · ' : '') + 'AI Engineer Roadmap 2027 — My Learning Journey';
  if (name === '') drawMap();
  if (keep) { scrollTo(0, y); if (focus) { const el = document.getElementById(focus); if (el && view.contains(el)) el.focus({ preventScroll: true }); } return; }
  const target = name === 'module' && c && TOPIC[c] ? document.getElementById('t-' + c) : name === 'roadmap' && a ? document.getElementById('stage-' + a) : null;
  if (target) { target.scrollIntoView({ block: 'start' }); if (target.classList.contains('topic')) { target.classList.add('hit'); setTimeout(() => target.classList.remove('hit'), 2200); } } else scrollTo(0, 0);
  if (name !== 'data' && (name === 'module' || name === 'project' || name === 'practice' && a)) { S.last = { hash: location.hash.slice(0, 200), t: Date.now() }; save(); }
}
const drawShell = () => { rail.innerHTML = shellHtml(navFor[route().name] || ''); const c = $('.tabbar [aria-current]'), bar = c && c.parentElement; if (c) bar.scrollLeft = c.offsetLeft - (bar.clientWidth - c.offsetWidth) / 2; };
addEventListener('hashchange', () => { if (route().name !== 'exam') R = null; closeDialog(); render(); if (!route().c) view.focus({ preventScroll: true }); });

/* ---------- saving, partial updates, celebration ---------- */
function commit(refresh) {
  const news = award();
  save();
  if (refresh) refresh();
  drawShell();
  if (news.length) celebrate(news);
}
function swap(id, html) { const el = document.getElementById(id); if (!el) return; const focus = document.activeElement && document.activeElement.id, t = document.createElement('template'); t.innerHTML = html; el.replaceWith(t.content.firstElementChild); if (focus) { const f = document.getElementById(focus); if (f) f.focus({ preventScroll: true }); } }
/** Redraw one topic and every number that depends on it, without touching the rest of the page. */
function refreshTopic(id) {
  const t = TOPIC[id], m = MOD[t.mod], s = m.subs[t.sub], el = document.getElementById('t-' + id);
  if (el) {
    const only = !el.querySelector('.checks');
    if (only) { const q = F.q.trim().toLowerCase(); const ids = [...el.querySelectorAll('[data-act="micro"]')].map(i => MICRO[i.dataset.id]); swap('t-' + id, topicCard(t, { only: ids, words: q.split(/\s+/).filter(Boolean), where: `${m.id} ${m.short} › ${s.title}` })); } else swap('t-' + id, topicCard(t));
  }
  const ss = subState(s), st = modState(m), set = (sel, html) => { const c = view.querySelector(sel); if (c) c.innerHTML = html; };
  set(`[data-msub="${CSS.escape(s.id)}"] > summary .count`, `${ss.done}/${ss.n} ${bar(ss.done / ss.n)}`);
  set(`[data-sub="${CSS.escape(s.id)}"] > summary .count`, `${ss.done}/${ss.n} ${bar(ss.done / ss.n)}`);
  set(`[data-mod="${m.id}"] > summary .count`, `${st.done}/${st.n} ${bar(st.done / st.n)} <b>${st.pct}%</b>`);
  const c = $('#criteria'); if (c) c.innerHTML = criteriaHtml(m);
}
function toast(text, action, fn) {
  const el = document.createElement('div'); el.className = 'toast'; el.innerHTML = `<span>${text}</span>`;
  if (action) { const b = document.createElement('button'); b.textContent = action; b.onclick = () => { el.remove(); fn(); }; el.append(b); }
  toasts.append(el); while (toasts.children.length > 3) toasts.firstChild.remove();
  setTimeout(() => el.remove(), action ? 8000 : 4500);
}

/* ---------- dialogs ---------- */
let queue = [];
const closeDialog = () => { const d = $('dialog[open]', layer); if (d) d.close(); };
function dialog(html, cls = '') {
  layer.innerHTML = `<dialog class="${cls}" aria-labelledby="dlg-title"><div class="${cls === 'palette' ? '' : 'dlg'}">${html}</div></dialog>`;
  const d = $('dialog', layer);
  d.addEventListener('click', e => { if (e.target === d) d.close(); });
  d.showModal(); return d;
}
function ask(title, text, yes, fn, word) {
  const d = dialog(`<h2 id="dlg-title">${title}</h2><p>${text}</p>${word ? `<label class="field">Type ${word} to confirm<input type="text" id="confirm-word" autocomplete="off"></label>` : ''}<div class="row" style="justify-content:flex-end"><button class="btn" data-x="no" ${word ? '' : 'autofocus'}>Cancel</button><button class="btn ${word ? 'danger' : 'primary'}" data-x="yes" ${word ? 'disabled' : ''}>${yes}</button></div>`);
  const input = $('#confirm-word', d), ok = $('[data-x="yes"]', d);
  if (input) input.addEventListener('input', () => { ok.disabled = input.value.trim().toUpperCase() !== word; });
  $('[data-x="no"]', d).onclick = () => d.close(); ok.onclick = () => { d.close(); fn(); };
}
const CHEERS = ['That was earned, not clicked.', 'Evidence first, celebration second. Well done.', 'Now explain it to someone else.', 'One more thing that you can show instead of claim.'];
function celebrate(news) {
  queue.push(...news.filter(n => n.type !== 'milestone'));
  news.filter(n => n.type === 'milestone').forEach(n => toast(`<b>${n.item}% of the roadmap.</b> ${n.item === 100 ? 'Everything is complete.' : 'Keep the pace that you can keep.'}`));
  if (!$('dialog[open]', layer)) showNext();
}
function showNext() {
  const n = queue.shift(); if (!n) return;
  const x = n.item, cheer = CHEERS[Math.floor(Math.random() * CHEERS.length)];
  const [art, kicker, name, text, href, cta] = {
    achievement: () => [badge(x, true), 'Achievement unlocked', x.name, x.desc, '#/achievements', 'See all achievements'],
    module: () => [trophy(String(+x.id), true, `Trophy for Module ${x.id}`), `Module ${x.id} completed`, x.title, x.milestone, '#/achievements', 'See all trophies'],
    project: () => [trophy('P' + (+x.id), true, `Project ${x.id}`), `Project ${x.id} completed`, x.title, 'Add it to your portfolio with its result, its limits and one decision that you can defend.', '#/projects', 'Back to the projects'],
  }[n.type]();
  const d = dialog(`${art}<span class="eyebrow" style="color:var(--gold)">${kicker}</span><h2 id="dlg-title" style="font-size:1.7rem">${esc(name)}</h2><p class="muted">${inl(text)}</p><p class="fine">${cheer}</p><div class="row" style="justify-content:center"><button class="btn primary" data-x="ok" autofocus>${queue.length ? `Next (${queue.length})` : 'Continue'}</button><a class="btn quiet" href="${href}">${cta}</a></div>`, 'party');
  $('[data-x="ok"]', d).onclick = () => d.close();
  d.addEventListener('close', () => setTimeout(showNext, 150), { once: true });
  confetti(d);
}
/* Small eight-pointed stars, drawn inside the open dialog so that they appear above its backdrop. */
function confetti(host) {
  if (reduced()) return;
  const c = document.createElement('canvas'); c.id = 'confetti'; host.append(c);
  const g = c.getContext('2d'), w = c.width = innerWidth, h = c.height = innerHeight, colors = ['#e9b44c', '#3cb7a4', '#0f7c6e', '#f4d38a', '#e07a5a'];
  const p = Array.from({ length: 90 }, () => ({ x: w / 2, y: h * .42, vx: (Math.random() - .5) * 15, vy: -Math.random() * 13 - 3, r: 3 + Math.random() * 6, a: Math.random() * 6, s: (Math.random() - .5) * .25, c: colors[Math.floor(Math.random() * 5)] }));
  const start = performance.now();
  (function frame(now) {
    const t = now - start; if (t > 2400 || !c.isConnected) { c.remove(); return; }
    g.clearRect(0, 0, w, h); g.globalAlpha = Math.max(0, 1 - Math.max(0, t - 1500) / 900);
    for (const q of p) { q.x += q.vx; q.y += q.vy; q.vy += .32; q.vx *= .985; q.a += q.s; g.save(); g.translate(q.x, q.y); g.rotate(q.a); g.fillStyle = q.c; for (let k = 0; k < 2; k++) { g.fillRect(-q.r / 2, -q.r / 2, q.r, q.r); g.rotate(Math.PI / 4); } g.restore(); }
    requestAnimationFrame(frame);
  })(start);
}

/* ---------- knowledge map ---------- */
let cells = [];
function drawMap() {
  const canvas = $('#map'); if (!canvas) return;
  const W = canvas.clientWidth, dpr = devicePixelRatio || 1, small = W < 620, size = small ? 4 : W < 900 ? 6 : 7, gap = small ? 4 : 9, box = size - 1;
  if (!W) return;
  const groups = MODS.map(m => m.subs.flatMap(s => s.topics.flatMap(t => t.micro)));
  let rows = 14; const width = r => groups.reduce((a, g) => a + Math.ceil(g.length / r) * size, 0) + gap * (groups.length - 1);
  while (width(rows) > W && rows < 160) rows++;
  const spread = Math.max(0, (W - width(rows)) / (groups.length - 1)), H = rows * size + 22;
  canvas.style.height = H + 'px'; canvas.width = W * dpr; canvas.height = H * dpr;
  const g = canvas.getContext('2d'), css = getComputedStyle(document.documentElement), col = n => css.getPropertyValue(n).trim();
  const C = { todo: col('--cell'), soft: col('--cell-soft'), line: col('--line-strong'), learned: col('--teal-mid'), valid: col('--teal'), rev: col('--coral-fill'), ink: col('--ink-2') };
  const validated = {}; Object.values(TOPIC).forEach(t => { validated[t.id] = t.checks.every(c => S.valid[c.id]); });
  g.scale(dpr, dpr); g.font = `500 11px ${col('--body')}`; g.textBaseline = 'alphabetic';
  cells = []; let x = 0;
  groups.forEach((list, mi) => {
    const cols = Math.ceil(list.length / rows);
    list.forEach((k, i) => {
      const cx = x + Math.floor(i / rows) * size, cy = i % rows * size, done = S.done[k.id];
      g.fillStyle = S.rev[k.topic] && done ? C.rev : done ? (validated[k.topic] ? C.valid : C.learned) : k.req ? C.todo : C.soft;
      g.fillRect(cx, cy, box, box);
      if (S.rev[k.topic] && !done) { g.strokeStyle = C.rev; g.strokeRect(cx + .5, cy + .5, box - 1, box - 1); }
      cells.push([cx, cy, k]);
    });
    if (!small || mi % 2 === 0) { g.fillStyle = C.ink; g.fillText(MODS[mi].id, x, rows * size + 15); }
    x += cols * size + gap + spread;
  });
  canvas._size = size;
}
const hitCell = e => { const c = $('#map'); if (!c) return null; const r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, s = c._size; const f = cells.find(([a, b]) => x >= a && x < a + s && y >= b && y < b + s); return f && f[2]; };
const hideTip = () => { const t = $('.tip'); if (t) t.remove(); };
function showTip(text, e) { let t = $('.tip'); if (!t) { t = document.createElement('div'); t.className = 'tip'; document.body.append(t); } t.innerHTML = text; const w = t.offsetWidth, h = t.offsetHeight; t.style.left = clamp(e.clientX - w / 2, 8, innerWidth - w - 8) + 'px'; t.style.top = (e.clientY - h - 14 < 4 ? e.clientY + 18 : e.clientY - h - 14) + 'px'; }
addEventListener('pointermove', e => {
  if (e.target.id === 'map') { const k = hitCell(e); if (k) { const t = TOPIC[k.topic]; showTip(`<b>${inl(k.t)}</b><br>${t.mod} ${esc(MOD[t.mod].short)} › ${esc(t.title)}<br>${DB.labels[k.l]} · ${S.done[k.id] ? 'learned on ' + dateFmt(S.done[k.id]) : 'to learn'}`, e); } else hideTip(); } else if (e.target.dataset && e.target.dataset.tip) showTip(esc(e.target.dataset.tip), e); else hideTip();
});
let resizeTimer; addEventListener('resize', () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(drawMap, 120); });

/* ---------- search ---------- */
const INDEX = [];
for (const m of MODS) {
  INDEX.push([`Module ${m.id}: ${m.title}`, 'Module', `#/module/${m.id}`, 3]);
  for (const s of m.subs) for (const t of s.topics) { INDEX.push([t.title, `${m.id} ${m.short} › ${s.title}`, `#/module/${m.id}/learn/${t.id}`, 2]); for (const k of t.micro) INDEX.push([k.t, `${m.id} ${m.short} › ${t.title}`, `#/module/${m.id}/learn/${t.id}`, 1]); }
  for (const p of m.practice) INDEX.push([p.title, `${KINDS[p.kind]}, Module ${m.id}`, `#/practice/${p.id}`, 1.5]);
}
DB.projects.forEach(p => INDEX.push([`Project ${p.id}: ${p.title}`, KIND[p.kind], `#/project/${p.id}`, 3]));
NAV.forEach(([h, , t]) => INDEX.push([t, 'Page', h, 2.5]));
INDEX.forEach(x => x.push(x[0].toLowerCase(), (x[0] + ' ' + x[1]).toLowerCase()));
function palette() {
  const d = dialog(`<h2 id="dlg-title" hidden>Search</h2><input type="search" id="pal" placeholder="Search topics, exercises, projects and pages" aria-label="Search" autocomplete="off" autofocus><div class="results" id="pal-list" role="listbox" aria-label="Results"></div>`, 'palette');
  const input = $('#pal', d), list = $('#pal-list', d); let at = 0;
  const paint = () => {
    const q = input.value.trim().toLowerCase(), words = q.split(/\s+/).filter(Boolean);
    const found = !q ? NAV.map(([h, , t]) => [t, 'Page', h]) : INDEX.filter(x => words.every(w => x[5].includes(w))).map(x => [x, x[3] + (x[4] === q ? 5 : x[4].startsWith(q) ? 3 : x[4].includes(q) ? 2 : 0) - x[4].length / 400]).sort((a, b) => b[1] - a[1]).slice(0, 40).map(x => x[0]);
    at = clamp(at, 0, Math.max(0, found.length - 1));
    list.innerHTML = found.map((x, i) => `<a href="${x[2]}" role="option" aria-selected="${i === at}"><span>${hl(inl(x[0]), words)}</span><small>${esc(x[1])}</small></a>`).join('') || '<p class="muted" style="padding:1rem">Nothing found. Try a shorter word.</p>';
    const sel = $('[aria-selected="true"]', list); if (sel) sel.scrollIntoView({ block: 'nearest' });
  };
  input.addEventListener('input', () => { at = 0; paint(); });
  input.addEventListener('keydown', e => { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); at += e.key === 'ArrowDown' ? 1 : -1; paint(); } else if (e.key === 'Enter') { const a = $('[aria-selected="true"]', list); if (a) { e.preventDefault(); d.close(); location.hash = a.getAttribute('href'); } } });
  list.addEventListener('click', e => { if (e.target.closest('a')) d.close(); });
  paint();
}

/* ---------- files ---------- */
function download(name, text, type = 'application/json') { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); }
let importMode = 'merge';
function importText(text) {
  let data;
  try { data = parseImport(text); } catch (e) { toast(`<b>Import failed.</b> ${esc(e.message)}`); return; }
  const n = Object.keys(data.state.done).length, when = data.exported ? ` from ${dateFmt(Date.parse(data.exported))}` : '';
  const finish = (state, reason) => { snapshot(reason); S = state; applyTheme(); award(); save(); render(); toast(`Done. ${plural(Object.keys(S.done).length, 'learning point')} recorded.`, 'Undo', () => { S = clean(snapshots()[0].state); applyTheme(); save(); render(); }); };
  if (importMode === 'merge') ask('Merge this progress?', `The file${when} contains ${plural(n, 'learned point')}. They are added to your current progress.`, 'Merge', () => finish(mergeState(S, data.state), 'before an import'));
  else ask('Replace your current progress?', `The file${when} contains ${plural(n, 'learned point')}. Your current progress (${plural(Object.keys(S.done).length, 'learned point')}) is replaced. A restore point is saved first.`, 'Replace', () => finish(data.state, 'before a restore'));
}
function applyTheme() { if (S.settings.theme === 'system') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = S.settings.theme; drawMap(); }

/* ---------- actions ---------- */
const ACT = {
  palette, theme() { S.settings.theme = { system: 'light', light: 'dark', dark: 'system' }[S.settings.theme]; applyTheme(); save(); drawShell(); const b = $('[data-act="theme"]'); if (b) b.focus(); if (route().name === 'data') render(true); },
  micro(el) { setDone(el.dataset.id, el.checked); commit(() => refreshTopic(MICRO[el.dataset.id].topic)); },
  valid(el) { setValid(el.dataset.id, el.checked); commit(() => refreshTopic(el.dataset.id.split('#')[0])); },
  answer(el) { const id = el.dataset.id; UI.ans.has(id) ? UI.ans.delete(id) : UI.ans.add(id); refreshTopic(id.split('#')[0]); },
  note(el) { const id = el.dataset.id; UI.note.has(id) ? UI.note.delete(id) : UI.note.add(id); refreshTopic(id); if (UI.note.has(id)) { const t = document.getElementById('n-' + id); if (t) t.focus(); } },
  revise(el) { const id = el.dataset.id, on = !S.rev[id]; setRevision(id, on); commit(() => refreshTopic(id)); toast(on ? 'Marked for revision. You find it on the dashboard and in the roadmap filter.' : 'Revision recorded.'); },
  'topic-all'(el) { const t = TOPIC[el.dataset.id], ids = t.micro.filter(k => !S.done[k.id]).map(k => k.id); ids.forEach(id => setDone(id, true)); commit(() => refreshTopic(t.id)); toast(`${plural(ids.length, 'point')} marked as learned. The validation tasks are still yours.`, 'Undo', () => { ids.forEach(id => setDone(id, false)); commit(() => refreshTopic(t.id)); }); },
  filter(el) { F[el.dataset.name] = el.dataset.value; if (el.dataset.name === 'iRate') F.iPos = 0; if (el.dataset.name === 'status') { paintTree(); view.querySelectorAll('[data-name="status"]').forEach(b => b.setAttribute('aria-pressed', b === el)); } else render(true); },
  'tree-open'() { MODS.forEach(m => F.open.add(m.id)); paintTree(); }, 'tree-close'() { F.open.clear(); paintTree(); },
  'tree-reset'() { F.q = ''; F.status = F.label = 'all'; render(true); },
  'exam-start'(el) { R = null; S.draft = drawExam(el.dataset.id); save(); const h = `#/exam/${el.dataset.id}`; if (location.hash === h) { render(); } else location.hash = h; },
  'exam-go'(el) { const to = +el.dataset.to; if (to >= 0 && to < S.draft.items.length) { S.draft.at = to; save(); render(true); scrollTo(0, 0); } },
  pick(el) { const it = S.draft.items[S.draft.at], i = +el.dataset.i; it.pick = el.type === 'radio' ? [i] : el.checked ? [...new Set([...it.pick, i])] : it.pick.filter(x => x !== i); save(); render(true); },
  'exam-submit'() { const open = S.draft.items.filter(i => !i.pick.length).length, go = () => { R = submitExam(); commit(); render(); }; if (open) ask('Submit with open questions?', `${plural(open, 'question is', 'questions are')} not answered and will count as wrong.`, 'Submit', go); else go(); },
  'exam-quit'() { ask('Discard this exam?', 'Your answers are deleted. Nothing is recorded.', 'Discard', () => { S.draft = null; save(); render(); }); },
  'exam-flag'() { let n = 0; R.items.filter(i => !isRight(i)).forEach(i => { const q = QUESTION[i.q]; MOD[q.mod].subs[q.s - 1].topics.forEach(t => { if (!S.rev[t.id]) { setRevision(t.id, true); n++; } }); }); commit(); toast(n ? `${plural(n, 'topic')} marked for revision.` : 'These topics are already marked.'); },
  compare() { P.text = $('#cmp').value; P.diff = P.text; if (!P.text.trim()) { toast('Paste or type your output first.'); return; } $('#diff').innerHTML = diffHtml(PRACTICE[P.id]); },
  solution() { P.text = $('#cmp') ? $('#cmp').value : ''; P.sol = !P.sol; render(true); },
  crit(el) { P.text = $('#cmp') ? $('#cmp').value : ''; const i = +el.dataset.i; el.checked ? P.crit.add(i) : P.crit.delete(i); render(true); },
  'practice-done'(el) { setPractice(el.dataset.id, true); commit(() => render(true)); toast('Exercise completed.'); }, 'practice-undo'(el) { setPractice(el.dataset.id, false); P.crit = new Set(); commit(() => render(true)); },
  'iv-open'(el) { const id = el.dataset.id; UI.ans.has(id) ? UI.ans.delete(id) : UI.ans.add(id); redrawIv(id); }, 'iv-rate'(el) { rateInterview(el.dataset.id, +el.dataset.v); commit(() => { redrawIv(el.dataset.id); const c = $('#criteria'); if (c) c.innerHTML = criteriaHtml(MOD[route().a]); }); },
  'iv-move'(el) { const n = ivList().length; F.iPos = (F.iPos + +el.dataset.by + n) % n; render(true); }, 'iv-random'() { F.iPos = Math.floor(Math.random() * ivList().length); render(true); },
  'proj-check'(el) { const p = projSaved(el.dataset.id), i = el.dataset.i; if (el.checked) p.c[i] = Date.now(); else delete p.c[i]; log('c', el.checked ? 1 : -1); commit(() => redrawProject(el.dataset.id)); },
  'journal-cancel'() { J.edit = ''; render(); }, 'journal-edit'(el) { J.edit = el.dataset.id; render(); $('#journal-text').focus(); },
  'journal-week'() { const t = $('#journal-text'); t.value = (t.value ? t.value + '\n\n' : '') + REFLECT; t.focus(); },
  'journal-delete'(el) { const e = S.journal.find(x => x.id === el.dataset.id); S.journal = S.journal.filter(x => x !== e); save(); render(true); toast('Entry deleted.', 'Undo', () => { S.journal.push(e); S.journal.sort((a, b) => b.t - a.t); save(); render(true); }); },
  'journal-export'() { download(`learning-journal-${dayKey()}.md`, '# Learning journal\n\n' + [...S.journal].reverse().map(e => `## ${e.title || dateFmt(e.t, true)}\n\n*${dateFmt(e.t, true)}${e.mod ? `, Module ${e.mod} ${MOD[e.mod].title}` : ''}*\n\n${e.text}\n`).join('\n'), 'text/markdown'); },
  'export-full'() { download(`deenlution-backup-${dayKey()}.json`, JSON.stringify(exportData(true), null, 1)); toast('Backup saved to your downloads.'); }, 'export-progress'() { download(`deenlution-progress-${dayKey()}.json`, JSON.stringify(exportData(false), null, 1)); toast('Progress exported without notes and journal.'); },
  'import-merge'() { importMode = 'merge'; $('#file').click(); }, 'import-replace'() { importMode = 'replace'; $('#file').click(); },
  snap(el) { const s = snapshots()[+el.dataset.i]; ask('Return to this state?', `Your progress returns to ${new Date(s.t).toLocaleString()}. The current state is kept as a restore point.`, 'Return', () => { snapshot('before returning to a restore point'); S = clean(s.state); applyTheme(); save(); render(); toast('Earlier state restored.'); }); },
  reset() { ask('Reset all progress?', 'This deletes all progress, notes, results, achievements and journal entries in this browser. One restore point is kept on the settings page.', 'Delete everything', () => { snapshot('before a reset'); const keep = S.settings; S = blank(); S.settings = keep; J.edit = ''; R = null; save(); render(); toast('All progress was reset.', 'Undo', () => { S = clean(snapshots()[0].state); save(); render(); }); }, 'RESET'); },
  copy(el) { const code = el.parentElement.querySelector('code').textContent, done = () => { el.textContent = 'Copied'; setTimeout(() => { el.textContent = 'Copy'; }, 1500); }; const fallback = () => { const t = document.createElement('textarea'); t.value = code; document.body.append(t); t.select(); document.execCommand('copy'); t.remove(); done(); }; navigator.clipboard && isSecureContext ? navigator.clipboard.writeText(code).then(done, fallback) : fallback(); },
};
const projSaved = id => S.projects[id] ||= { c: {}, r: {}, note: '', done: 0, start: Date.now() };
const redrawProject = id => { const focus = document.activeElement && document.activeElement.id; $('#project-side').innerHTML = projectSide(PROJECT[id]); if (focus) { const f = document.getElementById(focus); if (f) f.focus({ preventScroll: true }); } };
const redrawIv = id => { const q = MODS.flatMap(m => m.interview).find(x => x.id === id); swap('iv-' + id, ivCard(q, { where: route().name === 'interview' })); };
const paintTree = () => { $('#tree').innerHTML = treeHtml(); };

document.addEventListener('click', e => {
  if (e.target.id === 'map') { const k = hitCell(e); if (k) location.hash = `#/module/${TOPIC[k.topic].mod}/learn/${k.topic}`; return; }
  const el = e.target.closest('[data-act]'); if (!el || el.matches('input')) return;
  const f = ACT[el.dataset.act]; if (f) f(el);
});
document.addEventListener('change', e => {
  const el = e.target;
  if (el.matches('input[data-act]')) { ACT[el.dataset.act](el); return; }
  if (el.dataset.select) { F[el.dataset.select] = el.value; F.iPos = 0; render(true); return; }
  if (el.id === 'tree-label') { F.label = el.value; paintTree(); return; }
  if (el.dataset.rubric) { const p = projSaved(el.dataset.id); if (el.value === '') delete p.r[el.dataset.rubric]; else p.r[el.dataset.rubric] = +el.value; commit(() => redrawProject(el.dataset.id)); return; }
  if (el.dataset.setting) { const k = el.dataset.setting; S.settings[k] = k === 'theme' ? el.value : k === 'pass' ? clamp(Math.round(+el.value || 80), 50, 100) : +el.value; applyTheme(); commit(() => render(true)); toast('Setting saved.'); return; }
  if (el.id === 'file' && el.files[0]) { const r = new FileReader(); r.onload = () => importText(String(r.result)); r.onerror = () => toast('The file could not be read.'); r.readAsText(el.files[0]); el.value = ''; }
});
let noteTimer, treeTimer;
document.addEventListener('input', e => {
  const el = e.target;
  if (el.dataset.note) { const v = el.value; if (v.trim()) S.notes[el.dataset.note] = v.slice(0, 20000); else delete S.notes[el.dataset.note]; clearTimeout(noteTimer); noteTimer = setTimeout(() => commit(), 600); } else if (el.dataset.projnote) { projSaved(el.dataset.projnote).note = el.value.slice(0, 20000); clearTimeout(noteTimer); noteTimer = setTimeout(() => commit(), 600); } else if (el.id === 'tree-q') { F.q = el.value; clearTimeout(treeTimer); treeTimer = setTimeout(paintTree, 140); } else if (el.id === 'cmp') P.text = el.value;
});
document.addEventListener('submit', e => {
  if (e.target.dataset.form !== 'journal') return;
  e.preventDefault();
  const d = new FormData(e.target), text = String(d.get('text')).trim(); if (!text) return;
  const old = S.journal.find(x => x.id === J.edit), entry = { title: String(d.get('title')).trim(), text, mod: String(d.get('mod')) };
  if (old) Object.assign(old, entry); else { S.journal.unshift({ id: String(Date.now()), t: Date.now(), ...entry }); log('j'); }
  J.edit = ''; commit(() => render()); toast(old ? 'Changes saved.' : 'Entry saved.');
});
/* Modules and submodules create their content only when they are opened. */
view.addEventListener('toggle', e => {
  const el = e.target; if (el.tagName !== 'DETAILS') return;
  const id = el.dataset.mod || el.dataset.sub || (el.dataset.msub && 'm' + el.dataset.msub); if (!id) return;
  if (el.open) F.open.add(id); else { F.open.delete(id); return; }
  const inner = $(':scope > .inner', el);
  if (el.dataset.mod && !inner.children.length) inner.innerHTML = treeModule(MOD[el.dataset.mod]);
  else if ((el.dataset.sub || el.dataset.msub) && !$('.topic', inner)) { const sid = el.dataset.sub || el.dataset.msub; inner.insertAdjacentHTML('beforeend', MOD[sid.slice(0, 2)].subs.find(s => s.id === sid).topics.map(t => topicCard(t)).join('')); }
}, true);
document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); if (!$('dialog[open]', layer)) palette(); return; }
  if (e.key === '/' && !e.target.closest('input,textarea,select') && !$('dialog[open]', layer)) { e.preventDefault(); palette(); return; }
  if (route().name === 'exam' && S.draft && !R && !$('dialog[open]', layer) && !e.ctrlKey && !e.metaKey && !e.altKey) {
    if (/^[1-4]$/.test(e.key)) { const o = document.getElementById('opt-' + (e.key - 1)); if (o) { o.focus(); o.click(); } } else if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); ACT['exam-go']({ dataset: { to: S.draft.at + (e.key === 'ArrowRight' ? 1 : -1) } }); }
  }
});
/* Another tab changed the progress: take over its state, so that the two do not overwrite each other. */
addEventListener('storage', e => { if (e.key === KEY && e.newValue) { S = readStore(); applyTheme(); render(true); } });
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', drawMap);

applyTheme();
render();
if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawMap);

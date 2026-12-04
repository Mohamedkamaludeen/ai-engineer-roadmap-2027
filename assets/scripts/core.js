/* Data, saved progress and all rules about completion and achievements. No DOM code here. */
'use strict';
const DB = JSON.parse(document.getElementById('data').textContent);
const KEY = 'deenlution.roadmap.v1';
const SNAP_KEY = KEY + '.snapshots';
const REQUIRED = { C: 1, I: 1, P: 1 };
const DIFF = { b: 'Beginner', i: 'Intermediate', a: 'Advanced' };
const KINDS = { code: 'Coding challenge', debug: 'Debugging exercise', predict: 'Output prediction', scenario: 'Scenario', design: 'Design decision', implement: 'Implementation task' };
const RATINGS = ['Not yet', 'Shaky', 'Confident'];

/* ---------- indexes ---------- */
const MODS = DB.modules, MOD = {}, TOPIC = {}, MICRO = {}, PRACTICE = {}, PROJECT = {}, QUESTION = {};
const ALL_MICRO = [];
for (const m of MODS) {
  MOD[m.id] = m;
  m.subs.forEach((s, si) => s.topics.forEach(t => {
    t.mod = m.id; t.sub = si; TOPIC[t.id] = t;
    t.micro.forEach(k => { k.topic = t.id; k.req = !!REQUIRED[k.l]; MICRO[k.id] = k; ALL_MICRO.push(k); });
  }));
  m.practice.forEach(p => { p.mod = m.id; PRACTICE[p.id] = p; });
  m.mcq.forEach(q => { q.mod = m.id; QUESTION[q.id] = q; });
  m.interview.forEach(q => { q.mod = m.id; });
}
DB.projects.forEach(p => { PROJECT[p.id] = p; });
const STAGE = Object.fromEntries(DB.path.stages.map(s => [s.id, s]));

/* ---------- saved state ---------- */
const blank = () => ({
  v: 1, created: Date.now(), done: {}, valid: {}, rev: {}, revised: 0, notes: {}, exams: {}, practice: {}, interview: {}, projects: {},
  ach: {}, mods: {}, miles: {}, journal: [], days: {}, last: null, draft: null,
  settings: { theme: 'system', pass: 80, examSize: 15 },
});
let S = blank();
let storageOk = true;

const isObj = x => x && typeof x === 'object' && !Array.isArray(x);
/** Accept only known fields with the right shape, so that a damaged or foreign file cannot break the app. */
function clean(raw) {
  const out = blank();
  if (!isObj(raw)) return out;
  const times = (src, known) => Object.fromEntries(Object.entries(isObj(src) ? src : {}).filter(([k, v]) => (!known || k in known) && Number.isFinite(v)));
  const checks = {}; Object.values(TOPIC).forEach(t => t.checks.forEach(c => { checks[c.id] = 1; }));
  const questions = {}; MODS.forEach(m => m.interview.forEach(q => { questions[q.id] = 1; }));
  out.created = Number.isFinite(raw.created) ? raw.created : out.created;
  out.done = times(raw.done, MICRO); out.valid = times(raw.valid, checks); out.rev = times(raw.rev, TOPIC);
  out.practice = times(raw.practice, PRACTICE); out.interview = times(raw.interview, questions);
  out.ach = times(raw.ach, Object.fromEntries(DB.achievements.map(a => [a.id, 1]))); out.mods = times(raw.mods, MOD); out.miles = times(raw.miles);
  out.revised = Number.isFinite(raw.revised) ? raw.revised : 0;
  for (const [k, v] of Object.entries(isObj(raw.notes) ? raw.notes : {})) if (k in TOPIC && typeof v === 'string' && v.trim()) out.notes[k] = v.slice(0, 20000);
  for (const [k, list] of Object.entries(isObj(raw.exams) ? raw.exams : {})) if ((k in MOD || k === 'mix') && Array.isArray(list))
    out.exams[k] = list.filter(a => isObj(a) && Number.isFinite(a.t) && Number.isFinite(a.score)).map(a => ({ t: a.t, score: a.score, n: +a.n || 0, limit: +a.limit || 80, pass: !!a.pass, wrong: Array.isArray(a.wrong) ? a.wrong.filter(q => q in QUESTION) : [] }));
  for (const [k, p] of Object.entries(isObj(raw.projects) ? raw.projects : {})) if (k in PROJECT && isObj(p))
    out.projects[k] = { c: times(p.c), r: times(p.r), note: typeof p.note === 'string' ? p.note.slice(0, 20000) : '', done: Number.isFinite(p.done) ? p.done : 0, start: Number.isFinite(p.start) ? p.start : 0 };
  out.journal = (Array.isArray(raw.journal) ? raw.journal : []).filter(e => isObj(e) && Number.isFinite(e.t) && typeof e.text === 'string').map(e => ({ id: String(e.id || e.t), t: e.t, title: String(e.title || '').slice(0, 200), text: e.text.slice(0, 50000), mod: e.mod in MOD ? e.mod : '' }));
  for (const [d, v] of Object.entries(isObj(raw.days) ? raw.days : {})) if (/^\d{4}-\d\d-\d\d$/.test(d) && isObj(v)) out.days[d] = times(v);
  if (isObj(raw.last) && typeof raw.last.hash === 'string' && /^#\/[\w./-]*$/.test(raw.last.hash)) out.last = { hash: raw.last.hash, t: +raw.last.t || 0 };
  if (isObj(raw.draft) && Array.isArray(raw.draft.items)) {
    const items = raw.draft.items.filter(i => isObj(i) && i.q in QUESTION && Array.isArray(i.order) && i.order.length === 4 && [...i.order].sort().join() === '0,1,2,3').map(i => ({ q: i.q, order: i.order, pick: (Array.isArray(i.pick) ? i.pick : []).filter(p => p >= 0 && p < 4) }));
    if (items.length && (raw.draft.mod in MOD || raw.draft.mod === 'mix')) out.draft = { mod: raw.draft.mod, items, at: Math.min(Math.max(0, +raw.draft.at || 0), items.length - 1) };
  }
  const s = isObj(raw.settings) ? raw.settings : {};
  out.settings = { theme: ['system', 'light', 'dark'].includes(s.theme) ? s.theme : 'system', pass: clamp(Math.round(+s.pass || 80), 50, 100), examSize: [10, 15, 99].includes(+s.examSize) ? +s.examSize : 15 };
  return out;
}
const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));

function readStore() {
  try { const text = localStorage.getItem(KEY); return text ? clean(JSON.parse(text)) : blank(); } catch (e) { storageOk = !(e && e.name === 'SecurityError'); return blank(); }
}
function save() {
  try { localStorage.setItem(KEY, JSON.stringify(S)); storageOk = true; } catch (e) { storageOk = false; }
  return storageOk;
}
/* Up to five automatic restore points, written before an import, a restore or a reset. */
function snapshots() { try { const x = JSON.parse(localStorage.getItem(SNAP_KEY) || '[]'); return Array.isArray(x) ? x : []; } catch (e) { return []; } }
function snapshot(reason) {
  const list = [{ t: Date.now(), reason, state: S }, ...snapshots()].slice(0, 5);
  while (list.length) { try { localStorage.setItem(SNAP_KEY, JSON.stringify(list)); return true; } catch (e) { list.pop(); } }
  return false;
}

/* ---------- activity ---------- */
const dayKey = (t = Date.now()) => { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
/** kinds: m learning point, v validation, e exam, p practice, i interview, c project checklist, j journal */
function log(kind, n = 1) { const d = S.days[dayKey()] ||= {}; d[kind] = Math.max(0, (d[kind] || 0) + n); }
const meaningful = d => !!d && ((d.v || 0) + (d.e || 0) + (d.p || 0) + (d.c || 0) + (d.j || 0) > 0 || (d.m || 0) >= 5 || (d.i || 0) >= 3);
const activeDays = () => Object.values(S.days).filter(meaningful).length;
function streak() {
  const t = new Date(); t.setHours(12, 0, 0, 0);
  if (!meaningful(S.days[dayKey(t)])) t.setDate(t.getDate() - 1);
  let n = 0;
  while (meaningful(S.days[dayKey(t)])) { n++; t.setDate(t.getDate() - 1); }
  return n;
}

/* ---------- completion rules ---------- */
const ratio = (a, b) => b ? Math.min(1, a / b) : 1;
function topicState(t) {
  const done = t.micro.filter(k => S.done[k.id]).length, valid = t.checks.filter(c => S.valid[c.id]).length;
  return { done, n: t.micro.length, valid, checks: t.checks.length, learned: done === t.micro.length, validated: valid === t.checks.length, rev: !!S.rev[t.id] };
}
function subState(s) {
  let done = 0, n = 0, req = 0, reqDone = 0;
  for (const t of s.topics) for (const k of t.micro) { const d = !!S.done[k.id]; n++; done += d; if (k.req) { req++; reqDone += d; } }
  return { done, n, req, reqDone };
}
function examState(id) {
  const list = S.exams[id] || [], best = list.reduce((b, a) => Math.max(b, a.score), 0);
  return { attempts: list.length, best, passed: list.some(a => a.score >= S.settings.pass), last: list[list.length - 1] };
}
function projectState(p) {
  const saved = S.projects[p.id] || { c: {}, r: {} };
  const ticked = p.checklist.filter((_, i) => saved.c[i]).length;
  const rated = p.rubric.filter(r => Number.isFinite(saved.r[r.name]));
  const points = p.rubric.reduce((sum, r) => sum + r.w * (saved.r[r.name] || 0) / 4, 0);
  const short = p.rubric.filter(r => Number.isFinite(saved.r[r.name]) && saved.r[r.name] < r.min);
  const rubricOk = rated.length === p.rubric.length && points >= 70 && !short.length;
  return { ticked, n: p.checklist.length, rated: rated.length, points: Math.round(points), short, rubricOk, complete: ticked === p.checklist.length && rubricOk, started: !!(saved.start || ticked || rated.length), doneAt: saved.done || 0 };
}
function modState(m) {
  let req = 0, reqDone = 0, n = 0, done = 0, checks = 0, checksDone = 0;
  for (const s of m.subs) for (const t of s.topics) {
    for (const k of t.micro) { const d = !!S.done[k.id]; n++; done += d; if (k.req) { req++; reqDone += d; } }
    if (REQUIRED[t.label]) { checks += t.checks.length; checksDone += t.checks.filter(c => S.valid[c.id]).length; }
  }
  const exam = examState(m.id);
  const pNeed = Math.ceil(m.practice.length / 2), pDone = m.practice.filter(p => S.practice[p.id]).length;
  const iNeed = Math.ceil(m.interview.length / 2), iDone = m.interview.filter(q => S.interview[q.id] === 2).length;
  const criteria = [
    { key: 'learn', label: 'Required learning points learned', cur: reqDone, need: req, w: 50, tab: 'learn' },
    { key: 'valid', label: 'Validation tasks confirmed', cur: checksDone, need: checks, w: 20, tab: 'learn' },
    { key: 'exam', label: `Module exam passed (${S.settings.pass}% or more)`, cur: exam.passed ? 1 : 0, need: 1, w: 15, tab: 'exam', part: exam.passed ? 1 : Math.min(.95, exam.best / S.settings.pass) },
    { key: 'practice', label: 'Practical exercises completed', cur: Math.min(pDone, pNeed), need: pNeed, w: 10, tab: 'practice' },
    { key: 'interview', label: 'Interview questions rated confident', cur: Math.min(iDone, iNeed), need: iNeed, w: 5, tab: 'interview' },
  ];
  if (m.id === '20') {
    const finished = DB.projects.filter(p => projectState(p).complete);
    const flagship = finished.some(p => p.kind === 'flagship');
    criteria.push({ key: 'projects', label: 'Three projects completed, one of them a flagship project', cur: Math.min(finished.length, flagship ? 3 : 2), need: 3, w: 20, tab: 'projects' });
  }
  const weight = criteria.reduce((a, c) => a + c.w, 0);
  const progress = criteria.reduce((a, c) => a + c.w * (c.part ?? ratio(c.cur, c.need)), 0) / weight;
  const complete = criteria.every(c => c.cur >= c.need);
  return { req, reqDone, n, done, checks, checksDone, exam, pDone, iDone, criteria, progress, pct: complete ? 100 : Math.min(99, Math.floor(progress * 100)), complete, started: done + checksDone + exam.attempts + pDone + iDone > 0 };
}
function overall() {
  const mods = MODS.map(modState), done = ALL_MICRO.filter(k => S.done[k.id]).length;
  const progress = mods.reduce((a, m) => a + m.progress, 0) / mods.length;
  const modules = mods.filter(m => m.complete).length;
  return {
    mods, done, total: ALL_MICRO.length, modules, exams: mods.filter(m => m.exam.passed).length, projects: DB.projects.filter(p => projectState(p).complete).length,
    ach: Object.keys(S.ach).length, pct: modules === MODS.length ? 100 : Math.min(99, Math.floor(progress * 1000) / 10),
  };
}
const fmtPct = x => (x % 1 ? x.toFixed(1) : x) + '%';

/* ---------- what to do next ---------- */
function nextStep() {
  const states = Object.fromEntries(MODS.map(m => [m.id, modState(m)]));
  const recent = S.last && /^#\/module\/(\d\d)/.exec(S.last.hash);
  const open = MODS.filter(m => !states[m.id].complete);
  if (!open.length) {
    const capstone = projectState(PROJECT['15']);
    return capstone.complete ? { kind: 'done', title: 'You completed the whole roadmap', text: 'Keep your portfolio alive: run your evaluations again, and write down what changed.', href: '#/achievements', cta: 'See your achievements' }
      : { kind: 'project', title: 'Complete the capstone', text: PROJECT['15'].problem, href: '#/project/15', cta: 'Open Project 15' };
  }
  const m = (recent && open.find(x => x.id === recent[1] && states[x.id].started)) || open.find(x => states[x.id].started) || open[0];
  const st = states[m.id], where = `Module ${m.id}, ${m.title}`;
  for (const s of m.subs) for (const t of s.topics) {
    const ts = topicState(t), missing = t.micro.filter(k => k.req && !S.done[k.id]);
    if (missing.length) return { kind: 'learn', mod: m.id, title: `${s.title}: ${t.title}`, text: `Next learning point: ${missing[0].t}. ${missing.length === 1 ? 'One point is' : missing.length + ' points are'} open in this topic. (${where})`, href: `#/module/${m.id}/learn/${t.id}`, cta: ts.done ? 'Continue this topic' : 'Start this topic' };
    if (REQUIRED[t.label] && !ts.validated) return { kind: 'valid', mod: m.id, title: `Validate: ${t.title}`, text: `You have learned this topic. Answer its ${ts.checks - ts.valid} open validation ${ts.checks - ts.valid === 1 ? 'task' : 'tasks'} before you move on. (${where})`, href: `#/module/${m.id}/learn/${t.id}`, cta: 'Validate now' };
  }
  const c = st.criteria.find(x => x.cur < x.need);
  const texts = {
    exam: ['Take the module exam', st.exam.attempts ? `Your best result is ${st.exam.best}%. You need ${S.settings.pass}%.` : 'All topics are learned and validated. Check it with a random selection of questions.', `#/exam/${m.id}`, 'Open the exam'],
    practice: ['Solve a practical exercise', `${c.need - c.cur} more to complete the module.`, `#/module/${m.id}/practice`, 'Choose an exercise'],
    interview: ['Practise interview answers aloud', `${c.need - c.cur} more confident answers complete the module.`, `#/module/${m.id}/interview`, 'Practise'],
    projects: ['Complete your portfolio projects', 'Module 20 needs three projects, and one of them must be a flagship project.', '#/projects', 'Open projects'],
  }[c.key];
  return { kind: c.key, mod: m.id, title: texts[0], text: `${texts[1]} (${where})`, href: texts[2], cta: texts[3] };
}
function suggestions() {
  const out = [];
  const rev = Object.keys(S.rev)[0];
  if (rev) out.push({ t: `Revise: ${TOPIC[rev].title}`, d: `${Object.keys(S.rev).length} marked for revision`, h: `#/module/${TOPIC[rev].mod}/learn/${rev}` });
  const project = DB.projects.find(p => !projectState(p).complete && p.modules.every(id => modState(MOD[id]).progress >= .6));
  if (project) out.push({ t: `Project ${project.id}: ${project.title}`, d: projectState(project).started ? 'In progress' : 'You have learned what it needs', h: `#/project/${project.id}` });
  const failed = MODS.find(m => { const e = examState(m.id); return e.attempts && !e.passed; });
  if (failed) out.push({ t: `Repeat the exam of Module ${failed.id}`, d: `Best result ${examState(failed.id).best}%`, h: `#/exam/${failed.id}` });
  const shaky = MODS.find(m => m.interview.some(q => S.interview[q.id] === 1));
  if (shaky) out.push({ t: `Shaky interview answers in Module ${shaky.id}`, d: `${shaky.interview.filter(q => S.interview[q.id] === 1).length} to strengthen`, h: `#/module/${shaky.id}/interview` });
  return out.slice(0, 3);
}

/* ---------- achievements ---------- */
function ruleState(r) {
  const m = r.m && MOD[r.m];
  const big = p => p.kind !== 'small', countProjects = f => DB.projects.filter(p => f(p) && projectState(p).complete).length;
  switch (r.t) {
    case 'micro': { const s = modState(m); return [s.reqDone, Math.ceil(s.req * r.pct / 100)]; }
    case 'checks': return [m.subs.flatMap(s => s.topics).flatMap(t => t.checks).filter(c => S.valid[c.id]).length, r.n];
    case 'exam': return [examState(r.m).passed ? 1 : 0, 1];
    case 'module': { const s = modState(m); return [s.complete ? 100 : s.pct, 100]; }
    case 'code': { const list = m.practice.filter(p => p.kind === 'code'); return [list.filter(p => S.practice[p.id]).length, list.length]; }
    case 'project': { const s = projectState(PROJECT[r.p]); return [s.ticked + (s.rubricOk ? 1 : 0), s.n + 1]; }
    case 'projectsBig': return [countProjects(big), r.n];
    case 'projectsSmall': return [countProjects(p => !big(p)), r.n];
    case 'modulesAll': return [MODS.filter(x => modState(x).complete).length, MODS.length];
    case 'interviewN': return [Object.values(S.interview).filter(x => x === 2).length, r.n];
    case 'codeN': return [Object.keys(S.practice).filter(id => PRACTICE[id].kind === 'code').length, r.n];
    case 'perfect': return [MODS.filter(x => (S.exams[x.id] || []).some(a => a.score === 100)).length, r.n];
    case 'comeback': return [MODS.filter(x => { const l = S.exams[x.id] || [], f = l.findIndex(a => a.score < a.limit); return f >= 0 && l.slice(f).some(a => a.score >= a.limit); }).length, r.n];
    case 'revised': return [S.revised, r.n];
    case 'days': return [activeDays(), r.n];
    case 'journal': return [S.journal.length, r.n];
    case 'notes': return [Object.keys(S.notes).length, r.n];
  }
  return [0, 1];
}
function achState(a) {
  const rules = a.rules.map(ruleState);
  return { rules, at: S.ach[a.id] || 0, progress: rules.reduce((s, [c, n]) => s + ratio(c, n), 0) / rules.length, ready: rules.every(([c, n]) => c >= n) };
}
/** Award everything that is newly fulfilled. Returns what should be celebrated. */
function award() {
  const news = [], now = Date.now();
  for (const p of DB.projects) {
    const st = projectState(p), saved = S.projects[p.id];
    if (st.complete && saved && !saved.done) { saved.done = now; news.push({ type: 'project', item: p }); } else if (!st.complete && saved && saved.done) saved.done = 0;
  }
  for (const m of MODS) if (!S.mods[m.id] && modState(m).complete) { S.mods[m.id] = now; news.push({ type: 'module', item: m }); }
  for (const a of DB.achievements) if (!S.ach[a.id] && achState(a).ready) { S.ach[a.id] = now; news.push({ type: 'achievement', item: a }); }
  const pct = overall().pct;
  for (const step of [10, 25, 50, 75, 100]) if (pct >= step && !S.miles[step]) { S.miles[step] = now; news.push({ type: 'milestone', item: step }); }
  return news;
}

/* ---------- actions ---------- */
function setDone(id, on) { if (on === !!S.done[id]) return; if (on) S.done[id] = Date.now(); else delete S.done[id]; log('m', on ? 1 : -1); }
function setValid(id, on) { if (on === !!S.valid[id]) return; if (on) S.valid[id] = Date.now(); else delete S.valid[id]; log('v', on ? 1 : -1); }
function setRevision(id, on) { if (on) S.rev[id] = Date.now(); else if (S.rev[id]) { delete S.rev[id]; S.revised++; } }
function setPractice(id, on) { if (on === !!S.practice[id]) return; if (on) S.practice[id] = Date.now(); else delete S.practice[id]; log('p', on ? 1 : -1); }
function rateInterview(id, value) { if (!(id in S.interview)) log('i'); S.interview[id] = value; }

const shuffled = list => { const a = [...list]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/** Random questions, spread over the submodules, with shuffled options. */
function drawExam(id) {
  const size = id === 'mix' ? 20 : S.settings.examSize;
  let pool = MODS.flatMap(m => m.mcq);
  if (id === 'mix') { const started = new Set(MODS.filter(m => modState(m).started).map(m => m.id)); if (started.size) pool = pool.filter(q => started.has(q.mod)); } else pool = MOD[id].mcq;
  const groups = {};
  shuffled(pool).forEach(q => (groups[q.mod + '.' + q.s] ||= []).push(q));
  const picked = [], lists = shuffled(Object.values(groups));
  while (picked.length < Math.min(size, pool.length)) for (const l of lists) if (l.length && picked.length < size) picked.push(l.pop());
  return { mod: id, at: 0, items: shuffled(picked).map(q => ({ q: q.id, order: shuffled([0, 1, 2, 3]), pick: [] })) };
}
const isRight = it => { const q = QUESTION[it.q], right = q.o.map((o, i) => o.ok ? i : -1).filter(i => i >= 0); return right.length === it.pick.length && right.every(i => it.pick.includes(i)); };
function submitExam() {
  const d = S.draft, right = d.items.filter(isRight).length, score = Math.round(100 * right / d.items.length);
  const result = { t: Date.now(), score, n: d.items.length, limit: S.settings.pass, pass: score >= S.settings.pass, wrong: d.items.filter(i => !isRight(i)).map(i => i.q) };
  (S.exams[d.mod] ||= []).push(result);
  S.draft = null; log('e');
  return { ...result, right, items: d.items, mod: d.mod };
}

/* ---------- export and import ---------- */
function exportData(full) {
  const o = overall();
  const state = full ? S : { ...S, notes: {}, journal: [], draft: null, projects: Object.fromEntries(Object.entries(S.projects).map(([k, p]) => [k, { ...p, note: '' }])) };
  return { app: 'deenlution-ai-engineer-roadmap-2027', kind: full ? 'backup' : 'progress', version: DB.version, exported: new Date().toISOString(),
    summary: { overall_percent: o.pct, learning_points: `${o.done}/${o.total}`, modules_completed: o.modules, exams_passed: o.exams, projects_completed: o.projects, achievements: o.ach }, state };
}
function parseImport(text) {
  let data;
  try { data = JSON.parse(text); } catch (e) { throw new Error('This file is not valid JSON.'); }
  if (!isObj(data) || data.app !== 'deenlution-ai-engineer-roadmap-2027' || !isObj(data.state)) throw new Error('This file was not created by this roadmap.');
  return { kind: data.kind, exported: data.exported, state: clean(data.state) };
}
/** Merge keeps the union of both states. Nothing that was completed is lost. */
function mergeState(a, b) {
  const out = clean(a), join = k => { for (const [id, t] of Object.entries(b[k])) if (!(id in out[k]) || t < out[k][id]) out[k][id] = t; };
  ['done', 'valid', 'practice', 'ach', 'mods', 'miles', 'rev'].forEach(join);
  for (const [id, v] of Object.entries(b.interview)) out.interview[id] = Math.max(v, out.interview[id] || 0);
  for (const [id, v] of Object.entries(b.notes)) if (!out.notes[id]) out.notes[id] = v; else if (!out.notes[id].includes(v)) out.notes[id] += '\n\n' + v;
  for (const [id, list] of Object.entries(b.exams)) { const seen = new Set((out.exams[id] ||= []).map(x => x.t)); out.exams[id].push(...list.filter(x => !seen.has(x.t))); out.exams[id].sort((x, y) => x.t - y.t); }
  for (const [id, p] of Object.entries(b.projects)) { const o = out.projects[id] ||= { c: {}, r: {}, note: '', done: 0, start: 0 }; o.c = { ...p.c, ...o.c }; o.r = { ...p.r, ...o.r }; o.note ||= p.note; o.done ||= p.done; o.start ||= p.start; }
  const ids = new Set(out.journal.map(e => e.id)); out.journal.push(...b.journal.filter(e => !ids.has(e.id))); out.journal.sort((x, y) => y.t - x.t);
  for (const [d, v] of Object.entries(b.days)) { const o = out.days[d] ||= {}; for (const [k, n] of Object.entries(v)) o[k] = Math.max(n, o[k] || 0); }
  out.revised = Math.max(out.revised, b.revised); out.created = Math.min(out.created, b.created);
  return out;
}
S = readStore();

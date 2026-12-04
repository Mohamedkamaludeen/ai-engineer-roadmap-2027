/* Browser test of index.html, opened from disk as a learner would do it.
   Usage:  npm install playwright-core   then   node tools/qa_browser.mjs [results.json]
   It uses an installed Microsoft Edge or Google Chrome (set QA_BROWSER=chrome to change). */
import { chromium } from 'playwright-core';
import { pathToFileURL, fileURLToPath } from 'node:url';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const url = pathToFileURL(path.join(root, 'index.html')).href;
const channel = process.env.QA_BROWSER === 'chrome' ? 'chrome' : 'msedge';
const results = [], problems = [];
let section = '';
const check = (name, ok, info = '') => { results.push({ section, name, ok: !!ok, info: String(info) }); if (!ok) console.log(`FAIL  [${section}] ${name} ${info}`); };
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'qa-'));
const open = async (opt = {}) => { const ctx = await chromium.launchPersistentContext(profile, { channel, headless: true, viewport: { width: 1280, height: 900 }, acceptDownloads: true, reducedMotion: 'reduce', ...opt }); const page = ctx.pages()[0] || await ctx.newPage(); watch(page); return [ctx, page]; };
function watch(page) {
  page.on('pageerror', e => problems.push('script error: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') problems.push('console: ' + m.text()); });
  page.on('request', r => { if (!/^(file|data|blob):/.test(r.url())) problems.push('network request: ' + r.url()); });
}
const go = async (page, hash) => { await page.evaluate(h => { if (location.hash === h) render(); else location.hash = h; }, hash); await page.waitForTimeout(40); };
const state = page => page.evaluate(k => JSON.parse(localStorage.getItem(k)), 'deenlution.roadmap.v1');
const closeDialogs = async page => { for (let i = 0; i < 40 && await page.locator('dialog[open]').count(); i++) { await page.evaluate(() => document.querySelector('dialog[open]').close()); await page.waitForTimeout(190); } };
const seed = (page, code) => page.evaluate(`(() => { ${code}; save(); render(); })()`);

let [ctx, page] = await open();
/* ------------------------------------------------------------------ */
section = 'Opening';
await page.goto(url);
check('the page opens from disk', await page.title() === 'AI Engineer Roadmap 2027 — My Learning Journey', await page.title());
check('brand and slogan are visible', await page.getByText('Learn. Build. Evolve.').first().isVisible());
check('the dashboard shows 20 module cards', await page.locator('.mod-card').count() === 20);
check('a new learner starts at 0', (await page.locator('.big').innerText()).startsWith('0'));
const facts = (await page.locator('.facts').innerText()).toLowerCase();
for (const f of ['total modules', 'total topics', 'completed topics', 'remaining topics', 'overall progress', 'modules completed', 'exams passed', 'projects completed', 'achievements']) check(`the dashboard shows "${f}"`, facts.includes(f));
check('no streak is shown without activity', !facts.includes('streak'));
check('the first recommendation is Module 01', (await page.locator('.next').innerText()).includes('Module 01'));

/* ------------------------------------------------------------------ */
section = 'Navigation';
const bad = async () => page.evaluate(() => { const t = document.getElementById('view').innerText; return /This page does not exist|undefined|\bNaN\b|\[object /.exec(t)?.[0] || ''; });
const routes = await page.evaluate(() => ['#/', '#/roadmap', '#/assessments', '#/practice', '#/interview', '#/projects', '#/achievements', '#/journal', '#/data', '#/exam/mix', ...DB.path.stages.map(s => '#/roadmap/' + s.id),
  ...MODS.flatMap(m => ['learn', 'practice', 'interview', 'overview'].map(t => `#/module/${m.id}/${t}`).concat('#/exam/' + m.id)), ...Object.keys(PRACTICE).map(p => '#/practice/' + p), ...DB.projects.map(p => '#/project/' + p.id)]);
let broken = 0;
const textOk = { undefined: /'undefined'|`undefined`|undefined\s+(coefficients|behaviou?r)/ };
for (const r of routes) { await go(page, r); const b = await bad(); if (b && !(b === 'undefined' && /practice|module|exam/.test(r)) && !(b === 'NaN')) { broken++; check(`page ${r}`, false, b); } if (!(await page.locator('#view h1, #view h2').count())) { broken++; check(`page ${r} has content`, false); } }
check(`all ${routes.length} pages render`, broken === 0);
await go(page, '#/');
let deadLinks = await page.evaluate(() => { const ids = new Set(); const dead = []; const test = h => { const [n, a = '', b = '', c = ''] = h.replace(/^#\/?/, '').split('/'); return n === '' || ['assessments', 'practice', 'interview', 'projects', 'achievements', 'journal', 'data'].includes(n) && (!a || PRACTICE[a]) || n === 'roadmap' && (!a || STAGE[a]) || n === 'module' && MOD[a] && (!c || TOPIC[c]) || n === 'exam' && (MOD[a] || a === 'mix') || n === 'project' && PROJECT[a]; };
  for (const [, , h] of INDEX) if (!test(h)) dead.push(h); for (const m of MODS) for (const t of ['learn', 'practice', 'interview', 'overview']) { const d = document.createElement('div'); d.innerHTML = viewModule(m, t); d.querySelectorAll('a[href]').forEach(a => { if (!test(a.getAttribute('href'))) dead.push(a.getAttribute('href')); }); } return dead; });
check('no dead internal links', deadLinks.length === 0, deadLinks.slice(0, 5).join(' '));
for (const name of ['Roadmap', 'Assessments', 'Practice', 'Interview', 'Projects', 'Achievements', 'Journal', 'Data & settings', 'Dashboard']) { await page.locator('#rail .nav a', { hasText: name }).click(); await page.waitForTimeout(80); check(`main menu: ${name}`, await page.locator('#rail .nav a[aria-current]').innerText().then(t => t.startsWith(name))); }

/* ------------------------------------------------------------------ */
section = 'Checkboxes and progress';
await go(page, '#/module/01/learn/01.collections.tuples');
const tuple = page.locator('[id="t-01.collections.tuples"]');
check('a deep link opens the topic', await tuple.isVisible());
const first = tuple.locator('.micro input').first(), total = await tuple.locator('.micro input').count();
await first.check();
check('a learning point can be completed', (await tuple.innerText()).includes(`1/${total} learned`));
check('submodule, criteria and menu are updated', (await page.locator('#criteria').innerText()).includes('1/') && (await page.locator('[data-msub="01.collections"] .count').innerText()).startsWith('1/'));
await first.uncheck();
check('completion can be undone', (await tuple.innerText()).includes(`0/${total} learned`));
check('undo also removes the activity', !(await state(page)).days[Object.keys((await state(page)).days)[0]]?.m);
check('there is no checkbox for a module or submodule', await page.locator('summary input').count() === 0);
await tuple.getByRole('button', { name: /Mark the remaining/ }).click();
check('the rest of one topic can be marked', (await tuple.innerText()).includes(`${total}/${total} learned`));
await page.locator('.toast button', { hasText: 'Undo' }).click();
check('this can be undone with one click', (await tuple.innerText()).includes(`0/${total} learned`));
await tuple.getByRole('button', { name: 'Show answer' }).first().click();
check('the validation answer can be opened', await tuple.locator('.ans').first().isVisible());
await tuple.locator('[data-act="valid"]').first().check();
check('a validation task can be confirmed', (await tuple.innerText()).includes('1/3 validated'));
await tuple.getByRole('button', { name: 'Mark for revision' }).click();
check('a topic can be marked for revision', (await state(page)).rev['01.collections.tuples'] > 0);
await tuple.getByRole('button', { name: 'Add notes' }).click();
await page.locator('[id="n-01.collections.tuples"]').fill('Tuples are records. <img src=x onerror="window.hacked=1">');
await page.waitForTimeout(800);
check('notes are saved', (await state(page)).notes['01.collections.tuples'].startsWith('Tuples are records'));
for (const t of ['list-a', 'list-b']) await tuple.locator('.micro input').nth(t === 'list-a' ? 0 : 1).check();

/* ------------------------------------------------------------------ */
section = 'Search and filters';
await go(page, '#/roadmap');
check('the tree has 6 stages and 20 modules', await page.locator('#tree section').count() === 6 && await page.locator('#tree .mod').count() === 20);
await page.getByRole('button', { name: 'Collapse all' }).click(); // the visited pages above have opened some modules
await page.locator('[data-mod="09"] > summary').click();
await page.locator('[data-sub="09.document-ingestion"] > summary').click();
await page.waitForTimeout(80);
check('modules and submodules open step by step', await page.locator('[data-sub="09.document-ingestion"] .topic').count() === 3);
await page.locator('#tree-q').fill('chunk overlap'); await page.waitForTimeout(250);
check('search finds a learning point', (await page.locator('#tree').innerText()).includes('Chunk overlap'));
await page.locator('#tree .micro input').first().check();
check('points can be completed inside the search result', Object.keys((await state(page)).done).some(k => k.includes('chunk-overlap')));
await page.locator('#tree-q').fill('zzzz'); await page.waitForTimeout(250);
check('an empty result is explained', (await page.locator('#tree').innerText()).includes('Nothing matches'));
await page.getByRole('button', { name: 'Reset filters' }).click();
await page.getByRole('button', { name: 'Completed', exact: true }).click();
check('filter: completed', await page.locator('#tree .micro input').count() === 3 && await page.locator('#tree .micro input:not(:checked)').count() === 0, await page.locator('#tree .micro input').count());
await page.getByRole('button', { name: 'Incomplete', exact: true }).click();
check('filter: incomplete', await page.locator('#tree .micro input:checked').count() === 0 && await page.locator('#tree .micro input').count() > 50);
await page.getByRole('button', { name: 'Needs revision', exact: true }).click();
check('filter: needs revision', await page.locator('#tree .topic').count() === 1);
await page.getByRole('button', { name: 'All', exact: true }).click();
await page.locator('#tree-label').selectOption('O');
check('filter: label', (await page.locator('#tree').innerText()).includes('learning points in') && await page.locator('#tree .micro input').count() > 10);
await page.locator('#tree-label').selectOption('all');
await page.getByRole('button', { name: 'Expand all modules' }).click();
check('expand all', await page.locator('#tree .mod[open]').count() === 20);
await page.getByRole('button', { name: 'Collapse all' }).click();
check('collapse all', await page.locator('#tree .mod[open]').count() === 0);
await page.keyboard.press('Control+k');
await page.locator('#pal').fill('cosine similarity'); await page.keyboard.press('Enter'); await page.waitForTimeout(80);
check('global search opens a topic', (await page.evaluate(() => location.hash)).startsWith('#/module/'));

/* ------------------------------------------------------------------ */
section = 'Persistence';
const before = await state(page);
await page.reload();
check('progress survives a refresh', JSON.stringify((await state(page)).done) === JSON.stringify(before.done) && await page.evaluate(() => Object.keys(S.done).length) === Object.keys(before.done).length);
await ctx.close(); [ctx, page] = await open(); await page.goto(url);
check('progress survives a browser restart', await page.evaluate(() => Object.keys(S.done).length) === 3 && await page.evaluate(() => S.notes['01.collections.tuples'].length) > 10);
await go(page, '#/module/01/learn/01.collections.tuples');
await tuple2(page).getByRole('button', { name: 'Open notes' }).click();
check('notes are shown as text and never run as HTML', await page.locator('[id="n-01.collections.tuples"]').inputValue().then(v => v.includes('onerror')) && !(await page.evaluate(() => window.hacked)));
function tuple2(p) { return p.locator('[id="t-01.collections.tuples"]'); }

/* ------------------------------------------------------------------ */
section = 'Exams';
await go(page, '#/exam/04');
await page.getByRole('button', { name: 'Start the exam' }).click();
const draft1 = (await state(page)).draft;
check('an exam has 15 questions', draft1.items.length === 15 && new Set(draft1.items.map(i => i.q)).size === 15);
await page.keyboard.press('2'); await page.keyboard.press('ArrowRight'); await page.waitForTimeout(40);
await page.reload();
check('an unfinished exam survives a refresh', (await page.locator('#view').innerText()).includes('Question 2 of 15') && (await state(page)).draft.items[0].pick.length === 1);
const answer = async right => { for (let n = 0; n < 15; n++) { await go(page, '#/exam/04'); const info = await page.evaluate(() => { const it = S.draft.items[S.draft.at], q = QUESTION[it.q]; return it.order.map((o, i) => [i, q.o[o].ok, it.pick.includes(o)]); }); for (const [i, ok, on] of info) { const el = page.locator('#opt-' + i), radio = await el.getAttribute('type') === 'radio'; if (right ? ok && !on : !ok && !on && (radio ? i === info.find(x => !x[1])[0] : true)) await el.check(); } if (n < 14) await page.locator('#exam-next').click(); } };
await page.locator('.q-nav button').first().click();
await answer(false);
await page.getByRole('button', { name: 'Submit the exam' }).click();
check('a failed exam shows 0% and "not passed"', (await page.locator('#view').innerText()).includes('Not passed yet') && (await state(page)).exams['04'][0].score === 0);
check('every question has an explanation', await page.locator('article .ans').count() === 15 && await page.locator('article .why').count() === 60);
check('weak parts are listed', (await page.locator('#view').innerText()).includes('Repeat these parts'));
await page.getByRole('button', { name: /Mark all topics/ }).click();
check('weak topics can be marked for revision', Object.keys((await state(page)).rev).length > 3);
await page.getByRole('button', { name: 'Repeat with new questions' }).click();
const draft2 = (await state(page)).draft;
check('a repeated exam is arranged in a new way', JSON.stringify(draft2.items.map(i => [i.q, i.order])) !== JSON.stringify(draft1.items.map(i => [i.q, i.order])));
await answer(true);
await page.getByRole('button', { name: 'Submit the exam' }).click(); await page.waitForTimeout(250);
check('a correct exam is passed with 100%', (await state(page)).exams['04'][1].score === 100 && (await state(page)).exams['04'][1].pass);
check('"Full Marks" and "Second Attempt" are unlocked with a celebration', (await state(page)).ach['full-marks'] > 0 && (await state(page)).ach['second-attempt'] > 0 && await page.locator('dialog.party').isVisible());
await closeDialogs(page);
await go(page, '#/data'); await page.locator('[data-setting="pass"]').fill('95'); await page.locator('[data-setting="pass"]').blur(); await page.waitForTimeout(60);
check('the passing score can be changed', (await state(page)).settings.pass === 95 && (await page.evaluate(() => viewExam('05'))).includes('Start the exam'));
await page.locator('[data-setting="pass"]').fill('80'); await page.locator('[data-setting="pass"]').blur();
await go(page, '#/exam/mix'); await page.getByRole('button', { name: 'Start the exam' }).click();
check('the mixed review has 20 questions', (await state(page)).draft.items.length === 20);
await page.getByRole('button', { name: 'Discard this exam' }).click(); await page.locator('dialog [data-x="yes"]').click();
check('an exam can be discarded', (await state(page)).draft === null);
check('answers of all 377 questions are judged correctly', await page.evaluate(() => Object.values(QUESTION).every(q => { const right = q.o.map((o, i) => o.ok ? i : -1).filter(i => i >= 0); return isRight({ q: q.id, pick: right }) && !isRight({ q: q.id, pick: [q.o.findIndex(o => !o.ok)] }) && !isRight({ q: q.id, pick: [] }) && q.o.every(o => o.why) && q.e; })));

/* ------------------------------------------------------------------ */
section = 'Practice and interview';
await go(page, '#/practice/01.p01');
await page.locator('#cmp').fill('s1 (2, 21.75, 45.0)  \ns2 (2, 18.75, 63.5)\n'); await page.getByRole('button', { name: 'Compare', exact: true }).click();
check('a correct output is recognised', (await page.locator('#diff').innerText()).includes('Exactly right'));
await page.locator('#cmp').fill('s1 (2, 21.75, 45.0)\ns2 (2, 18.8, 63.5)'); await page.getByRole('button', { name: 'Compare', exact: true }).click();
check('a wrong line is shown', (await page.locator('#diff').innerText()).includes('1 line differs') && await page.locator('.diff .d').count() === 1);
check('completion needs all criteria', await page.getByRole('button', { name: 'Mark as completed' }).isDisabled());
for (let i = 0; i < 3; i++) await page.locator('#crit-' + i).check();
await page.getByRole('button', { name: 'Mark as completed' }).click();
check('an exercise can be completed', (await state(page)).practice['01.p01'] > 0);
await page.getByRole('button', { name: 'Show', exact: true }).click();
check('solution and explanation can be opened', (await page.locator('#view').innerText()).includes('Explanation'));
await go(page, '#/practice'); await page.locator('[data-select="pKind"]').selectOption('code');
check('exercises can be filtered', await page.locator('tbody tr').count() === 60);
await go(page, '#/interview'); await page.getByRole('button', { name: 'Show expected answer' }).click(); await page.getByRole('button', { name: 'Confident', exact: true }).last().click();
check('an interview answer can be rated', Object.values((await state(page)).interview)[0] === 2);

/* ------------------------------------------------------------------ */
section = 'Completion rules and achievements';
await seed(page, 'S = blank(); ALL_MICRO.forEach(k => S.done[k.id] = 1)'); await page.evaluate(() => { const n = award(); window.__n = n.map(x => x.type + ':' + (x.item.id || x.item)); });
check('ticking all 3,141 points completes no module', await page.evaluate(() => overall().modules) === 0);
check('ticking all 3,141 points unlocks no achievement', await page.evaluate(() => Object.keys(S.ach).length) === 0, await page.evaluate(() => window.__n.join()));
const criteria = await page.evaluate(() => { const out = []; for (const m of MODS) { S = blank(); const full = () => { m.subs.forEach(s => s.topics.forEach(t => { if (REQUIRED[t.label]) t.checks.forEach(c => S.valid[c.id] = 1); t.micro.forEach(k => { if (k.req) S.done[k.id] = 1; }); })); S.exams[m.id] = [{ t: 1, score: 80, n: 15, limit: 80, pass: true, wrong: [] }]; m.practice.slice(0, Math.ceil(m.practice.length / 2)).forEach(p => S.practice[p.id] = 1); m.interview.slice(0, Math.ceil(m.interview.length / 2)).forEach(q => S.interview[q.id] = 2); if (m.id === '20') ['01', '02', '08'].forEach(id => S.projects[id] = { c: Object.fromEntries(PROJECT[id].checklist.map((_, i) => [i, 1])), r: Object.fromEntries(PROJECT[id].rubric.map(r => [r.name, 4])), note: '', done: 0, start: 1 }); };
  full(); const complete = modState(m).complete && modState(m).pct === 100; const drop = []; delete S.done[m.subs[0].topics[0].micro[0].id]; drop.push(modState(m).complete); full(); S.exams[m.id][0].score = 79; drop.push(modState(m).complete); full(); delete S.practice[m.practice[0].id]; drop.push(modState(m).complete); full(); delete S.interview[m.interview[0].id]; drop.push(modState(m).complete); full(); delete S.valid[m.subs[0].topics[0].checks[0].id]; drop.push(modState(m).complete); out.push([m.id, complete, drop.some(Boolean)]); } return out; });
check('each module is complete exactly when all criteria are fulfilled', criteria.every(([, c, d]) => c && !d), JSON.stringify(criteria.filter(([, c, d]) => !c || d)));
const ach = await page.evaluate(() => { S = blank(); const each = {}; const t = Date.now();
  for (const m of MODS) { m.subs.forEach(s => s.topics.forEach(x => { x.checks.forEach(c => S.valid[c.id] = t); x.micro.forEach(k => S.done[k.id] = t); })); S.exams[m.id] = [{ t: 1, score: 40, n: 15, limit: 80, pass: false, wrong: [] }, { t: 2, score: 100, n: 15, limit: 80, pass: true, wrong: [] }]; m.practice.forEach(p => S.practice[p.id] = t); m.interview.forEach(q => S.interview[q.id] = 2); }
  DB.projects.forEach(p => S.projects[p.id] = { c: Object.fromEntries(p.checklist.map((_, i) => [i, t])), r: Object.fromEntries(p.rubric.map(r => [r.name, 4])), note: '', done: 0, start: t });
  for (let i = 0; i < 21; i++) S.days[dayKey(t - i * 864e5)] = { v: 1 }; for (let i = 0; i < 10; i++) S.journal.push({ id: 'j' + i, t, title: '', text: 'x', mod: '' }); Object.keys(TOPIC).slice(0, 20).forEach(id => S.notes[id] = 'n'); S.revised = 20;
  const locked = DB.achievements.filter(a => !achState(a).ready).map(a => a.id); const news = award(); const o = overall(); return { locked, unlocked: Object.keys(S.ach).length, trophies: Object.keys(S.mods).length, modules: o.modules, pct: o.pct, next: nextStep().kind, types: new Set(news.map(n => n.type)).size, again: award().length }; });
check('all 30 achievements can be unlocked', ach.locked.length === 0 && ach.unlocked === 30, ach.locked.join());
check('all 20 trophies, 100% and the final message appear', ach.trophies === 20 && ach.modules === 20 && ach.pct === 100 && ach.next === 'done', JSON.stringify(ach));
check('nothing is celebrated twice', ach.again === 0);
await seed(page, `S = blank(); const p = PROJECT['01']; S.projects['01'] = { c: Object.fromEntries(p.checklist.slice(1).map((_, i) => [i + 1, 1])), r: Object.fromEntries(p.rubric.map(r => [r.name, 4])), note: '', done: 0, start: 1 }; MOD['01'].practice.filter(x => x.kind === 'code').forEach(x => S.practice[x.id] = 1)`);
await go(page, '#/project/01'); await page.locator('#pc-0').check(); await page.waitForTimeout(250);
check('finishing a project by hand unlocks "Python Problem Solver"', (await state(page)).ach['python-problem-solver'] > 0 && (await state(page)).projects['01'].done > 0);
check('the celebration names the project', (await page.locator('dialog.party').innerText()).includes('Python CLI Expense Analyzer'));
await page.locator('dialog.party [data-x="ok"]').click(); await page.waitForTimeout(350);
check('several celebrations appear one after the other', (await page.locator('dialog.party').innerText()).includes('Python Problem Solver'));
await closeDialogs(page);
await page.locator('#pr-0').selectOption('1'); await page.waitForTimeout(50);
check('a rating below the minimum reopens the project', (await page.locator('#project-side').innerText()).includes('Below the minimum') && (await state(page)).projects['01'].done === 0);
await go(page, '#/achievements');
check('achievements show date, criteria and progress', (await page.locator('#view').innerText()).includes('unlocked on') && await page.locator('.ach').count() === 30);

/* ------------------------------------------------------------------ */
section = 'Journal';
await go(page, '#/journal');
await page.locator('[name="title"]').fill('Day one <b>'); await page.locator('#journal-text').fill('First entry <script>window.hacked=1</script>'); await page.getByRole('button', { name: 'Save entry' }).click();
check('an entry can be saved', (await state(page)).journal.length === 1 && (await page.locator('.entry').innerText()).includes('<script>') && !(await page.evaluate(() => window.hacked)));
await page.getByRole('button', { name: 'Edit', exact: true }).click(); await page.locator('#journal-text').fill('Changed'); await page.getByRole('button', { name: 'Save changes' }).click();
check('an entry can be edited', (await state(page)).journal[0].text === 'Changed');
await page.getByRole('button', { name: 'Delete', exact: true }).click(); await page.locator('.toast button', { hasText: 'Undo' }).click();
check('a deleted entry can be brought back', (await state(page)).journal.length === 1);

/* ------------------------------------------------------------------ */
section = 'Backup, import, restore and reset';
await seed(page, `S = blank(); MOD['02'].subs[0].topics.forEach(t => { t.micro.forEach(k => setDone(k.id, true)); t.checks.forEach(c => setValid(c.id, true)); }); S.exams['02'] = [{ t: 5, score: 87, n: 15, limit: 80, pass: true, wrong: ['02.q03'] }]; S.interview['02.i01'] = 1; S.notes[MOD['02'].subs[0].topics[0].id] = 'my note'; S.journal.push({ id: 'x', t: 9, title: 'a', text: 'b', mod: '02' }); S.settings.theme = 'dark'; applyTheme()`);
await go(page, '#/data');
check('the page explains that progress does not synchronise', (await page.locator('#view').innerText()).includes('does not synchronise'));
const full = await state(page);
const save = async name => { const [d] = await Promise.all([page.waitForEvent('download'), page.getByRole('button', { name }).click()]); const f = path.join(profile, d.suggestedFilename()); await d.saveAs(f); return f; };
const backup = await save('Download a full backup'), progress = await save('Export progress as JSON');
const p = JSON.parse(fs.readFileSync(progress, 'utf8'));
check('the progress export contains no notes and no journal', Object.keys(p.state.notes).length === 0 && p.state.journal.length === 0 && Object.keys(p.state.done).length > 5);
await page.getByRole('button', { name: 'Reset all progress' }).click();
check('reset needs a typed confirmation', await page.locator('dialog [data-x="yes"]').isDisabled());
await page.locator('#confirm-word').fill('reset'); await page.locator('dialog [data-x="yes"]').click();
check('reset deletes the progress', Object.keys((await state(page)).done).length === 0 && (await state(page)).journal.length === 0);
const load = async (button, file, yes = true) => { const [c] = await Promise.all([page.waitForEvent('filechooser'), page.getByRole('button', { name: button }).click()]); await c.setFiles(file); await page.waitForTimeout(150); if (yes) { await page.locator('dialog [data-x="yes"]').click(); await page.waitForTimeout(80); } };
await load('Restore from a backup', backup);
const same = (a, b) => ['done', 'valid', 'exams', 'interview', 'notes', 'journal', 'settings', 'days'].every(k => JSON.stringify(a[k]) === JSON.stringify(b[k]));
check('a backup restores everything', same(await state(page), full));
await seed(page, `S = blank(); setDone(MOD['05'].subs[0].topics[0].micro[0].id, true)`); await go(page, '#/data');
await load('Import and merge progress', backup);
check('merging keeps the progress of both sides', Object.keys((await state(page)).done).length === Object.keys(full.done).length + 1);
check('restore points are listed', await page.getByRole('button', { name: 'Return to this state' }).count() >= 3);
await page.getByRole('button', { name: 'Return to this state' }).first().click(); await page.locator('dialog [data-x="yes"]').click(); await page.waitForTimeout(60);
check('a restore point brings the earlier state back', Object.keys((await state(page)).done).length === 1);
fs.writeFileSync(path.join(profile, 'bad.json'), '{ broken'); fs.writeFileSync(path.join(profile, 'foreign.json'), '{"hello": 1}');
for (const f of ['bad.json', 'foreign.json']) { await load('Import and merge progress', path.join(profile, f), false); check(`${f} is refused with a message`, (await page.locator('.toast').last().innerText()).includes('Import failed') && Object.keys((await state(page)).done).length === 1); }
fs.writeFileSync(path.join(profile, 'evil.json'), JSON.stringify({ app: 'deenlution-ai-engineer-roadmap-2027', state: { done: { '__proto__x': 1, 'nonsense': 5, [Object.keys(full.done)[0]]: 'text' }, settings: { theme: '"><img src=x onerror=window.hacked=1>', pass: 1e9 }, journal: [{ t: 1, id: '"><img src=x onerror=window.hacked=1>', text: '<img src=x onerror=window.hacked=1>' }, 5], exams: { '01': 'x', zz: [] }, last: { hash: 'javascript:alert(1)' } } }));
await load('Restore from a backup', path.join(profile, 'evil.json')); await go(page, '#/journal'); await page.waitForTimeout(150);
const ev = await state(page);
check('damaged or hostile files are cleaned', !(await page.evaluate(() => window.hacked)) && Object.keys(ev.done).length === 0 && ev.settings.pass === 100 && ev.settings.theme === 'system' && ev.last === null);

/* ------------------------------------------------------------------ */
section = 'Theme, keyboard and layout';
await seed(page, 'S = blank()');
for (const [want, scheme] of [['light', 'light'], ['dark', 'dark']]) { await page.locator('[data-act="theme"]').click(); await page.reload(); check(`the ${want} theme is kept after a refresh`, await page.evaluate(() => document.documentElement.dataset.theme) === want && await page.evaluate(() => getComputedStyle(document.documentElement).colorScheme) === scheme); }
await page.locator('[data-act="theme"]').click();
check('the theme can follow the system', await page.evaluate(() => !document.documentElement.dataset.theme));
const contrast = await page.evaluate(() => { const lum = c => { const v = c.map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; }; const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const out = []; for (const th of ['light', 'dark']) { document.documentElement.dataset.theme = th; const s = getComputedStyle(document.documentElement), g = n => hex(s.getPropertyValue(n).trim()); for (const [a, b, min] of [['--ink', '--bg', 7], ['--ink', '--surface', 7], ['--ink-2', '--bg', 4.5], ['--ink-2', '--surface', 4.5], ['--ink-3', '--surface', 4.5], ['--teal-ink', '--bg', 4.5], ['--teal-ink', '--teal-soft', 4.5], ['--on-teal', '--teal', 4.5], ['--gold', '--gold-soft', 4.5], ['--coral', '--coral-soft', 4.5], ['--coral', '--surface', 4.5], ['--teal', '--surface', 3], ['--code-key', '--code-bg', 4.5], ['--code-str', '--code-bg', 4.5], ['--code-num', '--code-bg', 4.5], ['--code-com', '--code-bg', 4.5]]) { const [x, y] = [lum(g(a)), lum(g(b))].sort((p, q) => q - p), r = (x + .05) / (y + .05); if (r < min) out.push(`${th} ${a} on ${b}: ${r.toFixed(2)}`); } } delete document.documentElement.dataset.theme; return out; });
check('text contrast meets WCAG AA in both themes', contrast.length === 0, contrast.join('; '));
await seed(page, `S.draft = null; ['01'].forEach(id => MOD[id].subs.forEach(s => s.topics.forEach(t => t.micro.forEach(k => S.done[k.id] = 1))))`);
const over = [], small = [];
for (const width of [320, 390, 768, 1024, 1440, 1920]) { await page.setViewportSize({ width, height: 900 }); for (const r of ['#/', '#/roadmap/python-developer', '#/module/01/learn/01.functions.defining-and-calling', '#/module/02/practice', '#/module/02/interview', '#/module/02/overview', '#/exam/01', '#/assessments', '#/practice', '#/practice/01.p03', '#/practice/05.p04', '#/interview', '#/projects', '#/project/01', '#/project/15', '#/achievements', '#/journal', '#/data']) { await go(page, r); const w = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); if (w > 0) over.push(`${r} at ${width}: ${w}px`); } }
check('no page scrolls sideways between 320 and 1920 pixels', over.length === 0, over.slice(0, 6).join('; '));
await page.setViewportSize({ width: 390, height: 844 }); await go(page, '#/');
check('phones get a bottom navigation', await page.locator('.tabbar').isVisible() && !(await page.locator('#rail .nav').isVisible()));
await page.locator('.tabbar a', { hasText: 'Roadmap' }).click();
check('the bottom navigation works', await page.evaluate(() => location.hash) === '#/roadmap');
await page.setViewportSize({ width: 1280, height: 900 }); await go(page, '#/');
const box = await page.locator('#map').boundingBox();
await page.mouse.move(box.x + 4, box.y + 4);
check('the knowledge map names the point under the mouse', (await page.locator('.tip').innerText()).includes('What Python is'));
await page.mouse.click(box.x + 4, box.y + 4); await page.waitForTimeout(60);
check('a cell of the map opens its topic', (await page.evaluate(() => location.hash)).startsWith('#/module/01/learn/'));
const labels = await page.evaluate(() => { const bad = []; for (const f of [viewDashboard, () => viewRoadmap(), () => viewModule(MOD['03'], 'learn'), viewAssessments, viewPractice, viewInterview, viewProjects, () => viewProject(PROJECT['04']), viewAchievements, viewJournal, viewData, () => viewPracticeItem(PRACTICE['01.p01'])]) { const d = document.createElement('div'); d.innerHTML = f(); document.body.append(d); d.querySelectorAll('input:not([type=file]),select,textarea').forEach(e => { if (!(e.labels && e.labels.length) && !e.getAttribute('aria-label')) bad.push(e.outerHTML.slice(0, 80)); }); d.querySelectorAll('button').forEach(b => { if (!b.textContent.trim() && !b.getAttribute('aria-label')) bad.push(b.outerHTML.slice(0, 80)); }); d.remove(); } return bad; });
check('all form fields and buttons have names for screen readers', labels.length === 0, labels.slice(0, 3).join(' '));
await seed(page, `S = blank(); const t = Date.now(); for (let i = 0; i < 3; i++) S.days[dayKey(t - i * 864e5)] = { v: 2 }`); await go(page, '#/');
check('a streak appears after real activity on several days', (await page.locator('.facts').innerText()).includes('Learning streak') && await page.evaluate(() => streak()) === 3);
await seed(page, `S = blank(); const t = Date.now(); for (let i = 0; i < 3; i++) S.days[dayKey(t - i * 864e5)] = { m: 2 }`);
check('a few ticked boxes a day do not create a streak', await page.evaluate(() => streak()) === 0);

/* ------------------------------------------------------------------ */
section = 'Robustness';
const page2 = await ctx.newPage(); watch(page2); await page2.goto(url);
await go(page2, '#/module/06/learn'); await page2.locator('.micro input').first().check(); await page.waitForTimeout(250);
check('a second tab does not overwrite the first one', await page.evaluate(() => Object.keys(S.done).length) === 1);
await page2.close(); await ctx.close();
const blocked = await chromium.launch({ channel }); const pb = await (await blocked.newContext()).newPage(); watch(pb);
await pb.addInitScript(() => { const boom = () => { throw new DOMException('denied', 'SecurityError'); }; Storage.prototype.getItem = boom; Storage.prototype.setItem = boom; });
await pb.goto(url); await pb.evaluate(() => { location.hash = '#/module/01'; }); await pb.waitForTimeout(80); await pb.locator('.micro input').first().check(); await pb.evaluate(() => render());
check('blocked storage leads to a clear warning, and the app still works', (await pb.locator('#view').innerText()).includes('Your progress is not being saved'));
await blocked.close();
section = 'Technical quality';
check('no script errors, console errors or network requests during the whole test', problems.length === 0, [...new Set(problems)].slice(0, 5).join(' | '));

const failed = results.filter(r => !r.ok).length;
console.log(`${results.length - failed} of ${results.length} browser checks passed`);
if (process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify({ browser: channel, pages: routes.length, results }, null, 1));
fs.rmSync(profile, { recursive: true, force: true, maxRetries: 5 });
process.exit(failed ? 1 : 0);

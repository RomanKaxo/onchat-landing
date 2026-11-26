// Ověření všech stránek: 1440/768/390 × světlý/tmavý motiv.
// Měří vodorovné přetečení, chyby v konzoli, axe-core (WCAG 2.0–2.2 A/AA + best-practice), rozbité obrázky,
// zarovnání řádků ceníku a ukládá snímky do nahledy/v2/.
// Spuštění: nice -n 19 ionice -c3 node tools/overeni.cjs [základní URL] [--bez-snimku]
const path = require('path'), fs = require('fs');
const { chromium } = require(path.join(process.env.HOME, 'Projects/prezentace/node_modules/playwright'));
const axeSrc = fs.readFileSync(path.join(process.env.HOME, 'Projects/trimistri-app/node_modules/axe-core/axe.min.js'), 'utf8');
const base = (process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'http://127.0.0.1:4176/').replace(/\/?$/, '/');
const shots = !process.argv.includes('--bez-snimku');
const out = path.join(__dirname, '..', 'nahledy', 'v2');
const SLUGS = ['', 'funkce', 'ai-chatbot', 'live-chat', 'helpdesk', 'integrace', 'cenik', 'srovnani', 'dokumentace', 'bezpecnost', 'ai-transparentnost', 'o-nas', 'kontakt',
  'obchodni-podminky', 'ochrana-udaju', 'zpracovatelska-smlouva', 'subzpracovatele', 'cookies', 'pravidla-ai', 'reklamacni-rad', 'podminky-vlastniho-klice'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const bad = []; let runs = 0, passes = 0;
  for (const slug of SLUGS) for (const w of [1440, 768, 390]) for (const scheme of ['light', 'dark']) {
    const ctx = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : w === 768 ? 1024 : 900 }, colorScheme: scheme, reducedMotion: 'reduce', deviceScaleFactor: 1 });
    const p = await ctx.newPage(); const errs = [];
    p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)));
    p.on('requestfailed', r => errs.push('nenačteno ' + r.url())); p.on('response', r => r.status() >= 400 && errs.push(r.status() + ' ' + r.url()));
    await p.goto(base + (slug ? slug + '/' : ''), { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    const name = `${slug || 'uvod'}-${w}-${scheme}`;
    if (shots) {
      // právní texty jsou dlouhé: do snímku jde jen prvních 2600 px, měření běží na celé stránce
      const legal = SLUGS.indexOf(slug) > 12; const full = await p.evaluate(() => document.documentElement.scrollHeight);
      await p.screenshot({ path: path.join(out, name + '.jpg'), fullPage: true, type: 'jpeg', quality: 58, ...(legal ? { clip: { x: 0, y: 0, width: w, height: Math.min(full, 2600) } } : {}) });
      const plansEl = await p.$('.plans');
      if (plansEl && (slug === 'cenik' || slug === '')) { await p.addStyleTag({ content: '.top{position:static}' }); await plansEl.screenshot({ path: path.join(out, `cenik-tarify-${slug || 'uvod'}-${w}-${scheme}.png`) }); }
    }
    const m = await p.evaluate(() => {
      const de = document.documentElement;
      const wide = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.right > de.clientWidth + 1 && !e.closest('.tbl-wrap, .log, .sugg, pre, .vh, .skip'); }).slice(0, 4).map(e => e.tagName + '.' + e.className);
      const imgs = [...document.images].filter(i => !i.complete || !i.naturalWidth).length;
      // ceník: stejný řádek musí mít ve všech tarifech jedné řady stejnou výšku od horní hrany karty
      let plan = null; const plans = [...document.querySelectorAll('.plan')];
      if (plans.length) {
        const rows = plans.map(pl => { const t = pl.getBoundingClientRect().top; return { top: Math.round(t), offs: [...pl.querySelectorAll('.plan-name, .price, .yr, dl > div')].map(e => Math.round(e.getBoundingClientRect().top - t)), clip: [...pl.querySelectorAll('*')].some(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible') || pl.scrollWidth > pl.clientWidth + 1 }; });
        const byRow = {}; rows.forEach(r => (byRow[r.top] = byRow[r.top] || []).push(r));
        plan = { count: plans.length, perRow: Object.values(byRow).map(g => g.length), aligned: Object.values(byRow).every(g => g.every(r => r.offs.join() === g[0].offs.join())), cells: rows.every(r => r.offs.length === 11), overflow: rows.some(r => r.clip) };
      }
      const empty = [...document.querySelectorAll('.plan dd, .tbl td, .tbl th, .rows b')].filter(e => !e.textContent.trim()).length;
      return { overflowX: de.scrollWidth - de.clientWidth, wide, imgs, plan, empty, h1: document.querySelectorAll('h1').length, title: document.title };
    });
    await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    await p.addScriptTag({ content: axeSrc });
    const run = (sel) => p.evaluate(async (sel) => { const r = await axe.run(sel || document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }); return { v: r.violations.map(v => v.id + ' ×' + v.nodes.length + ' :: ' + v.nodes.slice(0, 2).map(n => n.target.join(' ') + ' – ' + ((n.any[0] || n.all[0] || n.none[0] || {}).message || '')).join(' | ')), passes: r.passes.length, inc: r.incomplete.map(i => i.id + ':' + i.nodes.length) }; }, sel);
    const ax = await run(null);
    if (w !== 1440) { // otevřená nabídka: zvlášť, aby nepřekrývala obsah při měření kontrastu
      await p.click('.menu-btn'); await p.waitForTimeout(80);
      const open = await run('.top'); ax.v.push(...open.v.map(x => 'nabídka: ' + x)); ax.inc.push(...open.inc.map(x => 'nabídka: ' + x)); ax.passes += open.passes;
      const menuOver = await p.evaluate(() => { const n = document.getElementById('menu'); return n.scrollWidth - n.clientWidth; }); if (menuOver > 0) ax.v.push('nabídka přetéká o ' + menuOver);
    }
    runs++; passes += ax.passes;
    const problems = [];
    if (m.overflowX > 0) problems.push('přetečení ' + m.overflowX + ' px'); if (m.wide.length) problems.push('mimo okno: ' + m.wide.join(', '));
    if (errs.length) problems.push('konzole: ' + errs.join(' ; ')); if (m.imgs) problems.push('obrázky: ' + m.imgs); if (m.h1 !== 1) problems.push('h1: ' + m.h1);
    if (m.empty) problems.push('prázdné buňky: ' + m.empty);
    if (m.plan && !(m.plan.aligned && m.plan.cells && !m.plan.overflow && m.plan.count === 4)) problems.push('ceník: ' + JSON.stringify(m.plan));
    if (ax.v.length) problems.push('axe: ' + ax.v.join(' || '));
    if (ax.inc.length) problems.push('axe neúplné: ' + ax.inc.join(','));
    if (problems.length) bad.push(name + ' → ' + problems.join(' ## '));
    if (m.plan && scheme === 'light') console.log(name, 'ceník v řadách', JSON.stringify(m.plan.perRow), 'zarovnáno', m.plan.aligned);
    await ctx.close();
  }
  await b.close();
  console.log(`Stavů: ${runs}, úspěšných pravidel axe celkem: ${passes}`);
  console.log(bad.length ? 'PROBLÉMY (' + bad.length + '):\n' + bad.join('\n') : 'BEZ PROBLÉMŮ: žádné přetečení, chyba v konzoli ani porušení axe.');
  process.exit(bad.filter(x => !/^[^→]+→ axe neúplné/.test(x)).length ? 1 : 0);
})();

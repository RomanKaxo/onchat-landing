// Přístupnost: axe-core (WCAG 2.0–2.2 A/AA) ve světlém i tmavém motivu, ve výchozím stavu i po předání člověku,
// a průchod klávesnicí. Spuštění: nice -n 19 ionice -c3 node tools/a11y.cjs
const path = require('path'), fs = require('fs');
const { chromium } = require(path.join(process.env.HOME, 'Projects/prezentace/node_modules/playwright'));
const axeSrc = fs.readFileSync(path.join(process.env.HOME, 'Projects/trimistri-app/node_modules/axe-core/axe.min.js'), 'utf8');
const url = process.argv[2] || 'http://127.0.0.1:4175/';
(async () => {
  const b = await chromium.launch(); const res = [];
  for (const w of [1440, 390]) for (const scheme of ['light', 'dark']) for (const state of ['vychozi', 'predani', 'vypadek']) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, colorScheme: scheme, reducedMotion: 'reduce' });
    const p = await ctx.newPage(); await p.goto(url); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    if (state === 'predani') { await p.click('#tab-shop'); await p.click('#w-sugg .chip >> nth=2'); await p.waitForTimeout(250); await p.click('.msg-act .chip-solid'); await p.click('#op-note'); await p.click('#op-reply'); await p.click('#op-close'); await p.waitForTimeout(200); }
    if (state === 'vypadek') { await p.check('#outage', { force: true }); await p.click('#w-sugg .chip >> nth=0'); await p.waitForTimeout(250); await p.click('#w-sugg .chip >> nth=0'); await p.waitForTimeout(250); }
    if (w === 390 && state === 'vychozi') await p.click('.menu-btn');
    await p.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    await p.addScriptTag({ content: axeSrc });
    const r = await p.evaluate(async () => { const r = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }); return { v: r.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, ex: v.nodes.slice(0, 3).map(n => n.target.join(' ') + ' :: ' + (n.any[0] && n.any[0].message || '')) })), passes: r.passes.length, incomplete: r.incomplete.map(i => i.id + ':' + i.nodes.length) }; });
    res.push({ w, scheme, state, violations: r.v, passes: r.passes, incomplete: r.incomplete });
    await ctx.close();
  }
  // Klávesnice
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); await p.goto(url); await p.waitForTimeout(2500);
  const order = [];
  for (let i = 0; i < 16; i++) { await p.keyboard.press('Tab'); order.push(await p.evaluate(() => { const a = document.activeElement; const o = getComputedStyle(a); return (a.id || a.textContent.trim().slice(0, 22) || a.tagName) + (o.outlineStyle !== 'none' && parseFloat(o.outlineWidth) >= 2 ? '' : ' [BEZ FOCUSU]'); })); }
  await p.focus('#tab-web'); await p.keyboard.press('ArrowRight');
  const tab = await p.evaluate(() => document.activeElement.id + '/' + document.activeElement.getAttribute('aria-selected') + '/' + document.getElementById('site-name').textContent);
  await p.focus('#w-in'); await p.keyboard.type('chci operátora'); await p.keyboard.press('Enter'); await p.waitForTimeout(1200);
  const status = await p.textContent('#in-status');
  await p.focus('#op-reply'); await p.keyboard.press('Enter'); const status2 = await p.textContent('#in-status');
  await p.focus('#w-in'); await p.keyboard.type('kolik to stojí?'); await p.keyboard.press('Enter'); await p.waitForTimeout(1000);
  const lastW = await p.evaluate(() => document.querySelector('#w-log').lastElementChild.textContent);
  res.push({ keyboard: { order, tab, afterTyped: status, afterReply: status2, botSilentAfterHandoff: lastW } });
  await b.close(); console.log(JSON.stringify(res, null, 1));
})();

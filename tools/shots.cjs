// Snímky a měření stránky. Spuštění: nice -n 19 ionice -c3 node tools/shots.cjs [url]
// Playwright se bere z ~/Projects/prezentace/node_modules (v projektu není nainstalovaný).
const path = require('path');
const { chromium } = require(path.join(process.env.HOME, 'Projects/prezentace/node_modules/playwright'));
const url = process.argv[2] || 'http://127.0.0.1:4175/';
const out = path.join(__dirname, '..', 'nahledy');
const only = process.argv[3];

async function settle(p) {
  await p.evaluate(async () => {
    await document.fonts.ready;
    const h = document.documentElement.scrollHeight;
    for (let y = 0; y < h; y += 500) { window.scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 60)); }
    window.scrollTo({ top: 0, behavior: 'instant' });
  });
  await p.waitForTimeout(1300);
}
async function measure(p) {
  return p.evaluate(() => {
    const de = document.documentElement;
    const lines = [...document.querySelectorAll('h1, h2.h2, .stage-head h2')].map(h => {
      const lh = parseFloat(getComputedStyle(h).lineHeight); return { t: h.textContent.trim().slice(0, 34), lines: Math.round(h.getBoundingClientRect().height / lh), px: Math.round(parseFloat(getComputedStyle(h).fontSize)) };
    });
    const small = [...document.querySelectorAll('a, button, input, summary, label.switch')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.height < 24 || r.width < 24); }).map(e => (e.textContent || e.id || e.className).trim().slice(0, 30));
    return { overflowX: de.scrollWidth - de.clientWidth, height: de.scrollHeight, fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family).filter((v, i, a) => a.indexOf(v) === i), lines, under24: small };
  });
}
(async () => {
  const b = await chromium.launch();
  const report = [];
  for (const w of [1440, 768, 390]) for (const scheme of ['light', 'dark']) {
    if (only && only !== `${w}-${scheme}`) continue;
    const ctx = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : w === 768 ? 1024 : 900 }, colorScheme: scheme, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)));
    await p.goto(url); await settle(p);
    await p.screenshot({ path: path.join(out, `${w}-${scheme}-uvod.png`) });
    await p.screenshot({ path: path.join(out, `${w}-${scheme}-cela.png`), fullPage: true });
    report.push({ w, scheme, errs, ...(await measure(p)) });
    await ctx.close();
  }
  if (!only) {
    // Omezený pohyb: nic se neposouvá, obsah je vidět hned
    for (const w of [1440, 390]) {
      const ctx = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, colorScheme: 'light', reducedMotion: 'reduce' });
      const p = await ctx.newPage(); await p.goto(url); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
      const hidden = await p.evaluate(() => [...document.querySelectorAll('.rv')].filter(e => getComputedStyle(e).opacity !== '1').length);
      await p.screenshot({ path: path.join(out, `${w}-light-omezeny-pohyb.png`), fullPage: true });
      report.push({ w, reducedMotion: true, hiddenAfterLoad: hidden });
      await ctx.close();
    }
    // Ukázka po předání člověku
    for (const [w, scheme] of [[1440, 'light'], [1440, 'dark'], [390, 'light']]) {
      const ctx = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, colorScheme: scheme });
      const p = await ctx.newPage(); await p.goto(url); await settle(p);
      await p.click('#tab-shop');
      await p.click('#w-sugg .chip >> nth=0'); await p.waitForTimeout(1300);
      await p.click('#w-sugg .chip >> nth=1'); await p.waitForTimeout(1300);
      await p.click('.msg-act .chip-solid'); await p.waitForTimeout(500);
      await p.click('#op-note'); await p.click('#op-reply'); await p.waitForTimeout(1200);
      await p.addStyleTag({ content: '.top{position:static}' });
      const el = await p.$('#ukazka'); await el.scrollIntoViewIfNeeded();
      await el.screenshot({ path: path.join(out, `${w}-${scheme}-ukazka-predani.png`) });
      await ctx.close();
    }
  }
  await b.close();
  console.log(JSON.stringify(report, null, 1));
})();

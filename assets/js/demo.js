/* ONChat landing: ukázka widgetu a schránky.
   Všechny odpovědi jsou přednastavené v tomto souboru. Skript nevolá žádný model ani server. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var root = document.documentElement;

  /* Motiv */
  var themeBtn = $('theme');
  if (themeBtn) themeBtn.addEventListener('click', function () {
    var cur = root.getAttribute('data-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    var next = cur === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('onchat-theme', next); } catch (e) {}
  });

  /* Nabídka na úzkých šířkách */
  var menuBtn = document.querySelector('.menu-btn'), menu = $('menu');
  if (menuBtn && menu) {
    var setMenu = function (open) { menu.classList.toggle('open', open); menuBtn.setAttribute('aria-expanded', String(open)); };
    menuBtn.addEventListener('click', function () { setMenu(!menu.classList.contains('open')); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); menuBtn.focus(); } });
  }

  /* Vstup prvků při posunu */
  var rv = document.querySelectorAll('.rv, .ret');
  if ('IntersectionObserver' in window && !reduce.matches) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

  /* Kopírování kódu */
  var copy = $('copy');
  if (copy) copy.addEventListener('click', function () {
    var text = $('code').textContent, label = copy.textContent;
    var done = function () { copy.textContent = copy.dataset.done; setTimeout(function () { copy.textContent = label; }, 1800); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () {});
    else { var r = document.createRange(); r.selectNodeContents($('code')); var s = getSelection(); s.removeAllRanges(); s.addRange(r); }
  });

  /* ---------- Ukázka ---------- */
  var wLog = $('w-log'), inLog = $('in-log');
  if (!wLog || !inLog) return;

  var SC = {
    web: {
      site: 'Truhlářství Habr', tag: 'smyšlená firma', h: 'Nábytek z masivu na míru', p: 'Kuchyně, schody a vestavěné skříně. Navrhneme, vyrobíme, namontujeme.', nav: 'Služby · Jak pracujeme · Realizace · Kontakt', sub: 'AI, odpovídá z podkladů webu', operator: 'Jana',
      q: [
        { t: 'Děláte kuchyně na míru?', k: ['kuchyn', 'na miru'], a: 'Ano. Kuchyně na míru navrhujeme, vyrábíme i montujeme. Zaměření u vás doma je součástí nabídky.', src: ['Služby', '/sluzby'], faq: true },
        { t: 'Jak dlouho trvá výroba?', k: ['jak dlouho', 'termin', 'vyrob', 'kdy'], a: 'Obvykle 6 až 8 týdnů od schválení návrhu. Přesný termín dostanete v nabídce.', src: ['Jak pracujeme', '/jak-pracujeme'] },
        { t: 'Kolik stojí dubové schody?', k: ['schod', 'kolik', 'cena', 'stoji'], unknown: 'Cenu schodů v podkladech nemám a odhadovat ji nebudu. Mám vás předat kolegovi, který připraví nabídku?' }
      ],
      reply: 'Dobrý den, tady Jana z Truhlářství Habr. Cenu schodů počítáme podle zaměření. Pošlete mi prosím rozměry a ozvu se s nabídkou.',
      note: 'Zájem o dubové schody. Poslat podklady k zaměření.'
    },
    shop: {
      site: 'Kávový e-shop Zrnko', tag: 'smyšlený e-shop', h: 'Výběrová káva pražená každý týden', p: 'Zrnková i mletá, do druhého dne na cestě k vám.', nav: 'Káva · Příslušenství · Doprava · Obchodní podmínky', sub: 'AI, odpovídá z podkladů e‑shopu', operator: 'Petr',
      q: [
        { t: 'Kdy mi přijde objednávka?', k: ['kdy', 'doruc', 'doprav', 'prijde'], a: 'Zboží skladem odesíláme do druhého pracovního dne. Doručení pak trvá obvykle 1 až 2 pracovní dny.', src: ['Doprava a platba', '/doprava'], faq: true },
        { t: 'Můžu zboží vrátit?', k: ['vrat', 'reklam', 'odstoup'], a: 'Ano, do 14 dnů od převzetí bez udání důvodu. Otevřenou kávu vrátit nelze.', src: ['Obchodní podmínky, čl. 5', '/obchodni-podminky'] },
        { t: 'Kde je moje objednávka 1184?', k: ['objednavk', 'kde je', 'stav', 'zasilk'], unknown: 'K objednávkám přístup nemám, vidím jen veřejné podklady e‑shopu. Mám vás předat kolegovi, který stav dohledá?' }
      ],
      reply: 'Dobrý den, tady Petr ze Zrnka. Objednávku 1184 jsme dnes ráno předali dopravci, sledovací odkaz vám posílám e‑mailem.',
      note: 'Objednávka 1184, dotaz na stav. Ověřeno u dopravce.'
    },
    help: {
      site: 'Účetní aplikace Saldo', tag: 'smyšlená služba', h: 'Faktury a účetnictví bez papírů', p: 'Vystavení faktury, přehled plateb a podklady pro účetní.', nav: 'Funkce · Ceník · Nápověda · Přihlášení', sub: 'AI, odpovídá z nápovědy', operator: 'Eva',
      q: [
        { t: 'Jak změním fakturační údaje?', k: ['faktur', 'udaje', 'zmen'], a: 'V Nastavení otevřete Fakturace a zvolte Upravit údaje. Změna se projeví na další faktuře.', src: ['Nápověda: Fakturace', '/napoveda/fakturace'], faq: true },
        { t: 'Mluvím s člověkem?', k: ['jsi clovek', 'jste clovek', 'robot', 'jsi ai', 's clovekem?', 'mluvim'], a: 'Ne, jsem AI asistent. Odpovídám z nápovědy této služby a kdykoli vás můžu předat člověku.' },
        { t: 'Chci mluvit s člověkem', handoff: true }
      ],
      reply: 'Dobrý den, tady Eva z podpory Salda. Jsem tu, s čím vám můžu pomoct?',
      note: 'Návštěvník chtěl rovnou člověka. Bez dalšího kontextu.'
    }
  };

  var st, timers = [];
  var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var later = function (fn, ms) { var t = setTimeout(fn, reduce.matches ? Math.min(ms, 60) : ms); timers.push(t); };
  var el = function (cls, text) { var d = document.createElement('div'); d.className = cls; if (text) d.textContent = text; return d; };
  var who = function (node, label) { var s = document.createElement('span'); s.className = 'who'; s.textContent = label; node.prepend(s); };
  var bottom = function (log) { log.scrollTop = log.scrollHeight; };
  var put = function (log, node) { log.appendChild(node); bottom(log); return node; };

  function visitor(text) {
    put(wLog, el('msg msg-v', text));
    var m = el('msg msg-b', text); who(m, 'Návštěvník'); put(inLog, m);
  }
  function bot(text, src, label) {
    var m = el('msg msg-b', text); who(m, label || 'Asistent · AI');
    if (src) {
      var c = document.createElement('span'); c.className = 'cite';
      var i = document.createElement('span'); i.append('Zdroj: ');
      var b = document.createElement('b'); b.textContent = src[0]; i.append(b, ' · ' + src[1]); c.append(i); m.append(c);
    }
    put(wLog, m);
    var o = el('msg msg-v', text);
    who(o, label ? (/náhradní/.test(label) ? 'Bot · náhradní režim' : 'Bot · šablona FAQ') : (src ? 'Bot · podklad ' + src[0] : 'Bot · bez podkladu')); put(inLog, o);
    return m;
  }
  function sys(text) { put(wLog, el('msg msg-s', text)); put(inLog, el('msg msg-s', text)); }
  function typing(then, ms) {
    var t = el('typing'); t.setAttribute('aria-hidden', 'true'); t.innerHTML = '<i></i><i></i><i></i>'; put(wLog, t);
    later(function () { t.remove(); then(); }, ms || 750);
  }

  function setStatus(s) {
    st.status = s;
    var labels = { bot: 'U bota', waiting: 'Čeká na člověka', mine: 'Moje', closed: 'Uzavřené' };
    var pill = $('in-status'); pill.dataset.s = s; pill.textContent = labels[s];
    pill.classList.remove('pop'); void pill.offsetWidth; pill.classList.add('pop');
    ['bot', 'waiting', 'mine', 'closed'].forEach(function (k) {
      var f = $('f-' + k); f.classList.toggle('on', k === s); f.classList.toggle('alert', k === 'waiting' && s === 'waiting');
      f.querySelector('b').textContent = k === s ? '1' : '0';
      if (k === s) { f.classList.remove('flash'); void f.offsetWidth; f.classList.add('flash'); }
    });
    $('op-reply').disabled = s !== 'waiting';
    $('op-close').disabled = s !== 'mine';
    var hints = {
      bot: 'Dokud odpovídá bot, jen přihlížíte. Zeptejte se ve widgetu na něco, co v podkladech není.',
      waiting: 'Konverzace čeká na vás. Bot mlčí, dokud ji nepřevezmete.',
      mine: 'Konverzace je vaše. Návštěvník vidí, že odpovídá člověk.',
      closed: 'Uzavřeno. Konverzace zůstane v historii do konce retenční lhůty.'
    };
    $('in-hint').textContent = hints[s];
    var inp = $('w-in'); inp.disabled = s === 'closed';
    renderSugg();
  }

  function renderSugg() {
    var box = $('w-sugg'); box.textContent = '';
    if (st.status !== 'bot' || st.busy) { bottom(wLog); return; }
    SC[st.sc].q.forEach(function (q, i) {
      if (st.asked[i]) return;
      var b = document.createElement('button'); b.type = 'button'; b.className = 'chip'; b.textContent = q.t;
      b.addEventListener('click', function () { ask(q.t, i); });
      box.appendChild(b);
    });
    bottom(wLog);
  }

  function handoff(reason) {
    sys(reason || 'Konverzace předána člověku. Bot teď mlčí.');
    st.waitFrom = Date.now();
    setStatus('waiting');
  }
  function offer(text) {
    var m = bot(text);
    var act = el('msg-act');
    var yes = document.createElement('button'); yes.type = 'button'; yes.className = 'chip chip-solid'; yes.textContent = 'Předat člověku';
    var no = document.createElement('button'); no.type = 'button'; no.className = 'chip'; no.textContent = 'Ne, díky';
    yes.addEventListener('click', function () { act.remove(); visitor('Ano, předejte mě prosím.'); handoff(); });
    no.addEventListener('click', function () { act.remove(); visitor('Ne, díky.'); st.busy = true; renderSugg(); typing(function () { bot('Dobře. Kdyby něco, napište „člověk“ a předám vás.'); st.busy = false; renderSugg(); }, 500); });
    act.append(yes, no); m.append(act); bottom(wLog);
  }

  function ask(text, idx) {
    if (st.status === 'closed' || st.busy) return;
    visitor(text);
    if (st.status !== 'bot') return; // bot mlčí, čeká se na člověka
    var sc = SC[st.sc], n = norm(text), q = null;
    if (idx != null) { q = sc.q[idx]; st.asked[idx] = true; }
    else if (/clovek|operator|podpor|kolega|kolegy/.test(n) && !/\?$/.test(n.trim())) q = { handoff: true };
    else sc.q.some(function (c, i) { if (c.k && c.k.some(function (k) { return n.indexOf(k) > -1; })) { q = c; st.asked[i] = true; return true; } return false; });
    st.busy = true; renderSugg();
    var out = $('outage').checked;
    typing(function () {
      st.busy = false;
      if (q && q.handoff) return handoff();
      if (out) {
        if (q && q.faq) bot(q.a, q.src, 'Asistent · šablona FAQ, bez AI');
        else { bot('AI asistent teď není dostupný. Předávám vás kolegům, odpoví vám člověk.', null, 'Asistent · náhradní režim'); return handoff('Výpadek modelu (simulace). Konverzace předána člověku.'); }
      }
      else if (q && q.a) bot(q.a, q.src);
      else offer(q && q.unknown ? q.unknown : 'Tohle v podkladech nemám, tak nebudu hádat. Mám vás předat kolegovi?');
      renderSugg();
    }, out ? 450 : 800);
  }

  function fmt(ms) { var s = Math.max(1, Math.round(ms / 1000)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }

  $('op-reply').addEventListener('click', function () {
    var sc = SC[st.sc];
    $('m-first').textContent = fmt(Date.now() - st.waitFrom);
    var m = el('msg msg-h', sc.reply); who(m, sc.operator + ' · člověk'); put(wLog, m);
    var o = el('msg msg-v', sc.reply); who(o, 'Vy (' + sc.operator + ')'); put(inLog, o);
    setStatus('mine');
  });
  $('op-note').addEventListener('click', function () {
    var n = el('msg msg-n', SC[st.sc].note); who(n, 'Interní poznámka · návštěvník ji nevidí'); put(inLog, n);
    this.disabled = true;
  });
  $('op-close').addEventListener('click', function () {
    sys('Konverzace uzavřena.');
    setStatus('closed');
    var m = el('msg msg-h', 'Jak jste byli spokojeni?'); who(m, 'Hodnocení');
    var r = el('rate'); r.setAttribute('role', 'group'); r.setAttribute('aria-label', 'Hodnocení 1 až 5');
    [1, 2, 3, 4, 5].forEach(function (v) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = v; b.setAttribute('aria-label', v + ' z 5');
      b.addEventListener('click', function () { r.remove(); m.append(' Děkujeme, ' + v + ' z 5.'); $('m-csat').textContent = v + ' / 5'; });
      r.appendChild(b);
    });
    m.append(r); put(wLog, m);
  });

  $('w-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var inp = $('w-in'), v = inp.value.trim();
    if (!v) return; inp.value = ''; ask(v, null);
  });
  $('w-reset').addEventListener('click', function () { start(st.sc); $('w-in').focus(); });

  function start(sc) {
    timers.forEach(clearTimeout); timers = [];
    st = { sc: sc, status: 'bot', asked: {}, busy: false, waitFrom: 0 };
    var c = SC[sc];
    wLog.textContent = ''; inLog.textContent = '';
    $('site-name').textContent = c.site; $('site-tag').textContent = c.tag;
    $('site-h').textContent = c.h; $('site-p').textContent = c.p; $('site-nav').textContent = c.nav.split(' · ').join('\n');
    $('w-sub').textContent = c.sub; $('in-site').textContent = c.site + ' · ukázková konverzace';
    $('m-first').textContent = '–'; $('m-csat').textContent = '–';
    $('op-note').disabled = false;
    put(inLog, el('msg msg-s', 'Nová konverzace z widgetu'));
    var hi = el('msg msg-b', 'Dobrý den, tady asistent webu ' + c.site + '. S čím vám poradím?'); who(hi, 'Asistent · AI'); put(wLog, hi);
    setStatus('bot');
    $('in-status').classList.remove('pop');
    document.querySelectorAll('.in-f').forEach(function (f) { f.classList.remove('flash'); });
  }

  /* Záložky scénářů: šipky, Home, End */
  var tabs = [].slice.call(document.querySelectorAll('.tabs [role="tab"]'));
  function pick(tab, focus) {
    tabs.forEach(function (t) { var on = t === tab; t.setAttribute('aria-selected', String(on)); t.tabIndex = on ? 0 : -1; });
    $('demo').setAttribute('aria-labelledby', tab.id);
    if (focus) tab.focus();
    start(tab.dataset.sc);
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { pick(t); });
    t.addEventListener('keydown', function (e) {
      var j = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : null;
      if (j == null) return; e.preventDefault(); pick(tabs[(j + tabs.length) % tabs.length], true);
    });
  });
  $('outage').addEventListener('change', function () { start(st.sc); });

  start('web');
  // Při prvním načtení se sama položí první otázka, aby byla hned vidět odpověď se zdrojem.
  later(function () { if (st.sc === 'web' && st.status === 'bot' && !st.asked[0] && !st.busy) ask(SC.web.q[0].t, 0); }, 900);
})();

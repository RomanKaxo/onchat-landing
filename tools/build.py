#!/usr/bin/env python3
"""Sestaví web ONChat ze zdrojů v src/.

    python3 tools/build.py

Každá stránka dostane stejnou hlavičku, patičku, navigaci a strukturovaná data.
Obsah stránek je v src/pages/<slug>.html, převzaté právní texty v src/legal/<slug>.html
(znění staženo z onchat.cz 26. 11. 2026, skript ho nemění, jen obalí tabulky a doplní odkazy).
Výstup: index.html a <slug>/index.html v kořeni repozitáře.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LIVE = "https://onchat.cz"
READ = "26.&nbsp;11.&nbsp;2026"

# slug, název v navigaci a drobečcích, <title>, popis, typ
PAGES = [
    ("", "ONChat", "ONChat: webový chat s AI asistentem a schránkou pro tým",
     "ONChat je chat na web a e-shop. AI asistent odpovídá z vašich podkladů, přizná, že je AI, a když neví, předá konverzaci člověku do sdílené schránky. Ceník v korunách.", "home"),
    ("funkce", "Funkce", "Funkce ONChatu a jejich stav",
     "Přehled funkcí ONChatu: AI chatbot se znalostní bází, předání člověku, live chat, helpdesk, šablony odpovědí, statistiky a nástroje pro GDPR. U každé funkce stav.", "page"),
    ("ai-chatbot", "AI chatbot", "AI chatbot pro web a e-shop, který odpovídá z vašich podkladů",
     "AI chatbot ONChat odpovídá jen z vašich podkladů, přizná, že je AI, a ve správnou chvíli předá konverzaci člověku.", "page"),
    ("live-chat", "Live chat", "Live chat na web bez cookies třetích stran",
     "Lehký live chat widget pro váš web. Bez cookies třetích stran, s vlastní barvou a češtinou jako výchozím jazykem.", "page"),
    ("helpdesk", "Helpdesk", "Helpdesk a sdílená schránka pro tým",
     "Všechny konverzace na jednom místě: přiřazení, priority, interní poznámky, šablony odpovědí a hodnocení spokojenosti.", "page"),
    ("integrace", "Integrace", "Integrace ONChatu: co běží a co plánujeme",
     "ONChat vložíte na libovolný web jedním skriptem. Shoptet, WooCommerce, Upgates, Shopify, e-mail, webhooky a API jsou v plánu.", "page"),
    ("cenik", "Ceník", "Ceník ONChatu v korunách",
     "Ceník ONChatu: Zdarma, Start za 390 Kč, Pro za 990 Kč a Business za 2 490 Kč měsíčně. AI konverzace v ceně tarifu, bez poplatku za operátora navíc.", "page"),
    ("srovnani", "Srovnání", "Srovnání cen AI konverzace: ONChat a alternativy",
     "Jak účtují AI zahraniční i české nástroje pro chat a podporu a kolik stojí AI konverzace v ONChatu. Podle veřejných ceníků k 7. 11. 2026.", "page"),
    ("dokumentace", "Dokumentace", "Dokumentace ONChatu: widget, znalosti, předání, retence",
     "Jak vložit widget, naučit bota znalosti, nastavit povolené domény a pracovat se schránkou.", "page"),
    ("bezpecnost", "Bezpečnost a GDPR", "Bezpečnost a GDPR v ONChatu",
     "Šifrované přepisy, retence podle vašeho nastavení, export a výmaz konverzací, zpracovatelská smlouva a upozornění na AI podle AI Actu.", "page"),
    ("ai-transparentnost", "Transparentnost AI", "Transparentnost AI: návštěvník ví, že mluví s AI",
     "Jak ONChat plní čl. 50 nařízení EU o umělé inteligenci: návštěvník vždy ví, že mluví s AI, a může požádat o člověka.", "page"),
    ("o-nas", "O nás", "O nás: kdo ONChat provozuje",
     "ONChat je samostatná služba z ekosystému ONhost × Stanektech. Kdo ji provozuje a jak nás kontaktovat.", "page"),
    ("kontakt", "Kontakt", "Kontakt na ONChat",
     "Napište nám na info@onchat.cz. Odpovídáme e-mailem v pracovní dny.", "page"),
    ("obchodni-podminky", "Obchodní podmínky", "Obchodní podmínky služby ONChat", "Obchodní podmínky služby ONChat, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("ochrana-udaju", "Ochrana osobních údajů", "Zásady ochrany osobních údajů ONChat", "Zásady ochrany osobních údajů služby ONChat, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("zpracovatelska-smlouva", "Zpracovatelská smlouva", "Smlouva o zpracování osobních údajů ONChat", "Smlouva o zpracování osobních údajů podle čl. 28 GDPR, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("subzpracovatele", "Subzpracovatelé", "Seznam subzpracovatelů ONChat", "Seznam subzpracovatelů služby ONChat, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("cookies", "Cookies", "Zásady cookies a úložiště prohlížeče ONChat", "Zásady používání cookies a úložiště prohlížeče, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("pravidla-ai", "Pravidla transparentnosti AI", "Pravidla transparentnosti AI v ONChatu", "Transparentnost umělé inteligence v ONChatu, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("reklamacni-rad", "Reklamační řád", "Reklamační řád služby ONChat", "Reklamační řád služby ONChat, znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
    ("podminky-vlastniho-klice", "Vlastní API klíč", "Podmínky používání vlastního API klíče v ONChatu", "Podmínky používání vlastního API klíče (BYOK), znění převzaté z onchat.cz k 26. 11. 2026. Návrh před kontrolou advokátem.", "legal"),
]
NAMES = {p[0]: p[1] for p in PAGES}

NAV = [("funkce", "Funkce"), ("ai-chatbot", "AI chatbot"), ("live-chat", "Live chat"), ("helpdesk", "Helpdesk"),
       ("cenik", "Ceník"), ("bezpecnost", "Bezpečnost"), ("kontakt", "Kontakt")]
FOOT = [
    ("Produkt", [("funkce", "Funkce"), ("ai-chatbot", "AI chatbot"), ("live-chat", "Live chat"), ("helpdesk", "Helpdesk"),
                 ("integrace", "Integrace"), ("cenik", "Ceník"), ("srovnani", "Srovnání"), ("dokumentace", "Dokumentace")]),
    ("Důvěra", [("bezpecnost", "Bezpečnost a GDPR"), ("ai-transparentnost", "Transparentnost AI"), ("pravidla-ai", "Pravidla AI"),
                ("zpracovatelska-smlouva", "Zpracovatelská smlouva"), ("subzpracovatele", "Subzpracovatelé"), ("cookies", "Cookies")]),
    ("Firma", [("o-nas", "O nás"), ("kontakt", "Kontakt"), ("obchodni-podminky", "Obchodní podmínky"), ("ochrana-udaju", "Ochrana osobních údajů"),
               ("reklamacni-rad", "Reklamační řád"), ("podminky-vlastniho-klice", "Vlastní API klíč")]),
]
LEGAL_ORDER = ["obchodni-podminky", "ochrana-udaju", "zpracovatelska-smlouva", "subzpracovatele", "cookies", "pravidla-ai", "reklamacni-rad", "podminky-vlastniho-klice"]

SYMBOL = (SRC / "logo-symbol.html").read_text(encoding="utf-8").strip()

# Ceník: jediný zdroj pro úvodní stránku, /cenik i strukturovaná data. Hodnoty podle onchat.cz/cenik, 26. 11. 2026.
PLANS = [
    dict(name="Zdarma", price="0", year=None, top=False,
         rows=["50", "1", "1", "do 50 tis. znaků", "Claude Haiku <small>rychlý</small>", "Live chat a AI bot <small>s patičkou „Běží na OnChatu“</small>", "až 30 dní", "AI chat běží dál s&nbsp;lidmi <small>bez navýšení</small>"]),
    dict(name="Start", price="390", year="3&nbsp;900", top=False,
         rows=["300", "2", "3", "do 500 tis. znaků", "Claude Haiku <small>rychlý</small>", "Helpdesk, šablony, přiřazení", "až 180 dní", "Navýšení 2,00&nbsp;Kč <small>za konverzaci</small>"]),
    dict(name="Pro", price="990", year="9&nbsp;900", top=True,
         rows=["1&nbsp;500", "5", "10", "do 3&nbsp;000 tis. znaků", "Claude Sonnet <small>přesnější</small>", "Helpdesk, šablony, přiřazení", "až 365 dní", "Navýšení 1,50&nbsp;Kč <small>za konverzaci</small>"]),
    dict(name="Business", price="2&nbsp;490", year="24&nbsp;900", top=False,
         rows=["5&nbsp;000", "20", "Bez limitu <small>fair use</small>", "do 15&nbsp;000 tis. znaků", "Claude Sonnet <small>přesnější</small>", "Helpdesk, šablony, přiřazení", "až 730 dní", "Navýšení 1,00&nbsp;Kč <small>za konverzaci</small>"]),
]
PLAN_LABELS = ["AI konverzací měsíčně", "Boti a widgety", "Operátoři v ceně", "Znalosti", "Model", "Funkce", "Retence přepisů", "Po vyčerpání balíku"]


def plans(level):
    out = ['<div class="plans">']
    for p in PLANS:
        out.append(f'  <article class="plan{" is-top" if p["top"] else ""}">')
        out.append(f'    <{level} class="plan-name">{p["name"]}</{level}>')
        out.append(f'    <p class="price num">{p["price"]}&nbsp;Kč <small>/ měsíc</small></p>')
        out.append('    <p class="yr">' + (f'Ročně <b>{p["year"]}&nbsp;Kč</b>, 2&nbsp;měsíce zdarma' if p["year"] else "Navždy zdarma") + "</p>")
        out.append("    <dl>")
        for i, (label, val) in enumerate(zip(PLAN_LABELS, p["rows"])):
            out.append(f'      <div{" class=\"big\"" if i == 0 else ""}><dt>{label}</dt><dd>{val}</dd></div>')
        out.append("    </dl>")
        out.append("  </article>")
    out.append("</div>")
    return "\n".join(out)


LEGEND = '''<ul class="legend-inline" aria-label="Legenda stavů">
  <li><span class="st st-run">Běží</span><span>Onchat.cz to k&nbsp;26.&nbsp;11.&nbsp;2026 uvádí jako dostupné. Kód aplikace jsme sami neprocházeli.</span></li>
  <li><span class="st st-code">Připraveno v kódu</span><span>Hotové za příznakem nebo ve zkušebním provozu.</span></li>
  <li><span class="st st-plan">Plánujeme</span><span>Bez termínu, dokud ho ONHOST nepotvrdí.</span></li>
  <li><span class="st st-check">Ověřujeme</span><span>Zmiňují to podmínky nebo zadání, chování v&nbsp;produktu ještě potvrdíme.</span></li>
</ul>'''

CODE = '''<div class="codebox">
  <div class="codebox-top"><span>Kód widgetu</span><button class="copy" type="button" id="copy" data-done="Zkopírováno">Kopírovat</button></div>
  <pre id="code" tabindex="0" role="group" aria-label="Kód pro vložení widgetu"><code>&lt;<span class="t">script</span> <span class="a">src</span>="https://onchat.cz/widget.js" <span class="a">data-bot</span>="VÁŠ_KLÍČ" <span class="a">async</span>&gt;&lt;/<span class="t">script</span>&gt;</code></pre>
  <p class="codebox-note"><b>VÁŠ_KLÍČ</b> dostanete v&nbsp;aplikaci u&nbsp;svého bota. Kód vložte před konec značky body.</p>
</div>'''


def cta(r):
    return f'''<section class="close" aria-labelledby="zaver-h">
  <div class="wrap close-grid">
    <h2 class="h2" id="zaver-h">Dejte mu podklady a&nbsp;zkuste, co odpoví</h2>
    <div class="close-side">
      <p>Tarif zdarma je bez platební karty. Zpracovatelská smlouva je součástí služby.</p>
      <div class="hero-cta">
        <a class="btn btn-ink" href="{r}kontakt/">Chci přístup mezi prvními</a>
        <a class="btn btn-ink" href="{r}cenik/">Projít ceník</a>
      </div>
    </div>
  </div>
</section>'''


def url(r, slug):
    return (r or "./") if slug == "" else f"{r}{slug}/"


def header(r, slug):
    links = "\n".join(f'      <a href="{url(r, s)}"{" aria-current=\"page\"" if s == slug else ""}>{n}</a>' for s, n in NAV)
    return f'''<header class="top">
  <div class="wrap">
    <a class="logo" href="{url(r, "")}" aria-label="ONChat, úvodní stránka">
      <svg viewBox="0 0 2009.6 560" width="108" height="30" aria-hidden="true"><use href="#logo"/></svg>
    </a>
    <nav class="nav" id="menu" aria-label="Hlavní">
{links}
    </nav>
    <div class="top-actions">
      <button class="icon-btn theme" type="button" id="theme" aria-label="Přepnout světlý a tmavý motiv">
        <svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>
        <svg class="moon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.6 14.6A8.6 8.6 0 0 1 9.4 3.4a.7.7 0 0 0-.9-.9 9.9 9.9 0 1 0 13 13 .7.7 0 0 0-.9-.9Z"/></svg>
      </button>
      <a class="btn" href="{url(r, "kontakt")}">Chci přístup</a>
      <button class="icon-btn menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Nabídka">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>
      </button>
    </div>
  </div>
</header>'''


def footer(r, slug):
    cols = []
    for title, items in FOOT:
        lis = "\n".join(f'        <li><a href="{url(r, s)}"{" aria-current=\"page\"" if s == slug else ""}>{n}</a></li>' for s, n in items)
        if title == "Firma":
            lis += f'\n        <li><a href="{LIVE}/prihlaseni">Přihlášení na onchat.cz</a></li>'
        cols.append(f'    <nav aria-label="{title}">\n      <h2>{title}</h2>\n      <ul>\n{lis}\n      </ul>\n    </nav>')
    return f'''<footer class="foot">
  <div class="wrap foot-grid">
    <div class="foot-about">
      <strong>ONChat</strong>
      <p>Webový chat, AI asistent a&nbsp;sdílená schránka podpory. Samostatná služba z&nbsp;ekosystému ONHOST.</p>
      <p>Provozovatel: Adrian Staněk, IČO&nbsp;08094616, neplátce DPH. Ceny jsou konečné.</p>
    </div>
{chr(10).join(cols)}
    <div class="foot-mark" aria-hidden="true"><svg viewBox="0 0 2009.6 560"><use href="#logo"/></svg></div>
    <p class="foot-legal"><span>Návrh webu. Fakta podle onchat.cz ke dni {READ}.</span><span>Ukázka konverzace je přednastavená a&nbsp;nevolá žádný model.</span></p>
  </div>
</footer>'''


def text_of(fragment):
    t = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def faq_schema(body):
    items = []
    for m in re.finditer(r"<summary>(.*?)</summary>\s*<div class=\"a\">\s*<p>(.*?)</p>", body, re.S):
        items.append({"@type": "Question", "name": text_of(m.group(1)), "acceptedAnswer": {"@type": "Answer", "text": text_of(m.group(2))}})
    return items


def schema(slug, name, title, desc, kind, body):
    page_url = f"{LIVE}/{slug}" if slug else f"{LIVE}/"
    graph = [{"@type": "WebSite", "@id": f"{LIVE}/#web", "url": f"{LIVE}/", "name": "ONChat", "inLanguage": "cs-CZ"}]
    app = {"@type": "SoftwareApplication", "@id": f"{LIVE}/#aplikace", "name": "ONChat", "url": f"{LIVE}/",
           "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "inLanguage": "cs-CZ",
           "description": "Webový chat s AI asistentem, který odpovídá z podkladů firmy, a sdílená schránka pro předání konverzace člověku.",
           "offers": [{"@type": "Offer", "name": p["name"], "price": p["price"].replace("&nbsp;", ""), "priceCurrency": "CZK", "url": f"{LIVE}/cenik"} for p in PLANS]}
    if slug == "":
        graph.append(app)
    else:
        graph.append({"@type": "WebPage", "@id": f"{page_url}#stranka", "url": page_url, "name": title, "description": desc,
                      "inLanguage": "cs-CZ", "isPartOf": {"@id": f"{LIVE}/#web"}, "breadcrumb": {"@id": f"{page_url}#drobecky"}})
        graph.append({"@type": "BreadcrumbList", "@id": f"{page_url}#drobecky", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ONChat", "item": f"{LIVE}/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": page_url}]})
        if slug == "cenik":
            graph.append(app)
        if slug in ("o-nas", "kontakt"):
            graph.append({"@type": "Organization", "@id": f"{LIVE}/#provozovatel", "name": "ONChat", "url": f"{LIVE}/", "email": "info@onchat.cz"})
    faq = faq_schema(body)
    if faq:
        graph.append({"@type": "FAQPage", "@id": f"{page_url}#otazky", "mainEntity": faq})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def crumbs(r, name):
    return f'<nav class="crumbs" aria-label="Drobečková navigace"><ol><li><a href="{url(r, "")}">ONChat</a></li><li><span aria-current="page">{name}</span></li></ol></nav>'


def legal_body(r, slug, name):
    raw = (SRC / "legal" / f"{slug}.html").read_text(encoding="utf-8")
    h1 = re.search(r"<h1>(.*?)</h1>", raw, re.S).group(1)
    body = re.sub(r"<h1>.*?</h1>\s*", "", raw, count=1, flags=re.S)
    n = [0]

    def wrap(m):
        n[0] += 1
        return f'<div class="tbl-wrap" tabindex="0" role="region" aria-label="Tabulka {n[0]}">{m.group(0)}</div>'
    body = re.sub(r"<table>.*?</table>", wrap, body, flags=re.S)
    body = body.replace("<hr />", "<hr>")
    nav = "\n".join(f'      <li><a href="{url(r, s)}"{" aria-current=\"page\"" if s == slug else ""}>{NAMES[s]}</a></li>' for s in LEGAL_ORDER)
    return f'''<section class="phero phero-legal">
  <div class="wrap">
    {crumbs(r, name)}
    <div class="phero-grid">
      <h1>{h1}</h1>
      <div class="phero-side">
        <p class="src">Převzato z&nbsp;onchat.cz k&nbsp;{READ}. Znění je beze změny, originál: <a href="{LIVE}/{slug}">onchat.cz/{slug}</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-first sec-last">
  <div class="wrap legal">
    <nav class="legal-nav" aria-label="Právní dokumenty">
      <h2>Právní dokumenty</h2>
      <ul>
{nav}
      </ul>
    </nav>
    <article class="prose">
{body.strip()}
<p class="muted small">Provozovatel: Adrian Staněk, IČO 08094616, neplátce DPH. Kontakt: <a href="mailto:info@onchat.cz">info@onchat.cz</a>.</p>
    </article>
  </div>
</section>'''


def render(slug, name, title, desc, kind):
    r = "" if slug == "" else "../"
    if kind == "legal":
        body = legal_body(r, slug, name)
    else:
        body = (SRC / "pages" / f"{slug or 'index'}.html").read_text(encoding="utf-8")
        body = (body.replace("{{PLANS_H3}}", plans("h3")).replace("{{PLANS_H2}}", plans("h2")).replace("{{LEGEND}}", LEGEND)
                .replace("{{CODE}}", CODE).replace("{{CTA}}", cta(r)).replace("{{CRUMBS}}", crumbs(r, name)).replace("{{R}}", r).replace("{{READ}}", READ))
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", body)
    if left:
        sys.exit(f"{slug}: nenahrazené značky {left}")
    canon = f"{LIVE}/{slug}" if slug else f"{LIVE}/"
    og_title = "ONChat: chat, který ví, odkud to ví" if slug == "" else f"{title} · ONChat" if "ONChat" not in title else title
    full_title = title if "ONChat" in title else f"{title} · ONChat"
    return f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<!-- NÁVRH: dokud web neschválí ONHOST, zůstává mimo index. Při spuštění řádek odstranit. -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="ONChat">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{html.escape(og_title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:image" content="{LIVE}/assets/img/onchat-logo-1200.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B0F1D" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon-180.png">
<link rel="preload" href="{r}assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script src="{r}assets/js/theme.js"></script>
<link rel="stylesheet" href="{r}assets/css/site.css">
<script type="application/ld+json">
{schema(slug, name, full_title, desc, kind, body)}
</script>
</head>
<body>
<a class="skip" href="#obsah">Přeskočit na obsah</a>

{SYMBOL}

{header(r, slug)}

<main id="obsah">

{body.strip()}

</main>

{footer(r, slug)}

<script src="{r}assets/js/demo.js" defer></script>
</body>
</html>
'''


def main():
    for slug, name, title, desc, kind in PAGES:
        out = ROOT / "index.html" if slug == "" else ROOT / slug / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(render(slug, name, title, desc, kind), encoding="utf-8")
        print(f"{'/' + slug:28} {out.stat().st_size:>7} B")
    # 404 pro GitHub Pages není potřeba; .nojekyll zajistí, že se soubory servírují tak, jak jsou
    (ROOT / ".nojekyll").touch()


if __name__ == "__main__":
    main()

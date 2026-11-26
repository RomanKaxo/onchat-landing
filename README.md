# ONChat landing (návrh)

Statická úvodní stránka pro ONChat (onchat.cz), produkt ekosystému ONHOST. Jeden soubor HTML, jeden CSS, dva malé skripty, žádný build a žádné závislosti. Návrh k posouzení, nikde není nasazený.

## Spuštění

```bash
cd ~/Projects/onchat-landing
python3 -m http.server 4175 --bind 127.0.0.1
# http://127.0.0.1:4175/
```

## Kontroly

```bash
python3 tools/kontrast.py                          # kontrast barevných dvojic, WCAG AA
nice -n 19 ionice -c3 node tools/shots.cjs         # snímky do nahledy/ a měření (přetečení, řádky nadpisů)
nice -n 19 ionice -c3 node tools/a11y.cjs          # axe-core ve 12 stavech a průchod klávesnicí
```

Skripty v `tools/` berou Playwright z `~/Projects/prezentace/node_modules` a axe-core z `~/Projects/trimistri-app/node_modules`. Potřebují běžící náhled na portu 4175.

## Obsah

- `index.html`: stránka včetně strukturovaných dat (WebSite, SoftwareApplication s nabídkami, FAQPage).
- `assets/css/site.css`: tokeny ONHOST Family v6 pro světlý a tmavý motiv, rozvržení, pohyb.
- `assets/js/theme.js`: motiv před vykreslením, bez bliknutí.
- `assets/js/demo.js`: ukázka widgetu a schránky. Odpovědi jsou přednastavené v souboru, skript nevolá žádný model ani server.
- `docs/inspirace.md`: reference a co z nich je použité.
- `docs/zdroje-a-placeholdery.md`: odkud je každé tvrzení, co se ověřuje a co chybí.
- `docs/pristupnost.md`: výsledky měření kontrastu, axe-core a klávesnice.
- `nahledy/`: snímky 1440, 768 a 390 px ve světlém a tmavém motivu, s omezeným pohybem a ukázka po předání člověku.

## Pravidla obsahu

Na stránce jsou jen údaje přečtené z onchat.cz dne 26. 11. 2026 nebo ze zadání ONHOST. Každá funkce má stav (Běží, Připraveno v kódu, Plánujeme, Ověřujeme). Chybějící údaje jsou viditelně označené. Stránka má `noindex`, dokud ji ONHOST neschválí.

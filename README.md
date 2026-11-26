# ONChat landing (návrh)

Statický návrh webu ONChat (onchat.cz), produkt ekosystému ONHOST: úvodní stránka a 20 podstránek ve stejném designu. Jeden CSS, dva malé skripty, žádné závislosti. Stránky sestavuje `python3 tools/build.py` ze zdrojů v `src/`, výstup je v repozitáři. Náhled běží na GitHub Pages, na onchat.cz nasazený není.

## Spuštění

```bash
cd ~/Projects/onchat-landing
python3 tools/build.py                       # po úpravě src/ nebo tools/build.py
python3 -m http.server 4176 --bind 127.0.0.1
# http://127.0.0.1:4176/
```

## Kontroly

```bash
python3 tools/kontrast.py                          # kontrast barevných dvojic, WCAG AA
nice -n 19 ionice -c3 node tools/shots.cjs         # snímky do nahledy/ a měření (přetečení, řádky nadpisů)
nice -n 19 ionice -c3 node tools/a11y.cjs          # axe-core ve 12 stavech a průchod klávesnicí
nice -n 19 ionice -c3 node tools/overeni.cjs       # všech 21 stránek × 3 šířky × 2 motivy: přetečení, konzole, axe, řádky ceníku, snímky do nahledy/v2/
python3 tools/odkazy.py                            # všechny odkazy a soubory vrací 200, všude noindex
```

Skripty v `tools/` berou Playwright z `~/Projects/prezentace/node_modules` a axe-core z `~/Projects/trimistri-app/node_modules`. `shots.cjs` a `a11y.cjs` berou adresu jako argument (výchozí port 4175), `overeni.cjs` a `odkazy.py` mají výchozí port 4176.

## Obsah

- `src/pages/`: obsah úvodní stránky a 12 obsahových podstránek. `src/legal/`: 8 právních textů převzatých z onchat.cz beze změny.
- `tools/build.py`: společná hlavička, patička, navigace, ceník a strukturovaná data; píše `index.html` a `<stránka>/index.html`. Vygenerované soubory ručně neupravovat.
- `index.html`: úvodní stránka včetně strukturovaných dat (WebSite, SoftwareApplication s nabídkami, FAQPage).
- `assets/css/site.css`: tokeny ONHOST Family v6 pro světlý a tmavý motiv, rozvržení, pohyb.
- `assets/js/theme.js`: motiv před vykreslením, bez bliknutí.
- `assets/js/demo.js`: ukázka widgetu a schránky. Odpovědi jsou přednastavené v souboru, skript nevolá žádný model ani server.
- `docs/inspirace.md`: reference a co z nich je použité.
- `docs/zdroje-a-placeholdery.md`: odkud je každé tvrzení, co se ověřuje a co chybí.
- `docs/pristupnost.md`: výsledky měření kontrastu, axe-core a klávesnice.
- `nahledy/v2/`: snímky všech stránek z druhého kola a výřezy ceníku.
- `nahledy/`: snímky úvodní stránky z prvního kola, 1440, 768 a 390 px ve světlém a tmavém motivu, s omezeným pohybem a ukázka po předání člověku.

## Pravidla obsahu

Na stránce jsou jen údaje přečtené z onchat.cz dne 26. 11. 2026 nebo ze zadání ONHOST. Každá funkce má stav (Běží, Připraveno v kódu, Plánujeme, Ověřujeme). Chybějící údaje jsou viditelně označené. Stránka má `noindex`, dokud ji ONHOST neschválí.

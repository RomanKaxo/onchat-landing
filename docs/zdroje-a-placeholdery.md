# Zdroje faktů a chybějící údaje

Stav k 26. 11. 2026. Živý web onchat.cz jsme jen četli (curl, bez přihlášení, bez odeslání formuláře).

## Co je ověřené a odkud

| Tvrzení na stránce | Zdroj | Jak ověřeno |
|---|---|---|
| Tarify 0 / 390 / 990 / 2 490 Kč měsíčně, roční ceny, počty AI konverzací, botů, operátorů, objem znalostí, retence, navýšení | https://onchat.cz/cenik | přečteno 26. 11. 2026, shoduje se s auditem z 9. 11. |
| Modely Claude Haiku (Zdarma, Start) a Claude Sonnet (Pro, Business) | https://onchat.cz/cenik | přečteno 26. 11. 2026 |
| Definice AI konverzace, dokoupení balíku 500 konverzací, Comgate | https://onchat.cz/cenik (časté otázky) | přečteno 26. 11. 2026 |
| Ceny konečné, provozovatel Adrian Staněk, IČO 08094616, neplátce DPH | https://onchat.cz (patička), /cenik, /o-nas | přečteno 26. 11. 2026 |
| Odpovědi jen z podkladů, značka zdroje v historii, tón, pět jazyků, vlastní pokyny, předání člověku | https://onchat.cz/funkce, /ai-chatbot | přečteno 26. 11. 2026 |
| Co bot neudělá (nehraje člověka, nežádá hesla a čísla karet, nezmění pravidla) | https://onchat.cz/ai-chatbot | přečteno 26. 11. 2026 |
| Upozornění na AI nejde odstranit, jen přeformulovat | https://onchat.cz/ai-transparentnost | přečteno 26. 11. 2026 |
| Widget v odděleném rámu, bez cookies třetích stran, povolené domény, hodnocení 1–5, smazání konverzace návštěvníkem | https://onchat.cz/funkce, /live-chat | přečteno 26. 11. 2026 |
| Schránka: filtry, přiřazení, priorita, poznámky, šablony, doba první odpovědi, hodnocení, role, audit | https://onchat.cz/funkce, /helpdesk | přečteno 26. 11. 2026 |
| Stav integrací (skript dostupný, import z webu a OnPass za příznakem, e-shopy, kanály, webhooky a API plánované) | https://onchat.cz/integrace | přečteno 26. 11. 2026 |
| Kód widgetu a slova spouštějící předání („člověk“, „operátor“, „podpora“), noční mazání podle retence | https://onchat.cz/dokumentace | přečteno 26. 11. 2026 |
| Soubor widget.js existuje | https://onchat.cz/widget.js | HTTP 200, application/javascript, 26. 11. 2026 |
| Šifrování přepisů, neukládání IP, retence 1–730 dní, export JSON, výmaz, zpracovatelská smlouva, subzpracovatelé | https://onchat.cz/bezpecnost | přečteno 26. 11. 2026 |
| Tarif zdarma bez platební karty, výzva „Chci přístup mezi prvními“ vede na kontaktní formulář | https://onchat.cz | přečteno 26. 11. 2026 |
| Veřejná registrace není | https://onchat.cz/registrace | HTTP 404, 26. 11. 2026 |
| ONChat funguje bez hostingu ONHOST i bez OnPass | https://onchat.cz/o-nas, /integrace | přečteno 26. 11. 2026 |
| Barvy a kontrastní tokeny | faze1/tokens/BRAND_TOKENS.json a KONTRAST.md (ONHOST Family v6, návrh) | převzato, dvojice přeměřeny skriptem tools/kontrast.py |
| Logo a favikony | faze1/loga/onchat (migrace na #11A8D3, návrh ke schválení) | převzato beze změny geometrie |

Stav „Běží“ na stránce znamená: onchat.cz to k uvedenému dni uvádí jako dostupné. Zdrojový kód aplikace jsme neměli k dispozici (repozitář `onhost-chat` není dostupný, viz AUDIT-FAZE0.md), takže funkce nejsou ověřené v kódu ani vyzkoušené v aplikaci.

## Co je označené „Ověřujeme“

| Věc | Proč |
|---|---|
| Zdroj zobrazený přímo u odpovědi ve widgetu | Onchat.cz uvádí značku zdroje jen „v historii“. Zadání chce zdroje a citace, ukázka je ukazuje i návštěvníkovi. |
| Náhradní režim při výpadku modelu | Uvádí ho jen návrh podmínek vlastního klíče, čl. 5.1, s poznámkou „ověřit chování v produktu“. |
| Vlastní API klíč | Podmínky jsou označené jako návrh před kontrolou advokátem. |
| Data neslouží k trénování modelů | Onchat.cz uvádí „ověříme před spuštěním“. |

## Placeholdery a otevřené otázky pro ONHOST

1. Je ceník na onchat.cz schválený a jsou platby (Comgate) aktivní? Na stránce je u ceníku viditelná poznámka „Čeká na potvrzení“.
2. Reference zákazníků, garantovaná dostupnost a termín veřejné registrace: na stránce je poznámka „Zatím chybí“. Nic z toho jsme nevymýšleli.
3. Schránka operátora v ukázce je ilustrace podle popsaných funkcí, ne snímek skutečné aplikace. Až bude přístup do aplikace, nahradit ji skutečným rozhraním nebo podle něj upravit.
4. Firmy v ukázce (Truhlářství Habr, Kávový e-shop Zrnko, Účetní aplikace Saldo) a jejich odpovědi jsou smyšlené a na stránce tak označené.
5. Název: zadání píše ONChat, živý web a logo OnChat. V textu je ONChat, patička widgetu cituje živý web („Běží na OnChatu“).
6. Právní texty na onchat.cz jsou podle webu návrhy, které posoudí právník. Stránka na ně jen odkazuje.
7. Stránka má `noindex`, kanonická adresa a strukturovaná data jsou připravená na https://onchat.cz/. Obrázek pro sdílení zatím používá logo 1200 px, vlastní náhled chybí.
8. Odkazy v patičce vedou na existující stránky onchat.cz (ověřeno HTTP 200 u funkce, integrace, cenik, dokumentace, bezpecnost, ai-transparentnost, kontakt, o-nas, prihlaseni; ostatní jsou převzaté z patičky živého webu).
9. Sitemap onchat.cz/sitemap.xml vrací 500 (stejně jako v auditu z 9. 11.).

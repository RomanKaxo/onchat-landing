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

## Druhé kolo, 26. 11. 2026: ceník a podstránky

Podnět vlastníka: „Ceník nesedí a je poškozený, sjednoť všechny podstránky podle homepage.“ Živý web jsme znovu jen četli (curl, bez přihlášení, bez odeslání formuláře).

### Ceník: co nesedělo proti onchat.cz/cenik a jak je to teď

Ceny měsíčně i ročně, počty AI konverzací, botů, operátorů, retence a ceny navýšení seděly už v prvním návrhu. Rozdíly byly tyto:

| Co nesedělo | Živý web | Dřív u nás | Teď |
|---|---|---|---|
| Objem znalostí Pro a Business | „do 3 000 tis. znaků“, „do 15 000 tis. znaků“ | „do 3 milionů“, „do 15 milionů“ (stejná hodnota, jiný zápis) | zápis přesně podle živého webu, i u Zdarma a Start („tis.“) |
| Model | „Claude Haiku (rychlý)“, „Claude Sonnet (přesnější)“ | bez přívlastku | doplněno „rychlý“ a „přesnější“ |
| Řádek funkcí tarifu | Zdarma „Live chat a AI bot“, placené „Helpdesk, šablony, přiřazení“ | v kartách chyběl, helpdesk jen v poznámce pod ceníkem | vlastní řádek „Funkce“ ve všech čtyřech tarifech |
| Patička „Běží na OnChatu“ | položka tarifu Zdarma | schovaná ve větě pod cenou | v řádku „Funkce“ tarifu Zdarma |
| Tarif Zdarma pod cenou | „navždy zdarma“ | „Bez časového omezení, s patičkou…“ | „Navždy zdarma“ |
| Roční cena | „ročně 3 900 Kč (2 měsíce zdarma)“ | ve větě, na 768 px se lámala různě | „Ročně 3 900 Kč, 2 měsíce zdarma“, částka zvýrazněná, vždy na stejném řádku |
| Po vyčerpání | Zdarma „Po vyčerpání AI chat běží dál s lidmi“, placené „Navýšení X Kč za konverzaci“ | dva různé popisky řádku (Po vyčerpání / Navýšení), „Chat běží dál s lidmi“ | jeden řádek „Po vyčerpání balíku“ ve všech tarifech, text podle živého webu |
| Zvýrazněný tarif | Pro | žádný | Pro má odlišené pozadí, bez vymyšleného štítku |
| Definice AI konverzace pod ceníkem | je přímo pod tarify | jen v otázkách | pod tarify na úvodní stránce i na /cenik |
| Otázky k ceně | 4 otázky včetně „Platí se za operátory?“, věty o konverzaci přes přelom měsíce a o vystavení faktury | chyběla otázka o operátorech, věta o přelomu měsíce a kdo vystavuje fakturu | doplněno na úvodní stránce, na /cenik všechny čtyři otázky |
| Strukturovaná data | 4 nabídky | 4 nabídky psané ručně | generují se ze stejné tabulky jako viditelný ceník, nemůžou se rozejít |

„Poškození“ rozvržení:

- Řádky tarifů nedržely linku. Každá karta měla vlastní mřížku, takže při dvouřádkovém textu (768 px, věta pod cenou tarifu Zdarma) se řádky sousedních karet rozešly. Teď karty sdílejí řádky přes CSS subgrid: stejný údaj je ve všech tarifech jedné řady ve stejné výšce, na 1440 (4 sloupce), 768 (2 × 2) i 390 px (pod sebou). Skript `tools/overeni.cjs` to měří.
- Karty se objevovaly až animací při posunu. Kdo stránku tiskl, ukládal do PDF nebo měl pomalý skript, mohl vidět prázdné místo. Ceník teď animaci nepoužívá a v tisku je vidět vše.
- Mezi řádky přibyly linky, takže se tarify čtou jako tabulka.

Co dál čeká na potvrzení: jestli ceník z onchat.cz platí a jestli jsou platby aktivní. Na stránce je to dál viditelně označené. Jiný zdroj cen než živý web nemáme.

### Podstránky

Všechny veřejné stránky onchat.cz (navigace, patička, odkazy v textech; sitemap.xml vrací 500) mají v návrhu vlastní stránku se stejnou hlavičkou, patičkou, tokeny a motivy jako úvodní stránka. Sestavuje je `tools/build.py` ze zdrojů v `src/`.

| Stránka | Zdroj | Jak je obsah převzatý |
|---|---|---|
| /funkce, /ai-chatbot, /live-chat, /helpdesk, /integrace, /cenik, /srovnani, /dokumentace, /bezpecnost, /ai-transparentnost, /o-nas, /kontakt | stejnojmenná stránka onchat.cz, čteno 26. 11. 2026 | přeformulováno do stylu úvodní stránky, fakta beze změny, u každého bloku zdrojový štítek |
| /obchodni-podminky, /ochrana-udaju, /zpracovatelska-smlouva, /subzpracovatele, /cookies, /pravidla-ai, /reklamacni-rad, /podminky-vlastniho-klice | stejnojmenná stránka onchat.cz | znění převzato strojově beze změny (`src/legal/`), včetně upozornění „NÁVRH – před použitím zkontroluje advokát“ a značek [doplnit]; nahoře štítek „Převzato z onchat.cz k 26. 11. 2026“ s odkazem na originál |

Stavy funkcí na podstránkách používají stejné čtyři štítky jako úvodní stránka. Převod ze živého webu: „Dostupné“ = Běží, „Za příznakem“ = Připraveno v kódu, „Plánováno“ = Plánujeme. Ověřujeme zůstává u stejných čtyř věcí jako v tabulce výše.

Zástupné a neúplné:

1. /kontakt nemá formulář. Živý formulář potřebuje server onchat.cz (ochrana CSRF), návrh proto nabízí e-mail a odkaz na formulář na onchat.cz a viditelně to říká.
2. /prihlaseni vlastní stránku nemá, je to vstup do aplikace. Patička na něj odkazuje na onchat.cz.
3. /o-nas: živá stránka slibuje „zásady“, ale žádné neuvádí. Návrh je nedomýšlí. Místo podnikání provozovatele je v právních textech [doplnit], stránka to označuje „Zatím chybí“.
4. /srovnani: ceny ostatních nástrojů uvádí onchat.cz k 7. 11. 2026. Sami jsme je neověřovali a stránka to říká. Graf je z úvodní stránky onchat.cz.
5. Ilustrační výměny na /ai-chatbot jsou stejné jako na úvodní stránce a jsou tak označené.
6. Kanonické adresy a strukturovaná data míří na onchat.cz, všechny stránky mají `noindex, nofollow`.
7. Právní texty mluví o „dokumentu 03, 04, 07, 08“ bez odkazů. Tak je to i na živém webu, neměnili jsme to.

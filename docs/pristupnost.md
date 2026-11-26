# Přístupnost: co bylo změřeno

Stav k 26. 11. 2026, cíl WCAG 2.2 AA. Automatická kontrola sama není důkaz shody: čtečku obrazovky (NVDA, VoiceOver) ani skutečný telefon jsme nezkoušeli.

## axe-core

`tools/a11y.cjs`, pravidla wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa a best-practice. 12 běhů: šířky 1440 a 390, světlý a tmavý motiv, tři stavy ukázky (výchozí, po předání a uzavření, simulovaný výpadek), všechny otázky rozbalené, na 390 otevřená nabídka.

- Porušení: 0 ve všech 12 bězích, 50 splněných pravidel v každém.
- K ručnímu posouzení axe označil: kontrast 3 prvků na 390 px (text přes překrývající se plochy, dvojice jsou v tabulce níže) a 1 výskyt aria-label na prvku se skupinovou rolí.

## Klávesnice

- Pořadí: přeskočit na obsah, logo, navigace, motiv, výzvy, záložky scénářů, přepínač výpadku, smazání konverzace, vlákno, navržené dotazy, pole dotazu. Všechny zastávky mají viditelný obrys.
- Záložky scénářů: šipky vlevo a vpravo, Home, End (ověřeno: šipka vpravo přepne na E-shop).
- Dotaz „chci operátora“ odeslaný klávesou Enter předá konverzaci (stav Čeká na člověka), Enter na „Převzít a odpovědět“ ji převezme (stav Moje). Po předání bot na další dotaz neodpovídá.

## Rozvržení a pohyb

`tools/shots.cjs` na 1440, 768 a 390 px v obou motivech: vodorovné přetečení 0 px, všechny nadpisy nejvýš na 2 řádky, bez chyb v konzoli. S `prefers-reduced-motion: reduce` je po načtení viditelný všechen obsah (0 skrytých prvků), bez posunů a bez animace psaní.

Interaktivní prvky mají výšku aspoň 40 px (dotazy ve widgetu, hodnocení), většina 44 px a víc. Výjimkou jsou odkazy uvnitř vět.

## Kontrast

`tools/kontrast.py`, 60 dvojic, neprošlo 0. Značková #11A8D3 má na bílé 2,78:1, proto se na světlém pozadí na text nepoužívá (odkazy mají #027290, prvky rozhraní #1290B5).

| Motiv | Popředí | Pozadí | Poměr | Práh | Výsledek | Použití |
|---|---|---|---|---|---|---|
| světlý | #14161B | #FFFFFF | 18.10:1 | 4.5 | prošlo | text na pozadí |
| světlý | #4A505E | #FFFFFF | 8.08:1 | 4.5 | prošlo | vedlejší text na pozadí |
| světlý | #4A505E | #F4F5F7 | 7.40:1 | 4.5 | prošlo | vedlejší text na ploše (řádky funkcí, ceník, zdrojový štítek) |
| světlý | #4A505E | #E8EAEE | 6.71:1 | 4.5 | prošlo | vedlejší text na 2. ploše (web v ukázce, štítek Plánujeme) |
| světlý | #027290 | #FFFFFF | 5.51:1 | 4.5 | prošlo | odkaz |
| světlý | #027290 | #F4F5F7 | 5.05:1 | 4.5 | prošlo | citace zdroje v bublině |
| světlý | #027290 | #E2F5FA | 4.90:1 | 4.5 | prošlo | štítek stavu Moje |
| světlý | #14161B | #099FC9 | 5.87:1 | 4.5 | prošlo | popisek hlavního tlačítka |
| světlý | #14161B | #048BB1 | 4.60:1 | 4.5 | prošlo | popisek tlačítka při najetí |
| světlý | #099FC9 | #FFFFFF | 3.08:1 | 3.0 | prošlo | plocha tlačítka vůči pozadí |
| světlý | #1290B5 | #FFFFFF | 3.70:1 | 3.0 | prošlo | focus ring, značka u faktů |
| světlý | #1290B5 | #F4F5F7 | 3.39:1 | 3.0 | prošlo | značka zdrojového štítku |
| světlý | #767C89 | #FFFFFF | 4.19:1 | 3.0 | prošlo | okraj pole ve widgetu |
| oba | #14161B | #11A8D3 | 6.52:1 | 4.5 | prošlo | text na azurovém poli, číslo kroku |
| oba | #F6F8FF | #14161B | 17.06:1 | 4.5 | prošlo | záložky scénářů, hlavička widgetu, bublina návštěvníka |
| oba | #14161B | #FFFFFF | 18.10:1 | 4.5 | prošlo | vybraná záložka |
| oba | #C5CEDF | #14161B | 11.43:1 | 4.5 | prošlo | podtitul widgetu, popisek u tmavé bubliny, patička |
| oba | #AAB7D0 | #14161B | 8.96:1 | 4.5 | prošlo | právní řádek patičky (světlý motiv) |
| oba | #AAB7D0 | #0B0F1D | 9.45:1 | 4.5 | prošlo | právní řádek patičky (tmavý motiv) |
| oba | #14161B | #F4C23C | 10.88:1 | 4.5 | prošlo | štítek Čeká na člověka |
| oba | #14161B | #FBF3DC | 16.34:1 | 4.5 | prošlo | interní poznámka |
| oba | #6E4B00 | #FBF3DC | 7.10:1 | 4.5 | prošlo | popisek interní poznámky |
| oba | #14161B | #099FC9 | 5.87:1 | 3.0 | prošlo | ikona tlačítka Odeslat |
| světlý | #F6F8FF | #14161B | 17.06:1 | 4.5 | prošlo | text na inkoustovém poli |
| světlý | #AAB7D0 | #14161B | 8.96:1 | 4.5 | prošlo | vedlejší text na inkoustovém poli |
| světlý | #AAB7D0 | #23262E | 7.49:1 | 4.5 | prošlo | zdrojový štítek na inkoustovém poli |
| světlý | #14161B | #11A8D3 | 6.52:1 | 4.5 | prošlo | odpověď bota v ilustrační výměně |
| světlý | #DCE2EE | #23262E | 11.64:1 | 4.5 | prošlo | poznámka pod kódem |
| světlý | #5CCBEC | #14161B | 9.66:1 | 4.5 | prošlo | kód: značka |
| světlý | #F4C23C | #14161B | 10.88:1 | 4.5 | prošlo | kód: atribut |
| světlý | #F6F8FF | #2B2F39 | 12.62:1 | 4.5 | prošlo | tlačítko Kopírovat |
| světlý | #087D40 | #E4F3EB | 4.56:1 | 4.5 | prošlo | stav Běží |
| světlý | #2666D1 | #E6EEFB | 4.61:1 | 4.5 | prošlo | stav Připraveno v kódu |
| světlý | #4A505E | #E8EAEE | 6.71:1 | 4.5 | prošlo | stav Plánujeme |
| světlý | #936506 | #F9F1E0 | 4.55:1 | 4.5 | prošlo | stav Ověřujeme, popisek placeholderu |
| světlý | #14161B | #F9F1E0 | 16.10:1 | 4.5 | prošlo | text placeholderu |
| tmavý | #F6F8FF | #0B0F1D | 17.99:1 | 4.5 | prošlo | text na pozadí |
| tmavý | #AAB7D0 | #0B0F1D | 9.45:1 | 4.5 | prošlo | vedlejší text na pozadí |
| tmavý | #AAB7D0 | #12192B | 8.66:1 | 4.5 | prošlo | vedlejší text na ploše |
| tmavý | #AAB7D0 | #1A2238 | 7.82:1 | 4.5 | prošlo | vedlejší text na 2. ploše, stav Plánujeme |
| tmavý | #11A8D3 | #0B0F1D | 6.88:1 | 4.5 | prošlo | odkaz |
| tmavý | #11A8D3 | #12192B | 6.31:1 | 4.5 | prošlo | citace zdroje v bublině |
| tmavý | #11A8D3 | #0C2B3E | 5.29:1 | 4.5 | prošlo | štítek stavu Moje |
| tmavý | #0B0F1D | #11A8D3 | 6.88:1 | 4.5 | prošlo | popisek hlavního tlačítka |
| tmavý | #0B0F1D | #36BBE7 | 8.56:1 | 4.5 | prošlo | popisek tlačítka při najetí |
| tmavý | #11A8D3 | #0B0F1D | 6.88:1 | 3.0 | prošlo | focus ring |
| tmavý | #6E7B9C | #0B0F1D | 4.52:1 | 3.0 | prošlo | okraj pole ve widgetu |
| tmavý | #0B0F1D | #F6F8FF | 17.99:1 | 4.5 | prošlo | bublina návštěvníka |
| tmavý | #4A505E | #F6F8FF | 7.61:1 | 4.5 | prošlo | popisek u světlé bubliny ve schránce |
| tmavý | #F6F8FF | #12192B | 16.50:1 | 4.5 | prošlo | inkoustové pole, kód |
| tmavý | #AAB7D0 | #1A2238 | 7.82:1 | 4.5 | prošlo | zdrojový štítek na inkoustovém poli |
| tmavý | #4CC3E6 | #12192B | 8.55:1 | 4.5 | prošlo | odkaz na inkoustovém poli |
| tmavý | #DCE2EE | #1A2238 | 12.15:1 | 4.5 | prošlo | poznámka pod kódem |
| tmavý | #5CCBEC | #12192B | 9.34:1 | 4.5 | prošlo | kód: značka |
| tmavý | #F4C23C | #12192B | 10.53:1 | 4.5 | prošlo | kód: atribut |
| tmavý | #2DB866 | #0F2927 | 5.97:1 | 4.5 | prošlo | stav Běží |
| tmavý | #6BA0FA | #11203F | 6.17:1 | 4.5 | prošlo | stav Připraveno v kódu |
| tmavý | #D9980A | #2D2518 | 6.08:1 | 4.5 | prošlo | stav Ověřujeme, popisek placeholderu |
| tmavý | #F6F8FF | #2D2518 | 14.24:1 | 4.5 | prošlo | text placeholderu |
| informativně | #11A8D3 | #FFFFFF | 2.78:1 | – | jen informace | značková barva na bílé: na text se NEPOUŽÍVÁ |

Dvojic: 60, neprošlo: 0

## Druhé kolo, 26. 11. 2026: všech 21 stránek

`tools/overeni.cjs` prošel 21 stránek ve třech šířkách (1440, 768, 390 px) a dvou motivech, tedy 126 stavů, na 768 a 390 px navíc s otevřenou nabídkou.

- Vodorovné přetečení: 0 px ve všech stavech. Tabulky právních textů se na úzké šířce posouvají uvnitř vlastního rámu, který je dosažitelný klávesnicí.
- Chyby v konzoli a nenačtené soubory: žádné.
- axe-core (WCAG 2.0–2.2 A/AA a best-practice): 0 porušení ve všech stavech.
- Neúplné (axe nemohl rozhodnout): kontrast buněk tabulek právních textů na 390 px, které jsou v tu chvíli odrolované mimo viditelnou část rámu. Používají stejné dvojice barev jako zbytek stránky (text na pozadí, text na ploše), které `tools/kontrast.py` měří.
- Ceník: řádky tarifů ve stejné řadě mají shodnou výšku na všech šířkách, žádná buňka není prázdná ani oříznutá.
- `tools/kontrast.py`: 60 dvojic, neprošlo 0. `tools/odkazy.py`: všechny odkazy a soubory vrací 200.

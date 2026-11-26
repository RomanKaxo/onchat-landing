#!/usr/bin/env python3
"""Měření kontrastu barevných dvojic použitých na stránce (WCAG 2.x relativní jas).
Spuštění: python3 tools/kontrast.py  -> vypíše tabulku a skončí chybou, pokud něco neprojde."""
import sys
def lum(h):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + 0.05) / (y + 0.05)
T, U = 4.5, 3.0
P = [  # motiv, popředí, pozadí, práh, použití
 ('světlý', '#14161B', '#FFFFFF', T, 'text na pozadí'),
 ('světlý', '#4A505E', '#FFFFFF', T, 'vedlejší text na pozadí'),
 ('světlý', '#4A505E', '#F4F5F7', T, 'vedlejší text na ploše (řádky funkcí, ceník, zdrojový štítek)'),
 ('světlý', '#4A505E', '#E8EAEE', T, 'vedlejší text na 2. ploše (web v ukázce, štítek Plánujeme)'),
 ('světlý', '#027290', '#FFFFFF', T, 'odkaz'),
 ('světlý', '#027290', '#F4F5F7', T, 'citace zdroje v bublině'),
 ('světlý', '#027290', '#E2F5FA', T, 'štítek stavu Moje'),
 ('světlý', '#14161B', '#099FC9', T, 'popisek hlavního tlačítka'),
 ('světlý', '#14161B', '#048BB1', T, 'popisek tlačítka při najetí'),
 ('světlý', '#099FC9', '#FFFFFF', U, 'plocha tlačítka vůči pozadí'),
 ('světlý', '#1290B5', '#FFFFFF', U, 'focus ring, značka u faktů'),
 ('světlý', '#1290B5', '#F4F5F7', U, 'značka zdrojového štítku'),
 ('světlý', '#767C89', '#FFFFFF', U, 'okraj pole ve widgetu'),
 ('oba', '#14161B', '#11A8D3', T, 'text na azurovém poli, číslo kroku'),
 ('oba', '#F6F8FF', '#14161B', T, 'záložky scénářů, hlavička widgetu, bublina návštěvníka'),
 ('oba', '#14161B', '#FFFFFF', T, 'vybraná záložka'),
 ('oba', '#C5CEDF', '#14161B', T, 'podtitul widgetu, popisek u tmavé bubliny, patička'),
 ('oba', '#AAB7D0', '#14161B', T, 'právní řádek patičky (světlý motiv)'),
 ('oba', '#AAB7D0', '#0B0F1D', T, 'právní řádek patičky (tmavý motiv)'),
 ('oba', '#14161B', '#F4C23C', T, 'štítek Čeká na člověka'),
 ('oba', '#14161B', '#FBF3DC', T, 'interní poznámka'),
 ('oba', '#6E4B00', '#FBF3DC', T, 'popisek interní poznámky'),
 ('oba', '#14161B', '#099FC9', U, 'ikona tlačítka Odeslat'),
 ('světlý', '#F6F8FF', '#14161B', T, 'text na inkoustovém poli'),
 ('světlý', '#AAB7D0', '#14161B', T, 'vedlejší text na inkoustovém poli'),
 ('světlý', '#AAB7D0', '#23262E', T, 'zdrojový štítek na inkoustovém poli'),
 ('světlý', '#14161B', '#11A8D3', T, 'odpověď bota v ilustrační výměně'),
 ('světlý', '#DCE2EE', '#23262E', T, 'poznámka pod kódem'),
 ('světlý', '#5CCBEC', '#14161B', T, 'kód: značka'),
 ('světlý', '#F4C23C', '#14161B', T, 'kód: atribut'),
 ('světlý', '#F6F8FF', '#2B2F39', T, 'tlačítko Kopírovat'),
 ('světlý', '#087D40', '#E4F3EB', T, 'stav Běží'),
 ('světlý', '#2666D1', '#E6EEFB', T, 'stav Připraveno v kódu'),
 ('světlý', '#4A505E', '#E8EAEE', T, 'stav Plánujeme'),
 ('světlý', '#936506', '#F9F1E0', T, 'stav Ověřujeme, popisek placeholderu'),
 ('světlý', '#14161B', '#F9F1E0', T, 'text placeholderu'),
 ('tmavý', '#F6F8FF', '#0B0F1D', T, 'text na pozadí'),
 ('tmavý', '#AAB7D0', '#0B0F1D', T, 'vedlejší text na pozadí'),
 ('tmavý', '#AAB7D0', '#12192B', T, 'vedlejší text na ploše'),
 ('tmavý', '#AAB7D0', '#1A2238', T, 'vedlejší text na 2. ploše, stav Plánujeme'),
 ('tmavý', '#11A8D3', '#0B0F1D', T, 'odkaz'),
 ('tmavý', '#11A8D3', '#12192B', T, 'citace zdroje v bublině'),
 ('tmavý', '#11A8D3', '#0C2B3E', T, 'štítek stavu Moje'),
 ('tmavý', '#0B0F1D', '#11A8D3', T, 'popisek hlavního tlačítka'),
 ('tmavý', '#0B0F1D', '#36BBE7', T, 'popisek tlačítka při najetí'),
 ('tmavý', '#11A8D3', '#0B0F1D', U, 'focus ring'),
 ('tmavý', '#6E7B9C', '#0B0F1D', U, 'okraj pole ve widgetu'),
 ('tmavý', '#0B0F1D', '#F6F8FF', T, 'bublina návštěvníka'),
 ('tmavý', '#4A505E', '#F6F8FF', T, 'popisek u světlé bubliny ve schránce'),
 ('tmavý', '#F6F8FF', '#12192B', T, 'inkoustové pole, kód'),
 ('tmavý', '#AAB7D0', '#1A2238', T, 'zdrojový štítek na inkoustovém poli'),
 ('tmavý', '#4CC3E6', '#12192B', T, 'odkaz na inkoustovém poli'),
 ('tmavý', '#DCE2EE', '#1A2238', T, 'poznámka pod kódem'),
 ('tmavý', '#5CCBEC', '#12192B', T, 'kód: značka'),
 ('tmavý', '#F4C23C', '#12192B', T, 'kód: atribut'),
 ('tmavý', '#2DB866', '#0F2927', T, 'stav Běží'),
 ('tmavý', '#6BA0FA', '#11203F', T, 'stav Připraveno v kódu'),
 ('tmavý', '#D9980A', '#2D2518', T, 'stav Ověřujeme, popisek placeholderu'),
 ('tmavý', '#F6F8FF', '#2D2518', T, 'text placeholderu'),
 ('informativně', '#11A8D3', '#FFFFFF', 0, 'značková barva na bílé: na text se NEPOUŽÍVÁ'),
]
bad = 0
print('| Motiv | Popředí | Pozadí | Poměr | Práh | Výsledek | Použití |\n|---|---|---|---|---|---|---|')
for m, f, b, t, u in P:
    r = cr(f, b); ok = r >= t; bad += (not ok)
    print(f"| {m} | {f} | {b} | {r:.2f}:1 | {t if t else '–'} | {'prošlo' if ok and t else ('jen informace' if not t else 'NEPROŠLO')} | {u} |")
print(f'\nDvojic: {len(P)}, neprošlo: {bad}')
sys.exit(1 if bad else 0)

# Inspirace

Stav k 26. 11. 2026. Každou stránku jsme ten den otevřeli a četli její text a HTML (WebFetch, curl). V prohlížeči jsme je nerenderovali, takže barvy, rozměry a pohyb referencí známe jen ze zdrojového kódu. Nic není převzato 1:1, z každé reference je vzatý jeden princip.

| # | Reference | Co z ní bereme | Co nebereme | Kde je to na stránce |
|---|---|---|---|---|
| 1 | Linear, https://linear.app | Produkt v hero je vykreslený v HTML jako skutečné rozhraní, žádné video ani obrázek. | Tmavou hustotu a žargon pro vývojáře. | Widget a schránka v ukázce jsou HTML a CSS, ne obrázek. |
| 2 | Attio, https://attio.com | Ukázka složená z několika panelů téhož produktu vedle sebe. Každá další sekce má vlastní výřez rozhraní. | Tři výzvy k akci vedle sebe, gradienty. | Dva panely vedle sebe: co vidí návštěvník a co vidí operátor. |
| 3 | Fin, https://fin.ai | Celá konverzace hned pod nadpisem jako hlavní důkaz. | Konverzace je u nich smyčka videa a čísla úspěšnosti. My žádné takové číslo nemáme, tak ho neuvádíme. | Ukázka začíná v první obrazovce a první otázka se položí sama. |
| 4 | Chatbase, https://www.chatbase.co | Princip „ukáže zdroje, pak odpoví“ a nastavení agenta jako statické rozhraní. | Zrnité textury, pásy log zákazníků. | Citace zdroje pod odpovědí ve widgetu a stejný tvar štítku „Zdroj“ pod každou sekcí. |
| 5 | Plain, https://plain.com | Ukázka stojí na jedné konkrétní otázce zákazníka, ne na obecném „Jak vám mohu pomoci“. | Video z Frameru, verzálková tlačítka, neproporcionální písmo v popiscích. | Každý scénář má tři konkrétní otázky (kuchyně na míru, objednávka 1184, fakturační údaje). |
| 6 | Crisp, https://crisp.chat/en/ | Tři pilíře hned nahoře (schránka, AI, jasná cena) a kroky nasazení jako seznam. | Osm videí, textury, banner nad navigací. | Perex jmenuje asistenta, podklady a předání. Sekce „Na web ho dostanete jedním řádkem“. |
| 7 | Cal.com, https://cal.com | Ceník s konkrétními čísly přímo na úvodní stránce. | Množství canvasů a obrázků. | Sekce Ceník se čtyřmi tarify a zdrojem. |
| 8 | Awwwards, Heron AI, https://www.awwwards.com/sites/heron-ai | Paleta jedné barvy a inkoustu. Otevřeli jsme jen záznam v galerii, cílový web ne. | Preloader a vyprávění řízené posunem. | Azurová #11A8D3 jako celé pole, jinak inkoust a neutrální plochy. |
| 9 | Codrops, https://tympanus.net/codrops/2024/01/17/a-practical-introduction-to-scroll-driven-animations-with-css-scroll-and-view/ | Pohyb jen přes transform a opacity s ohledem na prefers-reduced-motion. | 3D a kinetickou typografii. | Vstup prvků sekcí a růst sloupců retence. |

## Co se nepodařilo

- Godly (godly.website) ten den přesměrovával na recent.design, kde nebyl žádný web chatového nebo SaaS produktu. Záznam odtud proto nemáme.
- Na Codrops jsme nenašli aktuální článek o chatovém rozhraní.
- Sierra, Decagon a Front ukazují produkt jen obrázky a videem a ceník nemají, jako reference jsme je vyřadili.

## Směr, který z toho vyšel

Myšlenka stránky: ONChat odpovídá jen z podkladů a ví, odkud odpověď má. Stránka se proto chová stejně. Každé tvrzení má pod sebou štítek se zdrojem a datem, každá funkce má stav. Živá věc je jedna: konverzace, kterou si návštěvník projde z obou stran, jako tazatel ve widgetu a jako operátor ve schránce.

Pravidla vzhledu: ploché barvy bez přechodů, žádné stíny a sklo, žádné karty s ikonou, žádné štítky nad nadpisy. Dvě písma (Bricolage Grotesque na nadpisy, Inter na text), nadpisy nejvýš na dva řádky, plně oblá tlačítka.

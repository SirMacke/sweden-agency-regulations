# Data för pilotens statiska sida

Genereras från repots data med `python3 tools/build_site_data.py`. Inga nätverksanrop, ingen Lean-körning.
Öppna sidan via en lokal statisk server, t.ex. `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`.

## Storlek på samlingarna

Kartans ytor visar uppskattat antal gällande grundförfattningar, inte antalet granskade texter.
Alla 91 samlingar från inventeringen ingår (69 centrala, 21 län och RFS).
BFS (53) och FFFS (132) är de enda exakta totalsiffrorna; dessa inkluderar även de grundförfattningar
som piloten utelämnade. Socialstyrelsens egen del omfattar 101 granskade föreskrifter (inklusive SOSFS),
men de andra sju myndigheterna i HSLF-FS har inte granskats.

Övriga totalsiffror är schabloner, inte en inventering av gällande rätt:

- Centrala samlingar och RFS: använd antalet beteckningar på listsidan om det är positivt. Dessa
  kan vara ofullständiga och kan omfatta ändringar, råd och upphävda författningar. För HSLF-FS är
  det 732 beteckningar i den gemensamma listan, inte 732 verifierat gällande grundförfattningar.
- Saknas ett positivt antal: använd medianen av de 42 centrala listsidor med positiva antal
  (14 beteckningar). En tom lista betyder inte att samlingen är tom.
- Län: schablon 200 per län, oavsett listsidans träffar. Detta är ett rent illustrativt antagande.
- DMYFS och MTTAFS börjar i januari 2027: uppskattas till noll i december 2026 och har därför inte
  någon yta i kartan. Båda finns i samlingarnas lista.

Endast BFS, FFFS och HSLF-FS har status `findings`; övriga är ej granskade. Statusen för HSLF-FS
avser endast Socialstyrelsens egen del. Fynd med SOS-id (SOSFS eller HSLF-FS) knyts därför till
inventeringens HSLF-FS, inte en separat 92:a samling.

## Fynd och summering

`findings.json` är ett objekt med arrayerna `findings`, `typos` och `consolidation_diffs`.
Fynden är exakt de bekräftade raderna i `data/findings.csv` med en positiv tryckt-text-kontroll
i `data/verified/print_check.csv`. `printed_doc` är den kontrollerade tryckta författningens
beteckning; `lean_module` anger modulen i repot. Anmärkningar och separata tabeller följer RAPPORT.md.
Datum och upphävandeinstrument för upphävda paragrafer hämtas från rapportens anmärkningar där
CSV-fälten är tomma. För BFS-3 avser datumet den sista dagen före förordningens upphörande vid
månadsskiftet (2017-02-28). För FFFS-4 är datum/instrument tomma eftersom den hänvisade paragrafen
tycks aldrig ha funnits.

`summary.json` avser piloten den 9 december 2026. 220 granskade föreskrifter enligt rapportens
omfattning (50 + 69 + 101); 3 538 hänvisningar är antalet rader i de tre `data/citations/*.csv`
som innehåller hänvisningar. Dessa är skannerns totala rader, även sådana som senare sorterades bort.
78 kandidater är raderna i de tre kandidatfilerna (19 + 31 + 28; rapportens metodsummering anger
77 på ett ställe). Tio återkallade fynd räknas från `status=withdrawn` i findings.csv;
den felaktiga SOSFS-hänvisningen som bara finns i konsoliderad version räknas separat som
konsolideringsavvikelse, inte som ett återkallat Lean-fynd. Resultat totalt: 33 fynd (30 live, 3 legacy),
6 felskrivningar och 3 konsolideringsavvikelser.

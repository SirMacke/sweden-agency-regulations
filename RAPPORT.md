# Hänvisningar till upphävd lag i myndighetsföreskrifter: pilotgranskning av 76 författningssamlingar

Utkast, december 2026. Ingen jurist har granskat webbplatsen eller underlaget, och ingen myndighet har kontaktats.

Resultaten nedan omfattar pilotens första fas (tre samlingar, texter hämtade den 9 december 2026) och omgång 1–13 samt 15–16
i fas 2 (åtta samlingar vardera i omgång 1–3, sju i omgång 4, tio i omgång 5, tolv i omgång 6,
tre i omgång 7, fem i omgång 8, tre vardera i omgång 9–10, två vardera i omgång 11–12 och en i omgång 13). TSFS granskades mellan
omgång 5 och 6. Länsstyrelsernas samlingar i omgång 7–10 har granskats utifrån daterade regelförteckningar,
ofta med betydande luckor; en aktuell regelförteckning eller alla ändringstexter har inte alltid kunnat hämtas.
Fas 2 fortsätter med samma metod på fler samlingar. Kort version på engelska: [REPORT.md](REPORT.md). Så
återskapas resultaten: [REPRODUCE.md](REPRODUCE.md).
Maskinläsbara resultat: [results/](results/). Arbetet bygger på Gustav Fredriksons
[lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law).

## Sammanfattning

<!-- FINDINGS-SUMMARY -->
- **326 hänvisningar till lag som inte längre gäller**, i 194 föreskrifter. Alla har kontrollerats mot den gällande texten och bevisats i Lean.
  - **237 i bestämmelser som fortfarande tillämpas** (154 föreskrifter). Det här är redaktionella fel som kan rättas vid nästa ändring.
  - **89 i föreskrifter som hör till en ordning som har upphört** (40 föreskrifter). Här är frågan snarare om föreskriften behövs.
- **44 felskrivna SFS-nummer** (t.ex. "inkassolagen (1974:82)" för 1974:182). De kan inte bevisas i Lean och redovisas separat.
- **5 ställen där myndighetens konsoliderade version avviker från den tryckta texten**: den konsoliderade versionen har kvar en hänvisning som en ändringsförfattning redan har tagit bort.
- Alla fynd har också jämförts med den tryckta författningen. Tio tidigare kandidater återkallades vid den kontrollen.
- Granskade kandidater: BFS 20, FFFS 34, Socialstyrelsen 29, AFS 1, MCFFS 111, SSMFS 5, KIFS 1, SKSFS 2, HVMFS 9, EIFS 8, KFMFS 0, ELSÄK-FS 0, NFS 15, LMFS 10, KAMFS 1, PFS 13, SCB-FS 0, CSNFS 58, STEMFS 9, MIGRFS 6, PMFS 137, SIFS 1, TRVFS 3, IAFFS 0, IMYFS 0, KFS 3, RIFS 0, RGKFS 3, SGU-FS 0, SiSFS 1, UHRFS 0, AFFS 2, SvKFS 2, FFS 30, MEMYFS 1, MDFFS 2, MTFS 0, KRFS 4, TVFS 17, TPPVFS 1, UFS 0, KVFS 15, KBVFS 5, KOVFS 2, TSFS 43, VALFS 0, VRFS 1, RA-FS 17, SJÖFS 42, STFS 2, MYHFS 1, LIVSFS 13, TFS 16, PRVFS 3, DVFS 10, FKFS 40, ÅFS 12, 01FS 1, 12FS 0, 14FS 6, 03FS 37, 04FS 4, 06FS 46, 07FS 2, 08FS 16, 10FS 0, 13FS 23, 17FS 0, 21FS 31, 22FS 94, 24FS 3, RFS 70, STAFS 7, KKVFS 0, PTSFS 1, BOLFS 8. Övriga sorterades bort som övergångsbestämmelser, redan ändrade bestämmelser eller lag som träder i kraft efter 28 oktober 2026.

## Varför

Myndighetsföreskrifter hänvisar ofta till lagar och förordningar i Svensk författningssamling (SFS). När riksdagen
eller regeringen ersätter en lag ligger hänvisningarna i föreskrifterna kvar tills myndigheten själv ändrar dem.
Socialstyrelsen angav redan 2009 "hänvisningar till författningar som upphört att gälla" som skäl att upphäva
föreskrifter (Meddelandeblad, art.nr 2009-126-78). Den här piloten visar hur långt ett AI-stött arbetssätt räcker för
att hitta sådana hänvisningar systematiskt, med varje fynd kontrollerat mot texten och bevisat i Lean.

Syftet är att hjälpa. Alla fynd nedan är sådant som myndigheten själv kan rätta, ofta i samband med nästa ändring.

## Vad som granskades

| Samling | Myndighet | Granskade grundförfattningar med text | Varifrån |
|---|---|---|---|
| BFS | Boverket | 50 | Boverkets öppna API och PDF:er på rinfo.boverket.se |
| FFFS | Finansinspektionen | 69 (av 132 gällande; 49 rena upphävanden och 14 rena allmänna råd utelämnade) | fi.se, konsoliderade versioner där de täcker senaste ändringen |
| SOSFS / HSLF-FS | Socialstyrelsen | 101 | Socialstyrelsens förteckning över gällande författningar, uppdaterad till 9 december 2026 |
| AFS | Arbetsmiljöverket | 15 (en ännu inte ikraftträdd föreskrift utelämnad) | av.se, tryckta grundföreskrifter och ändringar |
| MCFFS | Myndigheten för civilt försvar | 68, varav 58 i äldre serier (MSBFS, SRVFS, SÄIFS, KBMFS) | mcf.se, förteckningen över gällande regler |
| SSMFS | Strålsäkerhetsmyndigheten | 39 (två rena allmänna råd utelämnade) | stralsakerhetsmyndigheten.se |
| KIFS | Kemikalieinspektionen | 3 | kemi.se, konsoliderade versioner |
| SKSFS | Skogsstyrelsen | 15 | skogsstyrelsen.se |
| HVMFS | Havs- och vattenmyndigheten | 28, varav 8 i FIFS (ett rent allmänt råd utelämnat) | havochvatten.se |
| EIFS | Energimarknadsinspektionen | 34 (två ännu inte ikraftträdda föreskrifter utelämnade) | ei.se |
| KFMFS | Kronofogdemyndigheten | 7 (en ännu inte ikraftträdd föreskrift utelämnad) | kronofogden.se |
| LMFS | Lantmäteriet | 19 av 20, varav 5 i LMVFS (LMVFS 1994:4 finns bara som bild och kunde inte läsas) | lantmateriet.se |
| KAMFS | Kammarkollegiet | 21 (KAMFS 2000:1 och 2001:10 saknar länkad PDF och kunde inte läsas) | kammarkollegiet.se, fmi.se och trafa.se |
| PFS | Pensionsmyndigheten | 72 | pensionsmyndigheten.se |
| SCB-FS | Statistiska centralbyrån | 47 | scb.se |
| CSNFS | Centrala studiestödsnämnden | 13 | csn.se, konsoliderade versioner |
| STEMFS | Statens energimyndighet | 38 (ändringshistoriken för STEMFS 2018:5 och 2019:1 kunde inte hämtas) | energimyndigheten.a-w2m.se |
| MIGRFS | Migrationsverket | 21 | migrationsverket.se |
| PMFS | Polismyndigheten | 73 av 74, varav 23 i RPSFS (RPSFS 2009:22 finns bara som bild och kunde inte läsas) | polisen.se |
| IAFFS | Inspektionen för arbetslöshetsförsäkringen | 4 | iaf.se |
| IMYFS | Integritetsskyddsmyndigheten | 1 | imy.se |
| KFS | Kommerskollegium | 4 (i KFS 1991:10 och 1996:3 är delar av texten oläsliga på grund av teckenkodningen) | kommerskollegium.se |
| RIFS | Revisorsinspektionen | 4 | revisorsinspektionen.se |
| RGKFS | Riksgäldskontoret | 6, varav en äldre föreskrift tryckt i SFS (1990:978) | riksgalden.se |
| SGU-FS | Sveriges geologiska undersökning | 6 | sgu.se |
| SiSFS | Statens institutionsstyrelse | 31, varav SiSUVFS 2024:1 (finns bara som bild och lästes i den konsoliderade versionen) | stat-inst.se |
| UHRFS | Universitets- och högskolerådet | 15 | uhr.se, konsoliderade versioner där sådana finns |
| MEMYFS | Mediemyndigheten | 7, varav 2 i MPRTFS | [mediemyndigheten.se](https://mediemyndigheten.se/om-oss/lagar-forordningar-och-foreskrifter/) |
| MDFFS | Myndigheten för digital förvaltning | 6 (MDFFS 2026:3 börjar gälla först 2027 och ingår inte) | [digg.se](https://www.digg.se/om-oss/forfattningssamling), PDF:er och HTML |
| MTFS | Myndigheten för tillväxtpolitiska utvärderingar och analyser | 3 | [tillvaxtanalys.se](https://www.tillvaxtanalys.se/statistik/tillvaxtanalysforeskrifter.125740.html) |
| KRFS | Statens kulturråd | 11 från fem myndigheter i den gemensamma förteckningen | [kulturradet.se](https://www.kulturradet.se/om-oss/forfattningssamling/) |
| TVFS | Tillväxtverket | 8, varav en från Svenska ESF-rådet | [tillvaxtverket.se](https://tillvaxtverket.se/tillvaxtverket/omtillvaxtverket/varverksamhet/foreskrifter.595.html) och länkade föreskrifter från ESF-rådet |
| TPPVFS | Totalförsvarets plikt- och prövningsverk | 3, varav 2 i TRMFS | [pliktverket.se](https://www.pliktverket.se/om-myndigheten/vart-uppdrag/lag-och-ratt/foreskrifter) |
| UFS | Upphandlingsmyndigheten | 2 | [upphandlingsmyndigheten.se](https://www.upphandlingsmyndigheten.se/rapporter-och-statistik/upphandlingsmyndighetens-forfattningssamling/), tryckta omtryck |
| KVFS | Kriminalvården | 15 | lagar |
| KBVFS | Kustbevakningen | 4 | lagar |
| AFFS | Arbetsförmedlingen | 7 | lagar |
| ELSÄK-FS | Elsäkerhetsverket | 3 (bara grundföreskrifterna från 2022; samlingen är inte fullständigt granskad) | lagar |
| SIFS | Spelinspektionen | 9 (SIFS 2019:3 saknas i lagar) | lagar |
| TRVFS | Trafikverket | 39 (lokala hastighetsföreskrifter ingår inte) | lagar |
| KOVFS | Konsumentverket | 11 av 12 (KOVFS 2011:4 finns bara som bild) | lagar |
| NFS | Naturvårdsverket | 57 av 61 (fyra saknar läsbar text i lagar) | lagar |
| SvKFS | Affärsverket svenska kraftnät | 4 | lagar |
| FFS | Försvarsmakten | 47 av 48 (FFS 1978:51 finns bara som bild) | lagar |
| TSFS | Transportstyrelsen | 324 (alla gällande grundföreskrifter; 188 i konsoliderad version, 136 utan ändringar) | transportstyrelsen.se |
| VALFS | Valmyndigheten | 2 (i omtrycken VALFS 2026:2 och 2024:1) | val.se |
| VRFS | Vetenskapsrådet | 3, inklusive Etikprövningsmyndighetens föreskrifter | vr.se |
| RA-FS | Riksarkivet | 18 | lagar |
| SJÖFS | Sjöfartsverket | 40 | sjofartsverket.se |
| STFS | Sametinget | 12 | lagar |
| MYHFS | Myndigheten för yrkeshögskolan | 21 | myh.se |
| LIVSFS | Livsmedelsverket | 43, inklusive föregångaren SLVFS | livsmedelsverket.se |
| TFS | Tullverket | 24 | lagar |
| PRVFS | Patent- och registreringsverket | 13 | prv.se |
| DVFS | Domstolsverket | 51 | lagar, avgränsning efter myndighetens regelförteckning enligt 18 c § (februari 2026) |
| FKFS | Försäkringskassan | 146 (föregångaren RFFS ingår inte) | lagar, avgränsning efter myndighetens regelförteckning enligt 18 c § (februari 2026) |
| ÅFS | Åklagarmyndigheten | 22 | aklagare.se |
| 01FS | Länsstyrelsen i Stockholms län | 32 av 226 identifierade 01FS-beteckningar i regelförteckningen per den 31 december 2024; äldre beteckningar och svårlästa tabellrader ingår inte i nämnaren. Ändringar 2025–2026 har sökts. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 12FS | Länsstyrelsen i Skåne län | 15 av 59 identifierade grundförfattningar (11FS och 12FS) i regelförteckningen per den 31 december 2025. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 14FS | Länsstyrelsen i Västra Götalands län | 239 grundförfattningar i regelförteckningen per den 31 december 2025 efter avdrag för senare upphävanden enligt registret; en ändringsförfattning (14FS 2005:95) kunde inte läsas. | lansstyrelsen.se, tryckta författningar och regelförteckning och senare register i XLSX-format |
| 03FS | Länsstyrelsen i Uppsala län | 46 av 55 grundförfattningar i den odaterade regelförteckning som publicerades den 6 februari 2025. | lansstyrelsen.se, tryckta författningar och regelförteckning; enstaka äldre texter från lagar |
| 04FS | Länsstyrelsen i Södermanlands län | 50 av 53 utvalda grundförfattningar i regelförteckningen per den 31 december 2025; 176 naturvårdsbeslut utelämnades. Två ändringstexter saknas. | lansstyrelsen.se, tryckta författningar och regelförteckning; enstaka äldre texter från lagar |
| 06FS | Länsstyrelsen i Jönköpings län | 51 av 79 grundförfattningar i den äldre regelförteckningen per den 31 december 2019; gällande status i dag är inte verifierad. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 07FS | Länsstyrelsen i Kronobergs län | 12 av 15 grundförfattningar i regelförteckningen per den 31 december 2025. | lansstyrelsen.se, tryckta författningar och regelförteckning; enstaka äldre texter från lagar |
| 08FS | Länsstyrelsen i Kalmars län | 59 av 147 grundförfattningar i regelförteckningen per den 31 december 2025, inklusive äldre beteckningar. | lansstyrelsen.se, tryckta författningar och regelförteckning; enstaka äldre texter från lagar |
| 10FS | Länsstyrelsen i Blekinge län | 13 utvalda grundförfattningar i regelförteckningen per den 31 december 2025; ett naturvårdsbeslut utelämnades. Vissa årsvisa regler avser 2025. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 13FS | Länsstyrelsen i Hallands län | 68 av 101 utvalda beteckningar (inte säkert skilda grundförfattningar) i den äldre regelförteckningen per den 31 december 2020; 33 saknar läsbar text och gällande status i dag är inte verifierad. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 17FS | Länsstyrelsen i Värmlands län | 47 av 75 utvalda grundförfattningar i regelförteckningen per den 1 januari 2026, efter avdrag för två senare upphävanden; 12 lästa med maskinell OCR. 28 saknar text, sex ändringar har inte granskats och en grundförfattning är bara delvis läst. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 21FS | Länsstyrelsen i Gävleborgs län | 86 av 91 utvalda grundförfattningar i regelförteckningen per den 1 januari 2026; sju lästa med maskinell OCR. Fem saknar text och en ändringstext har återfunnits med OCR men inte arbetats in i den tidigare lästa grundtexten. Publiceringar till och med 21FS 2026:14 har granskats. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| 22FS | Länsstyrelsen i Västernorrlands län | 147 av 151 utvalda grundförfattningar i regelförteckningen per den 31 december 2024, varav två lästa med maskinell OCR; ändringar 2025–2026 har sökts. Fyra saknar text och fem tidigare granskade grundförfattningar saknar fullständig ändringstext. | lansstyrelsen.se, tryckta författningar och regelförteckning; enstaka äldre texter från lagar |
| 24FS | Länsstyrelsen i Västerbottens län | 38 av 39 utvalda grundförfattningar i regelförteckningen per den 31 december 2025; 14 lästa med maskinell OCR. En saknar text och tre ändringstexter saknas. Publiceringar till och med oktober 2026 har granskats; 24FS 2026:55 ändrar inte någon grundförfattning i listan, senare arkiv inte fullständigt tillgängligt. | lansstyrelsen.se, tryckta författningar och regelförteckning |
| RFS | Riksdagsförvaltningen | 36 av 37 grundförfattningar i registret per den 1 oktober 2026; RFS 1988:1 finns bara som bild och kunde inte läsas. | riksdagen.se, tryckta och konsoliderade texter; en text från lagar |
| STAFS | Swedac | Alla 37 gällande grundföreskrifter; två ändringar som träder i kraft först 2027 utelämnade. | regelverk.swedac.se, ändringsförfattningar och textversioner |
| KKVFS | Konkurrensverket | Alla tre gällande grundföreskrifter | konkurrensverket.se, tryckta texter hämtade i webbläsare |
| PTSFS | Post- och telestyrelsen | Alla 31 gällande grundföreskrifter; PTSFS 2020:4 och 2021:1 lästes i konsoliderad lydelse | pts.se, texter hämtade i webbläsare |
| BOLFS | Bolagsverket | Alla 12 gällande grundföreskrifter enligt förteckningen uppdaterad den 3 september 2025 samt sju ändringsförfattningar | bolagsverket.se, tryckta texter hämtade i webbläsare |

Sammanlagt 2 781 föreskrifter med 16 661 lagrumshänvisningar (3 538 i fas 1; 1 767, 2 502, 352, 361, 1 398,
1 758, 430, 485, 223, 402, 401, 251 och 81 i omgång 1–13 av fas 2; samt 2 158 i TSFS; ytterligare 64 efter skannerrättningar och 327 respektive 163 i omgång 15–16) och 1 110 kandidater från skannern.
Skannerrättningarna den 10 december gav 89 ytterligare kandidater, varav sju fynd och tre felskrivna SFS-nummer redovisas.
Dessutom granskades en manuellt identifierad kandidat vardera i 04FS och BOLFS (1 112 kandidater i resultatfilerna). I omgångarna 5–6
och i vissa länssamlingar samt RFS användes textsamlingen lagar när läsbar myndighetstext saknades (se Källor och tack).

AGVFS och SJVFS har ännu inte granskats. För AGVFS innehåller lagar bara metadata, och robots.txt tillåter inte
hämtning av de tryckta föreskrifterna. Jordbruksverket (SJVFS) har omkring 330 grundföreskrifter, och robots.txt på
den server där PDF-filerna ligger tillåter inte hämtning. SKOLFS hoppades över eftersom det inte gick att fastställa
vilka föreskrifter som gäller. Elva föreskrifter med möjliga fynd väntar på kontroll i webbläsare. SKVFS väntar på hämtning med webbläsare (se [docs/browser-queue.md](docs/browser-queue.md)).
För 05FS, 09FS, 18FS, 19FS, 20FS, 23FS och 25FS hittades ingen regelförteckning; FRAFS och UBMFS kunde
inte verifieras genom ett fullständigt register. Dessa nio samlingar räknas inte som granskade.

Texten som lästes är den gällande lydelsen: myndighetens konsoliderade version om den täcker den senaste ändringen,
annars grundförfattningen följd av tillgängliga ändringsförfattningar. För länssamlingarna är underlaget
avgränsat till den senast funna regelförteckningen; dess datum och kända luckor anges i tabellen och i
[docs/collections/](docs/collections/). Där förteckningen är äldre än ungefär två år (06FS, 13FS) publiceras
inga fynd som gällande. Särskilda naturvårdsregister och lokala trafikföreskrifter i STFS/RDT har inte granskats.

## Metod

1. **Hänvisningar.** Fasta regler (inga språkmodeller) läser "lagen (2011:1244)", "förordningen (2007:1244)",
   "SFS 1987:10", balkar som "miljöbalken" och paragrafhänvisningar som står direkt före lagen ("3 kap. 5 § lagen
   (...)").
2. **Status.** Varje hänvisning slås upp i strukturen från
   [lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law) (Gustav Fredrikson, CC0). Den bygger på
   Riksdagens öppna data via [lexifina/sweden-law](https://github.com/lexifina/sweden-law), med lydelse per
   28 oktober 2026.
3. **Granskning.** Varje kandidat lästes i sitt sammanhang. Övergångsbestämmelser, avsiktliga hänvisningar till
   äldre lag, bestämmelser som redan ändrats och lagar som träder i kraft efter 28 oktober 2026 sorterades bort.
   Detsamma gäller hänvisningar som en hänvisningsregel i SFS styr om till den nya lagen. Exempel: KBMFS 2003:3
   räknar arvodet utifrån prisbasbeloppet enligt lagen (1962:381) om allmän försäkring, men 1 kap. 7 § och
   2 kap. 4 § lagen (2010:111) om införande av socialförsäkringsbalken styr om hänvisningen till
   socialförsäkringsbalken. I fas 2 har en andra granskare (Claude Opus) granskat alla fynd som Codex bekräftat. I
   omgång 1 behölls alla 43 fynd och det felskrivna numret utom KBMFS 2003:3, och anmärkningarna skrevs om. I
   omgång 2 behölls alla 84 fynd. 31 fynd i PMFS flyttades till föreskrifter för en ordning som har upphört (se
   Fynd), och det felskrivna numret i CSNFS 2001:1 redovisas i stället som en avvikelse mellan konsoliderad och
   tryckt text. I omgång 3 behölls båda fynden, efter en kontroll av att ingen av de nya förordningarna styr om
   hänvisningar till den gamla. I omgång 5 sorterades två kandidater bort: hänvisningen i FFS 1996:16 styrs om
   genom reglerna om prisbasbelopp i lagen (2010:111), och bestämmelsen i FFS 2010:2 hade redan fått ny lydelse
   genom FFS 2010:8. Fem fynd flyttades till föreskrifter för en ordning som har upphört. Vid den andra
   granskningen av TSFS behölls samtliga fynd och felskrivningar. Från omgång 6 sammanställer Codex källunderlag
   för varje fynd och felskrivning, och Claude Opus avgör vad som ska behållas, tas bort eller klassas om (se
   [docs/review-evidence-brief.md](docs/review-evidence-brief.md)). I omgång 6 sorterades 10 av 36 poster bort
   vid den granskningen, och åtta flyttades till föreskrifter för en ordning som har upphört. Från omgång 7 ger
   Codex även utlåtandet; Claude Opus kontrollerar osäkra fall, alla strykningar och alla frågor om hänvisningsregler
   (se [docs/review-verdict-brief.md](docs/review-verdict-brief.md)). I omgång 7–11
   behölls 68 fynd och 17 felskrivningar; elva hänvisningar styrdes om och fem kunde inte verifieras.
   Ett ytterligare möjligt tryckfel i 03FS 2002:57 kunde inte kontrolleras i den tryckta texten.
4. **Bevis.** Varje bekräftat fynd skrivs som Lean 4-kod. Lean-kärnan kontrollerar att de citerade orden innehåller
   lagens nummer och att lagen (eller paragrafen) inte gäller enligt strukturen. Kärnan och strukturen är Gustav
   Fredriksons, återanvända oförändrade (fäst vid commit `7f2ef8a`).
5. **Tryckt text.** Varje fynd jämfördes med den tryckta författningen: grundförfattningen eller den
   ändringsförfattning som gav bestämmelsen dess nuvarande lydelse. Bara fynd som finns i den tryckta texten
   redovisas som fynd. Tio fynd från fas 1 återkallades vid den kontrollen; inget publicerat fynd från fas 2.

Ett bevis visar att hänvisningen pekar på något som inte gäller. Det visar inte att bestämmelsen saknar
rättsverkan. Övergångsregler eller allmänna hänvisningsregler kan ge den verkan ändå, och sådana fall anges i
anmärkningen.

## Fynd

De flesta fynden i MCFFS (25 av 31) gäller föreskrifter för en ordning som har upphört. 20 av dem finns i åtta
äldre föreskrifter från Sprängämnesinspektionen (SÄIFS), Statens räddningsverk (SRVFS) och MSB (MSBFS 2009:7) som
meddelades med stöd av lagen (1988:868) och förordningen (1988:1145) om brandfarliga och explosiva varor. Båda
ersattes den 1 september 2010 (SFS 2010:1011 och 2010:1075), men föreskrifterna har inte meddelats på nytt och
står fortfarande som gällande i myndighetens förteckning. För dem är frågan snarare om de ska upphävas eller
ersättas än om hänvisningen ska rättas.

Polismyndigheten (PMFS, med äldre RPSFS) har flest fynd i omgång 2: 75 i 18 föreskrifter. 36 av dem hänvisar till
vapenlagen (1996:67) eller vapenförordningen (1996:70). Båda ersattes den 1 juni 2026 av vapenlagen (2026:408) och
vapenförordningen (2026:409), men hänvisningarna till de gamla författningarna står kvar i tio föreskrifter. Sex av
dem meddelades med stöd av vapenförordningen (1996:70), och ingen hänvisningsregel i SFS styr om hänvisningarna
till den nya förordningen. Alla 31 fynd i de sex föreskrifterna räknas därför som fynd i föreskrifter för en
ordning som har upphört, även de som gäller andra lagar. För dem är frågan snarare om de ska ersättas av nya
föreskrifter som meddelas med stöd av den nya förordningen. Övriga PMFS-fynd finns bland annat i utbildningsplaner för väktare
och skyddsvakter och i äldre RPSFS-föreskrifter, med hänvisningar till exempelvis personuppgiftslagen (1998:204),
polisdatalagen och säkerhetsskyddslagen (1996:627).

Två fall behöver en kommentar. PFS 2012:9 4 § hänvisar till lagen (2004:543) om samtjänst vid medborgarkontor, som
fortfarande gäller för samtjänstavtal som ingåtts före den 1 juni 2019. Hänvisningen kan alltså ha betydelse för
sådana avtal, vilket anges i anmärkningen. De fyra hänvisningarna till personuppgiftslagen (1998:204) i RPSFS
2012:19, 2012:22 och 2012:30 redovisas som fynd, eftersom övergångsbestämmelserna till lagen (2018:218) bara gäller
hänvisningar i lag eller förordning och inte i myndighetsföreskrifter.

Omgång 3 gav två fynd, båda i bestämmelser som tillämpas. KFS 2020:1 4 § hänvisar till förordningen (2007:1244) om
konsekvensutredning vid regelgivning. Den ersattes den 6 maj 2024 av förordningen (2024:183) om
konsekvensutredningar, vars övergångsbestämmelser bara behåller 6–7 §§ i den gamla förordningen för kommittéer och
särskilda utredare som tillsatts tidigare. SiSUVFS 2024:1 1 § anger socialtjänstförordningen (2001:937) bland de
författningar som föreskrifterna kompletterar. Den ersattes den 1 juli 2025 av socialtjänstförordningen (2025:468).
Ingen av de nya förordningarna styr om hänvisningar till den gamla. I de övriga sex samlingarna i omgången hittades
inga fynd.

Omgång 4 gav fyra fynd. Tre gäller föreskrifter för den avslutade programperioden 2014–2020: TVFS 2015:1 hänvisar till
kommunallagen (1991:900) och TVFS 2016:1 (Svenska ESF-rådet) hänvisar på två ställen till lagen (2007:1091) om
offentlig upphandling. I TRMFS 2017:1 hänvisar 4 kap. 13 §, som fortfarande tillämpas, till
säkerhetsskyddslagen (1996:627), som ersattes den 1 april 2019 av säkerhetsskyddslagen (2018:585). I de övriga fem
samlingarna hittades inga fynd.

I omgång 5 publicerades först 23 fynd och ett felskrivet SFS-nummer. Efter kontroll av tryckt text via webbläsare
publiceras 26 fynd: tio i NFS, ett i SvKFS, fjorton i FFS och ett i KVFS, samt två felskrivna SFS-nummer.
En hänvisning i KVFS hade redan ändrats och fem kandidater i KBVFS och AFFS publiceras inte, eftersom tryckt text
respektive ändringshistorik inte kunnat kontrolleras fullständigt ([docs/browser-queue.md](docs/browser-queue.md)).

Därefter granskades Transportstyrelsens författningssamling (TSFS). Granskningen gav 18 fynd, varav 15 i
bestämmelser som fortfarande tillämpas och tre i föreskrifter för en ordning som har upphört, samt fem
felskrivna SFS-nummer. Alla kontrollerades mot den tryckta författningen.

I omgång 6 publicerades först 25 fynd, senare 26 efter kontroll av tryckt text i RA-FS 2009:1, 1 kap. 12 §.
Av dessa är 14 i bestämmelser som fortfarande tillämpas och tolv i föreskrifter för en ordning som har upphört.
Dessutom publicerades ett felskrivet SFS-nummer i SJÖFS 2004:25. En avvikelse upptäcktes i den konsoliderade
versionen av ÅFS 2013:3 (P2-AAFS-3): i den tryckta ändringen ÅFS 2019:1 hade hänvisningen redan ersatts.

I omgång 7–10 granskades fjorton länssamlingar, ofta delvis. Omgång 7 gav fem fynd och en felskrivning;
omgång 8 elva fynd och nio felskrivningar. Omgång 9 gav inga fynd i de granskade texterna. Omgång 10 gav
48 fynd och sju felskrivningar. Av fynden i 22FS gäller flertalet äldre hänvisningar i skyddsföreskrifter
för vattentäkter: till förordningen (1961:568) om brandfarliga varor eller äldre miljöskyddsförordningar.
Regelförteckningens datum står i varje anmärkning; ändringar 2025–2026 har sökts i de två år gamla
förteckningarnas samlingar. Det innebär inte att samtliga granskade föreskrifter har verifierad gällande
lydelse den 10 december 2026.

Omgång 11 gav fyra fynd i RFS, i bestämmelser som fortfarande tillämpas, och inga i de granskade STAFS-texterna.

<!-- FINDINGS-TABLE -->
| Samling | Gällande lydelse, fel | Föreskrift för upphörd ordning |
|---|---|---|
| Boverket (BFS) | 2 | 1 |
| Finansinspektionen (FFFS) | 5 | 1 |
| Socialstyrelsen (SOSFS, HSLF-FS) | 23 | 1 |
| Arbetsmiljöverket (AFS) | 0 | 0 |
| Myndigheten för civilt försvar (MCFFS) | 6 | 25 |
| Strålsäkerhetsmyndigheten (SSMFS) | 2 | 0 |
| Kemikalieinspektionen (KIFS) | 1 | 0 |
| Skogsstyrelsen (SKSFS) | 1 | 0 |
| Havs- och vattenmyndigheten (HVMFS) | 5 | 0 |
| Energimarknadsinspektionen (EIFS) | 1 | 1 |
| Kronofogdemyndigheten (KFMFS) | 0 | 0 |
| Elsäkerhetsverket (ELSÄK-FS) | 0 | 0 |
| Naturvårdsverket (NFS) | 8 | 2 |
| Lantmäteriet (LMFS) | 1 | 0 |
| Kammarkollegiet (KAMFS) | 0 | 0 |
| Pensionsmyndigheten (PFS) | 3 | 0 |
| Statistiska centralbyrån (SCB-FS) | 0 | 0 |
| Centrala studiestödsnämnden (CSNFS) | 1 | 0 |
| Statens energimyndighet (STEMFS) | 3 | 0 |
| Migrationsverket (MIGRFS) | 1 | 0 |
| Polismyndigheten (PMFS) | 44 | 31 |
| Spelinspektionen (SIFS) | 0 | 0 |
| Trafikverket (TRVFS) | 0 | 0 |
| Inspektionen för arbetslöshetsförsäkringen (IAFFS) | 0 | 0 |
| Integritetsskyddsmyndigheten (IMYFS) | 0 | 0 |
| Kommerskollegium (KFS) | 1 | 0 |
| Revisorsinspektionen (RIFS) | 0 | 0 |
| Riksgäldskontoret (RGKFS) | 0 | 0 |
| Sveriges geologiska undersökning (SGU-FS) | 0 | 0 |
| Statens institutionsstyrelse (SiSFS) | 1 | 0 |
| Universitets- och högskolerådet (UHRFS) | 0 | 0 |
| Arbetsförmedlingen (AFFS) | 0 | 0 |
| Affärsverket svenska kraftnät (SvKFS) | 1 | 0 |
| Försvarsmakten (FFS) | 10 | 4 |
| Mediemyndigheten (MEMYFS) | 0 | 0 |
| Myndigheten för digital förvaltning (MDFFS) | 0 | 0 |
| Myndigheten för tillväxtpolitiska utvärderingar och analyser (MTFS) | 0 | 0 |
| Statens kulturråd (KRFS) | 0 | 0 |
| Tillväxtverket (TVFS) | 0 | 4 |
| Totalförsvarets plikt- och prövningsverk (TPPVFS) | 1 | 0 |
| Upphandlingsmyndigheten (UFS) | 0 | 0 |
| Kriminalvården (KVFS) | 1 | 0 |
| Kustbevakningen (KBVFS) | 0 | 0 |
| Konsumentverket (KOVFS) | 0 | 0 |
| Transportstyrelsen (TSFS) | 16 | 3 |
| Valmyndigheten (VALFS) | 0 | 0 |
| Vetenskapsrådet (VRFS) | 0 | 0 |
| Riksarkivet (RA-FS) | 1 | 0 |
| Sjöfartsverket (SJÖFS) | 1 | 0 |
| Sametinget (STFS) | 0 | 0 |
| Myndigheten för yrkeshögskolan (MYHFS) | 1 | 0 |
| Livsmedelsverket (LIVSFS) | 0 | 6 |
| Tullverket (TFS) | 3 | 4 |
| Patent- och registreringsverket (PRVFS) | 0 | 2 |
| Domstolsverket (DVFS) | 1 | 0 |
| Försäkringskassan (FKFS) | 0 | 0 |
| Åklagarmyndigheten (ÅFS) | 10 | 0 |
| Länsstyrelsen i Stockholms län (01FS) | 1 | 0 |
| Länsstyrelsen i Skåne län (12FS) | 0 | 0 |
| Länsstyrelsen i Västra Götalands län (14FS) | 2 | 2 |
| Länsstyrelsen i Uppsala län (03FS) | 0 | 0 |
| Länsstyrelsen i Södermanlands län (04FS) | 2 | 1 |
| Länsstyrelsen i Jönköpings län (06FS) | 0 | 0 |
| Länsstyrelsen i Kronobergs län (07FS) | 0 | 1 |
| Länsstyrelsen i Kalmars län (08FS) | 7 | 0 |
| Länsstyrelsen i Blekinge län (10FS) | 0 | 0 |
| Länsstyrelsen i Hallands län (13FS) | 0 | 0 |
| Länsstyrelsen i Värmlands län (17FS) | 0 | 0 |
| Länsstyrelsen i Gävleborgs län (21FS) | 11 | 0 |
| Länsstyrelsen i Västernorrlands län (22FS) | 49 | 0 |
| Länsstyrelsen i Västerbottens län (24FS) | 1 | 0 |
| Riksdagsförvaltningen (RFS) | 4 | 0 |
| Swedac (STAFS) | 1 | 0 |
| Konkurrensverket (KKVFS) | 0 | 0 |
| Post- och telestyrelsen (PTSFS) | 0 | 0 |
| Bolagsverket (BOLFS) | 4 | 0 |

### Fel i bestämmelser som tillämpas

| Id | Föreskrift | Bestämmelse | Hänvisar till | Upphävd | Upphävd genom | Anmärkning |
|---|---|---|---|---|---|---|
| BFS-1 | BFS 2011:14 | 9 § (lydelse enligt BFS 2025:4) | lagen (2006:545) | 2026-06-01 | SFS 2026:440 | Kunskapskrav för certifierade kontrollansvariga nämner den upphävda lagen (2006:545) om skyddsrum. Den ersattes den 1 juni 2026 av lagen (2026:440) om skyddsrum och skyddade utrymmen. |
| BFS-2 | BFS 2011:14 | 9 § (lydelse enligt BFS 2025:4) | förordningen (2006:638) | 2026-06-01 | SFS 2026:443 | Samma punktlista nämner den upphävda förordningen (2006:638) om skyddsrum. Den ersattes den 1 juni 2026 av förordningen (2026:443) om skyddsrum och skyddade utrymmen. |
| FFFS-3 | FFFS 2007:17 | 4 kap. 11 § | 18 § förvaltningslagen (1986:223) | 2018-07-01 | SFS 2017:900 | 4 kap. 11 § hänvisar vid omröstning i disciplinnämnden till 18 § förvaltningslagen (1986:223). Den lagen upphävdes den 1 juli 2018 och ersattes av förvaltningslagen (2017:900), där omröstning regleras i 29 §. |
| FFFS-4 | FFFS 2011:14 | 5 § (tabell, verksamhetskod Finansföretag) | 2 kap. 15 § lagen (2007:528) | se anm. |  | Tabellen över verksamhetskoder i 5 § (konsoliderad version t.o.m. FFFS 2024:9) hänvisar till "2 kap. 15 § lagen (2007:528) om värdepappersmarknaden". 2 kap. i den lagen innehåller endast 1–6 §§ och någon 15 § tycks inte ha funnits; avsikten är troligen undantagen från tillståndsplikt i 2 kap. 5 §. |
| FFFS-5 | FFFS 2011:27 | bilaga 3, 21 b § | 13 kap. 24 § försäkringsrörelselagen (2010:2043) | se anm. |  | Bilaga 3, 21 b § (post AA.V.1 Reservfond) hänvisar till 13 kap. 24 § försäkringsrörelselagen (2010:2043). Den paragrafen upphävdes den 1 juli 2016 genom lag (2016:121); reservfond i försäkringsföreningar regleras nu genom 13 kap. 8 § lagen (2018:672) om ekonomiska föreningar. |
| FFFS-6 | FFFS 2013:8 | 2 kap. 4 § | lagen (1987:667) | 2018-07-01 | SFS 2018:673 | 2 kap. 4 § (lydelse från 2020-01-01) definierar koncern bl.a. enligt lagen (1987:667) om ekonomiska föreningar. Den lagen upphävdes den 1 juli 2018 och ersattes av lagen (2018:672) om ekonomiska föreningar. |
| FFFS-7 | FFFS 2019:23 | bilaga 3, 33 § | 13 kap. 24 § försäkringsrörelselagen (2010:2043) | se anm. |  | Bilaga 3, 33 § (post AA.V.1 Reservfond) hänvisar, jämte 13 kap. 8 § lagen (2018:672), till 13 kap. 24 § försäkringsrörelselagen (2010:2043). Den paragrafen upphävdes redan den 1 juli 2016 genom lag (2016:121). |
| SOS-1 | SOSFS 1996:28 | kommentaren i avsnitt 2 (Respekt för den avlidne) | 2 § lagen (1994:953) | 1999-01-01 | SFS 1998:532 | Kommentartexten hänvisar till 2 § lagen (1994:953) om åligganden för personal inom hälso- och sjukvården, som upphävdes den 1 januari 1999 (ersatt av lagen (1998:531), som i sin tur ersattes av patientsäkerhetslagen (2010:659) 2011). Övergångsregeln 13 § lagen (1998:532) omfattar hänvisningar i 'lag eller annan författning' och därmed även myndighetsföreskrifter, men den pekar på lagen (1998:531) som i sin tur upphävdes den 1 januari 2011. |
| SOS-2 | SOSFS 1996:28 | kommentaren i avsnitt 3.3 (till 11 § obduktionslagen) | 6 § lagen (1984:542) | 1999-01-01 | SFS 1998:532 | Kommentartexten hänvisar till 6 § lagen (1984:542) om behörighet att utöva yrke inom hälso- och sjukvården m.m., som upphävdes den 1 januari 1999; behörighetsreglerna finns i dag i patientsäkerhetslagen (2010:659). Övergångsregeln 13 § lagen (1998:532) omfattar hänvisningar i 'lag eller annan författning' och därmed även myndighetsföreskrifter, men den pekar på lagen (1998:531) som i sin tur upphävdes den 1 januari 2011. |
| SOS-3 | SOSFS 1996:28 | kommentaren i avsnitt 3.4 (Initiativ till obduktion) | 15 § förordningen (1994:1290) | 1999-01-01 | SFS 1998:1513 | Kommentartexten hänvisar till 15 § förordningen (1994:1290) om åligganden för personal inom hälso- och sjukvården, som upphävdes den 1 januari 1999 (ersatt av förordningen (1998:1513), i sin tur ersatt av patientsäkerhetsförordningen (2010:1369) 2011). |
| SOS-4 | SOSFS 1996:28 | kommentaren i avsnitt 3.4 (Initiativ till obduktion) | 3 § förordningen (1996:933) | 2017-04-01 | SFS 2017:80 | Kommentartexten hänvisar till 3 § förordningen (1996:933) om verksamhetschef inom hälso- och sjukvården, som upphävdes den 1 april 2017 genom hälso- och sjukvårdsförordningen (2017:80). |
| SOS-5 | SOSFS 1996:28 | kommentaren i avsnitt 7 (Implantat) | lagen (1993:584) | 2021-07-15 | SFS 2021:600 | Kommentartexten anger att implantat regleras av lagen (1993:584) om medicintekniska produkter, som upphävdes den 15 juli 2021 och ersattes av lagen (2021:600) med kompletterande bestämmelser till EU:s förordningar om medicintekniska produkter. |
| SOS-6 | SOSFS 1996:28 | kommentaren i avsnitt 8 (Straffbestämmelser, överklagande m.m.) | lagen (1994:954) | 1999-01-01 | SFS 1998:532 | Kommentartexten hänvisar till lagen (1994:954) om disciplinpåföljd m.m. på hälso- och sjukvårdens område, som upphävdes den 1 januari 1999; motsvarande regler finns i dag i patientsäkerhetslagen (2010:659). Övergångsregeln 13 § lagen (1998:532) omfattar hänvisningar i 'lag eller annan författning' och därmed även myndighetsföreskrifter, men den pekar på lagen (1998:531) som i sin tur upphävdes den 1 januari 2011. |
| SOS-7 | SOSFS 2005:26 | 3 § och 27 § | avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | 3 § (lydelse enligt HSLF-FS 2017:24) och 27 § hänvisar till avfallsförordningen (2011:927), som upphävdes den 1 augusti 2020 och ersattes av avfallsförordningen (2020:614); den senare ändringen HSLF-FS 2020:82 rättade inte detta. Ingen allmän hänvisningsregel finns i den nya förordningen. |
| SOS-8 | SOSFS 2008:21 | 2 § | 3 §§ vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 2 § avgränsar vilka skjutvapen som avses genom 1 kap. 2 och 3 §§ och 2 kap. 1 och 2 §§ vapenlagen (1996:67), som upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408), som saknar en allmän hänvisningsregel. Senaste ändring av föreskrifterna är HSLF-FS 2017:18; ingen senare ändring har hittats. |
| SOS-9 | SOSFS 2009:28 | 3 kap. 7 a § | 6 kap. 7 § patientdatalagen (2008:355) | se anm. |  | 7 a § (HSLF-FS 2017:14) hänvisar till 6 kap. 7 § patientdatalagen (2008:355), men hela 6 kap. upphävdes den 1 januari 2023 genom SFS 2022:915; reglerna om sammanhållen dokumentation finns nu i lagen (2022:913) om sammanhållen vård- och omsorgsdokumentation. |
| SOS-10 | SOSFS 2009:29 | 2 kap. 3 a § | 6 kap. 7 § patientdatalagen (2008:355) | se anm. |  | 3 a § (HSLF-FS 2017:13) hänvisar till 6 kap. 7 § patientdatalagen (2008:355), men hela 6 kap. upphävdes den 1 januari 2023 genom SFS 2022:915; reglerna om sammanhållen dokumentation finns nu i lagen (2022:913) om sammanhållen vård- och omsorgsdokumentation. |
| SOS-11 | SOSFS 2009:30 | 1 kap. 5 § | lagen (2002:297) | 2023-07-01 | SFS 2023:38 | 1 kap. 5 § hänvisar till lagen (2002:297) om biobanker i hälso- och sjukvården m.m. för krav på information och samtycke; lagen upphävdes den 1 juli 2023 och ersattes av biobankslagen (2023:38), som saknar en allmän hänvisningsregel. |
| SOS-12 | SOSFS 2009:30 | 2 kap. 6 a § | 6 kap. 7 § patientdatalagen (2008:355) | se anm. |  | 6 a § (HSLF-FS 2017:34) hänvisar till 6 kap. 7 § patientdatalagen (2008:355), men hela 6 kap. upphävdes den 1 januari 2023 genom SFS 2022:915; reglerna om sammanhållen dokumentation finns nu i lagen (2022:913) om sammanhållen vård- och omsorgsdokumentation. |
| SOS-14 | SOSFS 2009:31 | 1 kap. 6 § | lagen (2002:297) | 2023-07-01 | SFS 2023:38 | 1 kap. 6 § hänvisar till lagen (2002:297) om biobanker i hälso- och sjukvården m.m. för krav på information och samtycke; lagen upphävdes den 1 juli 2023 och ersattes av biobankslagen (2023:38). |
| SOS-15 | SOSFS 2009:31 | 2 kap. 4 § | 4 kap. 9 § lagen (2002:297) | 2023-07-01 | SFS 2023:38 | 2 kap. 4 § (lydelse enligt SOSFS 2013:14) hänvisar till 4 kap. 9 § lagen (2002:297) om villkoren för att lägga ned en biobank; lagen upphävdes den 1 juli 2023 och ersattes av biobankslagen (2023:38). |
| SOS-16 | SOSFS 2009:31 | 3 kap. 9 a § | 6 kap. 7 § patientdatalagen (2008:355) | se anm. |  | 9 a § (HSLF-FS 2017:35) hänvisar till 6 kap. 7 § patientdatalagen (2008:355), men hela 6 kap. upphävdes den 1 januari 2023 genom SFS 2022:915; reglerna om sammanhållen dokumentation finns nu i lagen (2022:913) om sammanhållen vård- och omsorgsdokumentation. |
| SOS-17 | SOSFS 2009:32 | 2 kap. 4 a § | 6 kap. 7 § patientdatalagen (2008:355) | se anm. |  | 4 a § (HSLF-FS 2017:36) hänvisar till 6 kap. 7 § patientdatalagen (2008:355), men hela 6 kap. upphävdes den 1 januari 2023 genom SFS 2022:915; reglerna om sammanhållen dokumentation finns nu i lagen (2022:913) om sammanhållen vård- och omsorgsdokumentation. |
| SOS-18 | SOSFS 2012:6 | 4 § (allmänt råd) | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | Det allmänna rådet till 4 § hänvisar till socialtjänstlagen (2001:453), som upphävdes den 1 juli 2025 och ersattes av socialtjänstlagen (2025:400), som saknar en allmän hänvisningsregel. Föreskrifterna upphävs den 1 mars 2027 genom HSLF-FS 2026:35. |
| SOS-19 | SOSFS 2012:16 | 5 § | lagen (2005:258) | 2021-05-01 | SFS 2018:1212 | 5 § hänvisar till läkemedelsförteckningen enligt lagen (2005:258) om läkemedelsförteckning, som upphävdes den 1 maj 2021 och ersattes av lagen (2018:1212) om nationell läkemedelslista. |
| SOS-20 | HSLF-FS 2016:6 | bilaga 1 (fotnot) och bilaga 3 | 1 § lagen (1972:119) | 2025-07-01 | SFS 2024:239 | Blanketterna i bilagorna 1 och 3 hänvisar till 1 § lagen (1972:119) om fastställande av könstillhörighet i vissa fall och till 3 § 3 steriliseringslagen; lagen upphävdes den 1 juli 2025 (ersatt av lagen (2024:238) om fastställande av kön i vissa fall) och 3 § steriliseringslagen har sedan dess bara två punkter (SFS 2024:240). |
| SOS-22 | HSLF-FS 2017:80 | 7 § och 9 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | 7 § och 9 § (bevis om rätt att använda yrkestiteln undersköterska) hänvisar till socialtjänstlagen (2001:453), som upphävdes den 1 juli 2025 och ersattes av socialtjänstlagen (2025:400), som saknar en allmän hänvisningsregel. |
| SOS-23 | HSLF-FS 2022:49 | 7 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | 7 § hänvisar till tystnadsplikt i socialtjänstlagen (2001:453), som upphävdes den 1 juli 2025; 2 § hänvisar i gällande lydelse (t.o.m. HSLF-FS 2025:42) till socialtjänstlagen (2025:400), men 7 § har inte ändrats. |
| SOS-24 | HSLF-FS 2025:3 | 3 kap. 3 och 5 §§ (allmänna råd) och 5 kap. 2 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | 3 kap. 3 och 5 §§ (allmänna råd) och 5 kap. 2 § hänvisar till tystnadsplikt i socialtjänstlagen (2001:453), som upphävdes den 1 juli 2025; ändringen HSLF-FS 2025:45 uppdaterade andra hänvisningar till socialtjänstlagen (2025:400) men inte dessa. |
| SOS-25 | SOSFS 1996:28 | kommentaren i avsnitt 2 (Respekt för den avlidne) | sjukvårdslagen (1982:763, HSL) | 2017-04-01 | SFS 2017:30 | Kommentartexten hänvisar till 2 c § hälso- och sjukvårdslagen (1982:763, HSL), som upphävdes den 1 april 2017 och ersattes av hälso- och sjukvårdslagen (2017:30). Föreskriften har inga ändringar, så den tryckta grundförfattningen är gällande text. |
| P2-KIFS-1 | KIFS 2017:7 | 12 kap. 7 § | förordningen (2007:1205) | 2020-04-01 | SFS 2020:57 | 12 kap. 7 §, i lydelse enligt KIFS 2020:6, anger att det av förordningen (2007:1205) med instruktion för Läkemedelsverket framgår att Giftinformationscentralen är det utsedda organet i Sverige. Den förordningen upphävdes den 1 april 2020 och ersattes av förordningen (2020:57) med instruktion för Läkemedelsverket, där uppgiften finns i 20 §. |
| P2-SKSFS-1 | SKSFS 2002:2 | 7 kap. 5 § | växtskyddslagen (1972:318) | 2022-07-01 | SFS 2022:725 | Enligt 7 kap. 5 § får växtdelar och plantor saluföras endast om de står i överensstämmelse med växtskyddslagen (1972:318) eller föreskrifter som meddelats med stöd av den. Lagen upphävdes den 1 juli 2022 och ersattes av växtskyddslagen (2022:725). |
| P2-EIFS-2 | EIFS 2022:11 | 2 kap. 5 § | lagen (1997:614) | 2019-01-01 | SFS 2018:597 | 2 kap. 5 § hänvisar till lagen (1997:614) om kommunal redovisning. Den lagen upphävdes redan den 1 januari 2019 och ersattes av lagen (2018:597) om kommunal bokföring och redovisning. |
| P2-MCFFS-1 | MCFFS 2026:4 | 1 kap. 3 och 5 §§, 2 kap. 5–7 §§ och 3 kap. 4 § | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Undantagen i 1 kap. 3 och 5 §§, 2 kap. 5–7 §§ och 3 kap. 4 § hänvisar till vapenlagen (1996:67). Den lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-MCFFS-2 | MCFFS 2026:3 | 2 kap. 2, 4 och 5 §§ | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Undantagen från tillståndsplikt i 2 kap. 2, 4 och 5 §§ hänvisar till vapenlagen (1996:67). Den lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-MCFFS-3 | MSBFS 2024:11 | bilaga, 16.1.2 anm. 2 | avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | Anmärkning 2 till avsnitt 16.1.2 i bilagan anger att transport av avfall även regleras i avfallsförordningen (2011:927). Den förordningen upphävdes redan den 1 augusti 2020 och ersattes av avfallsförordningen (2020:614). |
| P2-MCFFS-4 | MSBFS 2021:8 | bilagan, punkt 1 | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | Punkt 1 i bilagan beskriver vård och omsorg bland annat som verksamhet enligt socialtjänstlagen (2001:453). Den lagen upphävdes den 1 juli 2025 och ersattes av socialtjänstlagen (2025:400). |
| P2-MCFFS-5 | MSBFS 2021:8 | bilagan, punkt 4 | lagen (1966:742) | 2025-01-01 | SFS 2024:1082 | Punkt 4 i bilagan avser byggnader med verksamhet som kräver tillstånd enligt lagen (1966:742) om hotell- och pensionatrörelse. Den lagen upphävdes den 1 januari 2025 och ersattes av lagen (2024:1082) om hotell- och pensionatsrörelser, som i stället kräver anmälan till Polismyndigheten. |
| P2-MCFFS-9 | MSBFS 2011:5 | 2 § | 24 § förordningen (2006:942) | 2016-04-01 | SFS 2015:1051 | 2 § hänvisar till signalen beredskapslarm enligt 24 § förordningen (2006:942) om krisberedskap och höjd beredskap. Den förordningen upphävdes den 1 april 2016; signalen beskrivs nu i 10 § förordningen (2015:1053) om totalförsvar och höjd beredskap. |
| P2-SSMFS-1 | SSMFS 2018:3 | 3 § | avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | Ordförklaringarna i 3 § hänvisar till avfallsförordningen (2011:927). Den förordningen upphävdes den 1 augusti 2020 och ersattes av avfallsförordningen (2020:614). |
| P2-SSMFS-2 | SSMFS 2008:12 | 7 § tredje stycket | säkerhetsskyddsförordningen (2018:658) | 2021-12-01 | SFS 2021:955 | 7 § tredje stycket, i lydelse enligt SSMFS 2022:3 (beslutad den 9 februari 2022), hänvisar till säkerhetsskyddsförordningen (2018:658). Den förordningen upphävdes redan den 1 december 2021 och ersattes av säkerhetsskyddsförordningen (2021:955). |
| P2-HVMFS-1 | FIFS 1994:14 | 1 § andra stycket och 2 § 3 | lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | 1 § andra stycket (lydelse enligt FIFS 2011:11) och definitionen av inomskärs i 2 § 3 utgår från baslinjerna i lagen (1966:374) om Sveriges sjöterritorium. Den lagen upphävdes den 1 mars 2018 och ersattes av lagen (2017:1272) om Sveriges sjöterritorium och maritima zoner. |
| P2-HVMFS-2 | FIFS 1994:14 | 2 § 4 | 3 § lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | Definitionen av utomskärs i 2 § 4 hänvisar till territorialhavet enligt 3 § lagen (1966:374) om Sveriges sjöterritorium. Den lagen upphävdes den 1 mars 2018 och ersattes av lagen (2017:1272) om Sveriges sjöterritorium och maritima zoner. |
| P2-HVMFS-3 | HVMFS 2019:21 | 3 § | förordningen (2018:1939) | 2026-05-15 | SFS 2026:311 | 3 § ger termer och begrepp samma betydelse som i förordningen (2018:1939) om invasiva främmande arter. Den förordningen upphävdes den 15 maj 2026 och ersattes av förordningen (2026:311) om invasiva främmande arter. |
| P2-HVMFS-4 | HVMFS 2019:21 | 8 § och 11 § | 8 § förordning (2018:1939) | 2026-05-15 | SFS 2026:311 | 8 § och 11 § (lydelse enligt HVMFS 2020:16) hänvisar till tillstånd enligt 8 § förordningen (2018:1939) om invasiva främmande arter. Den förordningen upphävdes den 15 maj 2026 och ersattes av förordningen (2026:311) om invasiva främmande arter. |
| P2-HVMFS-5 | FIFS 2004:2 | bilaga 2, punkt 8 | 21 § första stycket djurskyddslagen (1988:534) | 2019-04-01 | SFS 2018:1192 | Bilaga 2 punkt 8 avser Djurförsöksetiska nämndens utlåtande vid etisk prövning enligt 21 § första stycket djurskyddslagen (1988:534). Den lagen upphävdes den 1 april 2019 och ersattes av djurskyddslagen (2018:1192). |
| P2-LMFS-1 | LMFS 2016:1 | 1 kap. 3 § | lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | Definitionen av landgeografisk information i 1 kap. 3 §, i lydelse enligt LMFS 2019:3, hänvisar till lagen (1966:374) om Sveriges sjöterritorium. Den lagen upphävdes den 1 mars 2018 och ersattes av lagen (2017:1272) om Sveriges sjöterritorium och maritima zoner. |
| P2-PFS-1 | PFS 2012:9 | 4 § | lagen (2004:543) | 2019-06-01 | SFS 2019:212 | Enligt 4 §, i lydelse enligt PFS 2014:3, får personlig kod överlämnas där samtjänst enligt lagen (2004:543) om samtjänst vid medborgarkontor utövas. Den lagen upphävdes den 1 juni 2019 och ersattes av lagen (2019:212) om viss gemensam offentlig service; den upphävda lagen gäller bara för samtjänstavtal som ingåtts före den dagen. |
| P2-PFS-2 | PFS 2010:6 | 27 § | lagen (1994:137) | 2026-10-01 | SFS 2026:999 | 27 § hänvisar till bidrag till bostadskostnaden enligt lagen (1994:137) om mottagande av asylsökande m.fl. Den lagen upphävdes den 1 oktober 2026 och ersattes av mottagandelagen (2026:999). |
| P2-PFS-3 | PFS 2010:6 | 27 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | 27 § hänvisar till omkostnadsersättning till den som enligt socialtjänstlagen (2001:453) tagit emot barn i familjehem. Den lagen upphävdes den 1 juli 2025 och ersattes av socialtjänstlagen (2025:400). |
| P2-CSNFS-1 | CSNFS 2022:5 | 3 kap. 1 § | 9 §§ förordningen (2022:857) | se anm. |  | 3 kap. 1 §, i lydelse enligt CSNFS 2025:1, hänvisar till 4 a–9 §§ förordningen (2022:857) om omställningsstudiestöd. 9 § upphävdes den 1 januari 2025 genom förordningen (2024:1096) och gäller bara för studier som påbörjats före den 1 juli 2025, medan den nya lydelsen av 3 kap. 1 § gäller studier som påbörjas från och med den dagen. |
| P2-STEMFS-1 | STEMFS 2013:4 | 3 § | säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | 3 § anger att bestämmelser om hantering av sekretessbelagda uppgifter som rör rikets säkerhet finns i säkerhetsskyddslagen (1996:627). Den lagen upphävdes den 1 april 2019 och ersattes av säkerhetsskyddslagen (2018:585). |
| P2-STEMFS-2 | STEMFS 2013:4 | 3 § | säkerhetsskyddsförordningen (1996:633) | 2019-04-01 | SFS 2018:658 | 3 § hänvisar även till säkerhetsskyddsförordningen (1996:633). Den upphävdes den 1 april 2019 och ersattes av säkerhetsskyddsförordningen (2018:658), som i sin tur ersattes den 1 december 2021 av säkerhetsskyddsförordningen (2021:955). |
| P2-STEMFS-3 | STEMFS 2017:2 | 16 § | 5 kap. 1 § lagen (2004:1199) | 2021-01-01 | SFS 2020:1173 | 16 § hänvisar till en rapport som upprättats och verifierats enligt 5 kap. 1 § lagen (2004:1199) om handel med utsläppsrätter. Den lagen upphävdes den 1 januari 2021 och ersattes av lagen (2020:1173) om vissa utsläpp av växthusgaser; den upphävda lagen gäller bara för utsläpp före utgången av 2020. |
| P2-MIGRFS-1 | MIGRFS 2026:13 | 9 § 5 | lagen (1994:137) | 2026-10-01 | SFS 2026:999 | Enligt 9 § punkt 5 ska ansökningskortet innehålla uppgift om att sökanden omfattas av lagen (1994:137) om mottagande av asylsökande m.fl. Den lagen upphävdes den 1 oktober 2026, samma dag som föreskrifterna trädde i kraft, och ersattes av mottagandelagen (2026:999). |
| P2-PMFS-7 | PMFS 2017:10 | 1 kap. 1 § | 3 §§ lagen (1980:578) | 2024-01-01 | SFS 2023:421 | 1 kap. 1 § nämner arbete som ordningsvakt enligt 2, 2 a, 2 b eller 3 §§ lagen (1980:578) om ordningsvakter. Den lagen upphävdes den 1 januari 2024 och ersattes av lagen (2023:421) om ordningsvakter. |
| P2-PMFS-8 | PMFS 2017:10 | 9 kap. 9 § | vapenlagens (1996:67) | 2026-06-01 | SFS 2026:408 | 9 kap. 9 § förutsätter att vapenlagens (1996:67) krav på licens för OC-spray är uppfyllda för att en väktare ska få bära OC-spray. Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-9 | PMFS 2017:10 | bilaga 1 | lagen (1998:150) | 2013-07-01 | SFS 2013:460 | Utbildningsplanen i bilaga 1 tar upp lagen (1998:150) om allmän kameraövervakning. Den lagen upphävdes den 1 juli 2013; i dag gäller kamerabevakningslagen (2018:1200). |
| P2-PMFS-10 | PMFS 2017:10 | bilaga 3 | lagen (1968:430) | 1994-07-01 | SFS 1994:200 | Utbildningsplanen i bilaga 3 tar upp lagen (1968:430) om mervärdeskatt. Den lagen upphävdes den 1 juli 1994; i dag gäller mervärdesskattelagen (2023:200). |
| P2-PMFS-11 | PMFS 2017:10 | bilaga 11 | 9 kap. 2 § vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Utbildningsplanen i bilaga 11 hänvisar bland annat till 9 kap. 2 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-12 | PMFS 2017:10 | bilaga 11 | 17 kap. 1 § vapenförordningen (1996:70) | 2026-06-01 | SFS 2026:409 | Utbildningsplanen i bilaga 11 hänvisar till 1 kap. 3 § och 17 kap. 1 § vapenförordningen (1996:70). Förordningen upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-13 | PMFS 2017:10 | bilaga 12 | vapenförordningen (1996:70) | 2026-06-01 | SFS 2026:409 | Bilaga 12 hänvisar till vapenförordningen (1996:70) i fråga om väktares rätt att bära skjutvapen och bevakningsföretags förvaring av skjutvapen. Förordningen upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-14 | PMFS 2017:9 | 5 kap. 5 § | vapenlagens (1996:67) | 2026-06-01 | SFS 2026:408 | 5 kap. 5 § förutsätter att vapenlagens (1996:67) krav på licens för OC-spray är uppfyllda för att en skyddsvakt ska få bära OC-spray. Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-15 | PMFS 2017:9 | 7 kap., allmänna råd | 7 § kungörelsen (1969:84) | 2026-07-01 | SFS 2026:224 | De allmänna råden i 7 kap. hänvisar till 7 § kungörelsen (1969:84) om polisens användning av skjutvapen i fråga om varningsskott. Kungörelsen upphävdes den 1 juli 2026, samma dag som lagen (2025:1062) om polisens användning av skjutvapen trädde i kraft. |
| P2-PMFS-16 | PMFS 2017:9 | bilaga 1 | Lag om straff för terroristbrott (2003:148) | 2022-07-01 | SFS 2022:666 | Utbildningsplanen i bilaga 1 tar upp lagen (2003:148) om straff för terroristbrott. Den lagen upphävdes den 1 juli 2022 och ersattes av terroristbrottslagen (2022:666). |
| P2-PMFS-17 | PMFS 2017:9 | bilaga 1 | Säkerhetsskyddsförordning (1996:633) | 2019-04-01 | SFS 2018:658 | Utbildningsplanen i bilaga 1 tar upp säkerhetsskyddsförordningen (1996:633). Den upphävdes den 1 april 2019 och ersattes av säkerhetsskyddsförordningen (2018:658), som i sin tur ersattes den 1 december 2021 av säkerhetsskyddsförordningen (2021:955). |
| P2-PMFS-18 | PMFS 2017:9 | bilaga 4 | 9 kap. 2 § vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Utbildningsplanen i bilaga 4 hänvisar bland annat till 9 kap. 2 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-19 | PMFS 2017:9 | bilaga 4 | 17 kap. 1 § vapenförordningen (1996:70) | 2026-06-01 | SFS 2026:409 | Utbildningsplanen i bilaga 4 hänvisar till 1 kap. 3 § och 17 kap. 1 § vapenförordningen (1996:70). Förordningen upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-20 | PMFS 2016:31 | 4 § | 26 § förordningen (2014:1102) | 2023-01-01 | SFS 2022:1718 | 4 § hänvisar till 26 § förordningen (2014:1102) med instruktion för Polismyndigheten. Den förordningen upphävdes den 1 januari 2023 och ersattes av förordningen (2022:1718) med instruktion för Polismyndigheten. |
| P2-PMFS-21 | PMFS 2016:6 | 5 § | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 5 § anger att OC-spray omfattas av bestämmelserna i vapenlagen (1996:67) och vapenförordningen (1996:70). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-22 | PMFS 2016:6 | 5 § | vapenförordningen (1996:70) | 2026-06-01 | SFS 2026:409 | 5 § hänvisar även till vapenförordningen (1996:70). Förordningen upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-23 | RPSFS 2012:30 | 9 § | personuppgiftslagen (1998:204) | 2018-05-25 | SFS 2018:218 | 9 § anger att Rikspolisstyrelsen är personuppgiftsansvarig enligt personuppgiftslagen (1998:204) för behandlingen av personuppgifter i ATK. Lagen upphävdes den 25 maj 2018, när EU:s dataskyddsförordning började tillämpas och lagen (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning trädde i kraft. |
| P2-PMFS-24 | RPSFS 2012:22 | 2 § | Polisdatalagen (1998:622) | 2012-03-01 | SFS 2010:361 | 2 § anger att polisdatalagen (1998:622) innehåller särskilda regler om behandling av personuppgifter. Den lagen upphävdes den 1 mars 2012 och ersattes av polisdatalagen (2010:361), som i sin tur ersattes den 1 januari 2019 av lagen (2018:1693) om polisens behandling av personuppgifter inom brottsdatalagens område. |
| P2-PMFS-25 | RPSFS 2012:22 | 2 § | polisdataförordningen (1999:81) | 2012-03-01 | SFS 2010:1155 | 2 § hänvisar även till polisdataförordningen (1999:81). Den upphävdes den 1 mars 2012 och ersattes av polisdataförordningen (2010:1155), som i sin tur ersattes den 1 januari 2019 av förordningen (2018:1942) om polisens behandling av personuppgifter inom brottsdatalagens område. |
| P2-PMFS-26 | RPSFS 2012:22 | 8 § | 23 § personuppgiftslagen (1998:204) | 2018-05-25 | SFS 2018:218 | 8 § anger att polisen ska lämna information till den registrerade i enlighet med 23 § personuppgiftslagen (1998:204). Lagen upphävdes den 25 maj 2018, när EU:s dataskyddsförordning började tillämpas och lagen (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning trädde i kraft. |
| P2-PMFS-27 | RPSFS 2012:19 | 6 § | Personuppgiftslagen (1998:204) | 2018-05-25 | SFS 2018:218 | 6 § anger att personuppgiftslagen (1998:204) innehåller generella bestämmelser om automatiserad behandling av personuppgifter. Lagen upphävdes den 25 maj 2018, när EU:s dataskyddsförordning började tillämpas och lagen (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning trädde i kraft. |
| P2-PMFS-28 | RPSFS 2012:19 | 6 § | Polisdatalagen (2010:361) | 2019-01-01 | SFS 2018:1693 | 6 § hänvisar även till polisdatalagen (2010:361). Den lagen upphävdes den 1 januari 2019 och ersattes av lagen (2018:1693) om polisens behandling av personuppgifter inom brottsdatalagens område. |
| P2-PMFS-29 | RPSFS 2012:19 | 6 § | polisdataförordningen (2010:1155) | 2019-01-01 | SFS 2018:1942 | 6 § hänvisar även till polisdataförordningen (2010:1155). Den upphävdes den 1 januari 2019 och ersattes av förordningen (2018:1942) om polisens behandling av personuppgifter inom brottsdatalagens område. |
| P2-PMFS-30 | RPSFS 2012:19 | 24 § | 23 § personuppgiftslagen (1998:204) | 2018-05-25 | SFS 2018:218 | 24 § anger att provtagaren ska lämna information i enlighet med 23 § personuppgiftslagen (1998:204). Lagen upphävdes den 25 maj 2018, när EU:s dataskyddsförordning började tillämpas och lagen (2018:218) med kompletterande bestämmelser till EU:s dataskyddsförordning trädde i kraft. |
| P2-PMFS-31 | RPSFS 2011:20 | 5 § | 3 kap. 8 § första stycket polisförordningen (1998:1558) | 2015-01-01 | SFS 2014:1104 | 5 § anger att den som anställs som polisintendent eller polissekreterare ska genomgå utbildning för att kunna fatta beslut enligt 3 kap. 8 § första stycket polisförordningen (1998:1558). Den förordningen upphävdes den 1 januari 2015 och ersattes av polisförordningen (2014:1104). |
| P2-PMFS-32 | RPSFS 2009:21 | 1 § | säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | 1 § anger att bestämmelser om sjöfartsskydd bland annat finns i säkerhetsskyddslagen (1996:627). Den lagen upphävdes den 1 april 2019 och ersattes av säkerhetsskyddslagen (2018:585). |
| P2-PMFS-33 | RPSFS 2009:21 | 1 § | säkerhetsskyddsförordningen (1996:633) | 2019-04-01 | SFS 2018:658 | 1 § hänvisar även till säkerhetsskyddsförordningen (1996:633). Den upphävdes den 1 april 2019 och ersattes av säkerhetsskyddsförordningen (2018:658), som i sin tur ersattes den 1 december 2021 av säkerhetsskyddsförordningen (2021:955). |
| P2-PMFS-34 | RPSFS 2009:21 | 9 § | 14 §§ säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | Enligt 9 § 7 ska sökandens lojalitet prövas enligt 11 och 14 §§ säkerhetsskyddslagen (1996:627). Den lagen upphävdes den 1 april 2019 och ersattes av säkerhetsskyddslagen (2018:585). |
| P2-PMFS-35 | RPSFS 2009:21 | 9 § | 26 §§ säkerhetsskyddsförordningen (1996:633) | 2019-04-01 | SFS 2018:658 | 9 § 7 hänvisar även till 14 och 26 §§ säkerhetsskyddsförordningen (1996:633). Den upphävdes den 1 april 2019 och ersattes av säkerhetsskyddsförordningen (2018:658), som i sin tur ersattes den 1 december 2021 av säkerhetsskyddsförordningen (2021:955). |
| P2-PMFS-36 | RPSFS 2009:21 | 20 § | 19 § säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | 20 § hänvisar till registerkontroll enligt 14 § och samtycke enligt 19 § säkerhetsskyddslagen (1996:627). Den lagen upphävdes den 1 april 2019 och ersattes av säkerhetsskyddslagen (2018:585). |
| P2-PMFS-37 | RPSFS 2009:21 | 22 § | lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | Enligt 22 § gäller ett förordnande som sjöfartsskyddskontrollant inom Sveriges sjöterritorium enligt lagen (1966:374) om Sveriges sjöterritorium. Den lagen upphävdes den 1 mars 2018 och ersattes av lagen (2017:1272) om Sveriges sjöterritorium och maritima zoner. |
| P2-PMFS-38 | RPSFS 2009:21 | bilaga 1 | lagen (2003:148) | 2022-07-01 | SFS 2022:666 | Utbildningsplanen i bilaga 1 tar upp lagen (2003:148) om straff för terroristbrott. Den lagen upphävdes den 1 juli 2022 och ersattes av terroristbrottslagen (2022:666). |
| P2-PMFS-39 | RPSFS 2009:21 | bilaga 1 | 15 § lagen (1976:371) | 2011-04-01 | SFS 2010:611 | Utbildningsplanen i bilaga 1 tar upp 15 § lagen (1976:371) om behandlingen av häktade och anhållna m.fl. Den lagen upphävdes den 1 april 2011 och ersattes av häkteslagen (2010:611). |
| P2-PMFS-54 | RPSFS 2005:9 | 1 kap. 1 § | 3 §§ vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 1 kap. 1 § anger att det framgår av 1 kap. 1–3 §§ vapenlagen (1996:67) vad som avses med skjutvapen. Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-55 | RPSFS 2005:9 | 1 kap. 1 § | lagen (1988:868) | 2010-09-01 | SFS 2010:1011 | 1 kap. 1 § hänvisar till lagen (1988:868) om brandfarliga och explosiva varor i fråga om förvaring av ammunition som utgör explosiva varor. Den lagen upphävdes den 1 september 2010 och ersattes av lagen (2010:1011) om brandfarliga och explosiva varor. |
| P2-PMFS-56 | RPSFS 2005:9 | 1 kap. 1 § | förordningen (1988:1145) | 2010-09-01 | SFS 2010:1075 | 1 kap. 1 § hänvisar även till förordningen (1988:1145) om brandfarliga och explosiva varor. Den förordningen upphävdes den 1 september 2010 och ersattes av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-PMFS-57 | RPSFS 2005:9 | 1 kap. 1 § | luftfartsförordningen (1986:171) | 2010-09-01 | SFS 2010:770 | 1 kap. 1 § anger att bestämmelser om skjutvapen i luftfartyg finns i luftfartsförordningen (1986:171). Den förordningen upphävdes den 1 september 2010 och ersattes av luftfartsförordningen (2010:770). |
| P2-PMFS-58 | RPSFS 2005:9 | 2 kap. 4 § | lagen (1992:1119) | 2011-08-01 | SFS 2011:791 | 2 kap. 4 § definierar ackrediterat certifieringsorgan med hänvisning till lagen (1992:1119) om teknisk kontroll. Den lagen upphävdes den 1 augusti 2011 och ersattes av lagen (2011:791) om ackreditering och teknisk kontroll. |
| P2-PMFS-59 | RPSFS 2005:9 | 3 kap. 2 § | 1 kap. 3 § vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 3 kap. 2 § hänvisar till vapen och anordningar som avses i 1 kap. 3 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-60 | RPSFS 2005:9 | 4 kap. 9 § | 5 kap. 2 § andra stycket vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 4 kap. 9 § hänvisar till förvaring enligt 5 kap. 2 § andra stycket vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-69 | RPSFS 2002:1 | 4 kap., allmänna råd | 4 § förordningen (1987:26) | se anm. |  | De allmänna råden i 4 kap. gäller parkeringsvakter som ska förordnas att ge anvisningar enligt 4 § förordningen (1987:26) om parkeringsvakter i kommuner. Den paragrafen upphävdes den 1 juli 2005 genom förordningen (2005:19). |
| P2-PMFS-70 | RPSFS 2002:1 | bilaga 1 | Vägmärkesförordning (1978:1001) | 2007-06-01 | SFS 2007:90 | Utbildningsplanen i bilaga 1 tar upp vägmärkesförordningen (1978:1001). Den upphävdes den 1 juni 2007 och ersattes av vägmärkesförordningen (2007:90). |
| P2-PMFS-71 | RPSFS 2002:1 | bilaga 1 | Lag (2001:558) | 2019-07-01 | SFS 2019:371 | Utbildningsplanen i bilaga 1 tar upp lagen (2001:558) om vägtrafikregister. Den lagen upphävdes den 1 juli 2019 och ersattes av vägtrafikdatalagen (2019:369) och lagen (2019:370) om fordons registrering och användning. |
| P2-PMFS-75 | RPSFS 2000:57 | 6 kap. 2 § | 7 kap. 10 § körkortsförordningen (1998:980) | se anm. |  | 6 kap. 2 § gäller anmälan till Vägverket enligt 7 kap. 10 § körkortsförordningen (1998:980). Den paragrafen upphävdes den 1 januari 2010 genom förordningen (2009:1369). |
| P2-KFS-1 | KFS 2020:1 | 4 § | förordning (2007:1244) | 2024-05-06 | SFS 2024:183 | 4 § hänvisar till förordningen (2007:1244) om konsekvensutredning vid regelgivning. Den upphävdes den 6 maj 2024 och ersattes av förordningen (2024:183) om konsekvensutredningar. Övergångsbestämmelserna gäller endast tidigare tillsatta kommittéer och särskilda utredare. |
| P2-SISFS-1 | SiSUVFS 2024:1 | 1 § | socialtjänstförordningen (2001:937) | 2025-07-01 | SFS 2025:468 | 1 § anger socialtjänstförordningen (2001:937) som en av de författningar som föreskrifterna kompletterar. Den förordningen ersattes den 1 juli 2025 av socialtjänstförordningen (2025:468); 1 § ändrades inte genom SiSUVFS 2024:2 eller 2025:1. |
| P2-TPPVFS-1 | TRMFS 2017:1 | 4 kap. 13 § | säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | 4 kap. 13 § hänvisar till säkerhetsskyddslagen (1996:627). Lagen upphävdes den 1 april 2019 och ersattes av säkerhetsskyddslagen (2018:585). |
| P2-NFS-1 | NFS 2004:10 | 2 § | förordningen (2008:722) | 2013-07-01 | SFS 2013:319 | Bestämmelsen undantar utvinningsavfall som omfattas av förordningen (2008:722). Förordningen upphävdes den 1 juli 2013 och ersattes av (2013:319). |
| P2-NFS-2 | NFS 2004:10 | 3 § | avfallsförordningen (2001:1063) | 2011-08-09 | SFS 2011:927 | Definitionerna hänvisar till avfallsförordningen (2001:1063), som upphävdes den 9 augusti 2011 och ersattes av (2011:927). Nu gäller (2020:614). |
| P2-NFS-3 | NFS 2004:10 | 45 § | förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Bestämmelsen hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, upphävd den 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). |
| P2-NFS-4 | NFS 2016:8 | bilaga 3 punkt 4 | avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | Uppgiftsskyldigheten hänvisar till bilaga 4 till avfallsförordningen (2011:927), upphävd den 1 augusti 2020 och ersatt av avfallsförordningen (2020:614). |
| P2-NFS-5 | NFS 2018:11 | 1 § | avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | Definitionerna hänvisar till avfallsförordningen (2011:927), upphävd den 1 augusti 2020 och ersatt av (2020:614). Myndighetens sida upplyser om att den nya förordningen ska tillämpas. |
| P2-NFS-6 | NFS 2018:11 | 2 § | förordningen (2014:1075) | 2023-01-01 | SFS 2022:1276 | Definitionen av elavfall hänvisar till förordningen (2014:1075), upphävd den 1 januari 2023 och ersatt av (2022:1276). |
| P2-NFS-7 | NFS 2018:11 | 7 § | 28 § avfallsförordningen (2011:927) | 2020-08-01 | SFS 2020:614 | Bestämmelsen hänvisar till 28 § avfallsförordningen (2011:927), som upphävdes den 1 augusti 2020 och ersattes av (2020:614). |
| P2-NFS-8 | NFS 2018:11 | 12 § punkt 1 | 21 § förordningen (2014:1075) | 2023-01-01 | SFS 2022:1276 | Bestämmelsen hänvisar till 21 § förordningen (2014:1075), upphävd den 1 januari 2023 och ersatt av (2022:1276). |
| P2-SvKFS-1 | SvKFS 2021:1 | 7 § | 15 b § första stycket förordningen (1994:1806) | 2023-06-01 | SFS 2023:241 | Bestämmelsen hänvisar till 15 b § i förordningen (1994:1806) om systemansvaret för el, som upphävdes den 1 juni 2023 och ersattes av förordningen (2023:241). |
| P2-FFS-3 | FFS 2002:7 | 3 § | 12 § förordningen (2002:375) | se anm. |  | Bestämmelsen hänvisar till 12 § förordningen (2002:375), som upphävdes genom förordning (2014:1222). |
| P2-FFS-6 | FFS 2012:4 | 20 § | 30 § djurskyddsförordningen (1988:539) | 2019-04-01 | SFS 2019:66 | Bestämmelsen hänvisar till 30 § djurskyddsförordningen (1988:539), upphävd den 1 april 2019 och ersatt av (2019:66). |
| P2-FFS-7 | FFS 2013:3 | 2 § | 15 § förordningen (2007:1266) | 2025-01-01 | SFS 2024:1333 | Bestämmelsen hänvisar till 15 § förordningen (2007:1266) med instruktion för Försvarsmakten, upphävd den 1 januari 2025 och ersatt av (2024:1333). |
| P2-FFS-8 | FFS 2015:5 | 3 § | säkerhetsskyddslagen (1996:627) | 2019-04-01 | SFS 2018:585 | Bestämmelsen hänvisar till säkerhetsskyddslagen (1996:627), upphävd den 1 april 2019 och ersatt av (2018:585). |
| P2-FFS-9 | FFS 2017:7 | 5 kap. 3 § | 15 kap. 5 a § lagen (1994:1809) | se anm. |  | Hänvisningen till 15 kap. 5 a § lagen (1994:1809) finns i trycket. Lagen har endast elva kapitel; sannolikt avses 3 kap. 15 a §. |
| P2-FFS-14 | FFS 2019:7 | 1 kap. 3 § | 25 §§ förordningen (2007:1266) | 2025-01-01 | SFS 2024:1333 | Bestämmelsen hänvisar till 24–25 §§ förordningen (2007:1266), upphävd den 1 januari 2025 och ersatt av (2024:1333). |
| P2-FFS-15 | FFS 2021:1 | 1 kap. 12 § | 2 kap. 1 § säkerhetsskyddsförordningen (2018:658) | 2021-12-01 | SFS 2021:955 | Bestämmelsen hänvisar till 2 kap. 1 § säkerhetsskyddsförordningen (2018:658), upphävd den 1 december 2021 och ersatt av (2021:955). |
| P2-FFS-16 | FFS 2021:1 | 1 kap. 16 § | 7 kap. 1 § säkerhetsskyddsförordningen (2018:658) | 2021-12-01 | SFS 2021:955 | Bestämmelsen hänvisar till 7 kap. 1 § säkerhetsskyddsförordningen (2018:658), upphävd den 1 december 2021 och ersatt av (2021:955). |
| P2-TSFS-3 | TSFS 2019:74 | 1 kap. 3 § | lagen (1966:742) | 2025-01-01 | SFS 2024:1082 | Definitionerna hänvisar till lagen (1966:742) om hotell- och pensionatrörelse. Den upphävdes 1 januari 2025 och ersattes av lagen (2024:1082). |
| P2-TSFS-4 | TSFS 2018:2 | Allmänna råd till 7 § | förordningen (2007:1244) | 2024-05-06 | SFS 2024:183 | Rådet om konsekvensutredning hänvisar till förordningen (2007:1244), som upphävdes 6 maj 2024 och ersattes av förordningen (2024:183). |
| P2-TSFS-5 | TSFS 2017:94 | 2 § | förordningen (2007:825) | 2017-11-01 | SFS 2017:868 | Definitionerna hänvisar till länsstyrelseinstruktionen (2007:825), som upphävdes 1 november 2017 och ersattes av förordningen (2017:868). |
| P2-TSFS-6 | TSFS 2016:22 | 1 kap. 1 § | förordningen (1993:1067) | 2016-06-01 | SFS 2016:363 | Tillämpningsbestämmelsen hänvisar till den tidigare förordningen om elektromagnetisk kompatibilitet (1993:1067), upphävd 1 juni 2016 och ersatt med (2016:363). |
| P2-TSFS-7 | TSFS 2016:22 | 1 kap. 5 § | sjukvårdslagen (1982:763) | 2017-04-01 | SFS 2017:30 | Definitionen av fordon för sjuka eller skadade hänvisar till 6 § hälso- och sjukvårdslagen (1982:763), upphävd 1 april 2017 och ersatt av lagen (2017:30). |
| P2-TSFS-8 | TSFS 2013:63 | 7 kap. 5 § | 2 § förordningen (1993:1067) | 2016-06-01 | SFS 2016:363 | Definitionerna för elektromagnetisk kompatibilitet hänvisar till 2 § förordningen (1993:1067), upphävd 1 juni 2016 och ersatt med (2016:363). |
| P2-TSFS-9 | TSFS 2012:89 | 6 § | förordning (2003:396) | 2022-06-03 | SFS 2022:511 | Bestämmelsen om tillstånd för radiosändare hänvisar till förordningen (2003:396) om elektronisk kommunikation, upphävd 3 juni 2022 och ersatt av (2022:511). |
| P2-TSFS-10 | TSFS 2012:67 | 1 kap. 2 §; 4 kap. 7 § | förordningen (2007:237) | 2012-01-01 | SFS 2011:1533 | Definitionen av inre fart och ett villkor för elektroniska sjökort hänvisar till förordningen (2007:237) om behörigheter för sjöpersonal. Den upphävdes 1 januari 2012 och ersattes med (2011:1533). |
| P2-TSFS-11 | TSFS 2012:28 | Allmänna råd till 7 § | förordningen (2007:1244) | 2024-05-06 | SFS 2024:183 | Rådet om konsekvensutredning hänvisar till förordningen (2007:1244), som upphävdes 6 maj 2024 och ersattes av förordningen (2024:183). |
| P2-TSFS-12 | TSFS 2012:2 | 2 § | järnvägslagen (2004:519) | 2022-06-01 | SFS 2022:381 | Definitionerna hänvisar till järnvägslagen (2004:519). Den upphävdes 1 juni 2022 genom SFS 2022:381 och ersattes av järnvägsmarknadslagen (2022:365), järnvägstekniklagen (2022:366), järnvägssäkerhetslagen (2022:367) och lagen (2022:368) om nationella järnvägssystem. |
| P2-TSFS-13 | TSFS 2011:91 | Bilaga 2 punkt 4 | förordningen (2000:338) | 2016-07-01 | SFS 2016:402 | Förbudet mot vissa arbetsuppgifter hänvisar till klass 1 eller 2 enligt förordningen (2000:338) om biocidprodukter, upphävd 1 juli 2016 genom förordningen (2016:402). Klassindelningen av biocidprodukter finns nu i 3 kap. 7 § förordningen (2014:425) om bekämpningsmedel. |
| P2-TSFS-15 | TSFS 2011:2 | 4 kap. 12 § | 5 §§ förordningen (1993:1067) | 2016-06-01 | SFS 2016:363 | Krav för elektriska apparater på svenska fartyg hänvisar till 4 och 5 §§ förordningen (1993:1067), upphävd 1 juni 2016 och ersatt av (2016:363). |
| P2-TSFS-16 | TSFS 2010:125 | 12 kap. 10 § | lagen (1994:451) | 2026-01-01 | SFS 2025:1053 | Bestämmelsen om verifierad nykterhet efter övervakning hänvisar till lagen (1994:451), upphävd 1 januari 2026 och ersatt av lagen (2025:1053) om verkställighet av fängelsestraff med elektronisk övervakning. Enligt övergångsbestämmelserna gäller den upphävda lagen fortfarande för straff som beslutats före den 1 januari 2026. |
| P2-TSFS-17 | TSFS 2009:98 | Bilaga 1 regel 10 punkt 4.1.3 | förordningen (2002:187) | 2008-01-01 | SFS 2007:846 | Bestämmelsen hänvisar till den tidigare förordningen (2002:187) om ämnen som bryter ned ozonskiktet, upphävd 1 januari 2008. Nuvarande svensk förordning är (2016:1129) om ozonnedbrytande ämnen. |
| P2-TSFS-18 | TSFS 2009:97 | Bilaga 1 regel 5 punkt 3 | förordningen (2002:187) | 2008-01-01 | SFS 2007:846 | Bestämmelsen hänvisar till den tidigare förordningen (2002:187) om ämnen som bryter ned ozonskiktet, upphävd 1 januari 2008. Nuvarande svensk förordning är (2016:1129) om ozonnedbrytande ämnen. |
| P2-SJOFS-30 | SJÖFS 2007:14 | 3 § | lagen (1992:1119) | 2011-08-01 | SFS 2011:791 | Definitionen hänvisar till lagen (1992:1119) om teknisk kontroll. Senare ändringar av 3 § redovisar oförändrade delar med streck; denna definition har inte ändrats. |
| P2-MYHFS-1 | MYHFS 2022:3 | 2 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | Definitionen av socialpedagog hänvisar till 6 kap. socialtjänstlagen (2001:453), vilken upphävdes den 1 juli 2025 och ersattes av socialtjänstlagen (2025:400). |
| P2-TFS-1 | TFS 2005:20 | 4 § | 30 § lagen (2000:1225) | se anm. |  | Hänvisningen till 30 § lagen (2000:1225) om straff för smuggling avser en paragraf upphävd genom SFS 2024:739. |
| P2-TFS-15 | TFS 2018:2 | 2 § | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Hänvisningen avser vapenlagen (1996:67), upphävd den 1 juni 2026. |
| P2-TFS-16 | TFS 2018:2 | 2 § | 1 kap. 1 § första stycket vapenförordningen (1996:70) | 2026-06-01 | SFS 2026:409 | Hänvisningen avser vapenförordningen (1996:70), upphävd den 1 juni 2026. |
| P2-DVFS-2 | DVFS 2022:2 | 4 § | socialtjänstlagen (2001:453) | 2025-07-01 | SFS 2025:400 | Vid beräkning av årsinkomst hänvisas till socialtjänstlagen (2001:453), som upphävdes den 1 juli 2025. |
| P2-AAFS-1 | ÅFS 2013:3 | 1 § | 14 § lagen (1996:95) | 2025-06-10 | SFS 2025:327 | Hänvisningen till 14 § lagen (1996:95) om vissa internationella sanktioner avser en lag upphävd den 10 juni 2025. |
| P2-AAFS-2 | ÅFS 2013:3 | 1 § | 3 § lagen (2008:322) | 2024-11-07 | SFS 2024:745 | Hänvisningen till 3 § lagen (2008:322) avser en lag upphävd den 7 november 2024. |
| P2-AAFS-4 | ÅFS 2013:3 | bilagan, punkt 27 | 2 § lagen (2003:148) | 2022-07-01 | SFS 2022:666 | I bilagan hänvisas till 2 § lagen (2003:148) om straff för terroristbrott, upphävd den 1 juli 2022. |
| P2-AAFS-5 | ÅFS 2014:16 | allmänna råd till 20 a § | 3 § förordningen (2014:1103) | 2023-01-01 | SFS 2022:1719 | Hänvisningen till 3 § förordningen (2014:1103) avser en förordning upphävd den 1 januari 2023. |
| P2-AAFS-6 | ÅFS 2019:3 | 1 § | 3 § lagen (2008:322) | 2024-11-07 | SFS 2024:745 | Hänvisningen till 3 § lagen (2008:322) avser en lag upphävd den 7 november 2024. |
| P2-AAFS-8 | ÅFS 2023:7 | 11 kap. 1 § | lagen (1963:193) | 2026-07-01 | SFS 2026:786 | Hänvisningen till lagen (1963:193) i lydelsen enligt ÅFS 2025:4 avser en lag upphävd den 1 juli 2026. |
| P2-AAFS-9 | ÅFS 2023:7 | 11 kap. 2 § | 5 a § förordningen (1963:194) | 2026-07-01 | SFS 2026:797 | Hänvisningen till 5 a § förordningen (1963:194) i lydelsen enligt ÅFS 2025:4 avser en förordning upphävd den 1 juli 2026. |
| P2-LST01-1 | 01FS 2024:33 | 11 § | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 11 § i ordningsföreskrifterna för Bromma Stockholm Airport hänvisar till vapenlagen (1996:67), som upphävdes den 1 juni 2026 genom den nya vapenlagen (2026:408). Inget ändrings- eller upphävandebeslut om föreskriften återfanns i länsstyrelsens årslistor för 2025 eller 2026. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST14-3 | 14FS 2019:30 | 2 § | 3 § lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | 2 § avgränsar tillåtet vattenområde genom hänvisning till 3 § lagen (1966:374) om Sveriges sjöterritorium. Lagen upphävdes den 1 mars 2018 och ersattes av lagen (2017:1272) om Sveriges sjöterritorium och maritima zoner. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST14-4 | 14FS 2024:24 | 9 § | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | 9 § i ordningsföreskrifterna för Göteborg Landvetter Airport hänvisar till vapenlagen (1996:67), som upphävdes den 1 juni 2026 genom vapenlagen (2026:408). Inget senare ändrings- eller upphävandebeslut anges i länsstyrelsens register. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST04-1 | 04FS 1980:35 | 3 § a | förordningen (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § a hänvisar till förordningen (1961:568) om brandfarliga varor, upphävd 1 juli 1989. Den ersattes av 1988:1145, i sin tur ersatt 2010 av 2010:1075; hänvisningsregeln 1988:1145 omfattar enbart andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST04-2 | 04FS 1988:11 | 3 § a | förordningen om brandfarliga varor (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § a hänvisar till förordningen (1961:568) om brandfarliga varor, upphävd 1 juli 1989. Den ersattes av 1988:1145, i sin tur ersatt 2010 av 2010:1075; hänvisningsregeln 1988:1145 omfattar enbart andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-1 | 08FS 2003:73 | Tillsyn | förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-2 | 08FS 2002:65 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-3 | 08FS 2002:26 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-4 | 08FS 2001:3 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-5 | 08FS 2001:2 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-6 | 08FS 2000:73 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST08-7 | 08FS 1999:87 | Tillsyn | Förordningen (1998:900) | 2011-03-01 | SFS 2011:13 | Avsnittet Tillsyn hänvisar till förordningen (1998:900) om tillsyn enligt miljöbalken, bilaga A18, upphävd 1 mars 2011 och ersatt av miljötillsynsförordningen (2011:13). Tillsynen över länsstyrelsens vattenskyddsområden regleras numera i 2 kap. 8 §. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST22-1 | 22FS 1980:27 | 3 § | förordningen (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-2 | 22FS 1980:29 | 3 § | förordningen (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-3 | 22FS 1980:30 | 3 § | förordningen (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-4 | 22FS 1981:4 | 3 § | förordningen (1961:568) | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-7 | 22FS 1982:13 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-8 | 22FS 1986:3 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-9 | 22FS 1986:3 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-10 | 22FS 1986:12 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-11 | 22FS 1986:12 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-12 | 22FS 1988:5 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-13 | 22FS 1988:5 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-14 | 22FS 1988:12 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-15 | 22FS 1988:12 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-16 | 22FS 1988:13 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-17 | 22FS 1988:13 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-18 | 22FS 1988:14 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-19 | 22FS 1988:14 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-20 | 22FS 1988:16 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-21 | 22FS 1988:16 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-22 | 22FS 1988:24 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-23 | 22FS 1988:25 | 6 § | SFS 1981:574 | 1989-07-01 | SFS 1989:364 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1981:574), upphävd 1989-07-01 genom 1989:364. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-24 | 22FS 1990:10 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-25 | 22FS 1990:10 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-26 | 22FS 1990:5 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-27 | 22FS 1990:5 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-28 | 22FS 1990:6 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-29 | 22FS 1990:6 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-30 | 22FS 1990:4 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-31 | 22FS 1990:4 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-32 | 22FS 1990:3 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-33 | 22FS 1990:3 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-34 | 22FS 1990:7 | 3 § | SFS 1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-35 | 22FS 1990:7 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-36 | 22FS 1990:37 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-37 | 22FS 1990:39 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-38 | 22FS 1990:47 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-39 | 22FS 1990:50 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-40 | 22FS 1990:51 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-42 | 22FS 1991:3 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-43 | 22FS 1991:4 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-45 | 22FS 1991:6 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-46 | 22FS 1991:7 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-49 | 22FS 1994:21 | 2 § | 2 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till 2 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 genom 2006:263. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-51 | 22FS 1994:22 | 2 § | 2 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till 2 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 genom 2006:263. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-53 | 22FS 1994:24 | 2 § | 2 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till 2 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 genom 2006:263. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-55 | 22FS 1996:81 | 2 § | 2 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till 2 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 genom 2006:263. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST22-56 | 22FS 2005:79 | 2 § | 3 § lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | 2 § hänvisar till 3 § lagen (1966:374) om Sveriges sjöterritorium. Lagen upphävdes 2018-03-01 och ersattes av 2017:1272. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST24-1 | 24FS 2006:64 | 2 § | 3 § lagen (1966:374) | 2018-03-01 | SFS 2017:1272 | 2 § hänvisar till 3 § lagen (1966:374) om Sveriges sjöterritorium. Lagen upphävdes 2018-03-01 och ersattes av 2017:1272. Enligt länsstyrelsens regelförteckning per den 31 december 2025; publiceringar till och med oktober 2026 har granskats. |
| P2-RFS-1 | RFS 2016:4 | 8 kap. 2 § | mervärdesskattelagen (1994:200) | 2023-07-01 | SFS 2023:200 | Bestämmelsen om kompensation för ingående mervärdesskatt hänvisar till mervärdesskattelagen (1994:200), som upphävdes den 1 juli 2023 genom mervärdesskattelagen (2023:200). |
| P2-RFS-2 | RFS 2016:4 | 10 kap. 1 § | 1 § Förordningen (2006:1097) | 2017-03-31 | SFS 2017:170 | Bestämmelsen anger att förordningen (2006:1097) om statliga myndigheters betalningar och medelsförvaltning ska gälla i tillämpliga delar. Den förordningen upphävdes den 31 mars 2017 genom förordningen (2017:170). Paragrafnumret i scannerträffen avser föreskriftens egen paragraf; hänvisningen gäller hela den upphävda förordningen. |
| P2-RFS-3 | RFS 2016:6 | 2 kap. 21 § | lagen (2006:128) | 2019-04-01 | SFS 2019:109 | Bestämmelsen hänvisar till lagen (2006:128) om säkerhetsskydd i riksdagen och dess myndigheter, som upphävdes den 1 april 2019 genom lagen (2019:109) med samma titel. |
| P2-RFS-4 | RFS 2019:1 | 4 kap. 9 § | förordningen (2007:1266) | 2025-01-01 | SFS 2024:1333 | I lydelsen enligt RFS 2022:2 hänvisar bestämmelsen till förordningen (2007:1266) med instruktion för Försvarsmakten, som upphävdes den 1 januari 2025 och ersattes av förordningen (2024:1333). |
| P2-KVFS-2 | KVFS 2020:2 | 18 § | 40 a § lagen (1972:260) | 2025-07-01 | SFS 2025:520 | 18 § i lydelse enligt KVFS 2026:7 hänvisar alltjämt till 40 a § lagen (1972:260). Lagen upphävdes den 1 juli 2025; äldre bestämmelser kan fortfarande gälla enligt övergångsregler. |
| P2-FFS-12 | FFS 2019:3 | 3 kap. 2 § | 1 § förordningen (2010:1472) | 2026-07-01 | SFS 2026:611 | Hänvisningen avser 1 § förordningen (2010:1472), upphävd den 1 juli 2026 och ersatt av förordningen (2026:611). |
| P2-FFS-13 | FFS 2019:3 | 3 kap. 11 § | säkerhetsskyddsförordningen (2018:658) | 2021-12-01 | SFS 2021:955 | Hänvisningen avser säkerhetsskyddsförordningen (2018:658), upphävd den 1 december 2021 och ersatt av (2021:955). |
| P2-RAFS-1 | RA-FS 2009:1 | 1 kap. 12 § | lagen (1994:1383) | 2016-01-01 | SFS 2015:602 | Den konsoliderade lydelsen t.o.m. RA-FS 2026:3 hänvisar alltjämt till lagen (1994:1383), upphävd den 1 januari 2016 och ersatt av lagen (2015:602). |
| P2-AAFS-S1 | ÅFS 2005:9 | Bilagan, Specialstraffrätt | lotterilagen (1994:1000) | 2019-01-01 | SFS 2018:1138 | Bilagan anger lotterilagen (1994:1000) bland brott där saken som regel anses vara av enkel beskaffenhet. Lagen upphävdes 2019-01-01 och ersattes av spellagen (2018:1138). |
| P2-AAFS-S2 | ÅFS 2005:9 | Bilagan, Specialstraffrätt | vapenlagen (1996:67) | 2026-06-01 | SFS 2026:408 | Bilagan anger vapenlagen (1996:67) bland brott där saken som regel anses vara av enkel beskaffenhet. Lagen upphävdes 2026-06-01 och ersattes av vapenlagen (2026:408). |
| P2-AAFS-S3 | ÅFS 2013:3 | Bilagan, punkt 28 | lagen (1996:95) | 2025-06-10 | SFS 2025:327 | Punkt 28 anger brott mot lagen (1996:95) om vissa internationella sanktioner. Lagen upphävdes 2025-06-10 genom lagen (2025:327); 1 § i föreskriften har redan uppmärksammats i P2-AAFS-1. |
| P2-LST22-S1 | 22FS 1981:18 | 3 § | SFS1961:568 | 1989-07-01 | SFS 1988:1145 | 3 § hänvisar till den upphävda förordningen om brandfarliga varor (1961:568) genom krav på att följa dess tillämpningsföreskrifter. Övergångsregeln i 1988:1145 omfattar bara andra förordningar. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-STAFS-S1 | STAFS 2022:9 | 2 kap. 2 § | förordningen (2010:853) | 2026-01-01 | SFS 2025:1258 | 2 kap. 2 § i lydelse enligt STAFS 2024:9 hänvisar till förordningen (2010:853) om ursprungsgarantier för el, upphävd 2026-01-01 genom förordningen (2025:1258). Äldre beslut kan dock ännu gälla enligt övergångsbestämmelserna. |
| P2-TSFS-S6 | TSFS 2011:2 | 1 kap. 2 § (definition test-ASP) | lagen (1992:1119) | 2011-08-01 | SFS 2011:791 | Definitionen av test-ASP hänvisar till ackreditering enligt lagen (1992:1119) om teknisk kontroll, upphävd 2011-08-01 genom lagen (2011:791). Definitionen har inte ändrats av senare ändringar i 1 kap. 2 §. |
| P2-BOLFS-1 | BOLFS 2007:1 | 4 § | 10 § tredje stycket förvaltningslagen (1986:223) | 2018-07-01 | SFS 2017:900 | I 4 § hänvisas till 10 § tredje stycket förvaltningslagen (1986:223), som upphävdes den 1 juli 2018. Motsvarande regler om bekräftelse av handlingar finns i 21 § förvaltningslagen (2017:900). Punkt 3 i övergångsbestämmelserna till 2017:900 omfattar bara hänvisningar i annan lag eller förordning. |
| P2-BOLFS-2 | BOLFS 2009:2 | 8 § | 10 § tredje stycket förvaltningslagen (1986:223) | 2018-07-01 | SFS 2017:900 | I 8 § hänvisas till 10 § tredje stycket förvaltningslagen (1986:223), som upphävdes den 1 juli 2018. Motsvarande regler om bekräftelse av handlingar finns i 21 § förvaltningslagen (2017:900). Punkt 3 i övergångsbestämmelserna till 2017:900 omfattar bara hänvisningar i annan lag eller förordning. |
| P2-BOLFS-5 | BOLFS 2022:1 | 1 § | lagen (1995:1570) | 2021-01-01 | SFS 2020:665 | 1 § räknar upp lagen (1995:1570) om medlemsbanker bland de författningar som föreskrifterna om elektronisk ingivning gäller enligt. Lagen upphävdes den 1 januari 2021 genom SFS 2020:665. |
| P2-BOLFS-6 | BOLFS 2022:1 | 1 § | lagen (2009:62) | 2017-08-01 | SFS 2017:630 | 1 § räknar även upp lagen (2009:62) om åtgärder mot penningtvätt och finansiering av terrorism, upphävd den 1 augusti 2017 genom lagen (2017:630) med samma namn. Övergångsbestämmelserna behåller den äldre lagen för överträdelser före ikraftträdandet. |
| P2-LST22-44 | 22FS 1991:5 | 6 § | miljöskyddsförordningen (1989:364) | 1999-01-01 | SFS 1998:899 | 6 § hänvisar till prövningsskyldighet enligt miljöskyddsförordningen (1989:364), upphävd 1999-01-01 genom 1998:899. De konkreta kraven på tillstånd har ersatts av förordningar (1998:899 och 2013:251), inte av bestämmelser i miljöbalken eller införandelagen; 3 § lagen (1998:811) styr därför inte om hänvisningen. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| P2-LST21-18 | 21FS 2003:127 | 2 § (definition av farligt gods) | lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-19 | 21FS 2003:127 | 2 § (definition av transport av farligt gods) | 1 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av transport av farligt gods hänvisar till 1 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-20 | 21FS 2003:127 | 7 § | SFS 1998:947 | 2006-10-01 | SFS 2006:1010 | 7 § hänvisar till förordningen (1998:947) om bekämpningsmedel för tillståndskravet vid spridning. Förordningen upphävdes 2006-10-01 genom 2006:1010. Punkt 2 i övergångsbestämmelserna behåller äldre föreskrifter för beslut före ikraftträdandet; 7 § gäller nya tillstånd. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-22 | 21FS 2008:2 | 2 § (definition av farligt gods) | lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-23 | 21FS 2008:2 | 2 § (definition av transport av farligt gods) | 1 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av transport av farligt gods hänvisar till 1 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-24 | 21FS 2008:3 | 2 § (definition av farligt gods) | lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-25 | 21FS 2008:3 | 2 § (definition av transport av farligt gods) | 1 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av transport av farligt gods hänvisar till 1 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-26 | 21FS 2008:4 | 2 § (definition av farligt gods) | lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-27 | 21FS 2008:4 | 2 § (definition av transport av farligt gods) | 1 § lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av transport av farligt gods hänvisar till 1 § lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-28 | 21FS 2008:76 | 2 § (definition av brandfarliga vätskor) | 6 § i Förordning (1988:1145) | 2010-09-01 | SFS 2010:1075 | Definitionen av brandfarliga vätskor hänvisar till 6 § förordningen (1988:1145), upphävd 2010-09-01 genom 2010:1075. Ingen uttrycklig hänvisning till ersättande författning. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| P2-LST21-29 | 21FS 2008:76 | 2 § (definition av farligt gods) | lagen (1982:821) | 2006-07-01 | SFS 2006:263 | Definitionen av farligt gods hänvisar till lagen (1982:821) om transport av farligt gods, upphävd 2006-07-01 och ersatt av lagen (2006:263). Ingen uttrycklig omtolkning till ersättande lag i definitionen. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |

### Föreskrifter som hör till en ordning som har upphört

| Id | Föreskrift | Hänvisar till | Upphävd | Anmärkning |
|---|---|---|---|---|
| BFS-3 | BFS 2016:10 | 30 § förordningen (2016:880) | se anm. | Föreskrifterna kompletterar förordningen (2016:880), som upphörde vid utgången av februari 2017 men fortsätter att gälla för ansökningar inlämnade senast 28 februari 2017. Fråga: behövs BFS 2016:10 fortfarande, eller kan den upphävas? |
| FFFS-1 | FFFS 2002:8 | 13 § lagen (2000:1087) | 2019-01-01 | 1 § i lydelse enligt FFFS 2018:22 (i kraft 2019-01-01) anger att auktoriserade marknadsplatser ska föra en förteckning enligt 13 § lagen (2000:1087) om anmälningsskyldighet för vissa innehav av finansiella instrument. Den lagen upphävdes den 1 januari 2019 genom lagen (2018:1625), som endast gäller vissa offentliga funktionärer, och föreskriften hänvisar därför till en paragraf som inte längre gäller. Om föreskriften har stöd i annan lag har inte prövats här. |
| SOS-21 | HSLF-FS 2016:61 | 7 § andra stycket förordningen (2015:454) | 2023-01-01 | Föreskrifterna kompletterar förordningen (2015:454) om statsbidrag till kvinno- och tjejjourer (ingressen och 1 §), som upphävdes den 1 januari 2023 och ersattes av förordningen (2022:257); den gamla förordningen gäller bara för bidrag som beviljats före 2023. |
| P2-EIFS-1 | EIFS 2013:3 | 3 kap. 9 c § ellagen (1997:857) | 2027-01-01 | Enligt 1 § gäller föreskrifterna de risk- och sårbarhetsanalyser och åtgärdsplaner som ska upprättas enligt 3 kap. 9 c § ellagen (1997:857). Den paragrafen upphävdes den 1 juli 2022 (SFS 2022:596) och kraven finns nu i 3 kap. 45 § ellagen; föreskrifterna meddelades med stöd av elförordningen (2013:208), som upphävdes den 1 juni 2023. |
| P2-MCFFS-6 | MSBFS 2020:7 | 19 § förordningen (2015:1052) | 2022-10-01 | 1 kap. 1 § anger att föreskrifterna gäller säkerhetskrav enligt 19 § förordningen (2015:1052) om krisberedskap och bevakningsansvariga myndigheters åtgärder vid höjd beredskap, med stöd av vilken föreskrifterna också meddelades. Den förordningen upphävdes den 1 oktober 2022 och ersattes av förordningen (2022:524) om statliga myndigheters beredskap. |
| P2-MCFFS-7 | MSBFS 2020:7 | 10 § förordning (2015:1052) | 2022-10-01 | 5 kap. 1 § ställer särskilda krav på myndigheter som har ett särskilt ansvar för krisberedskapen enligt 10 § förordningen (2015:1052) om krisberedskap och bevakningsansvariga myndigheters åtgärder vid höjd beredskap. Den förordningen upphävdes den 1 oktober 2022 och ersattes av förordningen (2022:524) om statliga myndigheters beredskap. |
| P2-MCFFS-8 | MSBFS 2020:6 | 19 § förordningen (2015:1052) | 2022-10-01 | 1 kap. 1 § anger att föreskrifterna gäller säkerhetskrav enligt 19 § förordningen (2015:1052) om krisberedskap och bevakningsansvariga myndigheters åtgärder vid höjd beredskap, med stöd av vilken föreskrifterna också meddelades. Den förordningen upphävdes den 1 oktober 2022 och ersattes av förordningen (2022:524) om statliga myndigheters beredskap. |
| P2-MCFFS-10 | MSBFS 2009:7 | lagen (1988:868) | 2010-09-01 | 1 kap. 2 § ger begreppen samma betydelse som i lagen (1988:868) om brandfarliga och explosiva varor. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-11 | MSBFS 2009:7 | förordningen (1988:1145) | 2010-09-01 | 1 kap. 2 § ger begreppen samma betydelse som i förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-12 | MSBFS 2009:7 | lagen (1992:1119) | 2011-08-01 | Definitionerna av ackrediterat certifieringsorgan, kontrollorgan och laboratorium i 1 kap. 2 § hänvisar till lagen (1992:1119) om teknisk kontroll. Den lagen upphävdes den 1 augusti 2011 och ersattes av lagen (2011:791) om ackreditering och teknisk kontroll. |
| P2-MCFFS-13 | SRVFS 2006:6 | 3 kap. 3 § första stycket lagen (2006:545) | 2026-06-01 | Föreskrifterna gäller undantag från underrättelseskyldigheten enligt 3 kap. 3 § första stycket lagen (2006:545) om skyddsrum (rubriken, 1 och 2 §§). Lagen upphävdes den 1 juni 2026 och ersattes av lagen (2026:440) om skyddsrum och skyddade utrymmen, där underrättelseskyldigheten finns i 3 kap. 2 §. |
| P2-MCFFS-14 | SRVFS 2006:6 | 3 kap. 2 § förordningen (2006:638) | 2026-06-01 | 1 § hänvisar till 3 kap. 2 § andra stycket förordningen (2006:638) om skyddsrum, med stöd av vilken föreskrifterna meddelades. Förordningen upphävdes den 1 juni 2026 och ersattes av förordningen (2026:443) om skyddsrum och skyddade utrymmen. |
| P2-MCFFS-15 | SRVFS 2004:7 | lagen (1988:868) | 2010-09-01 | 2 § ger begreppen samma betydelse som i lagen (1988:868) om brandfarliga och explosiva varor. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-16 | SRVFS 2004:7 | förordningen (1988:1145) | 2010-09-01 | 2 § ger begreppen samma betydelse som i förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-18 | SÄIFS 1999:2 | lagen (1988:868, LBE) | 2010-09-01 | Punkt 1.2 anger att väteperoxid är brandfarlig vara enligt lagen (1988:868) om brandfarliga och explosiva varor, och punkt 12.1 hänvisar till samma lag för ansvar. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-19 | SÄIFS 1998:5 | lagen (1992:1119) | 2011-08-01 | Definitionen av ackrediterat kontrollorgan i tredjepartsställning i 2.1 hänvisar till lagen (1992:1119) om teknisk kontroll. Den lagen upphävdes den 1 augusti 2011 och ersattes av lagen (2011:791) om ackreditering och teknisk kontroll. |
| P2-MCFFS-20 | SÄIFS 1998:5 | lagen (1988:868) | 2010-09-01 | Punkt 6.1 anger att bestämmelser om ansvar och förverkande finns i lagen (1988:868) om brandfarliga och explosiva varor. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-21 | SÄIFS 1996:4 | lagen (1988:868) | 2010-09-01 | Punkt 1.2, förkortningen LBE i 2.1 och punkt 11.1 hänvisar till lagen (1988:868) om brandfarliga och explosiva varor. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-22 | SÄIFS 1996:4 | Förordning (1988:1145) | 2010-09-01 | Förkortningen FBE i 2.1 avser förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-23 | SÄIFS 1995:6 | lagen (1988:868) | 2010-09-01 | Punkt 1.2 anger att ammoniumnitrat är brandfarlig vara enligt lagen (1988:868) om brandfarliga och explosiva varor och förordningen (1988:1145). Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-24 | SÄIFS 1995:6 | förordningen (1988:1145) | 2010-09-01 | Punkt 1.2 hänvisar även till förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-25 | SÄIFS 1989:5 | lagen (1988:868) | 2010-09-01 | 2 § anger att bestämmelserna om brandfarliga varor i lagen (1988:868) om brandfarliga och explosiva varor gäller för NC-varor. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-26 | SÄIFS 1989:5 | förordningen (1988:1145) | 2010-09-01 | 2 § hänvisar även till förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-27 | SÄIFS 1989:5 | 14 § förordningen (1988:1145) | 2010-09-01 | 10 § gör undantag från kravet på varningsanslag enligt 14 § förordningen (1988:1145) om brandfarliga och explosiva varor. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-28 | SÄIFS 1989:5 | 11 § första stycket lagen (1988:868) | 2010-09-01 | 11 § gäller tillstånd till hantering enligt 11 § första stycket lagen (1988:868) om brandfarliga och explosiva varor. Lagen ersattes den 1 september 2010 av lagen (2010:1011) om brandfarliga och explosiva varor. |
| P2-MCFFS-29 | SÄIFS 1989:4 | lagen (1988:868) | 2010-09-01 | 2 § anger att bestämmelserna om brandfarliga varor i lagen (1988:868) om brandfarliga och explosiva varor gäller för brandfarlig biograffilm. Lagen och förordningen (1988:1145), med stöd av vilken föreskrifterna meddelades, ersattes den 1 september 2010 av lagen (2010:1011) och förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-30 | SÄIFS 1989:4 | förordningen (1988:1145) | 2010-09-01 | 2 § hänvisar även till förordningen (1988:1145) om brandfarliga och explosiva varor, med stöd av vilken föreskrifterna meddelades. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-31 | SÄIFS 1989:4 | 14 § förordningen (1988:1145) | 2010-09-01 | 10 § gör undantag från kravet på varningsanslag enligt 14 § förordningen (1988:1145) om brandfarliga och explosiva varor. Förordningen ersattes den 1 september 2010 av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-MCFFS-32 | SÄIFS 1989:4 | 11 § första stycket lagen (1988:868) | 2010-09-01 | 11 § anger när tillstånd enligt 11 § första stycket lagen (1988:868) om brandfarliga och explosiva varor krävs för brandfarlig biograffilm. Lagen ersattes den 1 september 2010 av lagen (2010:1011) om brandfarliga och explosiva varor. |
| P2-PMFS-1 | PMFS 2025:7 | vapenlagen (1996:67) | 2026-06-01 | 1 § anger vad som ska beaktas vid märkning av skjutvapen och vapendelar enligt 2 a kap. vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408); vapenförordningen (1996:70), som föreskrifterna meddelades med stöd av, ersattes samma dag av vapenförordningen (2026:409). |
| P2-PMFS-2 | PMFS 2023:19 | 5 kap. 5 § första stycket vapenförordningen (1996:70) | 2026-06-01 | 1 § beskriver en rekvisition enligt 5 kap. 5 § första stycket vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-3 | PMFS 2023:19 | 6 §§ vapenförordningen (1996:70) | 2026-06-01 | 2 § anger att inköps- och försäljningsförteckningar enligt 5 kap. 5–6 §§ vapenförordningen (1996:70) ska föras i Polismyndighetens digitala vapenbok. Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-4 | PMFS 2023:19 | 5 kap. 6 a § vapenförordningen (1996:70) | 2026-06-01 | 5 § anger vad en förmedlingsförteckning enligt 5 kap. 6 a § vapenförordningen (1996:70) ska innehålla. Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-5 | PMFS 2023:19 | 5 kap. 13 § vapenförordningen (1996:70) | 2026-06-01 | 6 § anger hur en anmälan enligt 5 kap. 13 § vapenförordningen (1996:70) ska göras. Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-6 | PMFS 2023:19 | 5 kap. 14 § vapenförordningen (1996:70) | 2026-06-01 | 7 § anger hur en yrkesmässig förmedlare ska göra en anmälan enligt 5 kap. 14 § vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-40 | RPSFS 2009:13 | 2 kap. 3 § vapenförordningen (1996:70) | 2026-06-01 | De allmänna råden under rubriken Allmänt i 5 kap. hänvisar till 2 kap. 3 § vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-41 | RPSFS 2009:13 | 21 § förordningen (1998:899) | se anm. | De allmänna råden under rubriken Allmänt i 5 kap. hänvisar till anmälan enligt 21 § förordningen (1998:899) om miljöfarlig verksamhet och hälsoskydd. Den paragrafen upphävdes genom förordningen (2013:262). |
| P2-PMFS-42 | RPSFS 2009:13 | 5 kap. 5 § vapenlagen (1996:67) | 2026-06-01 | De allmänna råden under rubriken Allmänt i 5 kap. hänvisar till särskilda villkor för förvaring enligt 2 kap. 5 § och 5 kap. 5 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-43 | RPSFS 2009:13 | 2 kap. 12 § vapenlagen (1996:67) | 2026-06-01 | De allmänna råden om införsel i 12 kap. hänvisar till 2 kap. 12 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-44 | RPSFS 2009:13 | tullförordningen (2000:1306) | 2016-05-01 | De allmänna råden om utförsel i 12 kap. anger att utförsel utan anmälan vid en tullstation är ett brott mot tullförordningen (2000:1306). Den förordningen upphävdes den 1 maj 2016 och ersattes av tullförordningen (2016:287). |
| P2-PMFS-45 | RPSFS 2009:13 | 4 kap. 5 § vapenförordningen (1996:70) | 2026-06-01 | De allmänna råden om nordisk polis transitering av skjutvapen i 12 kap. hänvisar till 4 kap. 5 § vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-46 | RPSFS 2009:13 | 2 kap. 10 § första stycket vapenlagen (1996:67) | 2026-06-01 | 13 kap. 1 § hänvisar till kravet på tillstånd att driva handel med skjutvapen i 2 kap. 10 § första stycket vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-47 | RPSFS 2009:13 | 5 kap. 3 § vapenförordningen (1996:70) | 2026-06-01 | De allmänna råden till 13 kap. 2 § hänvisar till 5 kap. 3 § vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-48 | RPSFS 2009:13 | 8 kap. 2 § vapenförordningen (1996:70) | 2026-06-01 | 16 kap. 1 § anger att den som tar emot skjutvapen för reparation eller översyn ska föra en reparationsförteckning enligt 8 kap. 2 § vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-49 | RPSFS 2009:13 | 5 kap. 1 § vapenlagen (1996:67) | 2026-06-01 | 17 kap. 1 § återger skyldigheten att hålla skjutvapen och ammunition under uppsikt enligt 5 kap. 1 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-50 | RPSFS 2006:13 | vapenlagen (1996:67) | 2026-06-01 | 1 kap. 1 § avgränsar föreskrifterna till museer vars huvudmän får tillstånd att inneha skjutvapen enligt 2 kap. 3 § c vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408); vapenförordningen (1996:70), som föreskrifterna meddelades med stöd av, ersattes samma dag av vapenförordningen (2026:409). |
| P2-PMFS-51 | RPSFS 2006:13 | lagen (1992:1119) | 2011-08-01 | 2 kap. 5 § definierar ackrediterat certifieringsorgan med hänvisning till lagen (1992:1119) om teknisk kontroll. Den lagen upphävdes den 1 augusti 2011 och ersattes av lagen (2011:791) om ackreditering och teknisk kontroll. |
| P2-PMFS-52 | RPSFS 2006:13 | 1 kap. 3 § vapenlagen (1996:67) | 2026-06-01 | 3 kap. 3 § hänvisar till vapen och anordningar som avses i 1 kap. 3 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-53 | RPSFS 2006:13 | lagen (1988:868) | 2010-09-01 | 5 kap. 1 § anger att bestämmelser om förvaring av ammunition finns i föreskrifter som meddelats med stöd av lagen (1988:868) om brandfarliga och explosiva varor. Den lagen upphävdes den 1 september 2010 och ersattes av lagen (2010:1011) om brandfarliga och explosiva varor. |
| P2-PMFS-61 | RPSFS 2005:4 | vapenlagen (1996:67) | 2026-06-01 | 1 kap. 1 § anger att bestämmelser om förvaring av skjutvapen och ammunition finns i vapenlagen (1996:67) och vapenförordningen (1996:70). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-62 | RPSFS 2005:4 | vapenförordningen (1996:70) | 2026-06-01 | 1 kap. 1 § hänvisar även till vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-63 | RPSFS 2005:4 | lagen (1988:868) | 2010-09-01 | 1 kap. 1 § hänvisar till lagen (1988:868) om brandfarliga och explosiva varor i fråga om förvaring av ammunition som räknas till explosiva varor. Den lagen upphävdes den 1 september 2010 och ersattes av lagen (2010:1011) om brandfarliga och explosiva varor. |
| P2-PMFS-64 | RPSFS 2005:4 | förordningen (1988:1145) | 2010-09-01 | 1 kap. 1 § hänvisar även till förordningen (1988:1145) om brandfarliga och explosiva varor. Den förordningen upphävdes den 1 september 2010 och ersattes av förordningen (2010:1075) om brandfarliga och explosiva varor. |
| P2-PMFS-65 | RPSFS 2005:4 | lagen (1992:1119) | 2011-08-01 | 2 kap. 5 § definierar ackrediterat certifieringsorgan med hänvisning till lagen (1992:1119) om teknisk kontroll. Den lagen upphävdes den 1 augusti 2011 och ersattes av lagen (2011:791) om ackreditering och teknisk kontroll. |
| P2-PMFS-66 | RPSFS 2005:4 | 1 kap. 3 § vapenlagen (1996:67) | 2026-06-01 | 3 kap. 2 § hänvisar till vapen och anordningar som avses i 1 kap. 3 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-67 | RPSFS 2005:4 | 5 kap. 2 § andra stycket vapenlagen (1996:67) | 2026-06-01 | 4 kap. 8 § hänvisar till förvaring enligt 5 kap. 2 § andra stycket vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-68 | RPSFS 2005:4 | 5 kap. 5 § vapenlagen (1996:67) | 2026-06-01 | 8 kap. 1 § hänvisar till polismyndighetens möjlighet att förena tillstånd med särskilda förvaringsvillkor enligt 5 kap. 5 § vapenlagen (1996:67). Lagen upphävdes den 1 juni 2026 och ersattes av vapenlagen (2026:408). |
| P2-PMFS-72 | RPSFS 2000:59 | 2 kap. 7 § första stycket vapenförordningen (1996:70) | 2026-06-01 | 2 kap. 1 § gäller intyg om godkännande av förvärv av skjutvapen i ett annat EU-land enligt 2 kap. 7 § första stycket vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-73 | RPSFS 2000:59 | 6 kap. 1 § första stycket vapenförordningen (1996:70) | 2026-06-01 | 3 kap. 1 § gäller ansökan om tillstånd att föra över skjutvapen enligt 6 kap. 1 § första stycket vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-PMFS-74 | RPSFS 2000:59 | 6 kap. 4 § första stycket vapenförordningen (1996:70) | 2026-06-01 | 3 kap. 2 § gäller ansökan om generellt tillstånd för vapenhandlare enligt 6 kap. 4 § första stycket vapenförordningen (1996:70). Förordningen, som föreskrifterna meddelades med stöd av, upphävdes den 1 juni 2026 och ersattes av vapenförordningen (2026:409). |
| P2-TVFS-1 | TVFS 2015:1 | kommunallagen (1991:900) | 2018-01-01 | 7 § i omtrycket TVFS 2019:1 hänvisar till revisor enligt 9 kap. kommunallagen (1991:900). Lagen ersattes den 1 januari 2018 av kommunallagen (2017:725); föreskrifterna avser programperioden 2014–2020. |
| P2-TVFS-2 | TVFS 2016:1 | 1 kap. 9 § lagen (2007:1091) | 2017-01-01 | Det allmänna rådet hänvisar till upphandlingsprinciperna i 1 kap. 9 § lagen (2007:1091). Lagen ersattes den 1 januari 2017 av lagen (2016:1145) under programperioden 2014–2020. |
| P2-TVFS-3 | TVFS 2016:1 | lagen (2007:1091) | 2017-01-01 | Det allmänna rådet om upphandlingsunderlag hänvisar till lagen (2007:1091). Lagen ersattes den 1 januari 2017 av lagen (2016:1145) under programperioden 2014–2020. |
| P2-NFS-9 | NFS 2023:11 | 3 kap. 1 b § avfallsförordningen (2020:614) | se anm. | Hänvisningen avser 3 kap. 1 b § avfallsförordningen (2020:614). Genom SFS 2025:820 ersattes 3 kap. den 1 oktober 2025; den angivna paragrafen finns inte längre i gällande lydelse. Föreskrifterna meddelades med stöd av det upphävda 3 kap. 13 §; enligt Naturvårdsverket upphörde bemyndigandet den 1 oktober 2025 och föreskriften kommer att upphävas. |
| P2-NFS-10 | NFS 2023:11 | 3 kap. 1 a § avfallsförordningen (2020:614) | se anm. | Hänvisningen avser 3 kap. 1 a § avfallsförordningen (2020:614). Genom SFS 2025:820 ersattes 3 kap. den 1 oktober 2025; den angivna paragrafen finns inte längre i gällande lydelse. Föreskrifterna meddelades med stöd av det upphävda 3 kap. 13 §; enligt Naturvårdsverket upphörde bemyndigandet den 1 oktober 2025 och föreskriften kommer att upphävas. |
| P2-FFS-2 | FFS 1996:6 | 1 § andra stycket kungörelsen (1973:206) | 2000-12-01 | Bestämmelsen hänvisar till 1 § kungörelsen (1973:206) om motorreparationstjänsten, upphävd den 1 december 2000 genom (2000:754). Föreskrifterna avser den tidigare ordningen. |
| P2-FFS-5 | FFS 2010:3 | 4 § lagen (1998:531) | 2011-01-01 | Bestämmelsen hänvisar till 6 kap. 4 § lagen (1998:531), som upphävdes den 1 januari 2011 och ersattes av patientsäkerhetslagen (2010:659). Föreskrifterna kompletterar den upphävda bestämmelsen och meddelades med stöd av 21 § förordningen (2007:1266), som också har upphävts. |
| P2-FFS-10 | FFS 2018:8 | avfallsförordningen (2011:927) | 2020-08-01 | Bestämmelsen hänvisar till avfallsförordningen (2011:927), upphävd den 1 augusti 2020 och ersatt av (2020:614). Föreskrifterna meddelades med stöd av 72 § avfallsförordningen (2011:927) och avser avsteg från den förordningen. |
| P2-FFS-11 | FFS 2018:8 | 42 §§ avfallsförordningen (2011:927) | 2020-08-01 | Bestämmelsen hänvisar till 36 och 42 §§ avfallsförordningen (2011:927), upphävd den 1 augusti 2020 och ersatt av (2020:614). Föreskrifterna meddelades med stöd av 72 § avfallsförordningen (2011:927) och avser avsteg från den förordningen. |
| P2-TSFS-1 | TSFS 2020:92 | lagen (2016:915) | 2024-12-31 | Definitionerna hänvisar till lagen (2016:915), upphävd 31 december 2024 genom lagen (2024:960) om infrastruktur för alternativa drivmedel. Föreskrifterna bygger på den äldre regleringen. |
| P2-TSFS-2 | TSFS 2020:92 | förordningen (2016:917) | 2024-06-30 | Definitionerna hänvisar till förordningen (2016:917), som även anges som bemyndigande. Den upphävdes 30 juni 2024 genom förordningen (2024:460) om infrastruktur för alternativa drivmedel. |
| P2-TSFS-14 | TSFS 2011:73 | 13 § starkströmsförordningen (2009:22) | 2017-07-01 | Bestämmelsen återger ett avståndskrav som sägs framgå av 13 § starkströmsförordningen (2009:22). Den förordningen upphävdes 1 juli 2017 genom elsäkerhetsförordningen (2017:218), där motsvarande krav nu finns i 11 §. Föreskrifterna meddelades med stöd av 20 § starkströmsförordningen (2009:22). |
| P2-LIVSFS-1 | LIVSFS 2003:11 | 7 § livsmedelslagen (1971:511) | 2006-07-01 | Bestämmelserna i bilagan anges gälla som livsmedelsstandard enligt 7 § livsmedelslagen (1971:511), upphävd 2006. LIVSFS 2014:12 ändrade endast 3 §. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-LIVSFS-2 | LIVSFS 2003:13 | 7 § livsmedelslagen (1971:511) | 2006-07-01 | Omtrycket LIVSFS 2004:26 hänvisar till 7 § livsmedelslagen (1971:511), upphävd 2006. LIVSFS 2014:13 ändrade endast 3 §. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-LIVSFS-4 | LIVSFS 2003:39 | 7 § livsmedelslagen (1971:511) | 2006-07-01 | Bestämmelserna i 3 och 4 §§ anges gälla som livsmedelsstandard enligt 7 § livsmedelslagen (1971:511), upphävd 2006. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-LIVSFS-6 | LIVSFS 2005:11 | 7 § Livsmedelslagen (1971:511) | 2006-07-01 | Bestämmelserna om cider anges gälla som livsmedelsstandard enligt 7 § livsmedelslagen (1971:511), upphävd 2006. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-LIVSFS-12 | LIVSFS 2005:7 | livsmedelslagen (1971:511) | 2006-07-01 | Vid epidemiologiska utredningar hänvisas till livsmedelslagen (1971:511), upphävd den 1 juli 2006. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-LIVSFS-13 | SLVFS 2000:22 | 7 § livsmedelslagen (1971:511) | 2006-07-01 | Föreskriften hänvisar till 7 § livsmedelslagen (1971:511), upphävd 2006. LIVSFS 2014:9 ändrar 3 § och inför 3 a §; 1 § oförändrad. Föreskrifterna meddelades med stöd av livsmedelsförordningen (1971:807), som också upphävdes 2006. |
| P2-TFS-8 | TFS 2015:5 | lagen (2014:1437) | 2025-01-01 | Föreskriften kompletterar lagen (2014:1437), upphävd den 1 januari 2025. |
| P2-TFS-9 | TFS 2015:5 | förordningen (2015:17) | 2025-01-01 | Föreskriften kompletterar förordningen (2015:17), upphävd den 1 januari 2025. |
| P2-TFS-10 | TFS 2015:5 | 3 §§ lagen (2014:1437) | 2025-01-01 | Hänvisningen till 3 § lagen (2014:1437) avser en upphävd lag. |
| P2-TFS-11 | TFS 2015:5 | 17 § lagen (2014:1437) | 2025-01-01 | Hänvisningen till 17 § lagen (2014:1437) avser en upphävd lag. |
| P2-PRVFS-1 | PRVFS 2008:4 | 2 a § patentkungörelsen (1967:838) | 2025-01-01 | Tillämpningsbestämmelsen hänvisar till 2 a § patentkungörelsen (1967:838), upphävd den 1 januari 2025. Föreskrifterna meddelades med stöd av samma paragraf och gäller bara ansökningar enligt den. |
| P2-PRVFS-2 | PRVFS 2008:4 | 10 § tredje stycket förvaltningslagen (1986:223) | 2018-07-01 | Hänvisningen till 10 § tredje stycket förvaltningslagen (1986:223) avser en lag upphävd den 1 juli 2018. Föreskrifterna meddelades med stöd av 2 a § patentkungörelsen (1967:838), som upphävdes den 1 januari 2025. |
| P2-LST14-1 | 14FS 2013:67 | 48 § lotterilagen (1994:1000) | 2019-01-01 | I 1 § anges att föreskriften gäller avgifter för tillsyn enligt 48 § lotterilagen (1994:1000). Lotterilagen upphävdes den 1 januari 2019 då spellagen (2018:1138) trädde i kraft. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST14-2 | 14FS 2013:67 | 8 a § lotteriförordningen (1994:1451) | 2019-01-01 | 2 § hänvisar till 8 a § lotteriförordningen (1994:1451) för betalningsansvar för länsstyrelsens avgifter. Förordningen upphävdes den 1 januari 2019 och ersattes av spelförordningen (2018:1475). Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST04-4 | 04FS 1994:19 | SFS 1994:577 | 2000-06-01 | Föreskriften avgränsar områden för landsbygdsstöd enligt förordningen (1994:577), upphävd 1 juni 2000. Äldre stödordning har ersatts; föreskriften upptagen i förteckningen per 2025-12-31. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-LST07-1 | 07FS 1994:28 | djurskyddsförordningen (1988:539) | 2019-04-01 | 3 § anger taxa för förprövning och besiktning enligt djurskyddsförordningen (1988:539), upphävd 1 april 2019. Ny djurskyddsförordning reglerar förprövning och avgiftsbemyndigande. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| P2-TVFS-S1 | TVFS 2015:1 | lagen (2007:459) | 2025-08-01 | Omtrycket TVFS 2019:1 hänvisar till lagen (2007:459) om strukturfondspartnerskap, upphävd 2025-08-01 genom lagen (2025:680). Föreskrifterna avser programperioden 2014–2020. |

### Felskrivna SFS-nummer (inte bevisade i Lean)

| Samling | Föreskrift | Var | Anmärkning |
|---|---|---|---|
| BFS | BFS 2013:6 (omtryck av BFS 2011:19) | ingressen | "plan- och byggförordningen (2011:388)"; rätt nummer är 2011:338. Kontrollerat i den tryckta PDF:en. |
| BFS | BFS 2013:7 | ingressen | "plan- och byggförordningen (2011:388)"; rätt nummer är 2011:338. Kontrollerat i den tryckta PDF:en. |
| FFFS | FFFS 2010:7 | ingressen | Grundförfattningens ingress anger bemyndigande i 8 kap. 42 § 2 "lagen (2007:529) om värdepappersmarknaden"; lagen om värdepappersmarknaden har nummer 2007:528. Felet finns bara i ingressen från 2010 och påverkar inte gällande bestämmelser. |
| FFFS | FFFS 2019:21 | bilaga 1 a och 1 b, avsnitt 1.1 | Bilagorna 1 a och 1 b (ansökan om ägarprövning) hänvisar till "15 kap. 1 § försäkringsrörelselagen (2010:43)", både i den tryckta grundförfattningen och i den konsoliderade versionen. Rätt nummer är 2010:2043, vilket också anges i inledningen till samma bilagor. |
| FFFS | FFFS 2024:21 | ingressen | Ingressen anger bemyndigande i 5 kap. 2 § 5 "förordningen (2024:329) om bank- och finansieringsrörelse"; förordningen om bank- och finansieringsrörelse har nummer 2004:329. |
| FFFS | FFFS 2025:2 | 6 kap. 1 § | 6 kap. 1 § hänvisar till "7 § inkassolagen (1974:82)" i den tryckta författningen. Inkassolagen har nummer 1974:182, vilket anges korrekt på övriga ställen i föreskrifterna. |
| HVMFS | HVMFS 2019:25 | 4 kap. 8 § | 4 kap. 8 § hänvisar till 25 och 26 §§ förordningen (1988:1388) om vattenverksamheter. Förordningen om vattenverksamheter har nummer 1998:1388. |
| LMFS | LMFS 2022:5 | 14 § | 14 § hänvisar till 2 kap. 6 § fastighetsbildningslagen (1979:988). Fastighetsbildningslagen har SFS-nummer 1970:988; 1979:988 är numret på förordningen om svensk normaltid. |
| CSNFS | CSNFS 2006:7 | 8 § | 8 §, i lydelse enligt CSNFS 2019:5, hänvisar till 3 a kap. 4 § utlänningslagen (2005:715). Utlänningslagen har SFS-nummer 2005:716. |
| MIGRFS | MIGRFS 2026:11 | ingressen | Ingressen anger bemyndigande i 5 a kap. 5 § utlänningsförordningen (2006:716). Utlänningsförordningen har SFS-nummer 2006:97. |
| MIGRFS | MIGRFS 2026:6 | ingressen | Ingressen anger bemyndigande i 13 § medborgarskapsförordningen (2001:2018). Medborgarskapsförordningen har SFS-nummer 2001:218. |
| PMFS | RPSFS 2000:28 | ingressen | Ingressen anger bemyndigande i 53 § jaktförordningen (1987:259). Jaktförordningen har SFS-nummer 1987:905; 1987:259 är jaktlagen. |
| FFS | FFS 2019:7 | 2 kap. 4 § punkt 1 | I trycket anges föräldraledighetslagen (1955:584). Rätt SFS-nummer är 1995:584. |
| KVFS | KVFS 2020:2 | allmänna råd till 17 § | I de allmänna råden till 17 § i det tryckta omtrycket KVFS 2024:7 anges 1988:603 för lagen om verkställighet av sluten ungdomsvård. Rätt nummer är 1998:603. |
| TSFS | TSFS 2022:19 | 19 § 6 | Bestämmelsen anger barlastvattenförordningen (2012:79); rätt beteckning är (2017:74), som också används i 1 § och bilagan. |
| TSFS | TSFS 2016:81 | Bilaga 2 punkt 5.1; bilaga 4 punkt 6.1; bilaga 5 punkt 5.1 | Lagen (2016:00) om marin utrustning anges vid rattmärkningen. Rätt SFS-nummer är (2016:768). |
| TSFS | TSFS 2013:63 | 1 kap. 4 § | Förordningen om vägtrafikdefinitioner anges med nummer (2001:265). Rätt beteckning är (2001:651). |
| TSFS | TSFS 2011:2 | 2 kap. 6 § | Brottsbalken anges som (1986:1104), vilket är den ändringslag som ändrade 16 kap. 15 §, inte balkens beteckning (1962:700). |
| TSFS | TSFS 2010:4 | 2 kap. 6 § | Fordonsförordningen anges som (2009:2011). Rätt beteckning är (2009:211), som också anges i 2 kap. 5 §. |
| TSFS | TSFS 2020:29 | 5 kap. 2 § | 5 kap. 2 § anger förordningen (2017:1470) om yrkesförarkompetens. Det avsedda numret är (2007:1470), som även används i de övriga bestämmelserna. |
| TSFS | TSFS 2012:67 | 3 kap. 1 a § | Paragrafen anger förordningen (2011:1553) om behörigheter för sjöpersonal; rätt nummer är (2011:1533). Trycket TSFS 2012:114 visar samma fel. |
| TSFS | TSFS 2012:67 | 4 kap. 11 a § | Paragrafen anger förordningen (2011:1553) om behörigheter för sjöpersonal; rätt nummer är (2011:1533). Trycket TSFS 2012:114 visar samma fel. |
| SJOFS | SJÖFS 2004:25 | 4 § | Definitionen av vägfärja anger väglagen (1971:498). Rätt SFS-nummer är 1971:948. TSFS 2014:108, 2018:69 och 2026:29 ändrar endast 1 §. |
| LST14 | 14FS 2001:122 | ingressen/enda bestämmelsen | I den tryckta föreskriften står sjötrafikförordningen (1998:300), men den korrekta beteckningen är sjötrafikförordningen (1986:300), som också anges i länsstyrelsens regelförteckning. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| LST03 | 03FS 2001:2 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:4 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:6 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:7 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:8 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:9 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:10 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST03 | 03FS 2001:11 | definitioner (Täktverksamhet) | Definitionen av täktverksamhet anger 18 § naturvårdslagen (1964:622); rätt SFS-nummer är 1964:822. Hänvisningen till naturvårdslagen styrs om till miljöbalken genom 3 § lagen (1998:811) om införande av miljöbalken; felet är SFS-numret. Enligt länsstyrelsens odaterade regelförteckning publicerad den 6 februari 2025. |
| LST04 | 04FS 2020:2 | ingressen | Ingressen i 04FS 2020:2 och 04FS 2022:4 anger 47 § jaktförordningen (1987:90). Rätt nummer är 1987:905; 1987:90 är en ändringslag till lagen om allemanssparande. Enligt länsstyrelsens regelförteckning per den 31 december 2025. |
| LST21 | 21FS 2003:127 | not 3 till 15 § | Not 3 till 15 § anger förordningen om transport av farligt gods som (1982:293); rätt nummer är 1982:923. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| LST21 | 21FS 1986:12 | ingressen | I ingressen anges väglagen som (1971:94); rätt nummer är 1971:948. Enligt länsstyrelsens regelförteckning per den 1 januari 2026; inga ändringar angivna. |
| LST22 | 22FS 2000:150 | ingressen | Tryckt ingress anger terrängkörningslagen (1978:1313); rätt nummer är 1975:1313. Det angivna numret är inte en basförfattning i SFS-indexet. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST22 | 22FS 1988:24 | 3 § | Paragrafen anger 1984:196 två gånger, som grundnummer respektive omtryck. SFS 1984:196 är ändring och omtryck av 1961:568, inte grundförordningens nummer. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST22 | 22FS 1988:25 | 3 § | Paragrafen anger 1984:196 två gånger, som grundnummer respektive omtryck. SFS 1984:196 är ändring och omtryck av 1961:568, inte grundförordningens nummer. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST22 | 22FS 2007:10 | ingressen | Miljöbalken anges som 1998:809; det är en ändringslag till brottsbalken. Rätt nummer är 1998:808. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST22 | 22FS 2009:8 | ingressen | Miljöbalken anges som 1998:809; det är en ändringslag till brottsbalken. Rätt nummer är 1998:808. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST22 | 22FS 2024:1 | Undantag från föreskrifterna | Väglagen anges som 1971:1948. Rätt nummer är 1971:948; det tryckta numret saknas i SFS-indexet. Enligt länsstyrelsens regelförteckning per den 31 december 2024; ändringar 2025–2026 har sökts. |
| LST24 | 24FS 2011:10 | Beslut och Gällande bestämmelser | Miljöbalken anges som 1998:888 både under Beslut och Gällande bestämmelser; 1998:888 är en ändringsförordning till instruktionen för Sjöfartsverket. Rätt nummer är 1998:808. Enligt länsstyrelsens regelförteckning per den 31 december 2025; publiceringar till och med oktober 2026 har granskats. |
| PTSFS | PTSFS 2026:1 | 9 kap., allmänt råd till 1 § | Det allmänna rådet hänvisar till 9 kap. 19 § lagen (2002:482) om elektronisk kommunikation. Lagens korrekta SFS-nummer är 2022:482, vilket anges i 9 kap. 2 § och på andra ställen. |
| BOLFS | BOLFS 2019:1 | rubrik | Den tryckta rubriken anger "3 § lagen (2010:1053) om auktorisation av patentombud". SFS 2010:1053 är förordningen med det namnet, inte lagen (2010:1052). Rubriken kallar alltså förordningen för lagen; ingressen anger korrekt förordningen (2010:1053). |

### Konsoliderad version avviker från tryckt text (inte bevisade i Lean)

| Fynd | Föreskrift | Tryckt text | Anmärkning |
|---|---|---|---|
| FFFS-2 | FFFS 2007:17 | FFFS 2024:8 | Den tryckta ändringen FFFS 2024:8 gav 1 a kap. 10 § ny lydelse utan hänvisningen till 19 kap. 9 § lagen (2007:528). Den konsoliderade versionen (t.o.m. FFFS 2026:37) har kvar den äldre lydelsen från FFFS 2013:3. |
| SOS-13 | SOSFS 2009:31 | HSLF-FS 2017:35 / HSLF-FS 2022:51 | Hänvisningen till lagen (1998:531) ändrades i den tryckta texten till patientsäkerhetslagen (2010:659) redan genom SOSFS 2011:16 (lydelser enligt HSLF-FS 2017:35 och HSLF-FS 2022:51). Den konsoliderade versionen på webben har kvar den gamla hänvisningen. |
| TYPO-SOSFS 2009:31 | SOSFS 2009:31 | SOSFS 2011:16 | SOSFS 2011:16 rättade det felskrivna numret "(2002:11)" i 6 kap. 4 § till 2002:297. Den konsoliderade versionen har kvar felskrivningen. Lagen (2002:297) om biobanker är dessutom upphävd sedan 2023 (se SOS-14 och SOS-15). |
| TYPO-CSNFS 2001:1 | CSNFS 2001:1 | CSNFS 2018:2 | Den konsoliderade versionen (t.o.m. CSNFS 2025:4) anger studiestödsförordningen (2000:665) i inledningen till de allmänna råden till 3 kap. 23 § första stycket 2 i 12 kap. Den tryckta ändringsförfattningen CSNFS 2018:2 anger det rätta numret 2000:655. |
| P2-AAFS-3 | ÅFS 2013:3 | ÅFS 2019:1 | Den tryckta ändringen ÅFS 2019:1 gav de allmänna råden till 6 § en hänvisning till 2 § lagen (2018:1250) om tillgodoräknande av tid för frihetsberövande. Den konsoliderade versionen av ÅFS 2013:3 har kvar den äldre hänvisningen till 19 a § lagen (1974:202). |

Bevisen finns i `AgencyLaw/F/*.lean` (ett bevis per samling: `findings_ok`), med data i `data/findings.csv`.

## Begränsningar

- 76 av 91 samlingar är granskade, vissa bara delvis. AGVFS, SJVFS och SKOLFS har ännu inte granskats (se ovan).
  I den gemensamma samlingen HSLF-FS granskades bara Socialstyrelsens egna föreskrifter.
- Några föreskrifter kunde inte läsas: LMVFS 1994:4 och RPSFS 2009:22 finns bara som bild, KAMFS 2000:1 och 2001:10
  saknar länkad PDF, och för STEMFS 2018:5 och 2019:1 kunde ändringshistoriken inte hämtas. I KFS 1991:10 och
  1996:3 är delar av texten oläsliga på grund av teckenkodningen. Luckorna i omgångarna 5–13 framgår av tabellen ovan. Länsstyrelsernas
  regelförteckningar visar vilka föreskrifter som listades vid respektive tidpunkt, inte nödvändigtvis vilka som gäller i dag.
- Den tryckta SiSUVFS 2024:1 finns bara som bild. Texten lästes i den konsoliderade versionen, och fyndet i 1 §
  kontrollerades visuellt i den tryckta PDF:en.
- Hänvisningar med lagens namn utan nummer ("socialtjänstlagen") kontrolleras bara för balkarna.
- Paragrafhänvisningar kontrolleras bara när kapitlet står utskrivet direkt före lagen.
- Konsoliderade versioner är inte officiella. Alla redovisade fynd har kontrollerats mot den tryckta
  författningen, men texten lästes ofta i den konsoliderade versionen. Det kan finnas fler avvikelser mellan
  versionerna än de fem som redovisas ovan.
- Kandidater som inte redovisas som fynd finns i `results/candidates.jsonl`. Ingen av dem räknas som fynd, inte
  heller de som har granskats.
- SFS-strukturen avser lydelsen 28 oktober 2026. Lagar som ändrats därefter kan ge både missade och falska fynd.
  De senare sorterades bort vid granskningen.

## Tid och kostnad

<!-- COST -->
Piloten (tre samlingar, 220 föreskrifter, cirka 3 500 lagrumshänvisningar) gjordes den 9 december 2026 av AI-agenter
(Claude) på ungefär 35 minuter. Det omfattar hämtning, läsning, granskning av 78 kandidater och Lean-bevis.
Agenterna arbetade parallellt, en per samling. Kontrollen mot tryckt text gjordes efteråt av Codex. Abonnemanget
kostar 200 USD i månaden, och fas 1 använde en mindre del av en veckas kvot.

Fas 2, omgång 1 (åtta samlingar, 209 föreskrifter, 1 767 lagrumshänvisningar, 137 kandidater) kördes natten till den
10 december 2026, till största delen av Codex: hämtning, läsning, granskning och kontroll mot tryckt text. Claude
Opus gjorde den andra granskningen av fynden.

Fas 2, omgång 2 (åtta samlingar, 304 föreskrifter, 2 502 lagrumshänvisningar, 232 kandidater) kördes den
10 december 2026 på samma sätt: Codex för hämtning, läsning, granskning och kontroll mot tryckt text, Claude Opus för
den andra granskningen.

Fas 2, omgång 3 (åtta samlingar, 71 föreskrifter, 352 lagrumshänvisningar, 7 kandidater) kördes den 10 december 2026
på samma sätt. Fas 2, omgång 4 (sju samlingar, 40 föreskrifter, 361 lagrumshänvisningar, 23 kandidater) kördes den
10 december 2026. Samma dag granskades i omgång 5 tio samlingar (196 föreskrifter, 1 398 lagrumshänvisningar,
74 kandidater) och därefter TSFS (324 föreskrifter, 2 158 lagrumshänvisningar, 37 kandidater). I omgång 6
granskades tolv samlingar (395 föreskrifter, 1 758 lagrumshänvisningar, 151 kandidater). Omgång 7–10
var länsstyrelsernas samlingar: 286, 218, 60 respektive 149 föreskrifter (430, 485, 223 respektive 402
lagrumshänvisningar; 7, 105, 0 respektive 101 skannerkandidater). I omgång 11 granskades RFS och STAFS
(73 föreskrifter, 401 lagrumshänvisningar, 12 kandidater). I omgång 12 granskades KKVFS och PTSFS
(34 föreskrifter, 251 lagrumshänvisningar, en kandidat). I omgång 13 granskades BOLFS
(12 föreskrifter, 81 lagrumshänvisningar, åtta skannerkandidater).
Tid och kvot för alla omgångar redovisas i `docs/usage-log.md`.

Det har inte gått att hitta någon offentlig uppgift om hur mycket tid myndigheterna lägger på att hålla hänvisningar
aktuella. Någon jämförelse görs därför inte här. Varje fynd behöver ändå läsas av en människa på myndigheten innan
det rättas.

## Källor och tack

SFS-data: Sveriges riksdag via lexifina/sweden-law. Bevisramverk: Gustav Fredrikson, lean-swedish-law (CC0), som
i sin tur bygger på Lexifinas lean-romania-law. Föreskrifterna har hämtats från Boverket, Finansinspektionen,
Socialstyrelsen, Arbetsmiljöverket, Myndigheten för civilt försvar, Strålsäkerhetsmyndigheten, Kemikalieinspektionen,
Skogsstyrelsen, Havs- och vattenmyndigheten, Energimarknadsinspektionen, Kronofogdemyndigheten, Lantmäteriet,
Kammarkollegiet, Pensionsmyndigheten, Statistiska centralbyrån, Centrala studiestödsnämnden, Statens energimyndighet,
Migrationsverket, Polismyndigheten, Inspektionen för arbetslöshetsförsäkringen, Integritetsskyddsmyndigheten,
Kommerskollegium, Revisorsinspektionen, Riksgäldskontoret, Sveriges geologiska undersökning, Statens
institutionsstyrelse, Universitets- och högskolerådet, Mediemyndigheten, Myndigheten för digital förvaltning,
Myndigheten för tillväxtpolitiska utvärderingar och analyser, Statens kulturråd, Tillväxtverket, Svenska ESF-rådet,
Totalförsvarets plikt- och prövningsverk, Upphandlingsmyndigheten, Transportstyrelsen, Valmyndigheten, Vetenskapsrådet,
Sjöfartsverket, Myndigheten för yrkeshögskolan, Livsmedelsverket, Patent- och registreringsverket och Åklagarmyndigheten.
För de samlingar där servern inte kunde läsa myndighetens webbplats användes författningstexter från
[lagar](https://github.com/jacksonmafra-umain/lagar) (MIT-licens, commit `17d82d3`, insamlad 29–30 oktober 2026).
Skannade PDF-filer utan textlager innebär luckor i granskningen. Alla publicerade fynd har kontrollerats mot den
officiella tryckta författningen. Författningar omfattas inte av upphovsrätt (1 kap. 9 § upphovsrättslagen).

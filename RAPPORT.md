# Hänvisningar till upphävd lag i myndighetsföreskrifter: pilotgranskning av elva författningssamlingar

Utkast, december 2026. Ingen jurist har granskat resultaten och ingen myndighet har kontaktats.

Resultaten nedan omfattar pilotens första fas (tre samlingar, texter hämtade den 9 december 2026) och den första
omgången i fas 2 (åtta samlingar till, hämtade den 10 december 2026). Fas 2 fortsätter med samma metod på fler
samlingar. Kort version på engelska: [REPORT.md](REPORT.md). Så återskapas resultaten: [REPRODUCE.md](REPRODUCE.md).
Maskinläsbara resultat: [results/](results/). Arbetet bygger på Gustav Fredriksons
[lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law).

## Sammanfattning

<!-- FINDINGS-SUMMARY -->
- **75 hänvisningar till lag som inte längre gäller**, i 48 föreskrifter. Alla har kontrollerats mot den gällande texten och bevisats i Lean.
  - **46 i bestämmelser som fortfarande tillämpas** (33 föreskrifter). Det här är redaktionella fel som kan rättas vid nästa ändring.
  - **29 i föreskrifter som hör till en ordning som har upphört** (15 föreskrifter). Här är frågan snarare om föreskriften behövs.
- **7 felskrivna SFS-nummer** (t.ex. "inkassolagen (1974:82)" för 1974:182). De kan inte bevisas i Lean och redovisas separat.
- **3 ställen där myndighetens konsoliderade version avviker från den tryckta texten**: den konsoliderade versionen har kvar en hänvisning som en ändringsförfattning redan har tagit bort.
- Alla fynd har också jämförts med den tryckta författningen. Tio tidigare kandidater återkallades vid den kontrollen.
- Granskade kandidater: BFS 19, FFFS 31, Socialstyrelsen 28, AFS 1, MCFFS 111, SSMFS 5, KIFS 1, SKSFS 2, HVMFS 9, EIFS 8, KFMFS 0. Övriga sorterades bort som övergångsbestämmelser, redan ändrade bestämmelser eller lag som träder i kraft efter 28 oktober 2026.

## Varför

Myndighetsföreskrifter hänvisar ofta till lagar och förordningar i Svensk författningssamling (SFS). När riksdagen
eller regeringen ersätter en lag ligger hänvisningarna i föreskrifterna kvar tills myndigheten själv ändrar dem.
Socialstyrelsen angav redan 2009 "hänvisningar till författningar som upphört att gälla" som skäl att upphäva
föreskrifter (Meddelandeblad, art.nr 2009-126-78). Den här piloten visar hur långt ett AI-stött arbetssätt räcker för
att hitta sådana hänvisningar systematiskt, med varje fynd kontrollerat mot texten och bevisat i Lean.

Syftet är att hjälpa. Alla fynd nedan är sådant som myndigheten själv kan rätta, ofta i samband med nästa ändring.

## Vad som granskades

| Samling | Myndighet | Gällande grundförfattningar med text | Varifrån |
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

Sammanlagt 429 föreskrifter med 5 305 lagrumshänvisningar. Två samlingar i fas 2 kunde inte granskas:
Elsäkerhetsverkets (ELSÄK-FS) och Naturvårdsverkets (NFS) förteckningar visar bara de första träffarna utan
JavaScript, och det finns inget dokumenterat öppet API. De hoppades därför över.

Texten som lästes är den gällande lydelsen: myndighetens konsoliderade version om den täcker den senaste ändringen,
annars grundförfattningen följd av alla ändringsförfattningar.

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
   socialförsäkringsbalken. I fas 2 läste en andra granskare (Claude Opus) alla fynd som Codex hade bekräftat. Av
   43 fynd och ett felskrivet nummer behölls alla utom KBMFS 2003:3, och anmärkningarna skrevs om.
4. **Bevis.** Varje bekräftat fynd skrivs som Lean 4-kod. Lean-kärnan kontrollerar att de citerade orden innehåller
   lagens nummer och att lagen (eller paragrafen) inte gäller enligt strukturen. Kärnan och strukturen är Gustav
   Fredriksons, återanvända oförändrade (fäst vid commit `7f2ef8a`).
5. **Tryckt text.** Varje fynd jämfördes med den tryckta författningen: grundförfattningen eller den
   ändringsförfattning som gav bestämmelsen dess nuvarande lydelse. Bara fynd som finns i den tryckta texten
   redovisas som fynd. Tio fynd från fas 1 återkallades vid den kontrollen; inget av fynden från fas 2.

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

### Konsoliderad version avviker från tryckt text (inte bevisade i Lean)

| Fynd | Föreskrift | Tryckt text | Anmärkning |
|---|---|---|---|
| FFFS-2 | FFFS 2007:17 | FFFS 2024:8 | Den tryckta ändringen FFFS 2024:8 gav 1 a kap. 10 § ny lydelse utan hänvisningen till 19 kap. 9 § lagen (2007:528). Den konsoliderade versionen (t.o.m. FFFS 2026:37) har kvar den äldre lydelsen från FFFS 2013:3. |
| SOS-13 | SOSFS 2009:31 | HSLF-FS 2017:35 / HSLF-FS 2022:51 | Hänvisningen till lagen (1998:531) ändrades i den tryckta texten till patientsäkerhetslagen (2010:659) redan genom SOSFS 2011:16 (lydelser enligt HSLF-FS 2017:35 och HSLF-FS 2022:51). Den konsoliderade versionen på webben har kvar den gamla hänvisningen. |
| TYPO-SOSFS 2009:31 | SOSFS 2009:31 | SOSFS 2011:16 | SOSFS 2011:16 rättade det felskrivna numret "(2002:11)" i 6 kap. 4 § till 2002:297. Den konsoliderade versionen har kvar felskrivningen. Lagen (2002:297) om biobanker är dessutom upphävd sedan 2023 (se SOS-14 och SOS-15). |

Bevisen finns i `AgencyLaw/F/*.lean` (ett bevis per samling: `findings_ok`), med data i `data/findings.csv`.

## Begränsningar

- Elva av 91 samlingar är granskade. ELSÄK-FS och NFS hoppades över (se ovan). I den gemensamma samlingen HSLF-FS
  granskades bara Socialstyrelsens egna föreskrifter.
- Hänvisningar med lagens namn utan nummer ("socialtjänstlagen") kontrolleras bara för balkarna.
- Paragrafhänvisningar kontrolleras bara när kapitlet står utskrivet direkt före lagen.
- Konsoliderade versioner är inte officiella. Alla redovisade fynd har kontrollerats mot den tryckta
  författningen, men texten lästes ofta i den konsoliderade versionen. Det kan finnas fler avvikelser mellan
  versionerna än de tre som redovisas ovan.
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
Opus gjorde den andra granskningen av fynden. Tid och kvot för båda faserna redovisas i `docs/usage-log.md`.

Det har inte gått att hitta någon offentlig uppgift om hur mycket tid myndigheterna lägger på att hålla hänvisningar
aktuella. Någon jämförelse görs därför inte här. Varje fynd behöver ändå läsas av en människa på myndigheten innan
det rättas.

## Källor och tack

SFS-data: Sveriges riksdag via lexifina/sweden-law. Bevisramverk: Gustav Fredrikson, lean-swedish-law (CC0), som
i sin tur bygger på Lexifinas lean-romania-law. Föreskrifterna har hämtats från Boverket, Finansinspektionen,
Socialstyrelsen, Arbetsmiljöverket, Myndigheten för civilt försvar, Strålsäkerhetsmyndigheten, Kemikalieinspektionen,
Skogsstyrelsen, Havs- och vattenmyndigheten, Energimarknadsinspektionen och Kronofogdemyndigheten. Författningar
omfattas inte av upphovsrätt (1 kap. 9 § upphovsrättslagen).

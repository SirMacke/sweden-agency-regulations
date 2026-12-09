# Hänvisningar till upphävd lag i myndighetsföreskrifter: pilotgranskning av tre författningssamlingar

Utkast, december 2026. Ingen jurist har granskat resultaten och ingen myndighet har kontaktats.

## Sammanfattning

<!-- FINDINGS-SUMMARY -->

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
4. **Bevis.** Varje bekräftat fynd skrivs som Lean 4-kod. Lean-kärnan kontrollerar att de citerade orden innehåller
   lagens nummer och att lagen (eller paragrafen) inte gäller enligt strukturen. Kärnan och strukturen är Gustav
   Fredriksons, återanvända oförändrade (fäst vid commit `7f2ef8a`).

Ett bevis visar att hänvisningen pekar på något som inte gäller. Det visar inte att bestämmelsen saknar
rättsverkan. Övergångsregler eller allmänna hänvisningsregler kan ge den verkan ändå, och sådana fall anges i
anmärkningen.

## Fynd

<!-- FINDINGS-TABLE -->

## Begränsningar

- Hänvisningar med lagens namn utan nummer ("socialtjänstlagen") kontrolleras bara för balkarna.
- Paragrafhänvisningar kontrolleras bara när kapitlet står utskrivet direkt före lagen.
- Konsoliderade versioner är inte officiella. Fynden bör kontrolleras mot den tryckta författningen innan de
  används.
- SFS-strukturen avser lydelsen 28 oktober 2026. Lagar som ändrats därefter kan ge både missade och falska fynd.
  De senare sorterades bort vid granskningen.

## Tid och kostnad

<!-- COST -->

## Källor och tack

SFS-data: Sveriges riksdag via lexifina/sweden-law. Bevisramverk: Gustav Fredrikson, lean-swedish-law (CC0), som
i sin tur bygger på Lexifinas lean-romania-law. Föreskrifterna har hämtats från Boverket, Finansinspektionen och
Socialstyrelsen. Författningar omfattas inte av upphovsrätt (1 kap. 9 § upphovsrättslagen).

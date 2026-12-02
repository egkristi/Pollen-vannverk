# 02 Hydraulikk og kapasitet

Alle tall i dette dokumentet er beregnet av [`beregninger/hydraulikk.py`](../beregninger/hydraulikk.py), og det fullstendige resultatet står i [`beregninger/resultater.md`](../beregninger/resultater.md). Endrer du lengder, høyder eller dimensjoner i `data.json`, oppdateres alle tabeller og figurer når du kjører skriptet på nytt.

## Metode og forutsetninger

- Stasjonær strømning i et trenett. Friksjonstapet er regnet med Darcy-Weisbach og Colebrook-White (PE-ruhet 0,007 mm, vann ved ca. 5 °C).
- +10 % på friksjonstapet for bend, skjøter og deler. Tap i inntaksfilteret (1 m ved 3 l/s), manifoldventil (K = 3) og husinnføring (1 m ved 0,25 l/s) er tatt med.
- Dimensjonerende vannstand er 101,7 moh., altså 0,5 m under målt vannflate.
- **Trykket er oppgitt ved husets innføring på terrengkote**, før trykkreduksjonsventilen. Hver etasje opp gir ca. 0,3 bar mindre.
- Rørene er PE100-RC SDR11 med innvendig diameter Ø90 = 73,6 mm, Ø63 = 51,4 mm, Ø50 = 40,8 mm, Ø40 = 32,6 mm og Ø32 = 26,2 mm.

## Scenarier

| Scenario | Beskrivelse |
|---|---|
| Statisk | Ingen forbruk. Gir det høyeste trykket installasjonene må tåle. |
| Dimensjonerende | **Alle 12 husstander bruker 0,25 l/s samtidig** (15 l/min, omtrent som én kran og én dusj). I virkeligheten skjer dette nesten aldri. |
| Maks likt forbruk | Hvor mye hver husstand kan bruke når alle bruker like mye, før noen kommer under 2 bar. |
| Beredskapsuttak | Ett hus åpner Uttak 1 (fullt trykk) mens de 11 andre bruker 0,1 l/s hver. Viser hvor mye vann huset får med 3 bar og 2 bar igjen. |
| To beredskapsuttak | De to høyeste husene (Russehamnklubben og Pollen 9) åpner samtidig. |

## Resultater for alternativ A (anbefalt)

![Trykk per husstand](../figurer/trykk-per-husstand-alt-A.svg)

| Husstand | Kote (moh.) | Statisk (bar) | 12 × 0,25 l/s (bar) | Beredskap ved 3 bar (l/s) |
|---|---:|---:|---:|---:|
| Pollholmen 2 | 8,2 | 9,2 | 6,4 | 1,03 |
| Pollholmen 6 | 10,8 | 8,9 | 5,9 | 0,75 |
| Pollholmen 8 | 7,4 | 9,2 | 6,0 | 0,67 |
| Pollkaia | 0,1 | 10,0 | 7,2 | 1,11 |
| Pollen 10 | 5,5 | 9,4 | 6,6 | 0,98 |
| Pollen 5 | 4,9 | 9,5 | 6,6 | 0,93 |
| Pollen 9 | 17 (antatt) | 8,3 | 5,3 | 0,71 |
| Pollen 57/25 | 3,9 | 9,6 | 6,6 | 0,82 |
| Pollen 17 | 9,6 | 9,0 | 5,8 | 0,67 |
| Russehamnklubben | 20,8 | 7,9 | 5,1 | 0,80 |
| Nordmannsnes 1 og 2 | 10 | 9,0 | 5,2 | 0,81 |

**Konklusjoner:**
- Alle husstander får godt over 2 bar, også når alle bruker fullt samtidig. Det laveste trykket er 5,1 bar, ved Russehamnklubben (20,8 moh.).
- Hver husstand kan bruke **ca. 0,35 l/s** samtidig med alle de andre før noen kommer ned i 2 bar. Det er 40 % mer enn 0,25 l/s. Nordmannsnes, med den lange felles ledningen, er det som begrenser.
- Uttak 1 gir **0,7–1,1 l/s med 3 bar igjen** i hvert hus. Det holder godt for en husbrannslange (typisk ca. 0,4 l/s) eller en hageslange med strålerør. **Anlegget er ikke dimensjonert for slokkevann** til brannvesenet. Til det trengs 20 l/s eller mer, og brannvesenet må bruke sjøvann.
- Åpner Russehamnklubben og Pollen 9 Uttak 1 samtidig, får de ca. **0,66 l/s hver ved 3 bar**.

![Beredskapsuttak](../figurer/beredskapsuttak-alt-A.svg)

## Kapasitet i hovedledningen

| Samlet forbruk (l/s) | Hastighet (m/s) | Tap i hovedledning og filter (m) | Trykkhøyde ved manifold (m) |
|---:|---:|---:|---:|
| 0,5 | 0,12 | 1,0 | 100,7 |
| 1,0 | 0,24 | 3,5 | 98,2 |
| 2,0 | 0,47 | 11,7 | 90,0 |
| 3,0 | 0,71 | 24,2 | 77,5 |
| 4,0 | 0,94 | 40,5 | 61,2 |
| 5,0 | 1,18 | 60,5 | 41,2 |
| 6,0 | 1,41 | 84,0 | 17,7 |

Ved normal bruk går mindre enn 1 l/s gjennom hovedledningen, og da er tapet bare noen få meter. Kapasiteten er stor nok til at flere hus kan kobles på senere. Hvor mange avhenger av hvor de ligger og hvor høyt.

![Kapasitet](../figurer/kapasitet-alternativer.svg)

## Dimensjonsvalg per husstand

Ø32 holder for alle husstandene, og Russehamnklubben får Ø40 på grunn av lengde og høyde. Velger et hus større dimensjon, får det litt mer trykk og kapasitet selv, men vannet står lenger i røret. Hele tabellen står i [resultater.md](../beregninger/resultater.md#dimensjonsvalg-per-husstand-alternativ-a). Eksempler:

| Husstand | Ø32 maks / trykk | Ø40 maks / trykk | Ø50 maks / trykk |
|---|---|---|---|
| Pollen 17 (513 m, 9,6 moh.) | 0,39 l/s / 5,8 bar | 0,42 / 6,3 | 0,44 / 6,5 |
| Pollen 9 (374 m, 17 moh.) | 0,38 / 5,3 | 0,40 / 5,6 | 0,41 / 5,8 |
| Russehamnklubben (716 m, 20,8 moh.) | 0,33 / 4,4 | **0,38 / 5,1** | 0,40 / 5,3 |
| Nordmannsnes, felles (2 036 m) | Ø40: 0,27 / 2,9 | **Ø50: 0,35 / 5,2** | Ø63: 0,41 / 6,1 |

"Maks" er hvor mye alle kan bruke likt før akkurat dette huset kommer ned i 2 bar.

## Trykkstøt

- Bølgehastigheten i PE100 SDR11 er ca. 325 m/s.
- Stenges en Ø32-ledning brått ved 1 l/s, kan trykket stige ca. 6 bar. Med statisk trykk på ca. 10 bar blir det over PN16.
- **Tiltak:** Ventilene på Uttak 1 skal stenge langsomt (spindel eller girbetjent, minst 5–10 sekunder). Bruk ikke magnetventiler eller kvartomdreiningsventiler som "smekkes" igjen. Varsle om dette ved uttaket.
- Hovedledningen ved 3 l/s gir ca. 2,3 bar ved momentan stenging. Det er ufarlig.
- **Dypeste punkt** er ca. 32 m under havet, på Nordmannsnes-ledningen. Innvendig er trykket der ca. 13,1 bar, men sjøen presser utenfra med ca. 3,2 bar. Røret belastes derfor med ca. 9,9 bar netto, godt innenfor PN16. Trykkprøving må ta hensyn til om den gjøres før eller etter senking.

## Oppholdstid og vannkvalitet

- Hovedledningen rommer 11,3 m³. Med full bruk (12 × 0,4 m³/døgn) står vannet ca. 2,4 døgn. Om vinteren, med få i bruk, kan det bli 1–2 uker. **Spylestrømmen** ved manifolden (0,05 l/s) fjerner det meste av dette.
- Stikkledningene rommer 0,1–0,9 m³ hver, og Nordmannsnes-ledningen 2,7 m³. Hytter som står tomme lenge bør spyle i noen minutter når de kommer (se [FDV](../fdv/drift-og-vedlikehold.md)).

## Usikkerhet

- Stikkledningene bygger på Norgeskart (terrengmodell og dybdedata), og hovedledningen på Google Earth. På strekninger uten data (tørrfall) er det regnet med ca. 0 moh. Trykkmarginene (minst ca. 3 bar over kravet ved dimensjonerende forbruk) tåler normale avvik godt.
- Pollen 9 er beregnet med 17 moh., selv om profilen ender på 5,2 moh. Ligger huset lavere, øker trykket der med inntil ca. 1,2 bar.
- Fellesstrekningene i alternativ B og C er beregnet fra Norgeskart-traseene.
- Hvor mye vannstanden i Pollvannet varierer er ikke kjent. Hver meter lavere vannstand gir 0,1 bar mindre trykk overalt.

# 02 Hydraulikk og kapasitet

Alle tall i dette dokumentet er beregnet av [`beregninger/hydraulikk.py`](../beregninger/hydraulikk.py), og det fullstendige resultatet står i [`beregninger/resultater.md`](../beregninger/resultater.md). Endrer du lengder, høyder eller dimensjoner i `data.json`, oppdateres alle tabeller og figurer når du kjører skriptet på nytt.

## Metode og forutsetninger

- Stasjonær strømning i et trenett. Friksjonstapet er regnet med Darcy-Weisbach og Colebrook-White (PE-ruhet 0,007 mm, vann ved ca. 5 °C).
- +10 % på friksjonstapet for bend, skjøter og deler. Tap i inntaksfilteret (1 m ved 3 l/s), manifoldventil (K = 3) og husinnføring (1 m ved 0,25 l/s) er tatt med.
- Dimensjonerende vannstand er <!--v:dim_moh-->93,9<!--/v--> moh., altså 0,5 m under vannflaten i Norgeskart (<!--v:kilde_moh-->94,4<!--/v--> moh.).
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

<!-- BEGIN auto:tabell_A -->
X
<!-- END auto:tabell_A -->

**Konklusjoner:**
- Alle husstander får godt over 2 bar, også når alle bruker fullt samtidig. Det laveste trykket er <!--v:min_A-->4,2<!--/v--> bar.
- Hver husstand kan bruke **ca. <!--v:qmaks_A-->0,33<!--/v--> l/s** samtidig med alle de andre før noen kommer ned i 2 bar. Det som begrenser, er <!--v:begr_A-->Nordmannsnes 1<!--/v-->.
- Uttak 1 gir **<!--v:ber_min-->0,6<!--/v-->–<!--v:ber_max-->1,0<!--/v--> l/s med 3 bar igjen** i hvert hus. Det holder godt for en husbrannslange (typisk ca. 0,4 l/s) eller en hageslange med strålerør. **Anlegget er ikke dimensjonert for slokkevann** til brannvesenet. Til det trengs 20 l/s eller mer, og brannvesenet må bruke sjøvann.
- Åpner Russehamnklubben og Pollen 9 Uttak 1 samtidig, får de ca. **<!--v:to_samtidig_A-->0,65<!--/v--> l/s hver ved 3 bar**.

![Beredskapsuttak](../figurer/beredskapsuttak-alt-A.svg)

## Kapasitet i hovedledningen

<!-- BEGIN auto:hovedledning -->
| Samlet forbruk (l/s) | Hastighet (m/s) | Tap i hovedledning og filter (m) | Trykkhøyde ved manifold (moh.) |
|---:|---:|---:|---:|
| 0,5 | 0,12 | 1,1 | 92,8 |
| 1,0 | 0,24 | 3,6 | 90,3 |
| 2,0 | 0,47 | 12,1 | 81,8 |
| 3,0 | 0,71 | 24,9 | 69,0 |
| 4,0 | 0,94 | 41,7 | 52,2 |
| 5,0 | 1,18 | 62,3 | 31,6 |
<!-- END auto:hovedledning -->

Ved normal bruk går mindre enn 1 l/s gjennom hovedledningen, og da er tapet bare noen få meter. Kapasiteten er stor nok til at flere hus kan kobles på senere. Hvor mange avhenger av hvor de ligger og hvor høyt.

![Kapasitet](../figurer/kapasitet-alternativer.svg)

## Dimensjonsvalg per husstand

Ø32 holder for alle husstandene, og Russehamnklubben får Ø40 på grunn av lengde og høyde. Velger et hus større dimensjon, får det litt mer trykk og kapasitet selv, men vannet står lenger i røret. Hele tabellen står i [resultater.md](../beregninger/resultater.md#dimensjonsvalg-per-husstand-alternativ-a). Eksempler:

<!-- BEGIN auto:dimensjon -->
| Husstand | Ø32 maks / trykk | Ø40 maks / trykk | Ø50 maks / trykk |
|---|---|---|---|
| Pollen 17 (513 m, 9,6 moh.) | 0,36 l/s / 5,0 bar | 0,39 l/s / 5,5 bar | 0,40 l/s / 5,6 bar |
| Pollen 9 (374 m, 10,0 moh.) | 0,37 l/s / 5,1 bar | 0,39 l/s / 5,5 bar | 0,41 l/s / 5,6 bar |
| Pollholmen 6 (386 m, 10,8 moh.) | 0,37 l/s / 5,0 bar | 0,39 l/s / 5,4 bar | 0,40 l/s / 5,5 bar |
| Russehamnklubben (716 m, 20,8 moh.) | 0,31 l/s / 3,6 bar | 0,34 l/s / 4,2 bar | 0,36 l/s / 4,5 bar |
| Nordmannsnes, felles (2 036 m) | Ø40: 0,25 / 2,0 bar | **Ø50: 0,33 / 4,4 bar** | Ø63: 0,38 / 5,2 bar |
<!-- END auto:dimensjon -->

"Maks" er hvor mye alle kan bruke likt før akkurat dette huset kommer ned i 2 bar.

## Trykkstøt

- Bølgehastigheten i PE100 SDR11 er ca. 325 m/s.
- Stenges en Ø32-ledning brått ved 1 l/s, kan trykket stige ca. 6 bar. Med statisk trykk på 8–9 bar kommer det nær eller over PN16.
- **Tiltak:** Ventilene på Uttak 1 skal stenge langsomt (spindel eller girbetjent, minst 5–10 sekunder). Bruk ikke magnetventiler eller kvartomdreiningsventiler som "smekkes" igjen. Varsle om dette ved uttaket.
- Hovedledningen ved 3 l/s gir ca. 2,3 bar ved momentan stenging. Det er ufarlig.
- **Dypeste punkt** er <!--v:dyp_min-->-52,8<!--/v--> moh., på hovedledningen. Innvendig er trykket der ca. <!--v:dyp_inn-->14,4<!--/v--> bar, men sjøen presser utenfra med ca. <!--v:dyp_ut-->5,3<!--/v--> bar. Røret belastes derfor med ca. <!--v:dyp_netto-->9,1<!--/v--> bar netto, godt innenfor PN16. Trykkprøving må ta hensyn til om den gjøres før eller etter senking.

## Oppholdstid og vannkvalitet

- Hovedledningen rommer <!--v:vol_main-->11,7<!--/v--> m³. Med full bruk (12 × 0,4 m³/døgn) står vannet ca. <!--v:opph_main-->2,4<!--/v--> døgn. Om vinteren, med få i bruk, kan det bli 1–2 uker. **Spylestrømmen** ved manifolden (0,05 l/s) fjerner det meste av dette.
- Stikkledningene rommer 0,1–0,9 m³ hver, og Nordmannsnes-ledningen 2,7 m³. Hytter som står tomme lenge bør spyle i noen minutter når de kommer (se [FDV](../fdv/drift-og-vedlikehold.md)).

## Usikkerhet

- Alle traseene bygger på Norgeskart (terrengmodell og dybdedata). På strekninger uten data (tørrfall) er det regnet med ca. 0 moh. Trykkmarginene (laveste trykk <!--v:min_A-->4,2<!--/v--> bar mot kravet på 2 bar ved dimensjonerende forbruk) tåler normale avvik godt.
- Fellesstrekningene i alternativ B og C er beregnet fra Norgeskart-traseene.
- Hvor mye vannstanden i Pollvannet varierer er ikke kjent. Hver meter lavere vannstand gir 0,1 bar mindre trykk overalt. Google Earth viste 102,2 moh. Er det riktig, får alle husene ca. 0,8 bar mer enn beregnet.

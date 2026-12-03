# Beregningsresultater

> Generert av `beregninger/hydraulikk.py` fra `beregninger/data.json`. Ikke rediger for hånd – endre data og kjør skriptet på nytt.

## Forutsetninger

- Dimensjonerende vannstand i Pollvannet: **93,9 moh.** (målt vannflate 94,4 moh. minus margin).
- Hovedledning PE100-RC SDR11 Ø90, 2738 m, innvendig Ø73,6 mm.
- Friksjon: Darcy-Weisbach/Colebrook, ruhet 0.007 mm, vann ca. 5 °C, +10 % for enkelttap.
- Inntaksfilter 1,0 m tap ved 3 l/s; manifold K=3.0; husinnføring 1,0 m tap ved 0,25 l/s.
- Trykk er oppgitt **ved husets innføring på terrengkote** (før trykkreduksjonsventil). Hver etasje opp gir ca. 0,3 bar mindre.
- Dimensjonerende samtidig forbruk: alle 12 husstander × 0,25 l/s = 3,00 l/s (svært konservativt).
- Minimum krav: 2,0 bar ved innføring.

## Traseer fra Norgeskart

Høydeprofiler eksportert fra norgeskart.no (Kartverket), NN2000. Negative høyder er dybde i sjø. "Uten data" er strekning der kartet ikke har høyde, i praksis tørrfall og fjære.

| Husstand | Lengde (m) | Slutt (moh.) | Høyeste (moh.) | Dypeste (moh.) | Uten data (m) | Kote brukt (moh.) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 173 | 8,2 | 8,2 | -5,5 | 0 | 8,2 |
| Pollholmen 6 | 386 | 10,8 | 11,1 | -3,0 | 155 | 10,8 |
| Pollholmen 8 | 548 | 7,4 | 7,4 | -2,5 | 320 | 7,4 |
| Pollkaia | 173 | 0,1 | 0,1 | -5,1 | 0 | 0,1 |
| Pollen 10 | 218 | 5,5 | 5,5 | -4,8 | 0 | 5,5 |
| Pollen 5 | 258 | 4,9 | 4,9 | -4,8 | 30 | 4,9 |
| Pollen 9 | 374 | 5,2 | 10,6 | -5,1 | 0 | 10,0 |
| Pollen 57/25 | 366 | 3,9 | 3,9 | -4,8 | 135 | 3,9 |
| Pollen 17 | 513 | 9,6 | 9,6 | -3,2 | 260 | 9,6 |
| Russehamnklubben | 716 | 20,8 | 20,8 | -4,7 | 0 | 20,8 |
| Nordmannsnes (felles) | 2066 | 9,2 | 13,4 | -31,8 | 60 | 10,0 |

- **Pollen 9:** Profilen ender på 5,2 moh. Prosjekteier har bestemt at 10 moh. skal brukes.
- **Nordmannsnes 1:** Profilen ender på 9,2 moh. (topp 13,4 m like før husene). Husene er oppgitt til ca. 10 moh.

## A – Radiell: egen ledning fra manifold til hver husstand (anbefalt)

Trykkhøyde ved manifold: statisk 93,9 m, ved dimensjonerende forbruk 69,0 m (tap i hovedledning 23,9 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 8,2 | 8,4 | 5,6 | 5,7 | 0,95 | 1,05 |
| Pollholmen 6 | 10,8 | 8,1 | 5,0 | 5,1 | 0,69 | 0,77 |
| Pollholmen 8 | 7,4 | 8,5 | 5,1 | 5,2 | 0,61 | 0,68 |
| Pollkaia | 0,1 | 9,2 | 6,4 | 6,5 | 1,03 | 1,13 |
| Pollen 10 | 5,5 | 8,7 | 5,8 | 5,9 | 0,91 | 1,00 |
| Pollen 5 | 4,9 | 8,7 | 5,8 | 5,9 | 0,86 | 0,95 |
| Pollen 9 | 10,0 | 8,2 | 5,1 | 5,2 | 0,70 | 0,78 |
| Pollen 57/25 | 3,9 | 8,8 | 5,7 | 5,8 | 0,76 | 0,84 |
| Pollen 17 | 9,6 | 8,3 | 5,0 | 5,1 | 0,62 | 0,69 |
| Russehamnklubben | 20,8 | 7,2 | 4,2 | 4,3 | 0,71 | 0,82 |
| Nordmannsnes 1 | 10,0 | 8,2 | 4,4 | 4,2 | 0,74 | 0,83 |
| Nordmannsnes 2 | 10,0 | 8,2 | 4,4 | 4,2 | 0,74 | 0,83 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,33 l/s** – begrenses av Nordmannsnes 1.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## B – Stammer: 50/63 mm fordelingsrør med avgreininger (32/40 mm) til hver husstand

> Felles strekninger er beregnet fra Norgeskart-traseene (der to traseer ligger innenfor 15 m av hverandre). Avrundet.

Trykkhøyde ved manifold: statisk 93,9 m, ved dimensjonerende forbruk 69,0 m (tap i hovedledning 23,9 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 8,2 | 8,4 | 5,6 | 5,7 | 1,01 | 1,12 |
| Pollholmen 6 | 10,8 | 8,1 | 5,3 | 5,3 | 1,01 | 1,13 |
| Pollholmen 8 | 7,4 | 8,5 | 5,4 | 5,5 | 0,80 | 0,89 |
| Pollkaia | 0,1 | 9,2 | 6,3 | 6,4 | 1,18 | 1,30 |
| Pollen 10 | 5,5 | 8,7 | 5,7 | 5,8 | 1,02 | 1,12 |
| Pollen 5 | 4,9 | 8,7 | 5,7 | 5,8 | 0,91 | 1,00 |
| Pollen 9 | 10,0 | 8,2 | 5,0 | 5,0 | 0,73 | 0,82 |
| Pollen 57/25 | 3,9 | 8,8 | 5,6 | 5,7 | 0,80 | 0,89 |
| Pollen 17 | 9,6 | 8,3 | 4,8 | 4,9 | 0,64 | 0,72 |
| Russehamnklubben | 20,8 | 7,2 | 4,3 | 4,4 | 1,00 | 1,15 |
| Nordmannsnes 1 | 10,0 | 8,2 | 4,5 | 4,3 | 0,79 | 0,89 |
| Nordmannsnes 2 | 10,0 | 8,2 | 4,5 | 4,3 | 0,79 | 0,89 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,33 l/s** – begrenses av Nordmannsnes 1.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## C – Hybrid: radiell i Pollen/Pollholmen, felles 63 mm stamme (595 m) mot Russehamnklubben/Nordmannsnes

Trykkhøyde ved manifold: statisk 93,9 m, ved dimensjonerende forbruk 69,0 m (tap i hovedledning 23,9 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 8,2 | 8,4 | 5,6 | 5,7 | 0,95 | 1,05 |
| Pollholmen 6 | 10,8 | 8,1 | 5,0 | 5,1 | 0,69 | 0,77 |
| Pollholmen 8 | 7,4 | 8,5 | 5,1 | 5,2 | 0,61 | 0,68 |
| Pollkaia | 0,1 | 9,2 | 6,4 | 6,5 | 1,03 | 1,13 |
| Pollen 10 | 5,5 | 8,7 | 5,8 | 5,9 | 0,91 | 1,00 |
| Pollen 5 | 4,9 | 8,7 | 5,8 | 5,9 | 0,86 | 0,95 |
| Pollen 9 | 10,0 | 8,2 | 5,1 | 5,2 | 0,70 | 0,78 |
| Pollen 57/25 | 3,9 | 8,8 | 5,7 | 5,8 | 0,76 | 0,84 |
| Pollen 17 | 9,6 | 8,3 | 5,0 | 5,1 | 0,62 | 0,69 |
| Russehamnklubben | 20,8 | 7,2 | 4,3 | 4,4 | 1,00 | 1,15 |
| Nordmannsnes 1 | 10,0 | 8,2 | 4,5 | 4,3 | 0,79 | 0,89 |
| Nordmannsnes 2 | 10,0 | 8,2 | 4,5 | 4,3 | 0,79 | 0,89 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,33 l/s** – begrenses av Nordmannsnes 1.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## Dimensjonsvalg per husstand (alternativ A)

Hvert hus kan velge dimensjon på egen ledning. Tabellen viser hva valget betyr for huset selv når alle andre har grunnoppsettet.

| Husstand | Lengde (m) | Dim. | Trykk ved 12 × 0,25 l/s (bar) | Maks likt forbruk med 2 bar (l/s) | Volum i egen ledning (l) | Oppholdstid ved 0,4 m³/døgn |
|---|---:|---|---:|---:|---:|---:|
| Pollholmen 2 | 173 | 32 mm | 5,6 | 0,40 | 93 | 0,2 døgn |
| Pollholmen 2 | 173 | 40 mm | 5,8 | 0,41 | 144 | 0,4 døgn |
| Pollholmen 2 | 173 | 50 mm | 5,8 | 0,41 | 226 | 0,6 døgn |
| Pollholmen 6 | 386 | 32 mm | 5,0 | 0,37 | 208 | 0,5 døgn |
| Pollholmen 6 | 386 | 40 mm | 5,4 | 0,39 | 322 | 0,8 døgn |
| Pollholmen 6 | 386 | 50 mm | 5,5 | 0,40 | 505 | 1,3 døgn |
| Pollholmen 8 | 548 | 32 mm | 5,1 | 0,36 | 295 | 0,7 døgn |
| Pollholmen 8 | 548 | 40 mm | 5,6 | 0,40 | 457 | 1,1 døgn |
| Pollholmen 8 | 548 | 50 mm | 5,8 | 0,41 | 716 | 1,8 døgn |
| Pollkaia | 173 | 32 mm | 6,4 | 0,42 | 93 | 0,2 døgn |
| Pollkaia | 173 | 40 mm | 6,6 | 0,44 | 145 | 0,4 døgn |
| Pollkaia | 173 | 50 mm | 6,6 | 0,44 | 226 | 0,6 døgn |
| Pollen 10 | 218 | 32 mm | 5,8 | 0,40 | 118 | 0,3 døgn |
| Pollen 10 | 218 | 40 mm | 6,0 | 0,42 | 182 | 0,5 døgn |
| Pollen 10 | 218 | 50 mm | 6,1 | 0,42 | 285 | 0,7 døgn |
| Pollen 5 | 258 | 32 mm | 5,8 | 0,40 | 139 | 0,3 døgn |
| Pollen 5 | 258 | 40 mm | 6,0 | 0,42 | 215 | 0,5 døgn |
| Pollen 5 | 258 | 50 mm | 6,1 | 0,42 | 337 | 0,8 døgn |
| Pollen 9 | 374 | 32 mm | 5,1 | 0,37 | 202 | 0,5 døgn |
| Pollen 9 | 374 | 40 mm | 5,5 | 0,39 | 313 | 0,8 døgn |
| Pollen 9 | 374 | 50 mm | 5,6 | 0,41 | 489 | 1,2 døgn |
| Pollen 57/25 | 366 | 32 mm | 5,7 | 0,39 | 197 | 0,5 døgn |
| Pollen 57/25 | 366 | 40 mm | 6,1 | 0,42 | 305 | 0,8 døgn |
| Pollen 57/25 | 366 | 50 mm | 6,2 | 0,43 | 479 | 1,2 døgn |
| Pollen 17 | 513 | 32 mm | 5,0 | 0,36 | 277 | 0,7 døgn |
| Pollen 17 | 513 | 40 mm | 5,5 | 0,39 | 428 | 1,1 døgn |
| Pollen 17 | 513 | 50 mm | 5,6 | 0,40 | 671 | 1,7 døgn |
| Russehamnklubben | 716 | 32 mm | 3,6 | 0,31 | 386 | 1,0 døgn |
| Russehamnklubben | 716 | 40 mm | 4,2 | 0,34 | 598 | 1,5 døgn |
| Russehamnklubben | 716 | 50 mm | 4,5 | 0,36 | 936 | 2,3 døgn |
| Nordmannsnes (felles, 2 hus) | 2036 | 40 mm | 2,0 | 0,25 | 1699 | 2,1 døgn |
| Nordmannsnes (felles, 2 hus) | 2036 | 50 mm | 4,4 | 0,33 | 2662 | 3,3 døgn |
| Nordmannsnes (felles, 2 hus) | 2036 | 63 mm | 5,2 | 0,38 | 4225 | 5,3 døgn |

## To beredskapsuttak samtidig

- Alternativ A: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,65 l/s hver ved 3 bar**, 0,73 l/s hver ved 2 bar.
- Alternativ B: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,67 l/s hver ved 3 bar**, 0,75 l/s hver ved 2 bar.
- Alternativ C: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,65 l/s hver ved 3 bar**, 0,73 l/s hver ved 2 bar.

## Tap i hovedledningen som funksjon av samlet forbruk

| Samlet forbruk (l/s) | Hastighet (m/s) | Tap hovedledning + filter (m) | Trykkhøyde ved manifold (m) |
|---:|---:|---:|---:|
| 0,0 | 0,00 | 0,0 | 93,9 |
| 0,5 | 0,12 | 1,1 | 92,8 |
| 1,0 | 0,24 | 3,6 | 90,3 |
| 1,5 | 0,35 | 7,3 | 86,6 |
| 2,0 | 0,47 | 12,1 | 81,8 |
| 3,0 | 0,71 | 24,9 | 69,0 |
| 4,0 | 0,94 | 41,7 | 52,2 |
| 5,0 | 1,18 | 62,3 | 31,6 |
| 6,0 | 1,41 | 86,6 | 7,3 |

## Rørmengder per alternativ (meter)

| Alternativ | Ø90 | Ø63 | Ø50 | Ø40 | Ø32 | Sum |
|---|---:|---:|---:|---:|---:|---:|
| A | 2738 | 0 | 2036 | 716 | 3069 | 8559 |
| B | 2738 | 595 | 1786 | 226 | 1974 | 7319 |
| C | 2738 | 595 | 1441 | 121 | 3069 | 7964 |

Tillegg for slakk ved manifold (løfting), landtak og kapp: regn 5–10 % ekstra ved bestilling.

## Vannvolum og oppholdstid

- Hovedledningen rommer **11,7 m³**. Ved 12 husstander × 0,4 m³/døgn (4,8 m³/døgn) er oppholdstiden ca. **2,4 døgn**; med bare 3 husstander i bruk (vinter) ca. 9,7 døgn.
- En permanent spylestrøm på 0,05 l/s ved manifolden (4,3 m³/døgn) halverer oppholdstiden i hovedledningen og holder vannet i bevegelse om vinteren.

## Trykkstøt (Joukowsky, momentan stenging)

- 32 mm stikkledning, 0,5 l/s: Δh ≈ 31 m (3,0 bar), bølgehastighet a ≈ 325 m/s.
- 32 mm stikkledning, 1,0 l/s (beredskapsuttak): Δh ≈ 61 m (6,0 bar), bølgehastighet a ≈ 325 m/s.
- hovedledning, 3 l/s: Δh ≈ 23 m (2,3 bar), bølgehastighet a ≈ 325 m/s.
- Dypeste punkt i nettet: -52,8 moh. (hovedledningen). Innvendig overtrykk der er ca. 14,4 bar, men sjøen presser utenfra med ca. 5,3 bar. Røret belastes derfor med ca. 9,1 bar netto, som er godt innenfor PN16.
- Statisk innvendig trykk ved manifolden (-2,5 moh.): ca. 9,5 bar. Med langsom stenging (> 5–10 s) blir trykkstøtet en brøkdel av verdiene over. Hurtigstengende ventiler (magnetventiler, kvartomdreining smekket igjen) på beredskapsuttaket kan gi trykk over PN16 og skal unngås.


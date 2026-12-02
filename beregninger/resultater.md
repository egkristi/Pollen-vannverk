# Beregningsresultater

> Generert av `beregninger/hydraulikk.py` fra `beregninger/data.json`. Ikke rediger for hånd – endre data og kjør skriptet på nytt.

## Forutsetninger

- Dimensjonerende vannstand i Pollvannet: **101,7 moh.** (målt vannflate 102,2 moh. minus margin).
- Hovedledning PE100-RC SDR11 Ø90, 2653 m, innvendig Ø73,6 mm.
- Friksjon: Darcy-Weisbach/Colebrook, ruhet 0.007 mm, vann ca. 5 °C, +10 % for enkelttap.
- Inntaksfilter 1,0 m tap ved 3 l/s; manifold K=3.0; husinnføring 1,0 m tap ved 0,25 l/s.
- Trykk er oppgitt **ved husets innføring på terrengkote** (før trykkreduksjonsventil). Hver etasje opp gir ca. 0,3 bar mindre.
- Dimensjonerende samtidig forbruk: alle 12 husstander × 0,25 l/s = 3,00 l/s (svært konservativt).
- Minimum krav: 2,0 bar ved innføring.

## A – Radiell: egen ledning fra manifold til hver husstand (anbefalt)

Trykkhøyde ved manifold: statisk 101,7 m, ved dimensjonerende forbruk 77,5 m (tap i hovedledning 23,2 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 3,9 | 9,6 | 6,8 | 6,9 | 1,06 | 1,15 |
| Pollholmen 6 | 5,8 | 9,4 | 6,3 | 6,4 | 0,76 | 0,83 |
| Pollholmen 8 | 2,5 | 9,7 | 6,4 | 6,5 | 0,69 | 0,75 |
| Pollkaia | 1,1 | 9,9 | 7,1 | 7,2 | 1,11 | 1,20 |
| Pollen 10 | 5,2 | 9,5 | 6,7 | 6,8 | 0,97 | 1,06 |
| Pollen 5 | 2,8 | 9,7 | 6,7 | 6,8 | 0,87 | 0,95 |
| Pollen 9 | 17,0 | 8,3 | 5,2 | 5,1 | 0,70 | 0,77 |
| Pollen 57/25 | 7,8 | 9,2 | 6,1 | 6,2 | 0,75 | 0,82 |
| Pollen 17 | 12,4 | 8,8 | 5,5 | 5,6 | 0,63 | 0,70 |
| Russehamnklubben | 19,9 | 8,0 | 5,1 | 5,2 | 0,78 | 0,87 |
| Nordmannsnes 1 | 10,0 | 9,0 | 5,2 | 4,7 | 0,80 | 0,89 |
| Nordmannsnes 2 | 10,0 | 9,0 | 5,2 | 4,7 | 0,80 | 0,89 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,35 l/s** – begrenses av Nordmannsnes 1.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## B – Stammer: 50/63 mm fordelingsrør med avgreininger (32/40 mm) til hver husstand

> Stammelengder er anslått (vest/øst 150 m, nord 600 m) og må måles før valg.

Trykkhøyde ved manifold: statisk 101,7 m, ved dimensjonerende forbruk 77,5 m (tap i hovedledning 23,2 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 3,9 | 9,6 | 6,9 | 7,0 | 1,41 | 1,54 |
| Pollholmen 6 | 5,8 | 9,4 | 6,3 | 6,4 | 0,88 | 0,97 |
| Pollholmen 8 | 2,5 | 9,7 | 6,5 | 6,6 | 0,77 | 0,84 |
| Pollkaia | 1,1 | 9,9 | 6,7 | 6,8 | 1,46 | 1,59 |
| Pollen 10 | 5,2 | 9,5 | 6,2 | 6,3 | 1,21 | 1,32 |
| Pollen 5 | 2,8 | 9,7 | 6,3 | 6,4 | 1,02 | 1,11 |
| Pollen 9 | 17,0 | 8,3 | 4,8 | 4,7 | 0,79 | 0,88 |
| Pollen 57/25 | 7,8 | 9,2 | 5,7 | 5,8 | 0,85 | 0,93 |
| Pollen 17 | 12,4 | 8,8 | 5,0 | 5,1 | 0,70 | 0,77 |
| Russehamnklubben | 19,9 | 8,0 | 5,2 | 5,3 | 1,07 | 1,20 |
| Nordmannsnes 1 | 10,0 | 9,0 | 5,3 | 4,8 | 0,86 | 0,95 |
| Nordmannsnes 2 | 10,0 | 9,0 | 5,3 | 4,8 | 0,86 | 0,95 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,35 l/s** – begrenses av Pollen 9.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## C – Hybrid: radiell i Pollen/Pollholmen, felles 63 mm stamme mot Russehamnklubben/Nordmannsnes

Trykkhøyde ved manifold: statisk 101,7 m, ved dimensjonerende forbruk 77,5 m (tap i hovedledning 23,2 m).

| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |
|---|---:|---:|---:|---:|---:|---:|
| Pollholmen 2 | 3,9 | 9,6 | 6,8 | 6,9 | 1,06 | 1,15 |
| Pollholmen 6 | 5,8 | 9,4 | 6,3 | 6,4 | 0,76 | 0,83 |
| Pollholmen 8 | 2,5 | 9,7 | 6,4 | 6,5 | 0,69 | 0,75 |
| Pollkaia | 1,1 | 9,9 | 7,1 | 7,2 | 1,11 | 1,20 |
| Pollen 10 | 5,2 | 9,5 | 6,7 | 6,8 | 0,97 | 1,06 |
| Pollen 5 | 2,8 | 9,7 | 6,7 | 6,8 | 0,87 | 0,95 |
| Pollen 9 | 17,0 | 8,3 | 5,2 | 5,1 | 0,70 | 0,77 |
| Pollen 57/25 | 7,8 | 9,2 | 6,1 | 6,2 | 0,75 | 0,82 |
| Pollen 17 | 12,4 | 8,8 | 5,5 | 5,6 | 0,63 | 0,70 |
| Russehamnklubben | 19,9 | 8,0 | 5,2 | 5,3 | 1,07 | 1,20 |
| Nordmannsnes 1 | 10,0 | 9,0 | 5,3 | 4,8 | 0,86 | 0,95 |
| Nordmannsnes 2 | 10,0 | 9,0 | 5,3 | 4,8 | 0,86 | 0,95 |

**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: 0,36 l/s** – begrenses av Nordmannsnes 1.

Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.

## Dimensjonsvalg per husstand (alternativ A)

Hvert hus kan velge dimensjon på egen ledning. Tabellen viser hva valget betyr for huset selv når alle andre har grunnoppsettet.

| Husstand | Lengde (m) | Dim. | Trykk ved 12 × 0,25 l/s (bar) | Maks likt forbruk med 2 bar (l/s) | Volum i egen ledning (l) | Oppholdstid ved 0,4 m³/døgn |
|---|---:|---|---:|---:|---:|---:|
| Pollholmen 2 | 181 | 32 mm | 6,8 | 0,44 | 97 | 0,2 døgn |
| Pollholmen 2 | 181 | 40 mm | 7,0 | 0,46 | 151 | 0,4 døgn |
| Pollholmen 2 | 181 | 50 mm | 7,1 | 0,46 | 236 | 0,6 døgn |
| Pollholmen 6 | 416 | 32 mm | 6,3 | 0,41 | 224 | 0,6 døgn |
| Pollholmen 6 | 416 | 40 mm | 6,7 | 0,44 | 347 | 0,9 døgn |
| Pollholmen 6 | 416 | 50 mm | 6,9 | 0,45 | 544 | 1,4 døgn |
| Pollholmen 8 | 561 | 32 mm | 6,4 | 0,40 | 302 | 0,8 døgn |
| Pollholmen 8 | 561 | 40 mm | 7,0 | 0,44 | 468 | 1,2 døgn |
| Pollholmen 8 | 561 | 50 mm | 7,2 | 0,46 | 733 | 1,8 døgn |
| Pollkaia | 170 | 32 mm | 7,1 | 0,45 | 92 | 0,2 døgn |
| Pollkaia | 170 | 40 mm | 7,3 | 0,47 | 142 | 0,4 døgn |
| Pollkaia | 170 | 50 mm | 7,4 | 0,47 | 222 | 0,6 døgn |
| Pollen 10 | 226 | 32 mm | 6,7 | 0,43 | 122 | 0,3 døgn |
| Pollen 10 | 226 | 40 mm | 6,9 | 0,45 | 189 | 0,5 døgn |
| Pollen 10 | 226 | 50 mm | 7,0 | 0,46 | 295 | 0,7 døgn |
| Pollen 5 | 324 | 32 mm | 6,7 | 0,43 | 175 | 0,4 døgn |
| Pollen 5 | 324 | 40 mm | 7,1 | 0,45 | 270 | 0,7 døgn |
| Pollen 5 | 324 | 50 mm | 7,2 | 0,46 | 423 | 1,1 døgn |
| Pollen 9 | 396 | 32 mm | 5,2 | 0,37 | 214 | 0,5 døgn |
| Pollen 9 | 396 | 40 mm | 5,6 | 0,40 | 331 | 0,8 døgn |
| Pollen 9 | 396 | 50 mm | 5,8 | 0,41 | 518 | 1,3 døgn |
| Pollen 57/25 | 419 | 32 mm | 6,1 | 0,40 | 226 | 0,6 døgn |
| Pollen 57/25 | 419 | 40 mm | 6,5 | 0,43 | 350 | 0,9 døgn |
| Pollen 57/25 | 419 | 50 mm | 6,7 | 0,45 | 548 | 1,4 døgn |
| Pollen 17 | 550 | 32 mm | 5,5 | 0,37 | 296 | 0,7 døgn |
| Pollen 17 | 550 | 40 mm | 6,0 | 0,41 | 459 | 1,1 døgn |
| Pollen 17 | 550 | 50 mm | 6,2 | 0,43 | 719 | 1,8 døgn |
| Russehamnklubben | 782 | 32 mm | 4,4 | 0,33 | 421 | 1,1 døgn |
| Russehamnklubben | 782 | 40 mm | 5,1 | 0,38 | 652 | 1,6 døgn |
| Russehamnklubben | 782 | 50 mm | 5,4 | 0,40 | 1022 | 2,6 døgn |
| Nordmannsnes (felles, 2 hus) | 2080 | 40 mm | 2,8 | 0,27 | 1736 | 2,2 døgn |
| Nordmannsnes (felles, 2 hus) | 2080 | 50 mm | 5,2 | 0,35 | 2719 | 3,4 døgn |
| Nordmannsnes (felles, 2 hus) | 2080 | 63 mm | 6,1 | 0,41 | 4315 | 5,4 døgn |

## To beredskapsuttak samtidig

- Alternativ A: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,65 l/s hver ved 3 bar**, 0,72 l/s hver ved 2 bar.
- Alternativ B: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,72 l/s hver ved 3 bar**, 0,81 l/s hver ved 2 bar.
- Alternativ C: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: **0,65 l/s hver ved 3 bar**, 0,72 l/s hver ved 2 bar.

## Tap i hovedledningen som funksjon av samlet forbruk

| Samlet forbruk (l/s) | Hastighet (m/s) | Tap hovedledning + filter (m) | Trykkhøyde ved manifold (m) |
|---:|---:|---:|---:|
| 0,0 | 0,00 | 0,0 | 101,7 |
| 0,5 | 0,12 | 1,0 | 100,7 |
| 1,0 | 0,24 | 3,5 | 98,2 |
| 1,5 | 0,35 | 7,1 | 94,6 |
| 2,0 | 0,47 | 11,7 | 90,0 |
| 3,0 | 0,71 | 24,2 | 77,5 |
| 4,0 | 0,94 | 40,5 | 61,2 |
| 5,0 | 1,18 | 60,5 | 41,2 |
| 6,0 | 1,41 | 84,0 | 17,7 |

## Rørmengder per alternativ (meter)

| Alternativ | Ø90 | Ø63 | Ø50 | Ø40 | Ø32 | Sum |
|---|---:|---:|---:|---:|---:|---:|
| A | 2653 | 0 | 2080 | 782 | 3302 | 8816 |
| B | 2653 | 600 | 1780 | 182 | 1952 | 7166 |
| C | 2653 | 600 | 1480 | 182 | 3302 | 8216 |

Tillegg for slakk ved manifold (løfting), landtak og kapp: regn 5–10 % ekstra ved bestilling.

## Vannvolum og oppholdstid

- Hovedledningen rommer **11,3 m³**. Ved 12 husstander × 0,4 m³/døgn (4,8 m³/døgn) er oppholdstiden ca. **2,4 døgn**; med bare 3 husstander i bruk (vinter) ca. 9,4 døgn.
- En permanent spylestrøm på 0,05 l/s ved manifolden (4,3 m³/døgn) halverer oppholdstiden i hovedledningen og holder vannet i bevegelse om vinteren.

## Trykkstøt (Joukowsky, momentan stenging)

- 32 mm stikkledning, 0,5 l/s: Δh ≈ 31 m (3,0 bar), bølgehastighet a ≈ 325 m/s.
- 32 mm stikkledning, 1,0 l/s (beredskapsuttak): Δh ≈ 61 m (6,0 bar), bølgehastighet a ≈ 325 m/s.
- hovedledning, 3 l/s: Δh ≈ 23 m (2,3 bar), bølgehastighet a ≈ 325 m/s.
- Høyeste statiske innvendige trykk (ved manifold, -4,0 moh.): ca. 10,4 bar. Med langsom stenging (> 5–10 s) blir trykkstøtet en brøkdel av verdiene over. Hurtigstengende ventiler (magnetventiler, kvartomdreining smekket igjen) på beredskapsuttaket kan gi trykk over PN16 og skal unngås.


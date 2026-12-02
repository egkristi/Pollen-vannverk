# 03 Alternativer

Det er vurdert tre måter å fordele vannet fra manifolden på. Hydraulisk fungerer alle tre godt. Det som skiller dem, er drift, feilsøking, risiko og hvor mye rør som trengs.

## A – Radiell: egen ledning til hver husstand (anbefalt)

```mermaid
flowchart LR
  M{{Manifold}} --> P2[Pollholmen 2 · Ø32]
  M --> P6[Pollholmen 6 · Ø32]
  M --> P8[Pollholmen 8 · Ø32]
  M --> PK[Pollkaia · Ø32]
  M --> P10[Pollen 10 · Ø32]
  M --> P5[Pollen 5 · Ø32]
  M --> P9[Pollen 9 · Ø32]
  M --> P57[Pollen 57/25 · Ø32]
  M --> P17[Pollen 17 · Ø32]
  M --> RHK[Russehamnklubben · Ø40]
  M --> NN((Ø50 2 080 m)) --> NN1[Nordmannsnes 1]
  NN --> NN2[Nordmannsnes 2]
```

**Fordeler**
- **Alle skjøter og ventiler sitter samlet i manifolden**, som kan løftes. Det blir ingen avgreininger under vann eller i bakken uten tilgang, og det passer godt når det ikke skal være kummer.
- Hver husstand kan stenges av for seg uten at noen andre merkes. Lekkasjer finnes ved å stenge én og én ventil og se på vannmåleren.
- Husstandene påvirker hverandre bare gjennom hovedledningen. Når én bruker beredskapsuttaket, merker de andre lite.
- Hvert hus kan selv velge dimensjon, og eier og bekoster sin egen ledning. Ansvaret blir enkelt og tydelig.
- Når én ledning skades, for eksempel av et anker, rammer det bare ett hus.

**Ulemper**
- Det blir mest rør (3,3 km Ø32 + 0,8 km Ø40 + 2,1 km Ø50) og flest parallelle ledninger i sjøen.
- Mer vann står i rørene. Det merkes særlig i lange Ø50-ledninger.
- Manifolden får mange utløp og må løftes og betjenes med omtanke.

## B – Stammer: fordelingsrør med avgreininger

```mermaid
flowchart LR
  M{{Manifold}} --> V[Stamme vest Ø50 ~150 m]
  V --> P2[Pollholmen 2] & P6[Pollholmen 6] & P8[Pollholmen 8]
  M --> O[Stamme øst Ø50 ~150 m]
  O --> PK[Pollkaia] & P10[Pollen 10] & P5[Pollen 5] & P9[Pollen 9] & P57[Pollen 57/25] & P17[Pollen 17]
  M --> N[Stamme nord Ø63 ~600 m]
  N --> RHK[Russehamnklubben Ø40]
  N --> NN[Ø50 ~1 480 m] --> NN1[Nordmannsnes 1] & NN2[Nordmannsnes 2]
```

Avgreiningene til husene er Ø32. Stammelengdene er **anslått** og må måles.

**Fordeler**
- Ca. 1,6 km mindre rør enn A (7,2 km mot 8,8 km totalt), og færre parallelle ledninger i sjøen.
- Mindre vann står i rørene.
- Gir litt mer vann på beredskapsuttaket nær stammene, fordi stammen er grov.

**Ulemper**
- **Avgreiningene (T-stykker) havner under vann eller i bakken uten tilgang**, med mindre det bygges kummer eller flere løftbare manifolder. En lekkasje i en avgreining er vanskelig å finne og å reparere.
- En skade på en stamme rammer alle husene på den.
- Husstander på samme stamme påvirker hverandre mer: Pollen 9 får ca. 0,4 bar mindre trykk enn i A ved dimensjonerende forbruk.
- Felles eierskap til stammene gir mer kompliserte avtaler.

## C – Hybrid: radiell i Pollen, felles stamme mot nord

Pollen og Pollholmen kobles som i A. Russehamnklubben og Nordmannsnes deler en Ø63-stamme (ca. 600 m) fram til der traseene skiller lag.

**Vurdering:** C sparer ca. 600 m rør der traseene uansett går sammen, og gir Russehamnklubben litt mer vann på beredskapsuttaket (1,07 mot 0,78 l/s). Til gjengjeld trengs en avgreining med stengeventil. Den bør stå på land med frostfri spindelventil (gatekappe) heller enn i sjøen. Begge traseene starter i sjøen ved manifolden og følger hverandre langs kysten. Hvor de skilles, må måles (se [09](09-avklaringer-og-beslutninger.md)).

## Sammenligning

| | A Radiell | B Stammer | C Hybrid |
|---|---|---|---|
| Laveste trykk ved 12 × 0,25 l/s | 5,1 bar | 4,8 bar | 5,2 bar |
| Maks likt forbruk med ≥ 2 bar | 0,35 l/s | 0,35 l/s | 0,36 l/s |
| Rør totalt (inkl. hovedledning) | 8 816 m | 7 166 m | 8 216 m |
| Skjøter/avgreininger uten tilgang | Ingen | 3 stammer, 11+ T-stykker | 1 avgreining |
| Én skade rammer | 1 hus | Opptil 6 hus | 1–3 hus |
| Feilsøking | Enkel (én ventil om gangen) | Vanskelig | Enkel/middels |
| Eierskap/ansvar | Enkelt | Mer komplisert | Middels |
| Anbefaling | **Anbefalt** | Bare hvis rørmengden må ned | Vurderes for Russehamnklubben/Nordmannsnes |

![Kapasitet per alternativ](../figurer/kapasitet-alternativer.svg)

## Valg av dimensjon per husstand (A)

| Husstand | Anbefalt | Kommentar |
|---|---|---|
| Pollholmen 2, Pollkaia, Pollen 10 | Ø32 | Korte ledninger. Ø40/Ø50 gir nesten ingenting ekstra. |
| Pollholmen 6, Pollholmen 8, Pollen 5, Pollen 57/25 | Ø32 | Ø40 gir 0,3–0,6 bar ekstra hvis huset ønsker mer beredskapsvann. |
| Pollen 9, Pollen 17 | Ø32 (Ø40 valgfritt) | Høyest av de grønne. Ø40 gir ca. 0,4–0,5 bar ekstra. |
| Russehamnklubben | **Ø40** | Med Ø32 blir det 4,4 bar ved dimensjonerende forbruk. Ø40 gir 5,1 bar. |
| Nordmannsnes (felles) | **Ø50** | Med Ø40 blir det bare 2,8 bar. Ø63 bare om det kan komme flere hus der. |

Ø50 til en enkelt husstand anbefales ikke på de korte ledningene, fordi vannet blir stående opptil 2 døgn uten at det gir merkbart mer kapasitet.

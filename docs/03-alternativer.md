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
  M --> NN((Ø50 2 036 m)) --> NN1[Nordmannsnes 1]
  NN --> NN2[Nordmannsnes 2]
```

**Fordeler**
- **Alle skjøter og ventiler sitter samlet i manifolden**, som kan løftes. Det blir ingen avgreininger under vann eller i bakken uten tilgang, og det passer godt når det ikke skal være kummer.
- Hver husstand kan stenges av for seg uten at noen andre merkes. Lekkasjer finnes ved å stenge én og én ventil og se på vannmåleren.
- Husstandene påvirker hverandre bare gjennom hovedledningen. Når én bruker beredskapsuttaket, merker de andre lite.
- Hvert hus kan selv velge dimensjon, og eier og bekoster sin egen ledning. Ansvaret blir enkelt og tydelig.
- Når én ledning skades, for eksempel av et anker, rammer det bare ett hus.

**Ulemper**
- Det blir mest rør (<!--v:ror_A_32-->3 069<!--/v--> m Ø32 + <!--v:ror_A_40-->716<!--/v--> m Ø40 + <!--v:ror_A_50-->2 036<!--/v--> m Ø50) og flest parallelle ledninger i sjøen.
- Mer vann står i rørene. Det merkes særlig i lange Ø50-ledninger.
- Manifolden får mange utløp og må løftes og betjenes med omtanke.

## B – Stammer: fordelingsrør med avgreininger

```mermaid
flowchart LR
  M{{Manifold}} --> V[Vest Ø50 35 m]
  V --> P2[Pollholmen 2 · Ø32 138 m]
  V --> V68[Ø50 270 m] --> P6[Pollholmen 6 · Ø32 81 m] & P8[Pollholmen 8 · Ø32 243 m]
  M --> O[Øst Ø50 40 m]
  O --> O1[Ø40 60 m] --> PK[Pollkaia · Ø32 73 m] & P10[Pollen 10 · Ø32 118 m]
  O --> O2[Ø40 35 m] --> P57[Pollen 57/25 · Ø32 291 m] & P17[Pollen 17 · Ø32 438 m]
  O --> O3[Ø40 10 m] --> P5[Pollen 5 · Ø32 208 m] & P9[Pollen 9 · Ø32 324 m]
  M --> N[Nord Ø63 595 m]
  N --> RHK[Russehamnklubben · Ø40 121 m]
  N --> NN[Ø50 1 441 m] --> NN1[Nordmannsnes 1] & NN2[Nordmannsnes 2]
```

Fellesstrekningene er beregnet fra Norgeskart-traseene, regnet som strekninger der to traseer ligger innenfor 15 m av hverandre. Det betyr at husene i Pollen bare deler 35–100 m før traseene sprer seg. Den eneste lange fellesstrekningen er mot nord (595 m), pluss Pollholmen 6 og 8 (305 m).

**Fordeler**
- Ca. <!--v:ror_spart_B-->1,2<!--/v--> km mindre rør enn A, og færre parallelle ledninger i sjøen.
- Mindre vann står i rørene.
- Gir litt mer vann på beredskapsuttaket nær stammene, fordi stammen er grov.

**Ulemper**
- **Avgreiningene (T-stykker) havner under vann eller i bakken uten tilgang**, med mindre det bygges kummer eller flere løftbare manifolder. En lekkasje i en avgreining er vanskelig å finne og å reparere.
- En skade på en stamme rammer alle husene på den.
- Husstander på samme stamme påvirker hverandre mer: Pollen 9 får ca. <!--v:P9_diff_B-->0,1<!--/v--> bar mindre trykk enn i A ved dimensjonerende forbruk.
- Felles eierskap til stammene gir mer kompliserte avtaler.

## C – Hybrid: radiell i Pollen, felles stamme mot nord

Pollen og Pollholmen kobles som i A. Russehamnklubben og Nordmannsnes deler en Ø63-stamme på **595 m** (målt fra Norgeskart-traseene) fram til der traseene skiller lag, rett utenfor Russehamnklubben på ca. 4,7 m dybde.

**Vurdering:** C sparer ca. <!--v:ror_spart_C-->595<!--/v--> m rør der traseene uansett går sammen, og gir Russehamnklubben mer vann på beredskapsuttaket (<!--v:ber_RHK_C-->1,00<!--/v--> mot <!--v:ber_RHK_A-->0,71<!--/v--> l/s). Til gjengjeld trengs en avgreining under vann på ca. 4,7 m dybde. Den kan lages som en liten, løftbar manifold nr. 2 med to ventiler og egen bøye. Alternativt kan Nordmannsnes-ledningen legges innom land på Russehamnklubben, slik at avgreiningen står på land med frostfri spindelventil.

## Sammenligning

<!-- BEGIN auto:sammenligning -->
| | A Radiell | B Stammer | C Hybrid |
|---|---|---|---|
| Laveste trykk ved 12 × 0,25 l/s | 4,2 bar | 4,3 bar | 4,3 bar |
| Maks likt forbruk med ≥ 2 bar | 0,33 l/s | 0,33 l/s | 0,33 l/s |
| Rør totalt (inkl. hovedledning) | 8 559 m | 7 319 m | 7 964 m |
| Skjøter/avgreininger uten tilgang | Ingen | 3 stammer, 7 avgreininger | 1 avgreining (eller manifold nr. 2) |
| Én skade rammer | 1 hus | Opptil 6 hus | 1–3 hus |
| Feilsøking | Enkel (én ventil om gangen) | Vanskelig | Enkel/middels |
| Eierskap/ansvar | Enkelt | Mer komplisert | Middels |
| Anbefaling | **Anbefalt** | Bare hvis rørmengden må ned | Vurderes for Russehamnklubben/Nordmannsnes |
<!-- END auto:sammenligning -->

![Kapasitet per alternativ](../figurer/kapasitet-alternativer.svg)

## Valg av dimensjon per husstand (A)

| Husstand | Anbefalt | Kommentar |
|---|---|---|
| Pollholmen 2, Pollkaia, Pollen 10 | Ø32 | Korte ledninger. Ø40/Ø50 gir nesten ingenting ekstra. |
| Pollholmen 8, Pollen 5, Pollen 57/25 | Ø32 | Ø40 gir 0,3–0,5 bar ekstra hvis huset ønsker mer beredskapsvann. |
| Pollen 9, Pollen 17, Pollholmen 6 | Ø32 (Ø40 valgfritt) | Høyest eller lengst av de grønne. Ø40 gir ca. 0,3–0,5 bar ekstra. |
| Russehamnklubben | **Ø40** | Med Ø32 blir det <!--v:RHK_32-->3,6<!--/v--> bar ved dimensjonerende forbruk. Ø40 gir <!--v:RHK_40-->4,2<!--/v--> bar. |
| Nordmannsnes (felles) | **Ø50** | Med Ø40 blir det bare <!--v:NN_40-->2,0<!--/v--> bar, mot <!--v:NN_50-->4,4<!--/v--> bar med Ø50. Ø63 bare om det kan komme flere hus der. |

Ø50 til en enkelt husstand anbefales ikke på de korte ledningene, fordi vannet blir stående opptil 2 døgn uten at det gir merkbart mer kapasitet.

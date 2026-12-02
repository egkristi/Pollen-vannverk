# 07 Prosjektplan

Planen har ingen datoer, siden de ikke er kjent ennå. Rekkefølgen, avhengighetene og beslutningspunktene (B0–B5) er det som styrer framdriften. **Sesong:** Arbeid i sjø og på land bør gjøres i den isfrie perioden. Grøfting i den bratte landdelen gjøres best på tint mark.

```mermaid
flowchart TD
  F0[Fase 0<br/>Initiering og organisering] --> B0{B0<br/>Gå videre?}
  B0 --> F1[Fase 1<br/>Forprosjekt og befaring]
  F1 --> B1{B1<br/>Valg av alternativ<br/>og dimensjoner}
  B1 --> F2[Fase 2<br/>Avtaler og myndigheter]
  F2 --> B2{B2<br/>Tillatelser på plass}
  B2 --> F3[Fase 3<br/>Detaljprosjektering]
  F3 --> B3{B3<br/>Byggebeslutning<br/>og finansiering}
  B3 --> F4[Fase 4<br/>Innkjøp og logistikk]
  F4 --> F5[Fase 5<br/>Bygging]
  F5 --> F6[Fase 6<br/>Prøving, desinfeksjon,<br/>vannprøver]
  F6 --> B4{B4<br/>Godkjent<br/>for bruk}
  B4 --> F7[Fase 7<br/>Overlevering og FDV]
  F7 --> B5{B5<br/>Ordinær drift}
```

## Fase 0 – Initiering og organisering

| Aktivitet | Leveranse |
|---|---|
| Kartlegge interessen fra alle 12 husstander og mulige framtidige tilknytninger | Liste over deltakere (holdes utenfor repoet) |
| Velge organisasjonsform og stifte vannlag | Vedtekter, stiftelsesprotokoll, Brønnøysund (se [organisering](../organisering/README.md)) |
| Utpeke vannverkseier/kontaktperson og prosjektleder | Rolleliste |
| Avtale grunnprinsipper for kostnadsfordeling | Vedtak i stiftelsesmøtet |
| **B0:** Er det nok oppslutning til å gå videre? | Vedtak |

## Fase 1 – Forprosjekt og befaring

| Aktivitet | Leveranse |
|---|---|
| Befaring ved Pollvannet: inntaksdybde, istykkelse, variasjon i vannstand, utløpsterskel, adkomst | Befaringsnotat med bilder (egne bilder) |
| Råvannsprøve: E. coli, koliforme, kimtall, farge, turbiditet, pH, ledningsevne, UV-transmittans, jern, mangan | Analyserapport. Grunnlag for valg av UV og filter. |
| Dybdelodding av sjøtraseen og ved manifoldplassen. Måle tidevann og strøm. | Dybdeprofil og valg av manifoldplass |
| Innmåling (GNSS) av traseer på land og landtak, eller bedre høydedata (laser, høydedata.no) | Traseer som GeoJSON/SOSI, profiler |
| Frost og grunn langs landdelen: løsmasse eller fjell, overdekning | Valg av frostsikring per strekning |
| Oppdatere `beregninger/data.json` og kjøre beregningene på nytt | Oppdaterte resultater |
| Avklare de åpne spørsmålene i [09](09-avklaringer-og-beslutninger.md) | Oppdatert beslutningslogg |
| Innhente budsjettpriser fra rørleverandør og entreprenør/dykker | Kostnadsoverslag |
| **B1:** Velge alternativ (A/B/C), dimensjon per hus, spylestrøm og lufting for Nordmannsnes | Vedtak |

## Fase 2 – Avtaler og myndigheter

| Aktivitet | Leveranse |
|---|---|
| Forhåndskonferanse med Alta kommune: plan, byggesak, VA | Referat |
| Avklare havnemyndighet (kommune/Kystverket) og søke etter havne- og farvannsloven § 14 | Tillatelse |
| Søke byggetillatelse (pbl § 20-1) med ansvarlige foretak | Tillatelse |
| Avklare kulturminner med fylkeskommunen, Sametinget og museum | Uttalelse |
| Avtaler med grunneiere for inntak, trasé og fortøyning, og tinglysing | Signerte og tinglyste avtaler |
| Tilknytningsavtaler med hver husstand | Signerte avtaler |
| **Registrering hos Mattilsynet** (før byggestart) | Kvittering |
| Nabovarsel | Dokumentasjon |
| **B2:** Er alle tillatelser og avtaler på plass? | Vedtak |

## Fase 3 – Detaljprosjektering

- Endelig trasé, lengder og dimensjoner, med lengdeprofil og tegninger.
- Inntak: forankring, oppdrift, silkurv, filter og hvordan inntaket løftes.
- Manifold: konstruksjon, oppdrift, fortøyning, løfteprosedyre og slakk i ledningene.
- Lodd og stabilitet for sjøledningen, og beskyttelse ved landtak.
- Frostsikring av landdelen av hovedledningen og ved hvert hus.
- Lufteventil og høybrekk (Nordmannsnes, Pollen 9).
- Standard husinstallasjon og produktvalg (trykkreduksjonsventil, UV, tilbakestrømningssikring).
- Prøve- og idriftsettingsplan.
- SHA-plan med dykking, båt, bratt terreng og løft.
- **B3:** Byggebeslutning med endelig budsjett og finansiering.

## Fase 4 – Innkjøp og logistikk

- Rør i kveil og stenger: leveres med båt eller lastebil til samlingsplass, med lagring beskyttet mot UV-lys.
- Manifold, inntak og lodd (prefabrikkeres).
- Leie av sveiseutstyr, båt, dykkere og gravemaskin.

## Fase 5 – Bygging (anbefalt rekkefølge)

1. Lage riggplass og legge ut lodd.
2. Sveise sammen hovedledningen på land i lange strenger, montere lodd og slepe den ut og senke den. Fylle den med vann kontrollert fra én ende og la luften gå ut i den andre.
3. Legge landdelen av hovedledningen fra utløpsterskelen og ned til sjøen, med grøft, forankring og frostsikring.
4. Montere inntaket i Pollvannet: grøft gjennom terskelen under vannflaten, ledning, silkurv og forankring.
5. Montere og fortøye manifolden, og koble til hovedledningen med slakk-løkke.
6. Legge stikkledningene fra manifolden én og én, med lodd. Lage landtak og grøft til hvert hus.
7. Montere husinstallasjonene.
8. Montere lufteventil og frostsikring.
9. Måle inn ferdig anlegg (as-built) underveis.

## Fase 6 – Prøving, desinfeksjon og vannprøver

- **Trykkprøving** av hver ledning etter NS-EN 805 og leverandørens metode for PE (tidsavhengig). Prøvetrykket fastsettes i detaljprosjektet ut fra høyeste driftstrykk og rørklassen. Protokoll for hver ledning.
- **Desinfeksjon** med klorløsning etter gjeldende anbefaling (Norsk Vann). Deretter grundig spyling med vann til klorrestene er borte.
- **Vannprøver** fra inntaket og fra et tappepunkt i hvert hus før det tas i bruk.
- Funksjonstest av manifoldventiler, trykkreduksjonsventiler, UV-alarmer og tilbakestrømningssikringer.
- **B4:** Godkjent for bruk når prøvene er i orden og avvikene er lukket.

## Fase 7 – Overlevering og FDV

- Sluttdokumentasjon: innmålte traseer, as-built-tegninger, trykkprøveprotokoller, sveiselogg, produktdatablader og komponentregister.
- Opplæring av driftsansvarlig: hvordan manifolden løftes, filterbytte, prøvetaking og hva man gjør ved avvik.
- Overføre til [FDV](../fdv/README.md) og ta i bruk driftsloggen.
- **B5:** Ordinær drift.

## Roller

| Rolle | Ansvar |
|---|---|
| Vannlaget / styret | Beslutninger, avtaler, økonomi, vannverkseier |
| Prosjektleder | Framdrift, kontakt med myndigheter og leverandører |
| Ansvarlig søker | Byggesak |
| Prosjekterende VA | Detaljprosjekt, beregninger |
| Utførende | Grøft, legging, sveis, dykk, rørlegger i husene |
| Driftsansvarlig | FDV og prøvetaking etter overtakelse |

# Pollen vannverk

> 📘 **Nettsted:** all ferdig dokumentasjon er publisert på [egkristi.github.io/Pollen-vannverk](https://egkristi.github.io/Pollen-vannverk/).

Privat, selvfallsbasert vannforsyning fra **Pollvannet (<!--v:kilde_moh-->94,4<!--/v--> moh.)** til 12 husstander i **Pollen, Pollholmen, Russehamnklubben og Nordmannsnes** i Rognsund, Alta kommune.

> **Status:** Forprosjekt / utkast. Lengder og høyder kommer fra Norgeskart (stikkledninger) og Google Earth (hovedledningen) og er ikke innmålt. Alle tall må verifiseres i detaljprosjekteringen før bestilling og bygging. Se [åpne avklaringer](docs/09-avklaringer-og-beslutninger.md).

![Oversiktskart](figurer/kart-oversikt.svg)

Kartene er tracet fra norgeskart.no og georeferert i EUREF89 UTM33. Se [kart/](kart/README.md) for metode og nøyaktighet. Detaljkart: [Pollen og Pollholmen](figurer/kart-pollen.svg) og [Russehamnklubben og Nordmannsnes](figurer/kart-russehamn-nordmannsnes.svg).

## Kort fortalt

- **Kilde:** Pollvannet, inntak med grovsil fortøyd i vannsøylen. Ingen strøm, ingen pumper, ren selvfallsforsyning.
- **Hovedledning:** PE100-RC Ø90 SDR11 (PN16), <!--v:main_L_km-->2,74<!--/v--> km, først over en terskel og bratt ned (ca. <!--v:main_land_m-->540<!--/v--> m på land) og deretter langs sjøbunnen til Pollen.
- **Fordeling:** Manifold under vann på ca. 3 m dybde ved holmen i innløpet til Pollen, fortøyd og frostfri. Den kan flyttes 10–15 m til 4–5 m dybde om ønskelig. Den kan løftes til overflaten for å betjene ventilene. Hver husstand har egen ledning med egen stengeventil.
- **Stikkledninger:** Graves ned gjennom tørrfallet i Pollen og i fjæra. Ø32 som standard. Hver husstand kan velge Ø40 eller Ø50. Russehamnklubben får Ø40 og Nordmannsnes (2 hus) en felles Ø50.
- **I hvert hus:** To uttak. **Uttak 1** har fullt trykk (<!--v:min_A-->4,2<!--/v-->–<!--v:stat_max-->9,2<!--/v--> bar) for beredskap, slange og spyling. **Uttak 2** går via trykkreduksjonsventil (4–5 bar), filter og UV til husholdningen.

## Nøkkeltall (alternativ A, anbefalt)

<!-- BEGIN auto:nokkeltall -->
| | Verdi |
|---|---|
| Vannflate Pollvannet (Norgeskart) | 94,4 moh. (beregnet med 93,9) |
| Statisk trykk ved husene | 7,2–9,2 bar |
| Trykk når alle 12 bruker 0,25 l/s samtidig | 4,2–6,4 bar (krav: ≥ 2 bar) |
| Mest per husstand, alle samtidig, ≥ 2 bar overalt | ca. 0,33 l/s (20 l/min) |
| Samlet kapasitet (0,33 l/s × 12) | ca. 3,9 l/s |
| Beredskapsuttak, ett hus, 3 bar igjen | ca. 0,6–1,0 l/s |
| Vannvolum i hovedledningen | 11,7 m³ (ca. 2,4 døgns forbruk ved full bruk) |
| Rørmengde | 2 738 m Ø90 + 2 036 m Ø50 + 716 m Ø40 + 3 069 m Ø32 |
<!-- END auto:nokkeltall -->

Fullstendige tall står i [beregninger/resultater.md](beregninger/resultater.md).

```mermaid
flowchart LR
  K[(Pollvannet)] --> I[Inntak<br/>grovsil + filter]
  I -->|Ø90| M{{Manifold<br/>under vann<br/>13–14 ventiler}}
  M -->|Ø32–50| G[9 husstander<br/>Pollen / Pollholmen]
  M -->|Ø40| R[Russehamnklubben]
  M -->|Ø50| N[Nordmannsnes<br/>2 husstander]
  G & R & N --> H[Husinstallasjon<br/>Uttak 1: fullt trykk<br/>Uttak 2: PRV + filter + UV]
```

## Innhold

| Dokument | Innhold |
|---|---|
| [01 Systembeskrivelse](docs/01-systembeskrivelse.md) | Anlegget del for del: kilde, inntak, hovedledning, manifold, stikkledninger og hus |
| [02 Hydraulikk og kapasitet](docs/02-hydraulikk-og-kapasitet.md) | Metode, trykk, kapasitet, beredskapsuttak, trykkstøt og oppholdstid |
| [03 Alternativer](docs/03-alternativer.md) | A radiell (anbefalt), B stammer med avgreininger, C hybrid, og dimensjonsvalg per hus |
| [04 Komponenter og materialer](docs/04-komponenter-og-materialer.md) | Rør, ventiler, manifold, lodd, mengdeliste og kostnadsmal |
| [05 Husinstallasjon](docs/05-husinstallasjon.md) | De to uttakene, trykkreduksjon, UV, tilbakestrømning og frost |
| [06 Regelverk og myndigheter](docs/06-regelverk-og-myndigheter.md) | Drikkevannsforskriften, plan- og bygningsloven, havne- og farvannsloven med mer |
| [07 Prosjektplan](docs/07-prosjektplan.md) | Faser, leveranser, beslutningspunkter og gjennomføring (uten datoer) |
| [08 Risiko](docs/08-risiko.md) | Risikoregister med tiltak |
| [09 Avklaringer og beslutninger](docs/09-avklaringer-og-beslutninger.md) | Beslutningslogg og åpne spørsmål |
| [10 Sjøtrasé og dybder](docs/10-sjotrase-og-dybder.md) | Dybder fra sjøkartet, tørrfall i Pollen, manifoldplass, ankring og akvakultur |
| [FDV](fdv/README.md) | Forvaltning, drift og vedlikehold: årshjul, sjekklister, prøvetaking, beredskap, registre |
| [Organisering](organisering/README.md) | Forslag til organisering, vedtekter og avtalemaler |
| [Beregninger](beregninger/README.md) | Beregningsmodell (Python), inndata og resultater |
| [Kart](kart/README.md) | Tracet kartgrunnlag (GeoJSON, UTM33), kartskript og nøyaktighet |

## Rettigheter og kilder til innhold

- **Kartene** (`figurer/kart-*.svg`) er tegnet fra vektordata i `kart/data/`, som er tracet fra skjermbilder av norgeskart.no. Kartgrunnlag © Kartverket, gjengitt etter Kartverkets vilkår for fri bruk med navngivelse (CC BY 4.0). Selve skjermbildene ligger ikke i repoet.
- Øvrige figurer i `figurer/` er egne tegninger og egne beregningsplott. Repoet inneholder ingen flyfoto eller satellittbilder fra Google eller andre.
- Kartgrunnlag kan ses på [norgeskart.no](https://norgeskart.no/?backgroundLayer=topo&lon=793379.4061101344&lat=7821420.28936096&rotation=0&zoom=12) (Kartverket). Traseene er tegnet i et Google Earth-prosjekt med begrenset tilgang ([be om tilgang](https://earth.google.com/earth/d/1xs1vzWtgjYZZiKYpO6t2f9T4HuiuKw84?usp=sharing)).
- Stikkledningene: høydeprofiler (x, y, z langs egne tegnede traseer) er eksportert fra norgeskart.no og ligger i `beregninger/hoydeprofiler/`. Høydedata © Kartverket, gjengitt etter Kartverkets vilkår for fri bruk med navngivelse (CC BY 4.0). Hovedledningen er målt i Google Earth og ligger som tall i `beregninger/data.json`.
- Repoet inneholder ingen personopplysninger. Husstandene er angitt med adresse eller stedsnavn.
- Det er ikke valgt lisens ennå. Inntil en lisens er lagt til, gjelder vanlig opphavsrett.

## Oppdatere beregningene

GitHub Actions kjører beregningene på hver push og pull request. Er tall, tabeller eller figurer utdatert, oppdaterer arbeidsflyten dem og committer endringene automatisk (se [CI/CD](#cicd)).

```bash
pip install matplotlib
python3 beregninger/hydraulikk.py   # skriver beregninger/resultater.md og figurer/*.svg
```

Tall og tabeller merket med `<!-- BEGIN auto:... -->` eller `<!--v:...-->` i dokumentene fylles inn av skriptet. Rediger dem ikke for hånd.

## CI/CD

| Arbeidsflyt | Når | Hva |
|---|---|---|
| [`bygg.yml`](.github/workflows/bygg.yml) (nettsted) | Push til `main` | Bygger nettstedet med MkDocs Material (`nettside/`) og publiserer det på [GitHub Pages](https://egkristi.github.io/Pollen-vannverk/) ved å pushe til grenen `gh-pages` når innholdet er endret. |
| [`bygg.yml`](.github/workflows/bygg.yml) | Hver push og pull request | Tegner kartene, validerer inndata, kjører beregningene, oppdaterer `resultater.md`, figurer og automatiske tall i dokumentene, og sjekker lenker. Ved push committes oppdaterte filer automatisk. I pull requests feiler bygget hvis noe ikke er oppdatert. Resultatene lastes også opp som artefakt. |


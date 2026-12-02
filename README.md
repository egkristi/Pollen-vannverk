# Pollen vannverk

Privat, selvfallsbasert vannforsyning fra **Pollvannet (102,2 moh.)** til 12 husstander i **Pollen, Pollholmen, Russehamnklubben og Nordmannsnes** i Rognsund, Alta kommune.

> **Status:** Forprosjekt / utkast. Lengder og høyder kommer fra Norgeskart (stikkledninger) og Google Earth (hovedledningen) og er ikke innmålt. Alle tall må verifiseres i detaljprosjekteringen før bestilling og bygging. Se [åpne avklaringer](docs/09-avklaringer-og-beslutninger.md).

![Skjematisk systemkart](figurer/systemkart-skjematisk.svg)

![Stikkledninger i plan](figurer/traseer-plan.svg)

## Kort fortalt

- **Kilde:** Pollvannet, inntak med grovsil fortøyd i vannsøylen. Ingen strøm, ingen pumper, ren selvfallsforsyning.
- **Hovedledning:** PE100-RC Ø90 SDR11 (PN16), 2,65 km, først bratt ned (ca. 500 m på land) og deretter langs sjøbunnen til Pollen.
- **Fordeling:** Manifold under vann, fortøyd i hølet (ca. 5–6,7 m) ved holmen i innløpet til Pollen, der det er frostfritt. Den kan løftes til overflaten for å betjene ventilene. Hver husstand har egen ledning med egen stengeventil.
- **Stikkledninger:** Graves ned gjennom tørrfallet i Pollen og i fjæra. Ø32 som standard. Hver husstand kan velge Ø40 eller Ø50. Russehamnklubben får Ø40 og Nordmannsnes (2 hus) en felles Ø50.
- **I hvert hus:** To uttak. **Uttak 1** har fullt trykk (5–10 bar) for beredskap, slange og spyling. **Uttak 2** går via trykkreduksjonsventil (4–5 bar), filter og UV til husholdningen.

## Nøkkeltall (alternativ A, anbefalt)

| | Verdi |
|---|---|
| Statisk trykk ved husene | 7,9–10,0 bar |
| Trykk når alle 12 bruker 0,25 l/s samtidig | 5,1–7,2 bar (krav: ≥ 2 bar) |
| Mest per husstand, alle samtidig, ≥ 2 bar overalt | ca. 0,35 l/s (21 l/min) |
| Beredskapsuttak, ett hus, 3 bar igjen | ca. 0,7–1,1 l/s |
| Samlet kapasitet (12 × 0,35 l/s, ≥ 2 bar overalt) | ca. 4,2 l/s |
| Vannvolum i hovedledningen | 11,3 m³ (ca. 2,4 døgns forbruk ved full bruk) |
| Rørmengde | 2 653 m Ø90 + 2 036 m Ø50 + 716 m Ø40 + 3 069 m Ø32 |

Fullstendige tall står i [beregninger/resultater.md](beregninger/resultater.md).

```mermaid
flowchart LR
  K[(Pollvannet<br/>102,2 moh.)] --> I[Inntak<br/>grovsil + filter]
  I -->|Ø90 · 2 653 m| M{{Manifold<br/>under vann<br/>13–14 ventiler}}
  M -->|Ø32–50| G[9 husstander<br/>Pollen / Pollholmen]
  M -->|Ø40 · 716 m| R[Russehamnklubben]
  M -->|Ø50 · 2 066 m| N[Nordmannsnes<br/>2 husstander]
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

## Rettigheter og kilder til innhold

- Alle figurer i `figurer/` er **egne tegninger og egne beregningsplott**. Repoet inneholder ingen kartutsnitt, flyfoto eller satellittbilder fra Google, Kartverket eller andre.
- Kartgrunnlag kan ses på [norgeskart.no](https://norgeskart.no/?backgroundLayer=topo&lon=793379.4061101344&lat=7821420.28936096&rotation=0&zoom=12) (Kartverket). Traseene er tegnet i et Google Earth-prosjekt med begrenset tilgang ([be om tilgang](https://earth.google.com/earth/d/1xs1vzWtgjYZZiKYpO6t2f9T4HuiuKw84?usp=sharing)).
- Stikkledningene: høydeprofiler (x, y, z langs egne tegnede traseer) er eksportert fra norgeskart.no og ligger i `beregninger/hoydeprofiler/`. Høydedata © Kartverket, gjengitt etter Kartverkets vilkår for fri bruk med navngivelse (CC BY 4.0). Hovedledningen er målt i Google Earth og ligger som tall i `beregninger/data.json`.
- Repoet inneholder ingen personopplysninger. Husstandene er angitt med adresse eller stedsnavn.
- Det er ikke valgt lisens ennå. Inntil en lisens er lagt til, gjelder vanlig opphavsrett.

## Oppdatere beregningene

```bash
pip install matplotlib
python3 beregninger/hydraulikk.py   # skriver beregninger/resultater.md og figurer/*.svg
```

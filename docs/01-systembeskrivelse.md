# 01 Systembeskrivelse

## Formål og omfang

Pollen vannverk skal levere drikkevann og beredskapsvann til 12 husstander (boliger og fritidsboliger) i Pollen i Rognsund, Alta kommune. Anlegget går helt på selvfall fra Pollvannet og trenger ikke strøm.

| Del | Kort beskrivelse |
|---|---|
| Kilde | Pollvannet, vannflate ca. 102,2 moh. Vannet er i utgangspunktet svært rent. |
| Inntak | Silkurv fortøyd i vannsøylen, under isen og over bunnslammet. Finfilter ved inntaket. |
| Hovedledning | PE100-RC Ø90 SDR11 PN16, 2 653 m. Ca. 500 m bratt terreng (opptil ca. 22°) ned til sjøen, deretter ca. 2,15 km på sjøbunnen. |
| Fordelingsmanifold | Under vann, fortøyd utenfor skjæret i Pollen, frostfritt. Én stengeventil per husstandsledning, pluss reserve- og spyleutløp. Løftes med tau/bøye for betjening. Ingen kummer og ingen strøm. |
| Stikkledninger | Én ledning per husstand fra manifolden (radielt). Ø32 som standard, Ø40/Ø50 valgfritt. |
| Husinstallasjon | Stoppekran, vannmåler, grovfilter. Deretter **Uttak 1** med fullt trykk og **Uttak 2** via trykkreduksjon, filter og UV. |

![Systemkart](../figurer/systemkart-skjematisk.svg)

## Husstander

Lengder, høyder og traseer er hentet fra høydeprofiler eksportert fra norgeskart.no (NN2000), se `beregninger/hoydeprofiler/`. Lengdene er målt fra manifolden langs tegnet trasé. Koten er terrenghøyden der traseen ender ved huset. "Uten data" er strekninger der kartet mangler høyde, i praksis tørrfall og fjære.

| ID | Husstand | Område | Ledning (m) | Kote (moh.) | Høyeste punkt (moh.) | Dypeste punkt (moh.) | Uten data (m) | Standard dimensjon |
|---|---|---|---:|---:|---:|---:|---:|---|
| P2 | Pollholmen 2 | Pollholmen | 173 | 8,2 | 8,2 | −5,5 | 0 | Ø32 |
| P6 | Pollholmen 6 | Pollholmen | 386 | 10,8 | 11,1 | −3,0 | 155 | Ø32 |
| P8 | Pollholmen 8 | Pollholmen | 548 | 7,4 | 7,4 | −2,5 | 320 | Ø32 |
| PK | Pollkaia | Pollen | 173 | 0,1 | 0,1 | −5,1 | 0 | Ø32 |
| P10 | Pollen 10 | Pollen | 218 | 5,5 | 5,5 | −4,8 | 0 | Ø32 |
| P5 | Pollen 5 | Pollen | 258 | 4,9 | 4,9 | −4,8 | 30 | Ø32 |
| P9 | Pollen 9 | Pollen | 374 | **17 brukt** (profilen ender på 5,2) | 10,6 | −5,1 | 0 | Ø32 |
| P5725 | Pollen 57/25 (hytte) | Pollen | 366 | 3,9 | 3,9 | −4,8 | 135 | Ø32 |
| P17 | Pollen 17 | Pollen | 513 | 9,6 | 9,6 | −3,2 | 260 | Ø32 |
| RHK | Russehamnklubben | Russehamn | 716 | 20,8 | 20,8 | −4,7 | 0 | Ø40 |
| NN1, NN2 | Nordmannsnes (2 hus) | Nordmannsnes | 2 066 (felles) | ca. 10 | 13,4 | −31,8 | 60 | Ø50 felles |

**Pollen 9:** Huset er oppgitt å ligge på 15–17 moh., men Norgeskart-profilen ender på 5,2 moh. Beregningene bruker 17 moh. til dette er avklart (se [09](09-avklaringer-og-beslutninger.md)).

![Stikkledninger i plan](../figurer/traseer-plan.svg)

![Høydeprofiler](../figurer/hoydeprofiler-stikkledninger.svg)

## Kilde og inntak

- Pollvannet ligger på 102,2 moh. I beregningene bruker vi 101,7 moh. for å ha margin for lav vannstand. Variasjonen i vannstand gjennom året må måles eller anslås ved befaring.
- Inntaket henger i vannsøylen. Det skal ligge **minst 1–2 m under den laveste isen** og **minst 1 m over bunnen**, og fortøyes med lodd og oppdriftselement.
- Grovsil (2–5 mm) sitter på inntaket. Finfilter står i et filterhus ved inntaket eller ved utløpet, og må kunne betjenes uten strøm. Partikkelfilter og UV i hvert hus utgjør den hygieniske barrieren (se [05](05-husinstallasjon.md)).
- Ledningen skal gå ut av vannet **under vannflaten**, i grøft gjennom utløpsterskelen. Går den over vannflaten, blir den en hevert, og da kan luft stoppe vannet.

![Inntak](../figurer/inntak.svg)

## Hovedledning

![Høydeprofil hovedledning](../figurer/hoydeprofil-hovedledning.svg)

- **Landdelen** (ca. 0–500 m) går bratt ned fra 102 moh. til sjøen. Den må forankres mot utglidning og frostsikres. Frostfri dybde i Alta-området er ca. 2–2,5 m, og i fjell må ledningen isoleres og overdekkes. Noen enkel og strømfri frostsikring er å la vannet strømme hele tiden (se spylestrøm under).
- **Sjødelen** (ca. 500–2 653 m) legges på sjøbunnen med betonglodd. Ved landtak og grunt vann må ledningen beskyttes mot is, bølger og drivgods, og den bør ligge under propelldybde der det er båttrafikk.
- Langs traseen er det ingen høybrekk etter inntaket. Ledningen faller hele veien, slik at luft ved fylling går ut i retning manifolden.
- **Spylestrøm (anbefalt):** Et lite permanent utløp ved manifolden, f.eks. 0,05 l/s (3 l/min) gjennom en fast dyse. Det holder vannet i bevegelse om vinteren og halverer oppholdstiden i hovedledningen. Det koster bare 1–2 % av kapasiteten.

## Fordelingsmanifold

![Manifold](../figurer/manifold.svg)

- Manifolden er laget i PE eller syrefast stål (316L). Den har Ø90 innløp med hovedventil og en mekanisk vannmåler, og **13–14 utløp**: 11 husstandsledninger (Nordmannsnes har én felles ledning), 1–2 reserveutløp og 1 spyleutløp.
- Alle ventiler er kuleventiler i PE/PVC-U eller 316, ikke messing (avsinking i sjøvann). Hver ventil er merket med hus-ID i graverte skilt.
- Manifolden er fortøyd til bolt i skjæret og til bunnlodd, og har oppdrift. Den skal ligge under isen og propellsonen ved laveste lavvann. Tidevannet her er ca. 2–3 m og må kontrolleres.
- Startpunktet til alle traseene i Norgeskart ligger på ca. **−2,5 moh.** (NN2000). Det er trolig bare rundt 1 m under laveste lavvann, og kan være for grunt med tanke på is. Like øst for det er det −4,8 til −5,1 moh. Sjøkartet viser et høl på 5–6,7 m ved holmen. Manifoldplassen må bekreftes med lodding (se [10 Sjøtrasé og dybder](10-sjotrase-og-dybder.md)).
- **Slakk i alle ledninger** (minst 1,5 × dybden + tidevann), så manifolden kan løftes til overflaten fra båt uten å strekke rørene.
- Statisk trykk inne i manifolden er ca. 10,3 bar. Alle deler skal være PN16.

## Stikkledninger

- PE100-RC SDR11 PN16, levert i kveil og skjøtet med elektromuffe eller speilsveis, eller med klemkoblinger godkjent for PE og sjøvann.
- Ledningene ligger på sjøbunnen med lodd og samles der de går parallelt. Ved landtaket legges de frostfritt eller isoleres, med varmekabel fra huset der det ikke er dybde nok.
- **Selve Pollen er stort sett tørrfall** og tørrlegges ved lavvann. Ledningene over tørrfallet og gjennom fjærebeltet ved hvert landtak **må graves ned** i bunnen, eller dekkes tungt der det er fjell, så de er beskyttet mot frost, isfot og isskuring (se [10](10-sjotrase-og-dybder.md)).
- **Pollen 9:** Profilen går over en topp på 10,6 moh. og ned til 5,2 moh. der traseen ender. Ligger huset på 15–17 moh., stiger ledningen videre opp til huset. Unngå lommer der luft kan samle seg, og sett eventuelt et luftepunkt ved huset.
- **Nordmannsnes:** Traseen følger Russehamnklubben-ledningen de første ca. 595 m. Deretter krysser den bukta på sjøbunnen, med **dypeste punkt ca. 32 m under havet**, før den går i land og stiger til 13,4 moh. like før husene (ca. 10 moh.). Luft kan samle seg i toppen ved husene når forbruket er lavt. Legg ledningen jevnt stigende fram til toppen, og sett et luftepunkt der eller ved husene. På dypt vann må rør, skjøter og lodd tåle trykket fra sjøen utenfor og bli lagt kontrollert. Netto belastning på røret er likevel bare ca. 10 bar.

## Husinstallasjon

Se [05 Husinstallasjon](05-husinstallasjon.md).

![Husinstallasjon](../figurer/prinsipp-husinstallasjon.svg)

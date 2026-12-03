# 01 Systembeskrivelse

## Formål og omfang

Pollen vannverk skal levere drikkevann og beredskapsvann til 12 husstander (boliger og fritidsboliger) i Pollen i Rognsund, Alta kommune. Anlegget går helt på selvfall fra Pollvannet og trenger ikke strøm.

| Del | Kort beskrivelse |
|---|---|
| Kilde | Pollvannet, vannflate ca. <!--v:kilde_moh-->94,4<!--/v--> moh. (Norgeskart). Vannet er i utgangspunktet svært rent. |
| Inntak | Silkurv fortøyd i vannsøylen, under isen og over bunnslammet. Finfilter ved inntaket. |
| Hovedledning | PE100-RC Ø90 SDR11 PN16, <!--v:main_L-->2 738<!--/v--> m. Går først over en terskel (<!--v:terskel_moh-->97,9<!--/v--> moh.) og bratt ned ca. <!--v:main_land_m-->540<!--/v--> m på land, deretter på sjøbunnen (dypest <!--v:main_dyp-->-52,8<!--/v--> moh.) til Pollen. |
| Fordelingsmanifold | Under vann, fortøyd utenfor skjæret i Pollen, frostfritt. Én stengeventil per husstandsledning, pluss reserve- og spyleutløp. Løftes med tau/bøye for betjening. Ingen kummer og ingen strøm. |
| Stikkledninger | Én ledning per husstand fra manifolden (radielt). Ø32 som standard, Ø40/Ø50 valgfritt. |
| Husinstallasjon | Stoppekran, vannmåler, grovfilter. Deretter **Uttak 1** med fullt trykk og **Uttak 2** via trykkreduksjon, filter og UV. |

![Oversiktskart](../figurer/kart-oversikt.svg)

## Husstander

Lengder, høyder og traseer er hentet fra høydeprofiler eksportert fra norgeskart.no (NN2000), se `beregninger/hoydeprofiler/`. Lengdene er målt fra manifolden langs tegnet trasé. Koten er terrenghøyden der traseen ender ved huset. "Uten data" er strekninger der kartet mangler høyde, i praksis tørrfall og fjære.

<!-- BEGIN auto:husstander -->
| ID | Husstand | Område | Ledning (m) | Kote brukt (moh.) | Høyeste punkt (moh.) | Dypeste punkt (moh.) | Uten data (m) | Standard dimensjon |
|---|---|---|---:|---:|---:|---:|---:|---|
| P2 | Pollholmen 2 | Pollholmen | 173 | 8,2 | 8,2 | -5,5 | 0 | Ø32 |
| P6 | Pollholmen 6 | Pollholmen | 386 | 10,8 | 11,1 | -3,0 | 155 | Ø32 |
| P8 | Pollholmen 8 | Pollholmen | 548 | 7,4 | 7,4 | -2,5 | 320 | Ø32 |
| PK | Pollkaia | Pollen | 173 | 0,1 | 0,1 | -5,1 | 0 | Ø32 |
| P10 | Pollen 10 | Pollen | 218 | 5,5 | 5,5 | -4,8 | 0 | Ø32 |
| P5 | Pollen 5 | Pollen | 258 | 4,9 | 4,9 | -4,8 | 30 | Ø32 |
| P9 | Pollen 9 | Pollen | 374 | 10,0 | 10,6 | -5,1 | 0 | Ø32 |
| P5725 | Pollen 57/25 | Pollen | 366 | 3,9 | 3,9 | -4,8 | 135 | Ø32 |
| P17 | Pollen 17 | Pollen | 513 | 9,6 | 9,6 | -3,2 | 260 | Ø32 |
| RHK | Russehamnklubben | Russehamn | 716 | 20,8 | 20,8 | -4,7 | 0 | Ø40 |
| NN1, NN2 | Nordmannsnes (2 hus) | Nordmannsnes | 2 066 (felles) | 10,0 | 13,4 | -31,8 | 60 | Ø50 felles |
<!-- END auto:husstander -->

**Pollen 9:** Profilen ender på 5,2 moh. Etter avklaring med prosjekteier brukes 10 moh. i beregningene.

![Pollen og Pollholmen](../figurer/kart-pollen.svg)

![Russehamnklubben og Nordmannsnes](../figurer/kart-russehamn-nordmannsnes.svg)

![Høydeprofiler](../figurer/hoydeprofiler-stikkledninger.svg)

## Kilde og inntak

- Vannflaten i Pollvannet ligger på **<!--v:kilde_moh-->94,4<!--/v--> moh.** ifølge terrengmodellen i Norgeskart. Google Earth viste 102,2 moh., men Norgeskart regnes som sikrere. I beregningene bruker vi <!--v:dim_moh-->93,9<!--/v--> moh. for å ha margin for lav vannstand. Vannstanden bør kontrollmåles ved befaring.
- **Terskel og hevert:** <!--v:terskel_avst-->120<!--/v--> m fra inntaket går traseen over en terskel på **<!--v:terskel_moh-->97,9<!--/v--> moh.**, altså **<!--v:hevert_m-->3,5<!--/v--> m over vannflaten**. Går ledningen over terskelen, blir den en hevert. Da må den fylles og luftes for å virke, og luft som samler seg i toppen kan stoppe vannet helt. Ledningen må derfor **graves ned gjennom terskelen, under vannflaten** (minst <!--v:hevert_m-->3,5<!--/v--> m + overdekning), eller legges langs utløpsbekken der terrenget er lavere. Ledningen må ligge **under trykklinjen** hele veien gjennom terskelen, ellers blir det undertrykk når forbruket er stort. Ved 3 l/s ligger trykklinjen på ca. <!--v:hgl_terskel_3-->91,9<!--/v--> moh. ved terskelen, så røret bør ligge ca. <!--v:terskel_dybde_3-->7,1<!--/v--> m under terskeltoppen (inkludert ca. 1 m margin). Dette er det viktigste enkeltpunktet i hele anlegget.
- Inntaket henger i vannsøylen. Det skal ligge **minst 1–2 m under den laveste isen** og **minst 1 m over bunnen**, og fortøyes med lodd og oppdriftselement.
- Grovsil (2–5 mm) sitter på inntaket. Finfilter står i et filterhus ved inntaket eller ved utløpet, og må kunne betjenes uten strøm. Partikkelfilter og UV i hvert hus utgjør den hygieniske barrieren (se [05](05-husinstallasjon.md)).
- Ledningen skal gå ut av vannet **under vannflaten**, i grøft gjennom utløpsterskelen. Går den over vannflaten, blir den en hevert, og da kan luft stoppe vannet.

![Inntak](../figurer/inntak.svg)

## Hovedledning

![Høydeprofil hovedledning](../figurer/hoydeprofil-hovedledning.svg)

- **Landdelen** (ca. 0–<!--v:main_land_m-->540<!--/v--> m) går over terskelen og bratt ned til sjøen. Den må forankres mot utglidning og frostsikres. Frostfri dybde i Alta-området er ca. 2–2,5 m, og i fjell må ledningen isoleres og overdekkes. Noen enkel og strømfri frostsikring er å la vannet strømme hele tiden (se spylestrøm under).
- **Sjødelen** (ca. <!--v:main_land_m-->540<!--/v-->–<!--v:main_L-->2 738<!--/v--> m) legges på sjøbunnen med betonglodd. Den går gjennom sundet vest for Pollholmen og når **<!--v:main_dyp-->-52,8<!--/v--> moh.** på det dypeste, før den kommer inn til manifolden fra nordvest. Ved landtak og grunt vann må ledningen beskyttes mot is, bølger og drivgods, og den bør ligge under propelldybde der det er båttrafikk.
- Etter terskelen er det ingen høybrekk. Ledningen faller hele veien til sjøen og ligger deretter under vann, slik at luft ved fylling går ut i retning manifolden.
- **Spylestrøm (anbefalt):** Et lite permanent utløp ved manifolden, f.eks. 0,05 l/s (3 l/min) gjennom en fast dyse. Det holder vannet i bevegelse om vinteren og halverer oppholdstiden i hovedledningen. Det koster bare 1–2 % av kapasiteten.

## Fordelingsmanifold

![Manifold](../figurer/manifold.svg)

- Manifolden er laget i PE eller syrefast stål (316L). Den har Ø90 innløp med hovedventil og en mekanisk vannmåler, og **13–14 utløp**: 11 husstandsledninger (Nordmannsnes har én felles ledning), 1–2 reserveutløp og 1 spyleutløp.
- Alle ventiler er kuleventiler i PE/PVC-U eller 316, ikke messing (avsinking i sjøvann). Hver ventil er merket med hus-ID i graverte skilt.
- Manifolden er fortøyd til bolt i skjæret og til bunnlodd, og har oppdrift. Den skal ligge under isen og propellsonen ved laveste lavvann. Tidevannet her er ca. 2–3 m og må kontrolleres.
- **Plassering:** startpunktet til alle traseene i Norgeskart, der dybden er **ca. 3 m** (oppgitt av prosjekteier). Alternativt kan manifolden flyttes 10–15 m til 4–5 m dybde, for å få større margin mot is og propeller (se [10 Sjøtrasé og dybder](10-sjotrase-og-dybder.md)).
- **Slakk i alle ledninger** (minst 1,5 × dybden + tidevann), så manifolden kan løftes til overflaten fra båt uten å strekke rørene.
- Statisk trykk inne i manifolden er ca. <!--v:stat_manifold-->9,5<!--/v--> bar. Alle deler skal være PN16.

## Stikkledninger

- PE100-RC SDR11 PN16, levert i kveil og skjøtet med elektromuffe eller speilsveis, eller med klemkoblinger godkjent for PE og sjøvann.
- Ledningene ligger på sjøbunnen med lodd og samles der de går parallelt. Ved landtaket legges de frostfritt eller isoleres, med varmekabel fra huset der det ikke er dybde nok.
- **Selve Pollen er stort sett tørrfall** og tørrlegges ved lavvann. Ledningene over tørrfallet og gjennom fjærebeltet ved hvert landtak **må graves ned** i bunnen, eller dekkes tungt der det er fjell, så de er beskyttet mot frost, isfot og isskuring (se [10](10-sjotrase-og-dybder.md)).
- **Pollen 9:** Profilen går over en topp på 10,6 moh. og ned til 5,2 moh. der traseen ender. Unngå lommer der luft kan samle seg i toppen, og sett eventuelt et luftepunkt der.
- **Nordmannsnes:** Traseen følger Russehamnklubben-ledningen de første ca. 595 m. Deretter krysser den bukta på sjøbunnen, med **dypeste punkt ca. 32 m under havet**, før den går i land og stiger til 13,4 moh. like før husene (ca. 10 moh.). Luft kan samle seg i toppen ved husene når forbruket er lavt. Legg ledningen jevnt stigende fram til toppen, og sett et luftepunkt der eller ved husene. På dypt vann må rør, skjøter og lodd tåle trykket fra sjøen utenfor og bli lagt kontrollert. Netto belastning på røret er likevel bare ca. 10 bar.

## Husinstallasjon

Se [05 Husinstallasjon](05-husinstallasjon.md).

![Husinstallasjon](../figurer/prinsipp-husinstallasjon.svg)

# 10 Sjøtrasé og dybder

Dette er avlest fra sjøkartet på [norgeskart.no](https://norgeskart.no/) (Kartverket, sjøkartlaget) i desember 2026. Sjøkartutsnitt er ikke lagt i repoet. Dybdene er oppgitt i meter under **sjøkartnull**, som er omtrent laveste astronomiske tidevann. Ved høyvann er det 2–3 m mer vann.

> Dette er en avlesning for forprosjektet. Traseen skal loddes opp med ekkolodd før detaljprosjekteringen (se [07 Prosjektplan](07-prosjektplan.md), fase 1).

## Hovedfunn

| Område | Hva sjøkartet viser | Betydning |
|---|---|---|
| **Selve Pollen** (mellom Pollholmen og fastlandet, sør for innløpet) | Stort sett **tørrfall**: grunt område som tørrlegges ved lavvann | Stikkledningene til husene i Pollen og på Pollholmen ligger delvis i tørt ved lavvann. Om vinteren utsettes de da for kulde, isfot og isskuring. **De må graves ned i bunnen** eller beskyttes på annen måte. |
| **Innløpet til Pollen** (nord, ved holmen) | Et dypere basseng med ca. 1,5–1,6 m og et høl på ca. **5–6,7 m** ved holmen. Grunner på 0,5 m nær land. | Det mest aktuelle stedet for manifolden. Ved ca. 5–6 m under sjøkartnull ligger den under isen og propellsonen også ved lavvann. |
| **Innerpollen** (sør for Pollholmen) | Dypt basseng, 40–55 m. Ankringsplass er avmerket. | Ikke en del av den planlagte traseen. Hovedledningen bør ikke legges der det er ankringsplass. |
| **Sundet vest for Pollholmen** | Smalt og grunt, med punkter på 0,5–1,8 m og bredere partier på 18–26 m | Gjelder hvis hovedledningen går her. De grunne partiene må passeres med nedgraving eller tung tildekking. |
| **Kobbebukta / Pollen nordvest** | Avmerket område med stiplet grense (akvakultur) og 15–40 m dybde | Hovedledningen skal **ikke** gå gjennom akvakulturområdet med fortøyningene der. Traseen må avklares. |
| **Russehamna** | Ankringsplass er avmerket (1,8–14 m). Det står en lykt på holmen vest for Russehamnklubben. | Ledningene til Russehamnklubben og Nordmannsnes skal ikke ligge i ankringsområdet. Legg dem nær land og merk dem, f.eks. med "ankring forbudt". |
| **Vintersetbukta – Nordmannsnes** | Smal grunnsone (tørrfall og 0,5–1,8 m) langs land. Ca. 15–17 m lenger ut. | Bølger og is ved landtakene. Ledningen bør ligge på 3–5 m dybde eller mer, utenfor tørrfallet, og graves ned gjennom tørrfallet. |
| **Kraftledning** | Luftspenn over Pollen (Solheim–Bollu), synlig i topografisk kart | Hold sikkerhetsavstand ved bruk av kran eller mast fra båt eller lekter under anlegget. |

## Tørrfall og landtak – krav

Alle ledninger krysser tørrfallsbeltet langs land. Mange krysser også selve Pollen, som er tørrfall.

1. **Graves ned** i bunnen. Dybden fastsettes i detaljprosjektet, men det bør være nok til å unngå isfot og frost når fjæra er tørr. Ca. 1 m eller mer der bunnen tillater det.
2. Der det er fjell eller stein: **tung tildekking** (pukk eller stein over), eller beskyttelsesrør med isolasjon.
3. Fra tørrfallet og opp til huset legges ledningen frostfritt, eller isoleres og får varmekabel (se [05 Husinstallasjon](05-husinstallasjon.md)).
4. Gravearbeid i tørrfallet gjøres ved lavvann, helst i den isfrie sesongen. Det kan kreve tillatelse etter forurensningsloven, se [06](06-regelverk-og-myndigheter.md).
5. Markér ledningene i strandsonen, slik at de ikke skades ved senere graving eller fortøyning av båter.

## Manifoldplass

- **Norgeskart-profilene** starter alle i samme punkt (UTM33 ca. 793 190 / 7 822 634), på **−2,5 moh.** (NN2000). Sjøkartnull ligger typisk 1,5–2 m under NN2000 i Finnmark (sjekk i Kartverkets *Se havnivå*). Det betyr trolig **bare rundt 1 m vann ved laveste lavvann**, noe som er for grunt med tanke på sjøis og propeller.
- Like øst for punktet, 40–90 m ut langs traseene mot Pollkaia og Pollen 9, er det **−4,8 til −5,1 moh.** Sjøkartet viser et høl på 5–6,7 m under sjøkartnull ved holmen.
- **Anbefaling:** Plasser manifolden der det er minst ca. 3 m vann ved laveste lavvann. Bekreft plassen med lodding i fase 1. Flyttes manifolden noen titalls meter, endrer det trykket i nettet bare marginalt.
- **Slakk i ledningene:** For å løfte manifolden til overflaten ved høyvann trengs minst ca. 1,5 × (dybde ved høyvann) i slakk, typisk **10–15 m** per ledning. De bør ligge i en kontrollert sløyfe på bunnen.
- **Statisk trykk** i manifolden blir ca. 10,3–10,7 bar, avhengig av dybden. Det er godt innenfor PN16.
- Stikkledningene går fra manifolden ut over tørrfallet i Pollen. De første ca. 20–50 m ligger på dypere vann. Deretter **graves de ned** gjennom tørrfallet til hvert landtak.

## Konsekvenser for beregningene

- Høyde og lengde er ikke endret. Ledningene på tørrfallet ligger på ca. 0 moh. i de eksisterende høydeprofilene, og det stemmer.
- `manifold_kote_moh` i `data.json` er satt til −2,5 (fra Norgeskart). Den brukes bare til statisk trykk i manifolden.
- Høydeprofilene fra Norgeskart bekrefter tørrfallet. Pollholmen 6 og 8, Pollen 17 og Pollen 57/25 har 135–320 m uten høydedata i Pollen, og det er i praksis tørrfall og fjære.
- **Nordmannsnes-ledningen** krysser bukta på opptil **ca. 32 m dybde**. Det krever kontrollert senking, lodd dimensjonert for dybden, og en skjøtemetode som tåler å bli lagt på dypt vann.

## Åpne punkter

Se [09](09-avklaringer-og-beslutninger.md) Å3, Å5, Å14–Å16 og Å17.

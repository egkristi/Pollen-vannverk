# Kart

Kartene i `figurer/kart-*.svg` er tegnet fra vektordata som er **tracet fra skjermbilder av norgeskart.no** (topografisk kart og sjøkart) og georeferert i EUREF89 UTM33 (EPSG:25833).

| Fil | Innhold |
|---|---|
| [`data/`](data/) | Kartgrunnlag som GeoJSON (UTM33): `*_land`, `*_innsjo`, `*_torrfall` og `detalj_bygninger`. Kan åpnes i QGIS. |
| [`tegn_kart.py`](tegn_kart.py) | Tegner kartene fra GeoJSON, traseene i `beregninger/hoydeprofiler/` og husstandene i `beregninger/data.json`. Kjøres av CI. |
| [`verktoy/trase_norgeskart.py`](verktoy/trase_norgeskart.py) | Tracer kartgrunnlaget fra skjermbildene. Kjøres lokalt (skjermbildene ligger ikke i repoet). |
| [`verktoy/georeferanse.json`](verktoy/georeferanse.json) | Georeferanse for hvert skjermbilde (oppløsning og koordinat for øvre venstre hjørne) og områdene som tegnes. |
| [`data/samsvar.json`](data/samsvar.json) | Målt samsvar mellom tracet kart og kildebildene |

## Metode

1. **Oppløsning:** Norgeskart bruker en fast flisstruktur i UTM33 (21 664 m/piksel på nivå 0, halvert per nivå). Skjermbildene er tatt på retina-skjerm, altså 0,33–2,64 m/piksel. Målestokken i hvert bilde stemmer med dette innenfor 1 %.
2. **Plassering (georeferering):**
   - *Topografiske detaljutsnitt:* Endepunktene i høydeprofilene fra Norgeskart (som har eksakte UTM-koordinater) er tilpasset bygningene i kartet. I utsnittene av Pollen og Nordmannsnes treffer 8 av 10 og 10 av 11 endepunkter en bygning, med avvik på 0–2 piksler (0–1,3 m).
   - *Oversiktskart og sjøkart:* Land/vann-masken er tilpasset de georefererte detaljutsnittene. 97,5–98,7 % av pikslene stemmer.
3. **Klassifisering:** Hver piksel klassifiseres som sjø, land, tørrfall (grønt i sjøkartet) eller bygning ut fra fargen. Tekst, linjer og symboler fylles med nærmeste kjente klasse, og UI-elementer (søkefelt, målestokk) utelates.
4. **Mosaikk:** Utsnittene settes sammen etter oppløsning, med det mest detaljerte først. Innsjøer er vannflater som ikke henger sammen med havet.
5. **Vektorisering:** Flatene gjøres om til polygoner (rasterio/shapely) og forenkles med 0,6 m (detalj) og 2,5 m (oversikt) toleranse.

## Nøyaktighet

Samsvaret måles ved å legge det tracede land/vann-kartet tilbake over hvert kildebilde og telle hvor stor andel av pikslene som har samme klasse. Det ligger mellom <!--v:kart_samsvar_min-->97,7<!--/v--> % og <!--v:kart_samsvar_maks-->98,9<!--/v--> %.

<!-- BEGIN auto:kart_samsvar -->
| Kartområde | Kildeutsnitt | Samsvar land/vann |
|---|---|---:|
| oversikt | topo_pollen_z15 | 98,5 % |
| oversikt | topo_russehamnklubben_z15 | 97,7 % |
| oversikt | topo_pollen_z14 | 98,1 % |
| oversikt | topo_nordmannsnes_z14 | 98,8 % |
| oversikt | topo_oversikt_z12 | 98,2 % |
| detalj | topo_pollen_z15 | 98,9 % |
| detalj | topo_russehamnklubben_z15 | 98,4 % |
| detalj | topo_pollen_z14 | 98,2 % |
| detalj | topo_nordmannsnes_z14 | 98,9 % |
<!-- END auto:kart_samsvar -->

Avvikene ligger først og fremst langs strandlinjen, der kartet bruker antialiasing og tekst, og i bratt terreng med mørk relieffskygge.

**Begrensninger:**
- Høydekurver, stier, kraftlinjer og bekker er ikke tracet.
- Tørrfallet kommer fra sjøkartet (1,3 og 0,66 m/piksel) og er grovere enn strandlinjen.
- Kartene er et arbeidsgrunnlag for planlegging, ikke innmålte data. Til byggesøknad og prosjektering brukes Kartverkets egne kartdata (for eksempel FKB/N50) og innmåling.

## Oppdatere kartgrunnlaget

1. Ta nye skjermbilder i norgeskart.no (EUREF89 UTM33, kompass av), og lagre dem med filnavnene i `verktoy/georeferanse.json`.
2. Hvis utsnittet er nytt, legg inn georeferanse (`res` fra zoomnivå, `X0`/`Y0` for øvre venstre hjørne).
3. Kjør:

```bash
pip install rasterio shapely scipy scikit-image pillow numpy
python3 kart/verktoy/trase_norgeskart.py --bilder /sti/til/skjermbilder
python3 kart/tegn_kart.py
```

## Rettigheter

Kartgrunnlaget er tracet fra norgeskart.no. © Kartverket, gjengitt etter Kartverkets vilkår for fri bruk med navngivelse (CC BY 4.0). Skjermbildene er ikke lagt i repoet.

# Beregninger

| Fil | Innhold |
|---|---|
| [`data.json`](data.json) | Inndata: parametere, rørdimensjoner, husstander (lengde, kote, høydeprofil) og alternativene A/B/C som segmenter |
| [`hydraulikk.py`](hydraulikk.py) | Beregningsmodell. Skriver `resultater.md` og figurene i `../figurer/` |
| [`resultater.md`](resultater.md) | Genererte resultater. Skal ikke redigeres for hånd. |

## Kjøring

```bash
pip install matplotlib
python3 beregninger/hydraulikk.py
```

## Modell

- Trenett der hvert segment har `fra` (manifold `M` eller et annet segment), lengde, dimensjon og hvilke husstander det forsyner. Strømmen i et segment er summen av forbruket til husstandene nedstrøms.
- Friksjonstapet er regnet med Darcy-Weisbach og Colebrook-White, med et prosentvis tillegg for enkelttap. I tillegg kommer filtertap ved inntaket, manifoldtap (K-verdi) og tap i husinnføringen.
- Trykket ved huset er (trykkhøyde − innføringstap − kote) / 10,197 bar.
- Maks forbruk og beredskapsuttak er funnet med halveringsmetoden (bisection).

## Endre forutsetninger

- **Nye målinger:** Oppdater `lengde_m`, `kote_moh`, `hoyeste_punkt_moh` og `profil` per husstand.
- **Ny dimensjon for ett hus:** Endre `dim` i segmentet for huset under `alternativer.A`.
- **Nytt hus:** Legg til en husstand under `husstander`, og et segment i hvert alternativ.
- **Andre krav:** Endre `min_trykk_bar`, `dim_forbruk_ls` og så videre under `parametre`.

#!/usr/bin/env python3
"""Hydraulikkberegninger for Pollen vannverk.

Leser data.json, beregner trykk og kapasitet for alternativ A, B og C og
skriver resultater.md og figurer (SVG) til ../figurer/.

Metode: Darcy-Weisbach med Colebrook-White friksjonsfaktor, stasjonær strømning
i et tre-nett (ingen sløyfer). Se docs/02-hydraulikk-og-kapasitet.md.

Kjøring:  python3 beregninger/hydraulikk.py
Krav:     Python 3.9+, matplotlib (kun for figurer)
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIG = ROOT.parent / "figurer"
G = 9.81
M_PER_BAR = 10.197  # meter vannsøyle per bar (ferskvann)

DATA = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
P = DATA["parametre"]
ROR = {k: v for k, v in DATA["ror"].items() if not k.startswith("_")}
HUS = {h["id"]: h for h in DATA["husstander"]}
HUS_IDS = [h["id"] for h in DATA["husstander"]]
MAIN = DATA["hovedledning"]


# ---------------------------------------------------------------- traseer (Norgeskart-CSV)
def les_trase(rel: str) -> dict:
    """Leser x,y,z-CSV (EUREF89 UTM33, NN2000). z kan være 'null' (mangler data)."""
    import csv
    pts = []
    with open(ROOT / rel, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if not r.get("x"):
                continue
            z = None if r["z"] in ("null", "") else float(r["z"])
            pts.append((float(r["x"]), float(r["y"]), z))
    s, avst, uten = 0.0, [0.0], 0.0
    for a, b in zip(pts, pts[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        s += d
        avst.append(s)
        if a[2] is None or b[2] is None:
            uten += d
    zs = [p[2] for p in pts if p[2] is not None]
    return {"pts": pts, "avst": avst, "lengde": s, "z_slutt": zs[-1], "z_maks": max(zs),
            "z_min": min(zs), "uten_data": uten}


TRASE = {}
for _h in DATA["husstander"]:
    if "profil_csv" in _h and _h["profil_csv"] not in TRASE:
        TRASE[_h["profil_csv"]] = les_trase(_h["profil_csv"])


# ---------------------------------------------------------------- grunnformler
def friksjonsfaktor(re: float, d: float) -> float:
    if re < 2300:
        return 64.0 / max(re, 1e-9)
    eps = P["ruhet_mm"] / 1000.0
    f = 0.02
    for _ in range(60):
        f = (-2.0 * math.log10(eps / (3.7 * d) + 2.51 / (re * math.sqrt(f)))) ** -2
    return f


def hastighet(q_ls: float, d: float) -> float:
    return (q_ls / 1000.0) / (math.pi * d * d / 4.0)


def friksjonstap(q_ls: float, d: float, lengde: float) -> float:
    """Friksjonstap i meter inkl. tillegg for enkelttap."""
    if q_ls <= 0:
        return 0.0
    v = hastighet(q_ls, d)
    re = v * d / P["viskositet_m2s"]
    f = friksjonsfaktor(re, d)
    return f * lengde / d * v * v / (2 * G) * (1.0 + P["tillegg_enkelttap_andel"])


def filtertap(q_tot: float) -> float:
    return P["filtertap_m_ved_3ls"] * (q_tot / 3.0) ** 2


def innforingstap(q: float) -> float:
    return P["husinnforing_tap_m_ved_025ls"] * (q / 0.25) ** 2


def bar(m: float) -> float:
    return m / M_PER_BAR


# ---------------------------------------------------------------- nettmodell
def segmenter(alt: str, dim_overstyr: dict | None = None) -> list[dict]:
    segs = [dict(s) for s in DATA["alternativer"][alt]["segmenter"]]
    if dim_overstyr:
        for s in segs:
            if s["id"] in dim_overstyr:
                s["dim"] = dim_overstyr[s["id"]]
    return segs


def beregn(alt: str, forbruk: dict, dim_overstyr: dict | None = None,
           h0: float | None = None) -> dict:
    """Returnerer trykkhøyde (m) ved manifold og trykk (bar) ved hvert hus."""
    h0 = P["dim_vannstand_moh"] if h0 is None else h0
    q_tot = sum(forbruk.values())
    tap_main = friksjonstap(q_tot, ROR[MAIN["dim"]], MAIN["lengde_m"])
    h_m = h0 - filtertap(q_tot) - tap_main
    segs = segmenter(alt, dim_overstyr)
    h_slutt: dict[str, float] = {}
    hus_h: dict[str, float] = {}
    for s in segs:
        q = sum(forbruk.get(h, 0.0) for h in s["til_hus"])
        d = ROR[s["dim"]]
        h_start = h_m if s["fra"] == "M" else h_slutt[s["fra"]]
        tap = friksjonstap(q, d, s["lengde_m"])
        if s["fra"] == "M":
            v = hastighet(q, d)
            tap += P["manifold_K"] * v * v / (2 * G)
        h_slutt[s["id"]] = h_start - tap
        for h in s["til_hus"]:
            hus_h[h] = h_slutt[s["id"]]  # siste segment i stien vinner
    trykk = {}
    trykk_hoyeste = {}
    for h in HUS_IDS:
        q = forbruk.get(h, 0.0)
        hh = hus_h[h] - innforingstap(q)
        trykk[h] = bar(hh - HUS[h]["kote_moh"])
        trykk_hoyeste[h] = bar(hus_h[h] - HUS[h]["hoyeste_punkt_moh"])
    return {"q_tot": q_tot, "h_manifold": h_m, "tap_main": tap_main,
            "trykk": trykk, "trykk_hoyeste": trykk_hoyeste}


def bisect(fun, lo: float, hi: float, n: int = 60) -> float:
    """Største x i [lo, hi] der fun(x) >= 0 (fun avtakende)."""
    if fun(hi) >= 0:
        return hi
    for _ in range(n):
        mid = (lo + hi) / 2
        if fun(mid) >= 0:
            lo = mid
        else:
            hi = mid
    return lo


def likt_forbruk(q: float) -> dict:
    return {h: q for h in HUS_IDS}


# ---------------------------------------------------------------- scenarioer
def scenario_tabeller(alt: str, dim_overstyr=None) -> dict:
    stat = beregn(alt, likt_forbruk(0.0), dim_overstyr)
    dim = beregn(alt, likt_forbruk(P["dim_forbruk_ls"]), dim_overstyr)
    pmin = P["min_trykk_bar"]
    q_maks = bisect(lambda q: min(beregn(alt, likt_forbruk(q), dim_overstyr)["trykk"].values()) - pmin, 0, 1.0)
    ved_maks = beregn(alt, likt_forbruk(q_maks), dim_overstyr)
    begrensende = min(ved_maks["trykk"], key=ved_maks["trykk"].get)
    beredskap = {}
    for h in HUS_IDS:
        rad = {}
        for mål in P["beredskap_resttrykk_bar"]:
            def f(q, h=h, mål=mål):
                fb = {x: P["bakgrunnsforbruk_ls"] for x in HUS_IDS}
                fb[h] = q
                return beregn(alt, fb, dim_overstyr)["trykk"][h] - mål
            rad[mål] = bisect(f, 0, 8.0)
        beredskap[h] = rad
    return {"statisk": stat, "dim": dim, "q_maks": q_maks, "ved_maks": ved_maks,
            "begrensende": begrensende, "beredskap": beredskap}


def to_samtidig_beredskap(alt: str, hus_a: str, hus_b: str, mål: float) -> float:
    def f(q):
        fb = {x: P["bakgrunnsforbruk_ls"] for x in HUS_IDS}
        fb[hus_a] = q
        fb[hus_b] = q
        r = beregn(alt, fb)["trykk"]
        return min(r[hus_a], r[hus_b]) - mål
    return bisect(f, 0, 6.0)


def dimensjonsvalg_A() -> dict:
    """Maks likt forbruk (alle hus) før huset selv får 2 bar, for 32/40/50 mm."""
    ut = {}
    for s in DATA["alternativer"]["A"]["segmenter"]:
        if s["fra"] != "M":
            continue
        hus = s["til_hus"][0]
        rad = {}
        for dim in (["32", "40", "50"] if s["id"] != "A-NN" else ["40", "50", "63"]):
            def f(q, s=s, dim=dim, hus=hus):
                return beregn("A", likt_forbruk(q), {s["id"]: dim})["trykk"][hus] - P["min_trykk_bar"]
            stat = beregn("A", likt_forbruk(0), {s["id"]: dim})["trykk"][hus]
            dimr = beregn("A", likt_forbruk(P["dim_forbruk_ls"]), {s["id"]: dim})["trykk"][hus]
            rad[dim] = (bisect(f, 0, 1.5), dimr, stat)
        ut[s["id"]] = (hus, rad)
    return ut


def mengder(alt: str) -> dict:
    m: dict[str, float] = {MAIN["dim"]: MAIN["lengde_m"]}
    for s in DATA["alternativer"][alt]["segmenter"]:
        m[s["dim"]] = m.get(s["dim"], 0.0) + s["lengde_m"]
    return dict(sorted(m.items(), key=lambda kv: -int(kv[0])))


def volum_m3(dim: str, lengde: float) -> float:
    d = ROR[dim]
    return math.pi * d * d / 4 * lengde


def trykkstot_m(q_ls: float, dim: str) -> float:
    """Joukowsky: maks trykkstigning ved momentan stenging (m)."""
    k_vann, e_pe = 2.1e9, 1.0e9  # Pa; E for PE100 ved lav temperatur, korttid
    sdr = 11
    a = math.sqrt((k_vann / 1000.0) / (1 + k_vann / e_pe * (sdr - 2)))
    return a * hastighet(q_ls, ROR[dim]) / G, a


# ---------------------------------------------------------------- rapport
def f1(x):
    return f"{x:.1f}".replace(".", ",")


def f2(x):
    return f"{x:.2f}".replace(".", ",")


def rapport() -> tuple[str, dict]:
    L = []
    w = L.append
    w("# Beregningsresultater\n")
    w("> Generert av `beregninger/hydraulikk.py` fra `beregninger/data.json`. Ikke rediger for hånd – endre data og kjør skriptet på nytt.\n")
    w("## Forutsetninger\n")
    w(f"- Dimensjonerende vannstand i Pollvannet: **{f1(P['dim_vannstand_moh'])} moh.** (målt vannflate {f1(P['kilde_vannstand_moh'])} moh. minus margin).")
    w(f"- Hovedledning PE100-RC SDR11 Ø90, {MAIN['lengde_m']:.0f} m, innvendig Ø{f1(ROR['90']*1000)} mm.")
    w(f"- Friksjon: Darcy-Weisbach/Colebrook, ruhet {P['ruhet_mm']} mm, vann ca. 5 °C, +{int(P['tillegg_enkelttap_andel']*100)} % for enkelttap.")
    w(f"- Inntaksfilter {f1(P['filtertap_m_ved_3ls'])} m tap ved 3 l/s; manifold K={P['manifold_K']}; husinnføring {f1(P['husinnforing_tap_m_ved_025ls'])} m tap ved 0,25 l/s.")
    w(f"- Trykk er oppgitt **ved husets innføring på terrengkote** (før trykkreduksjonsventil). Hver etasje opp gir ca. 0,3 bar mindre.")
    w(f"- Dimensjonerende samtidig forbruk: alle 12 husstander × {f2(P['dim_forbruk_ls'])} l/s = {f2(12*P['dim_forbruk_ls'])} l/s (svært konservativt).")
    w(f"- Minimum krav: {f1(P['min_trykk_bar'])} bar ved innføring.\n")

    w("## Traseer fra Norgeskart\n")
    w("Høydeprofiler eksportert fra norgeskart.no (Kartverket), NN2000. Negative høyder er dybde i sjø. \"Uten data\" er strekning der kartet ikke har høyde, i praksis tørrfall og fjære.\n")
    w("| Husstand | Lengde (m) | Slutt (moh.) | Høyeste (moh.) | Dypeste (moh.) | Uten data (m) | Kote brukt (moh.) |")
    w("|---|---:|---:|---:|---:|---:|---:|")
    sett = set()
    for h in DATA["husstander"]:
        rel = h.get("profil_csv")
        if not rel or rel in sett:
            continue
        sett.add(rel)
        t = TRASE[rel]
        navn = h["navn"] if h["id"] != "NN1" else "Nordmannsnes (felles)"
        w(f"| {navn} | {t['lengde']:.0f} | {f1(t['z_slutt'])} | {f1(t['z_maks'])} | {f1(t['z_min'])} | {t['uten_data']:.0f} | {f1(h['kote_moh'])} |")
    w("")
    for h in DATA["husstander"]:
        if h.get("merknad"):
            w(f"- **{h['navn']}:** {h['merknad']}")
    w("")

    res = {alt: scenario_tabeller(alt) for alt in "ABC"}
    summary = {}

    for alt in "ABC":
        r = res[alt]
        w(f"## {DATA['alternativer'][alt]['navn']}\n")
        if "_merknad" in DATA["alternativer"][alt]:
            w(f"> {DATA['alternativer'][alt]['_merknad']}\n")
        w(f"Trykkhøyde ved manifold: statisk {f1(r['statisk']['h_manifold'])} m, ved dimensjonerende forbruk {f1(r['dim']['h_manifold'])} m "
          f"(tap i hovedledning {f1(r['dim']['tap_main'])} m).\n")
        w("| Husstand | Kote moh. | Statisk trykk (bar) | Trykk ved 12 × 0,25 l/s (bar) | Trykk ved høyeste punkt (bar) | Beredskapsuttak ved 3 bar (l/s) | ved 2 bar (l/s) |")
        w("|---|---:|---:|---:|---:|---:|---:|")
        for h in HUS_IDS:
            b = r["beredskap"][h]
            w(f"| {HUS[h]['navn']} | {f1(HUS[h]['kote_moh'])} | {f1(r['statisk']['trykk'][h])} | {f1(r['dim']['trykk'][h])} | "
              f"{f1(r['dim']['trykk_hoyeste'][h])} | {f2(b[3.0])} | {f2(b[2.0])} |")
        w("")
        w(f"**Maks likt forbruk per husstand (alle samtidig) med minst 2 bar overalt: {f2(r['q_maks'])} l/s** "
          f"– begrenses av {HUS[r['begrensende']]['navn']}.\n")
        w("Beredskapsuttak: vannmengde ett hus kan ta ut på fullt-trykk-uttaket når de 11 andre bruker 0,1 l/s hver, "
          "og trykket ved huset fortsatt er 3 bar (god stråle med slange) eller 2 bar.\n")
        summary[alt] = r

    w("## Dimensjonsvalg per husstand (alternativ A)\n")
    w("Hvert hus kan velge dimensjon på egen ledning. Tabellen viser hva valget betyr for huset selv når alle andre har grunnoppsettet.\n")
    w("| Husstand | Lengde (m) | Dim. | Trykk ved 12 × 0,25 l/s (bar) | Maks likt forbruk med 2 bar (l/s) | Volum i egen ledning (l) | Oppholdstid ved 0,4 m³/døgn |")
    w("|---|---:|---|---:|---:|---:|---:|")
    dv = dimensjonsvalg_A()
    for sid, (hus, rad) in dv.items():
        seg = next(s for s in DATA["alternativer"]["A"]["segmenter"] if s["id"] == sid)
        navn = HUS[hus]["navn"] if sid != "A-NN" else "Nordmannsnes (felles, 2 hus)"
        n_hus = len(seg["til_hus"])
        for dim, (qm, pd, ps) in rad.items():
            vol = volum_m3(dim, seg["lengde_m"]) * 1000
            dager = vol / 1000 / (P["dognforbruk_m3_per_husstand"] * n_hus)
            w(f"| {navn} | {seg['lengde_m']:.0f} | {dim} mm | {f1(pd)} | {f2(qm)} | {vol:.0f} | {f1(dager)} døgn |")
    w("")

    w("## To beredskapsuttak samtidig\n")
    for alt in "ABC":
        q3 = to_samtidig_beredskap(alt, "RHK", "P9", 3.0)
        q2 = to_samtidig_beredskap(alt, "RHK", "P9", 2.0)
        w(f"- Alternativ {alt}: Russehamnklubben og Pollen 9 (de to høyeste) samtidig, øvrige 0,1 l/s: "
          f"**{f2(q3)} l/s hver ved 3 bar**, {f2(q2)} l/s hver ved 2 bar.")
    w("")

    w("## Tap i hovedledningen som funksjon av samlet forbruk\n")
    w("| Samlet forbruk (l/s) | Hastighet (m/s) | Tap hovedledning + filter (m) | Trykkhøyde ved manifold (m) |")
    w("|---:|---:|---:|---:|")
    for q in [0, 0.5, 1, 1.5, 2, 3, 4, 5, 6]:
        t = friksjonstap(q, ROR["90"], MAIN["lengde_m"]) + filtertap(q)
        w(f"| {f1(q)} | {f2(hastighet(q, ROR['90']))} | {f1(t)} | {f1(P['dim_vannstand_moh']-t)} |")
    w("")

    w("## Rørmengder per alternativ (meter)\n")
    dims = ["90", "63", "50", "40", "32"]
    w("| Alternativ | " + " | ".join(f"Ø{d}" for d in dims) + " | Sum |")
    w("|---|" + "---:|" * (len(dims) + 1))
    for alt in "ABC":
        m = mengder(alt)
        w(f"| {alt} | " + " | ".join(f"{m.get(d, 0):.0f}" for d in dims) + f" | {sum(m.values()):.0f} |")
    w("\nTillegg for slakk ved manifold (løfting), landtak og kapp: regn 5–10 % ekstra ved bestilling.\n")

    w("## Vannvolum og oppholdstid\n")
    vm = volum_m3("90", MAIN["lengde_m"])
    w(f"- Hovedledningen rommer **{f1(vm)} m³**. Ved 12 husstander × 0,4 m³/døgn ({f1(12*0.4)} m³/døgn) er oppholdstiden ca. **{f1(vm/(12*0.4))} døgn**; "
      f"med bare 3 husstander i bruk (vinter) ca. {f1(vm/(3*0.4))} døgn.")
    w(f"- En permanent spylestrøm på 0,05 l/s ved manifolden (4,3 m³/døgn) halverer oppholdstiden i hovedledningen og holder vannet i bevegelse om vinteren.\n")

    w("## Trykkstøt (Joukowsky, momentan stenging)\n")
    for q, dim, txt in [(0.5, "32", "32 mm stikkledning, 0,5 l/s"), (1.0, "32", "32 mm stikkledning, 1,0 l/s (beredskapsuttak)"),
                        (3.0, "90", "hovedledning, 3 l/s")]:
        dh, a = trykkstot_m(q, dim)
        w(f"- {txt}: Δh ≈ {dh:.0f} m ({f1(bar(dh))} bar), bølgehastighet a ≈ {a:.0f} m/s.")
    dyp = min(t["z_min"] for t in TRASE.values()) if TRASE else P["manifold_kote_moh"]
    w(f"- Dypeste punkt i nettet: {f1(dyp)} moh. (Nordmannsnes-ledningen). Innvendig overtrykk der er ca. {f1(bar(P['kilde_vannstand_moh'] - dyp))} bar, "
      f"men sjøen presser utenfra med ca. {f1(-dyp * 1.025 / M_PER_BAR)} bar. Røret belastes derfor med ca. {f1(bar(P['kilde_vannstand_moh'] - dyp) + dyp * 1.025 / M_PER_BAR)} bar netto, som er godt innenfor PN16.")
    stat_m = bar(P["kilde_vannstand_moh"] - P["manifold_kote_moh"])
    w(f"- Statisk innvendig trykk ved manifolden ({f1(P['manifold_kote_moh'])} moh.): ca. {f1(stat_m)} bar. "
      "Med langsom stenging (> 5–10 s) blir trykkstøtet en brøkdel av verdiene over. "
      "Hurtigstengende ventiler (magnetventiler, kvartomdreining smekket igjen) på beredskapsuttaket kan gi trykk over PN16 og skal unngås.\n")
    return "\n".join(L), summary


# ---------------------------------------------------------------- figurer
def figurer(summary: dict) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib mangler – hopper over figurer")
        return
    FIG.mkdir(exist_ok=True)
    TXT, TXT2, GRID = "#191919", "#666666", "#e3e3e3"
    S1, S2, S3 = "#257de0", "#f47230", "#00b894"
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "text.color": TXT,
        "axes.labelcolor": TXT2, "axes.edgecolor": GRID, "xtick.color": TXT2,
        "ytick.color": TXT2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "none",
    })

    def lagre(fig, navn):
        fig.savefig(FIG / navn, format="svg", bbox_inches="tight")
        import os
        if os.environ.get("PNG_PREVIEW"):
            fig.savefig(Path(os.environ["PNG_PREVIEW"]) / navn.replace(".svg", ".png"), dpi=80, bbox_inches="tight")
        plt.close(fig)

    # 1 Hovedledning: høydeprofil og trykklinje
    prof = MAIN["profil"]
    x = [p[0] for p in prof]
    z = [p[1] for p in prof]
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.fill_between(x, z, -8, color="#efe6d8", lw=0)
    ax.plot(x, z, color=TXT2, lw=1.5, label="Terreng / sjøbunn (forenklet)")
    hs = P["dim_vannstand_moh"]
    ax.plot([0, MAIN["lengde_m"]], [hs, hs], color=S1, lw=2, label="Statisk trykklinje (ingen forbruk)")
    for q, c, lab in [(3.0, S2, "Trykklinje ved 3,0 l/s (12 × 0,25)"), (5.0, S3, "Trykklinje ved 5,0 l/s")]:
        tap = friksjonstap(q, ROR["90"], MAIN["lengde_m"])
        ax.plot([0, MAIN["lengde_m"]], [hs - filtertap(q), hs - filtertap(q) - tap], color=c, lw=2, label=lab)
    ax.axhline(0, color=GRID, lw=1)
    ax.set_xlabel("Avstand fra inntak (m)")
    ax.set_ylabel("Kote (moh.)")
    ax.set_title("Hovedledning Ø90 Pollvannet–manifold: høydeprofil og trykklinjer", loc="left", fontsize=11)
    ax.annotate("Inntak Pollvannet 102,2 moh.", (0, 102.2), (60, 106), fontsize=9, color=TXT2)
    ax.annotate("Manifold\n(under vann)", (MAIN["lengde_m"], -4), (2250, 14), fontsize=9, color=TXT2,
                arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
    ax.set_ylim(-8, 118)
    ax.set_xlim(0, MAIN["lengde_m"] + 30)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    lagre(fig, "hoydeprofil-hovedledning.svg")

    # 2 Høydeprofiler stikkledninger (små multipler) fra Norgeskart-CSV
    hus_m_prof = []
    sett = set()
    for h in DATA["husstander"]:
        if h.get("profil_csv") and h["profil_csv"] not in sett:
            sett.add(h["profil_csv"])
            hus_m_prof.append(h)
    n = len(hus_m_prof)
    cols = 4
    rows = math.ceil(n / cols)
    fig, axs = plt.subplots(rows, cols, figsize=(12, 2.5 * rows))
    for ax, h in zip(axs.flat, hus_m_prof):
        t = TRASE[h["profil_csv"]]
        xs = t["avst"]
        zs = [p[2] for p in t["pts"]]
        # sammenhengende biter (None = mangler data)
        bit_x, bit_z = [], []
        for x, z in zip(xs + [None], zs + [None]):
            if z is None:
                if bit_x:
                    ax.fill_between(bit_x, bit_z, [min(0, min(bit_z)) - 1] * len(bit_x),
                                    where=[zz >= 0 for zz in bit_z], color="#efe6d8", lw=0)
                    ax.fill_between(bit_x, bit_z, [0] * len(bit_x), where=[zz < 0 for zz in bit_z],
                                    color="#dcebf7", lw=0)
                    ax.plot(bit_x, bit_z, color=S1, lw=2)
                bit_x, bit_z = [], []
            else:
                bit_x.append(x)
                bit_z.append(z)
        # strekninger uten data
        for i in range(len(xs) - 1):
            if zs[i] is None or zs[i + 1] is None:
                ax.axvspan(xs[i], xs[i + 1], color="#7fbf9e", alpha=0.35, lw=0)
        ax.axhline(0, color=TXT2, lw=0.8)
        ax.axhline(h["kote_moh"], color=S2, lw=1, ls="--")
        navn = h["navn"] if h["id"] != "NN1" else "Nordmannsnes (felles)"
        ax.set_title(f"{navn} – {t['lengde']:.0f} m", loc="left", fontsize=9.5)
        ax.tick_params(labelsize=8)
        lo = min(-6, t["z_min"] - 1)
        ax.set_ylim(lo, max(22, t["z_maks"] + 2))
    for ax in list(axs.flat)[n:]:
        ax.axis("off")
    fig.supylabel("Kote (moh., NN2000)", color=TXT2, fontsize=9)
    fig.supxlabel("Avstand fra manifold (m)", color=TXT2, fontsize=9)
    fig.suptitle("Høydeprofiler stikkledninger (Norgeskart). Grønt felt: ingen høydedata (tørrfall/fjære). Stiplet: kote brukt for huset.",
                 x=0.01, ha="left", fontsize=10.5)
    fig.tight_layout()
    lagre(fig, "hoydeprofiler-stikkledninger.svg")

    # 2b Traseer i plan (UTM33): oversikt + utsnitt Pollen
    farger = {"Pollholmen": S3, "Pollen": S1, "Russehamn": "#f2a600", "Nordmannsnes": "#ec4647"}
    offs = {"P2": (-6, -12), "P6": (-6, -4), "P8": (8, -4), "PK": (8, 4), "P10": (8, -8), "P5": (-6, 6),
            "P9": (8, 0), "P5725": (8, -4), "P17": (8, -4), "RHK": (8, 2), "NN1": (-60, 10)}
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7.2), gridspec_kw={"width_ratios": [1.5, 1]})

    def tegn(ax, merk):
        x0 = y0 = None
        for h in hus_m_prof:
            t = TRASE[h["profil_csv"]]
            xs = [p[0] for p in t["pts"]]
            ys = [p[1] for p in t["pts"]]
            c = farger.get(h["omrade"], S1)
            for i in range(len(xs) - 1):
                if t["pts"][i][2] is None or t["pts"][i + 1][2] is None:
                    ax.plot(xs[i:i + 2], ys[i:i + 2], color="#7fbf9e", lw=7, alpha=0.5, solid_capstyle="butt")
            ax.plot(xs, ys, color=c, lw=2)
            ax.plot(xs[-1], ys[-1], "s", color=TXT, ms=6)
            if h["id"] in merk:
                navn = h["navn"] if h["id"] != "NN1" else "Nordmannsnes (2 hus)"
                o = offs.get(h["id"], (6, 4))
                ax.annotate(f"{navn} · {f1(h['kote_moh'])} moh.", (xs[-1], ys[-1]), o, ha="right" if o[0] < 0 else "left",
                            textcoords="offset points", fontsize=8.5, color=TXT)
            x0, y0 = xs[0], ys[0]
        ax.plot(x0, y0, "o", ms=12, mfc="white", mec=TXT, mew=2, zorder=5)
        ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_color(GRID)
        ax.grid(False)
        return x0, y0

    def malestokk(ax, lengde):
        xmin, xmax = ax.get_xlim(); ymin, ymax = ax.get_ylim()
        sx, sy = xmin + (xmax - xmin) * 0.05, ymin + (ymax - ymin) * 0.05
        ax.plot([sx, sx + lengde], [sy, sy], color=TXT, lw=3)
        ax.text(sx + lengde / 2, sy + (ymax - ymin) * 0.02, f"{lengde} m", ha="center", fontsize=9)
        ax.annotate("N", (xmin + (xmax - xmin) * 0.05, ymax - (ymax - ymin) * 0.04),
                    (xmin + (xmax - xmin) * 0.05, ymax - (ymax - ymin) * 0.16), ha="center", fontsize=11,
                    fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=TXT, lw=1.5))

    x0, y0 = tegn(ax1, {"RHK", "NN1"})
    ax1.annotate("Manifold", (x0, y0), (-60, -16), textcoords="offset points", fontsize=9, fontweight="bold")
    pad = 120
    ax1.set_xlim(ax1.get_xlim()[0] - pad, ax1.get_xlim()[1] + pad)
    ax1.set_ylim(ax1.get_ylim()[0] - pad, ax1.get_ylim()[1] + pad)
    zx = (x0 - 160, x0 + 380); zy = (y0 - 500, y0 + 240)
    from matplotlib.patches import Rectangle
    ax1.add_patch(Rectangle((zx[0], zy[0]), zx[1] - zx[0], zy[1] - zy[0], fill=False, ec=TXT2, ls="--", lw=1))
    ax1.text(zx[0], zy[1] + 25, "Utsnitt til høyre", fontsize=8.5, color=TXT2)
    malestokk(ax1, 500)
    ax1.set_title("Oversikt", loc="left", fontsize=10.5)

    tegn(ax2, {"P2", "P6", "P8", "PK", "P10", "P5", "P9", "P5725", "P17"})
    ax2.annotate("Manifold\n−2,5 moh.", (x0, y0), (-62, 6), textcoords="offset points", fontsize=9, fontweight="bold")
    ax2.set_xlim(*zx); ax2.set_ylim(*zy)
    malestokk(ax2, 100)
    ax2.set_title("Utsnitt Pollen / Pollholmen", loc="left", fontsize=10.5)
    from matplotlib.lines import Line2D
    hnd = [Line2D([], [], color=c, lw=2, label=k) for k, c in farger.items()]
    hnd.append(Line2D([], [], color="#7fbf9e", lw=7, alpha=0.5, label="Ingen høydedata (tørrfall/fjære)"))
    fig.legend(handles=hnd, frameon=False, fontsize=9, loc="lower center", ncol=5)
    fig.suptitle("Stikkledninger i plan (EUREF89 UTM33). Traseer fra Norgeskart. Hovedledningen er ikke med.",
                 x=0.01, ha="left", fontsize=11)
    fig.tight_layout(rect=(0, 0.05, 1, 0.96))
    lagre(fig, "traseer-plan.svg")

    # 3 Trykk per hus, alternativ A
    r = summary["A"]
    navn = [HUS[h]["navn"] for h in HUS_IDS]
    ys = range(len(HUS_IDS))
    fig, ax = plt.subplots(figsize=(9, 5.2))
    stat = [r["statisk"]["trykk"][h] for h in HUS_IDS]
    dim = [r["dim"]["trykk"][h] for h in HUS_IDS]
    ax.barh([y + 0.2 for y in ys], stat, height=0.36, color=S1, label="Statisk (ingen forbruk)")
    ax.barh([y - 0.2 for y in ys], dim, height=0.36, color=S2, label="Alle 12 hus × 0,25 l/s samtidig")
    for y, v in zip(ys, dim):
        ax.text(v + 0.1, y - 0.2, f1(v), va="center", fontsize=8, color=TXT)
    ax.axvline(P["min_trykk_bar"], color=TXT, lw=1, ls="--")
    ax.text(P["min_trykk_bar"] + 0.08, -0.75, "Krav 2 bar", fontsize=8, color=TXT)
    ax.axvline(16, color=TXT2, lw=0.8, ls=":")
    ax.set_yticks(list(ys), navn)
    ax.invert_yaxis()
    ax.set_xlabel("Trykk ved husets innføring (bar)")
    ax.set_xlim(0, 12)
    ax.set_title("Alternativ A (radiell): trykk ved hver husstand", loc="left", fontsize=11, pad=24)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2)
    ax.grid(axis="y", visible=False)
    lagre(fig, "trykk-per-husstand-alt-A.svg")

    # 4 Trykk ved verste hus som funksjon av likt forbruk, A/B/C
    fig, ax = plt.subplots(figsize=(8, 4.2))
    qs = [i / 100 for i in range(0, 61)]
    for alt, c in zip("ABC", [S1, S2, S3]):
        ps = [min(beregn(alt, likt_forbruk(q))["trykk"].values()) for q in qs]
        ax.plot(qs, ps, color=c, lw=2, label=f"Alternativ {alt}")
    ax.axhline(2, color=TXT, lw=1, ls="--")
    ax.axvline(0.25, color=TXT2, lw=0.8, ls=":")
    ax.text(0.255, 9.2, "0,25 l/s per hus", fontsize=8, color=TXT2)
    ax.text(0.005, 2.15, "Krav 2 bar", fontsize=8, color=TXT)
    ax.set_xlabel("Likt forbruk per husstand, alle 12 samtidig (l/s)")
    ax.set_ylabel("Laveste trykk i nettet (bar)")
    ax.set_ylim(0, 10)
    ax.set_xlim(0, 0.6)
    ax.set_title("Laveste trykk ved økende samtidig forbruk", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8.5)
    lagre(fig, "kapasitet-alternativer.svg")

    # 5 Beredskapsuttak per hus (A)
    fig, ax = plt.subplots(figsize=(9, 5.2))
    b3 = [r["beredskap"][h][3.0] for h in HUS_IDS]
    b2 = [r["beredskap"][h][2.0] for h in HUS_IDS]
    ax.barh([y - 0.2 for y in ys], b3, height=0.36, color=S1, label="ved 3 bar restrykk")
    ax.barh([y + 0.2 for y in ys], b2, height=0.36, color=S3, label="ved 2 bar restrykk")
    for y, v in zip(ys, b3):
        ax.text(v + 0.03, y - 0.2, f2(v), va="center", fontsize=8, color=TXT)
    ax.set_yticks(list(ys), navn)
    ax.invert_yaxis()
    ax.set_xlabel("Tilgjengelig vannmengde på fullt-trykk-uttaket (l/s)")
    ax.set_title("Beredskapsuttak: ett hus, øvrige 11 bruker 0,1 l/s (alt. A)", loc="left", fontsize=11, pad=24)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2)
    ax.grid(axis="y", visible=False)
    lagre(fig, "beredskapsuttak-alt-A.svg")


def main():
    tekst, summary = rapport()
    (ROOT / "resultater.md").write_text(tekst + "\n", encoding="utf-8")
    figurer(summary)
    print(tekst)


if __name__ == "__main__":
    main()

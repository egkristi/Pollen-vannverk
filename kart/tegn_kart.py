#!/usr/bin/env python3
"""Tegner kartene for Pollen vannverk fra tracet kartgrunnlag og traseene.

Inndata:
  kart/data/*.geojson                 kartgrunnlag (land, innsjø, tørrfall, bygninger), tracet fra norgeskart.no
  beregninger/hoydeprofiler/*.csv     traseer (EUREF89 UTM33) fra Norgeskart
  beregninger/data.json               husstander (navn, kote, område)

Utdata (SVG):
  figurer/kart-oversikt.svg, figurer/kart-pollen.svg, figurer/kart-russehamn-nordmannsnes.svg

Kjøres av CI. Kartgrunnlag © Kartverket (norgeskart.no), CC BY 4.0.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402

ROT = Path(__file__).resolve().parent.parent
KART = ROT / "kart" / "data"
FIG = ROT / "figurer"
DATA = json.loads((ROT / "beregninger" / "data.json").read_text(encoding="utf-8"))

HAV, LAND, TORR, INNSJO, BYGG = "#cfe4f3", "#f1ebdf", "#9fd0b4", "#9cc7ea", "#8a5a2b"
TXT, TXT2 = "#191919", "#555555"
FARGE = {"hoved": "#1f5fbf", "Pollholmen": "#00a37a", "Pollen": "#2f8de4", "Russehamn": "#e39a00", "Nordmannsnes": "#e0473a"}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "svg.fonttype": "none",
                     "svg.hashsalt": "pollen-vannverk-kart"})


def f1(x):
    return f"{x:.1f}".replace(".", ",")


def les_geojson(navn: str) -> list:
    f = KART / f"{navn}.geojson"
    if not f.exists():
        return []
    return [ft["geometry"] for ft in json.loads(f.read_text(encoding="utf-8"))["features"]]


def polygon_path(geom: dict) -> MPath:
    verts, codes = [], []
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for poly in polys:
        for ring in poly:
            verts.extend(ring)
            codes.extend([MPath.MOVETO] + [MPath.LINETO] * (len(ring) - 2) + [MPath.CLOSEPOLY])
    return MPath(verts, codes)


def tegn_lag(ax, navn: str, farge: str, kant: str | None = None, lw: float = 0.0, z: int = 1):
    for g in les_geojson(navn):
        ax.add_patch(PathPatch(polygon_path(g), facecolor=farge, edgecolor=kant or farge, lw=lw, zorder=z))


def les_trase(rel: str) -> list:
    with open(ROT / "beregninger" / rel, encoding="utf-8") as fh:
        return [(float(r["x"]), float(r["y"])) for r in csv.DictReader(fh) if r.get("x")]


def husstander() -> list:
    ut, sett = [], set()
    for h in DATA["husstander"]:
        if h["profil_csv"] in sett:
            continue
        sett.add(h["profil_csv"])
        ut.append(h)
    return ut


def malestokk(ax, bbox, lengde):
    x0, y0, x1, y1 = bbox
    sx, sy = x0 + (x1 - x0) * 0.03, y0 + (y1 - y0) * 0.04
    for i in range(4):
        ax.add_patch(plt.Rectangle((sx + i * lengde / 4, sy), lengde / 4, (y1 - y0) * 0.008,
                                   facecolor=TXT if i % 2 == 0 else "white", edgecolor=TXT, lw=0.8, zorder=20))
    ax.text(sx, sy + (y1 - y0) * 0.018, "0", fontsize=8, ha="center", zorder=20)
    ax.text(sx + lengde, sy + (y1 - y0) * 0.018, f"{lengde} m", fontsize=8, ha="center", zorder=20)


def nordpil(ax, bbox, nede=False):
    x0, y0, x1, y1 = bbox
    x, y = x1 - (x1 - x0) * 0.04, (y0 + (y1 - y0) * 0.2) if nede else (y1 - (y1 - y0) * 0.06)
    ax.annotate("N", (x, y), (x, y - (y1 - y0) * 0.1), ha="center", va="top", fontsize=11, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", color=TXT, lw=1.5), zorder=20)


def ramme(ax, bbox, steg):
    x0, y0, x1, y1 = bbox
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    xt = [x for x in range(int(x0 // steg + 1) * steg, int(x1), steg)]
    yt = [y for y in range(int(y0 // steg + 1) * steg, int(y1), steg)]
    ax.set_xticks(xt, [f"{x:,}".replace(",", " ") for x in xt], fontsize=7, color=TXT2)
    ax.set_yticks(yt, [f"{y:,}".replace(",", " ") for y in yt], fontsize=7, color=TXT2, rotation=90, va="center")
    ax.grid(color="white", lw=0.5, alpha=0.6, zorder=2)
    ax.tick_params(length=2)
    for sp in ax.spines.values():
        sp.set_color("#999999")


def nytt_kart(bbox, bredde_tommer, lag: str, tittel: str):
    x0, y0, x1, y1 = bbox
    hoyde = bredde_tommer * (y1 - y0) / (x1 - x0)
    fig = plt.figure(figsize=(bredde_tommer + 0.6, hoyde + 1.0))
    ax = fig.add_axes([0.5 / (bredde_tommer + 0.6), 0.45 / (hoyde + 1.0),
                       bredde_tommer / (bredde_tommer + 0.6), hoyde / (hoyde + 1.0)])
    ax.set_facecolor(HAV)
    tegn_lag(ax, f"{lag}_land", LAND, "#b9ad99", 0.4, 2)
    tegn_lag(ax, f"{lag}_torrfall", TORR, TORR, 0.0, 3)
    tegn_lag(ax, f"{lag}_innsjo", INNSJO, "#6f9cc4", 0.4, 3)
    if lag == "detalj":
        tegn_lag(ax, "detalj_bygninger", BYGG, BYGG, 0.2, 6)
    fig.text(0.5 / (bredde_tommer + 0.6), 1 - 0.32 / (hoyde + 1.0), tittel, fontsize=11, fontweight="bold", color=TXT)
    fig.text(0.5 / (bredde_tommer + 0.6), 0.12 / (hoyde + 1.0),
             "Kartgrunnlag tracet fra norgeskart.no, © Kartverket (CC BY 4.0). Traseer: Norgeskart-høydeprofiler. "
             "Koordinater EUREF89 UTM33 (m).", fontsize=7, color=TXT2)
    return fig, ax


def tegn_traseer(ax, med_navn: set, offs: dict, tykk=1.0, endepunkt=True):
    hoved = les_trase(DATA["hovedledning"]["profil_csv"])
    ax.plot(*zip(*hoved), color=FARGE["hoved"], lw=3.2 * tykk, solid_capstyle="round", zorder=8)
    for h in husstander():
        pts = les_trase(h["profil_csv"])
        lw = (2.0 if h["omrade"] in ("Nordmannsnes", "Russehamn") else 1.5) * tykk
        ax.plot(*zip(*pts), color=FARGE[h["omrade"]], lw=lw, solid_capstyle="round", zorder=9)
        if endepunkt:
            ax.plot(*pts[-1], "s", color=TXT, ms=4.5 * tykk, zorder=11)
        if h["id"] in med_navn:
            navn = h["navn"] if h["id"] != "NN1" else "Nordmannsnes (2 hus)"
            o = offs.get(h["id"], (6, 2))
            ax.annotate(f"{navn}\n{f1(h['kote_moh'])} moh.", pts[-1], o, textcoords="offset points", fontsize=8,
                        ha="right" if o[0] < 0 else "left", va="center", color=TXT, zorder=12,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    m = les_trase(husstander()[0]["profil_csv"])[0]
    ax.plot(*m, "o", ms=9 * tykk, mfc="white", mec=TXT, mew=2, zorder=13)
    return hoved, m


def tegnforklaring(ax, loc="lower right", med_bygg=False):
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    h = [Line2D([], [], color=FARGE["hoved"], lw=3, label="Hovedledning Ø90"),
         Line2D([], [], color=FARGE["Pollen"], lw=1.6, label="Stikkledning Pollen"),
         Line2D([], [], color=FARGE["Pollholmen"], lw=1.6, label="Stikkledning Pollholmen"),
         Line2D([], [], color=FARGE["Russehamn"], lw=2, label="Russehamnklubben"),
         Line2D([], [], color=FARGE["Nordmannsnes"], lw=2, label="Nordmannsnes"),
         Line2D([], [], marker="o", ls="", ms=8, mfc="white", mec=TXT, mew=2, label="Fordelingsmanifold"),
         Patch(facecolor=TORR, label="Tørrfall (fra sjøkart)"), Patch(facecolor=INNSJO, edgecolor="#6f9cc4", label="Innsjø")]
    if med_bygg:
        h.append(Patch(facecolor=BYGG, label="Bygning"))
    ax.legend(handles=h, loc=loc, fontsize=7.5, framealpha=0.9, facecolor="white", edgecolor="#cccccc").set_zorder(30)


def lagre(fig, navn):
    fig.savefig(FIG / navn, format="svg", metadata={"Date": None})
    plt.close(fig)


def stedsnavn(ax, navn):
    for tekst, x, y, kursiv, st in navn:
        ax.text(x, y, tekst, fontsize=st, color="#2a5d8f" if kursiv else TXT2, style="italic" if kursiv else "normal",
                ha="center", va="center", zorder=7)


def main():
    # 1 Oversikt
    bbox = (791200, 7819950, 795250, 7823350)
    fig, ax = nytt_kart(bbox, 9.0, "oversikt", "Pollen vannverk – oversikt")
    hoved, m = tegn_traseer(ax, {"NN1"}, {"NN1": (-10, -16)}, tykk=0.8)
    ax.annotate("Inntak Pollvannet", hoved[0], (8, -10), textcoords="offset points", fontsize=8.5, fontweight="bold", zorder=12)
    ax.annotate("Manifold", m, (-14, 10), textcoords="offset points", fontsize=8.5, fontweight="bold", ha="right", zorder=12)
    stedsnavn(ax, [("Pollvannet", 792060, 7820330, True, 9), ("Innerpollen", 793030, 7821350, True, 9),
                   ("Pollholmen", 793010, 7822050, False, 9), ("Pollen", 793330, 7822380, True, 8.5),
                   ("Russehamnklubben", 793330, 7823120, False, 8.5), ("Nordmannsnes", 794860, 7823060, False, 8.5),
                   ("Kobbebukta", 792350, 7822430, True, 8.5), ("Store Kvalfjord", 795000, 7820900, True, 8.5)])
    ramme(ax, bbox, 500)
    malestokk(ax, bbox, 1000)
    nordpil(ax, bbox)
    tegnforklaring(ax, "lower right")
    lagre(fig, "kart-oversikt.svg")

    # 2 Pollen / Pollholmen
    bbox = (792880, 7822120, 793620, 7823030)
    fig, ax = nytt_kart(bbox, 7.5, "detalj", "Pollen og Pollholmen – stikkledninger og manifold")
    offs = {"P2": (-8, 0), "P6": (-8, 0), "P8": (8, -4), "PK": (8, 6), "P10": (8, -4), "P5": (8, 4), "P9": (8, 0),
            "P5725": (8, 0), "P17": (8, 0), "RHK": (8, 0)}
    _, m = tegn_traseer(ax, {"P2", "P6", "P8", "PK", "P10", "P5", "P9", "P5725", "P17", "RHK"}, offs)
    ax.annotate("Manifold (ca. 3 m dybde)", m, (-12, 14), textcoords="offset points", fontsize=8.5, fontweight="bold",
                ha="right", zorder=12, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    stedsnavn(ax, [("Pollen", 793260, 7822400, True, 10), ("Pollholmen", 793000, 7822300, False, 10),
                   ("Russehamnklubben", 793540, 7822960, False, 9), ("Svingen", 793395, 7822655, False, 8),
                   ("Bollu", 793430, 7822470, False, 8), ("Bukta", 793330, 7822260, True, 8),
                   ("Olgobollu", 793040, 7822700, True, 8)])
    ramme(ax, bbox, 100)
    malestokk(ax, bbox, 200)
    nordpil(ax, bbox, nede=True)
    tegnforklaring(ax, "upper left", med_bygg=True)
    lagre(fig, "kart-pollen.svg")

    # 3 Russehamn – Nordmannsnes
    bbox = (793050, 7822480, 795030, 7823180)
    fig, ax = nytt_kart(bbox, 10.0, "detalj", "Russehamnklubben og Nordmannsnes")
    _, m = tegn_traseer(ax, {"RHK", "NN1"}, {"RHK": (8, 6), "NN1": (-14, 24)}, endepunkt=True)
    ax.annotate("Manifold", m, (-10, -12), textcoords="offset points", fontsize=8.5, fontweight="bold", ha="right", zorder=12)
    stedsnavn(ax, [("Russehamnklubben", 793420, 7823010, False, 9), ("Russehamna", 793650, 7822820, True, 8.5),
                   ("Vintersetbukta", 794200, 7822850, True, 9), ("Vinterset", 794150, 7822560, False, 8.5),
                   ("Nordmannsnes", 794780, 7823000, False, 9), ("Ytterbukta", 794650, 7822840, True, 8)])
    ramme(ax, bbox, 250)
    malestokk(ax, bbox, 300)
    nordpil(ax, bbox)
    tegnforklaring(ax, "upper center", med_bygg=True)
    lagre(fig, "kart-russehamn-nordmannsnes.svg")
    print("Kart tegnet: kart-oversikt.svg, kart-pollen.svg, kart-russehamn-nordmannsnes.svg")


if __name__ == "__main__":
    main()

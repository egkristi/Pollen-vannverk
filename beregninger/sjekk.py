#!/usr/bin/env python3
"""Kvalitetssjekk av repoet. Brukes av CI og kan kjøres lokalt.

Sjekker:
- at data.json er gyldig og at alle høydeprofiler (CSV) finnes og kan leses
- at lengdene i data.json stemmer med CSV-filene (innenfor 1 %)
- at alle segmenter peker på eksisterende segmenter/husstander
- at alle relative lenker i .md-filene peker på filer som finnes
- at kartdataene (GeoJSON) er gyldige
- at det ikke står igjen ufylte maler ({{...}}) i genererte SVG-er

Avslutter med kode 1 ved feil.
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
B = ROT / "beregninger"
feil: list[str] = []


def lengde_csv(rel: str) -> float:
    with open(B / rel, encoding="utf-8") as fh:
        pts = [(float(r["x"]), float(r["y"])) for r in csv.DictReader(fh) if r.get("x")]
    if len(pts) < 2:
        feil.append(f"{rel}: for få punkter")
        return 0.0
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def sjekk_data() -> None:
    try:
        d = json.loads((B / "data.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        feil.append(f"data.json er ugyldig JSON: {e}")
        return
    ror = {k for k in d["ror"] if not k.startswith("_")}
    hus = {h["id"] for h in d["husstander"]}
    elementer = [d["hovedledning"]] + d["husstander"]
    for e in elementer:
        rel = e.get("profil_csv")
        navn = e.get("navn", e.get("id"))
        if not rel:
            continue
        if not (B / rel).exists():
            feil.append(f"{navn}: mangler {rel}")
            continue
        L = lengde_csv(rel)
        if L and abs(L - e["lengde_m"]) / L > 0.01:
            feil.append(f"{navn}: lengde_m={e['lengde_m']} avviker fra CSV ({L:.1f} m)")
    for alt, a in d["alternativer"].items():
        ids = set()
        dekket = set()
        for s in a["segmenter"]:
            if s["dim"] not in ror:
                feil.append(f"Alternativ {alt}, {s['id']}: ukjent dimensjon {s['dim']}")
            if s["fra"] != "M" and s["fra"] not in ids:
                feil.append(f"Alternativ {alt}, {s['id']}: 'fra' {s['fra']} er ikke definert før segmentet")
            for h in s["til_hus"]:
                if h not in hus:
                    feil.append(f"Alternativ {alt}, {s['id']}: ukjent husstand {h}")
                dekket.add(h)
            ids.add(s["id"])
        if dekket != hus:
            feil.append(f"Alternativ {alt}: husstander uten tilknytning: {sorted(hus - dekket)}")


def sjekk_lenker() -> None:
    for f in ROT.rglob("*.md"):
        if ".git" in f.parts:
            continue
        tekst = f.read_text(encoding="utf-8")
        for lenke in re.findall(r"\]\(([^)\s]+)\)", tekst):
            if lenke.startswith(("http://", "https://", "mailto:", "#")):
                continue
            mål = (f.parent / lenke.split("#")[0]).resolve()
            if not mål.exists():
                feil.append(f"{f.relative_to(ROT)}: død lenke {lenke}")


def sjekk_kart() -> None:
    for f in sorted((ROT / "kart" / "data").glob("*.geojson")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            feil.append(f"{f.relative_to(ROT)}: ugyldig GeoJSON ({e})")
            continue
        for ft in d.get("features", []):
            if ft.get("geometry", {}).get("type") not in ("Polygon", "MultiPolygon"):
                feil.append(f"{f.relative_to(ROT)}: uventet geometri")
                break


def sjekk_figurer() -> None:
    for svg in (ROT / "figurer").glob("*.svg"):
        if "{{" in svg.read_text(encoding="utf-8"):
            feil.append(f"{svg.relative_to(ROT)}: inneholder ufylte maler {{{{...}}}}")


if __name__ == "__main__":
    sjekk_data()
    sjekk_lenker()
    sjekk_kart()
    sjekk_figurer()
    if feil:
        print("Feil funnet:")
        for f in feil:
            print(f"  - {f}")
        sys.exit(1)
    print("Alle sjekker OK")

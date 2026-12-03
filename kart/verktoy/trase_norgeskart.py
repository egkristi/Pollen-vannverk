#!/usr/bin/env python3
"""Tracer kartgrunnlag (land, sjø, innsjøer, tørrfall og bygninger) fra skjermbilder av norgeskart.no.

Skjermbildene ligger IKKE i repoet. Dette verktøyet kjøres lokalt når kartgrunnlaget skal oppdateres,
og skriver vektordata (GeoJSON, EUREF89 UTM33 / EPSG:25833) til kart/data/. Disse vektorene er det
som brukes av kart/tegn_kart.py og CI.

Georeferanse (kart/verktoy/georeferanse.json):
  Hvert skjermbilde har kjent oppløsning (norgeskart sin UTM33-flisstruktur, 21664 m/px på nivå 0,
  halvert per nivå, og halvert igjen for retina-skjerm) og en forskyvning (X0, Y0) for pikselen øverst
  til venstre. Forskyvningen ble funnet ved å tilpasse endepunktene i høydeprofilene fra Norgeskart til
  bygningene i kartet (topografiske utsnitt), og deretter land/sjø-masker mellom utsnittene
  (oversikt og sjøkart). Se kart/README.md.

Bruk:
  pip install rasterio shapely scipy scikit-image pillow numpy
  python3 kart/verktoy/trase_norgeskart.py --bilder /sti/til/skjermbilder

Kartdata © Kartverket (norgeskart.no), CC BY 4.0.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import rasterio.features
from affine import Affine
from PIL import Image
from scipy import ndimage
from shapely.geometry import mapping, shape
from shapely.ops import unary_union

HER = Path(__file__).resolve().parent
DATA = HER.parent / "data"

UKJENT, SJO, LAND, TORR, BYGG = 0, 1, 2, 3, 4


def klassifiser(a: np.ndarray, type_: str, torr_fra_topo: bool = True) -> np.ndarray:
    r, g, b = (a[..., i].astype(int) for i in range(3))
    k = np.zeros(r.shape, np.uint8)
    # UI-elementer (søkefelt, målestokk, kompass, minikart): store hvite/nøytrale felt
    hvit = (r >= 245) & (g >= 245) & (b >= 245) & ((np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)) < 8)
    lab, n = ndimage.label(hvit)
    ui = np.zeros_like(hvit)
    if n:
        storr = ndimage.sum(hvit, lab, range(1, n + 1))
        objekter = ndimage.find_objects(lab)
        for i, s in enumerate(storr, 1):
            if s > 1500:
                sl = objekter[i - 1]
                y0, y1 = max(sl[0].start - 12, 0), sl[0].stop + 12
                x0, x1 = max(sl[1].start - 12, 0), sl[1].stop + 12
                ui[y0:y1, x0:x1] = True
    if type_ == "sjokart":
        k[(b - r >= 30) & (b > 185)] = SJO
        k[(abs(r - 192) < 16) & (abs(g - 186) < 16) & (abs(b - 144) < 16)] = LAND
        k[(abs(r - 114) < 22) & (abs(g - 168) < 22) & (abs(b - 150) < 22)] = TORR
    else:
        k[(b - r > 20) & (b > 225)] = SJO
        k[(r >= b - 2) & (r > 185)] = LAND
        grunt = (b - r >= 8) & (b - r <= 20) & (g - r >= 6) & (b >= 208) & (b <= 238)
        k[grunt] = TORR if torr_fra_topo else SJO
        k[(abs(r - 184) < 22) & (abs(g - 136) < 22) & (abs(b - 56) < 26) & (r - b > 100)] = BYGG
    k[ui] = 255  # ingen data
    return k


def fyll_ukjent(k: np.ndarray) -> np.ndarray:
    """Tekst, linjer og symboler (ukjent) fylles med nærmeste kjente klasse."""
    ukjent = k == UKJENT
    if not ukjent.any():
        return k
    _, idx = ndimage.distance_transform_edt(ukjent, return_indices=True)
    return k[tuple(idx)]


def last(bilder: Path, ref: dict) -> list[dict]:
    lag = []
    for navn, g in ref["bilder"].items():
        f = bilder / g["fil"]
        if not f.exists():
            print(f"Mangler {f} – hopper over")
            continue
        a = np.array(Image.open(f).convert("RGB"))
        k = klassifiser(a, g["type"], g.get("tørrfall_fra_topo", True))
        k = np.where(k == 255, 255, fyll_ukjent(np.where(k == 255, UKJENT, k)))
        lag.append({"navn": navn, **g, "k": k})
    lag.sort(key=lambda x: x["prioritet"])
    return lag


def mosaikk(lag: list[dict], bbox: tuple, res: float, kun: set | None = None) -> np.ndarray:
    x0, y0, x1, y1 = bbox
    w, h = int((x1 - x0) / res), int((y1 - y0) / res)
    ut = np.full((h, w), 255, np.uint8)
    xs = x0 + (np.arange(w) + 0.5) * res
    ys = y1 - (np.arange(h) + 0.5) * res
    X, Y = np.meshgrid(xs, ys)
    for l in lag:
        if kun and l["navn"] not in kun:
            continue
        px = ((X - l["X0"]) / l["res"]).astype(int)
        py = ((l["Y0"] - Y) / l["res"]).astype(int)
        inne = (px >= 0) & (px < l["k"].shape[1]) & (py >= 0) & (py < l["k"].shape[0]) & (ut == 255)
        v = np.full(ut.shape, 255, np.uint8)
        v[inne] = l["k"][py[inne], px[inne]]
        sett = inne & (v != 255)
        if l["type"] == "sjokart":
            # Sjøkart brukes bare der topografisk kart mangler, og for tørrfall (se under)
            ut[sett] = v[sett]
        else:
            ut[sett] = v[sett]
    return ut


def polygoner(maske: np.ndarray, bbox: tuple, res: float, toleranse: float, minareal: float) -> list:
    x0, _, _, y1 = bbox
    tf = Affine(res, 0, x0, 0, -res, y1)
    ut = []
    for geom, verdi in rasterio.features.shapes(maske.astype(np.uint8), mask=maske, transform=tf):
        p = shape(geom).simplify(toleranse, preserve_topology=True)
        if p.area >= minareal:
            ut.append(p)
    return ut


def skriv(navn: str, geoms: list, egenskaper: dict | None = None) -> None:
    fc = {"type": "FeatureCollection", "name": navn,
          "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::25833"}},
          "metadata": {"kilde": "Tracet fra norgeskart.no, © Kartverket, CC BY 4.0", "verktoy": "kart/verktoy/trase_norgeskart.py"},
          "features": []}
    for g in geoms:
        geo = mapping(g)
        geo["coordinates"] = json.loads(json.dumps(geo["coordinates"]), parse_float=lambda s: round(float(s), 1))
        fc["features"].append({"type": "Feature", "properties": egenskaper or {}, "geometry": geo})
    (DATA / f"{navn}.geojson").write_text(json.dumps(fc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"  {navn}: {len(geoms)} polygoner")


def sjo_og_innsjo(vann: np.ndarray, torr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Innsjø = vannflate som verken henger sammen med kanten av området eller med tørrfall/sjø."""
    lab, n = ndimage.label(vann)
    if not n:
        return vann, np.zeros_like(vann)
    kant = set(np.unique(np.concatenate([lab[0], lab[:, -1]]))) - {0}  # havet ligger mot nord og øst
    naer_torr = set(np.unique(lab[ndimage.binary_dilation(torr, iterations=3)])) - {0}
    storr = ndimage.sum(vann, lab, range(1, n + 1))
    hav = {int(np.argmax(storr)) + 1} | kant | naer_torr
    sjo = np.isin(lab, list(hav))
    return sjo, vann & ~sjo


def samsvar(lag: list[dict], polys: dict, bbox: tuple, res: float) -> dict:
    """Andel piksler i hvert kildebilde der tracet klasse (land/vann) stemmer med kilden."""
    ut = {}
    land = unary_union(polys["land"])
    x0, _, _, y1 = bbox
    for l in lag:
        k = l["k"]
        ys, xs = np.mgrid[0:k.shape[0]:4, 0:k.shape[1]:4]
        kk = k[ys, xs]
        gyldig = (kk == SJO) | (kk == LAND) | (kk == BYGG)
        X = l["X0"] + (xs + 0.5) * l["res"]
        Y = l["Y0"] - (ys + 0.5) * l["res"]
        tf = Affine(res, 0, x0, 0, -res, y1)
        h, w = int((bbox[3] - bbox[1]) / res), int((bbox[2] - bbox[0]) / res)
        rast = rasterio.features.rasterize([(land, 1)], out_shape=(h, w), transform=tf, fill=0)
        px = ((X - x0) / res).astype(int)
        py = ((y1 - Y) / res).astype(int)
        inne = gyldig & (px >= 0) & (px < w) & (py >= 0) & (py < h)
        er_land = (kk[inne] == LAND) | (kk[inne] == BYGG)
        tracet = rast[py[inne], px[inne]] == 1
        ut[l["navn"]] = round(float((er_land == tracet).mean()), 4) if inne.any() else None
    return ut


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bilder", type=Path, required=True, help="Mappe med skjermbildene (se georeferanse.json)")
    args = ap.parse_args()
    ref = json.loads((HER / "georeferanse.json").read_text(encoding="utf-8"))
    DATA.mkdir(exist_ok=True)
    lag = last(args.bilder, ref)
    rapport = {}
    for omr in ref["omrader"]:
        bbox, res = tuple(omr["bbox"]), omr["res"]
        print(f"Område {omr['navn']} ({res} m/px)")
        topo = mosaikk(lag, bbox, res, kun=set(omr["topo"]))
        sjokart = mosaikk(lag, bbox, res, kun=set(omr.get("sjokart", []))) if omr.get("sjokart") else None
        if sjokart is not None:
            hull = topo == 255
            topo[hull] = sjokart[hull]
        land = (topo == LAND) | (topo == BYGG)
        land = ndimage.binary_opening(land, iterations=1)
        land = ndimage.binary_fill_holes(land) & ~((topo == SJO) & ndimage.binary_erosion(topo == SJO, iterations=3))
        vann = (topo == SJO) & ~land
        torr = (topo == TORR)
        if sjokart is not None:
            torr |= (sjokart == TORR)
        torr &= ~land
        sjo, innsjo = sjo_og_innsjo(vann, torr)
        # Myrskravur (blå streker) og små vannflekker: legg til land hvis de er smale/små
        from skimage.measure import label as sklabel, regionprops
        lab = sklabel(innsjo)
        for rp in regionprops(lab):
            kompakt = 4 * np.pi * rp.area / max(rp.perimeter, 1) ** 2
            if kompakt < 0.15 or rp.area * res * res < omr["minareal"] * 4:
                land[lab == rp.label] = True
                innsjo[lab == rp.label] = False
        torr &= ~innsjo
        torr = ndimage.binary_opening(torr, iterations=2)
        polys = {
            "land": polygoner(land, bbox, res, omr["toleranse"], omr["minareal"]),
            "innsjo": polygoner(innsjo, bbox, res, omr["toleranse"], omr["minareal"] * 4),
            "torrfall": polygoner(torr, bbox, res, omr["toleranse"], omr["minareal"] * 2),
        }
        if omr.get("bygninger"):
            bygg = ndimage.binary_opening(topo == BYGG, iterations=1)
            polys["bygninger"] = [p for p in polygoner(bygg, bbox, res, res * 0.7, 12) if p.area < 800]
        for k, g in polys.items():
            skriv(f"{omr['navn']}_{k}", g)
        rapport[omr["navn"]] = samsvar([l for l in lag if l["navn"] in omr["topo"]], polys, bbox, res)
        print("  samsvar:", rapport[omr["navn"]])
    (DATA / "samsvar.json").write_text(json.dumps(rapport, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Forbereder kildene til GitHub Pages-nettstedet (MkDocs Material).

Kopierer ferdigprodusert dokumentasjon (Markdown og figurer) til nettside/kilde/ med samme
mappestruktur som i repoet, slik at relative lenker og bilder virker uendret. Lenker til filer som
ikke er en del av nettstedet (kode, data, CSV, GeoJSON, arbeidsflyter) skrives om til lenker
til filen på GitHub.

Kjøring:
  pip install -r nettside/requirements.txt
  python3 nettside/bygg_nettside.py
  mkdocs build -f nettside/mkdocs.yml      # eller: mkdocs serve -f nettside/mkdocs.yml
"""
from __future__ import annotations

import re
import shutil
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
KILDE = ROT / "nettside" / "kilde"
REPO_URL = "https://github.com/egkristi/Pollen-vannverk"

MAPPER = ["docs", "fdv", "organisering", "kart", "beregninger"]
ENKELTFILER = ["README.md"]
FIGURER = "figurer"
LENKE_RE = re.compile(r"(\]\()([^)\s]+)(\))")


def skriv_om_lenker(md: Path, tekst: str) -> str:
    def erstatt(m: re.Match) -> str:
        lenke = m.group(2)
        if lenke.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        sti, _, anker = lenke.partition("#")
        mål = (md.parent / sti).resolve()
        try:
            rel = mål.relative_to(ROT)
        except ValueError:
            return m.group(0)
        if mål.suffix in (".md", ".svg", ".png", ".jpg") and mål.exists():
            return m.group(0)
        type_ = "tree" if mål.is_dir() else "blob"
        ny = f"{REPO_URL}/{type_}/main/{rel.as_posix()}" + (f"#{anker}" if anker else "")
        return m.group(1) + ny + m.group(3)

    return LENKE_RE.sub(erstatt, tekst)


def main() -> None:
    if KILDE.exists():
        shutil.rmtree(KILDE)
    KILDE.mkdir(parents=True)
    filer = [ROT / f for f in ENKELTFILER]
    for mappe in MAPPER:
        filer += sorted((ROT / mappe).rglob("*.md"))
    for f in filer:
        rel = f.relative_to(ROT)
        ut = KILDE / rel
        ut.parent.mkdir(parents=True, exist_ok=True)
        ut.write_text(skriv_om_lenker(f, f.read_text(encoding="utf-8")), encoding="utf-8")
    shutil.copytree(ROT / FIGURER, KILDE / FIGURER, ignore=shutil.ignore_patterns("maler"))
    (KILDE / "stiler").mkdir()
    shutil.copy(ROT / "nettside" / "ekstra.css", KILDE / "stiler" / "ekstra.css")
    print(f"Kopierte {len(filer)} dokumenter og figurene til {KILDE.relative_to(ROT)}")


if __name__ == "__main__":
    main()

"""Dossier de demande de devis pour la découpe laser : liste des pièces + zip des fichiers.

Lit les `parts.csv` écrits par extract_steel.py et ajoute les pièces redessinées
(cad/steel/diy). Écrit dans cad/steel/devis/ :
- liste-decoupe.csv : une ligne par pièce (fichier, épaisseur, quantité, trous plus petits que
  l'épaisseur comptés dans le DXF, reprises) ;
- fab-diy-decoupe-laser.zip : les DXF des plaques, les STEP des tôles pliées, la liste.

Usage : python3 scripts/make_laser_quote.py
"""

from __future__ import annotations

import csv
import zipfile
from collections import Counter
from pathlib import Path

import ezdxf

ROOT = Path(__file__).resolve().parent.parent
STEEL = ROOT / "cad" / "steel"
OUT = STEEL / "devis"

# Boîtier VFD : reporté tant que la Makita sert de broche (bom/chiffrage/lot-K-cablage.csv).
ASSEMBLIES = ["fab", "fab-cu"]  # + "berceau" pour la variante inclinée (scripts/make_cradle.py)
QTY = {"Triangulation v6": 14,   # 14 goussets (STEP), la nomenclature en compte 12 ; 0 pour la variante inclinée
       "Foot Plate 3060 M6 v2": 0,
       "Gantry back plate v12": 0}  # remplacée par la plaque « Mekanika + » (cad/steel/diy)  # remplacées par les plaques de roulette (cad/steel/diy), version retenue
# Reprises après découpe, par début de nom de pièce (relevées dans docs/pieces-acier.md).
REWORK = {
    "Fab XL - Z_plate": "8 trous Ø5,04 à tarauder M6 (les pointer ou les percer à Ø5, puis tarauder)",
    # Ø10,2 : passage de la vis à épaulement Ø10 (pivot du bloc pignon). 4 × Ø4,3 : passages M4 des
    # deux paliers FF12. Ni l'un ni l'autre n'est taraudé (guide officiel, chapitre 7, étapes 1 et 10).
    "Gantry_V2": "aucun taraudage : le trou Ø10,2 est un trou de passage (vis à épaulement Ø10)",
    "Rack & Pinion drive plate": "aucun taraudage : les 4 trous Ø4,3 sont des passages M4, à pointer puis percer ; découper 2 pièces identiques (une se retourne)",
    "Foot Plate 3060": "2 lamages Ø11 × 6 mm côté pied réglable ; trou central Ø10,3 à tarauder M12",
    "Gantry back plate": "logo découpé, dessiné tête en bas dans le DXF (tourné de 180°, pas en miroir)",
    # Les 8 trous Ø9 logent les têtes des vis M5 de la plaque Z ; il n'y a pas d'alésage central.
    "Spindle plate": "aucune reprise par le découpeur (les trous du support de la fraiseuse seront percés à la main)",
    # Trous Ø4,22 = perçage d'un écrou à sertir M3 : 4 pour les vis du capot, 2 sur une paroi (relevé sur le STEP).
    "Fab Control Unit Base": "tôle pliée : le développé est à calculer par le découpeur ; 6 écrous à sertir M3 à poser dans les 6 trous Ø4,22 (4 pour les vis du capot, 2 sur une paroi) ; tous les autres trous sont des passages",
    "Fab Control Unit Cover": "tôle pliée : le développé est à calculer par le découpeur ; aucun écrou à sertir (4 trous Ø3,3 de passage)",
    "Cable chain support": "tôle pliée, 1 pli",
    "Berceau gousset": "berceau de la variante inclinée ; inutile pour la machine à plat",
}
# Pièces redessinées (cad/steel/diy). La patte de boîtier est facultative : hors devis.
EXTRA: list[dict] = [
    {"name": "Plaque de roulette", "qty": 6, "kind": "flat", "thickness_mm": 8.0, "flat_size_mm": "73.0 x 73.0",
     "file": STEEL / "diy" / "Plaque_roulette_t8mm_x6.dxf",
     "rework": "4 trous Ø5 à tarauder M6 ; 2 trous Ø6,6 à fraiser à 90° pour des vis M6 à tête fraisée, d'un seul côté"},
    # Plaque arrière d'origine, logo Mekanika gardé, plus un « + » (scripts/make_gantry_plate.py).
    {"name": "Gantry back plate +", "qty": 1, "kind": "flat", "thickness_mm": 8.0, "flat_size_mm": "550.0 x 200.0",
     "file": STEEL / "diy" / "Gantry_back_plate_plus_t8mm_x1.dxf",
     "rework": "logo et « + » découpés, dessinés tête en bas dans le DXF (tournés de 180°, pas en miroir)"},
]


def zip_write(z: zipfile.ZipFile, path: Path, name: str) -> None:
    """Ajoute un fichier avec une date fixe, pour que le zip soit identique d'une exécution à l'autre."""
    info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, path.read_bytes())


def small_holes(path: Path, thickness: float) -> str:
    """Trous ronds d'un DXF dont le diamètre est inférieur à l'épaisseur : « 21 × Ø5,5 ; 13 × Ø6,5 ».

    Un laser ne perce pas toujours proprement un trou plus petit que l'épaisseur de la tôle : le découpeur
    doit le savoir pour chaque pièce, et dire s'il le découpe, le pointe ou le perce.
    """
    if path.suffix != ".dxf":
        return ""
    holes = Counter(round(e.dxf.radius * 2, 1) for e in ezdxf.readfile(path).modelspace() if e.dxftype() == "CIRCLE")
    return " ; ".join(f"{n} × Ø{d:g}".replace(".", ",") for d, n in sorted(holes.items()) if d < thickness)


def parts() -> list[dict]:
    rows = []
    for asm in ASSEMBLIES:
        with open(STEEL / asm / "parts.csv", newline="") as fh:
            for p in csv.DictReader(fh):
                files = p["files"].split()
                want = ".dxf" if p["kind"] == "flat" else ".step"
                rel = next(f for f in files if f.endswith(want))
                rework = next((v for k, v in REWORK.items() if p["name"].startswith(k)), "")
                rows.append({"name": p["name"], "qty": QTY.get(p["name"], int(p["qty"])), "kind": p["kind"],
                             "thickness_mm": float(p["thickness_mm"]), "flat_size_mm": p["flat_size_mm"],
                             "file": STEEL / asm / rel, "rework": rework})
    return [r for r in rows + EXTRA if r["qty"] > 0]


def main() -> None:
    rows = sorted(parts(), key=lambda r: (-r["thickness_mm"], r["kind"], r["name"]))
    OUT.mkdir(parents=True, exist_ok=True)
    listing = OUT / "liste-decoupe.csv"
    with open(listing, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["fichier", "piece", "matiere", "epaisseur_mm", "quantite", "type", "dimensions_mm",
                    "trous_plus_petits_que_l_epaisseur", "reprises"])
        for r in rows:
            assert r["file"].exists(), r["file"]
            w.writerow([r["file"].name, r["name"], "acier S235", f"{r['thickness_mm']:g}", r["qty"],
                        "plaque (DXF)" if r["kind"] == "flat" else "tôle pliée (STEP)",
                        r["flat_size_mm"], small_holes(r["file"], r["thickness_mm"]), r["rework"]])
    with zipfile.ZipFile(OUT / "fab-diy-decoupe-laser.zip", "w", zipfile.ZIP_DEFLATED) as z:
        zip_write(z, listing, listing.name)
        for r in rows:
            zip_write(z, r["file"], f"{r['thickness_mm']:g}mm/{r['file'].name}")
    by_t: dict[float, list[int]] = {}
    for r in rows:
        by_t.setdefault(r["thickness_mm"], [0, 0])
        by_t[r["thickness_mm"]][0] += 1
        by_t[r["thickness_mm"]][1] += r["qty"]
    for t, (refs, n) in sorted(by_t.items(), reverse=True):
        print(f"{t:g} mm : {refs} références, {n} pièces")
    print(f"Total : {len(rows)} références, {sum(r['qty'] for r in rows)} pièces -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

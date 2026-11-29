"""Listes de commande par fournisseur, à partir de bom/fab-diy-bom.csv.

Écrit bom/commandes/<fournisseur>.csv (une ligne par article à acheter, port compris)
et bom/commandes/README.md (récapitulatif trié par montant). Même chose pour chaque
variante chiffrée : bom/variantes/<variante>/commandes/.

Usage : python3 scripts/make_orders.py   (après scripts/price_bom.py)
"""

from __future__ import annotations

import csv
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOM = ROOT / "bom" / "fab-diy-bom.csv"
OUT = ROOT / "bom" / "commandes"
VARIANTES = ROOT / "bom" / "variantes"
LABELS = {"demi-fab": "demi-Fab à plat", "demi-fab-inclinee": "demi-Fab inclinée (version retenue)"}
SKIP = {"", "—", "Déjà possédé"}
COLS = ["ref_mekanika", "designation", "produit", "quantite_achat", "prix_unitaire_ttc_eur",
        "total_ttc_eur", "confiance", "lien", "notes"]


def slug(name: str) -> str:
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60]


def orders(bom: Path, out: Path, title: str, note: str = "") -> None:
    groups: dict[str, list[dict]] = defaultdict(list)
    with open(bom, newline="") as fh:
        for r in csv.DictReader(fh):
            total = float(r["total_ttc_eur"] or 0)
            if r["fournisseur"].strip() in SKIP or total == 0:
                continue
            groups[r["fournisseur"].strip()].append(r)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.csv"):
        old.unlink()
    lines = [f"# {title}", "",
             "Générées par `scripts/make_orders.py` à partir de [`fab-diy-bom.csv`](../fab-diy-bom.csv). "
             "Prix TTC France, port compris quand il est chiffré.", ""] + ([note, ""] if note else []) + [
             "| Fournisseur | Articles | Total TTC | dont estimé | Liste |", "|---|---:|---:|---:|---|"]
    grand = 0.0
    for name, rows in sorted(groups.items(), key=lambda kv: -sum(float(r["total_ttc_eur"]) for r in kv[1])):
        path = out / f"{slug(name)}.csv"
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(rows, key=lambda r: (r["categorie"] == "Frais de port", r["designation"])))
        total = sum(float(r["total_ttc_eur"]) for r in rows)
        guess = sum(float(r["total_ttc_eur"]) for r in rows if r["confiance"] != "vérifié")
        grand += total
        lines.append(f"| {name} | {len(rows)} | {total:.0f} € | {guess:.0f} € | [`{path.name}`]({path.name}) |")
    lines += [f"| **Total** | | **{grand:.0f} €** | | |", ""]
    (out / "README.md").write_text("\n".join(lines))
    print(f"{len(groups)} fournisseurs, {grand:.2f} EUR -> {out.relative_to(ROOT)}")


def main() -> None:
    orders(BOM, OUT, "Listes de commande par fournisseur : Fab complète",
           "**Version retenue : la demi-Fab inclinée.** Ses listes sont dans "
           "[`../variantes/demi-fab-inclinee/commandes/`](../variantes/demi-fab-inclinee/commandes/README.md). "
           "Celles-ci, pour la Fab complète, servent de référence pour l'agrandissement.")
    for bom in sorted(VARIANTES.glob("*/fab-diy-bom.csv")):
        name = bom.parent.name
        label = LABELS.get(name, f"variante {name}")
        orders(bom, bom.parent / "commandes", f"Listes de commande par fournisseur : {label}")


if __name__ == "__main__":
    main()

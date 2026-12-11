"""Support de chaîne porte-câbles (M00278) déplié à plat, pour le plier soi-même.

Mekanika fournit la pièce en STEP 3D, déjà pliée : une équerre en acier de 3 mm,
80 mm de large, avec une aile de 100 mm (fente de réglage 5,5 mm) et une aile de
30 mm (2 trous Ø6,5 pour vis M6). Cotes relevées dans
cad/steel/fab/step/Cable_chain_support_02_v4_Component1_t3mm_x4.step :
- pli à 90°, rayon intérieur 3 mm ;
- aile longue : 94 mm à plat avant le pli (face intérieure) ;
- aile courte : 24 mm à plat après le pli (face intérieure) ;
- fente : centres à 11,5 et 78,5 mm du bout de l'aile longue, au milieu de la largeur ;
- trous : à 9 mm du début de l'aile courte, à 10 mm de chaque bord ;
- 4 coins arrondis R3.

Longueur du pli (fibre neutre, DIN 6935, rayon/épaisseur = 1 : k = 0,65) :
π/2 × (3 + 0,65 × 3/2) = 6,24 mm. Développé : 94 + 6,24 + 24 = 124,24 × 80 mm.
Contrôle : volume du développé 28,4 cm³, contre 28,6 cm³ pour le STEP plié.

Écrit cad/steel/diy/Cable_chain_support_deplie_t3mm_x4.dxf (calque DECOUPE, et la
ligne de pli sur un calque à part, à ne pas découper) et un aperçu PNG.
Usage : .venv/bin/python scripts/make_chain_support_flat.py
"""

from __future__ import annotations

import math
from pathlib import Path

import ezdxf

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cad" / "steel" / "diy"
NAME = "Cable_chain_support_deplie_t3mm_x4"

T = 3.0               # épaisseur
R_IN = 3.0            # rayon intérieur du pli
WIDTH = 80.0          # largeur de la pièce (le long du pli)
LONG = 94.0           # aile longue, à plat
SHORT = 24.0          # aile courte, à plat
K = 0.65              # DIN 6935 pour rayon/épaisseur = 1
BEND = math.pi / 2 * (R_IN + K * T / 2)
LENGTH = LONG + BEND + SHORT
BEND_LINE = LONG + BEND / 2          # milieu du pli, depuis le bout de l'aile longue
CORNER = 3.0
SLOT = (11.5, 78.5, 2.75)            # centres le long de la pièce, rayon (fente 5,5 mm)
HOLE_R = 3.25                        # Ø6,5 pour vis M6
HOLES = [(10.0, LONG + BEND + 9.0), (70.0, LONG + BEND + 9.0)]


def outline():
    """Contour fermé, sens trigonométrique, (x, y, bulge) : x le long du pli, y en travers."""
    b = math.tan(math.radians(90) / 4)
    w, l, c = WIDTH, LENGTH, CORNER
    return [(c, 0, 0), (w - c, 0, b), (w, c, 0), (w, l - c, b),
            (w - c, l, 0), (c, l, b), (0, l - c, 0), (0, c, b)]


def slot():
    y0, y1, r = SLOT
    x = WIDTH / 2
    return [(x + r, y0, 0), (x + r, y1, 1), (x - r, y1, 0), (x - r, y0, 1)]


def write_dxf(path: Path) -> None:
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.MM
    doc.layers.add("DECOUPE", color=7)
    doc.layers.add("PLI_NE_PAS_DECOUPER", color=1, linetype="DASHED")
    msp = doc.modelspace()
    cut = {"layer": "DECOUPE"}
    msp.add_lwpolyline(outline(), format="xyb", close=True, dxfattribs=cut)
    msp.add_lwpolyline(slot(), format="xyb", close=True, dxfattribs=cut)
    for x, y in HOLES:
        msp.add_circle((x, y), HOLE_R, dxfattribs=cut)
    msp.add_line((0, BEND_LINE), (WIDTH, BEND_LINE), dxfattribs={"layer": "PLI_NE_PAS_DECOUPER"})
    doc.saveas(path)


def preview(dxf: Path, png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ezdxf import path as dxfpath

    doc = ezdxf.readfile(dxf)
    fig, ax = plt.subplots(figsize=(6, 8))
    for e in doc.modelspace():
        p = dxfpath.make_path(e)
        pts = list(p.flattening(0.05))
        bend = e.dxf.layer.startswith("PLI")
        ax.plot([q.x for q in pts], [q.y for q in pts], color="tab:red" if bend else "black",
                lw=1.4, ls="--" if bend else "-")
    ax.annotate("", (WIDTH + 8, 0), (WIDTH + 8, LENGTH), arrowprops=dict(arrowstyle="<->"))
    ax.text(WIDTH + 10, LENGTH / 2, f"{LENGTH:.1f}", rotation=90, va="center")
    ax.annotate("", (0, -8), (WIDTH, -8), arrowprops=dict(arrowstyle="<->"))
    ax.text(WIDTH / 2, -14, f"{WIDTH:.0f}", ha="center")
    ax.annotate("", (-8, BEND_LINE), (-8, LENGTH), arrowprops=dict(arrowstyle="<->", color="tab:red"))
    ax.text(-10, (BEND_LINE + LENGTH) / 2, f"{LENGTH - BEND_LINE:.1f}", rotation=90, va="center",
            ha="right", color="tab:red")
    ax.text(WIDTH / 2, BEND_LINE + 2, "ligne de pli : plier à 90°", ha="center", color="tab:red", fontsize=9)
    ax.set_title("Support de chaîne porte-câbles, déplié\nacier 3 mm, 4 pièces, 1 pli à 90°")
    ax.set_aspect("equal")
    ax.set_xlim(-25, WIDTH + 20)
    ax.set_ylim(-20, LENGTH + 8)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(png, dpi=130)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dxf = OUT / f"{NAME}.dxf"
    write_dxf(dxf)
    png = OUT / "support-chaine-deplie.png"
    preview(dxf, png)
    holes = 2 * math.pi * HOLE_R ** 2
    slot_area = (SLOT[1] - SLOT[0]) * 2 * SLOT[2] + math.pi * SLOT[2] ** 2
    corners = 4 * (CORNER ** 2 - math.pi * CORNER ** 2 / 4)
    volume = (WIDTH * LENGTH - holes - slot_area - corners) * T / 1000
    print(f"{dxf.relative_to(ROOT)} : {WIDTH:.0f} × {LENGTH:.2f} mm, pli à {LENGTH - BEND_LINE:.1f} mm "
          f"du bout percé de 2 trous, volume {volume:.2f} cm³")


if __name__ == "__main__":
    main()

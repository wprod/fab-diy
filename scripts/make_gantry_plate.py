#!/usr/bin/env python3
"""Plaque arrière du portique avec un nom au choix à la place du logo d'origine.

Part du DXF officiel (cad/steel/fab/dxf/Gantry_back_plate_v12_t8mm_x1.dxf), retire
le logo découpé et le remplace par un texte en lettres pochoir : chaque lettre fermée
(A, D, P, O...) reçoit un pont vertical, pour que son îlot reste attaché à la plaque.
Comme le logo d'origine, le texte est dessiné en miroir : il se lit du côté opposé.

Usage :
    python3 scripts/make_gantry_plate.py "DEMI-PAS"
Sortie : cad/steel/diy/Gantry_back_plate_<nom>_t8mm_x1.dxf et un aperçu PNG.
"""
import re
import sys
from pathlib import Path

import ezdxf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ezdxf import bbox, path as ezpath
from matplotlib.font_manager import FontProperties, findfont
from matplotlib.textpath import TextPath
from shapely import affinity
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "cad/steel/fab/dxf/Gantry_back_plate_v12_t8mm_x1.dxf"
OUT = ROOT / "cad/steel/diy"

# Zone du logo d'origine dans le DXF (mm) : tout ce qui s'y trouve en entier est retiré.
LOGO = (-150.0, -30.0, 150.0, 20.0)
HEIGHT = 43.6        # hauteur des capitales, celle du logo d'origine
MAX_WIDTH = 290.0    # largeur du logo d'origine
CENTER = (0.0, -4.7) # centre du logo d'origine
BRIDGE = 6.0         # largeur des ponts des lettres fermées
FONTS = ["/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"]  # sinon DejaVu Sans Bold


def font() -> FontProperties:
    for f in FONTS:
        if Path(f).exists():
            return FontProperties(fname=f)
    return FontProperties(fname=findfont(FontProperties(family="DejaVu Sans", weight="bold")))


def glyphs(text: str):
    """Lettres en polygones shapely, capitales de HEIGHT mm, centrées sur CENTER."""
    big = TextPath((0, 0), text, size=1000, prop=font())   # grand, pour des courbes fines
    shape = Polygon()
    for ring in big.to_polygons(closed_only=True):
        if len(ring) >= 4:
            shape = shape.symmetric_difference(Polygon(ring).buffer(0))   # règle pair-impair
    cap = TextPath((0, 0), "H", size=1000, prop=font()).get_extents().height
    k = HEIGHT / cap
    shape = affinity.scale(shape, k, k, origin=(0, 0))
    x0, y0, x1, y1 = shape.bounds
    if x1 - x0 > MAX_WIDTH:
        k2 = MAX_WIDTH / (x1 - x0)
        shape = affinity.scale(shape, k2, k2, origin=(0, 0))
        x0, y0, x1, y1 = shape.bounds
    shape = affinity.translate(shape, CENTER[0] - (x0 + x1) / 2, CENTER[1] - (y0 + y1) / 2)
    return shape


def stencil(shape):
    """Ajoute un pont vertical au travers de chaque îlot."""
    parts = list(shape.geoms) if hasattr(shape, "geoms") else [shape]
    bridges = []
    for p in parts:
        for hole in p.interiors:
            cx = Polygon(hole).centroid.x
            _, y0, _, y1 = p.bounds
            bridges.append(box(cx - BRIDGE / 2, y0 - 1, cx + BRIDGE / 2, y1 + 1))
    out = shape.difference(unary_union(bridges)) if bridges else shape
    parts = list(out.geoms) if hasattr(out, "geoms") else [out]
    assert not any(p.interiors for p in parts), "il reste un îlot non attaché"
    return parts


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "DEMI-PAS"
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    doc = ezdxf.readfile(SRC)
    msp = doc.modelspace()
    removed = 0
    for e in list(msp):
        b = bbox.extents([e])
        if b.extmin.x > LOGO[0] and b.extmin.y > LOGO[1] and b.extmax.x < LOGO[2] and b.extmax.y < LOGO[3]:
            msp.delete_entity(e)
            removed += 1
    parts = stencil(glyphs(text))
    parts = [affinity.scale(p, -1, 1, origin=(CENTER[0], 0)) for p in parts]   # miroir, comme le logo
    for p in parts:
        msp.add_lwpolyline(list(p.exterior.coords)[:-1], close=True)
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"Gantry_back_plate_{slug}_t8mm_x1.dxf"
    doc.saveas(out)

    allp = unary_union(parts)
    x0, y0, x1, y1 = allp.bounds
    print(f"{removed} entités du logo retirées, {len(parts)} contours ajoutés")
    print(f"texte : {x1 - x0:.1f} × {y1 - y0:.1f} mm, de x = {x0:.1f} à {x1:.1f}")

    fig, axes = plt.subplots(2, 1, figsize=(12, 9.6))
    for ax, flip, title in ((axes[0], -1, "Vu du côté où le nom se lit"), (axes[1], 1, "Tel que dans le DXF (en miroir, comme le logo d'origine)")):
        for e in msp:
            pts = list(ezpath.make_path(e).flattening(0.05))
            ax.plot([flip * q.x for q in pts], [q.y for q in pts], "k", lw=0.9)
        for p in parts:
            xs, ys = p.exterior.xy
            ax.fill([flip * x for x in xs], ys, color="#ff5a1f", alpha=0.85)
        ax.set_aspect("equal"); ax.set_title(title); ax.axis("off")
    fig.savefig(OUT / f"Gantry_back_plate_{slug}_apercu.png", dpi=110, bbox_inches="tight")
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()

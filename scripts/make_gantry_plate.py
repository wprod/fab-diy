#!/usr/bin/env python3
"""Plaque arrière du portique : le logo d'origine, suivi d'un « + » (et, au choix, d'une ligne de texte).

Part du DXF officiel (cad/steel/fab/dxf/Gantry_back_plate_v12_t8mm_x1.dxf). Le logo
Mekanika est gardé tel quel, seulement déplacé. On lui ajoute un « + » dans le même
trait arrondi. Avec un texte en argument, une ligne en lettres pochoir s'ajoute dessous :
chaque lettre fermée (O, P, R...) reçoit un pont vertical, pour que son îlot reste attaché.
Dans le DXF officiel, le logo est dessiné tête en bas (tourné de 180°, pas en miroir) : la
plaque étant symétrique, il suffit de la retourner. Les ajouts suivent la même orientation.

Usage :
    python3 scripts/make_gantry_plate.py                            # le logo et le « + »
    python3 scripts/make_gantry_plate.py "STEPPERS · MORE TORQUE"   # avec une ligne dessous
Sortie : cad/steel/diy/Gantry_back_plate_plus_t8mm_x1.dxf et un aperçu PNG.
"""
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
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "cad/steel/fab/dxf/Gantry_back_plate_v12_t8mm_x1.dxf"
OUT = ROOT / "cad/steel/diy"

LOGO = (-150.0, -30.0, 150.0, 20.0)  # zone du logo d'origine dans le DXF (mm)
STROKE = 7.2          # épaisseur du trait du logo
PLUS = 30.0           # taille du « + »
PLUS_GAP = 16.0       # écart entre le logo et le « + »
LINE_GAP = 13.0       # écart entre le logo et la ligne de texte
BRIDGE = 3.6          # largeur des ponts des lettres fermées
TRACK = 1.3           # espace ajouté entre les lettres, pour 16 mm de haut
FREE = 52.0           # demi-hauteur libre entre les deux poutres du portique (elles commencent à 55)
FONTS = ["/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"]  # sinon DejaVu Sans Bold


def font() -> FontProperties:
    for f in FONTS:
        if Path(f).exists():
            return FontProperties(fname=f)
    return FontProperties(fname=findfont(FontProperties(family="DejaVu Sans", weight="bold")))


def parts_of(shape) -> list:
    return list(shape.geoms) if hasattr(shape, "geoms") else [shape]


def stencil(shape) -> list:
    """Ajoute un pont vertical au travers de chaque îlot d'une lettre."""
    bridges = []
    for p in parts_of(shape):
        for hole in p.interiors:
            cx = Polygon(hole).centroid.x
            bridges.append(box(cx - BRIDGE / 2, p.bounds[1] - 1, cx + BRIDGE / 2, p.bounds[3] + 1))
    out = parts_of(shape.difference(unary_union(bridges)) if bridges else shape)
    assert not any(p.interiors for p in out), "il reste un îlot non attaché"
    return out


def line_of_text(text: str, width: float) -> list:
    """La ligne de texte en lettres pochoir, mise à la largeur `width`, coin bas gauche en (0, 0)."""
    big = TextPath((0, 0), text, size=1000, prop=font())   # grand, pour des courbes fines
    shape = Polygon()
    for ring in big.to_polygons(closed_only=True):
        if len(ring) >= 4:
            shape = shape.symmetric_difference(Polygon(ring).buffer(0))   # règle pair-impair
    cap = TextPath((0, 0), "H", size=1000, prop=font()).get_extents().height
    shape = affinity.scale(shape, 16 / cap, 16 / cap, origin=(0, 0))
    letters = []                                   # une lettre = les contours qui se recouvrent en x
    for p in sorted(parts_of(shape), key=lambda q: q.bounds[0]):
        if letters and p.bounds[0] < max(q.bounds[2] for q in letters[-1]) - 0.5:
            letters[-1].append(p)
        else:
            letters.append([p])
    out = [s for i, grp in enumerate(letters) for p in grp for s in stencil(affinity.translate(p, i * TRACK, 0))]
    x0, y0, x1, _ = unary_union(out).bounds
    k = width / (x1 - x0)
    return [affinity.scale(affinity.translate(p, -x0, -y0), k, k, origin=(0, 0)) for p in out]


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else ""
    doc = ezdxf.readfile(SRC)
    msp = doc.modelspace()
    logo = [e for e in msp if (b := bbox.extents([e])).extmin.x > LOGO[0] and b.extmin.y > LOGO[1]
            and b.extmax.x < LOGO[2] and b.extmax.y < LOGO[3]]
    lb = bbox.extents(logo)
    lw, lh = lb.extmax.x - lb.extmin.x, lb.extmax.y - lb.extmin.y

    # Tout est d'abord posé dans le sens de lecture, puis tourné de 180° pour le DXF : (x, y) -> (-x, -y).
    total_w = lw + PLUS_GAP + PLUS
    tag = line_of_text(text, total_w) if text else []
    th = unary_union(tag).bounds[3] if tag else 0.0
    top = (lh + (LINE_GAP + th if tag else 0)) / 2  # l'ensemble est centré en hauteur sur la plaque
    assert top <= FREE, f"trop haut : {2 * top:.0f} mm pour {2 * FREE:.0f} mm de libre"
    x_left = -total_w / 2
    # Dans le sens de lecture, le logo va de x = -extmax à -extmin et monte jusqu'à y = -extmin.
    dx_read = x_left - (-lb.extmax.x)
    dy_read = top - (-lb.extmin.y)
    for e in logo:
        e.translate(-dx_read, -dy_read, 0)
    cx, cy = x_left + lw + PLUS_GAP + PLUS / 2, top - lh / 2
    arm = PLUS / 2 - STROKE / 2
    plus = unary_union([LineString([(cx - arm, cy), (cx + arm, cy)]).buffer(STROKE / 2, 24),
                        LineString([(cx, cy - arm), (cx, cy + arm)]).buffer(STROKE / 2, 24)])
    tag = [affinity.translate(p, x_left, -top) for p in tag]
    added = [affinity.scale(p, -1, -1, origin=(0, 0)) for p in [plus] + tag]
    for p in added:
        msp.add_lwpolyline(list(p.exterior.coords)[:-1], close=True)

    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "Gantry_back_plate_plus_t8mm_x1.dxf"
    doc.saveas(out)

    print(f"logo et « + » : {total_w:.0f} mm de large ; ensemble : {2 * top:.0f} mm de haut (libre : {2 * FREE:.0f})")
    if tag:
        thin = max(k for k in (1.0, 1.25, 1.5, 1.75, 2.0, 2.5) if all(not p.buffer(-k).is_empty for p in tag))
        gaps = min(a.distance(b) for i, a in enumerate(added) for b in added[i + 1:])
        print(f"ligne de texte : {th:.1f} mm de haut, trait d'au moins {2 * thin:.1f} mm, {len(tag)} contours")
        print(f"plus petit écart entre deux contours ajoutés : {gaps:.1f} mm")

    fig, axes = plt.subplots(2, 1, figsize=(12, 9.6))
    views = ((axes[0], -1, "Dans le sens de lecture"), (axes[1], 1, "Tel que dans le DXF (tête en bas, comme le logo d'origine)"))
    for ax, flip, title in views:
        for e in msp:
            pts = list(ezpath.make_path(e).flattening(0.05))
            ax.plot([flip * q.x for q in pts], [flip * q.y for q in pts], "k", lw=0.9)
        ax.set_aspect("equal"); ax.set_title(title); ax.axis("off")
    fig.savefig(OUT / "Gantry_back_plate_plus_apercu.png", dpi=110, bbox_inches="tight")
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()

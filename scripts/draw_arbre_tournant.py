"""Dessine docs/img/arbre-tournant.png : demi-coupe de l'étude « pignon sur arbre tournant » (docs/etude-arbre-tournant.md).

Repère : X du modèle 3D (côté droit), en mm ; rayon autour de l'axe du pignon.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

fig, ax = plt.subplots(figsize=(13, 6.6), dpi=150)
_t = ax.text
ax.text = lambda *a, **k: _t(*a, **{"bbox": dict(fc="white", ec="none", alpha=.85, pad=1), **k})
R = lambda x, y, w, h, **k: ax.add_patch(Rectangle((x, y), w, h, **k))
# plaque d'entraînement 8 mm, trou Ø52
R(1515, 26, 8, 50, fc="#9aa5b1", ec="k"); ax.text(1519, 78, "plaque 8 mm\n(trou Ø52)", ha="center", fontsize=7)
# cartouche : corps Ø52 (r 26) de 1508 à 1562, collerette Ø80 × 8 sur la face arrière
R(1508, 21, 54, 5, fc="#d8c7a0", ec="k", hatch="..")
R(1523, 26, 8, 14, fc="#d8c7a0", ec="k", hatch="..")
ax.text(1546, 30, "cartouche acier tournée\ncollerette Ø80, 4 × M5", fontsize=7, ha="center")
# roulements 6004 (20×42×12)
for x in (1510, 1548):
    R(x, 10, 12, 11, fc="#f2d16b", ec="k"); ax.text(x + 6, 15, "6004", ha="center", fontsize=6.5)
# écrou KM4
R(1560, 10, 6, 7, fc="#888", ec="k"); ax.text(1563, 18.5, "KM4", ha="center", fontsize=6.5)
# arbre Ø20
R(1462, 0, 106, 10, fc="#c9d3de", ec="k", hatch="///")
ax.text(1530, 4, "arbre Ø20 (42CrMo4 traité)", fontsize=7.5, ha="center")
# poulie alu 80 dents, clavette 6
R(1487, 10, 20, 53, fc="#dfe6c8", ec="k", hatch="\\\\"); ax.text(1497, 45, "poulie alu\nHTD-5M 80 dents\nclavetée", ha="center", fontsize=7)
# entretoise
R(1482, 10, 5, 3, fc="#ccc", ec="k")
# pignon DamenCNC (denture 1462-1482, moyeu 1482-1487)
R(1462, 10, 20, 7, fc="#e8a44a", ec="k", alpha=.7); R(1482, 10, 5, 0.01, ec="k")
ax.text(1472, 13.5, "pignon Q6\ntrempé rectifié", ha="center", fontsize=6.5)
# crémaillère 24x24 au-dessus du pignon (dents en bas)
R(1455, 15.1, 24, 24, fc="none", ec="#b23", lw=1.4, ls="--"); ax.text(1467, 34, "crémaillère\n24 × 24", ha="center", fontsize=7, color="#b23")
# limite à ne pas franchir : équerres 3030 du châssis jusqu'à X 1454
ax.axvline(1454, color="r", lw=1); ax.text(1453, 55, "équerres du châssis\n(X ≤ 1454) : rien ne doit\ndépasser X 1462", ha="right", fontsize=7, color="r")
ax.axvline(1462, color="0.4", lw=.8, ls=":")
# moteur, côté arrière, à 54 mm de l'axe
R(1523, 54, 76, 12, fc="#bbb", ec="k"); ax.text(1561, 59, "corps du NEMA 34 (à 54 mm de l'axe)", ha="center", fontsize=7)
# charge
ax.annotate("F ≤ 2,55 kN\n(au calage)", xy=(1470.5, 17), xytext=(1440, 2), fontsize=7, arrowprops=dict(arrowstyle="->"))
ax.plot([1430, 1580], [0, 0], "k-.", lw=.8)
ax.set_xlim(1405, 1585); ax.set_ylim(-4, 82); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Étude : pignon sur arbre tournant (côté droit, demi-coupe ; X du modèle 3D en mm, rayon vers le haut)", fontsize=10)
plt.tight_layout(); plt.savefig("docs/img/arbre-tournant.png")

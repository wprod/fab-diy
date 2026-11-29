"""Demi-Fab inclinée : géométrie du berceau, goussets à découper, plan de côté.

La demi-Fab est montée telle quelle, avec des pieds raccourcis (340 mm au lieu
de 600) : table, pieds, cadre bas et goussets forment une caisse rigide. Cette
caisse est posée inclinée sur un berceau à roulettes : deux cadres latéraux en
triangle (poutre inclinée, poteau arrière, poutre au sol), reliés par des
longerons, et assemblés par des goussets en acier de 3 mm découpés au laser.

Repères :
- machine : x dans le sens de la pente (x = 0 en bas, côté moteur X), z
  perpendiculaire à la table (z = 0 sous les longerons 30×120), cotes du STEP ;
- garage : u horizontal (vers le mur), w vertical (w = 0 au sol).

Le script calcule l'encombrement, la longueur des profilés du berceau, le
centre de gravité et la marge au basculement, écrit les DXF des goussets et la
liste de coupe des profilés dans cad/steel/berceau/ (repris par make_laser_quote.py),
et les plans dans docs/img/.

Usage : .venv/bin/python scripts/make_cradle.py
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cad" / "steel" / "berceau"
IMG = ROOT / "docs" / "img" / "demi-fab-inclinee.png"
IMG2 = ROOT / "docs" / "img" / "berceau-dessus-goussets.png"

# --- Paramètres -------------------------------------------------------------
THETA = 70.0          # angle de la table par rapport à l'horizontale (degrés)
LOW = 300.0           # point le plus bas de la machine au-dessus du sol (mm)
CEILING = 2400.0      # hauteur sous plafond du garage
CASTER = 100.0        # hauteur des roulettes (dessous de la poutre au sol)
LEG = 340.0           # pieds raccourcis (600 dans la demi-Fab à plat)
BEAM = 60.0           # profilés du berceau : 60×60
X_TOP = 1500.0        # bout haut de la poutre inclinée (pied haut : x 1425 à 1455)
X_POST = 1360.0       # le poteau arrière soutient la poutre inclinée à cet endroit
FRONT = 650.0         # avancée de la poutre au sol devant le pied de la poutre inclinée (stabilité)
REAR = 0.0            # la poutre au sol s'arrête au dos du poteau (roulette dessous)
HOLE = 6.6            # perçage des goussets pour vis M6
MARGIN = 10.0         # matière autour des trous (le gousset haut reste sous le pied)
PLATE = 3.0           # épaisseur des goussets

c, s = math.cos(math.radians(THETA)), math.sin(math.radians(THETA))
Z_LEG_BOTTOM = 15.0 - LEG                 # bas des pieds (z = -325)
Z_BEAM_TOP = Z_LEG_BOTTOM                 # la poutre inclinée porte le bas des pieds
Z_BEAM_BOT = Z_BEAM_TOP - BEAM            # face arrière de la poutre inclinée

# Silhouette de la machine en coupe : (nom, x0, x1, z0, z1, style). Cotes du STEP,
# sauf les moteurs NEMA 34 (absents du STEP) : 134,5 mm hors tout d'après la fiche
# StepperOnline 34HS46-6004D-E1000, +40 mm estimés pour la version à frein du moteur X.
MACHINE = [
    ("Table (longerons 30×120, traverses)", -65, 1505, 14, 135, "table"),
    ("Martyr", 110, 1330, 135, 171, "martyr"),
    ("Pieds courts", -15, 15, Z_LEG_BOTTOM, 15, "caisse"),
    ("Pieds courts", 1425, 1455, Z_LEG_BOTTOM, 15, "caisse"),
    ("Cadre bas", 15, 1425, Z_LEG_BOTTOM, Z_LEG_BOTTOM + 60, "caisse"),
    ("Entraînement Y bas", -159, -22, -72, 100, "portique"),
    ("Moteur Y bas", -217.5, -83, -45, 45, "moteur"),
    ("Entraînement Y haut", 1462, 1599, -72, 100, "portique"),
    ("Moteur Y haut", 1523, 1657.5, -45, 45, "moteur"),
    ("Portique", -55, 1495, 7, 465, "portique"),
    ("Moteur X à frein", -263, -88.5, 309, 395, "moteur"),
    ("Chariot en bas", 65 - 92, 65 + 92, 247, 608, "chariot"),
    ("Chariot en haut", 1395 - 92, 1395 + 92, 247, 608, "chariot_haut"),
]

# Masses estimées (kg) et position du centre de chaque ensemble (repère machine)
MASSES = [
    ("table, rails, crémaillères", 52, 720, 75),
    ("martyr", 41, 720, 153),
    ("pieds, cadre bas, goussets", 24, 720, -220),
    ("portique et moteurs", 66, 700, 210),
    ("câbles et chaînes", 5, 700, 300),
]
CARRIAGE = 15.0      # chariot, axe Z et Makita
CONTROL_BOX = 12.0   # boîtier de commande
KG_M_6060 = 2.8      # masse linéique du 60×60 (kg/m)


def machine_to_room(x: float, z: float, w0: float) -> tuple[float, float]:
    return x * c - z * s, x * s + z * c + w0


def rect(x0, x1, z0, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


# Décalage vertical : le point le plus bas de la machine à LOW du sol
W0 = LOW - min(x * s + z * c for _, x0, x1, z0, z1, _ in MACHINE for x, z in rect(x0, x1, z0, z1))
FLOOR_TOP = CASTER + BEAM


def geometry() -> dict:
    g = {}
    # Poutre inclinée : son coin bas arrière (z = Z_BEAM_BOT) touche le dessus de la poutre au sol
    x_bot = (FLOOR_TOP - W0 - Z_BEAM_BOT * c) / s
    g["x_bot"] = x_bot
    g["foot"] = machine_to_room(x_bot, Z_BEAM_BOT, W0)
    g["incline_len"] = X_TOP - x_bot
    # Poteau arrière : son coin avant haut touche la face arrière de la poutre inclinée en X_POST
    u_pf, w_pt = machine_to_room(X_POST, Z_BEAM_BOT, W0)
    g["post"] = (u_pf, w_pt)
    g["post_len"] = w_pt - FLOOR_TOP
    g["floor"] = (g["foot"][0] - FRONT, u_pf + BEAM + REAR)
    g["floor_len"] = g["floor"][1] - g["floor"][0]
    return g


def holes_bottom(g: dict) -> list[tuple[float, float]]:
    """Goussets du pied de la poutre inclinée : 4 trous dans la poutre au sol, 4 dans la poutre inclinée."""
    u_foot, _ = g["foot"]
    u_front_corner = machine_to_room(g["x_bot"], Z_BEAM_TOP, W0)[0]
    pts = [(u, CASTER + d) for u in (u_front_corner - 35, u_foot + 35) for d in (15, 45)]
    pts += [machine_to_room(g["x_bot"] + a, Z_BEAM_BOT + d, W0) for a in (40, 110) for d in (15, 45)]
    return pts


def holes_top(g: dict) -> list[tuple[float, float]]:
    """Goussets du haut : 4 trous dans le poteau, 4 dans la poutre inclinée au-dessus."""
    u_pf, w_pt = g["post"]
    pts = [(u_pf + d, w_pt - a) for a in (35, 105) for d in (15, 45)]
    pts += [machine_to_room(X_POST + a, Z_BEAM_BOT + d, W0) for a in (35, 105) for d in (15, 45)]
    return pts


def hull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def outline(holes: list[tuple[float, float]]) -> list[tuple[float, float]]:
    r = HOLE / 2 + MARGIN
    ring = [(u + r * math.cos(a * math.pi / 12), w + r * math.sin(a * math.pi / 12))
            for u, w in holes for a in range(24)]
    return hull(ring)


def centre_of_gravity(g: dict, carriage_x: float) -> tuple[float, float, float]:
    items = [(m, *machine_to_room(x, z, W0)) for _, m, x, z in MASSES]
    items.append((CARRIAGE, *machine_to_room(carriage_x, 420, W0)))
    # Berceau (2 cadres) et longerons
    u_foot, _ = g["foot"]
    u_pf, w_pt = g["post"]
    top = machine_to_room(X_TOP, Z_BEAM_BOT, W0)
    items.append((2 * KG_M_6060 * g["incline_len"] / 1000, (u_foot + top[0]) / 2, (FLOOR_TOP + top[1]) / 2))
    items.append((2 * KG_M_6060 * g["post_len"] / 1000, u_pf + BEAM / 2, (FLOOR_TOP + w_pt) / 2))
    items.append((2 * KG_M_6060 * g["floor_len"] / 1000, sum(g["floor"]) / 2, CASTER + BEAM / 2))
    items.append((3 * 1.68 * 1.41 + 6, (u_foot + u_pf) / 2, 300))   # longerons, goussets, roulettes
    items.append((CONTROL_BOX, u_foot + 290, FLOOR_TOP + 75))
    m = sum(i[0] for i in items)
    return m, sum(i[0] * i[1] for i in items) / m, sum(i[0] * i[2] for i in items) / m


def report(g: dict) -> dict:
    pts = [machine_to_room(x, z, W0) for _, x0, x1, z0, z1, _ in MACHINE for x, z in rect(x0, x1, z0, z1)]
    top = max(p[1] for p in pts)
    u_min = min(p[0] for p in pts + [(g["floor"][0], 0)])
    u_max = max(max(p[0] for p in pts), g["floor"][1])
    work_low = machine_to_room(110 + 65, 171, W0)[1]      # bas de la zone utile du martyr
    work_high = machine_to_room(1330 - 65, 171, W0)[1]
    r = {"top": top, "depth": u_max - u_min, "u_min": u_min, "u_max": u_max,
         "work_low": work_low, "work_high": work_high}
    for label, cx in (("bas", 65), ("haut", 1395)):
        m, ucg, wcg = centre_of_gravity(g, cx)
        front = ucg - g["floor"][0]
        rear = g["floor"][1] - ucg
        r[label] = (m, ucg, wcg, front, rear,
                    math.degrees(math.atan2(front, wcg)), math.degrees(math.atan2(rear, wcg)))
    return r


def write_dxf(name: str, holes: list[tuple[float, float]]) -> tuple[float, float]:
    import ezdxf
    ezdxf.options.write_fixed_meta_data_for_testing = True
    ol = outline(holes)
    u0, w0 = min(p[0] for p in ol), min(p[1] for p in ol)
    doc = ezdxf.new("R2010", setup=False)
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    msp.add_lwpolyline([(u - u0, w - w0) for u, w in ol], close=True)
    for u, w in holes:
        msp.add_circle((u - u0, w - w0), HOLE / 2)
    path = OUT / "dxf" / name
    tmp = path.with_suffix(".tmp")
    doc.saveas(tmp)
    if path.exists() and sorted(path.read_text().splitlines()) == sorted(tmp.read_text().splitlines()):
        tmp.unlink()
    else:
        tmp.replace(path)
    return max(p[0] for p in ol) - u0, max(p[1] for p in ol) - w0


def draw(g: dict, r: dict, plates: dict) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Circle

    colors = {"table": "#2f5f8f", "martyr": "#c8a26b", "caisse": "#5b7fa6", "portique": "#7f8c99",
              "moteur": "#3d4650", "chariot": "#b5651d", "chariot_haut": "#b5651d"}
    fig, ax = plt.subplots(figsize=(11, 9.6), dpi=120)
    u_wall = r["u_max"] + 20
    ax.axhline(0, color="#444", lw=1.5)
    ax.axhline(CEILING, color="#c0392b", lw=1.2, ls="--")
    ax.text(r["u_max"] - 520, CEILING + 25, f"plafond {CEILING / 1000:.2f} m".replace(".", ","),
            color="#c0392b", fontsize=10, va="bottom")
    ax.axvline(u_wall, color="#444", lw=2.5)
    ax.text(u_wall + 15, 1200, "mur", rotation=90, va="center", fontsize=10)
    for name, x0, x1, z0, z1, style in MACHINE:
        poly = [machine_to_room(x, z, W0) for x, z in rect(x0, x1, z0, z1)]
        dashed = style == "chariot_haut"
        ax.add_patch(Polygon(poly, closed=True, fc="none" if style in ("portique", "chariot_haut") else colors[style],
                             ec=colors[style], lw=1.2, ls="--" if dashed else "-", alpha=0.9, zorder=3))
    # Berceau
    beam = [machine_to_room(x, z, W0) for x, z in rect(g["x_bot"], X_TOP, Z_BEAM_BOT, Z_BEAM_TOP)]
    ax.add_patch(Polygon(beam, closed=True, fc="#2e8b57", ec="#1e5e3a", lw=1, zorder=2))
    u_pf, w_pt = g["post"]
    ax.add_patch(Polygon(rect(u_pf, u_pf + BEAM, FLOOR_TOP, w_pt), closed=True, fc="#2e8b57", ec="#1e5e3a", zorder=2))
    f0, f1 = g["floor"]
    ax.add_patch(Polygon(rect(f0, f1, CASTER, FLOOR_TOP), closed=True, fc="#2e8b57", ec="#1e5e3a", zorder=2))
    for uc in (f0 + 40, f1 - 40):
        ax.add_patch(Circle((uc, CASTER / 2), CASTER / 2 - 5, fc="#333", zorder=2))
    for key in ("bas", "haut"):
        ol = outline(plates[key])
        ax.add_patch(Polygon(ol, closed=True, fc="#f1c40f", ec="#9a7d0a", lw=0.8, alpha=0.85, zorder=4))
        for u, w in plates[key]:
            ax.add_patch(Circle((u, w), HOLE / 2 + 1, fc="#333", zorder=5))
    # Boîtier de commande sous la machine
    ub = g["foot"][0] + 100
    ax.add_patch(Polygon(rect(ub, ub + 380, FLOOR_TOP, FLOOR_TOP + 150), closed=True, fc="#999", ec="#555", zorder=2))
    ax.text(ub + 190, FLOOR_TOP + 75, "boîtier", ha="center", va="center", fontsize=8, color="white", zorder=6)
    # Le creux de la caisse : le dessous de la table, entre les pieds
    hu, hw = machine_to_room(880, (Z_LEG_BOTTOM + 60 + 14) / 2, W0)
    ax.text(hu, hw, "vide : le dessous de la table", ha="center", va="center", rotation=THETA,
            fontsize=8.5, color="#2f5f8f", style="italic", zorder=6)
    # Centre de gravité
    m, ucg, wcg = r["bas"][:3]
    ax.plot([ucg], [wcg], marker="o", ms=9, mfc="white", mec="black", mew=1.5, zorder=7)
    ax.text(ucg + 30, wcg, "centre de gravité", fontsize=9, va="center", zorder=7)
    # Chute des copeaux
    edge = machine_to_room(110, 171, W0)
    ax.annotate("", xy=(edge[0], FLOOR_TOP + 40), xytext=edge,
                arrowprops=dict(arrowstyle="->", color="#8e6b3a", ls=":", lw=1.2))
    ax.text(edge[0] - 15, (edge[1] + FLOOR_TOP) / 2, "copeaux", rotation=90, ha="right", va="center", fontsize=8, color="#8e6b3a")

    def dim_v(u, w0, w1, text, side=1):
        ax.annotate("", xy=(u, w0), xytext=(u, w1), arrowprops=dict(arrowstyle="<->", lw=0.9))
        ax.text(u + 15 * side, (w0 + w1) / 2, text, rotation=90, va="center", ha="left" if side > 0 else "right", fontsize=9)

    def dim_h(w, u0, u1, text):
        ax.annotate("", xy=(u0, w), xytext=(u1, w), arrowprops=dict(arrowstyle="<->", lw=0.9))
        ax.text((u0 + u1) / 2, w - 35, text, ha="center", va="top", fontsize=9)

    fmt = lambda v: f"{v / 1000:.2f} m".replace(".", ",")
    dim_v(r["u_min"] - 60, 0, r["top"], f"hauteur {fmt(r['top'])}", -1)
    dim_v(r["u_min"] + 120, r["work_low"], r["work_high"], f"zone utile de {fmt(r['work_low'])} à {fmt(r['work_high'])}")
    dim_h(-120, r["u_min"], u_wall, f"profondeur depuis le mur : {fmt(u_wall - r['u_min'])}")
    ax.text(g["foot"][0] + 95, FLOOR_TOP + 230, f"{THETA:.0f}°", fontsize=12, color="#1e5e3a", weight="bold")
    ax.set_title(f"Demi-Fab inclinée à {THETA:.0f}°, vue de côté (bout gauche), chariot en bas (en pointillé : en haut)",
                 fontsize=11)
    ax.set_xlim(r["u_min"] - 260, u_wall + 120)
    ax.set_ylim(-300, CEILING + 120)
    ax.set_aspect("equal")
    ax.axis("off")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(fc=colors["table"], label="demi-Fab (table)"),
                       Patch(fc=colors["caisse"], label="pieds raccourcis et cadre bas"),
                       Patch(fc="#2e8b57", label="berceau (profilés 60×60)"),
                       Patch(fc="#f1c40f", label="goussets acier 3 mm"),
                       Patch(fc=colors["moteur"], label="moteurs")],
              loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=3, fontsize=9, frameon=False)
    fig.tight_layout()
    fig.savefig(IMG, facecolor="white")


def longerons(g: dict) -> list[tuple[str, float, float]]:
    """Longerons 30×60 entre les deux cadres : (rôle, u de l'axe, w de l'axe)."""
    centre = g["foot"][0] + 290                       # axe du boîtier de commande
    u_pf, w_pt = g["post"]
    return [("sous le boîtier", centre - 144, CASTER + 30), ("sous le boîtier", centre + 144, CASTER + 30),
            ("entre les poteaux", u_pf + BEAM / 2, FLOOR_TOP + (w_pt - FLOOR_TOP) * 0.5)]


def draw_details(g: dict, plates: dict) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Circle, Rectangle

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13, 5.6), dpi=120, gridspec_kw={"width_ratios": [1.5, 1]})
    # Vue de dessus du berceau : Y en abscisse (le long du mur), u en ordonnée (mur en haut)
    f0, f1 = g["floor"]
    y_frames = (-1365.0, 105.0)
    for yc in y_frames:
        ax.add_patch(Rectangle((yc - 30, f0), 60, f1 - f0, fc="#2e8b57", ec="#1e5e3a"))
        for uc in (f0 + 40, f1 - 40):
            ax.add_patch(Circle((yc, uc), 32, fc="#333", zorder=4))
    for role, u, w in longerons(g):
        ax.add_patch(Rectangle((y_frames[0] + 30, u - 15), 1410, 30,
                               fc="#5b7fa6" if role == "sous le boîtier" else "#8fb0cf", ec="#2f5f8f", zorder=2))
    centre = g["foot"][0] + 290
    ax.add_patch(Rectangle((y_frames[0] + 120, centre - 190), 450, 380, fc="#999", ec="#555", alpha=0.85, zorder=3))
    ax.text(y_frames[0] + 345, centre, "boîtier de\ncommande", ha="center", va="center", fontsize=9, color="white", zorder=5)
    u_pf = g["post"][0]
    for yc in y_frames:
        ax.add_patch(Rectangle((yc - 30, u_pf), 60, 60, fc="#1e5e3a", zorder=5))
    ax.text(-630, u_pf + 30, "poteaux arrière, reliés par un longeron à mi-hauteur", ha="center", va="center",
            fontsize=8.5, zorder=6, bbox=dict(fc="white", ec="none", alpha=0.85))
    ax.text(-630, f0 + 40, "côté machine : roulettes avec patin de calage", ha="center", va="center", fontsize=8.5,
            zorder=6, bbox=dict(fc="white", ec="none", alpha=0.85))
    ax.axhline(f1 + 20, color="#444", lw=2.5)
    ax.text(-630, f1 + 45, "mur", ha="center", va="bottom", fontsize=10)
    ax.annotate("", xy=(y_frames[0] - 30, f0 - 70), xytext=(y_frames[1] + 30, f0 - 70), arrowprops=dict(arrowstyle="<->"))
    ax.text(-630, f0 - 95, f"{(y_frames[1] - y_frames[0] + 60) / 1000:.2f} m hors tout".replace(".", ","),
            ha="center", va="top", fontsize=9)
    ax.annotate("", xy=(y_frames[1] + 120, f0), xytext=(y_frames[1] + 120, f1), arrowprops=dict(arrowstyle="<->"))
    ax.text(y_frames[1] + 140, (f0 + f1) / 2, f"{(f1 - f0) / 1000:.2f} m".replace(".", ","), rotation=90,
            va="center", fontsize=9)
    ax.set_xlim(-1550, 330); ax.set_ylim(f0 - 230, f1 + 150)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Berceau vu de dessus, sans la machine", fontsize=11)
    # Goussets à plat, cotés
    off = 0.0
    for key, label in (("bas", "gousset du bas\n(pied de la poutre inclinée)"), ("haut", "gousset du haut\n(sur le poteau)")):
        ol = outline(plates[key])
        u0, w0 = min(p[0] for p in ol), min(p[1] for p in ol)
        bx.add_patch(Polygon([(u - u0 + off, w - w0) for u, w in ol], closed=True, fc="#f1c40f", ec="#9a7d0a"))
        for u, w in plates[key]:
            bx.add_patch(Circle((u - u0 + off, w - w0), HOLE / 2, fc="white", ec="#333"))
        wid = max(p[0] for p in ol) - u0
        hei = max(p[1] for p in ol) - w0
        bx.text(off + wid / 2, -15, f"{label}\n{wid:.0f} × {hei:.0f} mm, 8 trous Ø{HOLE:.1f}".replace(".", ","),
                ha="center", va="top", fontsize=8.5)
        off += wid + 70
    bx.set_xlim(-20, off); bx.set_ylim(-95, 270)
    bx.set_aspect("equal"); bx.axis("off")
    bx.set_title(f"Goussets en acier de {PLATE:.0f} mm, 4 de chaque (cad/steel/berceau/dxf/)", fontsize=11)
    fig.tight_layout()
    fig.savefig(IMG2, facecolor="white")


def main() -> None:
    (OUT / "dxf").mkdir(parents=True, exist_ok=True)
    g = geometry()
    plates = {"bas": holes_bottom(g), "haut": holes_top(g)}
    r = report(g)
    sizes = {k: write_dxf(f"Berceau_gousset_{k}_t3mm_x4.dxf", v) for k, v in plates.items()}
    cut = [
        ("Poutre inclinée", "60×60", round(g["incline_len"]), 2, "coupe d'équerre aux deux bouts"),
        ("Poteau arrière", "60×60", round(g["post_len"]), 2, "coupe d'équerre"),
        ("Poutre au sol", "60×60", round(g["floor_len"]), 2, "coupe d'équerre"),
        ("Longeron du berceau (2 sous le boîtier, 1 entre les poteaux)", "30×60", 1410, 3, "comme les traverses de la machine"),
    ]
    with open(OUT / "decoupe-profiles.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["piece", "section", "longueur_mm", "quantite", "remarque"])
        w.writerows(cut)
    # Même format que les parts.csv d'extract_steel.py, pour le dossier de découpe laser
    with open(OUT / "parts.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["name", "qty", "kind", "thickness_mm", "flat_size_mm", "assembly_path", "files"])
        for k, (a, b) in sizes.items():
            w.writerow([f"Berceau gousset {k}", 4, "flat", f"{PLATE:.1f}", f"{a:.1f} x {b:.1f}", "Berceau",
                        f"dxf/Berceau_gousset_{k}_t3mm_x4.dxf"])
    print(f"Angle {THETA:.0f}° ; point le plus bas à {LOW:.0f} mm ; haut de la machine à {r['top']:.0f} mm "
          f"({CEILING - r['top']:.0f} mm sous le plafond)")
    print(f"Profondeur hors tout {r['depth']:.0f} mm ; zone utile de {r['work_low']:.0f} à {r['work_high']:.0f} mm de haut")
    for label in ("bas", "haut"):
        m, ucg, wcg, front, rear, af, ar = r[label]
        print(f"Chariot en {label} : {m:.0f} kg, centre de gravité à {wcg:.0f} mm de haut ; "
              f"marge avant {front:.0f} mm ({af:.0f}°), arrière {rear:.0f} mm ({ar:.0f}°)")
    for p in cut:
        print(f"  {p[3]} × {p[0]} {p[1]} : {p[2]} mm")
    for k, (a, b) in sizes.items():
        print(f"  4 × gousset {k} : {a:.0f} × {b:.0f} mm, acier {PLATE:.0f} mm")
    try:
        draw(g, r, plates)
        draw_details(g, plates)
        print(f"-> {IMG.relative_to(ROOT)}, {IMG2.relative_to(ROOT)}")
    except ImportError:
        pass


if __name__ == "__main__":
    main()

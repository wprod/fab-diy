"""Étape 2 du modèle 3D : la machine telle que ce dépôt la construit -> cad/modele-3d/fab-diy.glb

Part du cache de scripts/step_to_mesh.py (le STEP Mekanika découpé en maillages)
et applique les choix du projet :

- demi-Fab : la moitié arrière du châssis est marquée « agrandissement » (montrée
  à la demande) ; crémaillère provisoire de 0,5 m, supports de capteurs arrière et
  chemin de câbles avancés comme dans docs/demi-fab.md ; une cornière, un gousset
  ou un pied est montré avec toute sa visserie, ou pas du tout ;
- axe Z350 : profilés 30×30 de 340 mm, rails de 300 mm à 5 vis, vis à billes de
  350 mm, moteur et palier du haut 100 mm plus haut (docs/notes-de-montage.md) ;
- affleureuse Makita dans un support Ø65 à la place de la broche 2,2 kW
  (silhouette simplifiée) ;
- roulettes FM-60 sur plaques de 8 mm à la place des pieds réglables ;
- martyr d'une seule épaisseur de MDF 18 mm : le morceau de 1500 mm, puis celui
  de 1000 mm à l'agrandissement ;
- boîtier de commande posé à plat sur les deux traverses basses avant (sa
  position le long des traverses est approximative).

Les axes mobiles sont des groupes (portique, chariotX, chariotZ) qu'une
visionneuse peut déplacer ; chaque pièce porte son nom, sa famille et sa ligne
de nomenclature (extras glTF). Le fichier est compressé avec gltfpack si npx est
disponible.

Usage :
    python3 scripts/step_to_mesh.py "cad/source/FAB V1.0.stp" /tmp/fab-mesh.pkl   # une fois, ~4 min
    python3 scripts/make_3d_model.py /tmp/fab-mesh.pkl
"""

from __future__ import annotations

import csv
import json
import pickle
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from step_to_mesh import mesh_shape  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cad" / "modele-3d" / "fab-diy.glb"
BOM = ROOT / "bom" / "variantes" / "demi-fab" / "fab-diy-bom.csv"

JOINT = 105.0          # jonction des longerons (Y), fin de la demi-Fab
REAR_SHIFT = -1530.0   # supports de capteurs arrière : du bout de la Fab au bout de la demi-Fab
TRAY_SHIFT = -1470.0   # chemin de câbles : entre pied avant et pied du milieu
Z_EXTRA = 100.0        # Z350 au lieu de Z250
Z_RAIL_SHIFT = 20.0    # rail Z de 300 mm : 1er trou à 30 mm du bout, au lieu de 10 mm sur le rail de 200 mm
LEG_REAR = JOINT + 30  # face arrière des pieds du milieu et de la traverse de jonction
GUSSET_T = 8.0         # épaisseur des goussets
GANTRY_FRONT = 695.9   # bord avant du portique dans le STEP
Y_HOME = -1395.0       # bord avant du portique en butée avant

# Famille -> nom affiché, couleur, métal, rugosité
CATS = {
    "alu": ("Profilés alu", "#c9ced4", 0.55, 0.42),
    "guidage": ("Rails, patins et vis à billes", "#8f979f", 0.75, 0.3),
    "transmission": ("Crémaillères, pignons et poulies", "#7d858c", 0.75, 0.35),
    "acier": ("Pièces en acier découpées", "#33383d", 0.35, 0.55),
    "moteurs": ("Moteurs", "#1c1e21", 0.3, 0.5),
    "visserie": ("Visserie et cornières", "#5a5f64", 0.6, 0.45),
    "capteurs": ("Capteurs et butées", "#d29a2e", 0.5, 0.4),
    "broche": ("Affleureuse Makita", "#00879b", 0.15, 0.45),
    "roulettes": ("Roulettes", "#2a2c2f", 0.2, 0.6),
    "martyr": ("Martyr MDF", "#b9966a", 0.0, 0.85),
    "boitier": ("Boîtier de commande", "#3c4247", 0.4, 0.5),
    "cables": ("Chemin de câbles", "#b3b9be", 0.7, 0.4),
}
# Teintes particulières à l'intérieur d'une famille
SHADES = {
    "bloc": "#55606c", "cornière": "#b4b9be", "écrou": "#9da3a8", "noir": "#18191b",
    "zinc": "#b8bdc2", "laiton": "#c9a24a", "caoutchouc": "#222325", "makita_noir": "#1a1a1a", "makita_alu": "#9fa6ad",
}


def classify(leaf: dict) -> tuple[str, str, str, str | None]:
    """(famille, nom affiché, clé de nomenclature, teinte particulière) d'une pièce du STEP."""
    ref, path = leaf["ref"], " > ".join(leaf["path"])
    top = leaf["path"][1] if len(leaf["path"]) > 1 else ""
    m = re.search(r"\bM(\d+)x(\d+)", ref)
    parent = leaf["path"][-1] if leaf["path"] else ""
    if "T-slot Nut" in ref:
        size = re.search(r"M(\d)", ref.split("Type")[-1])
        key = {"4": "M00554", "5": "M00555", "6": "M00556"}.get(size.group(1) if size else "", "")
        return "visserie", f"Écrou coulissant {('M' + size.group(1)) if size else ''}".strip(), key, "écrou"
    if "Angle Bracket 6060" in ref:
        return "visserie", "Cornière de 60", "M00063", "cornière"
    if "Angle Bracket 3030" in ref:
        return "visserie", "Cornière de 30", "M00062", "cornière"
    if "HGH20CA" in path or "HGH20CA" in ref:
        return "guidage", "Patin HGH20CA", "M00621", "bloc"
    if "Compression Spring" in ref:
        return "transmission", "Ressort de tension de courroie", "M00411", "zinc"
    if "Shoulder Screw" in ref:
        return "visserie", "Vis épaulée", "M00560" if "M8" in ref else "M00561", None
    if "DIN9021" in ref:
        return "visserie", "Rondelle large M6", "M01694", "zinc"
    if m and ("DIN912" in ref or "ISO7380" in ref or "DIN912" in path):
        return "visserie", f"Vis M{m.group(1)}×{m.group(2)}", "", "noir"
    if ("DIN912" in ref or "screw" in ref.lower()) and "Ballscrew" not in ref:
        return "visserie", "Vis", "", "noir"
    nut = "Nut" in ref and "Housing" not in ref and "Offset" not in ref
    if "Screws" in parent and "Nut" not in ref:
        return "visserie", "Vis", "", "noir"
    if nut and "Inductive Sensor" not in path:
        return "visserie", "Écrou", "", "écrou"
    if "Spacer" in ref:
        return "visserie", "Entretoise", "", "zinc"
    if "Angle bracket simple 2020" in parent or "Angle bracket simple 2020" in ref:
        return "visserie", "Cornière simple de 20", "M00064", "cornière"
    if "profile 30120" in ref:
        return "alu", "Longeron 30×120, 1530 mm", "M00058", None
    if "600mm I-type profile 3060" in path:
        return "alu", "Pied 30×60, 600 mm", "M00930", None
    if "1410mm I-type profile 6060" in path or "1410mm 6060 profile" in path:
        return "alu", "Traverse 60×60, 1410 mm", "M00060", None
    if "1410mm I-type profile 3060" in path or "1410mm 3060 profile" in path:
        return "alu", "Profilé 30×60, 1410 mm", "M00059", None
    if "V-Type profile 6060" in ref:
        return "alu", "Poutre du portique 60×60, 1530 mm", "M00061", None
    if "V-type profile 3030" in ref:
        return "alu", "Support de rail Z 30×30, 340 mm (Z350)", "M00055", None
    dx, dy, dz = (leaf["ext"][1] - leaf["ext"][0], leaf["ext"][3] - leaf["ext"][2], leaf["ext"][5] - leaf["ext"][4])
    if "Linear Rail" in ref or ("Linear Rail" in parent and max(dx, dy, dz) > 150):
        if "X Carriage" in top:
            return "guidage", "Rail HGR20, 300 mm (axe Z, Z350)", "M00624", None
        return "guidage", "Rail HGR20, 1500 mm (axe " + ("X)" if "Gantry" in top else "Y)"), "M00626", None
    if "HGW20CC" in path or "Sliding block" in path:
        return "guidage", "Patin à bride HGW20CC (chariot X)", "M00622", "bloc"
    if "Ballscrew SFU" in ref:
        if "X Carriage" in top:
            return "guidage", "Vis à billes Z, SFU1605, 350 mm (Z350)", "M00081", None
        return "guidage", "Vis à billes X, SFS1620, 1500 mm", "M00080", None
    if "SFU1605" in ref or "DSG16H" in ref or "Ballscrew Nut" in path:
        return "guidage", "Écrou de vis à billes et son support DSG16H", "M00704", None
    if "FK12" in path:
        return "guidage", "Palier fixe FK12", "M00512", None
    if "FF12" in path or "FF12" in ref:
        return "guidage", "Palier libre FF12", "M00511", None
    if "Straight Rack" in ref:
        return "transmission", "Crémaillère M2 trempée, 1 m (Dold)", "M00831", None
    if "Pinion & Pulley" in path:
        return "transmission", "Pignon M2 et poulie HTD-5M 80 dents", "M01685", None
    if "Radial Ball Bearing" in path:
        return "transmission", "Roulement 6301-2RS", "M00078", None
    if "Bearing Wheel V-slot" in ref:
        return "transmission", "Galet de tension de courroie", "M00882", None
    if "22004-051520" in ref:
        return "transmission", "Poulie HTD-5M 20 dents (moteur Y)", "M00733", None
    if "Coupler D25L30" in path:
        return "transmission", "Accouplement D25L30 (moteur Z)", "M00518", None
    if "Coupler D30L40" in path:
        return "transmission", "Accouplement D30L40 (moteur X)", "M00519", None
    if "Nema 23" in path:
        return "moteurs", "Moteur NEMA 23 en boucle fermée (axe Z)", "M00697", None
    if "Nema 34" in ref or "Nema 34" in path:
        axis = "X" if "Gantry" in top else "Y"
        return "moteurs", f"Moteur NEMA 34 en boucle fermée (axe {axis})", "M00699", None
    steel = [("Gantry_V2", "Flasque du portique, acier 10 mm", "M00284"),
             ("Gantry back plate", "Plaque arrière du portique, acier 8 mm", "M00285"),
             ("Rack & Pinion drive plate", "Plaque d'entraînement Y, acier 8 mm", "M00283"),
             ("Triangulation", "Gousset, acier 8 mm", "M00281"),
             ("Limit switches support", "Support de capteur de fin de course, acier 8 mm", "M00282"),
             ("X_Bearing blocks", "Plaque du chariot X, acier 8 mm", "M00360"),
             ("X_Bearing Z", "Plaque du palier bas de l'axe Z, acier 8 mm", "M00358"),
             ("X_Motor Z", "Plaque du moteur Z, acier 8 mm", "M00359"),
             ("Z_plate", "Plaque du chariot Z, acier 8 mm", "M00361"),
             ("Spindle plate", "Plaque porte-broche, acier 8 mm", "Spindle plate 8 mm (plaque porte-broche)"),
             ("Nut Offset bracket", "Équerre d'écrou de vis à billes, acier 8 mm", "M00354"),
             ("Bearing Support Offset Plate", "Cale de palier, acier 3 mm", "M00364"),
             ("Cable chain support", "Support de chaîne porte-câbles, acier 3 mm", "M00278")]
    for pat, label, key in steel:
        if pat in ref or pat in path.split(" > ")[-1:][0]:
            return "acier", label, key, None
    if "Inductive Sensor" in path:
        return "capteurs", "Capteur inductif M12 (fin de course)", "M00591", "laiton"
    if "Rubber bump" in path:
        return "capteurs", "Butée caoutchouc M8", "M00745", "caoutchouc"
    if "Cable Tray" in ref:
        return "cables", "Chemin de câbles 100×50, 1,5 m", "M00826", None
    if "Canti Lever" in ref:
        return "cables", "Console de chemin de câbles", "M00827", None
    if "Cable Chain" in path:
        return "cables", "Embout de chaîne porte-câbles", "M00391", "noir"
    return "visserie", "Petite pièce", "", None


# ---------------------------------------------------------------- géométrie --
def world_bbox(proto: dict, mat: np.ndarray) -> list[float]:
    lo, hi = proto["pos"].min(0), proto["pos"].max(0)
    corners = np.array([[x, y, z, 1] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    w = corners @ mat.T
    return [w[:, 0].min(), w[:, 0].max(), w[:, 1].min(), w[:, 1].max(), w[:, 2].min(), w[:, 2].max()]


def bake(proto: dict, mat: np.ndarray) -> dict:
    """Maillage passé dans le repère machine par `mat` (rotation, étirement, miroir)."""
    pos = np.c_[proto["pos"], np.ones(len(proto["pos"]))] @ mat.T
    nor = proto["nor"] @ np.linalg.inv(mat[:3, :3])  # transposée de l'inverse
    nor /= np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-12)
    idx = proto["idx"] if np.linalg.det(mat[:3, :3]) > 0 else proto["idx"][:, ::-1]
    return {"pos": pos[:, :3].astype(np.float32), "nor": nor.astype(np.float32), "idx": idx.copy()}


def translate(dx=0.0, dy=0.0, dz=0.0) -> np.ndarray:
    t = np.eye(4)
    t[:3, 3] = (dx, dy, dz)
    return t


def stretch(axis: int, anchor: float, factor: float) -> np.ndarray:
    s = np.eye(4)
    s[axis, axis] = factor
    s[axis, 3] = anchor * (1 - factor)
    return s


def z_rail_300(m: dict, z0: float) -> dict:
    """Rail Z de 200 mm (4 trous à 10 mm des bouts) -> rail de 300 mm (5 trous au pas de 60, à 30 mm des bouts).

    Le rail du STEP est une extrusion : seuls ses deux bouts et ses trous portent des sommets. Deux copies
    mises bout à bout : la première décalée de 20 mm et prolongée de 0 à 240 mm (4 trous), la seconde réduite
    à son dernier trou, de 240 à 300 mm. Les trous restent ronds, ce qu'un simple étirement ne permet pas."""
    z = m["pos"][:, 2].astype(np.float64) - z0
    assert not ((z > 0.5) & (z < 5)).any() and not ((z > 195) & (z < 199.5)).any(), "rail Z : maillage inattendu"
    lower = np.where(z < 0.5, 0.0, np.where(z > 199.5, 240.0, z + Z_RAIL_SHIFT))
    upper = np.where(z < 160, 240.0, np.where(z > 199.5, 300.0, z + Z_RAIL_SHIFT + 60))
    tz = z[m["idx"]]
    parts = []
    for new_z, keep in ((lower, ~(tz > 199.5).all(1)),      # sans le bout haut, noyé dans la seconde copie
                        (upper, ~(tz < 160).all(1))):       # sans ce qui est écrasé sur le plan de raccord
        pos = m["pos"].copy()
        pos[:, 2] = z0 + new_z
        parts.append({"pos": pos, "nor": m["nor"], "idx": m["idx"][keep]})
    return merge(*parts)


def occ_box(x0, x1, y0, y1, z0, z1):
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Pnt
    return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()


def occ_cyl(x, y, z, r, h, axis=(0, 0, 1)):
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
    from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
    return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z), gp_Dir(*axis)), r, h).Shape()


def occ_cut(a, b):
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
    return BRepAlgoAPI_Cut(a, b).Shape()


def occ_fillet(shape, r):
    from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
    from OCP.TopAbs import TopAbs_EDGE
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS
    f = BRepFilletAPI_MakeFillet(shape)
    e = TopExp_Explorer(shape, TopAbs_EDGE)
    while e.More():
        f.Add(r, TopoDS.Edge(e.Current()))
        e.Next()
    return f.Shape()



# ------------------------------------------------------------- allègement --
# Les vis du STEP ont leurs filets (14 000 triangles pour une M5x16, plus d'un
# millier de vis) : elles sont remplacées par une tête et une tige, les écrous et
# rondelles par des prismes, et les pièces encore trop fines sont simplifiées.
SEG = 12


def fix_winding(m: dict) -> dict:
    """Retourne les triangles dont le sens ne suit pas les normales."""
    p, n, t = m["pos"], m["nor"], m["idx"]
    geo = np.cross(p[t[:, 1]] - p[t[:, 0]], p[t[:, 2]] - p[t[:, 0]])
    flip = (geo * (n[t[:, 0]] + n[t[:, 1]] + n[t[:, 2]])).sum(1) < 0
    t = t.copy()
    t[flip] = t[flip][:, ::-1]
    return {"pos": p, "nor": n, "idx": t}


def merge(*ms: dict) -> dict:
    pos, nor, idx, base = [], [], [], 0
    for m in ms:
        pos.append(m["pos"]); nor.append(m["nor"]); idx.append(m["idx"] + base)
        base += len(m["pos"])
    return {"pos": np.vstack(pos).astype(np.float32), "nor": np.vstack(nor).astype(np.float32),
            "idx": np.vstack(idx).astype(np.uint32)}


def cyl_mesh(a: int, c, t0: float, t1: float, r: float, n: int = SEG) -> dict:
    """Prisme à n côtés d'axe `a` (0, 1, 2), de t0 à t1, centré en c (les deux autres axes)."""
    o = [i for i in range(3) if i != a]
    ang = np.arange(n) * 2 * np.pi / n + (np.pi / 6 if n == 6 else 0)
    ring = np.c_[np.cos(ang), np.sin(ang)]

    def pts(t, rr):
        q = np.zeros((len(rr), 3))
        q[:, a] = t
        q[:, o[0]] = c[0] + rr[:, 0] * r
        q[:, o[1]] = c[1] + rr[:, 1] * r
        return q
    side = np.vstack([pts(t0, ring), pts(t1, ring)])
    sn = np.zeros((2 * n, 3))
    sn[:, o[0]], sn[:, o[1]] = np.tile(ring[:, 0], 2), np.tile(ring[:, 1], 2)
    i = np.arange(n)
    j = (i + 1) % n
    st = np.r_[np.c_[i, j, n + j], np.c_[i, n + j, n + i]]
    meshes = [{"pos": side, "nor": sn, "idx": st}]
    for t, sign in ((t0, -1), (t1, 1)):
        cp = np.vstack([pts(t, np.zeros((1, 2))), pts(t, ring)])
        cn = np.zeros((n + 1, 3))
        cn[:, a] = sign if t1 > t0 else -sign
        meshes.append({"pos": cp, "nor": cn, "idx": np.c_[np.zeros(n, int), 1 + i, 1 + j]})
    return fix_winding(merge(*meshes))


def box_mesh(lo, hi) -> dict:
    ms = []
    for a in range(3):
        for side in (0, 1):
            o = [i for i in range(3) if i != a]
            q = np.zeros((4, 3))
            q[:, a] = (lo, hi)[side][a]
            for k, (u, v) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                q[k, o[0]] = (lo, hi)[u][o[0]]
                q[k, o[1]] = (lo, hi)[v][o[1]]
            nn = np.zeros((4, 3))
            nn[:, a] = 1 if side else -1
            ms.append({"pos": q, "nor": nn, "idx": np.array([[0, 1, 2], [0, 2, 3]])})
    return fix_winding(merge(*ms))


def screw_proxy(m: dict) -> dict:
    p = m["pos"].astype(np.float64)
    lo, hi = p.min(0), p.max(0)
    a = int(np.argmax(hi - lo))
    o = [i for i in range(3) if i != a]
    c = [(lo[o[0]] + hi[o[0]]) / 2, (lo[o[1]] + hi[o[1]]) / 2]
    t = (p[:, a] - lo[a]) / max(hi[a] - lo[a], 1e-9)
    r = np.hypot(p[:, o[0]] - c[0], p[:, o[1]] - c[1])
    head_lo = r[t < 0.15].max(initial=0) >= r[t > 0.85].max(initial=0)
    R = r.max()
    big = r > 0.8 * R
    span = t[big]
    if head_lo:
        hl = span.max() if len(span) else 0.3
    else:
        hl = 1 - span.min() if len(span) else 0.3
    hl = min(max(hl, 0.08), 0.6) * (hi[a] - lo[a])
    mid = (t > 0.45) & (t < 0.75) if head_lo else (t > 0.25) & (t < 0.55)
    rs = np.percentile(r[mid], 90) if mid.any() else R * 0.6
    if head_lo:
        return merge(cyl_mesh(a, c, lo[a], lo[a] + hl, R), cyl_mesh(a, c, lo[a] + hl, hi[a], rs, 8))
    return merge(cyl_mesh(a, c, hi[a] - hl, hi[a], R), cyl_mesh(a, c, lo[a], hi[a] - hl, rs, 8))


def axis_proxy(m: dict, longest: bool, n: int) -> dict:
    p = m["pos"]
    lo, hi = p.min(0).astype(np.float64), p.max(0).astype(np.float64)
    d = hi - lo
    a = int(np.argmax(d) if longest else np.argmin(d))
    o = [i for i in range(3) if i != a]
    return cyl_mesh(a, [(lo[o[0]] + hi[o[0]]) / 2, (lo[o[1]] + hi[o[1]]) / 2], lo[a], hi[a],
                    max(d[o[0]], d[o[1]]) / 2, n)


def cluster(m: dict, cell: float) -> dict:
    """Simplification par grille : fusionne les sommets d'une même case, facettes à plat."""
    q = np.floor(m["pos"] / cell).astype(np.int64)
    _, inv = np.unique(q, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    cnt = np.bincount(inv)
    pos = np.zeros((len(cnt), 3))
    np.add.at(pos, inv, m["pos"])
    pos /= cnt[:, None]
    t = inv[m["idx"]]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    _, keep = np.unique(np.sort(t, axis=1), axis=0, return_index=True)
    t = t[np.sort(keep)]
    v = pos[t].reshape(-1, 3)
    fn = np.cross(v[1::3] - v[0::3], v[2::3] - v[0::3])
    fn /= np.maximum(np.linalg.norm(fn, axis=1, keepdims=True), 1e-12)
    return {"pos": v.astype(np.float32), "nor": np.repeat(fn, 3, axis=0).astype(np.float32),
            "idx": np.arange(len(v), dtype=np.uint32).reshape(-1, 3)}


def lighten(m: dict, ref: str) -> dict:
    if re.search(r"T-slot Nut", ref):
        return box_mesh(m["pos"].min(0), m["pos"].max(0))
    if re.search(r"Housing", ref) is None and re.search(r"(^|\b)(DIN985|DIN934|DIN439|Counter Nut|Nut)\b", ref):
        return axis_proxy(m, False, 6)
    if re.search(r"DIN9021|Washer", ref):
        return axis_proxy(m, False, SEG)
    if re.search(r"Ballscrew SFU", ref):
        return axis_proxy(m, True, 20)
    if re.search(r"DIN912|ISO7380|DIN7991|Shoulder Screw|schr_|Screw", ref) or re.match(r"M\d+x\d+", ref):
        return screw_proxy(m)
    lo, hi = m["pos"].min(0), m["pos"].max(0)
    diag = float(np.linalg.norm(hi - lo))
    if diag < 150 and len(m["idx"]) > 2500:     # petites pièces moulées (cornières, écrous de vis à billes)
        return cluster(m, max(0.3, diag / 45))
    if len(m["idx"]) > 12000:
        return cluster(m, float(np.clip(diag / 90, 0.4, 3.0)))
    return m

# -------------------------------------------------------------- écriture GLB --
class Gltf:
    def __init__(self) -> None:
        self.bin = bytearray()
        self.views, self.accessors, self.meshes, self.materials, self.nodes = [], [], [], [], []
        self.mat_index: dict[str, int] = {}

    def _view(self, data: bytes, target: int) -> int:
        while len(self.bin) % 4:
            self.bin.append(0)
        self.views.append({"buffer": 0, "byteOffset": len(self.bin), "byteLength": len(data), "target": target})
        self.bin += data
        return len(self.views) - 1

    def _accessor(self, arr: np.ndarray, comp: int, kind: str, target: int, bounds=False) -> int:
        acc = {"bufferView": self._view(arr.tobytes(), target), "componentType": comp,
               "count": len(arr) if kind != "SCALAR" else arr.size, "type": kind}
        if bounds:
            acc["min"], acc["max"] = arr.min(0).tolist(), arr.max(0).tolist()
        self.accessors.append(acc)
        return len(self.accessors) - 1

    def material(self, color: str, metal: float, rough: float) -> int:
        key = f"{color}/{metal}/{rough}"
        if key not in self.mat_index:
            rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            rgb = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]  # sRGB -> linéaire
            self.materials.append({"name": key, "pbrMetallicRoughness": {
                "baseColorFactor": rgb + [1.0], "metallicFactor": metal, "roughnessFactor": rough}})
            self.mat_index[key] = len(self.materials) - 1
        return self.mat_index[key]

    def mesh(self, m: dict, material: int, name: str) -> int:
        idx = m["idx"].reshape(-1)
        small = idx.max() < 65536
        prim = {"attributes": {"POSITION": self._accessor(m["pos"], 5126, "VEC3", 34962, True),
                               "NORMAL": self._accessor(m["nor"], 5126, "VEC3", 34962)},
                "indices": self._accessor(idx.astype(np.uint16 if small else np.uint32),
                                          5123 if small else 5125, "SCALAR", 34963),
                "material": material}
        self.meshes.append({"name": name, "primitives": [prim]})
        return len(self.meshes) - 1

    def node(self, name: str, **kw) -> int:
        self.nodes.append({"name": name, **{k: v for k, v in kw.items() if v is not None}})
        return len(self.nodes) - 1

    def write(self, path: Path, root: int) -> None:
        doc = {"asset": {"version": "2.0", "generator": "fab-diy scripts/make_3d_model.py"},
               "scene": 0, "scenes": [{"nodes": [root]}], "nodes": self.nodes, "meshes": self.meshes,
               "materials": self.materials, "accessors": self.accessors, "bufferViews": self.views,
               "buffers": [{"byteLength": len(self.bin)}]}
        js = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode()
        js += b" " * (-len(js) % 4)
        while len(self.bin) % 4:
            self.bin.append(0)
        with open(path, "wb") as fh:
            fh.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(self.bin)))
            fh.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
            fh.write(struct.pack("<II", len(self.bin), 0x004E4942) + bytes(self.bin))


# ------------------------------------------------------------------ assemblage --
def main(cache: str) -> None:
    data = pickle.load(open(cache, "rb"))
    protos, leaves = data["protos"], data["leaves"]
    refs = {lf["proto"]: lf["ref"] for lf in leaves}
    before = sum(len(protos[lf["proto"]]["idx"]) for lf in leaves)
    protos = {k: lighten(v, refs.get(k, "")) for k, v in protos.items()}
    after = sum(len(protos[lf["proto"]]["idx"]) for lf in leaves)
    print(f"Triangles affichés : {before} -> {after}")
    for lf in leaves:
        lf["ext"] = world_bbox(protos[lf["proto"]], lf["matrix"])

    parts = []   # dict(group, mesh (proto id ou maillage), matrix, cat, label, key, shade, variant)

    def add(group, lf_or_mesh, matrix, cat, label, key, shade=None, variant=None, unit=None):
        parts.append({"group": group, "mesh": lf_or_mesh, "matrix": matrix, "cat": cat, "label": label,
                      "key": key, "shade": shade, "variant": variant, "unit": unit})

    # Pièces achetées d'un bloc mais faites de plusieurs solides dans le STEP (capteur, moteur...) :
    # un clic les sélectionne ensemble.
    units = r"Inductive Sensor|Nema|Flange Bearing Support|Pinion & Pulley|Coupler|Ballscrew Nut|Slide Block|Radial Ball Bearing|Cable Chain Male|Rubber bump"

    # Sous-ensembles du châssis : une cornière, un gousset ou un pied, avec sa visserie. Toute la visserie
    # suit la pièce principale : elle apparaît dans les mêmes vues qu'elle, jamais seule ni sans elle.
    sub_rx = re.compile(r"Angle Bracket 3030 \+ Screws|Angle Bracket 6060 \(Gubo\) & Screws|Gusset plate"
                        r"|600mm I-type profile 3060")

    def sub_key(lf):
        hit = [i for i, n in enumerate(lf["path"]) if sub_rx.search(n)]
        return tuple(lf["path"][:hit[-1] + 1]) if hit else None

    main_ext: dict[tuple, list[float]] = {}    # encombrement de la pièce principale (la plus grande)
    for lf in leaves:
        k = sub_key(lf)
        if k is not None:
            e = lf["ext"]
            size = (e[1] - e[0]) + (e[3] - e[2]) + (e[5] - e[4])
            if k not in main_ext or size > main_ext[k][0]:
                main_ext[k] = (size, e)

    spindle = None
    for lf in leaves:
        top = lf["path"][1] if len(lf["path"]) > 1 else ""
        ref, path = lf["ref"], " > ".join(lf["path"])
        x0, x1, y0, y1, z0, z1 = lf["ext"]
        cy = (y0 + y1) / 2
        if "Spindle v2" in ref:          # broche 2,2 kW : remplacée par la Makita
            spindle = lf
            continue
        if "Knuckle Foot" in path or "Foot Plate" in ref:   # pieds réglables : remplacés par les roulettes
            continue
        cat, label, key, shade = classify(lf)
        hit = next((i for i, n in enumerate(lf["path"]) if re.search(units, n)), None)
        unit = " > ".join(lf["path"][:hit + 1]) + "|" + label if cat != "visserie" and hit is not None else None
        mat = lf["matrix"]
        group = ("chariotZ" if "Z Carriage" in top else "chariotX" if "X Carriage" in top
                 else "portique" if ("Gantry" in top or "Motor & Pinion" in top) else "chassis")
        if group == "chariotX":           # axe Z350
            if "profile 3030" in ref:
                add(group, bake(protos[lf["proto"]], stretch(2, z0, (z1 - z0 + Z_EXTRA) / (z1 - z0)) @ mat),
                    np.eye(4), cat, label, key, shade)
                continue
            if "Linear Rail" in ref and z1 - z0 > 150:     # rail de 300 mm, au ras du bas du profilé
                add(group, z_rail_300(bake(protos[lf["proto"]], mat), z0), np.eye(4), cat, label, key, shade)
                continue
            if "Profile +rail" in path and ("M5x16" in ref or "T-slot Nut I-Type M5" in ref):
                # vis et écrous du rail : 5 par rail au lieu de 4, la 5e copiée de celle du haut
                add(group, lf["proto"], translate(dz=Z_RAIL_SHIFT) @ mat, cat, label, key, shade, unit=unit)
                if z0 > 440:
                    add(group, lf["proto"], translate(dz=Z_RAIL_SHIFT + 60) @ mat, cat, label, key, shade,
                        unit=unit)
                continue
            if "Ballscrew SFU" in ref:
                add(group, bake(protos[lf["proto"]], stretch(2, z0, (z1 - z0 + Z_EXTRA) / (z1 - z0)) @ mat),
                    np.eye(4), cat, label, key, shade)
                continue
            if (z0 >= 440 and y1 <= 906) or "X_Motor Z" in ref:
                mat = translate(dz=Z_EXTRA) @ mat
            add(group, lf["proto"], mat, cat, label, key, shade, unit=unit)
            continue
        if group != "chassis":
            add(group, lf["proto"], mat, cat, label, key, shade, unit=unit)
            continue
        # Châssis : demi-Fab ou agrandissement
        if "Straight Rack" in ref:
            if y0 < -1000:
                add(group, lf["proto"], mat, cat, label, key, shade, unit=unit)
            elif y0 < 0:   # 2e crémaillère : bout provisoire de 0,5 m en demi-Fab
                add(group, bake(protos[lf["proto"]], stretch(1, y0, (JOINT - y0) / (y1 - y0)) @ mat), np.eye(4),
                    cat, "Crémaillère provisoire M2, 0,5 m (demi-Fab)",
                    "Crémaillère provisoire M2 24×24, 0,5 m (demi-Fab)", "zinc", "demi")
                add(group, lf["proto"], mat, cat, "Crémaillère M2 (agrandissement : barre Gambini de 2 m)",
                    "M00831", shade, "full")
            else:
                add(group, lf["proto"], mat, cat, "Crémaillère M2 (agrandissement : barre Gambini de 2 m)",
                    "M00831", shade, "full")
            continue
        if "Cable Tray" in ref or "Canti Lever" in ref:
            add(group, lf["proto"], translate(dy=TRAY_SHIFT) @ mat, cat, label, key, shade, "demi")
            add(group, lf["proto"], mat, cat, label, key, shade, "full")
            continue
        k = sub_key(lf)
        if k is not None:
            a = main_ext[k][1]
            if "Gusset" in k[-1]:
                # Demi-Fab : 8 goussets. Ceux des pieds du milieu en font partie, sauf les deux qui partent
                # vers l'arrière ; les deux en travers sont vissés sur la face arrière de ces pieds.
                in_demi = a[3] <= LEG_REAR + GUSSET_T + 1
            else:
                in_demi = (a[2] + a[3]) / 2 <= JOINT + 1
            add(group, lf["proto"], mat, cat, label, key, shade, None if in_demi else "full", unit)
            continue
        if cy > 1615:   # bout arrière : supports de capteurs, capteurs, butées
            add(group, lf["proto"], translate(dy=REAR_SHIFT) @ mat, cat, label, key, shade, "demi", unit)
            add(group, lf["proto"], mat, cat, label, key, shade, "full", unit)
            continue
        add(group, lf["proto"], mat, cat, label, key, shade, "full" if cy > JOINT + 1 else None, unit)

    # --- Pièces ajoutées -----------------------------------------------------
    extra = []   # (group, shape ou maillage, cat, label, key, shade, variant)
    # Affleureuse Makita dans son support Ø65, à la place de la broche 2,2 kW
    sp = protos[spindle["proto"]]
    pos = np.c_[sp["pos"], np.ones(len(sp["pos"]))] @ spindle["matrix"].T
    zb = pos[:, 2].min()
    low = pos[pos[:, 2] < zb + 12]
    ax, ay = (low[:, 0].min() + low[:, 0].max()) / 2, (low[:, 1].min() + low[:, 1].max()) / 2
    plate_face = spindle["ext"][3]
    mk = [(occ_cyl(ax, ay, zb, 11, 18), "makita_noir", "Écrou de pince de la Makita"),
          (occ_cyl(ax, ay, zb + 18, 15, 10), "makita_alu", "Affleureuse Makita (nez)"),
          (occ_cyl(ax, ay, zb + 28, 32.5, 108), "makita_alu", "Affleureuse Makita, corps Ø65"),
          (occ_cyl(ax, ay, zb + 136, 36, 62), None, "Affleureuse Makita, moteur"),
          (occ_cyl(ax, ay, zb + 198, 29, 12), "makita_noir", "Affleureuse Makita, capot")]
    for shape, shade, label in mk:
        extra.append(("chariotZ", shape, "broche", "Affleureuse Makita RT0701C (silhouette)",
                      "Broche 2,2 kW refroidie air, ER20, 6000-24000 tr/min, 220 V", shade, None, "makita"))
    clamp = occ_cut(occ_box(ax - 45, ax + 45, ay - 42, plate_face, zb + 86, zb + 136),
                    occ_cyl(ax, ay, zb + 80, 32.5, 70))
    extra.append(("chariotZ", clamp, "broche", "Support de fraiseuse alu Ø65", "Support de broche Ø80 mm",
                  "cornière", None, None))
    # Roulettes FM-60 sous une plaque de 8 mm, au bout de chaque pied
    floor = 0.0
    for lf in leaves:
        x0, x1, y0, y1, z0, z1 = lf["ext"]
        if "600mm I-type profile 3060" in " > ".join(lf["path"]) and z1 - z0 > 590:
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            var = "full" if cy > JOINT + 1 else None
            zp = z0 - 8
            floor = min(floor, zp - 85)
            extra.append(("chassis", occ_box(cx - 36.5, cx + 36.5, cy - 36.5, cy + 36.5, zp, z0), "acier",
                          "Plaque de roulette, acier 8 mm", "Plaques de roulette acier 8 mm", None, var, None))
            pieces = [(occ_box(cx - 36.5, cx + 36.5, cy - 36.5, cy + 36.5, zp - 4, zp), "zinc"),
                      (occ_cyl(cx, cy, zp - 16, 28, 12), "zinc"),
                      (occ_box(cx - 20, cx + 20, cy - 34, cy + 14, zp - 58, zp - 16), None),
                      (occ_cyl(cx - 12, cy - 12, zp - 60, 25, 24, (1, 0, 0)), "caoutchouc"),
                      (occ_cyl(cx, cy + 22, zp - 70, 13, 54), "zinc"),
                      (occ_cyl(cx, cy + 22, zp - 76, 21, 6), "caoutchouc")]
            for shape, shade in pieces:
                extra.append(("chassis", shape, "roulettes", "Roulette à patin de calage FM-60",
                              "Roulettes à patin de calage", shade, var, f"roulette {cx:.0f} {cy:.0f}"))
    # Martyr : une épaisseur de MDF 18 mm sur les traverses de table (dessus à Z 135)
    # Le panneau de 2500 × 1220 est coupé à 1500 mm : ce morceau va du bord avant de la table (Y_HOME) au
    # milieu de la traverse de jonction ; celui de 1000 mm le prolonge à l'agrandissement.
    extra.append(("chassis", occ_box(110, 1330, Y_HOME, JOINT, 135, 153), "martyr",
                  "Martyr MDF 18 mm, 1500 × 1220", "Martyr : panneaux MDF 18 mm 250×122 cm", None, None, None))
    extra.append(("chassis", occ_box(110, 1330, JOINT, JOINT + 1000, 135, 153), "martyr",
                  "Martyr MDF 18 mm, 1000 × 1220 (second morceau du panneau)",
                  "Martyr : panneaux MDF 18 mm 250×122 cm", None, "full", None))
    # Boîtier de commande posé sur les deux traverses basses avant (Y -1262 et -974, dessus à Z -375)
    box = occ_fillet(occ_box(60, 513, -1308, -928, -360, -228), 4)
    extra.append(("chassis", box, "boitier", "Boîtier de commande (position approximative)",
                  "M00280", None, None, None))
    for i in range(2):
        extra.append(("chassis", occ_cyl(80 + 40 * i, -1308, -300, 9, 8, (0, -1, 0)), "boitier",
                      "Embase XLR des moteurs", "M00917", "noir", None, None))
    extra.append(("chassis", occ_cyl(286, -1118, -228, 46, 3), "boitier", "Grille du ventilateur 92 mm",
                  "M00515", "zinc", None, None))

    for group, shape, cat, label, key, shade, var, unit in extra:
        add(group, mesh_shape(shape), np.eye(4), cat, label, key, shade, var, unit)

    # --- Écriture -------------------------------------------------------------
    g = Gltf()
    mesh_cache: dict[tuple, int] = {}
    unit_ids: dict[str, int] = {}
    groups: dict[str, list[int]] = {k: [] for k in ("chassis", "portique", "chariotX", "chariotZ")}
    for i, p in enumerate(parts):
        name, color, metal, rough = CATS[p["cat"]]
        if p["shade"]:
            color = SHADES[p["shade"]]
        mat_i = g.material(color, metal, rough)
        mesh, matrix = p["mesh"], p["matrix"]
        if isinstance(mesh, str) and np.linalg.det(matrix[:3, :3]) < 0:   # miroir : cuit dans le maillage
            mesh, matrix = bake(protos[mesh], matrix), np.eye(4)
        if isinstance(mesh, str):
            k = (mesh, mat_i)
            if k not in mesh_cache:
                mesh_cache[k] = g.mesh(protos[mesh], mat_i, p["label"])
            mi = mesh_cache[k]
        else:
            mi = g.mesh(mesh, mat_i, p["label"])
        extras = {"l": p["label"], "c": p["cat"]}
        if p["key"]:
            extras["k"] = p["key"]
        if p["variant"]:
            extras["v"] = p["variant"]
        if p["unit"]:
            extras["g"] = unit_ids.setdefault(p["unit"] + (p["variant"] or ""), len(unit_ids))
        node = {"mesh": mi, "extras": extras}
        if not np.allclose(matrix, np.eye(4)):
            node["matrix"] = matrix.T.reshape(-1).tolist()
        groups[p["group"]].append(g.node(f"p{i}", **node))

    # Lignes de nomenclature citées par les pièces
    keys = {p["key"] for p in parts if p["key"]}
    bom = {}
    for r in csv.DictReader(open(BOM, newline="", encoding="utf-8")):
        k = r["ref_mekanika"] or r["designation"]
        if k in keys:
            bom[k] = {"p": r["produit"], "f": r["fournisseur"], "q": r["quantite_achat"],
                      "u": r["prix_unitaire_ttc_eur"], "t": r["total_ttc_eur"]}

    # Repère : Z machine vers le haut -> Y glTF vers le haut, en millimètres
    zc = g.node("chariotZ", children=groups["chariotZ"], translation=[0.0, 0.0, 40.0])
    xc = g.node("chariotX", children=groups["chariotX"] + [zc], translation=[0.0, 0.0, 0.0])
    yc = g.node("portique", children=groups["portique"] + [xc],
                translation=[0.0, Y_HOME + 585 - GANTRY_FRONT, 0.0])
    ch = g.node("chassis", children=groups["chassis"])
    root = g.node("fab-diy", children=[ch, yc], rotation=[-0.7071068, 0.0, 0.0, 0.7071068], extras={
        "cats": {k: v[0] for k, v in CATS.items()}, "colors": {k: v[1] for k, v in CATS.items()}, "bom": bom,
        "axes": {"gantry_front": GANTRY_FRONT, "y_home": Y_HOME, "x_mid": 665, "z_step": 110,
                 "travel": {"x": 1330, "y_demi": 1170, "y_full": 2700, "z": 210}},
        "floor": floor})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "brut.glb"
        g.write(raw, root)
        print(f"{len(parts)} pièces, {len(g.meshes)} maillages, GLB brut {raw.stat().st_size / 1e6:.1f} Mo")
        npx = shutil.which("npx")
        if npx:
            subprocess.run([npx, "--yes", "gltfpack@0.22.0", "-i", str(raw), "-o", str(OUT),
                            "-cc", "-kn", "-km", "-ke"], check=True)
        else:
            shutil.copy(raw, OUT)
    print(f"-> {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1e6:.1f} Mo)")


if __name__ == "__main__":
    main(sys.argv[1])

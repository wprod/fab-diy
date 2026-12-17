#!/usr/bin/env python3
"""PDF des pièces acier du dossier de découpe : une page de garde, puis une page par référence.

Lit notice/0-commandes-completes/liste-decoupe.csv (écrite par make_laser_quote.py) et les
fichiers DXF / STEP qu'elle nomme. Les plaques sont dessinées à plat ; les tôles pliées en
trois vues filaires tirées du STEP. À relancer après make_laser_quote.py.

Usage : python3 scripts/make_parts_pdf.py
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import preview_dxf  # noqa: E402

LIST = ROOT / "notice/0-commandes-completes/liste-decoupe.csv"
OUT = ROOT / "notice/0-commandes-completes/pieces-acier.pdf"
STEEL = ROOT / "cad/steel"
A4 = (11.69, 8.27)  # paysage, en pouces

ROLE = {  # par début de nom de fichier
    "Gantry_V2": "flasques du portique",
    "Gantry_back_plate": "plaque arrière du portique",
    "Fab_XL_X_Bearing_Z": "chariot : support de palier de la vis Z",
    "Fab_XL_X_Bearing_blocks": "chariot : plaque des patins de l'axe X",
    "Fab_XL_X_Motor_Z": "chariot : support du moteur Z",
    "Fab_XL_Z_plate": "chariot : plaque mobile de l'axe Z",
    "Spindle_plate": "chariot : plaque de la fraiseuse",
    "Nut_Offset_bracket": "équerres d'écrou des vis à billes",
    "Bearing_Support_Offset": "cales des paliers de vis à billes",
    "Limit_switches_support": "supports des capteurs de fin de course",
    "Plaque_roulette": "plaques de roulette, sous les pieds",
    "Rack_Pinion_drive_plate": "plaques d'entraînement de l'axe Y",
    "Triangulation": "goussets du châssis",
    "Cable_chain_support": "supports de chaîne porte-câbles",
    "Fab_Control_Unit_Base": "fond du boîtier de commande",
    "Fab_Control_Unit_Cover": "capot du boîtier de commande",
}


def find(name: str) -> Path:
    hits = sorted(STEEL.glob(f"*/**/{name}")) + sorted(STEEL.glob(f"*/{name}"))
    hits = [h for h in hits if "devis" not in h.parts]
    if not hits:
        raise FileNotFoundError(name)
    return hits[0]


def fr(x: float) -> str:
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def holes(path: Path) -> str:
    import ezdxf
    c = Counter(round(2 * e.dxf.radius, 2) for e in ezdxf.readfile(path).modelspace() if e.dxftype() == "CIRCLE")
    return " ; ".join(f"{n} × Ø{fr(d)}" for d, n in sorted(c.items())) or "aucun trou rond"


def step_edges(path: Path):
    """Arêtes du STEP, en polylignes 3D."""
    from OCP.BRepAdaptor import BRepAdaptor_Curve
    from OCP.GCPnts import GCPnts_QuasiUniformDeflection
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_EDGE
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS

    r = STEPControl_Reader()
    r.ReadFile(str(path))
    r.TransferRoots()
    out, ex = [], TopExp_Explorer(r.OneShape(), TopAbs_EDGE)
    while ex.More():
        c = BRepAdaptor_Curve(TopoDS.Edge(ex.Current()))
        d = GCPnts_QuasiUniformDeflection(c, 0.05)
        if d.IsDone() and d.NbPoints() > 1:
            out.append([(p.X(), p.Y(), p.Z()) for p in (d.Value(i) for i in range(1, d.NbPoints() + 1))])
        ex.Next()
    return out


def draw_step(fig, box, path: Path) -> str:
    edges = step_edges(path)
    pts = [p for e in edges for p in e]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    size = sorted((hi[i] - lo[i] for i in range(3)), reverse=True)
    views = [("vue de dessus", 0, 1), ("vue de face", 0, 2), ("vue de côté", 1, 2)]
    x0, y0, w, h = box
    for k, (title, a, b) in enumerate(views):
        ax = fig.add_axes([x0 + k * w / 3, y0, w / 3 - 0.01, h])
        for e in edges:
            ax.plot([p[a] for p in e], [p[b] for p in e], "k", lw=0.5)
        ax.set_aspect("equal", "datalim")
        ax.axis("off")
        ax.set_title(f"{title} — {fr(hi[a] - lo[a])} × {fr(hi[b] - lo[b])} mm", fontsize=8)
    return "encombrement plié " + " × ".join(fr(s) for s in size) + " mm"


def header(fig, title: str, sub: str, page: str) -> None:
    fig.text(0.05, 0.93, title, fontsize=17, weight="bold")
    fig.text(0.05, 0.895, sub, fontsize=10, color="#444")
    fig.text(0.95, 0.03, page, fontsize=8, ha="right", color="#666")
    fig.text(0.05, 0.03, "Fab DIY — pièces acier S235 à découper au laser", fontsize=8, color="#666")


def main() -> None:
    plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
    with open(LIST, newline="") as fh:
        rows = list(csv.DictReader(fh))
    total = sum(int(r["quantite"]) for r in rows)
    n = len(rows) + 1
    with PdfPages(OUT, metadata={"Title": "Fab DIY — pièces acier", "CreationDate": None, "ModDate": None}) as pdf:
        fig = plt.figure(figsize=A4)
        header(fig, "Pièces acier à découper", f"{len(rows)} références, {total} pièces, acier S235 — "
               "les cotes font foi dans les fichiers DXF et STEP joints, pas sur ce document", f"1 / {n}")
        ax = fig.add_axes([0.05, 0.08, 0.9, 0.78])
        ax.axis("off")
        cells = [[str(i + 2), r["fichier"], next((v for k, v in ROLE.items() if r["fichier"].startswith(k)), ""),
                  fr(float(r["epaisseur_mm"])), r["quantite"], r["type"].split(" (")[0],
                  r["dimensions_mm"].replace(".0", "").replace(" x ", " × ") or "voir STEP"] for i, r in enumerate(rows)]
        t = ax.table(cellText=cells, colLabels=["Page", "Fichier", "Rôle", "Ép. (mm)", "Qté", "Type", "Dimensions (mm)"],
                     colWidths=[0.05, 0.36, 0.29, 0.07, 0.05, 0.08, 0.13], loc="upper center", cellLoc="left")
        t.auto_set_font_size(False)
        t.set_fontsize(8)
        t.scale(1, 1.55)
        for (r_, _c), cell in t.get_celld().items():
            cell.set_edgecolor("#bbb")
            if r_ == 0:
                cell.set_facecolor("#222")
                cell.get_text().set_color("white")
        pdf.savefig(fig)
        plt.close(fig)

        for i, r in enumerate(rows):
            path = find(r["fichier"])
            role = next((v for k, v in ROLE.items() if r["fichier"].startswith(k)), "")
            fig = plt.figure(figsize=A4)
            header(fig, role[:1].upper() + role[1:], r["fichier"], f"{i + 2} / {n}")
            box = (0.05, 0.31, 0.9, 0.54)
            if path.suffix == ".dxf":
                ax = fig.add_axes(box)
                preview_dxf.draw(ax, path)
                ax.set_title("")
                ax.axis("off")
                dims = r["dimensions_mm"].replace(".0", "").replace(" x ", " × ") + " mm, à plat"
                hl = holes(path)
            else:
                dims = draw_step(fig, box, path)
                hl = "voir le STEP"
            info = [("Quantité", r["quantite"]), ("Matière", f"{r['matiere']}, {fr(float(r['epaisseur_mm']))} mm"),
                    ("Type", r["type"]), ("Dimensions", dims), ("Trous ronds", hl),
                    ("Trous plus petits que l'épaisseur", r["trous_plus_petits_que_l_epaisseur"] or "aucun"),
                    ("Reprises", r["reprises"] or "aucune")]
            y = 0.27
            for k, v in info:
                fig.text(0.05, y, k, fontsize=9, weight="bold", va="top")
                tx = fig.text(0.30, y, v, fontsize=9, va="top", wrap=True)
                tx._get_wrap_line_width = lambda: 560
                y -= 0.027 * (1 + len(v) // 118)
            pdf.savefig(fig)
            plt.close(fig)
    print(f"{OUT.relative_to(ROOT)} : {n} pages")


if __name__ == "__main__":
    main()

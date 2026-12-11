"""Plaque de roulette : relie le bas d'un pied 30×60 à une roulette Motedis FM-60.

La roulette FM-60 (roulette à patin de calage, 250 kg) a une platine de 73 × 73 mm
percée de 4 trous Ø6,6 à 58 × 58 mm (plan Motedis LC-FM60). Le pied de la Fab est
un profilé 30×60 taraudé M6 en bout, à ±15 mm de l'axe sur sa grande face : c'est
là que se vissait la plaque de pied d'origine (Foot Plate 3060).

La plaque remplace la plaque de pied : acier de 8 mm, 73 × 73 mm.
- 2 trous Ø6,6 à (0, ±15), fraisés à 90° côté roulette : vis M6 à tête fraisée
  vers le pied ;
- 4 trous Ø5,0 à (±29, ±29), taraudés M6 : vis M6×16 par-dessous, à travers la
  platine de la roulette.

Écrit cad/steel/diy/Plaque_roulette_t8mm_x6.dxf et un aperçu PNG.
Usage : .venv/bin/python scripts/make_caster_plate.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cad" / "steel" / "diy"
NAME = "Plaque_roulette_t8mm_x6"
SIDE = 73.0          # platine de la roulette FM-60
CORNER = 5.0         # rayon des coins
CASTER_HOLES = [(sx * 29.0, sy * 29.0) for sx in (-1, 1) for sy in (-1, 1)]   # 58 × 58
CASTER_DRILL = 5.0   # perçage de taraudage M6
LEG_HOLES = [(0.0, -15.0), (0.0, 15.0)]                                        # bouts taraudés du 30×60
LEG_DRILL = 6.6
LEG = (30.0, 60.0)   # empreinte du pied, pour l'aperçu et le contrôle


def check() -> None:
    h = SIDE / 2
    for x, y in CASTER_HOLES:
        assert h - max(abs(x), abs(y)) - CASTER_DRILL / 2 >= 3.5, "trou de roulette trop près du bord"
        # les vis de roulette dépassent de 8 mm au-dessus de la plaque : hors du pied
        assert abs(x) - CASTER_DRILL / 2 > LEG[0] / 2, "vis de roulette sous le pied"
    for x, y in LEG_HOLES:
        assert abs(y) + LEG_DRILL / 2 < LEG[1] / 2 and abs(x) + LEG_DRILL / 2 < LEG[0] / 2


def write_dxf(path: Path) -> None:
    import ezdxf
    ezdxf.options.write_fixed_meta_data_for_testing = True
    doc = ezdxf.new("R2010", setup=False)
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    h, r = SIDE / 2, CORNER
    msp.add_line((-h + r, -h), (h - r, -h))
    msp.add_line((h, -h + r), (h, h - r))
    msp.add_line((h - r, h), (-h + r, h))
    msp.add_line((-h, h - r), (-h, -h + r))
    for (cx, cy), a0 in (((h - r, -h + r), 270), ((h - r, h - r), 0), ((-h + r, h - r), 90), ((-h + r, -h + r), 180)):
        msp.add_arc((cx, cy), r, a0, a0 + 90)
    for x, y in CASTER_HOLES:
        msp.add_circle((x, y), CASTER_DRILL / 2)
    for x, y in LEG_HOLES:
        msp.add_circle((x, y), LEG_DRILL / 2)
    tmp = path.with_suffix(".tmp")
    doc.saveas(tmp)
    if path.exists() and sorted(path.read_text().splitlines()) == sorted(tmp.read_text().splitlines()):
        tmp.unlink()
    else:
        tmp.replace(path)


def draw(path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

    fig, ax = plt.subplots(figsize=(5.2, 5.2), dpi=130)
    h = SIDE / 2
    ax.add_patch(FancyBboxPatch((-h + CORNER, -h + CORNER), SIDE - 2 * CORNER, SIDE - 2 * CORNER,
                                boxstyle=f"round,pad={CORNER}", fc="#d0d4d8", ec="#333"))
    ax.add_patch(Rectangle((-LEG[0] / 2, -LEG[1] / 2), *LEG, fc="none", ec="#2f5f8f", ls="--", lw=1.2))
    for x, y in CASTER_HOLES:
        ax.add_patch(Circle((x, y), CASTER_DRILL / 2, fc="white", ec="#333"))
    for x, y in LEG_HOLES:
        ax.add_patch(Circle((x, y), LEG_DRILL / 2, fc="white", ec="#333"))
        ax.add_patch(Circle((x, y), 6.5, fc="none", ec="#333", ls=":"))
    ax.text(0, -h - 6, "73 × 73 mm, acier 8 mm, 6 pièces", ha="center", va="top", fontsize=9)
    ax.text(0, h + 4, "4 × Ø5 à tarauder M6 (roulette, entraxe 58 mm)\n2 × Ø6,6 fraisés côté roulette (vis du pied)",
            ha="center", va="bottom", fontsize=8.5)
    ax.text(0, 0, "pied\n30×60", ha="center", va="center", fontsize=8, color="#2f5f8f")
    ax.set_xlim(-48, 48); ax.set_ylim(-52, 56)
    ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")


def main() -> None:
    check()
    OUT.mkdir(parents=True, exist_ok=True)
    write_dxf(OUT / f"{NAME}.dxf")
    try:
        draw(OUT / "plaque-roulette.png")
    except ImportError:
        pass
    print(f"Plaque {SIDE:.0f} × {SIDE:.0f} × 8 mm : 4 trous Ø{CASTER_DRILL:g} (M6), 2 trous Ø{LEG_DRILL:g} -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fichiers STL des pièces à imprimer en 3D, dans cad/impression-3d/.

- Clip porte-câbles pour rainure 6 mm (M01551) : converti depuis le STEP de Mekanika.
  Le STEP est stocké en Git LFS : le télécharger d'abord dans cad/source/ (voir README).
- Gabarit de montage 60 × 60 mm (M00716) : contour du DXF de Mekanika, extrudé sur 3 mm.
  Les lettres « FAB » gravées du DXF sont laissées de côté.

Usage : .venv/bin/python scripts/make_3d_prints.py "cad/source/Cable Clip for I-type Groove 6mm.step"
"""
import math
import sys
from pathlib import Path

import ezdxf
from ezdxf.math import Vec3
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeFace, BRepBuilderAPI_Transform
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Ax1, gp_Dir, gp_Pnt, gp_Trsf, gp_Vec
from OCP.IFSelect import IFSelect_RetDone
from OCP.ShapeAnalysis import ShapeAnalysis_FreeBounds
from OCP.STEPControl import STEPControl_Reader
from OCP.StlAPI import StlAPI_Writer
from OCP.collections import HSequence_TopoDS_Shape
from OCP.TopoDS import TopoDS
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cad" / "impression-3d"
GAUGE_DXF = ROOT / "cad" / "gabarits" / "FAB_Mounting_Gauge.dxf"
GAUGE_THICKNESS = 3.0


def write_stl(shape, path: Path) -> None:
    BRepMesh_IncrementalMesh(shape, 0.01, False, 0.2, True)
    writer = StlAPI_Writer()
    writer.ASCIIMode = False
    if not writer.Write(shape, str(path)):
        sys.exit(f"Écriture impossible : {path}")


def bbox(shape):
    box = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape, box, False, False)  # boîte exacte, sans tolérances
    return box.CornerMin(), box.CornerMax()


def size(shape) -> tuple[float, float, float]:
    lo, hi = bbox(shape)
    return hi.X() - lo.X(), hi.Y() - lo.Y(), hi.Z() - lo.Z()


def clip(step: Path) -> None:
    reader = STEPControl_Reader()
    if reader.ReadFile(str(step)) != IFSelect_RetDone:
        sys.exit(f"STEP illisible : {step} (pointeur Git LFS non téléchargé ?)")
    reader.TransferRoots()
    shape = reader.OneShape()
    # Le clip est un profil extrudé sur 6 mm selon Y : on le couche sur sa face plate
    # (Y vers le haut de l'imprimante), sans support, et on le pose à l'origine.
    turn = gp_Trsf()
    turn.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), math.pi / 2)
    shape = BRepBuilderAPI_Transform(shape, turn, True).Shape()
    lo, _ = bbox(shape)
    move = gp_Trsf()
    move.SetTranslation(gp_Vec(-lo.X(), -lo.Y(), -lo.Z()))
    shape = BRepBuilderAPI_Transform(shape, move, True).Shape()
    path = OUT / "clip-porte-cables-rainure-6_x18.stl"
    write_stl(shape, path)
    print(f"{path.relative_to(ROOT)} : {' × '.join(f'{v:.1f}' for v in size(shape))} mm")


def gauge() -> None:
    doc = ezdxf.readfile(GAUGE_DXF)
    edges = HSequence_TopoDS_Shape()
    for e in doc.modelspace():
        if e.dxftype() == "LINE":
            a, b = e.dxf.start, e.dxf.end
            edges.Append(BRepBuilderAPI_MakeEdge(gp_Pnt(a.x, a.y, 0), gp_Pnt(b.x, b.y, 0)).Edge())
        elif e.dxftype() == "ARC":
            a, b = e.start_point, e.end_point
            arc = e.construction_tool()
            span = (arc.end_angle - arc.start_angle) % 360
            mid = arc.center + Vec3.from_deg_angle(arc.start_angle + span / 2, arc.radius)
            curve = GC_MakeArcOfCircle(gp_Pnt(a.x, a.y, 0), gp_Pnt(mid.x, mid.y, 0), gp_Pnt(b.x, b.y, 0)).Value()
            edges.Append(BRepBuilderAPI_MakeEdge(curve).Edge())
    wires = ShapeAnalysis_FreeBounds.ConnectEdgesToWires_s(edges, 1e-3, False)
    # Le DXF contient le contour extérieur et les lettres « FAB » gravées (lignes et splines).
    # On garde le plus grand contour : la pièce elle-même.
    def area(w):
        lo, hi = bbox(w)
        return (hi.X() - lo.X()) * (hi.Y() - lo.Y())
    outline = max((wires.Value(i) for i in range(1, wires.Length() + 1)), key=area)
    face = BRepBuilderAPI_MakeFace(TopoDS.Wire(outline)).Face()
    solid = BRepPrimAPI_MakePrism(face, gp_Vec(0, 0, GAUGE_THICKNESS)).Shape()
    lo, _ = bbox(solid)
    move = gp_Trsf()
    move.SetTranslation(gp_Vec(-lo.X(), -lo.Y(), 0))
    solid = BRepBuilderAPI_Transform(solid, move, True).Shape()
    path = OUT / "gabarit-de-montage-3mm_x1.stl"
    write_stl(solid, path)
    print(f"{path.relative_to(ROOT)} : {' × '.join(f'{v:.1f}' for v in size(solid))} mm")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    OUT.mkdir(parents=True, exist_ok=True)
    clip(Path(sys.argv[1]))
    gauge()


if __name__ == "__main__":
    main()

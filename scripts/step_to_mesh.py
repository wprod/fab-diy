"""Étape 1 du modèle 3D : lit un STEP Mekanika et le découpe en maillages.

Chaque pièce distincte du STEP n'est maillée qu'une fois ; chaque exemplaire
garde son nom, sa place dans l'assemblage, sa position et sa couleur. Le
résultat (un pickle) sert de cache à scripts/make_3d_model.py, qui fait le
reste en quelques secondes. La lecture du STEP complet prend environ 3 minutes.

Usage :
    python3 scripts/step_to_mesh.py "cad/source/FAB V1.0.stp" /tmp/fab-mesh.pkl
"""

from __future__ import annotations

import pickle
import sys
import time

import numpy as np
from OCP.BRep import BRep_Tool
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.collections import Sequence_TDF_Label as LabelSeq
from OCP.Quantity import Quantity_Color
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_AsciiString, TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_Tool
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS
from OCP.XCAFDoc import XCAFDoc_ColorType, XCAFDoc_DocumentTool

ANGULAR = 0.35   # rad : environ 18 facettes sur un cercle


def name(label) -> str:
    a = TDataStd_Name()
    return a.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), a) else ""


def mesh_shape(shape) -> dict | None:
    """Triangles d'une forme, dans son repère propre : positions, normales, indices."""
    box = Bnd_Box()
    BRepBndLib.Add_s(shape, box, False)
    if box.IsVoid():
        return None
    p, q = box.CornerMin(), box.CornerMax()
    diag = ((q.X() - p.X()) ** 2 + (q.Y() - p.Y()) ** 2 + (q.Z() - p.Z()) ** 2) ** 0.5
    BRepMesh_IncrementalMesh(shape, min(0.6, max(0.05, diag * 0.002)), False, ANGULAR, True)
    pos, nor, idx, base = [], [], [], 0
    exp = TopExp_Explorer(shape, TopAbs_FACE)
    while exp.More():
        face = TopoDS.Face(exp.Current())
        exp.Next()
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(face, loc)
        if tri is None or tri.NbTriangles() == 0:
            continue
        trsf = loc.Transformation()
        v = np.empty((tri.NbNodes(), 3))
        for i in range(1, tri.NbNodes() + 1):
            pt = tri.Node(i).Transformed(trsf)
            v[i - 1] = (pt.X(), pt.Y(), pt.Z())
        t = np.empty((tri.NbTriangles(), 3), dtype=np.int64)
        for i in range(1, tri.NbTriangles() + 1):
            t[i - 1] = tri.Triangle(i).Get()
        t -= 1
        if face.Orientation() == TopAbs_REVERSED:
            t = t[:, ::-1]
        # Normales lissées à l'intérieur de la face, arêtes vives entre les faces.
        fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
        n = np.zeros_like(v)
        for k in range(3):
            np.add.at(n, t[:, k], fn)
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
        pos.append(v); nor.append(n); idx.append(t + base)
        base += len(v)
    if not pos:
        return None
    return {"pos": np.vstack(pos).astype(np.float32), "nor": np.vstack(nor).astype(np.float32),
            "idx": np.vstack(idx).astype(np.uint32)}


def main(step: str, out: str) -> None:
    t0 = time.time()
    doc = TDocStd_Document(TCollection_ExtendedString("doc"))
    reader = STEPCAFControl_Reader()
    reader.SetNameMode(True)
    reader.SetColorMode(True)
    reader.ReadFile(step)
    reader.Transfer(doc)
    print(f"STEP lu en {time.time() - t0:.0f} s", flush=True)
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colors = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())

    def color_of(label_or_shape):
        c = Quantity_Color()
        for kind in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
            found = (colors.GetColor_s(label_or_shape, kind, c) if isinstance(label_or_shape, TDF_Label)
                     else colors.GetColor(label_or_shape, kind, c))
            if found:
                return (c.Red(), c.Green(), c.Blue())
        return None

    protos: dict[str, dict] = {}     # entrée du label -> maillage
    proto_names: dict[str, str] = {}
    leaves = []

    def walk(label, loc, path, inherited):
        own = name(label)
        col = color_of(label) or inherited
        if shapes.IsReference_s(label):
            ref = TDF_Label()
            shapes.GetReferredShape_s(label, ref)
            loc = loc.Multiplied(shapes.GetLocation_s(label))
            label = ref
            col = col or color_of(label)
        if shapes.IsAssembly_s(label):
            seq = LabelSeq()
            shapes.GetComponents_s(label, seq)
            for i in range(1, seq.Length() + 1):
                walk(seq.Value(i), loc, path + [own or name(label)], col)
            return
        entry = TCollection_AsciiString()
        TDF_Tool.Entry_s(label, entry)
        tag = entry.ToCString()
        shape = shapes.GetShape_s(label)
        if tag not in protos:
            protos[tag] = mesh_shape(shape)
            proto_names[tag] = name(label)
        if protos[tag] is None:
            return
        if col is None:   # couleur portée par les faces
            exp = TopExp_Explorer(shape, TopAbs_FACE)
            if exp.More():
                col = color_of(exp.Current())
        m = loc.Transformation()
        mat = np.array([[m.Value(r, c) for c in range(1, 5)] for r in range(1, 4)] + [[0, 0, 0, 1]])
        leaves.append({"path": path, "name": own, "ref": proto_names[tag], "proto": tag,
                       "matrix": mat, "color": col})

    roots = LabelSeq()
    shapes.GetFreeShapes(roots)
    for i in range(1, roots.Length() + 1):
        walk(roots.Value(i), TopLoc_Location(), [], None)
    tris = sum(len(p["idx"]) for p in protos.values() if p)
    print(f"{len(leaves)} pièces, {len(protos)} formes distinctes, {tris} triangles, {time.time() - t0:.0f} s")
    with open(out, "wb") as fh:
        pickle.dump({"protos": {k: v for k, v in protos.items() if v}, "leaves": leaves}, fh)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

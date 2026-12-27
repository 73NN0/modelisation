"""Reprendre l’import Tripo de C et relever la coupe au sommet, à l'aplomb du crâne."""

from pathlib import Path
import sys
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector

tripo, d, e, out = [Path(p).resolve() for p in sys.argv[sys.argv.index("--") + 1 :]]


# Même convention de taille et de sélection que coupes_c.py.
def mesh(o):
    obj = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = obj.data
    m.calc_loop_triangles()
    return np.array(
        [(obj.matrix_world @ q.co)[:] for q in m.vertices]
    ) * 1000, np.array([t.vertices[:] for t in m.loop_triangles])


def scene(path):
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    sc = bpy.context.scene
    sc.frame_set(3)
    return {
        o.name: mesh(o)
        for o in sc.objects
        if o.type == "MESH"
        and not o.hide_render
        and not o.name.startswith(("Aile_", "Sourcil_"))
    }


def tripo25(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bpy.ops.object.select_all(action="SELECT")
    bpy.context.view_layer.objects.active = next(
        o for o in bpy.context.scene.objects if o.type == "MESH"
    )
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.separate(type="LOOSE")
    bpy.ops.object.mode_set(mode="OBJECT")
    pieces = [mesh(o) for o in bpy.context.scene.objects if o.type == "MESH"]
    lo = min(v[:, 2].min() for v, f in pieces)
    hi = max(v[:, 2].max() for v, f in pieces)
    res = {}
    for v, f in pieces:
        v[:, 2] -= lo
        v *= 1770 / (hi - lo)
        if v[:, 0].min() < -50 and v[:, 0].max() > 50 and v[:, 2].max() > 1600:
            nom = "Carré" if v[:, 2].min() > 1400 else "Tete"
            assert nom not in res
            res[nom] = (v, f)
    assert len(res["Carré"][1]) == 6775
    return res


rows = ["scene\tx_mm\ty_mm\tecart_vertical_mm"]
for label, data in [("Tripo", tripo25(tripo)), ("D", scene(d)), ("E", scene(e))]:
    skull = data.pop("Tete")[0]
    x, y, z = skull[skull[:, 2].argmax()]
    trees = [
        BVHTree.FromPolygons(v.tolist(), f.tolist(), all_triangles=True)
        for n, (v, f) in data.items()
        if not n.startswith(("Queue", "Sillage", "Liseré", "Lien"))
    ]
    values = []
    for dx in range(-65, 66):
        h = max(
            p.z
            for tree in trees
            if (p := tree.ray_cast(Vector((dx, y, 2000)), Vector((0, 0, -1)))[0])
        )
        rows.append(f"{label}\t{dx}\t{y:.3f}\t{h-z:.3f}")
        values.append(h - z)
    print(
        "COUPE",
        label,
        "y",
        round(y, 1),
        "amplitude au-dessus du crâne",
        round(max(values), 1),
        "abscisse",
        np.argmax(values) - 65,
        "centre",
        round(values[65], 1),
    )
(out / "relief.tsv").write_text("\n".join(rows) + "\n", encoding="utf8")

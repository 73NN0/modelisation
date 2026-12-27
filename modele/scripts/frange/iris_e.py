"""Diagnostic indépendant de la géométrie. Exécuter sur Mira-Coiffure-E.blend.
Mesure la zone jaune de chaque iris visible sans cheveux et la première
mèche devant chaque point de cette zone. Ni pupille ni blanc de l'œil.
"""

from collections import Counter
import json

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def observer(frame):
    sc = bpy.context.scene
    sc.frame_set(frame)
    dg = bpy.context.evaluated_depsgraph_get()
    cam = sc.camera
    mat = cam.matrix_world
    pas = cam.data.ortho_scale / 600
    direction = mat.to_quaternion() @ Vector((0, 0, -1))
    # Les cinq pièces du visage sont évaluées avec les clés de cette vue.
    verts, faces, labels = [], [], []
    for o in sc.objects:
        if o.type != "MESH" or not o.name.startswith(("Tete", "Aile_", "Sourcil_")):
            continue
        ev = o.evaluated_get(dg)
        me = ev.data
        cols = me.color_attributes[0]
        assert cols.domain == "CORNER"
        start = len(verts)
        verts.extend(ev.matrix_world @ v.co for v in me.vertices)
        for f in me.polygons:
            faces.append(tuple(start + i for i in f.vertices))
            r, g, b = cols.data[f.loop_start].color[:3]
            labels.append(o.name == "Tete" and r > 0.85 and 0.55 < g < 0.8 and b < 0.15)
    nu = BVHTree.FromPolygons(verts, faces)
    comptes = {"D": Counter(), "G": Counter()}
    for y in range(220, 420):
        for x in range(600):
            origine = mat @ Vector(((x + 0.5 - 300) * pas, (300 - y - 0.5) * pas, 0))
            p, _, index, _ = nu.ray_cast(origine, direction)
            if index is None or not labels[index]:
                continue
            assert 220 < y < 419
            touche, _, _, _, o, _ = sc.ray_cast(dg, origine, direction)
            assert touche
            comptes["G" if p.x > 0 else "D"][o.name] += 1
    assert all(comptes.values())
    return comptes


from math import *

sc = bpy.context.scene
cam = sc.camera
new = "A3" in sc.objects
cam.animation_data_clear()
cam.data.animation_data_clear()
for i, angle in zip(([1, 2, 4] if new else [2, 1, 4]), [0, 38, -38]):
    a = radians(angle)
    cam.location = (2 * sin(a), -0.015 - 2 * cos(a), 1.615)
    cam.rotation_euler = (pi / 2, 0, a)
    cam.data.ortho_scale = 0.364
    print("IRIS", angle, observer(i))

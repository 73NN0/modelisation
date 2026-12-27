"""Contrôles reproductibles des scènes complètes A et B. Aucune sauvegarde."""

import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from itertools import combinations

sc = bpy.context.scene
sc.frame_set(3)
dg = bpy.context.evaluated_depsgraph_get()
names = ["A2", "A3", "A4"]
if "Voile" in sc.objects:
    names += ["Voile", "Rappel"]


def arbre(n):
    o = sc.objects[n].evaluated_get(dg)
    return BVHTree.FromPolygons(
        [o.matrix_world @ v.co for v in o.data.vertices],
        [tuple(f.vertices) for f in o.data.polygons],
    )


arbres = {n: arbre(n) for n in names + ["Tete", "Couche", "C", "D"]}
for n in names:
    ob = sc.objects[n]
    m = ob.data
    v = [ob.matrix_world @ p.co for p in m.vertices]
    f = [set(p.vertices) for p in m.polygons]
    b = bmesh.new()
    b.from_mesh(m)
    assert all(e.is_manifold for e in b.edges), n
    assert (
        len(v) % 16 == 1
        and sum(len(face) == 3 and len(v) - 1 in face for face in f) == 16
    ), n
    assert not any(f[i].isdisjoint(f[j]) for i, j in arbres[n].overlap(arbres[n])), n
    print(n, "largeur initiale (mm)", round((v[0] - v[8]).length * 1000, 3))
    b.free()
for n, o in combinations(arbres, 2):
    if n not in names:
        continue
    contacts = arbres[n].overlap(arbres[o])
    if contacts:
        print(n, o, len(contacts), "paires de faces en intersection")
        assert o != "Tete" and o not in names
# Fenêtre de profil, au pas de 1 mm sur Y et 5 mm sur Z. Cette mesure
# porte sur toutes les surfaces, pas sur la distance peau-cheveux.
vides = 0
for h in range(1705, 1660, -5):
    vides += sum(
        not sc.ray_cast(dg, Vector((0.35, y * 0.001, h * 0.001)), Vector((-1, 0, 0)))[0]
        for y in range(-113, -88)
    )
print("Rayons sans surface", vides, "sur 225")
for val in (0, 0.25, 0.5, 0.75, 1.0):
    sc.objects["D"].data.shape_keys.key_blocks["Soulever"].value = val
    bpy.context.view_layer.update()
    assert not arbre("D").overlap(arbre("C")), val
print("Pan D et boucle C séparés sur cinq poses")

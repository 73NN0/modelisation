"""Lecture seule sur disque. Comparer les premiers objets rencontrés en profil."""

from collections import Counter
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def profil(scene):
    dg = bpy.context.evaluated_depsgraph_get()
    grille = []
    for z in range(1705, 1660, -5):
        ligne = []
        for y in range(-113, -88):
            origine = Vector((0.35, y * 0.001, z * 0.001))
            hit, _, _, _, obj, _ = scene.ray_cast(dg, origine, Vector((-1, 0, 0)))
            ligne.append(obj.name if hit else "-")
        grille.append(ligne)
    return grille


scene = bpy.context.scene
scene.frame_set(3)
sortie = Path(sys.argv[sys.argv.index("--") + 1])
releves = {"complet": profil(scene)}
secondaires = [scene.objects[n] for n in ("Voile", "Rappel") if n in scene.objects]
if secondaires:
    etats = [(obj, obj.hide_viewport) for obj in secondaires]
    try:
        for obj, _ in etats:
            obj.hide_viewport = True
        bpy.context.view_layer.update()
        releves["sans_secondaires"] = profil(scene)
    finally:
        for obj, etat in etats:
            obj.hide_viewport = etat
        bpy.context.view_layer.update()
    assert profil(scene) == releves["complet"]
for cle, grille in releves.items():
    print(cle, Counter(obj for ligne in grille for obj in ligne))
sortie.write_text(json.dumps(releves, indent=2) + "\n", encoding="utf-8")

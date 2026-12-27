#!/usr/bin/env python3
"""Les mèches construites PAR BLENDER, à partir des guides relevés.

    blender --background --python cheveux_blender.py -- guides.json sortie.obj [nom…]

POURQUOI CE SCRIPT EXISTE. Le 28 décembre, Louis a posé la question qui
tranche : pourquoi les fils japonais réussissent une coiffure en 78 minutes
quand nous échouons depuis seize essais ?

La première raison est là. **Eux modèlent dans Blender ; nous calculions des
sommets en numpy.** Dans le fil `bezier-meches`, l'auteur pose des courbes de
Bézier, leur applique un profil, et les REGARDE. Les outils existent déjà :
courbe, profil de chanfrein, profil d'effilement, placage.

Nos essais 14 à 16 réimplémentaient tout cela à la main, et chaque
réimplémentation a eu son défaut : un cylindre au sommet (rayon de secours au
dessus du crâne), des mèches en antennes (enveloppe suivie telle quelle), des
mèches en amande qui laissaient voir la peau entre elles (section étroite à la
racine). Aucun de ces trois défauts n'existe quand Blender pose la géométrie.

CE QUE FAIT BLENDER ET QUE NOUS FAISIONS MAL

- **la courbe** : une Bézier qui passe par les stations relevées, lissée sans
  que nous ayons à écrire l'interpolation ;
- **le profil de chanfrein** (`bevel_object`) : la section en croissant du fil
  Bézier — bombée devant, plate derrière — dessinée une fois, suivie le long de
  la courbe sans torsion parasite (`use_fill_caps`, `twist_mode`) ;
- **le profil d'effilement** (`taper_object`) : la largeur le long de la mèche.
  C'est là que se joue tout le reste. Sorin l'écrit à l'écran : *« large
  crescents that start at the parting »* — un croissant est LARGE À LA RACINE et
  s'effile vers la pointe. Nos mèches étaient étroites aux deux bouts : d'où les
  trous, et le « cancer » que Louis a vu tout de suite.

CE QUI RESTE DE NOTRE CÔTÉ, ET QUI EST NOTRE AVANCE

Les guides. Ils viennent des relevés corrigés six fois par Louis, des largeurs
mesurées sur le dessin et du crâne V21 — rien de tout cela n'est devinable dans
Blender. Ils arrivent ici en JSON, en mètres (`cheveux_coiffure.py --guides`),
parce que le Python de Blender n'a pas OpenCV et que nos scripts n'ont pas
besoin de Blender. On passe des données, pas des appels.
"""
import json
import math
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
# --profil-partage rejoue le bug trouvé par Astra le 27 décembre : un seul
# objet de profil pour toutes les courbes, dont chaque mèche réécrit l'échelle.
# Il n'est là QUE pour la recette du garde (atelier/garde/RECETTE.md) : un
# contrôle doit prouver qu'il reconnaît le défaut qu'il est censé attraper.
PARTAGE = "--profil-partage" in args
args = [a for a in args if a != "--profil-partage"]
GUIDES, SORTIE = args[0], args[1]
CHOIX = args[2:]

# Le croissant, en coordonnées locales de la section : x = largeur, y = épaisseur.
# Dessus bombé en 1 - u², dessous presque plat. C'est le « 薄い三日月形の断面 »
# du fil Bézier : « face avant une colline douce, face arrière plate ».
DOS = .35
N_TRAVERS = 9


def croissant():
    c = bpy.data.curves.new("section", "CURVE")
    c.dimensions = "2D"
    pts = []
    for i in range(N_TRAVERS):
        u = math.cos(math.pi * i / (N_TRAVERS - 1))
        pts.append((u, 1 - u * u))
    for i in range(N_TRAVERS - 2, 0, -1):
        u = math.cos(math.pi * i / (N_TRAVERS - 1))
        pts.append((u, -DOS * (1 - u * u)))
    s = c.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts):
        p.co = (x, y, 0, 1)
    s.use_cyclic_u = True
    o = bpy.data.objects.new("section", c)
    bpy.context.scene.collection.objects.link(o)
    return o


def effilement(hw, nom):
    """La largeur le long de la mèche, en courbe d'effilement.

    Blender lit l'ordonnée de cette courbe comme un facteur d'échelle. On lui
    donne donc les demi-largeurs relevées, normalisées : la forme du croissant
    vient des mesures, pas d'un réglage."""
    c = bpy.data.curves.new("taper_" + nom, "CURVE")
    c.dimensions = "2D"
    s = c.splines.new("POLY")
    s.points.add(len(hw) - 1)
    m = max(hw) or 1.0
    for i, (p, w) in enumerate(zip(s.points, hw)):
        p.co = (i / (len(hw) - 1) * 2 - 1, w / m, 0, 1)
    o = bpy.data.objects.new("taper_" + nom, c)
    bpy.context.scene.collection.objects.link(o)
    return o, m


def rond():
    """Section ronde, pour la queue de cheval : c'est un volume, pas un ruban."""
    c = bpy.data.curves.new("rond", "CURVE")
    c.dimensions = "2D"
    s = c.splines.new("POLY")
    n = 14
    s.points.add(n - 1)
    for i, p in enumerate(s.points):
        a = 2 * math.pi * i / n
        p.co = (math.cos(a), math.sin(a), 0, 1)
    s.use_cyclic_u = True
    o = bpy.data.objects.new("rond", c)
    bpy.context.scene.collection.objects.link(o)
    return o


def meche(nom, d, section):
    c = bpy.data.curves.new(nom, "CURVE")
    c.dimensions = "3D"
    s = c.splines.new("BEZIER")
    pts = d["centres"]
    s.bezier_points.add(len(pts) - 1)
    for bp, p in zip(s.bezier_points, pts):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    # L'orientation de la section, calculée côté Python et transmise par station.
    # Le champ existait dans le JSON et n'était pas lu : une mèche de frange
    # présentait sa tranche à la caméra au lieu de sa largeur.
    for bp, a in zip(s.bezier_points, d.get("tilt") or [0.0] * len(pts)):
        bp.tilt = a
    tap, m = effilement(d["demi_largeurs"], nom)
    # bevel_mode doit passer à OBJECT, sinon Blender garde le chanfrein rond de
    # rayon 0 et la conversion rend une simple ligne : 77 sommets, aucune face.
    c.bevel_mode = "OBJECT"
    # UN PROFIL PAR MÈCHE. Diagnostic d'Astra du 27 décembre : toutes les
    # courbes recevaient le MÊME objet de profil, et chaque mèche en réécrivait
    # l'échelle. La conversion en maillage ayant lieu après la boucle, c'est la
    # dernière échelle qui s'appliquait à tout le groupe : les 43 mèches
    # sortaient à 39,27 mm de large alors que les guides en demandaient de 8,8
    # à 74. Tous les réglages de largeur de l'essai 17 étaient donc sans effet.
    if not PARTAGE:
        section = section.copy()
        bpy.context.scene.collection.objects.link(section)
    c.bevel_object = section
    c.taper_object = tap
    c.bevel_factor_mapping_start = c.bevel_factor_mapping_end = "SPLINE"
    c.use_fill_caps = False          # la racine reste ouverte : elle entre dans la couche
    c.twist_mode = "Z_UP"            # pas de vrille parasite d'une station à l'autre
    c.resolution_u = 4
    # l'échelle du profil : le croissant fait 1 de demi-largeur, on le met à l'échelle
    o = bpy.data.objects.new(nom, c)
    o.scale = (1, 1, 1)
    bpy.context.scene.collection.objects.link(o)
    section.scale = (m, m * (d["demi_epaisseurs"][0] / max(d["demi_largeurs"][0], 1e-9)), 1)
    return o


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    g = json.load(open(GUIDES))
    noms = CHOIX or list(g["meches"])
    sec, cyl = croissant(), rond()
    faits = []
    for n in noms:
        if n in g["meches"]:
            faits.append(meche(n, g["meches"][n], cyl if n == "Queue" else sec))
    for o in faits:
        o.select_set(True)
    bpy.context.view_layer.objects.active = faits[0]
    bpy.ops.object.convert(target="MESH")
    for x in (sec, cyl):
        x.select_set(False)
    for o in bpy.data.objects:
        if o.type == "CURVE":
            bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.wm.obj_export(filepath=SORTIE, export_selected_objects=True,
                          forward_axis="Y", up_axis="Z", export_materials=False)
    n = sum(len(o.data.vertices) for o in bpy.data.objects if o.type == "MESH")
    print(f"BLENDER: {len(faits)} mèches, {n} sommets -> {SORTIE}")


main()

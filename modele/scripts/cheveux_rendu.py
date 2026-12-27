"""Rendu en gris de la tête V21 et de la coque, en caméra orthographique, pour la planche de contrôle.

    python3 cheveux_rendu.py ../mira.glb cheveux_coque.obj /tmp/rendu   (Blender en module bpy)
"""
import math
import sys

import bpy

glb, obj, out = sys.argv[-3:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
for o in list(bpy.data.objects):
    if o.name not in ('Tete', 'Sourcil_D', 'Sourcil_G', 'Aile_D', 'Aile_G'):
        bpy.data.objects.remove(o)
bpy.ops.wm.obj_import(filepath=obj, forward_axis='Y', up_axis='Z')
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'
sc.display.shading.light = 'STUDIO'
sc.display.shading.color_type = 'OBJECT'
sc.display.shading.show_cavity = False
sc.render.resolution_x, sc.render.resolution_y = 600, 600
sc.render.film_transparent = True
for o in bpy.data.objects:
    if o.type == 'MESH':
        # couleurs de Mira plutôt qu'un gris de plâtre : Louis juge mieux ce qui
        # lui ressemble (demande du 27 décembre). La peau est le vert menthe clair
        # du dessin, les cheveux le vert très sombre des racines.
        o.color = (.62, .85, .72, 1) if o.name.startswith(('Tete', 'Sour', 'Aile')) else (.09, .20, .18, 1)
        # essai de mèches (cheveux_meches.py) : la mèche B en rose, comme sur la planche d'Astra, les autres en vert clair
        if o.name.startswith('Meche_B'):
            o.color = (.85, .45, .55, 1)
        elif o.name.startswith('Meche_int'):
            o.color = (.26, .48, .44, 1)
        elif o.name.startswith('Meche'):
            o.color = (.40, .70, .62, 1)
        elif o.name.startswith('Couche'):
            o.color = (.16, .24, .23, 1)
        for p in o.data.polygons:
            p.use_smooth = True
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.type = 'ORTHO'
cam.data.ortho_scale = .36
C = (0, -.0156, 1.60)
# angle : 0 = de face ; 38 = trois quarts côté gauche de Mira ; 90 = profil gauche ; 180 = dos.
# Les deux dernières vues n'ont PAS de dessin : profil droit et trois quarts arrière droit, du côté sans
# queue de cheval. Elles montrent ce qu'aucun contrôle ne mesure ; on les juge à l'œil, et contre Tripo.
# La dernière, 'dessus', est à 88 degrés d'élévation : le dépôt contient un
# dessin de la coiffure vue de dessus (sources/astra/8-raie-dessus/) et aucun
# contrôle ne la regardait. C'est pourtant l'angle où les sillons se jugent.
for nom, a, e in (('face', 0, 0), ('q', 38, 0), ('profil', 90, 0), ('dos', 180, 0),
                  ('profil_d', -90, 0), ('arriere_d', -142, 0), ('dessus', 180, 88)):
    r, el = math.radians(a), math.radians(e)
    cam.location = (C[0] + 2 * math.sin(r) * math.cos(el),
                    C[1] - 2 * math.cos(r) * math.cos(el),
                    C[2] + 2 * math.sin(el))
    cam.rotation_euler = (math.pi / 2 - el, 0, r)
    sc.render.filepath = f'{out}_{nom}.png'
    bpy.ops.render.render(write_still=True)

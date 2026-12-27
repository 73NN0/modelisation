"""Vues de la scène E et rotation à hauteur des yeux. Lancer sur une copie en mémoire."""

import bpy, sys, math, pathlib
from math import sin, cos, pi
from mathutils import Vector

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from poids import poids

sc = bpy.context.scene
d = pathlib.Path(sys.argv[sys.argv.index("--") + 1]).resolve()
d.mkdir(parents=True, exist_ok=True)


def render(name):
    sc.render.filepath = str(d / f"{name}.png")
    bpy.ops.render.render(write_still=True)


if "--tour" not in sys.argv:
    for i in [2, 1, 3, 4, 5, 6, 7, 8, 9]:
        sc.frame_set(i)
        render("vue" + str(i))
else:
    cam = sc.camera
    cam.animation_data_clear()
    cam.data.animation_data_clear()
    sc.cycles.samples = 4
    sc.render.resolution_x = sc.render.resolution_y = 800 if "--g" in sys.argv else 864
    cam.data.ortho_scale = 0.466
    skin = [
        sc.objects[n].data.shape_keys
        for n in ("Tete", "Aile_G", "Aile_D", "Sourcil_G", "Sourcil_D")
    ]
    for sk in skin:
        sk.animation_data_clear()
    count = 120 if "--g" in sys.argv else 168
    for i in range(count):
        # Ralentir de part et d'autre du portrait.
        p = 2 * pi * i / count
        a = math.radians(33) + p - 0.44 * sin(p)
        angle = (math.degrees(a) + 180) % 360 - 180
        weights = poids(angle)
        h = min(1.0, max(0.0, (140 - abs(angle)) / 50))
        cam.location = (0.036 + 2 * sin(a), 0.040 - 2 * cos(a), 1.632)
        cam.rotation_euler = (pi / 2, 0, a)
        if "--plongee" in sys.argv:
            # Monter en passant derrière la queue, redescendre pour le portrait.
            tilt = math.radians(47) * sin(p/2)**2
            cam.location = (0.036 + 2*sin(a)*cos(tilt),
                            0.040 - 2*cos(a)*cos(tilt), 1.632 + 2*sin(tilt))
            cam.rotation_euler = (pi/2-tilt,0,a)
            cam.data.ortho_scale = .466+.036*sin(tilt)
        for n, sk in zip(("Tete", "Aile_G", "Aile_D", "Sourcil_G", "Sourcil_D"), skin):
            for k in sk.key_blocks[1:]:
                k.value = weights.get((n, k.name), 0) * h * h * (3 - 2 * h)
        render("%03d" % i)

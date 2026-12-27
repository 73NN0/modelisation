"""Recadrer une copie temporaire de E pour le test de profil de D."""

import bpy, sys, math, pathlib

sc = bpy.context.scene
out = pathlib.Path(sys.argv[sys.argv.index("--") + 1]).resolve()
if out.exists():
    raise FileExistsError(out)
sc.camera.animation_data_clear()
sc.camera.data.animation_data_clear()
sc.frame_set(3)
sc.camera.location = (2, -0.015, 1.615)
sc.camera.rotation_euler = (math.pi / 2, 0, math.pi / 2)
sc.camera.data.ortho_scale = 0.364
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)

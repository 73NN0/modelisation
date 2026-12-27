"""Depuis B, relever le seul dos du pan A2. Produit une copie autonome."""

import sys
from pathlib import Path
import bpy
import numpy as np

args = sys.argv[sys.argv.index("--") + 1 :]
d = Path(args[0]).resolve()
d.mkdir(parents=True, exist_ok=True)
sc = bpy.context.scene
sc.frame_set(2)
coll = bpy.data.collections["02    Frange • étude B"]
src = (Path(__file__).parent / "rubans_b.py").read_text(encoding="utf-8")
s = bpy.data.texts["Rubans.py"]
assert src.strip() == s.as_string().strip(), "Attendu Mira-Frange-B.blend"
# Embarquer une variante complète pour conserver Alt-P et l'édition dans Blender.
offset = """                if nom == "A2":
                    # La crête reste dans la largeur du ruban. Ses lèvres passent sous les voisines.
                    def fondu(q):
                        q = min(1.0, max(0.0, q))
                        return q * q * (3 - 2 * q)
                    station = i + j / N
                    poids = fondu((station - 0.60) / 0.94) * fondu((2.90 - station) / 1.08)
                    poids *= fondu((0.93 - x) / 0.9) * fondu((x + 1.0) / 0.76)
                    direction = Vector((0, c.y + 0.020, c.z - 1.625)).normalized()
                    pt += 0.013 * poids * direction
"""


def relever():
    return {
        obj.name: np.array([v.co[:] for v in obj.data.vertices]) for obj in coll.objects
    }


point = "                v.append(pt)"
assert src.count(point) == 1
s.clear()
s.write(src.replace(point, offset + point))
avant = relever()
exec(s.as_string(), {})
apres = relever()
for nom, v in avant.items():
    delta = np.linalg.norm(apres[nom] - v, axis=1) * 1000
    print(nom, "déplacement maximal (mm)", delta.max())
    assert delta[:16].max() < 0.0001 and delta[-1] < 0.0001
    if nom != "A2":
        assert delta.max() < 0.0001
coll.name = "02    Frange • étude C"
notice = bpy.data.texts["00 • Lire avant édition"]
texte = notice.as_string().replace("ÉTUDE B", "ÉTUDE C")
notice.clear()
notice.write(
    texte
    + "\nC relève le dos du pan A2. La racine, la pointe et les autres guides restent ceux de B.\n"
)
dest = d / "Mira-Frange-C.blend"
if dest == Path(bpy.data.filepath).resolve():
    raise ValueError("Préserver la scène de départ")
bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True)
if "--vues" in args:
    for i in range(1, 6):
        sc.frame_set(i)
        sc.render.filepath = str(d / f"vue{i}.png")
        bpy.ops.render.render(write_still=True)

"""Étude D. Ouvrir la scène C en arrière-plan, écrire une copie éditable."""

import bpy
import hashlib
import numpy as np
from pathlib import Path
import sys
import textwrap

assert bpy.app.background
args = sys.argv[sys.argv.index("--") + 1 :]
out = Path(args[0]).resolve()
out.mkdir(parents=True, exist_ok=True)
dest = out / "Mira-Frange-D.blend"
assert dest != Path(bpy.data.filepath).resolve()
sc = bpy.context.scene
coll = bpy.data.collections["02    Frange • étude C"]
s = bpy.data.texts["Rubans.py"]
src = s.as_string()
assert (
    hashlib.sha256(src.encode()).hexdigest()
    == "90a912cca770844f4d0dee58174ed6ddfd6653f4cbf37be9a2b3350392eae69d"
), "Script de la scène C d’origine attendu"
# Intégrer le calcul au script de la scène pour conserver les guides modifiables.
code = """\
if nom in ("A3", "Voile"):
    force=bpy.context.scene.get("Raccord", 1.0)
    def rampe(u):
        u=max(0.,min(1.,u))
        return u*u*(3-2*u)
    k=i+j/N
    if nom=="A3":
        # Relever le bord supérieur et arrondir la face inférieure.
        sommet=rampe((k-0.60)/0.67)*rampe((2.12-k)/0.84)
        bord=rampe((0.66-x)/1.39)
        dessus=sommet*bord
        pt.z+=force*.0098*dessus
        # Raccorder le dessus au profil mesuré entre la raie et la frange.
        arc=rampe((k-.94)/.18)*rampe((1.76-k)/.61)
        arc*=rampe((.42-x)/1.07)
        pt.y-=force*.00135*arc
        # Le haut du front décrit une courbe, avec une tangente plus raide en bas.
        profondeur=-1000*pt.y-97.0
        plafond=1.730-(.84*profondeur+.016*profondeur**2)*.001
        pt.z+=force*arc*min(.0058,max(0.,plafond-pt.z))
        if h>M//2:
            creux=rampe((k-0.72)/0.63)*rampe((2.14-k)/0.55)
            courbe=(1-x*x)*creux
            pt.y+=force*.011*courbe
            pt.z-=force*.007*courbe
    if nom=="Voile":
        # Replier la lèvre cachée vers le crâne.
        pli=rampe((k-1.11)/0.61)*rampe((2.95-k)/0.89)
        pt.y+=force*.0054*pli*rampe((0.08-x)/0.99)
        if h>M//2:
            retour=rampe((k-1.65)/.88)*rampe((3.91-k)/.89)
            pt.y+=force*.0052*retour*(1-x*x)
"""
point = "                v.append(pt)"
assert src.count(point) == 1
s.clear()
s.write(src.replace(point, textwrap.indent(code, " " * 16) + point))


def meshes():
    return {o.name: np.array([v.co[:] for v in o.data.vertices]) for o in coll.objects}


def rebuild(val):
    sc["Raccord"] = val
    exec(s.as_string(), {})
    return meshes()


def ecart(a, b):
    return np.linalg.norm(a - b, axis=1).max() * 1000


sc.frame_set(2)
origine = meshes()
retour = rebuild(0.0)
for n in origine:
    assert ecart(origine[n], retour[n]) < 0.0001, n
apres = rebuild(1.0)
bis = rebuild(1.0)
for n, v in apres.items():
    lim = ecart(v, origine[n])
    assert ecart(v, bis[n]) < 0.0001
    assert (
        ecart(v[:16], origine[n][:16]) < 0.0001
        and ecart(v[-1:], origine[n][-1:]) < 0.0001
    )
    if n not in ("A3", "Voile"):
        assert lim < 0.0001, n
    print(n, "déplacement maximal en mm", round(lim, 5))
sc.id_properties_ui("Raccord").update(
    min=0.0,
    max=1.0,
    description="0 pour C et 1 pour D. Exécuter Rubans.py pour actualiser.",
)
coll.name = "02    Frange • étude D"
notice = bpy.data.texts["00 • Lire avant édition"]
texte = notice.as_string().replace("ÉTUDE C", "ÉTUDE D")
notice.clear()
notice.write(texte + """
D modifie les sections de A3 et Voile. Les pointes restent en place.
Dans les propriétés personnalisées de la scène, régler Raccord de
0 (C) à 1 (D), puis exécuter Rubans.py dans l’éditeur de texte.
Seules les deux valeurs extrêmes ont été vérifiées sur ces guides.
""")
sc.frame_set(3)
bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=True)
if "--vues" in args:
    for i in [3, 2, 1, 4, 5]:
        sc.frame_set(i)
        sc.render.filepath = str(out / f"vue{i}.png")
        bpy.ops.render.render(write_still=True)

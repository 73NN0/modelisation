"""Comparer les volumes mesurés. Utiliser uniquement en arrière-plan, sans sauvegarde."""

import sys
import bpy
import numpy as np
from pathlib import Path

assert bpy.app.background
tripo, b, c, d = map(lambda p: Path(p).resolve(), sys.argv[sys.argv.index("--") + 1 :])
d.mkdir(parents=True, exist_ok=True)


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


def sect(V, F, x):
    sides = V[:, 0] > x
    tt = F[sides[F].sum(1) % 3 != 0]
    odd = np.argmax(sides[tt] == (sides[tt].sum(1) == 1)[:, None], axis=1)
    vv = V[tt[np.arange(len(tt))[:, None], (odd[:, None] + np.arange(3)) % 3]]
    a = vv[:, 0:1, :]
    d = vv[:, 1:, :] - a
    return (a + d * (x - a[:, :, 0:1]) / d[:, :, 0:1])[:, :, 1:]


def ray(lines, c, aa):
    u = lines[:, 0] - c
    d = lines[:, 1] - lines[:, 0]
    cos, sin = np.cos(np.radians(aa)), np.sin(np.radians(aa))
    a = cos[:, None] * u[:, 0] + sin[:, None] * u[:, 1]
    b = cos[:, None] * d[:, 0] + sin[:, None] * d[:, 1]
    with np.errstate(divide="ignore", invalid="ignore"):
        t = -a / b
        dist = (u[:, 1] + t * d[:, 1]) * cos[:, None] - (u[:, 0] + t * d[:, 0]) * sin[
            :, None
        ]
        return np.maximum(0, np.where((t >= 0) & (t <= 1), dist, 0)).max(1, initial=0)


# Les centres ne sont pas des repères anatomiques. Ils définissent des rayons
# locaux distincts sur les deux têtes. Échantillonnage commun de 30 à 60°.
modeles = [tripo25(tripo), scene(b), scene(c)]
angles = np.arange(30, 61)
noms = ["Tripo 25K", "B", "C"]
data = ["modele\tx_mm\tangle_deg\trayon_exterieur_mm\tobjet"]
courbes = []
for i, objs in enumerate(modeles):
    for x in range(-55, -19, 5):
        cut = {n: sect(v, f, x) for n, (v, f) in objs.items()}
        tete = cut.pop("Tete")
        centre = np.array([-36 if i == 0 else -20, tete[:, :, 1].max() - 92])
        r = np.array([ray(s, centre, angles) for s in cut.values()])
        ext = r.max(0)
        if x == -40:
            courbes.append(ext)
        for ang, val, idx in zip(angles, ext, r.argmax(0)):
            obj = list(cut)[idx] if val > 0 else "-"
            data.append(f"{noms[i]}\t{x}\t{ang}\t{val:.4f}\t{obj}")
        print(
            noms[i],
            x,
            ext[::10].round(2),
            "écart 40°",
            round(ext[10] - (2 * ext[0] + ext[-1]) / 3, 2),
        )
(d / "coupes.tsv").write_text("\n".join(data) + "\n", encoding="utf-8")

# Retirer la tendance entre les deux extrémités, car les têtes sont différentes.
s = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="460" viewBox="0 0 1400 460">',
    "<title>Mira, creux entre la raie et la frange à X −40 mm</title>",
    '<rect width="1400" height="460" fill="#faf7ef"/><g fill="#103734" font-family="DejaVu Sans,sans-serif">',
    '<text x="44" y="52" font-size="29" font-weight="bold">Coupe à 40 mm du milieu, côté frange</text>',
    '<text x="44" y="90" font-size="22">Relief par rapport à la pente moyenne du raccord, du sommet vers le front. Le trait vertical indique 40°.</text>',
]
for j, (titre, col, r) in enumerate(
    zip(
        ["Tripo 25K", "B   /   Départ", "C   /   Pan relevé"],
        ["#245a77", "#bb513f", "#007660"],
        courbes,
    )
):
    delta = r - np.linspace(r[0], r[-1], len(r))
    assert min(r) > 0
    line = " ".join(f"{12*k},{-8*h:.2f}" for k, h in enumerate(delta))
    lab = f"{delta[10]:+.1f}".replace(".", ",").replace("-", "−")
    s.append(
        f'<g transform="translate({52+450*j} 221)"><text y="-68" font-size="23" font-weight="bold" fill="{col}">{titre}</text><path d="M0 0H360M120 -42V175" stroke="#adc2bc" stroke-width="2" fill="none"/><polyline fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round" points="{line}"/><circle cx="120" cy="{-8*delta[10]}" r="8" fill="{col}"/><text x="225" y="140" font-size="25" fill="{col}" font-weight="bold">{lab} mm</text><text x="0" y="203" font-size="19">30°</text><text x="104" y="203" font-size="19">40°</text><text x="328" y="203" font-size="19">60°</text></g>'
    )
(d / "frange-coupes.svg").write_text(
    "\n".join(s + ["</g></svg>"]) + "\n", encoding="utf-8"
)

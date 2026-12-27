"""Contrôles de la coiffure et projection des mèches. Ne réenregistre aucune scène."""

from pathlib import Path
import sys
import bpy, bmesh, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from itertools import groupby

assert bpy.app.background
d, e, out = [Path(p).resolve() for p in sys.argv[sys.argv.index("--") + 1 :][:3]]
out.mkdir(exist_ok=True, parents=True)


def load(p):
    bpy.ops.wm.open_mainfile(filepath=str(p), load_ui=False, use_scripts=False)
    sc = bpy.context.scene
    sc.frame_set(2)
    return sc


def geo(sc, only=None):
    dg = bpy.context.evaluated_depsgraph_get()
    v = []
    f = []
    tags = []
    for o in sc.objects:
        if o.type != "MESH" or o.hide_render:
            continue
        if only is not None and o.name not in only:
            continue
        if only is None and o.users_collection[0].name[:2] in ("06", "07"):
            continue
        m = o.evaluated_get(dg).data
        n = len(v)
        v.extend([(o.matrix_world @ p.co) * 1000 for p in m.vertices])
        f.extend([tuple(i + n for i in p.vertices) for p in m.polygons])
        tags.extend([o.name] * len(m.polygons))
    return BVHTree.FromPolygons(v, f), tags, f


def check(sc):
    ns = [
        o.name
        for o in sc.objects
        if o.type == "MESH" and o.users_collection[0].name[:2] in ("05", "06", "07")
    ]
    for n in ns:
        m = sc.objects[n].data
        b = bmesh.new()
        b.from_mesh(m)
        assert all(q.is_manifold for q in b.edges), n
        b.free()
        tree, _, f = geo(sc, [n])
        assert not any(set(f[i]).isdisjoint(f[j]) for i, j in tree.overlap(tree)), n
    print(
        len(ns), "pièces nouvelles fermées et sans auto-intersection détectée au repos"
    )
    for frame in range(1, 10):
        sc.frame_set(frame)
        skull = geo(sc, ["Tete"])[0]
        assert not skull.overlap(geo(sc, ns)[0]), frame
    print("Aucune rencontre des pièces nouvelles avec la tête sur les neuf poses.")
    sc.frame_set(2)
    for a in [0, 0.25, 0.5, 0.75, 1]:
        sc.objects["Queue • courant"].data.shape_keys.key_blocks["Brise"].value = a
        bpy.context.view_layer.update()
        current = geo(sc, ["Queue • courant"])[0]
        for names in [["Carre_07", "Carre_08"], ["Lien"], ["Liseré"], ["Sillage"]]:
            assert current.overlap(geo(sc, names)[0]), (names, a)
        assert not current.overlap(geo(sc, ["Tete"])[0])
    print("Attache, lien et deux mèches satellites en contact aux cinq poses.")
    sc.objects["Queue • courant"].data.shape_keys.key_blocks["Brise"].value = 0
    bpy.context.view_layer.update()


def camera(sc, angle):
    import math

    a = math.radians(angle)
    cam = sc.camera
    cam.animation_data_clear()
    cam.data.animation_data_clear()
    cam.location = (2 * math.sin(a), -0.015 - 2 * math.cos(a), 1.615)
    cam.rotation_euler = (math.pi / 2, 0, a)
    cam.data.ortho_scale = 0.364
    bpy.context.view_layer.update()


def project(sc, n):
    tree, tags, _ = geo(sc)

    def hit(x, y):
        p, _, i, _ = tree.ray_cast(Vector((x, y, 2100)), Vector((0, 0, -1)))
        return tags[i] if p else "-"

    inside = [hit(x, y) for y in range(-50, 21) for x in range(-35, 36)]
    print(n, "Sous-couche au centre", inside.count("Couche"), "sur", len(inside))
    assert "-" not in inside

    def paint(s):
        if s == "-":
            return "#f9f6ec"
        if s == "Couche":
            return "#fc674d"
        if s.startswith("Sommet"):
            i = int(s.split()[-1])
            return ["#0f7d71", "#32b9a2", "#219486"][i % 3]
        if s.startswith("Carre"):
            return ["#193f48", "#25555b"][int(s[-2:]) % 2]
        return "#112f37"

    lines = {}
    for j in range(136):
        k = 0
        for c, group in groupby(
            paint(hit(2 * i - 150, 114 - 2 * j)) for i in range(140)
        ):
            r = len(list(group))
            if c != "#f9f6ec":
                lines.setdefault(c, []).append(f"M{k} {j}h{r}v1h-{r}z")
            k += r
    return "".join(f'<path fill="{c}" d="{"".join(ps)}"/>' for c, ps in lines.items())


sc = load(d)
before = project(sc, "D")
sc = load(e)
check(sc)
after = project(sc, "E")
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1030" height="688"><title>Sommet vu à la verticale, queue et barrette masquées</title><rect width="100%" height="100%" fill="#f9f6ec"/><g fill="#113c39" font-family="DejaVu Sans,sans-serif"><text x="36" y="46" font-weight="bold" font-size="29">Mira   /   Où les mèches prennent le relais</text>'
]
for x, label, data in [(36, "D   •   Avant", before), (535, "E   •   Après", after)]:
    svg.append(
        f'<text x="{x}" y="98" font-size="22" font-weight="bold">{label}</text><g shape-rendering="crispEdges" transform="translate({x} 115) scale(3.2)">{data}<rect x="57.5" y="47" width="35" height="35" fill="none" stroke="#ffd679" stroke-width=".6" stroke-dasharray="2 1"/></g>'
    )
for x, c, label in [
    (36, "#fc674d", "Sous-couche visible"),
    (348, "#219486", "Mèches ajoutées"),
    (648, "#193f48", "Coiffure existante"),
]:
    svg.append(
        f'<rect x="{x}" y="578" width="22" height="22" fill="{c}"/><text x="{x+32}" y="597" font-size="20">{label}</text>'
    )
svg.append(
    '<text x="36" y="650" font-size="18">Projection verticale sans accessoires. Le cadre doré délimite les 71 × 71 rayons du contrôle.</text></g></svg>'
)
(out / "frange-sommet-e.svg").write_text("".join(svg), encoding="utf8")
if "--details" in sys.argv:

    def rendu(n):
        sc.render.resolution_x = sc.render.resolution_y = 900
        sc.cycles.samples = 6
        sc.render.filepath = str(out / (n + ".png"))
        bpy.ops.render.render(write_still=True)

    sc.frame_set(2)
    sc.objects["Queue • courant"].data.shape_keys.key_blocks["Brise"].value = 1
    sc.camera.data.animation_data_clear()
    sc.camera.data.ortho_scale = 0.55
    rendu("brise")
    sc.objects["Queue • courant"].data.shape_keys.key_blocks["Brise"].value = 0
    for o in sc.objects:
        if o.users_collection and o.users_collection[0].name[:2] in ("06", "07"):
            o.hide_render = True
    sc.frame_set(5)
    camera(sc, 0)
    sc.camera.location = (0, -0.015, 3.615)
    sc.camera.rotation_euler = (0, 0, 0)
    rendu("raie")
    sc.frame_set(2)
    camera(sc, 38)
    rendu("sans-accessoires")
    sc.objects["Sommet 3"].data.shape_keys.key_blocks["Soulever"].value = 1
    rendu("soulevee")
    for o in sc.objects:
        if o.name.startswith("Sommet"):
            o.hide_render = True
    rendu("sans-dessus")

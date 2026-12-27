import bpy, math, sys, os, pathlib, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import *

P = pathlib.Path(__file__).parent.resolve()
sys.path.insert(0, str(P.parent))
from poids import poids

args = sys.argv[sys.argv.index("--") + 1 :]
# Le témoin A reste le comportement par défaut.
version = "B" if "--racines" in args else "A"
out = pathlib.Path(args[0]).resolve()
out.mkdir(parents=True, exist_ok=True)
bare = not bpy.data.objects.get("D")
if bare:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(P.parents[1] / "mira.glb"))
    for o in list(bpy.context.scene.objects):
        if o.type != "MESH" or not o.data.shape_keys:
            bpy.data.objects.remove(o, do_unlink=True)
    scene = bpy.context.scene
    scene.camera = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    scene.collection.objects.link(scene.camera)
    scene.camera.data.type = "ORTHO"
    scene.world = bpy.data.worlds.new("Ivoire")
    scene.render.engine = "CYCLES"
    scene.view_settings.view_transform = "Standard"
sc = bpy.context.scene
for o in list(sc.objects):
    o.animation_data_clear()
    if o.type == "MESH" and o.data.shape_keys:
        o.data.shape_keys.animation_data_clear()
    if o.name in [
        "A",
        "B",
        "Lame",
        "Diagonale",
        "Eclat",
        "Carre_16",
        "Carre_17",
        "Carre_18",
        "Carre_19",
        "Eventail",
        "Retour",
        "Fil",
    ]:
        bpy.data.objects.remove(o, do_unlink=True)
sc.timeline_markers.clear()
cam = sc.camera
sc.cycles.samples = 6
sc.cycles.use_denoising = False
sc.render.resolution_x = sc.render.resolution_y = int(os.environ.get("SIZE", "500"))
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGB"
sc.world.color = (0.966, 0.930, 0.847)
sc.render.film_transparent = False


def coll(name):
    c = bpy.data.collections.new(name)
    sc.collection.children.link(c)
    return c


skin = coll("01    Mira • V21")
hairs = coll(f"02    Frange • étude {version}")
back = coll("03    Contexte • essai 12")
guides = coll("04    Guides • Bézier")
for o in list(sc.objects):
    if o.type != "MESH":
        continue
    c = skin if o.data.shape_keys and o.name != "D" else back
    for a in list(o.users_collection):
        a.objects.unlink(o)
    c.objects.link(o)
    o.hide_viewport = False
    o.hide_render = False
    if o.name == "D":
        o.data.shape_keys.key_blocks[1].value = 0


def solid(name, col):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*col, 1)
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*col, 1)
    bs.inputs["Roughness"].default_value = 0.56
    bs.inputs["Specular IOR Level"].default_value = 0.25
    return m


tints = {"A2": (0.066, 0.31, 0.33), "A3": (0.13, 0.60, 0.51), "A4": (0.91, 0.51, 0.12)}
if version == "B":
    tints.update(Voile=(0.61, 0.20, 0.12), Rappel=(0.2, 0.48, 0.56))
solidm = {n: solid(n + " • repère", c) for n, c in tints.items()}
base = solid("Craie", (0.61, 0.55, 0.49))
ink = solid("Regard", (0.15, 0.115, 0.098))
under = solid("Fond", (0.21, 0.32, 0.32))
hairmat = bpy.data.objects["C"].data.materials[0] if not bare else None


def point(x, y, z, r, tw=0):
    return (x, y, z, r, tw)


D = {
    "A2": [
        (12, -54, 1731, 7, 0),
        (-15, -81, 1718, 17, 1),
        (-53, -92, 1686, 23, 6),
        (-79, -91, 1643, 18, 4),
        (-98, -81, 1599, 9, 7),
        (-104, -71, 1565, 3, 12),
        (-95, -58, 1547, 0, 14),
    ],
    "A3": [
        (19, -74, 1718, 5, 0),
        (-5, -108, 1707, 15, 0),
        (-36, -121, 1676, 20, 1),
        (-62, -124, 1637, 16, 6),
        (-83, -120, 1599, 10, 12),
        (-96, -126, 1550, 4, 19),
        (-86, -121, 1521, 0, 21),
    ],
    "A4": [
        (20, -90, 1708, 4, 0),
        (13, -108, 1697, 13, 6),
        (4, -124, 1672, 17, 6),
        (-2, -132, 1643, 13, 0),
        (-10, -131, 1616, 7, 0),
        (-13, -125, 1586, 0, -6),
    ],
}
if version == "B":
    # Sculptés pour Mira en mm. Chaque tuple donne x, y, z, rayon, torsion.
    D = {
        "A2": [
            (11, -34, 1729, 11, 0),
            (-14, -57, 1723, 13, 0),
            (-52, -91, 1687, 23, 6),
            (-79, -91, 1643, 18, 4),
            (-98, -81, 1599, 9, 7),
            (-104, -71, 1565, 3, 12),
            (-95, -58, 1547, 0, 14),
        ],
        "A3": [
            (13, -62, 1720, 11, 0),
            (-9, -99, 1713, 17, 0),
            (-37, -119, 1676, 20, 1),
            (-62, -124, 1637, 16, 6),
            (-83, -120, 1599, 10, 12),
            (-96, -126, 1550, 4, 19),
            (-86, -121, 1521, 0, 21),
        ],
        "A4": [
            (11, -85, 1705, 8.5, 2),
            (9, -107, 1697, 15, 16),
            (4, -124, 1672, 17, 6),
            (-2, -132, 1643, 13, 0),
            (-10, -131, 1616, 7, 0),
            (-13, -125, 1586, 0, -6),
        ],
        "Voile": [
            (-7, -87, 1699, 9, 0),
            (-2, -110, 1684, 17, 26),
            (-11, -113, 1659, 16, 0),
            (-27, -116, 1637, 14, 0),
            (-44, -110, 1619, 7, 0),
            (-59, -101, 1601, 0, 0),
        ],
        "Rappel": [
            (-13, -101, 1698, 5, 0),
            (-37, -114, 1673, 6, 0),
            (-58, -107, 1644, 10, 0),
            (-76, -105, 1617, 8, 0),
            (-89, -103, 1585, 5, 0),
            (-88, -97, 1552, 2, 0),
            (-81, -93, 1542, 0, 0),
        ],
    }
    if not bare:
        # Arrondir le bord de la sous-couche du 12 au-dessus du sourcil.
        fond = sc.objects["Couche"].data
        assert len(fond.vertices) == 2593
        for k, delta in enumerate((0, 2, 6, 12, 1, 0)):
            v = fond.vertices[2521 + k]
            v.co.z += delta * 0.001
            v.co.y += delta * 0.0004
        fond.update()
for nom, pts in D.items():
    if version == "A":
        head = bpy.data.objects["Tete"]
        w = head.matrix_world
        a = Vector(pts[0][:3]) * 0.001
        b = w @ head.closest_point_on_mesh(w.inverted() @ a)[1]
        root = b + (a - b).normalized() * 0.00006
        pts.insert(0, (*list(root * 1000), 0.39, 0))
    c = bpy.data.curves.new(nom + " • chemin", "CURVE")
    c.dimensions = "3D"
    c.resolution_u = 8
    spl = c.splines.new("BEZIER")
    spl.bezier_points.add(len(pts) - 1)
    for bp, (x, y, z, r, tw) in zip(spl.bezier_points, pts):
        bp.co = (x * 0.001, y * 0.001, z * 0.001)
        bp.handle_left_type = bp.handle_right_type = "AUTO"
        bp.radius = r
        bp.tilt = radians(tw)
    g = bpy.data.objects.new("Guide " + nom, c)
    guides.objects.link(g)
    g.hide_render = True
    g.show_in_front = True
    g.hide_set(True)
    me = bpy.data.meshes.new(nom)
    o = bpy.data.objects.new(nom, me)
    hairs.objects.link(o)
    me.materials.append(hairmat if not bare else solidm[nom])
    o.color = (*tints[nom], 1)
bpy.context.view_layer.update()
script = bpy.data.texts.load(str(P / f"rubans_{version.lower()}.py"))
script.filepath = ""
script.name = "Rubans.py"
exec(script.as_string())


def tree(o):
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    d = ev.data
    return BVHTree.FromPolygons(
        [ev.matrix_world @ v.co for v in d.vertices],
        [list(f.vertices) for f in d.polygons],
    )


def check(i):
    results = {}
    bodies = [(o.name, tree(o)) for o in skin.objects]
    others = [(o.name, tree(o)) for o in back.objects]
    for o in hairs.objects:
        tr = tree(o)
        results[o.name] = {
            n: len(r) for n, t in bodies + others if (r := tr.overlap(t))
        }
        bodies.append((o.name, tr))
    print("CHECK", i, results, flush=True)


saved = {o.name: list(o.data.materials) for o in sc.objects if o.type == "MESH"}


def place(a, b, z, span, x=0, y=-0.015):
    a = radians(a)
    b = radians(b)
    cam.location = (x + 2 * sin(a) * cos(b), y - 2 * cos(a) * cos(b), z + 2 * sin(b))
    cam.rotation_euler = (pi / 2 - b, 0, a)
    cam.data.ortho_scale = span
    w = poids(degrees(a))
    for o in skin.objects:
        for k in o.data.shape_keys.key_blocks[1:]:
            k.value = w.get((o.name, k.name), 0)
    bpy.context.view_layer.update()


def render(name):
    sc.render.filepath = str(out / (name + ".png"))
    bpy.ops.render.render(write_still=True)


sc.frame_start = 1
sc.frame_end = 5
for i, (a, b, nom) in enumerate(
    [
        (0, 0, "Face"),
        (38, 0, "Trois quarts"),
        (90, 0, "Profil"),
        (-38, 0, "Opposé"),
        (0, 90, "Dessus"),
    ],
    1,
):
    sc.frame_set(i)
    place(a, b, 1.615, 0.364)
    for o in skin.objects:
        for k in o.data.shape_keys.key_blocks[1:]:
            k.keyframe_insert("value", frame=i)
    cam.keyframe_insert("location", frame=i)
    cam.keyframe_insert("rotation_euler", frame=i)
    sc.timeline_markers.new(nom, frame=i)
    check(i)
    if not bare and "--scene" not in args:
        render("vue" + str(i))
sc.frame_set(2)
for o in list(sc.objects):
    if o.type == "MESH":
        o.data.materials[0].diffuse_color = (
            (0.14, 0.36, 0.33, 1)
            if o in list(back.objects)
            else (
                (0.7, 0.6, 0.51, 1)
                if o in list(skin.objects)
                else (0.25, 0.74, 0.54, 1)
            )
        )
sc.render.filepath = "//Mira-"
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        sp = area.spaces.active
        sp.shading.color_type = "MATERIAL"
        sp.shading.light = "FLAT"
        sp.overlay.show_overlays = False
        sp.region_3d.view_perspective = "CAMERA"
bpy.context.preferences.filepaths.save_version = 0
notice = bpy.data.texts.load(str(P / f"notice_{version.lower()}.txt"))
notice.filepath = ""
notice.name = "00 • Lire avant édition"
for a in bpy.data.screens:
    for ar in a.areas:
        if ar.type == "TEXT_EDITOR":
            ar.spaces.active.text = notice
if not bare:
    bpy.ops.wm.save_as_mainfile(
        filepath=str(out / f"Mira-Frange-{version}.blend"), compress=True
    )
for o in sc.objects:
    if o.type != "MESH":
        continue
    m = solidm.get(
        o.name, under if o in list(back.objects) else base if o.name == "Tete" else ink
    )
    o.data.materials.clear()
    o.data.materials.append(m)
for o in back.objects:
    o.hide_render = True
sc.cycles.samples = 40
sc.cycles.max_bounces = 2
sc.cycles.use_denoising = False
sc.world.color = (0.46, 0.48, 0.48)
sc.render.use_freestyle = False
sc.world.use_nodes = True
nt = sc.world.node_tree
bg = nt.nodes.get("Background")
l = nt.nodes.new("ShaderNodeLightPath")
mx = nt.nodes.new("ShaderNodeMixRGB")
mx.inputs[1].default_value = (0.33, 0.37, 0.38, 1)
mx.inputs[2].default_value = (0.966, 0.93, 0.847, 1)
nt.links.new(l.outputs[0], mx.inputs[0])
nt.links.new(mx.outputs[0], bg.inputs[0])


def light(p, power, size):
    d = bpy.data.lights.new("Softbox", "AREA")
    d.energy = power
    d.shape = "DISK"
    d.size = size
    o = bpy.data.objects.new("Softbox", d)
    sc.collection.objects.link(o)
    o.location = p
    o.rotation_euler = (
        (Vector((0, 0, 1.62)) - o.location).to_track_quat("-Z", "Y").to_euler()
    )


light((-0.32, -0.46, 2.2), 3.7, 0.44)
light((0.22, 0.19, 1.9), 1.25, 0.3)
if bare:
    bpy.ops.wm.save_as_mainfile(
        filepath=str(out / f"Isolee-{version}.blend"), compress=True
    )
for i in ([] if "--scene" in args else [1, 2, 3, 4, 5]):
    sc.frame_set(i)
    cam.data.ortho_scale = 0.364
    render("test" + str(i))

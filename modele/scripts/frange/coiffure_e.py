"""Coiffure E, depuis la scène D. Les coordonnées des guides sont en mm."""

import sys, math, pathlib
from math import sin, cos, pi, tau
import bpy, numpy as np
from mathutils import Vector

sc = bpy.context.scene
sc.frame_set(2)
args = sys.argv[sys.argv.index("--") + 1 :]
out = pathlib.Path(args[0]).resolve()
out.mkdir(parents=True, exist_ok=True)
assert "Raie" in sc.objects and "Sommet 1" not in sc.objects


def collection(name):
    c = bpy.data.collections.new(name)
    sc.collection.children.link(c)
    return c


top = collection("05    Raie • mèches du dessus")
tail = collection("06    Queue de cheval • gauche")
clip = collection("07    Barrette • serrure")
hair = sc.objects["Raie"].active_material


def obj(name, verts, faces, col, mat=hair):
    m = bpy.data.meshes.new(name)
    m.from_pydata([Vector(p) * 0.001 for p in verts], [], faces)
    m.update()
    assert not m.validate(), name
    o = bpy.data.objects.new(name, m)
    col.objects.link(o)
    m.materials.append(mat)
    for p in m.polygons:
        p.use_smooth = True
    return o


def attr(o, key, v):
    m = o.data
    a = m.attributes.get(key) or m.attributes.new(key, "FLOAT", "POINT")
    a.data.foreach_set("value", np.array(v, dtype="f").ravel())


def ramp(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def curve(data, N=9):
    a = np.array(data, float)
    d = np.gradient(a, axis=0)
    return [
        (1 - ramp(t)) * a[i]
        + ramp(t) * a[i + 1]
        + t * (1 - t) * ((1 - t) * d[i] - t * d[i + 1])
        for i in range(len(a) - 1)
        for t in np.arange(N) / N
    ] + [a[-1]]


def sweep(name, data, col, normal, paint, M=32, N=9):
    path = curve(data, N)
    v = []
    f = []
    uv = []
    for j, row in enumerate(path[:-1]):
        c = Vector(row[:3])
        T = Vector(path[j + 1][:3] - path[max(j - 1, 0)][:3]).normalized()
        t = j / (len(path) - 1)
        B = normal(c, t).cross(T).normalized()
        A = T.cross(B)
        for k in range(M):
            a = tau * k / M
            u = cos(a)
            depth = sin(a) * row[4]
            if col == top:
                depth -= row[3] * 0.16 * u * u
            v.append(c + B * float(row[3] * u) + A * float(depth))
            uv.append((u, sin(a), t, a))
    v.append(Vector(path[-1][:3]))
    uv.append((0, 0, 1, 0))
    for j in range(len(path) - 1):
        for k in range(M):
            a = j * M + k
            b = j * M + (k + 1) % M
            f.append((a, b, b + M, a + M) if j + 2 < len(path) else (a, b, len(v) - 1))
    f.append(tuple(reversed(range(M))))
    o = obj(name, v, f, col)
    paint(o, *np.array(uv).T)
    return o


# Remonter le bord anguleux au milieu du front en suivant ses méridiens.
o = sc.objects["Couche"]
grid = np.array([v.co[:] for v in o.data.vertices])[1:].reshape(36, 72, 3)
o.shape_key_add(name="D")
key = o.shape_key_add(name="Ligne du front")
for k, haut in zip(range(-5, 9), [0, 2, 7, 14, 21, 26, 31, 34, 35, 31, 24, 16, 6, 0]):
    for j in range(19, 36):
        q = j - haut / 3.03 * ramp((j - 19) / 16)
        l = int(q)
        key.data[1 + j * 72 + k % 72].co = Vector(grid[l, k]).lerp(
            Vector(grid[min(35, l + 1), k]), q - l
        )
key.value = 1
# Enlever le reflet radial issu du premier anneau des mèches du carré.
for o in sc.objects:
    if not o.name.startswith("Carre_") and o.name != "Raie":
        continue
    v = np.array([v.co[:] for v in o.data.vertices]) * 1000
    a = o.data.attributes["Filet"]
    attr(
        o,
        "Filet",
        np.array([p.value for p in a.data]) - 2 * ramp((v[:, 2] - 1710) / 40),
    )
# Élargissement progressif de chaque départ. La pointe libre rejoint le carré.
locks = [
    [
        (23, -79, 1727, 10, 3),
        (15, -90, 1740, 14, 7),
        (-8, -98, 1739, 18, 8),
        (-34, -103, 1721, 17, 7),
        (-52, -105, 1694, 11, 5),
        (-65, -101, 1661, 0, 0),
    ],
    [
        (20, -60, 1744, 13, 3),
        (9, -65, 1757, 18, 8),
        (-21, -69, 1756, 22, 10),
        (-52, -76, 1742, 22, 8),
        (-81, -77, 1713, 16, 6),
        (-106, -68, 1674, 0, 0),
    ],
    [
        (17, -34, 1749, 14, 4),
        (1, -31, 1763, 20, 9),
        (-28, -33, 1762, 24, 9),
        (-62, -41, 1747, 25, 9),
        (-94, -48, 1711, 18, 6),
        (-110, -45, 1671, 0, 0),
    ],
    [
        (13, -7, 1748, 14, 4),
        (-4, 1, 1762, 21, 9),
        (-33, 4, 1759, 23, 9),
        (-65, -2, 1742, 23, 8),
        (-91, -11, 1710, 17, 6),
        (-106, -6, 1663, 0, 0),
    ],
    [
        (10, 17, 1742, 12, 4),
        (-10, 33, 1752, 19, 9),
        (-37, 37, 1745, 22, 9),
        (-63, 32, 1729, 21, 7),
        (-95, 17, 1693, 0, 0),
    ],
    [
        (20, -74, 1731, 12, 3),
        (36, -80, 1742, 17, 7),
        (61, -72, 1727, 20, 8),
        (81, -53, 1706, 15, 7),
        (91, -34, 1681, 0, 0),
    ],
    [
        (16, -51, 1744, 15, 4),
        (36, -46, 1752, 18, 7),
        (57, -41, 1741, 22, 7),
        (78, -28, 1726, 19, 7),
        (95, -5, 1690, 0, 0),
    ],
    [
        (14, -26, 1749, 14, 4),
        (32, -13, 1757, 18, 7),
        (58, -7, 1744, 21, 8),
        (80, 14, 1719, 19, 7),
        (92, 45, 1688, 0, 0),
    ],
    [
        (10, 1, 1747, 14, 4),
        (27, 14, 1756, 17, 7),
        (49, 21, 1747, 19, 8),
        (69, 29, 1722, 17, 6),
        (84, 52, 1676, 0, 0),
    ],
    [
        (8, 20, 1741, 11, 3),
        (13, 42, 1748, 17, 7),
        (5, 63, 1734, 19, 7),
        (-17, 77, 1717, 17, 6),
        (-41, 86, 1688, 0, 0),
    ],
]
locks.extend(
    [
        [
            (23, -80, 1724, 9, 3),
            (20, -99, 1727, 13, 7),
            (10, -112, 1719, 16, 6),
            (-1, -122, 1702, 15, 6),
            (-9, -125, 1678, 10, 5),
            (-15, -126, 1658, 0, 0),
        ],
        [
            (-62, -76, 1679, 11, 5),
            (-68, -94, 1654, 15, 6),
            (-76, -96, 1621, 12, 6),
            (-82, -91, 1581, 9, 5),
            (-76, -85, 1553, 6, 4),
            (-58, -78, 1537, 0, 0),
        ],
        [
            (-77, -62, 1694, 12, 4),
            (-95, -67, 1661, 19, 7),
            (-104, -63, 1620, 20, 7),
            (-105, -58, 1586, 18, 6),
            (-96, -55, 1559, 11, 5),
            (-75, -51, 1545, 0, 0),
        ],
    ]
)
ns = {}
exec(bpy.data.texts["Rubans.py"].as_string().split("def reconstruire")[0], ns)


def crown(o, u, w, t, a):
    attr(o, "Travers", u)
    attr(o, "Longueur", t)
    ns["attributs"](o, ind + 1)
    x, y, z = np.array([v.co[:] for v in o.data.vertices]).T * 1000
    tone = np.array([p.value for p in o.data.attributes["Valeur"].data])
    attr(
        o,
        "Valeur",
        tone
        - 0.22
        + 0.12 * w
        + 0.065 * np.sin(ind * 2 + t * 4)
        - 0.29 * np.exp(-(((t - 0.05) / 0.12) ** 2)),
    )
    stripe = 0.51 + 0.18 * np.sin(ind * 3 + t * 4)
    attr(
        o,
        "Filet",
        1.08 - 3.1 * abs(u - stripe) - ((t - 0.205) / 0.185) ** 2 - 0.15 * (ind % 3),
    )
    if ind == 12:
        attr(o, "Reflet haut", -20 * np.ones(len(t)))
        attr(o, "Valeur", tone - 0.22)
        attr(o, "Onde", 0.64 * ramp((t - 0.57) / 0.43) + 0.13 * u)
    if ind == 10:
        attr(o, "Filet", 0.95 - abs(u + 0.44) * 3 - ((t - 0.29) / 0.19) ** 2)
    if ind < 10:
        attr(o, "Reflet haut", -20 * np.ones(len(t)))
    if 5 <= ind < 9:
        attr(
            o,
            "Valeur",
            tone - 0.03 + 0.08 * w - 0.13 * np.exp(-(((t - 0.06) / 0.22) ** 2)),
        )


def rad(c, t):
    return (c - Vector((0, -15, 1620))).normalized()


for ind, lock in enumerate(locks):
    o = sweep(f"Sommet {ind+1}", lock, top, rad, crown)
    if ind == 2:
        o.shape_key_add(name="Repos")
        key = o.shape_key_add(name="Soulever")
        for p, t in zip(key.data, o.data.attributes["Longueur"].data):
            p.co.z += 0.048 * ramp(t.value)
# Vers la nuque les pointes suivent une courbe commune, sans égaliser les longueurs.
for j, (dx, dy, dz) in enumerate(
    [
        (6, -4, 8),
        (7, 1, 7),
        (-5, 1, 21),
        (14, 4, 0),
        (-7, 1, 6),
        (3, 3, 2),
        (4, 2, 3),
        (-7, 1, -1),
        (-7, -3, -1),
        (7, 0, 1),
        (-3, -8, 3),
    ],
    5,
):
    o = sc.objects[f"Carre_{j:02}"]
    o.shape_key_add(name="Repos")
    k = o.shape_key_add(name="Nuque")
    for i, p in enumerate(k.data):
        t = min(i // 12 / 31, 1.0)
        p.co += Vector((dx, dy, dz)) * (0.001 * float(ramp((t - 0.6) / 0.4)))
    k.value = 1
    a = o.data.attributes
    x, y, z = np.array([p.co[:] for p in k.data]).T * 1000
    u = np.cos(np.arange(len(z)) * tau / 12)
    eau = np.array([p.value for p in a["Onde"].data])
    attr(o, "Onde", eau + 0.13 * ramp((1612 - z) / 60))
    line = (
        z - 1663 - 0.0025 * x * x + 5 * np.sin(j * 2.7) + 7 * u + 4 * np.sin(u * 6 + j)
    )
    largeur = (
        5.4 + 3 * np.cos(u * 6 + j) - 10 * abs(u) ** 3 - 16 * (1 - ramp((y - 28) / 50))
    )
    attr(o, "Reflet haut", largeur - line)
    attr(o, "Reflet bas", largeur + line)
# Queue souple. Le plan du S fait face au trois-quarts, l'attache reste dans le carré.
guide = [
    (42, 28, 1726, 14, 13),
    (56, 44, 1752, 20, 19),
    (78, 69, 1781, 34, 32),
    (104, 98, 1780, 41, 38),
    (131, 125, 1751, 44, 38),
    (149, 143, 1708, 36, 33),
    (154, 151, 1660, 28, 26),
    (147, 143, 1618, 22, 21),
    (132, 128, 1584, 15, 16),
    (126, 122, 1556, 13, 12),
    (141, 135, 1535, 13, 12),
    (158, 154, 1519, 11, 11),
    (164, 161, 1496, 9, 9),
    (157, 154, 1476, 7, 7),
    (143, 138, 1468, 5, 5),
    (132, 129, 1474, 3, 3),
    (130, 127, 1488, 0, 0),
]


def transversal(c, t):
    return Vector((0.756, -0.655, 0))


def jade(o, u, w, t, a):
    # Les traits suivent la section de la mèche jusque dans la boucle.
    x, y, z = np.array([v.co[:] for v in o.data.vertices]).T * 1000
    phase = a + 0.54 * np.sin(10 * t + 0.5) + 0.6
    haut = np.cos(phase)
    eclat = np.cos(3 * phase - 6 * t)
    eau = (
        0.05
        + 0.71 * ramp((t - 0.18) / 0.40)
        + 0.16 * haut
        + 0.09 * eclat
        + 0.06 * np.sin(5 * phase + 5 * t)
        - 0.18 * ramp((t - 0.69) / 0.2)
    )
    tone = (
        0.16
        + 0.18 * u
        + 0.15 * haut
        + 0.13 * eclat
        + 0.12 * np.sin(5 * phase + 5 * t)
        + 0.18 * ramp(t / 0.18)
    )
    # Alternance de bandes à bord dur et de reflets fins dans le sens du flux.
    courant = np.sin(5 * phase + 3 * t) + 0.43 * np.sin(9 * phase - 14 * t)
    eau += (
        0.11
        * np.tanh(9 * (courant - 0.44))
        * ramp((t - 0.22) / 0.21)
        * (1 - ramp((t - 0.5) / 0.18))
    )
    tone += 0.112 * np.tanh(10 * (courant - 0.26))
    attr(o, "Onde", eau)
    attr(o, "Valeur", tone)
    attr(o, "Strie", a * 5 + 12 * t)
    attr(
        o,
        "Filet",
        np.maximum(
            0.9 - abs(np.sin(phase * 1.5 + t * 3)) * 2.8 - 2 * ramp((t - 0.27) / 0.15),
            1.05 - abs(np.sin(a * 2 + 4 * t)) * 2.9 - 14 * abs(t - 0.15),
        ),
    )
    bord = abs(np.sin(phase + 0.3 * np.sin(24 * t)))
    reflet = np.maximum.reduce(
        [
            7 - 155 * abs(t - 0.21 - 0.022 * np.cos(phase * 4)) - 10 * (1 - u),
            5.4 - 53 * abs(t - 0.38) - 28 * bord,
            5 - 32 * abs(t - 0.53) - 22 * abs(np.sin(phase * 1.5 - 0.94)),
            3.6 - 24 * abs(t - 0.73) - 19 * abs(np.cos(phase)),
        ]
    )
    reflet = np.maximum(
        reflet, 5.2 - 47 * abs(t - 0.29) - 21 * abs(np.sin(phase * 1.5 - 0.46))
    )
    attr(o, "Reflet haut", reflet)
    attr(o, "Reflet bas", reflet)
    attr(o, "Trajet", t)


main = sweep("Queue • courant", guide, tail, transversal, jade, 64, 10)
main.shape_key_add(name="Repos")
k = main.shape_key_add(name="Brise")
for p, t in zip(k.data, main.data.attributes["Trajet"].data):
    p.co.y += 0.063 * ramp((t.value - 0.16) / 0.68)
    p.co.x += 0.027 * ramp((t.value - 0.14) / 0.82)
    p.co.z += 0.021 * ramp((t.value - 0.42) / 0.55)


# Deux contre-courbes qui quittent le volume principal puis le rejoignent.
def reflet(o, u, w, t, a):
    attr(o, "Onde", 0.09 + 0.65 * ramp(t) + 0.14 * w)
    attr(o, "Valeur", 0.23 + 0.31 * w)
    attr(o, "Filet", 1.0 - abs(u - 0.2) * 2.8 - 2 * ramp(t))
    attr(o, "Reflet haut", 0.9 - abs(u + 0.4) * 4 - 13 * abs(t - 0.77))
    attr(o, "Reflet bas", 2 + u)
    attr(o, "Strie", 4 * t)


for label, arc, start, end in [
    (
        "Sillage",
        [
            (116, 110, 1749, 7, 5),
            (125, 111, 1726, 9, 8),
            (136, 117, 1693, 7, 6),
            (138, 122, 1653, 5, 4),
            (130, 122, 1619, 3, 2),
            (126, 124, 1598, 0, 0),
        ],
        0.23,
        0.47,
    ),
    (
        "Liseré",
        [
            (138, 137, 1603, 5, 4),
            (124, 123, 1581, 6, 5),
            (113, 113, 1557, 5, 4),
            (115, 113, 1538, 4, 3),
            (126, 122, 1523, 3, 2),
            (129, 126, 1508, 1.8, 1.6),
            (122, 120, 1499, 0, 0),
        ],
        0.47,
        0.73,
    ),
]:
    o = sweep(label, arc, tail, transversal, reflet, 20, 8)
    o.shape_key_add(name="Repos")
    k = o.shape_key_add(name="Brise")
    for j, p in enumerate(k.data):
        q = start + (end - start) * j / (len(k.data) - 1)
        p.co.y += 0.063 * ramp((q - 0.16) / 0.68)
        p.co.x += 0.027 * ramp((q - 0.14) / 0.82)
        p.co.z += 0.021 * ramp((q - 0.42) / 0.55)
    dr = k.driver_add("value").driver
    dr.type = "AVERAGE"
    var = dr.variables.new()
    var.type = "SINGLE_PROP"
    var.targets[0].id_type = "KEY"
    var.targets[0].id = main.data.shape_keys
    var.targets[0].data_path = 'key_blocks["Brise"].value'


def solid(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*rgb, 1)
    nodes = m.node_tree.nodes
    n = nodes.new("ShaderNodeEmission")
    n.inputs[0].default_value = (*rgb, 1)
    m.node_tree.links.new(n.outputs[0], nodes["Material Output"].inputs[0])
    return m


bronze = solid("Or • ombre", (0.19, 0.061, 0.012))
gold = solid("Or • jaune", (1, 0.49, 0.09))
shine = solid("Or • lumière", (1, 0.86, 0.46))
ink = solid("Obsidienne", (0.005, 0.011, 0.014))


def torus(c, axis, r, tube, col):
    b = axis.orthogonal().normalized()
    h = axis.cross(b)
    v = []
    f = []
    for j in range(72):
        d = b * cos(j * tau / 72) + h * sin(j * tau / 72)
        for i in range(16):
            v.append(
                c + d * (r + tube * cos(i * tau / 16)) + axis * tube * sin(i * tau / 16)
            )
            a = j * 16 + i
            q = j * 16 + (i + 1) % 16
            f.append((a, (a + 16) % 1152, (q + 16) % 1152, q))
    o = obj("Lien", v, f, col, bronze)
    o.data.materials.append(gold)
    o.data.materials.append(shine)
    for p in o.data.polygons:
        s = p.normal.dot(Vector((0.24, -0.58, 0.78)))
        p.material_index = 2 if s > 0.78 else 1 if s > -0.16 else 0


torus(
    Vector(guide[1][:3]),
    (Vector(guide[2][:3]) - Vector(guide[0][:3])).normalized(),
    21.5,
    4.2,
    tail,
)
# Barrette appliquée contre le pan de tempe. Sertissage en plusieurs niveaux.
Z = Vector((0.67, -0.68, 0.30)).normalized()
X = Vector((0.70, 0.69, 0)).normalized()
Y = Z.cross(X).normalized()
X, Y = (X * 0.976 + Y * 0.218), (Y * 0.976 - X * 0.218)
c = Vector((67, -95, 1694))


def plaque(name, r, b, h, base, dep, mat):
    pts = [
        (r * cos(math.radians(a)), 7 + r * sin(math.radians(a)))
        for a in range(-52, 233, 4)
    ]
    pts += [(-b, -h), (b, -h)]
    n = len(pts)
    v = [c + X * x + Y * y + Z * d for d in (base, base + dep) for x, y in pts]
    f = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [
        (i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)
    ]
    o = obj(name, v, f, clip, mat)
    for p in o.data.polygons:
        p.use_smooth = False


plaque("Sertissure", 15, 13, 24, -6, 8, ink)
plaque("Tranche", 13.5, 11.8, 22, 2, 2, bronze)
plaque("Biseau", 12.4, 10.8, 20.5, 4, 1, shine)
plaque("Face or", 11.4, 9.7, 19, 5, 0.9, gold)
plaque("Serrure", 6.9, 5.6, 14, 5.9, 0.4, bronze)
plaque("Émail", 6, 4.9, 13, 6.3, 0.5, ink)
# Caméras du portrait et vues de contrôle.
cam = sc.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
sc.timeline_markers.clear()
views = [
    (0, 0, "Face"),
    (38, 0, "Trois quarts"),
    (90, 0, "Profil gauche"),
    (-38, 0, "Opposé"),
    (0, 90, "Dessus"),
    (180, 0, "Dos"),
    (-90, 0, "Profil droit"),
    (139, 0, "Arrière"),
    (32, 27, "Plongée"),
]
sc.frame_end = len(views)
# Poids pour les nouveaux profils, à partir des clés existantes de la V21.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from poids import poids

for i, (az, el, name) in enumerate(views, 1):
    sc.frame_set(i)
    a, b = map(math.radians, (az, el))
    dx, dy, dz, span = {
        1: (24, 0, 1634, 420),
        2: (54, 0, 1634, 446),
        3: (36, 0, 1634, 420),
        4: (0, 0, 1634, 426),
        5: (20, 35, 1620, 416),
        6: (24, 0, 1634, 420),
        7: (36, 0, 1634, 420),
        8: (0, 0, 1634, 426),
        9: (54, 0, 1634, 446),
    }[i]
    cam.location = (
        dx / 1000 + 2 * sin(a) * cos(b),
        dy / 1000 - 2 * cos(a) * cos(b),
        dz / 1000 + 2 * sin(b),
    )
    cam.rotation_euler = (pi / 2 - b, 0, a)
    cam.data.ortho_scale = span / 1000
    cam.keyframe_insert("location", frame=i)
    cam.keyframe_insert("rotation_euler", frame=i)
    cam.data.keyframe_insert("ortho_scale", frame=i)
    if i > 5:
        weights = poids(az if abs(az) <= 90 else 0)
        for n in ("Tete", "Aile_G", "Aile_D", "Sourcil_G", "Sourcil_D"):
            for key in sc.objects[n].data.shape_keys.key_blocks[1:]:
                key.value = weights.get((n, key.name), 0)
                key.keyframe_insert("value", frame=i)
    sc.timeline_markers.new(name, frame=i)
sc.frame_set(2)
intro = bpy.data.texts["00 • Lire avant édition"]
prev = intro.as_string()
intro.clear()
intro.write("""MIRA   /   COIFFURE E     •     PORTRAIT DE TRAVAIL

F12 rend le portrait, la touche 0 du pavé numérique cadre la caméra.
Les repères de la ligne du temps correspondent à des vues fixes.
1 face   2 trois-quarts   3 profil gauche   4 opposé   5 dessus
6 dos   7 profil droit   8 arrière   9 plongée

La collection 05 porte les départs de la raie et les mèches de raccord.
06 et 07 permettent de masquer séparément la queue et la barrette.
Pour essayer le mouvement dans les propriétés des données du maillage,
choisir Queue • courant, puis la clé Brise entre 0 et 1. Les deux mèches
fines suivent ce curseur. L'anneau reste sur la tête.
Sommet 3 peut se soulever pour examiner le recouvrement. Le pan D
peut aussi être soulevé, après avoir masqué le bijou indépendant.
La couleur définitive et les traits se voient au rendu. Les vues fixes
emploient les clés du visage de V21. Ce fichier ne contient pas de rig.

Les instructions D ci-dessous restent utiles pour éditer les cinq guides.
Les nouvelles pièces sont des maillages distincts définis par coiffure_e.py.
Le texte Rubans.py ne reconstruit que la frange D.

""" + prev)
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        space = area.spaces.active
        space.region_3d.view_perspective = "CAMERA"
        space.region_3d.view_camera_zoom = 8
        space.overlay.show_overlays = False
        space.shading.color_type = "OBJECT"
for o in top.objects:
    o.color = (0.035, 0.25, 0.23, 1)
for o in tail.objects:
    o.color = (0.035, 0.46, 0.39, 1) if o.name != "Lien" else (0.92, 0.44, 0.06, 1)
for o in clip.objects:
    o.color = o.active_material.diffuse_color
sc.render.resolution_x = sc.render.resolution_y = 1440
sc.cycles.samples = 10
sc.render.filepath = "//Mira-E-"
bpy.ops.wm.save_as_mainfile(filepath=str(out / "Mira-Coiffure-E.blend"), compress=True)

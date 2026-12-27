"""Modifier les courbes Guide A2, A3, A4, Voile et Rappel en mode Édition.
Alt-S ajuste le rayon (valeur en mm), Ctrl-T la torsion.
En mode Objet, exécuter ce texte pour actualiser les cinq formes."""

import bpy, math
from mathutils import Vector
from mathutils.geometry import interpolate_bezier

import numpy as np


def attributs(obj, numero):
    """Coordonnées de peinture sur les rubans de repos. Aucune édition de leur forme."""
    me = obj.data
    x, y, z = np.array([v.co[:] for v in me.vertices]).T * 1000
    n = np.array([v.normal[:] for v in me.vertices])
    j = np.arange(len(z))
    couche = obj.name == "Couche"
    if not couche and "Travers" not in me.attributes:
        assert (len(z) - 1) % 16 == 0
    u = np.cos(np.pi * (j % 16) / 8)
    u[-1] = 0.0
    t = j / (len(z) - 1)
    if "Travers" in me.attributes:
        u, t = (
            np.array([a.value for a in me.attributes[cle].data])
            for cle in ("Travers", "Longueur")
        )
    phase = numero * 3.73
    # Une grande lumière au-dessus de la tempe, avec un contre-jour vert sur la nuque.
    soleil = (-0.57 * x - 0.54 * (y + 16) + 0.62 * (z - 1620)) / 130
    reflet = np.abs(n @ np.array([-0.57, -0.54, 0.62]))
    bord = np.abs(u)
    ton = 0.48 * soleil + 0.25 * reflet - 0.13 * bord + 0.03 * np.sin(phase) + 0.105
    ton += 0.18 * np.clip((x - 40) / 69, 0, 1)
    ton += 0.32 * np.clip((y - 36) / 60, 0, 1)
    eau = np.clip((1610 - z) / 88, 0, 1) * (0.44 + 0.56 * np.clip(3 * t - 1.89, 0, 1))
    eau += 0.09 * u + 0.065 * np.sin(phase) - 0.1 * bord
    eau += np.clip((1650 - z) / 60, 0, 1) * 0.07
    # Les deux limites du reflet sont distinctes pour casser la régularité des pointes.
    bande = z - 1699 - 0.18 * x + 0.002 * (x + 50) ** 2 + 0.055 * (y + 80)
    bande += 4 * np.sin(phase) + 4 * u + 4 * np.cos(u * 6 + phase)
    portee = np.clip((soleil - 0.56) * 3.4, 0, 1)
    largeur = (
        portee * (6.9 + 3 * np.sin(phase + u * 5) + 1.8 * np.cos(phase)) - 12 * bord**3
    )
    # Filet de lumière sur le sommet et les arêtes exposées.
    filet = np.maximum(0, (z - 1690) / 65) + 0.29 * soleil + 0.18 * reflet
    filet += np.clip((x - 68) / 38, 0, 1) * 0.55
    filet -= 3.7 * np.abs(u - 0.5 + 0.13 * np.sin(phase)) + 0.07 * np.sin(phase)
    filet = np.maximum(
        filet,
        0.78 * soleil
        + np.clip((1630 - z) / 86, 0, 1) * 0.64
        - 2 * np.abs(u + 0.79)
        + 0.14 * np.sin(phase),
    )
    if couche:
        filet[:] = 0
        ton[:] = 0.15
        bord[:] = 0
        eau[:] = 0
        largeur[:] = -1
    for cle, valeurs in [
        ("Strie", u * (13 + 2 * np.sin(phase)) + phase + 4 * t),
        ("Filet", filet),
        ("Valeur", ton),
        ("Onde", eau),
        ("Bord", bord),
        ("Reflet haut", largeur - bande),
        ("Reflet bas", largeur + bande),
    ]:
        a = me.attributes.get(cle) or me.attributes.new(cle, "FLOAT", "POINT")
        a.data.foreach_set("value", valeurs.astype("f"))


def reconstruire(nom):
    g = bpy.data.objects["Guide " + nom]
    o = bpy.data.objects[nom]
    points = g.data.splines[0].bezier_points
    v = []
    f = []
    uv = []
    N = 8
    M = 16
    head = bpy.data.objects["Tete"]
    matrix = head.matrix_world
    inv = matrix.inverted()
    for i, (p, q) in enumerate(zip(points, points[1:])):
        arc = interpolate_bezier(p.co, p.handle_right, q.handle_left, q.co, N + 1)
        for j, c in enumerate(arc[:-1]):
            u = j / N
            t = (i + u) / (len(points) - 1)
            r = ((1 - u) * p.radius + u * q.radius) * 0.001
            a = (
                3 * (1 - u) ** 2 * (p.handle_right - p.co)
                + 6 * u * (1 - u) * (q.handle_left - p.handle_right)
                + 3 * u * u * (q.co - q.handle_left)
            )
            a.normalize()
            n = (c - Vector((0, -0.015, 1.617))).normalized()
            n = n.lerp(Vector((0, -1, 0)), 0.22 + 0.26 * t)
            b = n.cross(a).normalized()
            from mathutils import Quaternion

            b = Quaternion(a, p.tilt * (1 - u) + q.tilt * u) @ b
            n = a.cross(b).normalized()
            for h in range(M):
                th = h * math.tau / M
                x = math.cos(th)
                y = (1 - x * x) * (
                    (0.17 if nom == "Voile" else 0.28) if h < M // 2 else -0.068
                )
                pt = c + r * (x * b + y * n)
                if i < 2:
                    # La racine épouse une BANDE de peau sur toute sa largeur.
                    co = c + r * x * b
                    hit, surface, no, idx = head.closest_point_on_mesh(inv @ co)
                    if not hit:
                        raise ValueError(f"{nom} : aucun appui sur le crâne")
                    ancre = matrix @ surface
                    normal = (co - ancre).normalized()
                    if normal.dot(n) < 0:
                        normal = -normal
                    base = ancre + normal * (0.0008 + r * (y + 0.068) * 0.29)
                    u = min(1.0, (i + j / N) / 1.31)
                    pt = base.lerp(pt, u * u * (3 - 2 * u))
                v.append(pt)
                uv.append((t, x, h))
    S = len(v) // M
    v.append(points[-1].co.copy())
    uv.append((1.0, 0.0, 0))
    for j in range(S):
        for h in range(M):
            a = j * M + h
            b = j * M + (h + 1) % M
            f.append((a, b, b + M, a + M) if j + 1 < S else (a, b, len(v) - 1))
    f.append(tuple(range(M - 1, -1, -1)))
    mesh = o.data
    mesh.clear_geometry()
    mesh.from_pydata(v, [], f)
    mesh.update()
    assert not mesh.validate()
    for poly in mesh.polygons:
        poly.use_smooth = True
    attributs(o, {"A2": 2, "A3": 4, "A4": 9, "Voile": 1, "Rappel": 6}[nom])
    mesh.update()
    print(nom, len(mesh.vertices), "sommets, pointe unique", len(v) - 1)


for nom in ("A2", "A3", "A4", "Voile", "Rappel"):
    reconstruire(nom)
bpy.context.view_layer.update()

"""Comparer le fond visible de C et D par lancer de rayons, sans dépendre de la couleur du rendu."""

from pathlib import Path
import sys
import bpy
import numpy as np
from math import radians
from mathutils import Vector, Matrix
from collections import Counter

assert bpy.app.background
c, d, out = map(lambda p: Path(p).resolve(), sys.argv[sys.argv.index("--") + 1 :])
out.mkdir(parents=True, exist_ok=True)


# Cadrage en pixels du rendu orthographique de 900 × 900. On exclut les
# vides qui débouchent sur un bord de la fenêtre étudiée.
def zones(pix):
    haut, large = pix.shape
    restants = set(zip(*np.where(pix == "-")))
    resultat = []
    while restants:
        todo = [restants.pop()]
        interieur = True
        zone = []
        while todo:
            y, x = todo.pop()
            zone.append((y, x))
            if y in (0, haut - 1) or x in (0, large - 1):
                interieur = False
            for point in [(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]:
                if point in restants:
                    restants.remove(point)
                    todo.append(point)
        if interieur:
            resultat.extend(zone)
    return resultat


def lire(path):
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    sc = bpy.context.scene
    sc.frame_set(3)
    dg = bpy.context.evaluated_depsgraph_get()
    cam = sc.camera
    s = cam.data.ortho_scale / 900
    centre = Vector((0, -0.015, 1.615))
    vues = {}
    for angle in [80, 85, 90, 95, 100]:
        pivot = Matrix.Rotation(radians(angle - 90), 3, "Z")
        mat = pivot @ cam.matrix_world.to_3x3()
        base = centre + pivot @ (cam.matrix_world.translation - centre)
        direction = mat @ Vector((0, 0, -1))
        pix = np.full((370, 420), "-", dtype="U24")
        for y in range(75, 445):
            ligne = base + mat @ Vector(((95.5 - 450) * s, (450 - y - 0.5) * s, 0))
            pas = mat @ Vector((s, 0, 0))
            for x in range(420):
                touche, _, _, _, obj, _ = sc.ray_cast(dg, ligne + x * pas, direction)
                if touche:
                    pix[y - 75, x] = obj.name
        vide = zones(pix)
        print(path.stem, angle, len(vide), flush=True)
        vues[angle] = (pix, vide)
    return vues


ancien = lire(c)
nouveau = lire(d)
rows = ["angle_deg\tfond_C_px\tfond_D_px\trefermes_px\tnouvellement_enclos_px"]
for a in ancien:
    avant = set(ancien[a][1])
    apres = set(nouveau[a][1])
    print(
        "Premiers contacts",
        a,
        Counter(ancien[a][0][p] for p in apres - avant),
        "anciens",
        Counter(nouveau[a][0][p] for p in avant - apres),
    )
    rows.append(
        f"{a}\t{len(avant)}\t{len(apres)}\t{len(avant-apres)}\t{len(apres-avant)}"
    )
    if a == 90:
        print("Pièces de D aux anciens jours", Counter(nouveau[a][0][p] for p in avant))
(out / "profil.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


# Carte géométrique de la zone frontale, par blocs de 2 px. Les jours
# sont superposés à pleine résolution pour ne pas effacer un filet clair.
def carte(vue):
    pix, jours = vue
    teintes = {"A3": "#147b79", "Voile": "#de9a35", "Tete": "#d6b398", "-": "#fcf8ee"}
    elements = {}
    for y in range(50, 340, 2):
        ligne = [teintes.get(n, "#183b43") for n in pix[y, 45:210:2]]
        j = 0
        while j < len(ligne):
            k = j + 1
            while k < len(ligne) and ligne[k] == ligne[j]:
                k += 1
            elements.setdefault(ligne[j], []).append(
                f"M{j*2} {y-50}h{2*(k-j)}v2H{j*2}z"
            )
            j = k
    for y, x in sorted(jours):
        if 45 <= x < 211 and 50 <= y < 340:
            elements.setdefault("#ff5248", []).append(f"M{x-45} {y-50}h1v1h-1z")
    return "".join(
        f'<path fill="{c}" d="{"".join(ps)}"/>' for c, ps in elements.items()
    )


s = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="1150" height="722"><title>Pièces visibles de profil</title><rect width="1150" height="722" fill="#fcf8ee"/><g font-family="DejaVu Sans,sans-serif" fill="#143a39">',
    '<text x="34" y="46" font-size="29" font-weight="bold">Mira   /   Les ouvertures devant le front</text>',
]
for x, label, vue in [
    (34, "C   /   Avant", ancien[90]),
    (394, "D   /   Après", nouveau[90]),
]:
    s.append(
        f'<text x="{x}" y="93" font-size="22" font-weight="bold">{label}</text><g shape-rendering="crispEdges" transform="translate({x} 117) scale(2)">{carte(vue)}</g>'
    )
for i, (c, t) in enumerate(
    [
        ("#ff5248", "Fond visible entre les pièces"),
        ("#147b79", "A3, grande mèche"),
        ("#de9a35", "Voile, mèche intérieure"),
        ("#183b43", "Autres pièces de la coiffure"),
        ("#d6b398", "Tête"),
    ]
):
    s.append(
        f'<rect x="775" y="{165+49*i}" width="22" height="22" fill="{c}"/><text x="811" y="{183+49*i}" font-size="20">{t}</text>'
    )
s.append(
    '<text x="775" y="485" font-size="21" font-weight="bold">Profil à 90°</text><text x="775" y="523" font-size="19">La couleur identifie la première</text><text x="775" y="552" font-size="19">surface rencontrée par le rayon</text><text x="775" y="581" font-size="19">depuis la caméra.</text></g></svg>'
)
(out / "frange-profil-d.svg").write_text("\n".join(s) + "\n", encoding="utf-8")

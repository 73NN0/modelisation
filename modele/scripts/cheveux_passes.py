#!/usr/bin/env python3
"""Deux contrôles que la silhouette ne donne pas : les NORMALES et la PROFONDEUR.

    import cheveux_passes as cp
    cp.passes(obj, dossier, prefixe)      écrit <prefixe>_normales_<vue>.png
                                          et    <prefixe>_profondeur_<vue>.png

Pourquoi ces deux-là. Nos contrôles comparent des MASQUES PLATS : un pourcentage
en trop, un pourcentage manquant. Deux formes très différentes peuvent donner le
même masque — c'est exactement l'échec de la coque, 0 % de défaut de silhouette
et structure fausse. L'idée vient de la planche trouvée par Louis
(sources/references-externes/planche-controles-vrm/, cases `shape` et `gap`) et
du propos de son auteur : donner au modèle une vision qui perçoive aussi la
profondeur, et pas seulement le contour.

- NORMALES en fausses couleurs : un pan plat devient une grande zone d'une seule
  teinte, une cassure une frontière nette. C'est le seul contrôle qui aurait
  montré d'un coup d'oeil les « grands pans plats » et les « murs droits » que
  Louis a dû repérer lui-même depuis l'essai 7.
- PROFONDEUR en fausses couleurs : un écart se situe, au lieu d'être résumé par
  un pourcentage.

Rastérisé en numpy plutôt que par Blender. Deux raisons : la passe reste
disponible même sans Blender (en machine virtuelle il refuse de démarrer, voir
AGENTS.md), et surtout le cadrage est reproduit à l'identique de
cheveux_rendu.py — caméra orthographique, même centre, même échelle, mêmes six
angles — donc les images se superposent pixel pour pixel avec la ligne couleur
de la planche. Un contrôle dont le cadrage diffère ne vaut rien.
"""
import math
import pathlib

import cv2
import numpy as np

from cheveux_crane import lire_glb

R = pathlib.Path(__file__).resolve().parent.parent.parent

# Repris tel quel de cheveux_rendu.py : tout écart de cadrage rendrait les
# passes incomparables à la ligne couleur.
RES = 600
ORTHO = .36
C = np.array([0, -.0156, 1.60])
# (nom, azimut, élévation). L'élévation n'existait pas : la vue du dessus a été
# ajoutée le 27 décembre, quand on s'est aperçu que le dépôt contenait un dessin
# de la coiffure vue de dessus (sources/astra/8-raie-dessus/) et qu'aucun
# contrôle ne la regardait. C'est pourtant l'angle où les sillons se jugent.
VUES = (("face", 0, 0), ("q", 38, 0), ("profil", 90, 0), ("dos", 180, 0),
        ("profil_d", -90, 0), ("arriere_d", -142, 0), ("dessus", 180, 88))


def lire_obj(chemin):
    """Sommets et triangles d'un OBJ écrit par nos scripts (quads ou triangles)."""
    V, F = [], []
    for l in pathlib.Path(chemin).read_text().splitlines():
        if l.startswith("v "):
            V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("f "):
            k = [int(p.split("/")[0]) - 1 for p in l.split()[1:]]
            for i in range(1, len(k) - 1):      # éventail : un quad donne deux triangles
                F.append((k[0], k[i], k[i + 1]))
    return np.array(V, float), np.array(F, int)


def camera(angle, elev=0):
    """Repère de la caméra : droite, haut, direction de vue. Calqué sur
    cheveux_rendu.py, où la caméra est posée en (pi/2 - elev, 0, r).

    À 88 degrés d'élévation on regarde presque à la verticale ; on évite 90
    pile, où le repère devient indéterminé."""
    r, e = math.radians(angle), math.radians(elev)
    droite = np.array([math.cos(r), math.sin(r), 0.])
    plat = np.array([-math.sin(r), math.cos(r), 0.])
    vue = plat * math.cos(e) - np.array([0., 0., 1.]) * math.sin(e)
    haut = np.cross(droite, vue)
    return droite, haut / np.linalg.norm(haut), vue / np.linalg.norm(vue)


def rasteriser(V, F, angle, elev=0):
    """Tampon de profondeur et carte de normales, par le peintre avec z-tampon.

    Rend (profondeur, normales, vu) : profondeur en mètres depuis le plan de la
    caméra, normales en repère caméra, vu = masque des pixels couverts."""
    droite, haut, vue = camera(angle, elev)
    P = V - C
    u = P @ droite
    v = P @ haut
    z = P @ vue
    s = RES / ORTHO
    X = RES / 2 + u * s
    Y = RES / 2 - v * s

    prof = np.full((RES, RES), np.inf)
    norm = np.zeros((RES, RES, 3))
    tri = V[F]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.maximum(ln, 1e-12)
    # normale orientée vers la caméra : les OBJ n'ont pas tous le même sens de faces
    n[(n @ vue) > 0] *= -1

    for t in range(len(F)):
        i0, i1, i2 = F[t]
        x0, x1, x2 = X[i0], X[i1], X[i2]
        y0, y1, y2 = Y[i0], Y[i1], Y[i2]
        xm, xM = int(max(0, math.floor(min(x0, x1, x2)))), int(min(RES - 1, math.ceil(max(x0, x1, x2))))
        ym, yM = int(max(0, math.floor(min(y0, y1, y2)))), int(min(RES - 1, math.ceil(max(y0, y1, y2))))
        if xm > xM or ym > yM:
            continue
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(d) < 1e-9:
            continue
        xx, yy = np.meshgrid(np.arange(xm, xM + 1), np.arange(ym, yM + 1))
        a = ((y1 - y2) * (xx - x2) + (x2 - x1) * (yy - y2)) / d
        b = ((y2 - y0) * (xx - x2) + (x0 - x2) * (yy - y2)) / d
        c = 1 - a - b
        dans = (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6)
        if not dans.any():
            continue
        zz = a * z[i0] + b * z[i1] + c * z[i2]
        sous = dans & (zz < prof[ym:yM + 1, xm:xM + 1])
        if not sous.any():
            continue
        bloc = prof[ym:yM + 1, xm:xM + 1]
        bloc[sous] = zz[sous]
        nb = norm[ym:yM + 1, xm:xM + 1]
        nb[sous] = n[t]
    vu = np.isfinite(prof)
    return prof, norm, vu


def image_normales(norm, vu, angle, elev=0):
    """Normales en fausses couleurs, dans le repère de la caméra.

    Une teinte = une orientation. Un pan plat ressort comme un aplat."""
    droite, haut, vue = camera(angle, elev)
    nx = norm @ droite
    ny = norm @ haut
    nz = -(norm @ vue)            # positif quand la face regarde la caméra
    im = np.stack([(nz + 1) / 2, (ny + 1) / 2, (nx + 1) / 2], -1)
    im = (np.clip(im, 0, 1) * 255).astype(np.uint8)
    im[~vu] = (246, 246, 246)
    return im


def image_profondeur(prof, vu):
    """Profondeur en fausses couleurs : proche = chaud, loin = froid."""
    im = np.full((RES, RES, 3), 246, np.uint8)
    if vu.any():
        z = prof[vu]
        a, b = np.percentile(z, 1), np.percentile(z, 99)
        t = np.clip((prof - a) / max(b - a, 1e-9), 0, 1)
        col = cv2.applyColorMap((t * 255).astype(np.uint8), cv2.COLORMAP_TURBO)
        im[vu] = col[vu]
    return im


def passes(objs, sortie, prefixe, glb=None, avec_tete=True):
    """Écrit les deux passes pour chaque vue. `objs` : liste de chemins OBJ."""
    V, F = [], []
    o = 0
    if avec_tete:
        glb = glb or str(R / "modele/mira.glb")
        v, f = lire_glb(glb, "Tete")
        V.append(v)
        F.append(f + o)
        o += len(v)
    for c in objs:
        v, f = lire_obj(c)
        V.append(v)
        F.append(f + o)
        o += len(v)
    V, F = np.vstack(V), np.vstack(F)
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    for nom, a, e in VUES:
        prof, norm, vu = rasteriser(V, F, a, e)
        cv2.imwrite(str(sortie / f"{prefixe}_normales_{nom}.png"), image_normales(norm, vu, a, e))
        cv2.imwrite(str(sortie / f"{prefixe}_profondeur_{nom}.png"), image_profondeur(prof, vu))
    return [n for n, _a, _e in VUES]


if __name__ == "__main__":
    import sys
    cibles = sys.argv[1:] or [str(pathlib.Path(__file__).parent / "cheveux_arriere.obj")]
    d = "/tmp/claude-1000/passes"
    print("vues écrites :", passes(cibles, d, "essai"), "dans", d)

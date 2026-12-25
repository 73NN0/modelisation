#!/usr/bin/env python3
"""Opérateur « extraction_surface » : d'un champ (métaballes, SDF) à un maillage.

    python3 atelier/operateurs/extraction.py [sortie.obj]

Idée reprise de TripoSG (triposg/inference_utils.py, licence MIT,
VAST-AI-Research) et réécrite ici sans PyTorch ni carte graphique :

1. évaluer le champ sur une grille grossière ;
2. ne garder que les cases où la surface passe (le champ change de signe) ;
3. les agrandir de deux cases de marge, puis réévaluer le champ en fin
   SEULEMENT dans ces cases ; ailleurs, le grossier agrandi suffit ;
4. marching cubes sur la grille fine.

Le gain vient de ce que la surface n'occupe qu'une fine pellicule du volume :
on ne paie le calcul fin que là. TripoSG s'en sert parce que chaque
évaluation passe par un réseau de neurones ; nous, parce qu'un champ de
métaballes avec beaucoup de boules coûte cher aussi.

Limite : un détail plus fin qu'une case de la grille grossière peut être
manqué en entier, avant même l'affinage. TripoSG a la même limite.

La démonstration construit une mèche liquide : des métaballes le long d'une
courbe, comme dans Mira-goutte.blend d'Astra (seuil 0,62).
"""
import sys

import numpy as np
from scipy import ndimage
from skimage import measure


def champ_metaballes(p, centres, rayons):
    """F(p) = somme des (1 - d²/R²)³ pour d < R, sinon 0 (noyau de Wyvill).

    Chaque boule n'agit que dans son rayon R : le champ reste local, ce qui
    garde une mèche fine au lieu d'une grosse goutte. p : (N, 3) points.
    Retourne (N,) valeurs. La surface est F = seuil.
    """
    f = np.zeros(len(p))
    for c, r in zip(centres, rayons):
        q = 1 - ((p - c) ** 2).sum(1) / (r * r)
        np.maximum(q, 0, out=q)
        f += q * q * q
    return f


def grille(bmin, bmax, n):
    axes = [np.linspace(bmin[i], bmax[i], n) for i in range(3)]
    return np.stack(np.meshgrid(*axes, indexing="ij"), -1)


def extraire(f, seuil, bmin, bmax, prof_grossiere=5, prof_fine=7):
    """Retourne (sommets, faces, nombre d'évaluations, nombre si tout dense)."""
    bmin, bmax = np.asarray(bmin, float), np.asarray(bmax, float)
    n = 2 ** prof_grossiere + 1
    g = f(grille(bmin, bmax, n).reshape(-1, 3)).reshape(n, n, n) - seuil
    evals = g.size
    for prof in range(prof_grossiere + 1, prof_fine + 1):
        m = 2 ** prof + 1
        # 2. cases traversées par la surface : un signe différent dans le voisinage 2x2x2
        signe = g > 0
        traverse = ndimage.maximum_filter(signe, size=2) != ndimage.minimum_filter(signe, size=2)
        # 3. deux cases de marge (une seule ratait une pointe fine, mesuré), puis résolution double
        bande = ndimage.binary_dilation(traverse, iterations=2)
        g = ndimage.zoom(g, (m - 1) / (n - 1) + 1e-9, order=1)[:m, :m, :m]
        bande = ndimage.zoom(bande.astype(np.uint8), (m - 1) / (n - 1) + 1e-9, order=0)[:m, :m, :m] > 0
        idx = np.argwhere(bande)
        pts = bmin + idx / (m - 1) * (bmax - bmin)
        g[tuple(idx.T)] = f(pts) - seuil
        evals += len(idx)
        n = m
    # 4. surface au niveau zéro ; le champ est positif dedans, d'où le signe
    v, faces, _, _ = measure.marching_cubes(g, 0.0)
    v = bmin + v / (n - 1) * (bmax - bmin)
    return v, faces, evals, n ** 3


def meche(n_boules=40):
    """Une mèche qui tombe et s'enroule, épaisse en haut, fine au bout."""
    t = np.linspace(0, 1, n_boules)
    centres = np.stack([.15 * np.sin(4 * t), -t, .1 * np.cos(4 * t) - .1], 1)
    rayons = .16 * (1 - .7 * t)
    return centres, rayons


def ecrire_obj(chemin, v, faces):
    with open(chemin, "w") as o:
        o.write("# extraction.py : mèche de métaballes\n")
        for p in v:
            o.write(f"v {p[0]:.5f} {p[1]:.5f} {p[2]:.5f}\n")
        for a, b, c in faces + 1:
            o.write(f"f {a} {b} {c}\n")


def main():
    centres, rayons = meche()
    f = lambda p: champ_metaballes(p, centres, rayons)
    v, faces, evals, dense = extraire(f, .62, (-.45, -1.25, -.55), (.45, .2, .35))
    print(f"{len(v)} sommets, {len(faces)} triangles")
    print(f"évaluations du champ : {evals} au lieu de {dense} ({100 * evals / dense:.1f} %)")
    if len(sys.argv) > 1:
        ecrire_obj(sys.argv[1], v, faces)
        print("écrit", sys.argv[1])


if __name__ == "__main__":
    main()

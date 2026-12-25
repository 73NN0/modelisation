"""Opérateur « rubans_bezier » : une mèche = un guide, et par station une largeur, une épaisseur.

Idée reprise de character-3d (references/hair.md : deux bords, bombé 4u(1-u), largeur, épaisseur et
torsion par point) et de Manaimovie (queue de 14 points guides, 159 sections). Réécrit ici.

    ruban(centres, demi_largeurs, demi_epaisseurs, vers_dehors, n_travers=7)
        -> (sommets, faces)

- centres : (N, 3) stations le long du guide, de la racine à la pointe ;
- demi_largeurs, demi_epaisseurs : (N,) ;
- vers_dehors : (N, 3) direction approximative « côté lumière » (hors de la tête). On en garde la
  partie perpendiculaire au guide : le repère est transporté sans retournement ;
- la section est bombée devant (1 - u²), presque plate derrière ;
- la racine reste ouverte (elle entre dans la sous-couche), la pointe converge en un seul sommet.

Les unités sont celles des centres (ici les pixels de la tête de Mira).
"""
import numpy as np


def _norm(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def reechantillonner(P, n):
    """n points régulièrement espacés le long de la polyligne P (longueur d'arc), colonnes en plus gardées"""
    P = np.asarray(P, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, :3], axis=0), axis=1))]
    q = np.linspace(0, L[-1], n)
    return np.stack([np.interp(q, L, P[:, i]) for i in range(P.shape[1])], 1)


def lisser(P, sigma=1.5):
    """lissage gaussien le long du guide ; les deux bouts restent en place"""
    P = np.asarray(P, float)
    k = np.arange(-int(3 * sigma), int(3 * sigma) + 1)
    w = np.exp(-k * k / (2 * sigma * sigma))
    w /= w.sum()
    Q = np.stack([np.convolve(np.pad(P[:, i], len(k) // 2, 'edge'), w, 'valid') for i in range(P.shape[1])], 1)
    Q[0], Q[-1] = P[0], P[-1]
    return Q


def reperes(C, dehors):
    """tangente T, largeur W, normale N à chaque station ; N suit « dehors », sans retournement"""
    T = _norm(np.gradient(C, axis=0))
    N = _norm(dehors - (dehors * T).sum(1, keepdims=True) * T)
    for i in range(1, len(N)):          # transport : jamais d'inversion brusque d'une station à l'autre
        if N[i] @ N[i - 1] < 0:
            N[i] = -N[i]
    W = _norm(np.cross(T, N))
    return T, W, N


def ruban(C, hw, ht, dehors, n_travers=7, dos=.35):
    C = np.asarray(C, float)
    T, W, N = reperes(C, np.asarray(dehors, float))
    u = np.cos(np.linspace(np.pi, 0, n_travers))         # plus serré sur les bords, où la forme tourne
    devant = [(a, 1 - a * a) for a in u]                  # bord gauche -> bord droit, bombé devant
    derriere = [(a, -dos * (1 - a * a)) for a in u[-2:0:-1]]
    sec = np.array(devant + derriere)                     # anneau fermé, sans doublon
    m = len(sec)
    V = []
    for c, w, n, a, e in zip(C[:-1], W[:-1], N[:-1], hw[:-1], ht[:-1]):
        V.extend(c + sec[:, :1] * a * w + sec[:, 1:] * e * n)
    V.append(C[-1])                                        # la pointe : un seul sommet
    V = np.array(V)
    F = []
    rangs = len(C) - 1
    for i in range(rangs - 1):
        for j in range(m):
            k = (j + 1) % m
            F.append((i * m + j, i * m + k, (i + 1) * m + k, (i + 1) * m + j))
    p = len(V) - 1
    F += [((rangs - 1) * m + j, (rangs - 1) * m + (j + 1) % m, p) for j in range(m)]
    return V, F

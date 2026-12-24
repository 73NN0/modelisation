"""Contrôle : la coque et la tête V21 rendues dans les quatre vues de la planche, comparées au dessin.

On compare ce qui SE VOIT : un pixel compte comme cheveux si la coque y est devant la tête.
Rouge = coque en trop (le dessin montre de la peau ou du fond), bleu = cheveux dessinés non couverts,
jaune = cheveux dessinés devant le visage, réservés à la frange (pièce suivante).
"""
import cv2
import numpy as np
from cheveux_releve import PL, masse, similitude, REP, AX, PX, AXQ, AXD, F2P, F2Q

COS, SIN = np.cos(np.radians(38)), np.sin(np.radians(38))


def vers_planche(vue, P):
    """points (x, d, Y) de la tête -> pixels de la rangée du haut, pour cette vue"""
    x, d, Y = P[..., 0], P[..., 1], P[..., 2]
    if vue == 'face':
        u, v = x + AX, Y
    elif vue == 'dos':
        s, t, _ = similitude(REP['face'])
        u, v = (s * AXD + t[0]) - x, Y
    elif vue == 'profil':
        u, v = d + PX, F2P(Y)
    else:  # trois quarts à 38 degrés, côté gauche de Mira vers nous
        u, v = x * COS + d * SIN + AXQ, F2Q(Y)
    s, t, _ = similitude(REP['face' if vue == 'dos' else vue])
    return np.stack([(u - t[0]) / s, (v - t[1]) / s], -1)


def profondeur(vue, P):
    """plus grand = plus près de l'observateur"""
    x, d = P[..., 0], P[..., 1]
    return {'face': -d, 'dos': d, 'profil': x, 'q': x * SIN - d * COS}[vue]


def rendu_visible(vue, objets, shape):
    """peintre : triangles du plus loin au plus près. objets = [(V, F, étiquette)]. Rend une carte d'étiquettes."""
    tri = []
    for V, F, lab in objets:
        q = vers_planche(vue, V)
        z = profondeur(vue, V)
        for f in F:
            f = list(f)
            for k in range(1, len(f) - 1):
                t = [f[0], f[k], f[k + 1]]
                tri.append((z[t].mean(), q[t], lab))
    tri.sort(key=lambda a: a[0])
    m = np.zeros(shape, np.uint8)
    for _, q, lab in tri:
        cv2.fillPoly(m, [np.round(q * 8).astype(np.int32)], int(lab), shift=3)
    return m


def planche_visible(objets, nom, vues=('face', 'q', 'profil', 'dos')):
    """compare les cheveux VISIBLES (devant la tête) aux cheveux du dessin, pixel à pixel"""
    from cheveux_releve import masques, cheveux_seuls
    d = cv2.imread(PL)[:445]
    _, peau, tout = masques(d)
    out, res = [], {}
    for v in vues:
        a, b = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320), 'dos': (1360, 1740)}[v]
        lab = rendu_visible(v, objets, d.shape[:2])
        ch = lab == 2
        ref = masse(v, 15)
        zone = np.zeros(ch.shape, bool)
        zone[:, a:b] = True
        zone &= ~cheveux_seuls_queue(v)
        # zone de la frange : cheveux dessinés devant le visage. La coque ne la vise pas : jugée à part.
        tete = rendu_visible(v, objets[:1], d.shape[:2]) == 1
        fr = tete & (np.arange(ch.shape[0])[:, None] > {'face': 150, 'q': 150, 'profil': 140, 'dos': 999}[v])
        trop = ch & ~ref & zone & (np.arange(ch.shape[0])[:, None] < 345)
        manque = ref & ~ch & zone & ~fr
        frange = ref & ~ch & zone & fr
        res[v] = (int(trop.sum()), int(manque.sum()), int(ref[zone].sum()), int(frange.sum()))
        o = d.copy()
        o[trop] = (o[trop] * .3 + np.array([0, 0, 255]) * .7).astype(np.uint8)     # coque en trop : rouge
        o[manque] = (o[manque] * .3 + np.array([255, 120, 0]) * .7).astype(np.uint8)  # dessin non couvert : bleu
        o[frange] = (o[frange] * .5 + np.array([0, 200, 255]) * .5).astype(np.uint8)  # frange à venir : jaune
        o = o[:, a:b]
        cv2.putText(o, f'{v}: trop {100*res[v][0]/res[v][2]:.0f}%  manque {100*res[v][1]/res[v][2]:.0f}%', (8, 438), 0, .55, (0, 0, 0), 2)
        out.append(o)
    cv2.imwrite(nom, np.hstack(out))
    return res


def cheveux_seuls_queue(vue):
    """la zone de la queue de cheval : on ne juge pas la coque dessus"""
    from cheveux_releve import QUEUE
    q = np.zeros((445, 1774), np.uint8)
    cv2.fillPoly(q, [np.array(QUEUE[vue])], 1)
    return q > 0

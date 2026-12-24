"""Coque des cheveux de Mira, construite d'après le relevé (cheveux_releve.py) : preuve de méthode.

Unités : pixels de la tête V21 (x depuis l'axe de face, d depuis l'axe de profil, Y de face).
Chaque colonne part du sommet et descend jusqu'à SON bord bas : le bord est donc une courbe lisse,
jamais un escalier (l'erreur des deux essais précédents venait d'une découpe ligne par ligne).
"""
import numpy as np
from cheveux_crane import lire_glb, coupe, rayon, S_
from cheveux_releve import etendues, recale, similitude, REP, AXD

N_AV = 2.4       # forme des coupes devant : 2 = ellipse, plus grand = plus carré
N_AR = 4.0       # derrière : le trois quarts du dessin demande un carré plus franc (6 colle, 4 est un compromis)
EP_AV = 18.0     # épaisseur maximale de la coque devant, en pixels (environ 1,5 cm)
JEU = 3.0        # écart minimal au crâne, en pixels (environ 2,5 mm)
NCOL, NLIG = 72, 36
YTOP = 455.      # sommet des cheveux, Y de face (dessin : 447 de face, 461 de profil)

# ---- bord bas, en fonction de l'angle (0 devant, 90 gauche de Mira, 180 derrière, 270 droite)
# relevé sur les masques (voir cheveux_releve.masse, bas de chaque colonne) et sur les repères du visage :
# devant, la coque s'arrête sous la frange ; à gauche elle contourne l'oreille, visible sur le dessin.
# Relevés du 24 décembre : devant (0 à 34 degrés), haut de la peau visible de face ; côté gauche (40 à 121),
# haut de la peau visible de profil, converti en angle par le crâne V21. De 74 à 92 degrés, le dessin montre
# une mèche devant l'oreille : elle sera une pièce à part, la coque s'arrête au-dessus. L'encoche suit le haut
# de l'oreille (627 px) au lieu d'un créneau rectangulaire (signalé par Louis).
BORD = [(0, 588), (15, 590), (22, 558), (27, 555), (34, 556), (44, 547), (50, 547), (56, 555), (61, 564),
        (66, 576), (70, 589), (74, 601), (80, 614), (86, 622), (92, 630), (98, 632), (104, 626), (111, 625),
        (116, 631), (121, 650), (126, 688), (132, 700), (140, 710), (150, 718), (180, 734), (210, 716), (240, 706),
        (270, 726), (300, 700), (330, 625), (345, 598), (360, 588)]


def bord(theta):
    a, y = np.array(BORD, float).T
    return np.interp(np.asarray(theta) % 360, a, y)


def cibles(ys_haut=np.arange(64, 346, 4.)):
    """rayons visés par hauteur : côtés (face et dos moyennés), avant et arrière (profil)"""
    F = etendues('face', ys_haut, 15)
    D = etendues('dos', ys_haut, 15)
    P = etendues('profil', ys_haut, 5)  # le haut du crâne est fin de profil : petite ouverture
    s = similitude(REP['face'])[0]
    rows = []
    for y, f, dd, p in zip(ys_haut, F, D, P):
        _, Y = recale('face', 0, y)
        g = np.nanmean([recale('face', f[1], y)[0], (AXD - dd[0]) * s])     # gauche de Mira
        # droite de Mira : vue de dos seulement. De face, ce côté est élargi par les mèches balayées de la
        # frange, qui passent devant le visage : ce volume appartient à la frange, pas à la coque.
        # (Avant le 24 décembre : moyenne face et dos ; de dos, la coque débordait. Signalé par Louis.)
        dr = (dd[1] - AXD) * s if not np.isnan(dd[1]) else -recale('face', f[0], y)[0]
        av, Yp = recale('profil', p[0], y)
        ar, _ = recale('profil', p[1], y)
        rows.append((Y, g, dr, -av, ar, Yp))
    r = np.array(rows, float)
    # sommet : la queue de cheval cache le haut du crâne d'un côté ; on prend le côté visible des deux
    top = r[:, 0] < 505
    r[top, 1] = r[top, 2] = np.fmax(r[top, 1], r[top, 2])
    # sous la masse, seules restent des pointes : on garde la dernière mesure fiable
    r = r[r[:, 0] <= 712]
    # arrière, de profil : sous la queue de cheval, le dessin ne montre rien. La mesure tombait sur le bord
    # du polygone tracé pour retirer la queue, et la coque copiait ce trait droit (signalé par Louis).
    # Entre Y 560 et 700, on prend donc l'arrière du carré de Tripo (zone cachée, valeur [Inference]),
    # sans jamais rentrer en deçà de ce qui était mesuré.
    zone = (r[:, 0] >= 560) & (r[:, 0] <= 700)
    if zone.any():
        from cheveux_tripo import arriere_tripo
        t = arriere_tripo(r[zone, 0]) + 2
        # entrée et sortie en douceur sur 30 px, sinon un pli horizontal traverse le dos
        w = np.clip(np.minimum(r[zone, 0] - 560, 700 - r[zone, 0]) / 30, 0, 1)
        r[zone, 4] = r[zone, 4] + w * np.fmax(t - r[zone, 4], 0)
    # le profil a ses propres hauteurs : on remet avant et arrière sur la grille de face
    ok = ~np.isnan(r[:, 3])
    r[:, 3] = np.interp(r[:, 0], r[ok, 5], r[ok, 3], left=0, right=np.nan)
    r[:, 4] = np.interp(r[:, 0], r[ok, 5], r[ok, 4], left=0, right=np.nan)
    return r[:, :5]


def construire(glb):
    V, T = lire_glb(glb, 'Tete')
    C = cibles()
    Yc = C[:, 0]

    def interp(col, Y):
        ok = ~np.isnan(C[:, col])
        return np.interp(Y, Yc[ok], C[ok, col], left=0)

    th = np.arange(NCOL) * 360 / NCOL
    coupes = {}
    pts = np.zeros((NLIG + 1, NCOL, 3))
    for j, t in enumerate(th):
        a = np.radians(t)
        sx, cy = np.sin(a), -np.cos(a)  # direction (x, d) ; d négatif = devant
        yb = float(bord(t))
        for i in range(NLIG + 1):
            Y = YTOP + (yb - YTOP) * (i / NLIG)
            ax = interp(1 if sx >= 0 else 2, Y)
            # devant : sous le haut du front, la coque reste au contact du crâne (la frange viendra par-dessus)
            if cy >= 0:
                b = interp(4, Y)
            else:
                # devant, le profil dessiné inclut la frange qui avance au-dessus des yeux : la coque reste
                # à au plus EP_AV du crâne, la frange sera une pièce à part
                Yk = round(Y)
                if Yk not in coupes:
                    coupes[Yk] = coupe(V, T, Yk)
                cf = rayon(coupes[Yk], 0) if len(coupes[Yk]) else np.nan
                cap = interp(3, Y) if np.isnan(cf) else min(interp(3, Y), cf + EP_AV)
                # au-dessus du front, le volume dessiné est gardé ; on passe au plafond entre 535 et 575
                w = np.clip((Y - 535) / 40, 0, 1)
                b = interp(3, Y) * (1 - w) + cap * w
            n = N_AR if cy >= 0 else N_AV
            r = 1 / (((abs(sx) / max(ax, 1e-3)) ** n + (abs(cy) / max(b, 1e-3)) ** n) ** (1 / n))
            Yk = round(Y)
            if Yk not in coupes:
                coupes[Yk] = coupe(V, T, Yk)
            if len(coupes[Yk]):
                rc = rayon(coupes[Yk], t)
                if not np.isnan(rc):
                    r = max(r, rc + JEU)
            pts[i, j] = (r * sx, r * cy, Y)
    pts[0] = (0, 0, YTOP)  # sommet : un seul point
    # lissage du rayon autour de la tête et le long des colonnes, puis on revérifie l'écart au crâne
    from scipy.ndimage import gaussian_filter1d
    R = np.hypot(pts[1:, :, 0], pts[1:, :, 1])
    R = gaussian_filter1d(gaussian_filter1d(R, 1.5, axis=1, mode='wrap'), 1.0, axis=0, mode='nearest')
    for i in range(1, NLIG + 1):
        for j, t in enumerate(th):
            Yk = round(pts[i, j, 2])
            if Yk not in coupes:
                coupes[Yk] = coupe(V, T, Yk)
            rc = rayon(coupes[Yk], t) if len(coupes[Yk]) else np.nan
            r = R[i - 1, j]
            if not np.isnan(rc):
                # devant (moins de 60 degrés de l'axe), le bord vient se poser sur le crâne : naissance
                # des cheveux. Sur les côtés et derrière, le carré garde son épaisseur jusqu'en bas.
                # côté gauche (barrette), les cheveux sont plaqués jusqu'à l'oreille : pose jusqu'à 80 degrés
                lim = 80 if t < 180 else 60
                av = np.clip((lim - min(t, 360 - t)) / 20, 0, 1)
                q = np.clip((i / NLIG - .7) / .3, 0, 1)
                w = av * q * q * (3 - 2 * q)
                r = max(r * (1 - w) + (rc + JEU) * w, rc + JEU)
            a = np.radians(t)
            pts[i, j, :2] = (r * np.sin(a), -r * np.cos(a))
    return pts


def maillage(pts):
    """sommet unique + quads ; bord bas ouvert"""
    n, m, _ = pts.shape
    V = [pts[0, 0]]
    idx = np.zeros((n, m), int)
    for i in range(1, n):
        for j in range(m):
            idx[i, j] = len(V)
            V.append(pts[i, j])
    F = [(0, idx[1, (j + 1) % m], idx[1, j]) for j in range(m)]
    for i in range(1, n - 1):
        for j in range(m):
            k = (j + 1) % m
            F.append((idx[i, j], idx[i, k], idx[i + 1, k], idx[i + 1, j]))
    return np.array(V), F


def metres(P):
    P = np.asarray(P, float)
    return np.stack([P[..., 0] * S_, P[..., 1] * S_ - .0156, 1.502 + (763 - P[..., 2]) * S_], -1)

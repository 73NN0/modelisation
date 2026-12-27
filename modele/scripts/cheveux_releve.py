"""Relevé du contour des cheveux sur la rangée du haut de la planche de tête.

Tout est en pixels de la planche, puis recalé dans la convention de la tête V21 :
x et d en pixels de la rangée du bas depuis l'axe (face AX=244.5, profil PX=1086), Y en Y de face (rangée du bas).
"""
import cv2
import json
import pathlib
import numpy as np

# Chemin absolu, déduit de l'emplacement de ce fichier : la planche était
# désignée par 'sources/Planche-tete-Mira.png', qui n'existe plus depuis le
# rangement du 25 décembre, et qui ne se résolvait de toute façon que depuis la
# racine du dépôt. Toute fonction appelée depuis modele/scripts échouait.
PL = str(pathlib.Path(__file__).resolve().parent.parent.parent / 'sources/dessins/planche-tete.png')
AX, PX, AXQ = 244.5, 1086, 656.8


def _lin(a, b):
    """interpolation linéaire PROLONGÉE aux deux bouts (np.interp, lui, bloque : le haut des cheveux,
    au-dessus du crâne, se retrouvait tassé sur Y = 487 ; c'était une erreur de la première version)"""
    a, b = np.array(a, float), np.array(b, float)

    def f(Y):
        Y = np.asarray(Y, float)
        r = np.interp(Y, a, b)
        r = np.where(Y < a[0], b[0] + (Y - a[0]) * (b[1] - b[0]) / (a[1] - a[0]), r)
        return np.where(Y > a[-1], b[-1] + (Y - a[-1]) * (b[-1] - b[-2]) / (a[-1] - a[-2]), r)
    return f


# hauteurs de la rangée du bas : profil et trois quarts -> face, comme sections.py (p2f, q2f)
P2F = _lin([489, 643, 757, 830], [487, 650, 763, 836])
Q2F = _lin([490, 642, 759, 830], [487, 650, 763, 834])
F2P = _lin([487, 650, 763, 836], [489, 643, 757, 830])
F2Q = _lin([487, 650, 763, 834], [490, 642, 759, 830])

# ---- repères relevés à la loupe (x3, grille de 10 px), rangée du haut -> rangée du bas
REP = {
    'face': [((201.2, 260.1), (197.3, 651.4)), ((287.8, 256.9), (291.0, 649.2)),  # iris (calculés)
             ((245, 352), (245, 758)), ((306, 300), (306, 714))],                  # menton, joue droite de l'image
    'profil': [((1013, 247), (1009, 644)), ((967, 281), (946, 681)),                # iris, bout du nez
               ((1000, 349), (1000, 755)), ((1112, 230), (1110, 619))],            # menton, haut de l'oreille
    'q': [((646.8, 250.4), (645.0, 643.1)), ((576.9, 259.4), (572.5, 654.1)),       # iris proche, lointain
          ((605, 355), (610, 758)), ((603, 314), (610, 717))],                       # menton, bouche
}


def similitude(paires):
    """meilleure échelle s et translation t (même s en x et y) : bas = s*haut + t, moindres carrés"""
    a = np.array([p for p, _ in paires], float)
    b = np.array([q for _, q in paires], float)
    ma, mb = a.mean(0), b.mean(0)
    s = ((a - ma) * (b - mb)).sum() / ((a - ma) ** 2).sum()
    t = mb - s * ma
    return s, t, np.linalg.norm(a * s + t - b, axis=1)


def masques(d):
    f = d.astype(int)
    fond = np.abs(f - [232, 244, 253]).max(2) < 22
    # peau claire et peau dans l'ombre (sous la mâchoire, cou)
    peau = ((np.linalg.norm(f - [197, 227, 148], axis=2) < 45) | (np.linalg.norm(f - [136, 164, 72], axis=2) < 26)).astype(np.uint8)
    # la peau qui compte est celle reliée au visage : on retire les reflets isolés dans la queue
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(peau, cv2.MORPH_OPEN, np.ones((3, 3))))
    peau = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 3000])
    tout = cv2.morphologyEx((~fond).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))) > 0
    # bouche les trous (reflets blancs dans les cheveux)
    h, w = tout.shape
    rem = np.zeros((h + 2, w + 2), np.uint8)
    inv = (~tout).astype(np.uint8)
    cv2.floodFill(inv, rem, (0, 0), 0)
    tout = tout | (inv > 0)
    return fond, peau, tout


# ---- la queue de cheval, à retirer : polygones tracés à la main sur la planche (rangée du haut)
QUEUE = {
    'face': [(238, 0), (236, 50), (250, 85), (285, 97), (330, 105), (350, 140), (356, 200), (358, 250),
             (356, 290), (350, 320), (340, 445), (470, 445), (470, 0)],
    'q': [(680, 0), (690, 60), (715, 90), (740, 97), (770, 105), (790, 130), (797, 180), (800, 250),
          (795, 300), (790, 445), (890, 445), (890, 0)],
    'profil': [(1110, 0), (1118, 70), (1140, 95), (1175, 108), (1195, 130), (1200, 170), (1203, 230),
               (1200, 280), (1195, 320), (1190, 445), (1320, 445), (1320, 0)],
    'dos': [(1360, 0), (1360, 445), (1430, 445), (1440, 330), (1438, 260), (1440, 200), (1450, 160),
            (1470, 125), (1500, 100), (1540, 90), (1575, 80), (1580, 0)],
}
YEUX = {'face': [(201, 260, 26, 15), (288, 257, 26, 15)], 'q': [(647, 250, 30, 15), (577, 259, 14, 13)],
        'profil': [(1013, 247, 16, 15)]}
VUE = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320), 'dos': (1360, 1740)}


AXD = 1564  # vue de dos : milieu du cou, mesuré sur la rangée du haut


def AXD_s(u):
    # vue de dos : on garde l'échelle de la face ; gauche de l'image = gauche de Mira, donc x = axe - u
    s, t, _ = similitude(REP['face'])
    return (s * AXD + t[0]) - u


def recale(vue, x, y):
    """pixel de la rangée du haut -> (u, Y) : u en pixels de la rangée du bas depuis l'axe, Y de face"""
    s, t, _ = similitude(REP['face' if vue == 'dos' else vue])
    u = s * np.asarray(x, float) + t[0]
    Y = s * np.asarray(y, float) + t[1]
    # la rangée du bas a ses propres petits décalages de hauteur entre vues : on revient au Y de face
    if vue == 'profil':
        return u - PX, P2F(Y)
    if vue == 'q':
        return u - AXQ, Q2F(Y)
    if vue == 'dos':
        return AXD_s(u), Y
    return u - AX, Y


def cheveux_seuls(vue, d=None):
    """masque des cheveux de la vue, queue de cheval retirée, peau retirée"""
    d = cv2.imread(PL)[:445] if d is None else d
    _, peau, tout = masques(d)
    a, b = VUE[vue]
    q = np.zeros(tout.shape, np.uint8)
    cv2.fillPoly(q, [np.array(QUEUE[vue])], 1)
    m = tout & (q == 0) & ~peau
    # les yeux ne sont ni de la peau ni du fond : on les retire à la main (ellipses relevées à la loupe)
    for (cx, cy, rx, ry) in YEUX.get(vue, []):
        e = np.zeros(m.shape, np.uint8)
        cv2.ellipse(e, (cx, cy), (rx, ry), 0, 0, 360, 1, -1)
        m &= e == 0
    m[:, :a] = False
    m[:, b:] = False
    return m


def masse(vue, k=11):
    """la masse sans les mèches fines : ouverture morphologique (k pixels) qui efface ce qui est plus étroit"""
    m = cheveux_seuls(vue).astype(np.uint8)
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, e) > 0


def etendues(vue, ys, k=0):
    """pour chaque ligne y : bord gauche et bord droit des cheveux (pixels du haut), NaN si rien.
    k > 0 : mesure sur la masse, mèches fines effacées"""
    m = masse(vue, k) if k else cheveux_seuls(vue)
    out = []
    for y in ys:
        q = np.where(m[int(y)])[0]
        out.append((q[0], q[-1]) if len(q) else (np.nan, np.nan))
    return np.array(out, float)

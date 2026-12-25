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
    """tampon de profondeur, pixel par pixel. objets = [(V, F, étiquette)]. Rend une carte d'étiquettes.

    Avant le 25 décembre : algorithme du peintre, triangles triés par profondeur MOYENNE. Deux surfaces
    proches (une couche fine sur la peau, des mèches qui se croisent) s'intercalaient au hasard : la peau
    perçait en pointillés (signalé par Astra, vu sur l'essai de mèches 2). Ici, chaque pixel garde la
    surface la plus proche, interpolée à l'intérieur du triangle."""
    H, W = shape
    zbuf = np.full(shape, -np.inf)
    m = np.zeros(shape, np.uint8)
    for V, F, lab in objets:
        q = vers_planche(vue, V)
        z = profondeur(vue, V)
        T = np.array([[f[0], f[k], f[k + 1]] for f in F for k in range(1, len(f) - 1)])
        if len(T) == 0:
            continue
        P, Z = q[T], z[T]
        lo = np.floor(P.min(1)).astype(int)
        hi = np.ceil(P.max(1)).astype(int)
        for (a, b, c), (za, zb, zc), (x0, y0), (x1, y1) in zip(P, Z, lo, hi):
            x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W - 1), min(y1, H - 1)
            if x0 > x1 or y0 > y1:
                continue
            den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(den) < 1e-9:
                continue
            X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
            l1 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / den
            l2 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / den
            l3 = 1 - l1 - l2
            ok = (l1 >= 0) & (l2 >= 0) & (l3 >= 0)
            if not ok.any():
                continue
            zz = l1 * za + l2 * zb + l3 * zc
            sub = zbuf[y0:y1 + 1, x0:x1 + 1]
            mieux = ok & (zz > sub)
            sub[mieux] = zz[mieux]
            m[y0:y1 + 1, x0:x1 + 1][mieux] = lab
    return m


def planche_visible(objets, nom, vues=('face', 'q', 'profil', 'dos')):
    """compare les cheveux VISIBLES (devant la tête) aux cheveux du dessin, pixel à pixel"""
    from cheveux_releve import masques, cheveux_seuls
    d = cv2.imread(PL)[:445]
    _, peau, tout = masques(d)
    out, res = [], {}
    DEFAUTS.clear()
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
        DEFAUTS.extend(taches(v, trop, 'en trop') + taches(v, manque, 'non couvert'))
        o = d.copy()
        o[trop] = (o[trop] * .3 + np.array([0, 0, 255]) * .7).astype(np.uint8)     # coque en trop : rouge
        o[manque] = (o[manque] * .3 + np.array([255, 120, 0]) * .7).astype(np.uint8)  # dessin non couvert : bleu
        o[frange] = (o[frange] * .5 + np.array([0, 200, 255]) * .5).astype(np.uint8)  # frange à venir : jaune
        o = o[:, a:b]
        for k, t in enumerate(x for x in DEFAUTS if x['vue'] == v):
            cv2.rectangle(o, (t['x0'] - a, t['y0']), (t['x1'] - a, t['y1']), (0, 0, 0), 1)
            cv2.putText(o, t['id'], (t['x0'] - a, max(12, t['y0'] - 3)), 0, .45, (0, 0, 0), 1)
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


# ---- Défauts locaux. Un pourcentage par vue cache les défauts : 1 % de la vue peut être un bord bien visible.
# Louis en a vu quatre ainsi le 24 décembre (dos trop large, arrière droit, encoche de l'oreille, front
# au-dessus de la barrette). On liste donc chaque tache d'erreur, avec sa place, pour qu'un agent la voie
# et la corrige lui-même, ou la classe.
DEFAUTS = []
SEUIL = 80        # pixels de planche : au-dessous, on ne signale pas
EPAISSEUR = 4     # une tache plus fine que ça n'est qu'un liseré de bord


def taches(vue, masque, genre):
    m = cv2.morphologyEx(masque.astype(np.uint8), cv2.MORPH_OPEN, np.ones((EPAISSEUR, EPAISSEUR), np.uint8))
    n, lab, st, ce = cv2.connectedComponentsWithStats(m)
    out = []
    for i in range(1, n):
        if st[i, 4] < SEUIL:
            continue
        x, y, w, h, aire = st[i]
        out.append(dict(vue=vue, genre=genre, aire=int(aire), cx=int(ce[i][0]), cy=int(ce[i][1]),
                        x0=int(x), y0=int(y), x1=int(x + w), y1=int(y + h)))
    out.sort(key=lambda t: -t['aire'])
    for k, t in enumerate(out):
        t['id'] = f"{vue[0].upper()}{'+' if genre == 'en trop' else '-'}{k + 1}"
    return out


# Zones réservées à d'autres pièces, tracées à la main sur la planche (rangée du haut). Un défaut dont le
# centre y tombe n'est pas caché : il est CLASSÉ, et reste listé. Le reste est à corriger.
RESERVE = {
    'frange (étape suivante)': {
        'face': [(60, 90), (245, 60), (252, 200), (232, 345), (60, 345)],
        'q': [(470, 120), (600, 60), (645, 210), (600, 345), (470, 345)],
        'profil': [(900, 110), (1000, 110), (1012, 345), (900, 345)]},
    'pointes (étape des mèches)': {v: [(a, 296), (b, 296), (b, 345), (a, 345)] for v, (a, b) in
                                   {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320), 'dos': (1360, 1740)}.items()},
}


# Contradictions du dessin, classées à la main, chacune avec sa raison. Un agent ne doit en ajouter une
# qu'après avoir vérifié que deux vues du dessin se contredisent vraiment ; il l'écrit aussi dans sa note.
CONTRADICTIONS = [
    ('q', [(700, 290), (750, 290), (750, 335), (700, 335)],
     "contradiction du dessin : derrière l'oreille, le profil montre la masse jusqu'à Y 734, le trois quarts l'arrête vers 695"),
]


def classe(t):
    from cheveux_releve import QUEUE
    for v, poly, raison in CONTRADICTIONS:
        if t['vue'] == v and cv2.pointPolygonTest(np.array(poly, np.int32), (t['cx'], t['cy']), False) >= 0:
            return raison
    # une coque EN TROP ne s'excuse jamais par une pièce à venir : seules la queue et la frange la couvrent
    for nom, zones in RESERVE.items():
        if t['genre'] == 'en trop' and not nom.startswith('frange'):
            continue
        if t['vue'] in zones and cv2.pointPolygonTest(np.array(zones[t['vue']], np.int32), (t['cx'], t['cy']), False) >= 0:
            return nom
    # au contact du polygone de la queue : la mesure y est incertaine (zone cachée)
    q = np.zeros((445, 1774), np.uint8)
    cv2.fillPoly(q, [np.array(QUEUE[t['vue']])], 1)
    q = cv2.dilate(q, np.ones((13, 13), np.uint8))
    if q[t['y0']:t['y1'] + 1, t['x0']:t['x1'] + 1].any():
        return 'bord de la queue (zone cachée)'
    return ''


def rapport(fichier='cheveux-defauts.txt'):
    """la liste des défauts, du plus grand au plus petit, à lire avant toute correction"""
    L = sorted(DEFAUTS, key=lambda t: -t['aire'])
    for t in L:
        t['classe'] = classe(t)
    s = ['# Défauts de la coque, du plus grand au plus petit (pixels de la planche)',
         '# + = coque en trop, - = dessin non couvert. Ni la frange ni la queue ne sont jugées ici.',
         '# Pour chacun : le corriger, OU le classer « contradiction du dessin » ou « zone cachée », par écrit.']
    for titre, garde in (('À CORRIGER', lambda t: not t['classe']), ('CLASSÉS', lambda t: t['classe'])):
        s.append(f'\n## {titre}')
        for t in filter(garde, L):
            s.append(f"{t['id']:5} {t['vue']:7} {t['genre']:12} aire {t['aire']:5}  centre ({t['cx']}, {t['cy']})"
                     f"  boîte {t['x0']},{t['y0']} -> {t['x1']},{t['y1']}  {t['classe']}")
    open(fichier, 'w').write('\n'.join(s) + '\n')
    return L

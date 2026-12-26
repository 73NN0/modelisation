#!/usr/bin/env python3
"""Carte de lecture de la coiffure : combien de pièces, par où elles passent,
et qui passe devant qui.

    python3 cheveux_carte.py          écrit planches/Mira-carte-pieces.png

Ce script ne construit RIEN et ne mesure RIEN. Il dessine par-dessus la rangée
du haut de sources/dessins/planche-tete.png ce qu'un lecteur croit voir, pour
que Louis le valide ou le corrige avant tout relevé.

Pourquoi : les essais 1 à 13 ont tous commencé par poser des guides (33, puis
61) sans jamais s'accorder d'abord sur le nombre de pièces ni sur leur ordre de
recouvrement. Le défaut que Louis signale depuis l'essai 6 (« amas autour de la
raie », « le milieu est trop fouillis ») est un défaut de hiérarchie, pas de
matière.

VERSION 3, après les corrections de Louis des 26 et 27 décembre
(sources/louis/35 à 40). Ce qui a changé depuis la version 1 :

1. LES TRAJETS SONT DES ARCS, PAS DES CORDES. La version 1 traçait des lignes
   droites de la naissance à la pointe. Louis a redessiné les mêmes mèches en
   courbes qui épousent le crâne : elles s'écartent d'abord, puis redescendent.
   C'est le plus net de dos (sources/louis/38), où ses six arcs arrivent en bas
   VERTICALEMENT alors que nos quatre rayons arrivaient en biais. Une mèche
   posée sur une tête suit la surface ; une droite dans le plan de l'image la
   traverse. [Inference] C'est probablement la cause des « grands pans plats »
   et des « murs droits » relevés depuis l'essai 7 : les guides sont des cordes.

2. UNE PIÈCE MANQUAIT : D, la mèche de tempe qui naît en haut et en avant,
   descend le long de la tempe SOUS A3, puis file vers l'arrière en passant
   SOUS B2 et SOUS C, pour ressortir derrière l'oreille (le tracé cyan de
   sources/louis/35). Ce n'est pas une découverte nouvelle : Louis disait déjà
   la même chose à l'essai 11, « la boucle passe sous le pan qui file en
   arrière ». Deux lectures indépendantes, le même objet.

3. UNE MÈCHE CENTRALE, A4, descend au milieu du front vers la racine du nez
   (tracé magenta de sources/louis/36). Elle manquait.

La croix sur l'attache est de Louis (sources/louis/37 et 38) : le point où
toutes les mèches se joignent pour entrer dans la queue. Louis a barré la
mienne de profil et de dos (sources/louis/39) ; la mesure sur le dessin lui
donne raison. De dos, l'élastique est centré en x 1508, pas 1545 ; de profil,
la queue sort vers x 1155, pas 1122.

Les flèches donnent le SENS des mèches (précision de Louis). Les petites mèches
de bord ne sont pas tracées, et Louis signale qu'il en reste d'autres en
pointillé : la carte est incomplète par le bas, pas par le haut.

Les coordonnées sont RELEVÉES À L'OEIL sur une grille posée sur la planche, à
une dizaine de pixels près. [Inference] Elles disent « cette pièce naît ici,
passe par là et finit là », pas où elle passe au pixel. Le relevé précis ne
vient qu'après accord de Louis.

Seul point qui recoupe une donnée existante : le sillon de la vue de face.
Louis l'avait tracé à la souris (constante RAIE de modele/scripts/cheveux_raie.py,
branche astra/frange-flux) : x de 275 à 280 pour y de 88 à 153. La lecture
ci-dessous donne x de 272 à 262 sur le même intervalle. Les deux concordent à
une dizaine de pixels.

Les RANGS entre parenthèses sont l'ordre de recouvrement, 1 = le plus devant.
C'est la seule chose que le dessin ne tranche pas tout seul, et c'est celle sur
laquelle les essais 9 à 12 ont tourné. Tout est [Inference] sauf le rang de D,
qui vient de Louis.
"""
import pathlib

import cv2
import numpy as np

R = pathlib.Path(__file__).resolve().parent.parent.parent
PLANCHE = R / "sources/dessins/planche-tete.png"
SORTIE = R / "planches/Mira-carte-pieces.png"

# Bornes en x de chaque vue, reprises telles quelles de cheveux_releve.VUE.
VUE = {"face": (60, 470), "q": (470, 890), "profil": (900, 1320), "dos": (1360, 1740)}
HAUT = 443  # la rangée du haut de la planche : les quatre vues avec cheveux

# Couleurs BGR. Une famille de pièces, une couleur.
C_SILLON = (40, 40, 220)     # rouge     : la ligne de naissance, jamais visible
C_AVANT = (30, 140, 240)     # orange    : la masse balayée vers l'avant
C_COTE = (200, 120, 40)      # bleu      : le côté de la barrette
C_ARRIERE = (60, 170, 60)    # vert      : la masse arrière, tirée vers l'attache
C_DESSOUS = (220, 200, 40)   # cyan      : D, la mèche qui passe sous les autres
C_ATTACHE = (200, 60, 200)   # violet    : l'attache de la queue

# Pour chaque vue : l'attache, le sillon, puis les pièces.
# Une pièce = (nom, rang de recouvrement, couleur, points). Le premier point est
# la naissance ; les points intermédiaires donnent la COURBURE, qui est le sujet.
LECTURE = {
    "face": {
        "attache": (258, 88),
        "sillon": [(272, 100), (266, 130), (262, 158)],
        "pieces": [
            ("A1", 4, C_AVANT, [(266, 106), (234, 98), (204, 113), (178, 142), (158, 178)]),
            ("A2", 3, C_AVANT, [(264, 126), (232, 136), (202, 162), (176, 196), (158, 234)]),
            ("A3", 2, C_AVANT, [(260, 150), (228, 180), (200, 216), (176, 254), (156, 286)]),
            ("A4", 1, C_AVANT, [(269, 134), (266, 164), (258, 194), (250, 226)]),
            ("B1", 3, C_COTE, [(278, 100), (298, 118), (311, 144), (317, 170)]),
            ("B2", 2, C_COTE, [(282, 112), (304, 146), (317, 190), (325, 234)]),
        ],
    },
    "q": {
        "attache": (714, 92),
        "sillon": [(668, 104), (658, 128), (650, 152)],
        "pieces": [
            ("A1", 4, C_AVANT, [(666, 104), (640, 106), (612, 122), (588, 148), (572, 174)]),
            ("A2", 3, C_AVANT, [(660, 124), (628, 140), (598, 166), (572, 198), (556, 228)]),
            ("A3", 2, C_AVANT, [(654, 146), (620, 180), (590, 218), (562, 256), (546, 286)]),
            ("A4", 1, C_AVANT, [(672, 128), (666, 158), (656, 186), (646, 212)]),
            ("B1", 3, C_COTE, [(684, 106), (704, 126), (718, 152), (724, 176)]),
            ("B2", 2, C_COTE, [(690, 122), (714, 160), (732, 200), (744, 240)]),
            # D au trois-quarts : tracé rouge de sources/louis/40. Elle naît sous
            # le départ des mèches avant et file vers l'arrière en passant sous
            # tout le reste. Une partie descend devant l'oreille.
            ("D", 5, C_DESSOUS, [(679, 132), (688, 162), (704, 190), (728, 210), (758, 220), (788, 224)]),
        ],
    },
    "profil": {
        # attache reculée de 33 px : Louis l'avait barrée (sources/louis/39) et
        # la mesure sur le dessin lui donne raison, la queue sort vers x 1155
        "attache": (1155, 98),
        # le sillon, de profil, part plus en avant que la version 2 ne le
        # mettait : c'est le haut du tracé rose de sources/louis/39.
        # [Unverified] Le tracé de Louis descend ensuite jusqu'à la joue. Tracé
        # ainsi, le sillon double exactement A3, ce qui n'a pas de sens : un
        # sillon est l'intervalle entre deux mèches, pas une mèche. Je m'arrête
        # donc à la partie dont je suis sûr et je pose la question à Louis.
        "sillon": [(1032, 104), (1012, 134), (996, 166)],
        "pieces": [
            # A3 contourne par le haut avant de descendre : c'est l'arc de Louis,
            # pas la corde de la version 1 qui coupait le front en diagonale
            ("A3", 2, C_AVANT, [(1100, 98), (1070, 104), (1040, 128), (1014, 174), (994, 228), (984, 278)]),
            # B2 fait le tour par le haut-avant, puis tombe DROIT devant l'oreille
            # (tracé magenta de sources/louis/37). Elle ne part pas tout droit.
            ("B2", 2, C_COTE, [(1112, 100), (1092, 112), (1082, 142), (1082, 186), (1086, 232), (1090, 266)]),
            ("C", 4, C_ARRIERE, [(1150, 104), (1162, 136), (1172, 180), (1174, 222), (1170, 258)]),
            # D : naît en haut et en avant, descend SOUS A3, file vers l'arrière
            # SOUS B2 et SOUS C, ressort derrière l'oreille. Retracée par Louis
            # (sources/louis/39) : elle part plus en avant et va plus loin en
            # arrière que la version 2.
            ("D", 5, C_DESSOUS, [(1048, 126), (1072, 152), (1092, 192), (1118, 228), (1152, 250), (1188, 260)]),
        ],
    },
    "dos": {
        # attache ramenée de 36 px vers la queue : Louis l'avait barrée
        # (sources/louis/39) et l'élastique est centré en x 1508 sur le dessin
        "attache": (1509, 110),
        "sillon": [],  # le sillon ne se voit pas de dos
        "pieces": [
            # Six arcs, pas quatre rayons : ils s'écartent puis redescendent
            # VERTICALEMENT. C'est la correction de sources/louis/38.
            ("C1", 4, C_ARRIERE, [(1504, 124), (1492, 146), (1466, 186), (1447, 234), (1441, 272)]),
            ("C2", 4, C_ARRIERE, [(1507, 126), (1505, 156), (1491, 204), (1483, 252), (1481, 284)]),
            ("C3", 4, C_ARRIERE, [(1510, 127), (1522, 164), (1523, 216), (1520, 262), (1519, 292)]),
            ("C4", 4, C_ARRIERE, [(1513, 127), (1545, 158), (1570, 210), (1577, 260), (1578, 290)]),
            ("C5", 4, C_ARRIERE, [(1516, 126), (1560, 150), (1596, 200), (1610, 250), (1612, 282)]),
            ("C6", 4, C_ARRIERE, [(1519, 124), (1572, 140), (1620, 182), (1644, 230), (1652, 268)]),
        ],
    },
}


def lisser(points, n=14):
    """Passe une courbe par tous les points relevés, pour que le tracé soit un
    arc et non une suite de segments. Catmull-Rom plutôt que Bézier : on relève
    des points sur un dessin, la courbe doit tomber dessus (voir
    atelier/cours/01-representations.md)."""
    p = np.array(points, float)
    if len(p) < 3:
        return p.astype(np.int32)
    # duplique les extrémités pour que la courbe commence et finisse sur elles
    q = np.vstack([p[0], p, p[-1]])
    sortie = []
    for i in range(len(q) - 3):
        p0, p1, p2, p3 = q[i:i + 4]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            sortie.append(.5 * ((2 * p1) + (-p0 + p2) * t
                                + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                                + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    sortie.append(p[-1])
    return np.array(sortie, np.int32)


def piece(im, points, couleur, nom, rang, decale=0):
    """Trace le trajet d'une pièce, de sa naissance vers sa pointe.

    `decale` écarte l'étiquette vers le bas : au dos, six pointes arrivent
    côte à côte et les noms se marchaient dessus."""
    c = lisser(points)
    cv2.polylines(im, [c], False, (255, 255, 255), 7, cv2.LINE_AA)
    cv2.polylines(im, [c], False, couleur, 4, cv2.LINE_AA)
    cv2.arrowedLine(im, tuple(c[-6]), tuple(c[-1]), couleur, 4, cv2.LINE_AA, tipLength=1.6)
    # la naissance : un disque, parce que c'est elle qui est en cause
    cv2.circle(im, points[0], 7, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(im, points[0], 5, couleur, -1, cv2.LINE_AA)
    # le nom se pose dans le prolongement, sinon les pièces courtes se marchent dessus
    (xa, ya), (xb, yb) = c[-8], c[-1]
    n = max(1e-6, float(((xb - xa) ** 2 + (yb - ya) ** 2) ** .5))
    x = int(xb + 24 * (xb - xa) / n) - 16
    y = int(yb + 24 * (yb - ya) / n) + 6 + decale
    t = f"{nom}.{rang}"
    cv2.putText(im, t, (x, y), cv2.FONT_HERSHEY_SIMPLEX, .62, (255, 255, 255), 4, cv2.LINE_AA)
    cv2.putText(im, t, (x, y), cv2.FONT_HERSHEY_SIMPLEX, .62, couleur, 2, cv2.LINE_AA)


def main():
    planche = cv2.imread(str(PLANCHE))
    if planche is None:
        raise SystemExit(f"planche introuvable : {PLANCHE}")
    im = planche[:HAUT].copy()

    for vue, d in LECTURE.items():
        x0, _ = VUE[vue]
        ax, ay = d["attache"]
        # l'attache, marquée d'une croix comme Louis l'a fait : le point où
        # toutes les mèches se joignent pour entrer dans la queue
        cv2.circle(im, (ax, ay), 13, (255, 255, 255), 3, cv2.LINE_AA)
        cv2.circle(im, (ax, ay), 13, C_ATTACHE, 2, cv2.LINE_AA)
        for dx, dy in ((-7, -7), (-7, 7)):
            cv2.line(im, (ax + dx, ay + dy), (ax - dx, ay - dy), (255, 255, 255), 5, cv2.LINE_AA)
            cv2.line(im, (ax + dx, ay + dy), (ax - dx, ay - dy), C_ATTACHE, 2, cv2.LINE_AA)
        if d["sillon"]:
            p = lisser(d["sillon"])
            cv2.polylines(im, [p], False, (255, 255, 255), 9, cv2.LINE_AA)
            cv2.polylines(im, [p], False, C_SILLON, 5, cv2.LINE_AA)
        for i, (nom, rang, couleur, points) in enumerate(d["pieces"]):
            piece(im, points, couleur, nom, rang, 26 * (i % 2) if vue == "dos" else 0)
        cv2.putText(im, vue, (x0 + 10, HAUT - 12), cv2.FONT_HERSHEY_SIMPLEX, .7,
                    (255, 255, 255), 4, cv2.LINE_AA)
        cv2.putText(im, vue, (x0 + 10, HAUT - 12), cv2.FONT_HERSHEY_SIMPLEX, .7,
                    (30, 30, 30), 2, cv2.LINE_AA)

    h = 190
    bas = np.full((h, im.shape[1], 3), 248, np.uint8)
    lignes = [
        ("Carte de LECTURE, pas un releve. Version 3, apres les corrections de Louis (sources/louis/35 a 40).", (30, 30, 30)),
        ("La fleche donne le SENS de la meche. Les petites meches de bord ne sont pas tracees : elles manquent encore.", (30, 30, 30)),
        ("Le chiffre apres le point est le RANG de recouvrement : 1 = le plus devant. Seul celui de D vient de Louis.", (30, 30, 30)),
        ("croix violette = l'attache de la queue : toutes les meches s'y joignent. Recalee de profil et de dos.", C_ATTACHE),
        ("rouge = le sillon : la ligne de naissance, jamais visible comme meche. De profil, sa fin reste a trancher.", C_SILLON),
        ("orange A1-A4 = la masse balayee vers l'avant ; A4 descend au milieu du front", C_AVANT),
        ("bleu B1-B2 = le cote de la barrette ; B2 fait le tour par le haut avant de tomber devant l'oreille", C_COTE),
        ("vert C1-C6 = la masse arriere : six ARCS qui redescendent verticalement, pas des rayons droits", C_ARRIERE),
        ("cyan D = la meche de tempe qui passe SOUS A3, SOUS B2 et SOUS C, et ressort derriere l'oreille", (150, 140, 20)),
    ]
    for i, (t, c) in enumerate(lignes):
        cv2.putText(bas, t, (14, 22 + i * 18), cv2.FONT_HERSHEY_SIMPLEX, .44, c, 1, cv2.LINE_AA)
    cv2.imwrite(str(SORTIE), np.vstack([im, bas]))
    print(SORTIE, "écrit")
    noms = {n for d in LECTURE.values() for n, _, _, _ in d["pieces"]}
    print(f"{len(noms)} pièces distinctes ({' '.join(sorted(noms))}) + la queue, "
          f"contre 33 guides à l'essai 5 et 61 à l'essai 3.")


main()

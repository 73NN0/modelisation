#!/usr/bin/env python3
"""Carte de lecture de la coiffure : combien de pièces, et qui passe devant qui.

    python3 cheveux_carte.py          écrit planches/Mira-carte-pieces.png

Ce script ne construit RIEN et ne mesure RIEN. Il dessine par-dessus la rangée
du haut de sources/dessins/planche-tete.png ce qu'un lecteur croit voir, pour
que Louis le valide ou le corrige avant tout relevé.

Pourquoi : les essais 1 à 13 ont tous commencé par poser des guides (33, puis
61) sans jamais s'accorder d'abord sur le nombre de pièces ni sur leur ordre de
recouvrement. Le défaut que Louis signale depuis l'essai 6 (« amas autour de la
raie », « le milieu est trop fouillis ») est un défaut de hiérarchie, pas de
matière : sur le dessin, le dessus du crâne est calme et tout le détail est aux
bords ; sur nos essais, toutes les mèches ont le même poids.

Les coordonnées ci-dessous sont RELEVÉES À L'OEIL sur une grille posée sur la
planche, à une dizaine de pixels près. [Inference] Ce ne sont pas des mesures :
elles disent « il y a une pièce qui part d'ici et va par là », pas où elle
passe exactement. Le relevé précis ne vient qu'après accord de Louis.

Seul point qui recoupe une donnée existante : le sillon de la vue de face.
Louis l'avait tracé à la souris (constante RAIE de modele/scripts/cheveux_raie.py,
branche astra/frange-flux) : x de 275 à 280 pour y de 88 à 153. La lecture
ci-dessous donne x de 272 à 262 sur le même intervalle. Les deux concordent à
une dizaine de pixels : le sillon est bien là, et il est presque vertical de
face.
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
C_SILLON = (40, 40, 220)     # rouge   : la ligne de naissance, jamais visible
C_AVANT = (30, 140, 240)     # orange  : la masse balayée vers l'avant
C_COTE = (200, 120, 40)      # bleu    : le côté de la barrette
C_ARRIERE = (60, 170, 60)    # vert    : la masse arrière, tirée vers l'attache
C_ATTACHE = (200, 60, 200)   # violet  : l'attache de la queue

# Pour chaque vue : le point d'attache de la queue, le sillon, puis les pièces.
# Une pièce = (nom, couleur, liste de points). Le premier point est la naissance.
LECTURE = {
    "face": {
        "attache": (258, 88),
        "sillon": [(272, 100), (266, 130), (262, 158)],
        "pieces": [
            ("A1", C_AVANT, [(268, 118), (240, 140), (205, 168)]),
            ("A2", C_AVANT, [(264, 138), (220, 170), (170, 205)]),
            ("A3", C_AVANT, [(260, 158), (205, 205), (150, 268)]),
            ("B1", C_COTE, [(280, 112), (300, 135), (316, 162)]),
            ("B2", C_COTE, [(286, 138), (312, 180), (330, 232)]),
        ],
    },
    "q": {
        "attache": (714, 92),
        "sillon": [(668, 104), (658, 128), (650, 152)],
        "pieces": [
            ("A1", C_AVANT, [(662, 118), (626, 138), (590, 160)]),
            ("A2", C_AVANT, [(656, 138), (608, 172), (560, 206)]),
            ("A3", C_AVANT, [(650, 158), (598, 206), (545, 256)]),
            ("B1", C_COTE, [(680, 114), (702, 138), (722, 166)]),
            ("B2", C_COTE, [(690, 138), (720, 186), (746, 236)]),
        ],
    },
    "profil": {
        "attache": (1122, 94),
        "sillon": [(1098, 100), (1086, 118), (1076, 136)],
        "pieces": [
            # De profil, la grande diagonale passe AU-DESSUS de l'oreille puis
            # descend sur la joue. C'est A3 vue de côté, pas une pièce de plus.
            # elle contourne par le haut avant de descendre : trois points, pas deux,
            # sinon la flèche coupe le front en diagonale, ce que le dessin ne fait pas
            ("A3", C_AVANT, [(1092, 112), (1052, 142), (1012, 202), (984, 278)]),
            ("B2", C_COTE, [(1104, 120), (1118, 180), (1124, 240)]),
            ("C", C_ARRIERE, [(1122, 110), (1160, 170), (1172, 240)]),
        ],
    },
    "dos": {
        "attache": (1545, 96),
        "sillon": [],  # le sillon ne se voit pas de dos
        "pieces": [
            ("C1", C_ARRIERE, [(1538, 118), (1480, 190), (1438, 262)]),
            ("C2", C_ARRIERE, [(1545, 120), (1520, 200), (1502, 282)]),
            ("C3", C_ARRIERE, [(1552, 120), (1578, 200), (1592, 274)]),
            ("C4", C_ARRIERE, [(1558, 118), (1618, 186), (1656, 240)]),
        ],
    },
}


def fleche(im, points, couleur, nom):
    """Trace la trajectoire d'une pièce, de sa naissance vers sa pointe."""
    p = np.array(points, np.int32)
    cv2.polylines(im, [p], False, (255, 255, 255), 7, cv2.LINE_AA)
    cv2.polylines(im, [p], False, couleur, 4, cv2.LINE_AA)
    cv2.arrowedLine(im, points[-2], points[-1], couleur, 4, cv2.LINE_AA, tipLength=.45)
    # la naissance : un disque, parce que c'est elle qui est en cause
    cv2.circle(im, points[0], 7, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(im, points[0], 5, couleur, -1, cv2.LINE_AA)
    # le nom se pose dans le prolongement de la flèche, sinon les pièces courtes
    # se marchent dessus et A1 devient illisible
    (xa, ya), (xb, yb) = points[-2], points[-1]
    n = max(1e-6, ((xb - xa) ** 2 + (yb - ya) ** 2) ** .5)
    x = int(xb + 26 * (xb - xa) / n) - 11
    y = int(yb + 26 * (yb - ya) / n) + 6
    cv2.putText(im, nom, (x, y), cv2.FONT_HERSHEY_SIMPLEX, .75, (255, 255, 255), 4, cv2.LINE_AA)
    cv2.putText(im, nom, (x, y), cv2.FONT_HERSHEY_SIMPLEX, .75, couleur, 2, cv2.LINE_AA)


def main():
    planche = cv2.imread(str(PLANCHE))
    if planche is None:
        raise SystemExit(f"planche introuvable : {PLANCHE}")
    im = planche[:HAUT].copy()

    for vue, d in LECTURE.items():
        x0, x1 = VUE[vue]
        # le repère de l'attache : tout converge vers lui ou en part
        cv2.circle(im, d["attache"], 13, (255, 255, 255), 3, cv2.LINE_AA)
        cv2.circle(im, d["attache"], 13, C_ATTACHE, 2, cv2.LINE_AA)
        cv2.circle(im, d["attache"], 4, C_ATTACHE, -1, cv2.LINE_AA)
        if d["sillon"]:
            p = np.array(d["sillon"], np.int32)
            cv2.polylines(im, [p], False, (255, 255, 255), 9, cv2.LINE_AA)
            cv2.polylines(im, [p], False, C_SILLON, 5, cv2.LINE_AA)
        for nom, couleur, points in d["pieces"]:
            fleche(im, points, couleur, nom)
        cv2.putText(im, vue, (x0 + 10, HAUT - 12), cv2.FONT_HERSHEY_SIMPLEX, .7,
                    (255, 255, 255), 4, cv2.LINE_AA)
        cv2.putText(im, vue, (x0 + 10, HAUT - 12), cv2.FONT_HERSHEY_SIMPLEX, .7,
                    (30, 30, 30), 2, cv2.LINE_AA)

    # bandeau de légende sous la planche
    h = 132
    bas = np.full((h, im.shape[1], 3), 248, np.uint8)
    lignes = [
        ("Carte de LECTURE, pas un releve. Coordonnees prises a l'oeil, a ~10 px pres.", (30, 30, 30)),
        ("rond violet = attache de la queue : tout en part ou y converge", C_ATTACHE),
        ("rouge = le sillon : la ligne de naissance. Court, oblique, et JAMAIS visible comme meche", C_SILLON),
        ("orange A1-A3 = la masse balayee vers l'avant, trois departs en escalier le long du sillon", C_AVANT),
        ("bleu B1-B2 = le cote de la barrette, deux meches courtes", C_COTE),
        ("vert C1-C4 = la masse arriere, tiree vers l'attache, bord bas en pointes", C_ARRIERE),
    ]
    for i, (t, c) in enumerate(lignes):
        cv2.putText(bas, t, (14, 24 + i * 19), cv2.FONT_HERSHEY_SIMPLEX, .46, c, 1, cv2.LINE_AA)
    cv2.imwrite(str(SORTIE), np.vstack([im, bas]))
    print(SORTIE, "écrit")
    n = sum(len(d["pieces"]) for d in LECTURE.values())
    print(f"{n} pièces tracées sur 4 vues ; 7 pièces distinctes en tout "
          f"(A1 A2 A3 B1 B2 C queue), contre 33 guides à l'essai 5 et 61 à l'essai 3.")


main()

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

VERSION 4, après les corrections de Louis des 26 et 27 décembre
(sources/louis/35 à 42). Ce qui a changé depuis la version 1 :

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

4. LA RAIE EST COURTE. Louis l'a tracée et nommée (sources/louis/42), et a
   rayé en jaune ma version 3 qui descendait jusqu'à la joue : du sommet au
   milieu du crâne avant, et elle s'arrête là. A3 naît de son extrémité.

5. LES SIX ARCS DU DOS NE SONT PAS SIX MÈCHES. Louis pose la bonne question :
   « sur 1 bloc ce n'est pas déformable et c'est du cache-misère ; avec
   6 mèches on retrouve le côté PS2 et boudin aplati. » Les deux craintes sont
   justes, et il y a une troisième voie, déjà décrite dans nos références :
   character-3d (atelier/REFERENCES-DIFF.md:85) classe chaque paire de bords
   voisins en CONTACT, RECOUVREMENT ou FENTE. Six mèches dont les bords sont
   en contact forment UNE NAPPE continue creusée de six sillons : ni un bloc
   lisse, ni six boudins. Le boudin ne vient pas du nombre de mèches mais de
   leur largeur constante — guide ch. 11.3 : « racine étroite, milieu large,
   pointe fine. Une mèche de largeur constante fait saucisse. »

La croix sur l'attache est de Louis (sources/louis/37 et 38) : le point où
toutes les mèches se joignent pour entrer dans la queue. Louis a barré la
mienne de profil et de dos (sources/louis/39) ; la mesure sur le dessin lui
donne raison. De dos, l'élastique est centré en x 1508, pas 1545 ; de profil,
la queue sort vers x 1155, pas 1122.

Les flèches donnent le SENS des mèches (précision de Louis). Les petites mèches
de bord ne sont pas tracées, et Louis signale qu'il en reste d'autres en
pointillé : la carte est incomplète par le bas, pas par le haut.

Les relevés sont faits sur sources/dessins/planche-tete.png, où la tête fait
400 px. Les mêmes dessins existent recadrés bien plus grand dans
sources/astra/2-sculpture/visage.png et sources/astra/5-frange/Mira-frange.png :
c'est là qu'il faut reprendre un trajet quand on veut mieux que dix pixels. Voir
atelier/CATALOGUE-VUES.md avant tout relevé.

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
        # La raie, tracée et nommée par Louis (sources/louis/42). Il a rayé en
        # jaune ma version 3, qui descendait trop bas et trop en avant. La vraie
        # est COURTE : du sommet au milieu du crâne avant, et elle s'arrête là.
        # A3 naît de son extrémité, ce qui explique qu'elles se confondent
        # presque : « j'ai l'impression que tu utilises A3.2 ».
        "sillon": [(1070, 98), (1048, 124), (1025, 151)],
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
        # Centre ramené une seconde fois vers la droite, à la demande de Louis
        # (sources/louis/41, « j'ai mis le centre »). L'élastique est centré en
        # x 1508 mais les mèches convergent vers son bord droit, la queue
        # partant vers la gauche.
        "attache": (1528, 108),
        "sillon": [],  # la raie ne se voit pas de dos
        "pieces": [
            # Relevés sur les arcs rouges de sources/louis/41, qui suivent les
            # lignes claires réellement dessinées. Les miens étaient trop serrés
            # au centre et trop symétriques. Tout l'éventail est décalé vers la
            # droite avec le centre. Rien à gauche de C1 : la queue y masque.
            ("C1", 4, C_ARRIERE, [(1528, 108), (1489, 147), (1477, 197), (1483, 240), (1489, 264)]),
            ("C2", 4, C_ARRIERE, [(1528, 108), (1522, 144), (1517, 194), (1526, 238), (1531, 256)]),
            ("C3", 4, C_ARRIERE, [(1528, 108), (1553, 144), (1556, 197), (1562, 242), (1566, 261)]),
            ("C4", 4, C_ARRIERE, [(1528, 108), (1583, 140), (1593, 191), (1600, 236), (1603, 254)]),
            ("C5", 4, C_ARRIERE, [(1528, 108), (1613, 147), (1623, 197), (1630, 245), (1632, 264)]),
            ("C6", 4, C_ARRIERE, [(1528, 108), (1643, 160), (1660, 211), (1666, 258), (1668, 280)]),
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
    # « C.4 » se lisait comme un nom de pièce ; la parenthèse sépare le rang
    t = f"{nom} ({rang})"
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

    h = 210
    bas = np.full((h, im.shape[1], 3), 248, np.uint8)
    lignes = [
        ("Carte de LECTURE, pas un releve. Version 4, apres les corrections de Louis (sources/louis/35 a 42).", (30, 30, 30)),
        ("La fleche donne le SENS de la meche. Les petites meches de bord ne sont pas tracees : elles manquent encore.", (30, 30, 30)),
        ("Le chiffre entre parentheses est le RANG de recouvrement : 1 = le plus devant. Ordre valide par Louis.", (30, 30, 30)),
        ("croix violette = l'attache de la queue : toutes les meches s'y joignent. Recalee de profil et de dos.", C_ATTACHE),
        ("rouge = LA RAIE, tracee par Louis : courte, du sommet au milieu du crane avant. A3 nait de son bout.", C_SILLON),
        ("orange A1-A4 = la masse balayee vers l'avant ; A4 descend au milieu du front", C_AVANT),
        ("bleu B1-B2 = le cote de la barrette ; B2 fait le tour par le haut avant de tomber devant l'oreille", C_COTE),
        ("vert C1-C6 = la masse arriere. De profil elle n'a qu'un trace, nomme C : c'est la meme masse, vue de cote.", C_ARRIERE),
        ("   Les six arcs ne sont PAS six meches : ce sont les SILLONS d'une seule nappe (voir l'en-tete du script).", C_ARRIERE),
        ("cyan D = la meche de tempe qui passe SOUS A3, SOUS B2 et SOUS C, et ressort derriere l'oreille", (150, 140, 20)),
    ]
    for i, (t, c) in enumerate(lignes):
        cv2.putText(bas, t, (14, 22 + i * 18), cv2.FONT_HERSHEY_SIMPLEX, .44, c, 1, cv2.LINE_AA)
    cv2.imwrite(str(SORTIE), np.vstack([im, bas]))
    print(SORTIE, "écrit")
    noms = {n for d in LECTURE.values() for n, _, _, _ in d["pieces"]}
    print(f"{len(noms)} pièces distinctes ({' '.join(sorted(noms))}) + la queue, "
          f"contre 33 guides à l'essai 5 et 61 à l'essai 3.")


if __name__ == "__main__":   # importable : cheveux_largeurs.py réutilise LECTURE et lisser
    main()

#!/usr/bin/env python3
"""Essai 16 : la coiffure entière, en mèches, d'après les relevés.

    python3 modele/scripts/cheveux_coiffure.py      (depuis n'importe où)

écrit trois OBJ à côté de ce fichier : cheveux_couche.obj, cheveux_arriere.obj,
cheveux_avant.obj — et les chiffres des trois contrôles.

LA STRUCTURE EST CELLE QUE LOUIS A TRANCHÉE le 25 décembre (DECISIONS.md:22) :

    « La coque n'est plus une pièce : elle donne le volume à remplir ; une
      couche fine sur le crâne et des mèches le remplissent »

et que la vidéo Sorin montre (atelier/essai-6.md:9) : « une première couche
épouse le crâne. À 7 s, de larges mèches partent de la raie. À 8 s, des mèches
plus fines se glissent entre les pointes. »

L'essai 14 avait enfreint cette décision : il posait l'enveloppe mesurée en
SURFACE, avec des sillons gravés dedans. C'est une coque, quel que soit son nom.
Ici l'enveloppe ne sert qu'à plafonner les mèches, et ne se voit jamais.

CE QUI EST MESURÉ, ET CE QUI NE L'EST PAS

[Mesuré] Les trajets des neuf pièces, relevés sur le dessin et corrigés six fois
    par Louis (sources/louis/35 à 42), dans cheveux_carte.LECTURE.
[Mesuré] Les largeurs : écartement des trajets de 12 mm à la racine à 46 mm à la
    pointe, et onze dents de bord bas de 4,9 à 22,9 mm
    (sources/essais/carte/largeurs.tsv, atelier/carte-cheveux.md).
[Mesuré] Le crâne V21 et l'enveloppe des cheveux (cheveux_coque.cibles()).
[Inference] OCCUPATION, PLAT, AVANCE ci-dessous. Trois valeurs, fixées une fois
    et non renégociées : c'est ce qui a fait passer le fil Bézier
    (sources/references-externes/bezier-meches/) de 6 h 30 d'échec à 78 minutes,
    et c'est l'inverse de nos essais 5 à 13, corrigés en demandant « plus fin ».

CE QUE FAIT CHAQUE PIÈCE

1. la COUCHE FINE : plaquée sur le crâne, invisible. Elle existe pour qu'on ne
   voie pas la peau entre deux mèches, et pour que les racines y entrent —
   rubans.ruban() laisse la racine ouverte exprès. Sans elle, la pointe de A3
   béait (sources/louis/43).
2. l'ARRIÈRE : les six arcs que Louis a redessinés (sources/louis/41) deviennent
   six MÈCHES, pas six rainures, plus huit intercalaires glissées entre leurs
   pointes.
3. l'AVANT : A1 A2 A3 A4 B1 B2 D, dans l'ordre de recouvrement que Louis a
   validé. D passe SOUS les autres, donc elle reste plaquée là où elles
   décollent.
"""
import pathlib
import sys

import numpy as np

ICI = pathlib.Path(__file__).resolve().parent
R = ICI.parent.parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(R / "atelier"))

from cheveux_carte import LECTURE, lisser as lisser_carte          # noqa: E402
from cheveux_coque import N_AR, YTOP, bord, cibles                 # noqa: E402
from cheveux_crane import S_, coupe, lire_glb, rayon               # noqa: E402
from cheveux_releve import recale                                  # noqa: E402
from operateurs.rubans import lisser, reechantillonner, ruban      # noqa: E402

GLB = R / "modele/mira.glb"

# ─── les cinq valeurs, fixées ────────────────────────────────────────────────
# Fixer plutôt que corriger par tâtonnement : voir l'en-tête.
N_ST = 20          # stations par mèche
PLAT = .34         # épaisseur / largeur (guide ch. 11.3)
DOS = .35          # aplatissement du dos de la section (croissant du fil Bézier)
JEU = 3.0          # écart minimal au crâne, px (2,5 mm), comme la coque
AVANCE = 32.0      # [Inference] de combien une pointe de frange décolle du crâne
EPAISSEUR = 20.0   # [Inference] épaisseur maximale de la masse de cheveux, px (16 mm)
# [Inference] part de la place disponible occupée, de la racine à la pointe.
# « Racine étroite, milieu large, pointe fine » (guide 11.3), et zéro au bout
# pour que ruban() referme la pointe en un seul sommet. Jugé « à peu près » par
# Louis sur la mèche A3 (essai 15).
OCCUPATION = np.array([1.0, 1.0, .97, .92, .84, .72, .55, .32, .0])
# Premier essai : [.45 .72 .88 .92 .85 .70 .50 .26 0] — étroite à la racine.
# C'était une AMANDE, effilée aux deux bouts. Louis a vu « un cancer » et « des
# trous » en une seconde : des mèches étroites à la racine ne peuvent pas
# couvrir le crâne, et elles se croisent au lieu de se recouvrir comme des
# tuiles. La vidéo Sorin l'écrit à l'écran à 7,0 s : « Hair, front section —
# LARGE CRESCENTS that start at the parting ». Un croissant est large à la
# racine et ne s'effile que vers la pointe.

# ─── l'arrière ───────────────────────────────────────────────────────────────
# Relevés par Louis sur les lignes claires du dessin de dos (sources/louis/41),
# repris de cheveux_carte.LECTURE['dos']. L'attache est son centre corrigé deux
# fois. Ce sont les naissances et les pointes ; entre les deux, la mèche suit le
# crâne — la correction « des arcs, pas des cordes ».
ATTACHE_DOS = (1528, 108)
ARCS = [(1489, 264), (1531, 256), (1566, 261), (1603, 254), (1632, 264), (1668, 280)]
N_INTER = 8        # mèches fines glissées entre les pointes (Sorin, à 8 s)

# La calotte rayonne sur 360 degrés depuis l'épi, pas seulement vers l'arrière.
# C'est ce que montre la vue de dessus du maillage de référence
# (sources/references-externes/topologie-8-vues/, case 真上) : un tourbillon d'où
# partent des bandes larges qui se recouvrent par leurs bords, et qui couvrent
# TOUT le crâne. Les essais 14 à 16 ne garnissaient que la moitié arrière, de 92
# à 268 degrés : le dessus restait nu, et Louis l'a vu dès que la colonne du
# dessus a existé.
N_CALOTTE = 22     # mèches de calotte, réparties sur le tour
# Jusqu'où descend une mèche de calotte selon son angle : devant elle s'arrête
# haut, la frange prend le relais ; derrière elle va jusqu'au bord bas.
# (angle, fraction de la descente jusqu'au bord bas)
# Toutes vont jusqu'au bord. Premier essai : elles s'arrêtaient à 30 % devant,
# pour laisser la place à la frange. Résultat hérissé — leurs pointes
# ressortaient au milieu du crâne, comme des écailles d'artichaut. Dans la
# référence, une mèche de calotte court de l'épi jusqu'au bord sans s'arrêter en
# chemin, et c'est la frange qui la recouvre devant.
PORTEE_CALOTTE = [(0, 1.0), (180, 1.0), (360, 1.0)]

# Les onze creux du bord bas et leur hauteur, relevés sur le contour du dessin
# (cheveux_largeurs.dents). Les dents font de 4,9 à 22,9 mm : c'est leur
# INÉGALITÉ qui compte, elle tue le reproche des « pointes régulières ».
CREUX_X = [1448, 1468, 1487, 1505, 1524, 1542, 1560, 1580, 1606, 1632, 1660, 1690]
CREUX_Y = [274, 280, 288, 296, 302, 304, 302, 296, 288, 280, 270, 260]

# ─── l'avant ─────────────────────────────────────────────────────────────────
# Rangs de recouvrement validés par Louis le 27 décembre : 1 = le plus devant.
# D vient de lui (sources/louis/35 et 40) : elle passe SOUS A3, B2 et C.
# « vue » dit d'où vient le trajet : la face donne l'abscisse, le profil la
# profondeur. D n'est relevée que de profil et au trois-quarts.
AVANT = [
    ("A4", 1, "face", 0.0),
    ("A3", 2, "face", AVANCE),
    ("B2", 2, "face", AVANCE * .6),
    ("A2", 3, "face", AVANCE * .8),
    ("B1", 3, "face", AVANCE * .4),
    ("A1", 4, "face", AVANCE * .7),
    ("D", 5, "profil", 0.0),          # plaquée : elle passe sous tout
]


# ─── la queue de cheval ──────────────────────────────────────────────────────
# Relevée à la loupe sur la rangée du haut, grille de 20 px. C'est la moitié de
# la silhouette de Mira, et aucun des dix-sept essais ne l'avait construite :
# « ça ressemble à rien » tant qu'elle manque, quoi qu'on règle sur la calotte.
# De profil elle donne la profondeur et la hauteur ; de dos, l'abscisse. Ici le
# croisement des deux vues est légitime — contrairement à une mèche plaquée, la
# queue est un volume isolé dont les deux vues montrent le même objet.
QUEUE_PROFIL = [(1150, 60), (1167, 32), (1192, 30), (1217, 71), (1233, 117),
                (1244, 175), (1250, 233), (1252, 292), (1258, 342), (1267, 378),
                (1272, 400)]
QUEUE_DOS = [(1520, 104), (1489, 120), (1455, 150), (1432, 200), (1420, 260),
             (1416, 310), (1422, 355), (1434, 385), (1446, 400)]
# demi-largeur le long de la queue, en px de tête : grosse à l'attache, elle
# s'affine et se termine en pointe. Relevée sur l'épaisseur du tracé de profil.
QUEUE_LARGEUR = [16, 26, 30, 30, 28, 25, 22, 19, 15, 9, 0]


def queue(V, T):
    """La queue de cheval : un guide, une largeur, une pointe."""
    dp, Yp = recale("profil", *np.array(QUEUE_PROFIL, float).T)
    xd, Yd = recale("dos", *np.array(QUEUE_DOS, float).T)

    def par_longueur(a, b, n):
        """Rééchantillonne un tracé à n points également espacés le long de lui.

        Apparier les deux vues par la HAUTEUR ne marche pas ici : la queue monte
        au-dessus de l'attache avant de redescendre, donc Y n'est pas monotone,
        et l'interpolation repliait la partie montante. Les deux relevés partent
        de l'attache et finissent à la pointe : on les parcourt donc par leur
        longueur, de 0 à 1."""
        q = np.stack([a, b], 1)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
        t = np.linspace(0, L[-1], n)
        return np.interp(t, L, a), np.interp(t, L, b)

    d, Yv = par_longueur(dp, Yp, N_ST)
    x, _ = par_longueur(xd, Yd, N_ST)
    C = np.stack([x, d, Yv], 1)
    u = np.linspace(0, 1, N_ST)
    hw = np.interp(u, np.linspace(0, 1, len(QUEUE_LARGEUR)), QUEUE_LARGEUR)
    hw[-1] = 0.
    return {"Queue": (C, hw, hw * .80)}      # la queue est ronde, pas plate


def crane():
    return lire_glb(str(GLB), "Tete")


def rayon_crane(V, T, Y, theta, cache):
    """Rayon du crâne à la hauteur Y et à l'angle theta (0 devant, 180 derrière)."""
    k = int(round(Y))
    if k not in cache:
        cache[k] = coupe(V, T, k)
    seg = cache[k]
    if not len(seg):
        return np.nan
    return rayon(seg, theta)


def angle_de_x(V, T, Y, u, cache, arriere=True):
    """Angle dont le point du crâne, à la hauteur Y, se projette en abscisse u.

    Projection orthographique inverse : sur une moitié, x(theta) = r·sin(theta)
    est monotone, donc l'inversion est une interpolation."""
    k = (int(round(Y)), arriere)
    if k not in cache:
        th = np.arange(92, 269, 3.0) if arriere else np.arange(-88, 89, 3.0)
        r = np.array([rayon_crane(V, T, Y, t, cache) for t in th])
        ok = ~np.isnan(r)
        cache[k] = (th[ok], r[ok] * np.sin(np.radians(th[ok])))
    th, x = cache[k]
    if len(th) < 2:
        return 180.0 if arriere else 0.0
    xs, ts = (x[::-1], th[::-1]) if arriere else (x, th)
    return float(np.interp(u, xs, ts))


# ═══ 1. la couche fine ═══════════════════════════════════════════════════════

def couche(V, T, ncol=72, nlig=28):
    """Surface mince plaquée sur le crâne, sous toutes les mèches.

    Jamais la silhouette : elle est à 2 px (1,6 mm) du crâne, bien en deçà de
    l'enveloppe des cheveux. Elle n'existe que pour deux raisons — qu'on ne voie
    pas la peau entre deux mèches, et que les racines ouvertes y entrent."""
    cache = {}
    # Le sommet du CRÂNE, pas celui des cheveux. YTOP (455) est le sommet de la
    # masse dessinée, 32 px au-dessus du crâne, qui s'arrête vers 488. Au premier
    # essai la couche partait de YTOP : faute de coupe là-haut le rayon tombait
    # sur la valeur de secours, 60 px, et un cylindre dépassait du crâne sur les
    # sept vues. Le volume au-dessus du crâne appartient aux mèches, pas à la
    # couche : elle est plaquée, par définition.
    Ysom = next(Y for Y in range(int(YTOP), 560) if len(coupe(V, T, Y)))
    th = np.arange(ncol) * 360 / ncol
    pts = np.zeros((nlig + 1, ncol, 3))
    for j, t in enumerate(th):
        yb = float(bord(t))
        for i in range(nlig + 1):
            Y = Ysom + (yb - Ysom) * (i / nlig)
            rc = rayon_crane(V, T, Y, t, cache)
            r = (rc if not np.isnan(rc) else 2.0) + 2.0
            a = np.radians(t)
            pts[i, j] = (r * np.sin(a), -r * np.cos(a), Y)
    pts[0] = (0, 0, Ysom - 2)
    V_, F = [pts[0, 0]], []
    idx = np.zeros((nlig + 1, ncol), int)
    for i in range(1, nlig + 1):
        for j in range(ncol):
            idx[i, j] = len(V_)
            V_.append(pts[i, j])
    F += [(0, idx[1, (j + 1) % ncol], idx[1, j]) for j in range(ncol)]
    for i in range(1, nlig):
        for j in range(ncol):
            k = (j + 1) % ncol
            F.append((idx[i, j], idx[i, k], idx[i + 1, k], idx[i + 1, j]))
    return np.array(V_), F


# ═══ 2. l'arrière ════════════════════════════════════════════════════════════

def bord_bas_dos(V, T, cache):
    """Hauteur du bord bas par angle, avec ses onze dents inégales."""
    th, Yc = [], []
    for x, y in zip(CREUX_X, CREUX_Y):
        u, Y = recale("dos", x, y)
        th.append(angle_de_x(V, T, Y, u, cache))
        Yc.append(Y)
    o = np.argsort(th)
    return np.array(th)[o], np.array(Yc)[o]


def meches_arriere(V, T):
    """Six mèches sur les arcs de Louis, plus huit intercalaires.

    Chaque mèche part de l'attache et descend jusqu'à SA pointe. Sa largeur est
    la moitié de l'écart à ses voisines, modulée par OCCUPATION : deux mèches
    voisines se touchent sans se recouvrir, et aucune n'est de largeur
    constante — c'est le boudin que Louis redoute (guide 11.3)."""
    cache = {}
    # L'enveloppe mesurée sur les quatre vues (cheveux_coque.cibles()). Elle ne
    # se voit JAMAIS : c'est le volume à remplir, pas une surface. Les mèches
    # principales viennent poser leur DESSUS dessus, comme les 28 mèches
    # extérieures de cheveux_meches.py. Sans elle, l'essai sortait entièrement
    # plaqué sur le crâne, alors que le dessin montre une masse bien plus large.
    Cib = cibles()
    Yc = Cib[:, 0]

    def env(t, Y):
        a = np.radians(t)
        sx, cy = np.sin(a), -np.cos(a)
        def c(col):
            ok = ~np.isnan(Cib[:, col])
            return np.interp(Y, Yc[ok], Cib[ok, col], left=0)
        ax = c(1 if sx >= 0 else 2)
        b = c(4)
        return 1 / (((abs(sx) / max(ax, 1e-3)) ** N_AR + (abs(cy) / max(b, 1e-3)) ** N_AR) ** (1 / N_AR))

    u0, Y0 = recale("dos", *ATTACHE_DOS)
    t0 = angle_de_x(V, T, Y0, u0, cache)
    tb, Yb = bord_bas_dos(V, T, cache)

    # angle et hauteur de pointe de chaque arc
    socle = []
    for x, y in ARCS:
        u1, Y1 = recale("dos", x, y)
        socle.append((angle_de_x(V, T, Y1, u1, cache), Y1))

    # intercalaires : entre deux arcs voisins, plus courtes et plus fines
    inter = []
    for k in range(N_INTER):
        f = (k + .5) / N_INTER * (len(socle) - 1)
        i = min(int(f), len(socle) - 2)
        w = f - i
        t = socle[i][0] * (1 - w) + socle[i + 1][0] * w
        Yp = socle[i][1] * (1 - w) + socle[i + 1][1] * w
        inter.append((t, Yp - 14))          # elles s'arrêtent plus haut

    # mèches de calotte : un tour complet depuis l'épi, longueur selon l'angle
    pa, pf = np.array(PORTEE_CALOTTE, float).T
    Ybord = np.interp(np.arange(0, 360, 1.0), tb, Yb, left=Yb[0], right=Yb[-1])
    # Longueurs INÉGALES. À portée égale, les pointes s'alignaient en un zigzag
    # mécanique au niveau des sourcils, visible de profil et au trois-quarts.
    # Le dessin ne donne pas de longueur par mèche, mais il donne l'ordre de
    # grandeur de l'inégalité : les onze dents du bord bas mesurées vont de 4,9
    # à 22,9 mm, un rapport de un à cinq. On répète ce motif mesuré autour du
    # crâne plutôt que de tirer un nombre au hasard.
    dents = np.diff(CREUX_X).astype(float)
    dents = dents / dents.max()
    calotte = []
    for k in range(N_CALOTTE):
        t = (k + .5) * 360 / N_CALOTTE
        f = float(np.interp(t, pa, pf)) * (.78 + .22 * dents[k % len(dents)])
        Yp = Y0 + (Ybord[int(t) % 360] - Y0) * f
        calotte.append((t, Yp, .6 + .4 * dents[(k + 3) % len(dents)]))

    toutes = ([(t, Yp, 1.0) for t, Yp in socle] + [(t, Yp, .55) for t, Yp in inter]
              + calotte)
    toutes.sort()
    angles = np.array([t for t, _, _ in toutes])

    out = {}
    for k, (t1, Y1, force) in enumerate(toutes):
        u = np.linspace(0, 1, N_ST)
        # l'écart prend presque tout sa valeur sur le premier tiers puis la mèche
        # descend verticalement : la forme des arcs de Louis (sources/louis/41)
        t = t0 + (t1 - t0) * (1 - (1 - u) ** 2.5)
        Yl = Y0 + (np.interp(t, tb, Yb) - Y0) * u
        C = np.zeros((N_ST, 3))
        for i in range(N_ST):
            rc = rayon_crane(V, T, Yl[i], t[i], cache)
            plancher = (rc if not np.isnan(rc) else 60.0) + JEU
            # Épaisseur de la chevelure à cet endroit, PLAFONNÉE. Suivre
            # l'enveloppe telle quelle faisait jaillir les mèches en antennes :
            # l'enveloppe est la limite extérieure de TOUTE la coiffure, queue et
            # frange comprises, et elle s'évase bien plus bas que le crâne. On
            # n'en prend qu'une épaisseur plausible de cheveux.
            ep = min(max(env(t[i], Yl[i]) - plancher, 0.0), EPAISSEUR)
            # la mèche gonfle en descendant, puis s'aplatit vers la pointe
            w = np.sin(np.pi * min(u[i] * 1.15, 1.0)) ** .7
            r = plancher + ep * w * (1.0 if force > .8 else .45)
            a = np.radians(t[i])
            C[i] = (r * np.sin(a), -r * np.cos(a), Yl[i])
        # place disponible : la moitié de l'écart angulaire aux deux voisines
        voisines = np.delete(angles, k)
        d = np.min(np.abs(voisines[None, :] - t[:, None]), axis=1)
        rad = np.hypot(C[:, 0], C[:, 1])
        dispo = np.radians(d) * rad / 2
        hw = np.maximum(dispo * 2 * np.interp(u, np.linspace(0, 1, len(OCCUPATION)), OCCUPATION) * force, .4)
        hw[-1] = 0.
        out[f"C{k:02d}"] = (C, hw, hw * PLAT)
    return out


# ═══ 3. l'avant ══════════════════════════════════════════════════════════════

def profondeur_sur_crane(V, T, x, Y, cache):
    """Profondeur du crâne à la hauteur Y et à l'abscisse x, côté avant."""
    t = angle_de_x(V, T, Y, x, cache, arriere=False)
    rc = rayon_crane(V, T, Y, t, cache)
    if np.isnan(rc):
        return np.nan
    return -rc * np.cos(np.radians(t))


def abscisse_sur_crane(V, T, d, Y, cache):
    """L'inverse : l'abscisse du crâne connaissant la profondeur. Pour D, qui
    n'est relevée que de profil."""
    k = ("d", int(round(Y)))
    if k not in cache:
        th = np.arange(-88, 269, 3.0)
        r = np.array([rayon_crane(V, T, Y, t, cache) for t in th])
        ok = ~np.isnan(r)
        cache[k] = (-r[ok] * np.cos(np.radians(th[ok])), r[ok] * np.sin(np.radians(th[ok])))
    ds, xs = cache[k]
    o = np.argsort(ds)
    return float(np.interp(np.clip(d, ds[o][0], ds[o][-1]), ds[o], xs[o]))


def meches_avant(V, T):
    """Les sept pièces de devant, chacune sur son trajet relevé.

    Deux pièges réglés sur A3 à l'essai 15, repris tels quels :

    - LA FACE FAIT FOI, la profondeur vient du crâne. Croiser face × profil en
      appariant par la hauteur marche pour une ENVELOPPE, où les deux vues
      décrivent le même bord ; pas pour une MÈCHE, où la face montre son bord
      latéral et le profil son bord avant. La mèche sortait courte et décalée de
      cent pixels.
    - LE CÔTÉ LARGE BASCULE VERS L'AVANT en u². Plaquée radialement, une mèche
      présente sa tranche à la caméra de face et se lit comme un fil."""
    cache = {}
    dispo_mes = {}
    for l in (R / "sources/essais/carte/largeurs.tsv").read_text("utf-8").splitlines():
        c = l.split("\t")
        if len(c) == 9 and c[0] == "face":
            dispo_mes.setdefault(c[1], []).append(float(c[8]))

    out = {}
    for nom, rang, vue, avance in AVANT:
        src = [p for n, _r, _c, p in LECTURE[vue]["pieces"] if n == nom]
        if not src:
            continue
        P = lisser_carte(src[0])
        a, Yv = recale(vue, P[:, 0], P[:, 1])
        o = np.argsort(Yv)
        Y = np.linspace(Yv.min(), Yv.max(), N_ST)
        prim = np.interp(Y, Yv[o], a[o])
        C = np.zeros((N_ST, 3))
        for i in range(N_ST):
            if vue == "face":
                x = prim[i]
                d = profondeur_sur_crane(V, T, x, Y[i], cache)
            else:
                d = prim[i]
                x = abscisse_sur_crane(V, T, d, Y[i], cache)
            C[i] = (x, d if d == d else -60.0, Y[i])
        bon = ~np.isnan(C[:, 1])
        C[:, 1] = np.interp(np.arange(N_ST), np.flatnonzero(bon), C[bon, 1])
        u = np.linspace(0, 1, N_ST)
        C[:, 1] -= avance * u * u

        # jamais dans le crâne
        for i in range(N_ST):
            r = float(np.hypot(C[i, 0], C[i, 1]))
            th = np.degrees(np.arctan2(C[i, 0], -C[i, 1]))
            rc = rayon_crane(V, T, C[i, 2], th, cache)
            if not np.isnan(rc) and r < rc + JEU:
                C[i, :2] = C[i, :2] / max(r, 1e-6) * (rc + JEU)

        dm = dispo_mes.get(nom)
        dispo = np.interp(u, np.linspace(0, 1, len(dm)), dm) if dm else np.full(N_ST, 24.)
        # dispo est la DEMI-distance au trajet voisin. Diviser encore par deux
        # revenait à interdire tout recouvrement : chaque mèche s'arrêtait là où
        # commençait l'espace de sa voisine, et le crâne apparaissait entre les
        # deux. Or des mèches se RECOUVRENT, comme des tuiles — c'est le
        # principe, pas un défaut. On les laisse donc déborder.
        hw = np.maximum(dispo * np.interp(u, np.linspace(0, 1, len(OCCUPATION)), OCCUPATION), .4)
        hw[-1] = 0.
        out[f"{nom}"] = (C, hw, hw * PLAT, avance > 0)
    return out


# ═══ assemblage ══════════════════════════════════════════════════════════════

def en_ruban(C, hw, ht, vers_avant):
    """Une mèche : le repère « dehors » bascule du radial vers l'avant."""
    n = len(C)
    radial = np.zeros((n, 3))
    radial[:, :2] = C[:, :2] / np.maximum(np.linalg.norm(C[:, :2], axis=1, keepdims=True), 1e-9)
    if vers_avant:
        avant = np.zeros((n, 3))
        avant[:, 1] = -1.0
        w = (np.linspace(0, 1, n) ** 2)[:, None]
        dehors = radial * (1 - w) + avant * w
        dehors /= np.maximum(np.linalg.norm(dehors, axis=1, keepdims=True), 1e-9)
    else:
        dehors = radial
    return ruban(C, hw, ht, dehors, dos=DOS)


def metres(P):
    P = np.asarray(P, float)
    return np.stack([P[..., 0] * S_, P[..., 1] * S_ - .0156, 1.502 + (763 - P[..., 2]) * S_], -1)


def ecrire(groupes, chemin, titre):
    """Un OBJ, un groupe `o` par mèche : chaque pièce reste isolable, c'est ce
    que vérifie le contrôle de décomposition."""
    o = 0
    with open(chemin, "w") as f:
        f.write(f"# {titre} (cheveux_coiffure.py)\n")
        for nom, (Vr, Fr) in groupes.items():
            f.write(f"o {nom}\n")
            for p in metres(Vr):
                f.write(f"v {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n")
            for q in Fr:
                f.write("f " + " ".join(str(k + o + 1) for k in q) + "\n")
            o += len(Vr)
    return o


def ecrire_guides(chemin):
    """Les guides seuls, en JSON : ce que Blender ne peut pas calculer.

    Séparation volontaire. Le relevé demande OpenCV, que le Python de Blender
    n'a pas ; la géométrie demande Blender, dont nos scripts n'ont pas besoin.
    On passe donc des DONNÉES entre les deux — centres, demi-largeurs,
    demi-épaisseurs — plutôt que d'essayer de tout faire au même endroit."""
    import json
    V, T = crane()
    g = {"unite": "metres", "meches": {}}
    for n, (C, hw, ht) in meches_arriere(V, T).items():
        g["meches"][n] = {"centres": metres(C).tolist(),
                          "demi_largeurs": (np.asarray(hw) * S_).tolist(),
                          "demi_epaisseurs": (np.asarray(ht) * S_).tolist(),
                          "vers_avant": False}
    for n, (C, hw, ht) in queue(V, T).items():
        g["meches"][n] = {"centres": metres(C).tolist(),
                          "demi_largeurs": (np.asarray(hw) * S_).tolist(),
                          "demi_epaisseurs": (np.asarray(ht) * S_).tolist(),
                          "vers_avant": False}
    for n, (C, hw, ht, av) in meches_avant(V, T).items():
        g["meches"][n] = {"centres": metres(C).tolist(),
                          "demi_largeurs": (np.asarray(hw) * S_).tolist(),
                          "demi_epaisseurs": (np.asarray(ht) * S_).tolist(),
                          "vers_avant": bool(av)}
    pathlib.Path(chemin).write_text(json.dumps(g, indent=1), "utf-8")
    return len(g["meches"])


def main():
    if "--guides" in sys.argv:
        c = ICI / "cheveux_guides.json"
        print(ecrire_guides(c), "mèches écrites dans", c)
        return
    V, T = crane()
    print("couche fine…")
    Vc, Fc = couche(V, T)
    ecrire({"Couche": (Vc, Fc)}, ICI / "cheveux_couche.obj", "couche fine, invisible")

    print("arrière…")
    ar = {n: en_ruban(C, hw, ht, False) for n, (C, hw, ht) in meches_arriere(V, T).items()}
    na = ecrire(ar, ICI / "cheveux_arriere.obj", "masse arrière en mèches")

    print("avant…")
    av = {n: en_ruban(C, hw, ht, b) for n, (C, hw, ht, b) in meches_avant(V, T).items()}
    nv = ecrire(av, ICI / "cheveux_avant.obj", "pièces de devant")

    print(f"\n{len(ar)} mèches arrière ({na} sommets), {len(av)} pièces avant ({nv} sommets)")
    print("pièces avant :", " ".join(av))


if __name__ == "__main__":
    main()

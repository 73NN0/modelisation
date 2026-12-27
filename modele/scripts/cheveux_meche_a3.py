#!/usr/bin/env python3
"""Essai 15 : UNE mèche, A3, construite avec l'opérateur rubans_bezier.

    python3 cheveux_meche_a3.py     écrit cheveux_meche_a3.obj (local, ignoré)
                                    et    planches/Mira-meche-a3-controle.png

A3 est la grande mèche qui naît au bout de la raie, contourne le crâne par le
haut et descend jusqu'à la joue. C'est la plus visible des sept pièces avant, et
celle que Louis commente depuis l'essai 8.

POURQUOI UNE SEULE MÈCHE. Les essais 5 à 13 ont posé 33 guides d'un coup, puis
corrigé par petits bouts en demandant « plus fin » ou « des pointes plus
naturelles », sans jamais converger. Le fil de
sources/references-externes/bezier-meches/ raconte exactement la même histoire :
quatre reprises et 6 h 30 perdues, puis 78 minutes dès que des VALEURS ont été
fixées. On règle donc la méthode sur une mèche avant de la dérouler sur les six
autres.

L'OUTIL EXISTE DÉJÀ. atelier/operateurs/rubans.py, écrit le 25 décembre d'après
character-3d et Manaimovie, n'avait jamais servi à construire quoi que ce soit.
Il fait précisément ce que décrit le fil : section bombée devant et presque
plate derrière, largeur et épaisseur par station, racine ouverte, et la pointe
qui converge en UN SEUL SOMMET.

CE QUI VIENT DU DESSIN

[Mesuré] Le trajet, relevé sur la face et sur le profil (cheveux_carte.LECTURE),
    recalé par cheveux_releve.recale. La face donne l'abscisse, le profil donne
    la profondeur, et la hauteur sert à les apparier — c'est la méthode de
    cheveux_coque.cibles(). Le trois quarts ne sert qu'à contrôler : AGENTS.md
    rappelle qu'il fait foi, donc tout écart lui revient.
[Mesuré] La place disponible le long du trajet, de 12 mm à la racine à 46 mm à
    la pointe (sources/essais/carte/largeurs.tsv, atelier/carte-cheveux.md).
[Mesuré] Le crâne V21 : la mèche reste au-dessus de lui, avec le même jeu de
    2,5 mm que la coque. C'est la correction « des arcs, pas des cordes » de
    Louis, appliquée en 3D et non dans le plan de l'image.

CE QUI RESTE UNE HYPOTHÈSE

[Inference] OCCUPATION ci-dessous : quelle fraction de la place disponible la
    mèche prend à chaque station. Le dessin ne la donne pas. C'est le seul
    réglage artistique du script, et il est isolé dans une seule constante pour
    que Louis puisse le discuter. (Dit ici le 27 décembre : « le dessin n'a ni
    vue de dessus ni coupe ». Faux pour le dessus — voir
    sources/astra/8-raie-dessus/ et atelier/CATALOGUE-VUES.md.)
[Inference] L'épaisseur, prise à 0,34 fois la largeur (guide ch. 11.3).
[Inference] La torsion, laissée nulle pour ce premier essai.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent.parent / "atelier"))

from cheveux_carte import LECTURE, lisser                      # noqa: E402
from cheveux_crane import S_, coupe, lire_glb, rayon           # noqa: E402
from cheveux_releve import recale                              # noqa: E402
from operateurs.rubans import reechantillonner, ruban          # noqa: E402

R = pathlib.Path(__file__).resolve().parent.parent.parent
GLB = R / "modele/mira.glb"
OBJ = pathlib.Path(__file__).resolve().parent / "cheveux_meche_a3.obj"
CONTROLE = R / "planches/Mira-meche-a3-controle.png"

PIECE = "A3"
N = 24            # stations le long du guide
JEU = 3.0         # écart minimal au crâne, px (environ 2,5 mm), comme la coque
PLAT = .34        # épaisseur / largeur (guide ch. 11.3)
AVANCE = 32.0     # [Inference] de combien la pointe décolle du crâne, en px (environ 26 mm).
                  # 14 au premier essai : la mèche restait plaquée sur le flanc,
                  # et sa largeur s'écrasait de face jusqu'à ne plus se lire. Le
                  # dessin la montre DEVANT le visage, pas collée dessus.

# [Inference] Part de la place disponible que la mèche occupe, de la racine
# (u = 0) à la pointe (u = 1). Le dessin ne la donne pas. La forme vient du
# guide ch. 11.3 — « racine étroite, milieu large, pointe fine » — et la pointe
# tombe à zéro pour que ruban() la referme en un seul sommet, comme le demande
# le fil Bézier. C'est la seule valeur à discuter avec Louis.
OCCUPATION = [.45, .72, .88, .92, .85, .70, .50, .26, .0]

# Place disponible mesurée pour A3, en pixels de tête, aux neuf mêmes stations
# (sources/essais/carte/largeurs.tsv, colonne « disponible », vue de face).
# C'est une DEMI-distance au voisin : la mèche ne peut en prendre que la moitié
# sans recouvrir A2 ou A4.
DISPONIBLE = [14.9, 20.6, 27.4, 34.2, 41.0, 45.3, 50.1, 54.0, 56.0]


def profondeur_sur_crane(x, Y, V, T):
    """Profondeur d'un point du crâne, à la hauteur Y et à l'abscisse x.

    Sur la moitié avant, l'abscisse x(theta) = r·sin(theta) croît avec theta de
    −90° à +90° : l'inversion est une interpolation. Une mèche plaquée suit
    cette surface."""
    seg = coupe(V, T, int(round(Y)))
    if not len(seg):
        return np.nan
    th = np.arange(-88, 89, 3.0)
    r = np.array([rayon(seg, t) for t in th])
    ok = ~np.isnan(r)
    if ok.sum() < 3:
        return np.nan
    th, r = th[ok], r[ok]
    xs = r * np.sin(np.radians(th))
    ds = -r * np.cos(np.radians(th))
    o = np.argsort(xs)
    return float(np.interp(np.clip(x, xs[o][0], xs[o][-1]), xs[o], ds[o]))


def guide(V, T):
    """Le trajet de A3 en 3D, en pixels de tête (x, profondeur, hauteur).

    LA FACE FAIT FOI, la profondeur vient du crâne. Premier essai : croiser la
    face et le profil en appariant par la hauteur, comme le fait
    cheveux_coque.cibles() pour une enveloppe. Raté — la mèche sortait courte
    et décalée de près de cent pixels. La raison vaut d'être notée : pour une
    ENVELOPPE, les deux vues décrivent le même bord ; pour une MÈCHE, la face
    montre son bord latéral et le profil son bord avant, qui ne sont pas le
    même point à la même hauteur. Les apparier revient à mélanger deux endroits.

    Une mèche plaquée suit le crâne : on prend donc x et la hauteur sur la face,
    et la profondeur sur la surface. Le profil redevient ce qu'il doit être, un
    contrôle. AVANCE rattrape le fait que la mèche décolle vers sa pointe, là où
    le dessin la montre devant la joue."""
    f = lisser([p for n, _r, _c, p in LECTURE["face"]["pieces"] if n == PIECE][0])
    xf, Yf = recale("face", f[:, 0], f[:, 1])
    o = np.argsort(Yf)
    Y = np.linspace(Yf.min(), Yf.max(), N)
    x = np.interp(Y, Yf[o], xf[o])
    d = np.array([profondeur_sur_crane(xi, Yi, V, T) for xi, Yi in zip(x, Y)])
    # une station hors du crâne (au-dessus du sommet) : on prolonge la voisine
    bon = ~np.isnan(d)
    d = np.interp(np.arange(N), np.flatnonzero(bon), d[bon])
    # [Inference] la mèche décolle vers sa pointe : le dessin de profil la
    # montre devant la joue, pas plaquée dessus. L'avance croît en u².
    u = np.linspace(0, 1, N)
    d = d - AVANCE * u * u
    return np.stack([x, d, Y], 1), (Yf.min(), Yf.max())


def poser_sur_crane(C, V, T):
    """Chaque station reste au-dessus du crâne, avec le jeu de la coque.

    C'est ce qui fait un arc posé sur la surface plutôt qu'une corde qui la
    traverse — la correction que Louis a demandée sur toutes les vues."""
    C = C.copy()
    corrige = 0
    for i, (x, d, Y) in enumerate(C):
        seg = coupe(V, T, int(round(Y)))
        if not len(seg):
            continue
        r = float(np.hypot(x, d))
        if r < 1e-6:
            continue
        th = np.degrees(np.arctan2(x, -d))
        rc = rayon(seg, th)
        if np.isnan(rc):
            continue
        if r < rc + JEU:
            C[i, :2] = np.array([x, d]) / r * (rc + JEU)
            corrige += 1
    return C, corrige


def construire():
    V, T = lire_glb(str(GLB), "Tete")
    C, plages = guide(V, T)
    C, corrige = poser_sur_crane(C, V, T)

    u = np.linspace(0, 1, N)
    occ = np.interp(u, np.linspace(0, 1, len(OCCUPATION)), OCCUPATION)
    dispo = np.interp(u, np.linspace(0, 1, len(DISPONIBLE)), DISPONIBLE)
    hw = dispo / 2 * occ                       # demi-largeur
    ht = hw * PLAT                             # demi-épaisseur

    # « dehors » : le côté de la mèche qui prend la lumière, donc celui dont on
    # voit la largeur. À la racine la mèche est plaquée et ce côté est radial,
    # comme la normale du crâne. Vers la pointe elle pend DEVANT le visage et
    # présente sa face au spectateur : « dehors » bascule alors vers l'avant.
    # Sans ce basculement, la largeur de la mèche se projetait par la tranche et
    # la mèche se lisait comme un fil.
    radial = np.zeros((N, 3))
    radial[:, :2] = C[:, :2] / np.maximum(np.linalg.norm(C[:, :2], axis=1, keepdims=True), 1e-9)
    avant = np.zeros((N, 3))
    avant[:, 1] = -1.0
    w = (u * u)[:, None]
    dehors = radial * (1 - w) + avant * w
    dehors /= np.maximum(np.linalg.norm(dehors, axis=1, keepdims=True), 1e-9)

    Vr, Fr = ruban(C, hw, ht, dehors)
    return Vr, Fr, C, hw, corrige, plages


def metres(P):
    P = np.asarray(P, float)
    return np.stack([P[..., 0] * S_, P[..., 1] * S_ - .0156, 1.502 + (763 - P[..., 2]) * S_], -1)


def ecrire_obj(V, F, chemin):
    M = metres(V)
    with open(chemin, "w") as f:
        f.write("# meche A3, essai 15 (cheveux_meche_a3.py)\n")
        for p in M:
            f.write(f"v {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n")
        for q in F:
            f.write("f " + " ".join(str(k + 1) for k in q) + "\n")


def controle(Vr, Fr):
    """Ce qui se voit : la mèche déborde-t-elle du dessin des cheveux ?

    Pour une pièce seule, « ce qui manque » n'a pas de sens : les huit autres
    ne sont pas construites. Seul « en trop » compte, et il doit être nul : une
    mèche qui sort de la chevelure dessinée est fausse, quoi qu'il arrive."""
    import cv2
    from cheveux_releve import AX, AXD, AXQ, PX, REP, cheveux_seuls, F2P, F2Q, similitude

    planche = cv2.imread(str(R / "sources/dessins/planche-tete.png"))
    s, t, _ = similitude(REP["face"])
    res = {}
    vues = []
    # Le profil DESSINÉ est le profil gauche ; A3 est du côté droit de Mira,
    # donc cachée par la tête. La projeter dessus donnait 47 % « en trop » qui
    # ne voulaient rien dire : le contrôle ignore l'occlusion. On ne garde que
    # les deux vues où la mèche est réellement visible.
    for vue, (x0, x1) in (("face", (60, 470)), ("q", (470, 890))):
        sv, tv, _ = similitude(REP[vue])
        dessin = cheveux_seuls(vue, planche[:445])[:443, x0:x1]
        im = planche[:443, x0:x1].copy()
        # tête -> pixels de planche : l'inverse exact de cheveux_releve.recale
        if vue == "face":
            u, Y = Vr[:, 0] + AX, Vr[:, 2]
        elif vue == "q":
            u, Y = Vr[:, 0] + AXQ, F2Q(Vr[:, 2])
        else:
            u, Y = Vr[:, 1] + PX, F2P(Vr[:, 2])
        X = (u - tv[0]) / sv - x0
        Yp = (Y - tv[1]) / sv
        peint = np.zeros(dessin.shape, np.uint8)
        for q in Fr:
            poly = np.array([[X[k], Yp[k]] for k in q], np.int32)
            cv2.fillConvexPoly(peint, poly, 1)
        peint = peint > 0
        trop = peint & ~dessin
        res[vue] = (100 * trop.sum() / max(peint.sum(), 1), int(peint.sum()))
        im[peint & dessin] = (70, 190, 90)
        im[trop] = (60, 60, 235)
        c, _ = cv2.findContours(dessin.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(im, c, -1, (40, 190, 40), 1, cv2.LINE_AA)
        cv2.putText(im, vue, (12, 430), cv2.FONT_HERSHEY_SIMPLEX, .62, (30, 30, 30), 2, cv2.LINE_AA)
        vues.append(im)
    bande = np.hstack([cv2.resize(v, (420, 443)) for v in vues])
    bas = np.full((84, bande.shape[1], 3), 248, np.uint8)
    txt = [
        "Meche A3 seule, essai 15. VERT = la meche tombe sur les cheveux dessines. ROUGE = elle en sort.",
        "« Ce qui manque » n'est pas mesure : les huit autres pieces n'existent pas encore.",
        "Contour vert fin = le masque du dessin. S'il ne suit pas le dessin, les chiffres ne valent rien.",
    ]
    for i, tt in enumerate(txt):
        cv2.putText(bas, tt, (14, 22 + i * 20), cv2.FONT_HERSHEY_SIMPLEX, .44, (30, 30, 30), 1, cv2.LINE_AA)
    cv2.imwrite(str(CONTROLE), np.vstack([bande, bas]))
    return res


def main():
    Vr, Fr, C, hw, corrige, plages = construire()
    ecrire_obj(Vr, Fr, OBJ)
    mm = S_ * 1000
    print(f"{OBJ} écrit : {len(Vr)} sommets, {len(Fr)} faces")
    print(f"guide : {N} stations, hauteurs {plages[0]:.0f}–{plages[1]:.0f} (relevé de face)")
    print(f"posé sur le crâne : {corrige} stations sur {N} remontées au-dessus de la tête")
    print(f"largeur : racine {2 * hw[0] * mm:.1f} mm, "
          f"maximum {2 * hw.max() * mm:.1f} mm à u={np.argmax(hw) / (N - 1):.2f}, "
          f"pointe {2 * hw[-1] * mm:.1f} mm")
    print("\nCONTROLE — la mèche sort-elle du dessin des cheveux ?")
    for vue, (trop, aire) in controle(Vr, Fr).items():
        print(f"  {vue:7} en trop {trop:5.1f} %   ({aire} px couverts)")
    print(CONTROLE, "écrit")


if __name__ == "__main__":
    main()

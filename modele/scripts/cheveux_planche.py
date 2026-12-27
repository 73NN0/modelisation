#!/usr/bin/env python3
"""La planche de jugement : une ligne par état, une colonne par angle.

    python3 cheveux_planche.py sortie.png  nom1=a.obj[,b.obj]  nom2=c.obj ...

Demandée par Louis le 27 décembre : « je ne pige pas ce que je dois comprendre
de Mira-arriere-essai14.png ». Les planches précédentes montraient trois vues
grises isolées, à comparer de mémoire avec le dessin. Ici le dessin est la
première ligne et chaque essai est une ligne au-dessous, au même cadrage et au
même angle : la comparaison se fait en descendant la colonne.

La forme vient de la planche trouvée par Louis
(sources/references-externes/planche-controles-vrm/) : ses cases
`head_compare` et `compare2` sont des grilles versions × angles, une ligne par
version.

Les colonnes sont les six vues de cheveux_rendu.py. Les quatre premières sont
dessinées dans sources/dessins/planche-tete.png. Les deux dernières n'y sont
pas, mais elles ne sont PAS sans référence pour autant — c'était une erreur
répétée pendant trois jours, corrigée le 27 décembre :
  - profil droit : sources/dessins/corps-profil-droit.png, un dessin d'origine
    (petit, tête d'environ 110 px), plus les deux vues générées d'Astra dans
    sources/astra/9-vues-manquantes/ ;
  - trois quarts arrière : aucun dessin, seulement les vues générées d'Astra.
Avant d'écrire qu'un angle n'a pas de source, ouvrir atelier/CATALOGUE-VUES.md
ou lancer python3 outils/vues.py --angle <angle>.

Les deux dernières lignes sont les contrôles de profondeur (cheveux_passes.py) :
normales et profondeur en fausses couleurs. Un pan plat devient un aplat de
couleur ; un écart se situe au lieu d'être un pourcentage.

Demande Blender pour la ligne couleur (il est dans le système, pas dans le
flake : lancé par `blender --background --python cheveux_rendu.py`). Les deux
lignes de contrôle, elles, sont calculées en numpy et restent disponibles sans
lui.
"""
import pathlib
import subprocess
import sys
import tempfile

import cv2
import numpy as np

import cheveux_passes as cp
from cheveux_crane import S_
from cheveux_releve import AX, AXD, AXQ, PX, REP, similitude

R = pathlib.Path(__file__).resolve().parent.parent.parent
ICI = pathlib.Path(__file__).resolve().parent
PLANCHE = R / "sources/dessins/planche-tete.png"
GLB = R / "modele/mira.glb"

# Les six vues de cheveux_rendu.py, et l'axe de chaque vue dessinée sur la
# rangée du haut de la planche. None = pas de dessin pour cet angle.
COLONNES = [("face", "face", AX), ("q", "q", AXQ), ("profil", "profil", PX),
            ("dos", "dos", AXD), ("profil_d", "profil_d", None),
            ("arriere_d", "arriere_d", None), ("dessus", "dessus", None)]

# Les trois dernières colonnes ne sont pas sur la planche de tête, mais elles
# ONT des sources — c'est tout l'objet de atelier/CATALOGUE-VUES.md. Laisser
# leurs cases vides revenait à répéter l'erreur que ce catalogue corrige.
# Aucune de ces trois images ne porte de repère de recalage : on les montre
# telles quelles, recadrées à la main, et la planche le dit en toutes lettres.
#   (chemin, part de l'image, ce que c'est)
AUTRES = {
    "profil_d": (R / "sources/dessins/corps-profil-droit.png", "tete",
                 "dessin, non recale"),
    "arriere_d": (R / "sources/astra/9-vues-manquantes/profil-droit-et-trois-quarts-arriere-1.png",
                  "droite", "genere, non recale"),
    "dessus": (R / "sources/astra/8-raie-dessus/raie-dessus-dessin.png",
               "droite", "genere, non recale"),
}
CASE = 300          # côté d'une case dans la planche finie


def cadre_du_dessin(vue, axe):
    """Le dessin recadré comme le rendu : même centre, même échelle.

    Le rendu est orthographique, 0,36 m sur 600 px, centré sur (0, −0,0156, 1,60).
    La planche est en pixels de la rangée du haut. On passe de l'un à l'autre par
    la similitude de cheveux_releve (rangée haute → rangée basse) et par S_, qui
    donne les mètres par pixel de la rangée basse."""
    if vue in AUTRES:
        chemin, part, _quoi = AUTRES[vue]
        d = cv2.imread(str(chemin))
        if d is None:
            return None
        h, w = d.shape[:2]
        if part == "droite":
            d = d[:, w // 2:]
        elif part == "tete":
            # corps entier : la tête occupe le haut. Carré centré sur elle,
            # mesuré à l'œil sur corps-profil-droit.png (576 x 1408).
            d = d[0:int(h * .16), :]
            c = d.shape[1] // 2
            k = d.shape[0] // 2
            d = d[:, max(0, c - k):c + k]
        return cv2.resize(d, (CASE, CASE), interpolation=cv2.INTER_AREA)
    im = cv2.imread(str(PLANCHE))[:443]
    s, t, _ = similitude(REP["face" if vue == "dos" else vue])
    # centre de la caméra, en pixels de la rangée du bas : x = axe, Y par vers_px
    Yb = 763 - (1.60 - 1.502) / S_
    Yh = (Yb - t[1]) / s
    # AXD est relevé sur la rangée du HAUT (cheveux_releve.py:88), contrairement
    # à AX, PX et AXQ qui sont sur la rangée du bas : au premier essai, le dos
    # passait par la similitude et la vue sortait décalée d'une centaine de pixels
    xh = axe if vue == "dos" else (axe - t[0]) / s
    # demi-côté du cadre, en pixels de la rangée du haut
    demi = (cp.ORTHO / 2) / S_ / s
    x0, y0 = int(round(xh - demi)), int(round(Yh - demi))
    n = int(round(2 * demi))
    bloc = np.full((n, n, 3), 246, np.uint8)
    sx0, sy0 = max(0, x0), max(0, y0)
    sx1, sy1 = min(im.shape[1], x0 + n), min(im.shape[0], y0 + n)
    if sx1 > sx0 and sy1 > sy0:
        bloc[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = im[sy0:sy1, sx0:sx1]
    return cv2.resize(bloc, (CASE, CASE), interpolation=cv2.INTER_AREA)


def rendu_couleur(objs, prefixe, dossier):
    """Les six vues en couleur, par Blender. Rend un dict vue -> image."""
    # cheveux_rendu.py n'accepte qu'un OBJ : on les fusionne en un seul fichier
    fusion = pathlib.Path(dossier) / f"{prefixe}.obj"
    V, F, o = [], [], 0
    for c in objs:
        v, f = cp.lire_obj(c)
        V.append(v)
        F.append(f + o)
        o += len(v)
    V, F = np.vstack(V), np.vstack(F)
    with open(fusion, "w") as fh:
        for p in V:
            fh.write(f"v {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n")
        for q in F:
            fh.write(f"f {q[0] + 1} {q[1] + 1} {q[2] + 1}\n")
    out = str(pathlib.Path(dossier) / prefixe)
    r = subprocess.run(["blender", "--background", "--python", str(ICI / "cheveux_rendu.py"),
                        "--", str(GLB), str(fusion), out],
                       capture_output=True, text=True, timeout=600)
    images = {}
    for nom, _, _ in COLONNES:
        p = pathlib.Path(f"{out}_{nom}.png")
        if p.exists():
            im = cv2.imread(str(p), cv2.IMREAD_UNCHANGED)
            if im is not None and im.shape[2] == 4:      # fond transparent -> crème
                a = im[:, :, 3:4] / 255.0
                im = (im[:, :, :3] * a + 246 * (1 - a)).astype(np.uint8)
            images[nom] = cv2.resize(im, (CASE, CASE), interpolation=cv2.INTER_AREA)
    if not images:
        print("Blender n'a rien rendu :", r.stderr[-400:], file=sys.stderr)
    return images


def ligne(titre, cases, h=CASE):
    """Une rangée de la planche : son titre à gauche, puis les cases."""
    larg = 128
    bande = np.full((h, larg, 3), 252, np.uint8)
    for i, mot in enumerate(titre.split()):
        cv2.putText(bande, mot, (10, 30 + i * 24), cv2.FONT_HERSHEY_SIMPLEX, .62,
                    (30, 30, 30), 2, cv2.LINE_AA)
    out = [bande]
    for c in cases:
        out.append(c if c is not None else np.full((h, CASE, 3), 252, np.uint8))
    return np.hstack(out)


def planche(sortie, etats):
    """etats : liste (nom de ligne, [chemins OBJ])."""
    with tempfile.TemporaryDirectory() as d:
        rangees = []

        # en-tête : le nom de chaque colonne
        larg = 128
        tete = [np.full((44, larg, 3), 252, np.uint8)]
        for nom, dessin, _ in COLONNES:
            c = np.full((44, CASE, 3), 252, np.uint8)
            t = nom if nom not in AUTRES else f"{nom}  ({AUTRES[nom][2]})"
            cv2.putText(c, t, (12, 30), cv2.FONT_HERSHEY_SIMPLEX, .62, (30, 30, 30), 2, cv2.LINE_AA)
            tete.append(c)
        rangees.append(np.hstack(tete))

        # ligne 1 : le dessin
        rangees.append(ligne("dessin", [cadre_du_dessin(d, a) if d else None
                                        for _, d, a in COLONNES]))

        # une ligne couleur par état
        for nom, objs in etats:
            im = rendu_couleur(objs, nom.replace(" ", "_"), d)
            rangees.append(ligne(nom, [im.get(v) for v, _, _ in COLONNES]))

        # les deux contrôles de profondeur, sur le dernier état
        if etats:
            objs = etats[-1][1]
            cp.passes(objs, d, "ctl", glb=str(GLB))
            for quoi in ("normales", "profondeur"):
                cases = []
                for v, _, _ in COLONNES:
                    p = pathlib.Path(d) / f"ctl_{quoi}_{v}.png"
                    cases.append(cv2.resize(cv2.imread(str(p)), (CASE, CASE),
                                            interpolation=cv2.INTER_AREA) if p.exists() else None)
                rangees.append(ligne(quoi, cases))

        grille = np.vstack(rangees)

    h = 116
    bas = np.full((h, grille.shape[1], 3), 248, np.uint8)
    txt = [
        "Une ligne par etat, une colonne par angle. Pour juger : descendre une colonne, du dessin vers l'essai.",
        "Les deux dernieres colonnes n'ont AUCUN dessin : aucun controle ne les mesure, elles se jugent a l'oeil.",
        "normales   : une teinte = une orientation. Une grande zone d'une seule teinte est un PAN PLAT.",
        "profondeur : chaud = proche, froid = loin. Sert a SITUER un ecart, pas a le resumer en pourcentage.",
        "Les deux controles portent sur le dernier etat de la grille.",
    ]
    for i, t in enumerate(txt):
        cv2.putText(bas, t, (14, 20 + i * 19), cv2.FONT_HERSHEY_SIMPLEX, .44, (30, 30, 30), 1, cv2.LINE_AA)
    cv2.imwrite(str(sortie), np.vstack([grille, bas]))
    print(sortie, "écrit :", grille.shape[1], "x", grille.shape[0] + h)


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__.splitlines()[2].strip())
    sortie = sys.argv[1]
    etats = []
    for a in sys.argv[2:]:
        nom, _, liste = a.partition("=")
        etats.append((nom, [p for p in liste.split(",") if p]))
    planche(sortie, etats)


if __name__ == "__main__":
    main()

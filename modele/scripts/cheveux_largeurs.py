#!/usr/bin/env python3
"""Relevé des largeurs : combien chaque pièce est large, et à quel endroit.

    python3 cheveux_largeurs.py     écrit planches/Mira-largeurs.png
                                    et    sources/essais/carte/largeurs.tsv

Suite de cheveux_carte.py, dont ce script reprend les trajets (LECTURE) sans
les modifier. La carte dit PAR OÙ passe chaque pièce ; ici on cherche COMBIEN
elle est large.

Pourquoi c'est l'étape qui manque. Le guide, ch. 11.3 :

    « racine étroite, milieu large, pointe fine.
      Une mèche de largeur constante fait saucisse. »

C'est la crainte de Louis sur la masse arrière, mot pour mot : « avec 6 mèches
on retrouve le côté PS2 et boudin aplati ». Le boudin ne vient pas du nombre de
mèches mais de leur largeur constante. Les essais 3 à 13 posaient des rubans de
largeur fixe, tous de la même largeur entre eux : deux erreurs, aucune liée au
nombre de pièces.

────────────────────────────────────────────────────────────────────────────
UNE MÉTHODE ESSAYÉE ET ABANDONNÉE, notée pour qu'on ne la refasse pas

Premier essai : isoler les traits sombres du dessin par un filtre chapeau-bas,
puis partir perpendiculairement au trajet jusqu'au premier trait de chaque
côté. En regardant la planche produite (règle 3 de « Mesurer »), c'est raté :
la moitié des rayons partent jusqu'à la butée sans rien rencontrer, et les
autres traversent plusieurs mèches.

La cause est intéressante et vaut pour toute la suite : SUR CE DESSIN, LES
MÈCHES INTÉRIEURES NE SONT PAS SÉPARÉES PAR DES TRAITS. Elles le sont par des
dégradés de valeur et par des reflets. Seul le contour extérieur de la
chevelure est tracé. Donc le dessin ne donne pas les bords intérieurs : les
chercher, c'est inventer.
────────────────────────────────────────────────────────────────────────────

CE QUI EST VRAIMENT MESURABLE, et qui est fait ici.

1. LES DENTS DU BORD BAS. Là où la chevelure se termine, le contour est
   festonné : une dent par mèche. La largeur d'une dent EST la largeur de la
   mèche à sa pointe, et le dessin la donne franchement. C'est la seule mesure
   de largeur honnête de toute la planche. [Mesuré]

2. L'ÉCARTEMENT DES TRAJETS. Deux pièces voisines se partagent l'espace entre
   leurs lignes médianes. À chaque station, on mesure la distance au trajet
   voisin le plus proche de chaque côté. C'est la largeur DISPONIBLE, celle
   que la mèche ne peut pas dépasser sans recouvrir sa voisine. [Mesuré]

3. CE QUI RESTE À TRANCHER : quelle fraction de l'espace disponible chaque
   mèche occupe, le long de son trajet. Le dessin ne le dit pas. C'est une
   hypothèse artistique, et elle doit rester visible comme telle plutôt que
   d'être noyée dans un chiffre. [Inference]
"""
import pathlib

import cv2
import numpy as np

from cheveux_carte import HAUT, LECTURE, PLANCHE, VUE, lisser

R = pathlib.Path(__file__).resolve().parent.parent.parent
SORTIE = R / "planches/Mira-largeurs.png"
TABLE = R / "sources/essais/carte/largeurs.tsv"

STATIONS = 9        # points de mesure par pièce, racine et pointe comprises
SOMBRE = 118        # au-dessous, le pixel est des cheveux (la peau est vert clair)
DENT_MINI = 5       # une dent plus étroite que cela est du bruit de tracé

# Où le bord bas est vraiment festonné : (x début, x fin, y haut, y bas).
# Hors de ces fenêtres, « le plus bas pixel sombre de la colonne » attrape la
# queue de cheval ou le contour du cou, et les dents trouvées sont du bruit.
# La vue de face n'y est pas : devant, les pointes de la frange se recouvrent
# en longueurs très inégales, ce n'est pas un feston et une largeur de dent n'y
# voudrait rien dire.
# La vue de trois quarts n'y est pas non plus : sa nuque est vue de biais et
# trop courte, la fenêtre essayée n'a pas trouvé trois dents de suite.
FESTON = {
    "profil": (1060, 1210, 230, 300),  # la nuque, derrière l'oreille
    "dos":    (1442, 1698, 200, 330),  # tout le bord bas, le plus net des quatre
}


def masque_cheveux(planche):
    """Les pixels de cheveux : plus sombres que la peau et que le fond."""
    gris = cv2.cvtColor(planche, cv2.COLOR_BGR2GRAY)
    m = (gris < SOMBRE).astype(np.uint8)
    # Referme les reflets blancs, qui trouent la masse et fabriqueraient de
    # fausses dents au milieu du bord bas. 7 px et non 15 : à 15, la fermeture
    # avalait aussi les encoches entre les pointes fines du bord, et le relevé
    # ne trouvait que les groupes de pointes.
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))


def dents(masque, fenetre):
    """Les dents du bord bas, dans la fenêtre (x0, x1, yh, yb).

    Pour chaque colonne, le plus bas pixel de cheveux de la fenêtre donne une
    courbe y(x) festonnée. Un CREUX de cette courbe (donc un y plus petit, le
    contour remonte) sépare deux dents ; la distance entre deux creux
    consécutifs est la largeur d'une dent.

    Rend la liste des dents et la courbe du bord, pour pouvoir tracer l'une et
    l'autre sur la planche de contrôle."""
    x0, x1, yh, yb = fenetre
    bord = np.full(x1 - x0, -1)
    for i, x in enumerate(range(x0, x1)):
        col = np.nonzero(masque[yh:yb, x])[0]
        if len(col):
            bord[i] = yh + col[-1]
    vus = bord >= 0
    if vus.sum() < 30:
        return [], bord
    y = np.where(vus, bord, np.nan).astype(float)
    # lissage court : le tracé saute d'un ou deux pixels d'une colonne à l'autre
    lisse = np.convolve(np.where(np.isnan(y), np.nanmean(y), y), np.ones(5) / 5, "same")
    creux = []
    for i in range(3, len(lisse) - 3):
        if not vus[i]:
            continue
        if lisse[i] < lisse[i - 3] and lisse[i] < lisse[i + 3]:
            if creux and i - creux[-1] < DENT_MINI:
                # deux creux collés : garder le plus profond, pas le premier venu
                if lisse[i] < lisse[creux[-1]]:
                    creux[-1] = i
                continue
            creux.append(i)
    larg = [(x0 + creux[j], x0 + creux[j + 1], creux[j + 1] - creux[j])
            for j in range(len(creux) - 1)]
    return larg, bord


def ecartements(points, voisins):
    """Distance au trajet voisin le plus proche, de chaque côté, par station."""
    c = lisser(points).astype(float)
    idx = np.linspace(0, len(c) - 1, STATIONS).round().astype(int)
    autres = [lisser(v).astype(float) for v in voisins]
    out = []
    for k, i in enumerate(idx):
        a, b = c[max(0, i - 3)], c[min(len(c) - 1, i + 3)]
        t = b - a
        n = np.array([-t[1], t[0]])
        if np.hypot(*n) < 1e-6:
            continue
        n /= np.hypot(*n)
        p = c[i]
        g = d = np.inf
        for q in autres:
            v = q - p
            dist = np.hypot(v[:, 0], v[:, 1])
            j = int(dist.argmin())
            cote = float(np.dot(v[j], n))
            if cote < 0:
                g = min(g, dist[j])
            else:
                d = min(d, dist[j])
        out.append({"station": k, "u": k / (STATIONS - 1),
                    "x": float(p[0]), "y": float(p[1]),
                    "nx": float(n[0]), "ny": float(n[1]),
                    "g": g, "d": d})
    return out


def main():
    planche = cv2.imread(str(PLANCHE))
    if planche is None:
        raise SystemExit(f"planche introuvable : {PLANCHE}")
    planche = planche[:HAUT]
    masque = masque_cheveux(planche)
    im = planche.copy()

    lignes = ["# écartement des trajets : distance au trajet voisin, par station",
              "vue\tpiece\tstation\tu\tx\ty\tgauche\tdroite\tdisponible"]
    for vue, d in LECTURE.items():
        pieces = d["pieces"]
        for nom, _rang, couleur, points in pieces:
            voisins = [p for n2, _r, _c, p in pieces if n2 != nom]
            for s in ecartements(points, voisins):
                g = min(s["g"], 60.0)
                dd = min(s["d"], 60.0)
                lignes.append(f"{vue}\t{nom}\t{s['station']}\t{s['u']:.3f}\t"
                              f"{s['x']:.1f}\t{s['y']:.1f}\t{g:.1f}\t{dd:.1f}\t"
                              f"{(g + dd) / 2:.1f}")
                # la moitié de l'écartement de chaque côté : l'espace disponible
                a = (int(s["x"] - s["nx"] * g / 2), int(s["y"] - s["ny"] * g / 2))
                b = (int(s["x"] + s["nx"] * dd / 2), int(s["y"] + s["ny"] * dd / 2))
                cv2.line(im, a, b, (255, 255, 255), 5, cv2.LINE_AA)
                cv2.line(im, a, b, couleur, 2, cv2.LINE_AA)

    lignes += ["", "# dents du bord bas : largeur réelle d'une mèche à sa pointe",
               "vue\tdent\tx_debut\tx_fin\tlargeur"]
    resume = {}
    for vue, fen in FESTON.items():
        larg, bord = dents(masque, fen)
        x0 = fen[0]
        # le bord suivi, en blanc : si cette courbe ne longe pas le dessin,
        # les largeurs qui en sortent ne valent rien (règle 6 de « Mesurer »)
        suivi = [(x0 + i, int(b)) for i, b in enumerate(bord) if b >= 0]
        if len(suivi) > 1:
            cv2.polylines(im, [np.array(suivi, np.int32)], False, (250, 250, 250), 2, cv2.LINE_AA)
        for i, (a, b, w) in enumerate(larg):
            lignes.append(f"{vue}\t{i}\t{a}\t{b}\t{w}")
            ya = int(bord[a - x0]) if bord[a - x0] >= 0 else fen[3]
            yb_ = int(bord[b - x0]) if bord[b - x0] >= 0 else fen[3]
            cv2.line(im, (a, ya + 11), (b, yb_ + 11), (255, 255, 255), 6, cv2.LINE_AA)
            cv2.line(im, (a, ya + 11), (b, yb_ + 11), (30, 30, 210), 2, cv2.LINE_AA)
            cv2.line(im, (a, ya + 4), (a, ya + 18), (30, 30, 210), 2, cv2.LINE_AA)
            cv2.line(im, (b, yb_ + 4), (b, yb_ + 18), (30, 30, 210), 2, cv2.LINE_AA)
        if larg:
            w = sorted(x[2] for x in larg)
            resume[vue] = (len(larg), w[0], w[len(w) // 2], w[-1])

    TABLE.parent.mkdir(parents=True, exist_ok=True)
    TABLE.write_text("\n".join(lignes) + "\n", "utf-8")

    h = 122
    bas = np.full((h, im.shape[1], 3), 248, np.uint8)
    txt = [
        "Releve des LARGEURS. Deux mesures, et une seule des deux est une vraie largeur de meche.",
        "SEGMENTS DE COULEUR = l'ecartement des trajets : la place DISPONIBLE entre deux pieces voisines.",
        "   Une meche ne peut pas depasser cela sans recouvrir sa voisine. Ce n'est pas sa largeur, c'est son plafond.",
        "BARRES ROUGES EN BAS = les dents du bord bas, mesurees sur le contour. La largeur d'une dent EST",
        "   la largeur de la meche a sa pointe : c'est la seule largeur que le dessin donne franchement.",
        "Les bords interieurs des meches n'existent pas sur ce dessin : ce sont des degrades, pas des traits.",
    ]
    for i, t in enumerate(txt):
        cv2.putText(bas, t, (14, 20 + i * 18), cv2.FONT_HERSHEY_SIMPLEX, .44, (30, 30, 30), 1, cv2.LINE_AA)
    cv2.imwrite(str(SORTIE), np.vstack([im, bas]))

    print(SORTIE, "écrit")
    print(TABLE, "écrit")
    print(f"\n{'vue':8} {'dents':>6} {'mini':>6} {'median':>7} {'maxi':>6}   (largeur en px de planche)")
    for vue, (n, a, m, b) in resume.items():
        print(f"{vue:8} {n:6} {a:6} {m:7} {b:6}")


if __name__ == "__main__":
    main()

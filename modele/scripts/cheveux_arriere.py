#!/usr/bin/env python3
"""La masse arrière, en NAPPE creusée de sillons. Premier essai de construction.

    python3 cheveux_arriere.py      écrit cheveux_arriere.obj (local, ignoré par git)
                                    et    planches/Mira-arriere-essai14.png

Répond à la question que Louis pose le 27 décembre :

    « J'ai peur que sur 1 bloc bah ce n'est pas déformable et c'est du cache
      misère ; de l'autre avec 6 mèches on retrouve le côté PS2 et boudin
      aplati. »

Les deux craintes sont justes, et il y a une troisième voie. character-3d
(atelier/REFERENCES-DIFF.md:85) classe chaque paire de bords voisins en
CONTACT, RECOUVREMENT ou FENTE. Six mèches dont les bords sont en contact
forment UNE SEULE surface creusée de six sillons : ni un bloc lisse, ni six
boudins séparés. Chaque mèche garde son identité — on peut la montrer, la
soulever, la déformer — mais la surface ne se casse pas entre elles.

Ce qui empêche le boudin, ce n'est pas le nombre de mèches, c'est la largeur
variable. Guide ch. 11.3 : « racine étroite, milieu large, pointe fine. Une
mèche de largeur constante fait saucisse. » Et c'est maintenant MESURÉ, pas
supposé : voir atelier/carte-cheveux.md.

CE QUI VIENT DU DESSIN, ET CE QUI N'EN VIENT PAS

[Mesuré] Les six trajets, relevés par Louis sur les lignes claires du dessin
         (sources/louis/41), puis recalés par cheveux_releve.recale.
[Mesuré] Le point d'attache, corrigé deux fois par Louis et vérifié sur le
         dessin : x 1528 en pixels de planche.
[Mesuré] Le bord bas festonné : onze dents de 4,9 à 22,9 mm, médiane 15,5
         (sources/essais/carte/largeurs.tsv).
[Mesuré] Le crâne V21, qui donne le rayon sous la nappe.
[Inference] L'épaisseur de la nappe et la profondeur des sillons. Réglages EP et
         CREUX ci-dessous, à montrer à Louis plutôt qu'à cacher. Dit ici le
         25 décembre : « le dessin n'a ni vue de dessus ni coupe ». C'était
         faux pour la vue de dessus — sources/astra/8-raie-dessus/ en contient
         une, et c'est le contrôle qui manquait à ces deux réglages.

LA FORME D'UN SILLON. Entre deux sillons voisins, la surface se bombe. Le profil
est celui de character-3d, 4u(1−u) : nul sur les deux bords, maximal au milieu.
C'est lui qui fait que deux mèches en contact se raccordent sans arête vive. Un
profil plat donnerait des facettes ; un demi-cercle donnerait des boudins.
"""
import pathlib

import numpy as np

from cheveux_crane import S_, coupe, lire_glb
from cheveux_releve import recale

R = pathlib.Path(__file__).resolve().parent.parent.parent
GLB = R / "modele/mira.glb"
OBJ = pathlib.Path(__file__).resolve().parent / "cheveux_arriere.obj"
SORTIE = R / "planches/Mira-arriere-essai14.png"

NCOL, NLIG = 96, 32      # colonnes autour de la tête, lignes de descente
EP = 26.0                # [Inference] profondeur maximale d'un sillon, px (environ 21 mm).
                         # Ce n'est plus l'épaisseur de la nappe : celle-ci est MESURÉE,
                         # elle vient de l'enveloppe relevée par cheveux_coque.cibles().
CREUX = 0.32             # [Inference] part de l'épaisseur retirée au fond d'un sillon.
                         # 0,55 au premier essai : six cannelures regulieres et profondes,
                         # exactement le boudin que Louis redoute. Regarde, puis baisse.
JEU = 3.0                # écart minimal au crâne, px (environ 2,5 mm) — repris de cheveux_coque

# Les six sillons, relevés par Louis sur les lignes claires du dessin de dos
# (sources/louis/41) puis repris dans cheveux_carte.LECTURE['dos']. Ici on ne
# garde que la naissance et la pointe de chacun : entre les deux, le sillon
# suit la surface du crâne, c'est la correction « des arcs, pas des cordes ».
ATTACHE = (1528, 108)
# La nappe ne part pas de l'attache mais du HAUT de la masse : le contrôle de
# dos montrait une bande bleue de 25 px en haut, la masse de cheveux montant
# plus haut que l'élastique. Les sillons, eux, convergent bien vers l'attache.
SOMMET = (1528, 82)
SILLONS = [(1489, 264), (1531, 256), (1566, 261), (1603, 254), (1632, 264), (1668, 280)]

# Bord bas : les onze dents mesurées au dos (sources/essais/carte/largeurs.tsv),
# en pixels de planche. Une dent va d'un creux au suivant ; sa pointe descend
# plus bas que ses deux creux. On relève ici les creux, et la profondeur de
# chaque dent sous la ligne des creux.
# [Mesuré] largeurs des dents ; [Inference] la profondeur, que le relevé ne
# donne pas directement : prise égale à 40 % de la largeur de la dent, ce qui
# donne des pointes nettes sans les rendre filiformes.
CREUX_X = [1448, 1468, 1487, 1505, 1524, 1542, 1560, 1580, 1606, 1632, 1660, 1690]
POINTE = 0.55


def angle_de_x(V, T, Y, u, cache):
    """Angle theta (en degres, 180 = derriere) dont le point du crane, a la
    hauteur Y, se projette en abscisse u sur la vue de dos.

    Sur la moitie arriere, x(theta) decroit de +r a -r : l'inversion est une
    simple interpolation. C'est une projection orthographique inverse, exacte
    pour un point pose sur le crane."""
    Yk = int(round(Y))
    if Yk not in cache:
        seg = coupe(V, T, Yk)
        th = np.arange(90, 271, 3.0)
        from cheveux_crane import rayon
        r = np.array([rayon(seg, t) if len(seg) else np.nan for t in th])
        ok = ~np.isnan(r)
        cache[Yk] = (th[ok], (r[ok] * np.sin(np.radians(th[ok]))))
    th, x = cache[Yk]
    if len(th) < 2:
        return 180.0
    # x decroit quand theta croit : on inverse en retournant les deux tableaux
    return float(np.interp(u, x[::-1], th[::-1]))


def bord_bas(V, T, cache):
    """Hauteur du bord bas par angle : la ligne des creux, puis les dents.

    Rend une fonction theta -> Y. La ligne des creux est prise sur le dessin
    (les onze creux mesures) ; entre deux creux la pointe descend."""
    creux = []
    for x in CREUX_X:
        u, Y = recale("dos", x, 300.0)      # hauteur provisoire, corrigee juste apres
        creux.append((x, u))
    # hauteur reelle du bord a chaque creux : relevee sur le dessin au meme x
    # (le contour suivi par cheveux_largeurs.dents), approchee ici par la
    # courbe du bord mesuree a la construction de la table
    # Hauteurs relevées sur le contour suivi par cheveux_largeurs.dents. Au
    # premier essai elles s'arrêtaient à la ligne des creux et le contrôle
    # laissait les pointes claires en bleu : les pointes descendent plus bas.
    ys = np.array([274, 280, 288, 296, 302, 304, 302, 296, 288, 280, 270, 260], float)
    th, Yc = [], []
    for (x, u), y in zip(creux, ys):
        _, Y = recale("dos", x, y)
        th.append(angle_de_x(V, T, Y, u, cache))
        Yc.append(Y)
    th = np.array(th)
    Yc = np.array(Yc)
    o = np.argsort(th)
    th, Yc = th[o], Yc[o]

    def f(t):
        t = np.asarray(t, float)
        base = np.interp(t, th, Yc, left=Yc[0], right=Yc[-1])
        # la dent : entre deux creux, on descend d'une fraction de la largeur
        d = np.zeros_like(base)
        for k in range(len(th) - 1):
            a, b = th[k], th[k + 1]
            dans = (t >= a) & (t <= b)
            if not dans.any():
                continue
            u = (t[dans] - a) / max(b - a, 1e-6)
            larg = abs(b - a) / 180 * np.pi * 110        # largeur approchee en px
            d[dans] = 4 * u * (1 - u) * larg * POINTE
        return base + d
    return f


def sillons_en_angle(V, T, cache, Ys):
    """Position angulaire de chaque sillon, a chaque hauteur de la grille.

    Chaque sillon part de l'attache et rejoint sa pointe. Entre les deux, on
    interpole en ANGLE et non en pixels d'image : c'est ce qui fait un arc
    pose sur le crane plutot qu'une corde qui le traverse."""
    u0, Y0 = recale("dos", *ATTACHE)
    t0 = angle_de_x(V, T, Y0, u0, cache)
    out = []
    for x, y in SILLONS:
        u1, Y1 = recale("dos", x, y)
        t1 = angle_de_x(V, T, Y1, u1, cache)
        # Le sillon prend presque tout son ecart sur le premier tiers, puis
        # descend verticalement : c'est la forme des arcs de Louis
        # (sources/louis/41), qui arrivent en bas a la verticale.
        # Avec une racine carree, l'ecart continuait jusqu'en bas et les
        # sillons sortaient en bandes diagonales au travers de la nuque.
        w = np.clip((Ys - Y0) / max(Y1 - Y0, 1e-6), 0, 1)
        out.append(t0 + (t1 - t0) * (1 - (1 - w) ** 2.5))
    return np.array(out)          # (6, NLIG+1)


def profil_sillon(t, ths):
    """Bombé de la surface à l'angle t, entre les sillons ths : 0 au fond d'un
    sillon, 1 au milieu de deux sillons.

    Le profil est celui de character-3d, 4u(1−u) : nul sur les deux bords,
    maximal au milieu. C'est lui qui raccorde deux mèches en contact sans arête
    vive. Un profil plat donnerait des facettes, un demi-cercle des boudins."""
    ths = np.sort(ths)
    if t <= ths[0] or t >= ths[-1]:
        # au-dela du dernier sillon, la surface remonte vers l'enveloppe
        d = min(abs(t - ths[0]), abs(t - ths[-1]))
        return min(d / 12.0, 1.0)
    k = int(np.searchsorted(ths, t)) - 1
    a, b = ths[k], ths[k + 1]
    u = (t - a) / max(b - a, 1e-9)
    return 4 * u * (1 - u)


def construire():
    """La nappe : l'enveloppe MESURÉE sur le dessin, creusée aux sillons.

    Premier essai : rayon du crâne plus une épaisseur constante de 12 px. Le
    contrôle de dos a montré une couronne bleue tout autour, large de 20 px :
    la masse du dessin est bien plus épaisse que le crâne, jusqu'à 50 px sur
    les côtés. Une épaisseur supposée ne pouvait pas marcher.

    L'enveloppe vient donc de cheveux_coque.cibles(), qui la relève sur les
    quatre vues. C'est la décision de Louis du 25 décembre, rappelée dans
    AGENTS.md : « cheveux_coque.py ne donne que le volume à remplir », la coque
    n'est plus une pièce visible mais le volume cible. Ici elle est l'enveloppe
    extérieure, et les sillons la sculptent vers l'intérieur."""
    V, T = lire_glb(str(GLB), "Tete")
    cache, cache_seg = {}, {}
    from cheveux_coque import N_AR, cibles
    from cheveux_crane import rayon

    C = cibles()
    Yc = C[:, 0]

    def cible(col, Y):
        ok = ~np.isnan(C[:, col])
        return np.interp(Y, Yc[ok], C[ok, col], left=0)

    _, Y0 = recale("dos", *SOMMET)
    fb = bord_bas(V, T, cache)
    th = np.linspace(92, 268, NCOL)        # on s'arrete au niveau des oreilles
    Ybas = fb(th)

    pts = np.zeros((NLIG + 1, NCOL, 3))
    Ys_moyen = Y0 + (Ybas.mean() - Y0) * np.linspace(0, 1, NLIG + 1)
    ths = sillons_en_angle(V, T, cache, Ys_moyen)

    for j, t in enumerate(th):
        a = np.radians(t)
        sx, cy = np.sin(a), -np.cos(a)     # cy > 0 derriere
        for i in range(NLIG + 1):
            w = i / NLIG
            # chaque colonne descend jusqu'a SON bord bas, jamais une decoupe
            # ligne par ligne (erreur des essais 1 et 2)
            Y = Y0 + (Ybas[j] - Y0) * w
            # enveloppe : superellipse entre la demi-largeur du cote et
            # l'arriere, exactement comme la coque
            ax = cible(1 if sx >= 0 else 2, Y)
            b = cible(4, Y)
            env = 1 / (((abs(sx) / max(ax, 1e-3)) ** N_AR
                        + (abs(cy) / max(b, 1e-3)) ** N_AR) ** (1 / N_AR))
            # le sillon creuse l'enveloppe vers l'interieur
            creux = CREUX * EP * (1 - profil_sillon(t, ths[:, i]))
            # a l'attache, pas de sillon : la nappe y est lisse, sinon un
            # bourrelet se forme autour de l'elastique
            creux *= np.clip(w / 0.18, 0, 1)
            r = env - creux
            Yk = int(round(Y))
            # cache distinct de celui de angle_de_x, qui y range des couples
            # (angles, abscisses) et non des segments de coupe
            if Yk not in cache_seg:
                cache_seg[Yk] = coupe(V, T, Yk)
            seg = cache_seg[Yk]
            rc = rayon(seg, t) if seg is not None and len(seg) else np.nan
            if not np.isnan(rc):
                r = max(r, rc + JEU)       # jamais dans le crane
            pts[i, j] = (r * sx, r * cy, Y)
    return pts, ths, th


def maillage(pts):
    n, m, _ = pts.shape
    V = pts.reshape(-1, 3)
    F = []
    for i in range(n - 1):
        for j in range(m - 1):
            a, b = i * m + j, i * m + j + 1
            F.append((a, b, b + m, a + m))
    return V, F


def metres(P):
    P = np.asarray(P, float)
    return np.stack([P[..., 0] * S_, P[..., 1] * S_ - .0156, 1.502 + (763 - P[..., 2]) * S_], -1)


def ecrire_obj(V, F, chemin):
    M = metres(V)
    with open(chemin, "w") as f:
        f.write("# masse arriere, nappe a six sillons (cheveux_arriere.py)\n")
        for p in M:
            f.write(f"v {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}\n")
        for q in F:
            f.write("f " + " ".join(str(k + 1) for k in q) + "\n")


def apercu(pts, ths, th, chemin):
    """Trois vues en gris, calculees sans Blender : on regarde la forme tout de
    suite au lieu d'attendre un rendu. Eclairage de Lambert, une seule lumiere."""
    import cv2
    V, F = maillage(pts)
    H = 560
    vues = []
    # Normales par SOMMET, calculees sur la grille : sans elles, chaque quad
    # prend sa propre teinte et l'apercu montre un escalier de facettes qui
    # n'existe pas dans la forme. On ne juge pas une forme sur un defaut du
    # rendu (c'est la regle 6 de « Mesurer » : verifier le controle lui-meme).
    n, m, _ = pts.shape
    du = np.gradient(pts, axis=1)
    dv = np.gradient(pts, axis=0)
    Nv = np.cross(du, dv).reshape(-1, 3)
    Nv /= np.maximum(np.linalg.norm(Nv, axis=1, keepdims=True), 1e-12)
    # la camera regarde depuis -y, donc depuis l'AVANT : pour voir le dos il faut
    # tourner de 180 degres. Au premier essai, "dos" etait a 0 et la vue sortait
    # vide, toutes les faces etant eliminees comme vues de dos.
    for nom, ay in [("dos", 180), ("trois quarts arriere", 142), ("profil", 90)]:
        a = np.radians(ay)
        Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        P = V @ Rz.T
        NP = Nv @ Rz.T
        im = np.full((H, H, 3), 246, np.uint8)
        zb = np.full((H, H), 1e9)
        xs, ys = P[:, 0], P[:, 2]
        cx, cy = (xs.max() + xs.min()) / 2, (ys.max() + ys.min()) / 2
        sc = H * .78 / max(xs.max() - xs.min(), ys.max() - ys.min())
        def proj(p):
            return (int(H / 2 + (p[0] - cx) * sc), int(H / 2 + (p[2] - cy) * sc))
        lum = np.array([-.3, -.8, .5])
        lum /= np.linalg.norm(lum)
        # du plus loin au plus proche : le peintre remplace le tampon par maille,
        # qui laissait des trous quand deux quads tombaient sur le meme pixel
        ordre = sorted(range(len(F)), key=lambda i: -float(P[list(F[i]), 1].mean()))
        for i in ordre:
            q = F[i]
            tri = P[list(q)]
            geo = np.cross(tri[1] - tri[0], tri[2] - tri[0])
            if np.linalg.norm(geo) < 1e-12 or geo[1] > 0:
                continue          # face vue de dos : on ne la dessine pas
            n = NP[list(q)].mean(0)
            nn = np.linalg.norm(n)
            if nn < 1e-12:
                continue
            n = n / nn
            g = int(np.clip(42 + 196 * abs(float(n @ lum)), 0, 255))
            poly = np.array([proj(p) for p in tri], np.int32)
            cv2.fillConvexPoly(im, poly, (g, g, g), cv2.LINE_AA)
        cv2.putText(im, nom, (14, H - 16), cv2.FONT_HERSHEY_SIMPLEX, .62, (40, 40, 40), 2, cv2.LINE_AA)
        vues.append(im)
    bande = np.hstack(vues)
    h = 96
    bas = np.full((h, bande.shape[1], 3), 248, np.uint8)
    txt = [
        "Masse arriere, essai 14 : UNE nappe creusee de six sillons. Apercu en gris, sans Blender.",
        f"Mesure : six trajets de Louis, onze dents du bord bas, crane V21.   Hypotheses : epaisseur {EP:.0f} px, creux {CREUX:.0%}.",
        "Le profil d'un sillon est 4u(1-u) (character-3d) : nul sur les bords, maximal au milieu. C'est lui qui",
        "raccorde deux meches sans arete. Ni un bloc lisse, ni six boudins.",
    ]
    for i, t in enumerate(txt):
        cv2.putText(bas, t, (14, 22 + i * 19), cv2.FONT_HERSHEY_SIMPLEX, .46, (30, 30, 30), 1, cv2.LINE_AA)
    cv2.imwrite(str(chemin), np.vstack([bande, bas]))


def controle_dos(pts, chemin):
    """Ce qui se voit, compare au dessin : la seule preuve qui compte.

    Le recalage de cheveux_releve est inversible pour la vue de dos :
        u = s*x + t0,  x_tete = (s*AXD + t0) - u = s*(AXD - x)
        Y = s*y + t1
    d'ou x = AXD - x_tete/s  et  y = (Y - t1)/s.

    Rouge = la nappe deborde du dessin. Bleu = le dessin n'est pas couvert.
    Le bleu n'est pas forcement une faute : la queue de cheval et les meches de
    cote sont d'autres pieces, et elles ne sont pas construites."""
    import cv2
    from cheveux_releve import AXD, REP, cheveux_seuls, similitude

    s, t, _ = similitude(REP["face"])
    planche = cv2.imread(str(R / "sources/dessins/planche-tete.png"))
    x0, x1 = 1360, 1740
    # cheveux_seuls retire la peau et la queue de cheval, et accepte l'image en
    # argument : sa constante PL pointe vers un chemin qui n'existe plus.
    # Premier essai avec masques()[2] (tout ce qui n'est pas le fond) : le halo
    # du detourage etait compte comme des cheveux, et le controle ne voyait
    # plus rien deborder. Regle 6 de « Mesurer » : verifier le controle.
    plein = cheveux_seuls("dos", planche[:445])[:443]
    dessin = plein[:, x0:x1]
    vue = planche[:443, x0:x1]

    # la nappe projetee en pixels de planche
    n, m, _ = pts.shape
    xs = AXD - pts[..., 0] / s
    ys = (pts[..., 2] - t[1]) / s
    nappe = np.zeros_like(dessin, np.uint8)
    for i in range(n - 1):
        for j in range(m - 1):
            q = np.array([[xs[i, j] - x0, ys[i, j]], [xs[i, j + 1] - x0, ys[i, j + 1]],
                          [xs[i + 1, j + 1] - x0, ys[i + 1, j + 1]],
                          [xs[i + 1, j] - x0, ys[i + 1, j]]], np.int32)
            cv2.fillConvexPoly(nappe, q, 1)
    nappe = nappe > 0

    trop = nappe & ~dessin
    manque = dessin & ~nappe
    im = vue.copy()
    im[trop] = (60, 60, 235)
    im[manque] = (235, 150, 60)
    # le contour du masque du dessin, en vert : s'il ne tombe pas sur le dessin,
    # les pourcentages ne valent rien (regle 6 de « Mesurer »)
    c, _ = cv2.findContours(dessin.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(im, c, -1, (40, 190, 40), 1, cv2.LINE_AA)
    aire = max(dessin.sum(), 1)
    cv2.imwrite(str(chemin), im)
    return 100 * trop.sum() / aire, 100 * manque.sum() / aire


def main():
    pts, ths, th = construire()
    V, F = maillage(pts)
    ecrire_obj(V, F, OBJ)
    apercu(pts, ths, th, SORTIE)
    trop, manque = controle_dos(pts, R / "planches/Mira-arriere-controle.png")
    print(OBJ, "écrit :", len(V), "sommets,", len(F), "quads")
    print(SORTIE, "écrit")
    print(f"sillons, angle a la pointe : {' '.join(f'{t:.0f}' for t in ths[:, -1])}")
    print(f"\nCONTROLE de dos, par rapport au dessin sans la queue :")
    print(f"  nappe en trop   {trop:5.1f} %")
    print(f"  dessin manquant {manque:5.1f} %  (une part revient aux autres pièces)")


if __name__ == "__main__":
    main()

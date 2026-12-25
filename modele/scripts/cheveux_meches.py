"""Cheveux, ESSAI de la branche « mèches » (arbre de l'atelier, noeud cheveux). Rien n'est tranché.

Essai 2 (25 décembre, demande de Louis) : PLUS DE COQUE VISIBLE. La coque ne sert plus que de VOLUME
CIBLE, invisible, que les mèches doivent remplir (comme la vidéo Sorin : pas de coque, des mèches).
- une couche fine posée sur le crâne donne la surface à couvrir (on ne voit jamais la peau entre deux mèches) ;
- 26 mèches intérieures plaquées sur cette couche ;
- 28 mèches extérieures dont le dessus touche la surface de la coque : elles remplissent le volume ;
- la frange par-dessus, comme dans l'essai 1.

    python3 cheveux_meches.py          depuis modele/scripts ; planche : cheveux-meches.png

Ce que fait l'essai :
1. garde la coque comme sous-couche (idée de la vidéo Sorin : une couche plaquée, des mèches dessus) ;
2. pose la frange en six mèches-rubans, relevées sur le dessin de FACE (x, hauteur, largeur) ;
3. prend leur profondeur sur le dessin de PROFIL (le bord avant de la frange), sans jamais entrer
   dans la tête ni dans la coque ;
4. garde le TROIS QUARTS hors de la construction : il sert de vue de contrôle indépendante ;
5. soulève la mèche B (la longue, côté droit de Mira) : on regarde ce qu'elle découvre (test d'Astra).

Unités : pixels de la tête (x depuis l'axe, d profondeur, plus petit = plus en avant, Y de face).
Les relevés sont faits à la loupe sur la rangée du haut de la planche (grille de 10 px).
"""
import os
import subprocess
import importlib.util
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../atelier/operateurs'))
from rubans import ruban, reechantillonner, lisser  # noqa: E402
from cheveux_coque import construire, maillage, metres  # noqa: E402
from cheveux_crane import lire_glb, vers_px, coupe, rayon  # noqa: E402
from cheveux_releve import recale, similitude, REP, PL, masques, cheveux_seuls  # noqa: E402
from cheveux_controle import rendu_visible, planche_visible  # noqa: E402

GLB = '../mira.glb'

# ---- relevé de face, rangée du haut : (x, y, demi-largeur), de la racine à la pointe.
# Côté droit de Mira = à gauche de l'image. Noms des guides d'Astra (sources/astra/5-frange/) : A, B, C.
MECHES = {
    'B': [(190, 100, 14), (160, 135, 16), (138, 185, 16), (124, 240, 14), (120, 300, 9), (125, 340, 5), (131, 369, .6)],
    'F2': [(215, 105, 16), (190, 145, 19), (168, 195, 19), (155, 245, 15), (147, 300, 8), (143, 340, .6)],
    'F1': [(240, 108, 16), (222, 150, 19), (205, 195, 19), (192, 235, 14), (183, 275, 8), (176, 305, .6)],
    'A': [(262, 110, 13), (255, 150, 15), (243, 195, 13), (233, 235, 8), (222, 272, .6)],
    # D : le haut du front côté gauche de Mira, balayé vers la barrette (ajouté après le premier contrôle :
    # zone bleue au-dessus du sourcil gauche, que ni la coque ni les autres mèches ne couvraient)
    'D': [(262, 105, 14), (280, 140, 18), (298, 170, 16), (312, 195, 10), (320, 212, .6)],
    'C': [(318, 150, 9), (321, 190, 10), (322, 230, 9), (316, 265, 6), (300, 293, .6)],
    'C2': [(338, 150, 9), (342, 200, 10), (343, 250, 9), (338, 290, 6), (332, 315, .6)],
}
# côté droit de Mira : la frange part en avant (profil) ; côté gauche (C, C2) : plaqué sur la coque
# Mèches qui prennent le volume du profil. Essai 3 (25 décembre), mesuré au trois quarts, qui fait foi :
#   plaquées                    : frange couverte 33 %, mèches hors du dessin 7 %
#   B, F2, F1, A gonflées       : 27 % et 21 % (B et F2 s'écartent en ailes)
#   F1, A gonflées seulement    : 27 % et 8 %, et un auvent qui flotte devant le front
# Le volume du profil n'est pas celui de quelques rubans : c'est une épaisseur à remplir de plusieurs couches
# de mèches (prochain essai). En attendant, la frange reste plaquée.
EN_AVANT = set()

# ---- relevé de profil, rangée du haut : bord AVANT de la frange (le plus à gauche du dessin), de haut en bas
PROFIL_AVANT = [(980, 120), (950, 147), (930, 173), (920, 200), (917, 230), (923, 250), (933, 277), (943, 307), (950, 333)]

# Les trois vues se contredisent pour B (Astra : 54 px au trois quarts). Règle de Louis : un volume cohérent.
# Le milieu de la frange prend le volume du profil ; les POINTES reviennent vers le visage. Une seule valeur
# est réglée sur le trois quarts : où arrive la pointe (AVANCE, 0 = plaquée, 1 = bord avant du profil), pour
# que la pointe de B tombe où le trois quarts la dessine (528, 358). Le reste du trois quarts est un contrôle.
# Arbitrage de Louis : le trois quarts fait foi (atelier/ARBITRAGES.md).
POINTE_B_Q = (528, 358)
JEU = 2.0        # pixels entre une mèche et la surface qu'elle recouvre
EPAIS = .22      # épaisseur / largeur : 0,34 (guide, 11.3) donnait des tubes ; la frange du dessin est une nappe
LARGE = 1.45     # les mèches relevées au centre se touchent sur le dessin : leurs bords se recouvrent un peu
N_ST = 22        # stations par mèche


def tri(F):
    return np.array([t for f in F for t in ([f[0], f[k], f[k + 1]] for k in range(1, len(f) - 1))])


def profondeur_avant(V, T):
    """d de la surface la plus en avant, le long d'un rayon de face, pour des points (x, Y) ;
    exact : les rayons suivent l'axe d, il suffit d'un test dans le plan (x, Y)"""
    A, B, Cc = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    lo = np.minimum(np.minimum(A, B), Cc)
    hi = np.maximum(np.maximum(A, B), Cc)

    def f(x, Y):
        k = np.where((lo[:, 0] <= x) & (hi[:, 0] >= x) & (lo[:, 2] <= Y) & (hi[:, 2] >= Y))[0]
        if len(k) == 0:
            return None
        a, b, c = A[k][:, [0, 2]], B[k][:, [0, 2]], Cc[k][:, [0, 2]]
        v0, v1, v2 = b - a, c - a, np.array([x, Y]) - a
        den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
        ok = np.abs(den) > 1e-12
        s = np.where(ok, (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / np.where(ok, den, 1), -1)
        t = np.where(ok, (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / np.where(ok, den, 1), -1)
        dedans = ok & (s >= -1e-9) & (t >= -1e-9) & (s + t <= 1 + 1e-9)
        if not dedans.any():
            return None
        d = A[k][:, 1] + s * (B[k][:, 1] - A[k][:, 1]) + t * (Cc[k][:, 1] - A[k][:, 1])
        return d[dedans].min()
    return f


def construire_meches(Vt, Tt, Vc, Fc, avance=None):
    s_face = similitude(REP['face'])[0]
    surf = profondeur_avant(np.vstack([Vt, Vc]), np.vstack([Tt, tri(Fc) + len(Vt)]))
    pa = np.array([recale('profil', x, y) for x, y in PROFIL_AVANT])     # (d, Y)
    d_avant = lambda Y: np.interp(Y, pa[:, 1], pa[:, 0])
    centre_tete = np.array([0, Vt[:, 1].mean(), 0])
    if avance is None:
        # pointe de B : x de face, u du trois quarts -> la profondeur qu'il faudrait ; on en tire AVANCE
        from cheveux_controle import COS, SIN
        xb, Yb = recale('face', *MECHES['B'][-1][:2])
        uq, _ = recale('q', *POINTE_B_Q)
        d_q = (uq - xb * COS) / SIN
        C, hw, _, _ = construire_meches(Vt, Tt, Vc, Fc, 0.)[1]['B']
        plaque = C[-1, 1]
        avance = float(np.clip((d_q - plaque) / (d_avant(Yb) - plaque), 0, 1))
        print(f'AVANCE réglée sur le trois quarts : {avance:.2f} (1 = bord avant du profil, 0 = plaqué)')
    out = {}
    for nom, pts in MECHES.items():
        P = np.array([(*recale('face', x, y), w * s_face * LARGE) for x, y, w in pts])   # (x, Y, demi-largeur)
        P = reechantillonner(np.c_[P[:, 0], np.zeros(len(P)), P[:, 1], P[:, 2]], N_ST)
        x, Y, hw = P[:, 0], P[:, 2], P[:, 3]
        d = np.empty(N_ST)
        dern = None
        for i in range(N_ST):
            ds = surf(x[i], Y[i])
            if ds is None:                     # hors de la tête et de la coque : la mèche pend
                ds = dern if dern is not None else 0.   # au sommet : l'axe ; d_avant faisait des cornes (essai 2a)
            dern = ds
            plaque = ds - JEU - EPAIS * hw[i]  # posé sur la surface, côté avant
            if nom in EN_AVANT:
                # VOLUME (remarque de Louis, 25 décembre) : la frange gonfle vers l'avant au milieu, comme le
                # profil, puis ses pointes reviennent vers le visage, comme le trois quarts. Les deux vues ne
                # se contredisent pas. Avant : une seule valeur pour toute la mèche, qui l'aplatissait partout.
                sv = i / (N_ST - 1)
                monte = np.clip(sv / .35, 0, 1)
                descend = np.clip((sv - .55) / .45, 0, 1)
                g = monte * monte * (3 - 2 * monte)
                g = g * (1 - descend * descend * (3 - 2 * descend) * (1 - avance))
                d[i] = min(plaque + (d_avant(Y[i]) - plaque) * g, plaque)
            else:
                d[i] = plaque
        C = lisser(np.c_[x, d, Y], 1.5)
        # côté lumière : en s'éloignant de l'axe de la tête, et vers l'avant
        dehors = C - centre_tete
        dehors[:, 2] = 0
        dehors[:, 1] -= 40
        out[nom] = (C, hw, np.maximum(EPAIS * hw, .5), dehors)
    return avance, out


N_INT, N_EXT = 26, 28   # comme Sorin : 26 mèches plaquées dessous, 28 dessus
SECTEUR_FRANGE = 50     # devant, à moins de 50 degrés de l'axe, le dessus est fait par la frange


def volume_et_crane(pts, Vg, Tg):
    """pour chaque point de la grille de la coque : rayon de la coque (le volume visé) et rayon du crâne"""
    n, m, _ = pts.shape
    th = np.arange(m) * 360 / m
    Rc = np.hypot(pts[..., 0], pts[..., 1])
    Rk = np.full((n, m), np.nan)
    cache = {}
    for i in range(1, n):
        for j in range(m):
            Yk = round(pts[i, j, 2])
            if Yk not in cache:
                cache[Yk] = coupe(Vg, Tg, Yk)
            if len(cache[Yk]):
                Rk[i, j] = rayon(cache[Yk], th[j])
    # sous le crâne (nuque, oreilles), pas de coupe : on garde le dernier rayon connu de la colonne
    for j in range(m):
        for i in range(2, n):
            if np.isnan(Rk[i, j]):
                Rk[i, j] = Rk[i - 1, j]
    Rk[0] = np.nanmin(Rk[1])
    return th, Rc, np.fmin(Rk, Rc - 1)


def meridien(pts, R, th, t, r_de):
    """la ligne de la grille à l'angle t (degrés), au rayon donné par r_de(Rc, Rk) ; de la couronne au bord bas"""
    m = len(th)
    f = (t % 360) / (360 / m)
    j0 = int(f) % m
    j1, w = (j0 + 1) % m, f - int(f)
    Y = pts[1:, j0, 2] * (1 - w) + pts[1:, j1, 2] * w
    rr = r_de(*(a[1:, j0] * (1 - w) + a[1:, j1] * w for a in R))
    a = np.radians(t)
    P = np.c_[rr * np.sin(a), -rr * np.cos(a), Y]
    # toutes les mèches partent du sommet : sans ce point, un anneau coupé se voyait sur la couronne (essai 2a)
    return np.vstack([[0, 0, pts[0, 0, 2] + 1], P])


def meches_volume(pts, Vg, Tg):
    """la couche fine, les mèches intérieures et extérieures ; rien n'est visible de la coque elle-même"""
    th, Rc, Rk = volume_et_crane(pts, Vg, Tg)
    couche = pts.copy()
    r1 = Rk + 1.0
    couche[1:, :, 0] = r1[1:] * np.sin(np.radians(th))
    couche[1:, :, 1] = -r1[1:] * np.cos(np.radians(th))
    out = {}
    for couche_nom, n, decal in (('int', N_INT, .5), ('ext', N_EXT, 0.)):
        for k in range(n):
            t = (k + decal) * 360 / n
            devant = couche_nom == 'ext' and min(t % 360, 360 - t % 360) < SECTEUR_FRANGE
            if couche_nom == 'int':
                C = meridien(pts, (Rc, Rk), th, t, lambda rc, rk: rk + 1 + 1.6)
                ht = np.full(len(C), 1.6)
                dos = .35
            else:
                rc_ = meridien(pts, (Rc, Rk), th, t, lambda rc, rk: rc)
                rk_ = meridien(pts, (Rc, Rk), th, t, lambda rc, rk: rk)
                g = np.hypot(rc_[:, 0], rc_[:, 1]) - np.hypot(rk_[:, 0], rk_[:, 1]) - 3
                ht = np.clip(.6 * g, 1.6, 7)        # 12 donnait des boudins (essai 2a)
                C = meridien(pts, (Rc, Rk), th, t, lambda rc, rk: rc)
                rad = np.hypot(C[:, 0], C[:, 1])
                C[:, :2] *= ((rad - ht) / np.maximum(rad, 1e-6))[:, None]   # le dessus de la mèche touche la coque
                dos = .9                                                     # le dos descend vers le crâne
            if devant:
                # devant, la mèche extérieure ne couvre que la couronne : sans elle, une fente sombre
                # restait entre la frange et le reste (essai 2b). La frange fait le reste.
                garde = C[:, 2] <= 530
                C, ht = C[garde], (ht[garde] if np.ndim(ht) else ht)
            r = np.hypot(C[:, 0], C[:, 1])
            s = np.linspace(0, 1, len(C))
            hw = 1.3 * np.pi * r / n * np.clip(1 - (s - .7) / .3 * .7, .3, 1)   # bords voisins qui se recouvrent, pointe
            hw = np.maximum(hw, 1.)
            C = lisser(reechantillonner(np.c_[C, hw, ht], N_ST), 1.2)
            dehors = C[:, :3].copy()
            dehors[:, 2] = 0
            out[f'{couche_nom}_{k:02d}'] = (C[:, :3], C[:, 3], C[:, 4], dehors, dos, t)
    return couche, out


def soulever(C, angle=40, cote=-1):
    """pose de test : la mèche tourne autour de sa racine, d'autant plus vers la pointe (raideur de la racine).
    Axe : la profondeur d. cote=-1 rejette la pointe vers l'extérieur droit de Mira (gauche de l'image)."""
    C = C.copy()
    r0 = C[0]
    n = len(C)
    for i in range(1, n):
        a = np.radians(angle) * (i / (n - 1)) ** 1.5 * -cote
        x, Y = C[i, 0] - r0[0], C[i, 2] - r0[2]
        C[i, 0] = r0[0] + x * np.cos(a) - Y * np.sin(a)
        C[i, 2] = r0[2] + x * np.sin(a) + Y * np.cos(a)
        C[i, 1] -= 6 * (i / (n - 1))           # et un peu vers l'avant, comme une mèche qui se soulève
    return C


def ecrire_obj(chemin, objets):
    with open(chemin, 'w') as f:
        f.write('# essai de mèches, mètres, Z vers le haut\n')
        o = 1
        for nom, (V, F) in objets.items():
            f.write(f'o {nom}\n')
            for v in metres(V):
                f.write('v %.6f %.6f %.6f\n' % tuple(v))
            for q in F:
                f.write('f ' + ' '.join(str(i + o) for i in q) + '\n')
            o += len(V)


DIAG = {}


def mesure_frange(objets_lab, vues=('face', 'profil', 'q')):
    """dans la zone devant le visage : cheveux dessinés couverts par les mèches, et mèches sur la peau ou le fond.
    Le trois quarts n'a servi à rien dans la construction : c'est le contrôle indépendant."""
    d = cv2.imread(PL)[:445]
    res = {}
    for v in vues:
        a, b = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320)}[v]
        lab = rendu_visible(v, objets_lab, d.shape[:2])
        # là où, avec la tête et la coque seules, on verrait la peau : c'est le travail de la frange
        peau_visible = rendu_visible(v, [o for o in objets_lab if o[2] < 3], d.shape[:2]) == 1
        zone = np.zeros(lab.shape, bool)
        zone[150:345, a:b] = True
        devant = zone & peau_visible
        ref = cheveux_seuls(v, d) > 0
        m = lab == 3
        o = d[:, a:b].copy()
        for masque, coul in ((ref & devant, (255, 160, 0)), (m, (0, 0, 230))):
            cs, _ = cv2.findContours(masque[:, a:b].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(o, cs, -1, coul, 2)
        DIAG[v] = o
        res[v] = (100 * (ref & m & devant).sum() / max((ref & devant).sum(), 1),
                  100 * (m & ~ref & zone).sum() / max((m & zone).sum(), 1))
    return res


def main():
    Vg, Tg = lire_glb(GLB, 'Tete')
    Vt = vers_px(Vg)
    pts = construire(GLB)
    Vc, Fc = maillage(pts)           # la coque : volume cible, jamais montrée
    avance, M = construire_meches(Vt, Tg, Vc, Fc)
    couche, VOL = meches_volume(pts, Vg, Tg)
    # pour l'essai de soulèvement : la frange B et la mèche extérieure la plus proche du côté droit de Mira
    cote_d = min((k for k in VOL if k.startswith('ext')), key=lambda k: abs(VOL[k][5] - 270))
    poses = {}
    for pose in ('repos', 'B_souleve'):
        objets = {'Couche': maillage(couche)}
        for nom, (C, hw, ht, de, dos, t) in VOL.items():
            if pose == 'B_souleve' and nom == cote_d:
                C = soulever(C, 35)
            objets['Meche_' + nom] = ruban(C, hw, ht, de, dos=dos)
        for nom, (C, hw, ht, de) in M.items():
            if pose == 'B_souleve' and nom == 'B':
                C = soulever(C)
            objets['Meche_' + nom] = ruban(C, hw, ht, de, dos=.25)
        ecrire_obj(f'/tmp/meches_{pose}.obj', objets)
        poses[pose] = objets
    O = poses['repos']
    frange = {'Meche_' + k for k in M}
    lab = [(Vt, Tg, 1)] + [(V, F, 3 if k in frange else 2) for k, (V, F) in O.items()]
    r = mesure_frange(lab)
    for v, (cou, trop) in r.items():
        print(f'{v:7} frange dessinée couverte {cou:3.0f} %   mèches hors du dessin {trop:3.0f} %'
              + ('   (vue de contrôle, non utilisée pour construire)' if v == 'q' else ''))
    # silhouette de toute la chevelure, comme pour la coque (mêmes règles, contrôle inchangé)
    sil = planche_visible([(Vt, Tg, 1)] + [(V, F, 2) for V, F in O.values()], '/tmp/meches_sil.png')
    for v, (trop, manque, tot, fr) in sil.items():
        print(f'{v:7} silhouette : en trop {100 * trop / tot:3.0f} %   dessin non couvert {100 * manque / tot:3.0f} %')
    n_m = len([k for k in O if k.startswith('Meche')])
    print('mèches :', n_m, 'rubans,', sum(len(F) for k, (V, F) in O.items() if k.startswith('Meche')), 'faces')
    for pose in poses:
        args = [GLB, f'/tmp/meches_{pose}.obj', f'/tmp/meches_{pose}']
        if importlib.util.find_spec('bpy') is not None:
            subprocess.run([sys.executable, 'cheveux_rendu.py'] + args, check=True, capture_output=True)
        else:
            subprocess.run(['blender', '-b', '--python', 'cheveux_rendu.py', '--'] + args, check=True, capture_output=True)
    planche(r, sil)


def planche(r, sil):
    d = cv2.imread(PL)[:445]
    VU = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320)}
    rangs = [[d[:, a:b] for a, b in VU.values()]]
    for pose in ('repos', 'B_souleve'):
        rang = []
        for v, (a, b) in VU.items():
            g = cv2.imread(f'/tmp/meches_{pose}_{v}.png', cv2.IMREAD_UNCHANGED)
            al = g[..., 3:] / 255.
            g = (g[..., :3] * al + 236 * (1 - al)).astype(np.uint8)
            w = b - a
            g = cv2.resize(g, (445, 445))[:, (445 - w) // 2:(445 - w) // 2 + w] if w < 445 else cv2.resize(g, (w, w))[(w - 445) // 2:(w - 445) // 2 + 445]
            rang.append(g)
        rangs.append(rang)
    # vues sans dessin : profil droit au repos et mèche soulevée (côté de B)
    extra = []
    for pose in ('repos', 'B_souleve'):
        g = cv2.imread(f'/tmp/meches_{pose}_profil_d.png', cv2.IMREAD_UNCHANGED)
        al = g[..., 3:] / 255.
        extra.append(cv2.resize((g[..., :3] * al + 236 * (1 - al)).astype(np.uint8), (445, 445)))
    W = sum(b - a for a, b in VU.values())
    bas = np.full((445, W, 3), 236, np.uint8)
    bas[:, :445], bas[:, 450:895] = extra
    lignes = [np.hstack(x) for x in rangs[:1]] + [np.hstack([DIAG[v] for v in VU])] + [np.hstack(x) for x in rangs[1:]] + [bas]
    texte = ['dessin', 'controle : bleu = cheveux dessines devant la peau (travail de la frange), rouge = meches visibles', 'sans coque : couche fine + 26 meches dessous + 28 dessus + frange', 'frange B et une meche du cote droit soulevees', 'sans dessin : profil droit, repos puis soulevees']
    for l, t in zip(lignes, texte):
        cv2.putText(l, t.encode('ascii', 'ignore').decode(), (8, 20), 0, .6, (40, 40, 40), 2)
    sl = '  '.join(f"{v} trop {100*a/t:.0f}% manque {100*b/t:.0f}%" for v, (a, b, t, _) in sil.items())
    cv2.putText(lignes[2], 'silhouette : ' + sl, (8, 415), 0, .5, (40, 40, 40), 1)
    cv2.putText(lignes[2], f"face {r['face'][0]:.0f}%  profil {r['profil'][0]:.0f}%  3/4 (controle) {r['q'][0]:.0f}% de la frange couverte",
                (8, 438), 0, .55, (40, 40, 40), 2)
    cv2.imwrite('cheveux-meches.png', np.vstack(lignes))
    print('planche : cheveux-meches.png')


if __name__ == '__main__':
    main()

"""Cheveux, ESSAI de la branche « implicite » : les mêmes guides que cheveux_meches.py, fondus en un volume.

    python3 cheveux_fondus.py          depuis modele/scripts ; planche : cheveux-fondus.png

Question de Louis (25 décembre) : les métaballes rendraient-elles la modélisation plus facile ?
Au lieu de rubans posés les uns sur les autres, chaque mèche devient un champ (une distance à un ruban
aplati, comme une métaballe allongée). Les champs sont fondus par une union douce :

    f = -k log( somme des exp(-d_i / k) )

k petit : les mèches restent distinctes, avec un creux entre elles ; k grand : tout fond en pâte.
La surface f = 0 est extraite par atelier/operateurs/extraction.py (grossier puis fin, idée de TripoSG).
Le résultat est un maillage dense en triangles : bon pour juger la forme, pas encore pour animer
(il faudra une retopologie).
"""
import os
import subprocess
import importlib.util
import sys

import cv2
import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../atelier/operateurs'))
from rubans import reperes  # noqa: E402
from extraction import extraire  # noqa: E402
import cheveux_meches as CM  # noqa: E402
from cheveux_coque import construire, maillage, metres  # noqa: E402
from cheveux_crane import lire_glb, vers_px  # noqa: E402
from cheveux_controle import planche_visible  # noqa: E402

K = 1.2          # douceur de l'union, en pixels : petit pour garder des mèches lisibles
PROF = 8         # grille fine : 257 points par côté, environ 1,3 px


def guides():
    """les guides de l'essai 3 : (centres, demi-largeurs, demi-épaisseurs, côté dehors) par mèche"""
    Vg, Tg = lire_glb(CM.GLB, 'Tete')
    Vt = vers_px(Vg)
    pts = construire(CM.GLB)
    Vc, Fc = maillage(pts)
    _, M = CM.construire_meches(Vt, Tg, Vc, Fc)
    _, VOL = CM.meches_volume(pts, Vg, Tg)
    G = {k: (C, hw, ht, de) for k, (C, hw, ht, de, dos, t) in VOL.items()}
    G.update({k: (C, hw, ht, de) for k, (C, hw, ht, de) in M.items()})
    return Vt, Tg, G


def segments(G):
    """chaque segment de chaque guide, avec son repère : de quoi calculer la distance à un ruban aplati"""
    S = []
    for C, hw, ht, de in G.values():
        T, W, N = reperes(C, de)
        S.append([(C[i], C[i + 1], W[i], W[i + 1], N[i], N[i + 1], hw[i], hw[i + 1], ht[i], ht[i + 1])
                  for i in range(len(C) - 1)])
    return S


def champ(S):
    """S : liste de mèches, chacune une liste de segments. Dans une mèche on garde la distance la plus
    petite (pas de somme) ; entre mèches, union douce. Essai 4a : somme sur tous les segments et sans
    la composante le long de la mèche -> chaque segment faisait un disque, des perles empilées."""
    def f(P):
        acc = np.zeros(len(P))
        arbre = cKDTree(P)
        dm = np.empty(len(P))
        for meche in S:
            dm.fill(np.inf)
            for (a, b, W0, W1, N0, N1, h0, h1, e0, e1) in meche:
                ab = b - a
                L = np.linalg.norm(ab)
                r = L / 2 + max(h0, h1) + 6 * K
                idx = arbre.query_ball_point((a + b) / 2, r)
                if not idx:
                    continue
                idx = np.array(idx)
                Q = P[idx]
                u = ((Q - a) @ ab) / max(L * L, 1e-9)
                t = np.clip(u, 0, 1)[:, None]
                v = Q - (a + t * ab)
                W = W0 + t * (W1 - W0)
                N = N0 + t * (N1 - N0)
                hw = np.maximum(h0 + t[:, 0] * (h1 - h0), .4)
                ht = np.maximum(e0 + t[:, 0] * (e1 - e0), .4)
                lo = (v @ (ab / max(L, 1e-9)))                 # dépassement au-delà des bouts du segment
                mn = np.minimum(hw, ht)
                e = np.sqrt(((v * W).sum(1) / hw) ** 2 + ((v * N).sum(1) / ht) ** 2 + (lo / mn) ** 2)
                d = (e - 1) * mn
                dm[idx] = np.minimum(dm[idx], d)
            ok = np.isfinite(dm)
            acc[ok] += np.exp(-np.clip(dm[ok], -30 * K, 30 * K) / K)
        return K * np.log(acc + 1e-30)                # = -distance douce : positif dedans
    return f


def main():
    Vt, Tg, G = guides()
    S = segments(G)
    tout = np.vstack([g[0] for g in G.values()])  # bornes : tous les centres
    marge = 15
    bmin, bmax = tout.min(0) - marge, tout.max(0) + marge
    cote = (bmax - bmin).max()
    bmax = bmin + cote                                 # grille cubique : cases égales dans les trois sens
    V, F, ev, dense = extraire(champ(S), 0., bmin, bmax, prof_grossiere=5, prof_fine=PROF)
    print(f'volume fondu : {len(V)} sommets, {len(F)} triangles ; champ évalué {100 * ev / dense:.1f} % de la grille ;'
          f' case {cote / 2 ** PROF:.2f} px')
    with open('/tmp/fondus.obj', 'w') as o:
        o.write('o Cheveux_fondus\n')
        for p in metres(V):
            o.write('v %.6f %.6f %.6f\n' % tuple(p))
        for a, b, c in F + 1:
            o.write(f'f {a} {c} {b}\n')               # marching cubes tourne à l'envers dans notre repère
    sil = planche_visible([(Vt, Tg, 1), (V, F, 2)], '/tmp/fondus_sil.png')
    for v, (trop, manque, tot, fr) in sil.items():
        print(f'{v:7} silhouette : en trop {100 * trop / tot:3.0f} %   dessin non couvert {100 * manque / tot:3.0f} %')
    args = [CM.GLB, '/tmp/fondus.obj', '/tmp/fondus']
    if importlib.util.find_spec('bpy') is not None:
        subprocess.run([sys.executable, 'cheveux_rendu.py'] + args, check=True, capture_output=True)
    else:
        subprocess.run(['blender', '-b', '--python', 'cheveux_rendu.py', '--'] + args, check=True, capture_output=True)
    # planche : dessin, rubans (essai 3), fondus ; face, trois quarts, profil
    d = cv2.imread(CM.PL)[:445]
    VU = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320)}

    def gris(nom, v, w):
        g = cv2.imread(f'/tmp/{nom}_{v}.png', cv2.IMREAD_UNCHANGED)
        al = g[..., 3:] / 255.
        g = (g[..., :3] * al + 236 * (1 - al)).astype(np.uint8)
        return cv2.resize(g, (445, 445))[:, (445 - w) // 2:(445 - w) // 2 + w]
    rangs = [[d[:, a:b] for a, b in VU.values()],
             [gris('meches_repos', v, b - a) for v, (a, b) in VU.items()],
             [gris('fondus', v, b - a) for v, (a, b) in VU.items()]]
    L = [np.hstack(r) for r in rangs]
    for l, t in zip(L, ['dessin', 'rubans (essai 3)', f'les memes guides fondus (union douce k = {K} px)']):
        cv2.putText(l, t, (8, 20), 0, .6, (40, 40, 40), 2)
    cv2.imwrite('cheveux-fondus.png', np.vstack(L))
    print('planche : cheveux-fondus.png')


if __name__ == '__main__':
    main()

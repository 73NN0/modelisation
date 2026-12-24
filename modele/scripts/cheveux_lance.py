"""Cheveux, étape 1 : coque. Tout refaire et tout contrôler, depuis modele/scripts :

    python3 cheveux_lance.py

1. relève le contour des cheveux sur la planche (cheveux_releve.py) ;
2. construit la coque sur la tête V21 (cheveux_coque.py) -> cheveux_coque.obj, en mètres ;
3. la compare au dessin, pixel à pixel (cheveux_controle.py) ;
4. la rend en gris avec Blender (cheveux_rendu.py) ;
5. assemble une seule planche : cheveux-controle.png ;
6. liste chaque défaut local dans cheveux-defauts.txt (voir AGENTS.md, « Se corriger seul »).
Environ une minute. Demande numpy, scipy, opencv et bpy.
"""
import importlib.util
import subprocess
import sys

import cv2
import numpy as np

from cheveux_coque import construire, maillage, metres
from cheveux_controle import planche_visible, rapport
from cheveux_crane import lire_glb, vers_px
from cheveux_releve import PL

GLB = '../mira.glb'
VUES = {'face': (60, 470), 'q': (470, 890), 'profil': (900, 1320), 'dos': (1360, 1740)}

P = construire(GLB)
V, F = maillage(P)
with open('cheveux_coque.obj', 'w') as f:
    f.write('# coque des cheveux de Mira, etape 1, metres, Z vers le haut\no Cheveux_coque\n')
    for v in metres(V):
        f.write('v %.6f %.6f %.6f\n' % tuple(v))
    for q in F:
        f.write('f ' + ' '.join(str(i + 1) for i in q) + '\n')
print('coque :', len(V), 'sommets,', sum(len(q) - 2 for q in F), 'triangles')

Vt, Tt = lire_glb(GLB, 'Tete')
res = planche_visible([(vers_px(Vt), Tt, 1), (V, F, 2)], '/tmp/cheveux_ctl.png')
for v, (trop, manque, tot, fr) in res.items():
    print(f'{v:7}: coque en trop {100 * trop / tot:3.0f} %   dessin non couvert {100 * manque / tot:3.0f} %'
          f'   frange à venir {100 * fr / tot:3.0f} %')
L = rapport()
A = [t for t in L if not t['classe']]
print(f'défauts locaux : {len(L)}, dont {len(A)} à corriger (détail : cheveux-defauts.txt)')
for t in A:
    print(f"  {t['id']:5} {t['vue']:7} {t['genre']:12} aire {t['aire']}")

# rendu gris : Blender tourne dans un processus à part (bpy remet sa scène à zéro)
# Sur ce poste (nix develop), le bpy pip n'est pas installé : on ne fournit que Python, numpy,
# scipy et opencv dans le flake, pas Blender (voir flake.nix). Si bpy est importable (cas où
# quelqu'un l'a installé à côté), on le garde par le même Python ; sinon on lance le Blender du
# système en arrière-plan, qui lit cheveux_rendu.py comme un script, avec les mêmes arguments
# après "--".
if importlib.util.find_spec('bpy') is not None:
    subprocess.run([sys.executable, 'cheveux_rendu.py', GLB, 'cheveux_coque.obj', '/tmp/cheveux_gris'],
                   check=True, capture_output=True)
else:
    subprocess.run(['blender', '-b', '--python', 'cheveux_rendu.py', '--',
                     GLB, 'cheveux_coque.obj', '/tmp/cheveux_gris'],
                   check=True, capture_output=True)

d = cv2.imread(PL)[:445]
ctl = cv2.imread('/tmp/cheveux_ctl.png')
lignes = [[], [], []]
x = 0
for v, (a, b) in VUES.items():
    w = b - a
    lignes[0].append(d[:, a:b])
    g = cv2.imread(f'/tmp/cheveux_gris_{v}.png', cv2.IMREAD_UNCHANGED)
    fond = np.full((g.shape[0], g.shape[1], 3), 236, np.uint8)
    al = g[..., 3:] / 255.
    g = (g[..., :3] * al + fond * (1 - al)).astype(np.uint8)
    lignes[1].append(cv2.resize(g, (w, w * 445 // w))[:445] if False else cv2.resize(g, (w, w))[(w - 445) // 2:(w - 445) // 2 + 445] if w >= 445 else cv2.resize(g, (445, 445))[:, (445 - w) // 2:(445 - w) // 2 + w])
    lignes[2].append(ctl[:, x:x + w])
    x += w
# quatrième rangée : les vues sans dessin, du côté sans queue de cheval
W = sum(b - a for a, b in VUES.values())
cachees = np.full((445, W, 3), 236, np.uint8)
for k, v in enumerate(('profil_d', 'arriere_d')):
    g = cv2.imread(f'/tmp/cheveux_gris_{v}.png', cv2.IMREAD_UNCHANGED)
    fond = np.full((g.shape[0], g.shape[1], 3), 236, np.uint8)
    al = g[..., 3:] / 255.
    g = cv2.resize((g[..., :3] * al + fond * (1 - al)).astype(np.uint8), (445, 445))
    cachees[:, 60 + k * 500:60 + k * 500 + 445] = g
cv2.putText(cachees, 'sans dessin : profil droit, trois quarts arriere droit. A juger a l oeil.', (1080, 230), 0, .5, (60, 60, 60), 1)
cv2.imwrite('cheveux-controle.png', np.vstack([np.hstack(r) for r in lignes] + [cachees]))
print('planche : cheveux-controle.png (dessin, rendu gris, contrôle, vues sans dessin)')

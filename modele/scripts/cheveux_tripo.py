"""Ce que le dessin cache, pris sur le modèle Tripo : l'arrière du carré, de profil, sous la queue de cheval.

Règle : le dessin pour ce qui se voit, Tripo pour ce qui est caché. Tripo ne sert jamais là où le
dessin montre quelque chose (sa nuque descend trop droit, son oreille est couverte).

Recalage (24 décembre 2026) : sur des repères que les cheveux ne bougent pas, jamais sur les cheveux.
- échelle 0,97 : hauteur menton -> haut des cheveux, 0,252 m chez Mira, 0,26 m chez Tripo (ramené à 1,77 m) ;
- profondeur : le bout du nez de Tripo (z = 0,153 m) tombe sur celui de la V21 (d = -140 px) ;
- hauteur : le menton de Tripo (y = 1,455 m) tombe sur celui de la V21 (Y = 761).
Le haut de la tête de Tripo est plus petit que le nôtre : au-dessus de Y = 560, ses valeurs passent
sous notre crâne et ne servent pas.
"""
import json
import struct

import numpy as np

from cheveux_crane import S_

# Chemin absolu déduit de l'emplacement de ce fichier : en relatif, le script
# n'était utilisable que depuis modele/scripts, et cheveux_coque.cibles() —
# qui l'appelle — échouait partout ailleurs.
import pathlib  # noqa: E402

TRIPO = str(pathlib.Path(__file__).resolve().parent.parent.parent / 'sources/tripo/mira-25000.glb')
ECH, Z_NEZ, D_NEZ, Y_MENTON, YP_MENTON = .97, .153, -140., 1.455, 761.


def _lire(f):
    """sommets et triangles du .glb, mis à 1,77 m, semelle à 0 (axes glTF : y en haut, z devant)"""
    b = open(f, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + n])
    bb = b[28 + n:]
    V, T, o = [], [], 0
    for q in j['meshes'][0]['primitives']:
        def acc(i):
            a = j['accessors'][i]
            w = j['bufferViews'][a['bufferView']]
            t = {5126: '<f4', 5125: '<u4', 5123: '<u2'}[a['componentType']]
            k = {'SCALAR': 1, 'VEC3': 3}[a['type']]
            return np.frombuffer(bb, t, a['count'] * k, w.get('byteOffset', 0) + a.get('byteOffset', 0))
        v = acc(q['attributes']['POSITION']).reshape(-1, 3)
        V.append(v)
        T.append(acc(q['indices']).reshape(-1, 3).astype(int) + o)
        o += len(v)
    V = np.vstack(V).astype(float)
    V *= 1.77 / np.ptp(V[:, 1])
    V[:, 1] -= V[:, 1].min()
    return V, np.vstack(T)


def cheveux_tripo(f=TRIPO):
    """la pièce « carré » : au-dessus des épaules, et qui passe des deux côtés de l'axe (la queue, elle,
    reste d'un seul côté). Les pièces sont trouvées par sommets partagés, pas par leur numéro."""
    V, T = _lire(f)
    P = np.arange(len(V))

    def r(x):
        while P[x] != x:
            P[x] = P[P[x]]
            x = P[x]
        return x
    for a, b, c in T:
        P[r(a)] = r(b)
        P[r(b)] = r(c)
    lab = np.array([r(t[0]) for t in T])
    best = None
    for k in np.unique(lab):
        p = V[np.unique(T[lab == k])]
        if p[:, 1].min() > 1.40 and p[:, 0].min() < -.05 and p[:, 0].max() > .05:
            if best is None or (lab == k).sum() > (lab == best).sum():
                best = k
    return V[np.unique(T[lab == best])]


def arriere_tripo(Ys):
    """arrière des cheveux de Tripo, en pixels de profil (d), recalé sur la tête V21, pour chaque Y"""
    p = cheveux_tripo()
    d = -p[:, 2] / S_ * ECH + (D_NEZ + Z_NEZ / S_ * ECH)
    Y = 763 - (p[:, 1] - Y_MENTON) * ECH / S_ + (YP_MENTON - 763)
    out = []
    for y in Ys:
        k = np.abs(Y - y) < 4
        out.append(d[k].max() if k.any() else np.nan)
    return np.array(out)

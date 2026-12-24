"""Coupes horizontales du crâne V21, lues dans modele/mira.glb (objet Tete), dans la convention de la tête."""
import json
import struct
import numpy as np

S_ = .2258 / 276


def lire_glb(f, nom):
    b = open(f, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    j = json.loads(b[20:20 + n])
    bb = b[28 + n:]
    V, T, o = [], [], 0
    for nd in j['nodes']:
        if nd.get('name') != nom:
            continue
        for q in j['meshes'][nd['mesh']]['primitives']:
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
    # glTF (x, y vers le haut, z vers l'avant) -> Blender (x, y, z vers le haut)
    return np.c_[V[:, 0], -V[:, 2], V[:, 1]], np.vstack(T)


def vers_px(P):
    """mètres Blender -> (x px depuis l'axe, d px depuis PX, Y de face)"""
    P = np.asarray(P, float)
    return np.stack([P[..., 0] / S_, (P[..., 1] + .0156) / S_, 763 - (P[..., 2] - 1.502) / S_], -1)


def coupe(V, T, Y):
    """segments de l'intersection du maillage avec le plan horizontal de hauteur Y (px de face), en px"""
    z = 1.502 + (763 - Y) * S_
    a = V[T]
    dz = a[:, :, 2] - z
    k = (dz.min(1) < 0) & (dz.max(1) > 0)
    seg = []
    for t in a[k]:
        p = []
        for i in range(3):
            u, w = t[i], t[(i + 1) % 3]
            du, dw = u[2] - z, w[2] - z
            if (du < 0) != (dw < 0):
                p.append(u + (w - u) * du / (du - dw))
        if len(p) == 2:
            seg.append(p)
    return vers_px(np.array(seg))[..., :2] if seg else np.zeros((0, 2, 2))


def rayon(seg, theta, c=(0., 0.)):
    """distance (px) du centre c au bord le plus éloigné, dans la direction theta (0 devant, 90 gauche de Mira)"""
    a = np.radians(theta)
    dvec = np.array([np.sin(a), -np.cos(a)])
    best = np.nan
    for p, q in seg:
        p, q = p - c, q - c
        # intersection de la demi-droite t*dvec avec le segment p + s*(q - p)
        m = np.array([dvec, p - q]).T
        if abs(np.linalg.det(m)) < 1e-9:
            continue
        t, s = np.linalg.solve(m, p)
        if t > 0 and 0 <= s <= 1:
            best = t if np.isnan(best) else max(best, t)
    return best

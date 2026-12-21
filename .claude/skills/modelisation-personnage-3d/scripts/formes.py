import bpy, bmesh, math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def unit(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)

def courbe(P, m=3):
    """Catmull-Rom : passe par tous les points releves. Colonnes libres (x, y, z, rayon...)."""
    P = np.array(P, float); o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for k in range(m):
            t = k / m
            o.append(b + .5*t*(c-a + t*(2*a-5*b+4*c-d + t*(3*(b-c)+d-a))))
    return np.array(o + [P[-1]])

def grille(R, ferme=True, bouchons=False):
    """Rangees de meme taille -> sommets et quads."""
    n = len(R[0]); V = [p for r in R for p in r]; F = []
    for i in range(len(R) - 1):
        for j in range(n if ferme else n - 1):
            a, b = i*n + j, i*n + (j+1) % n
            F.append((a, b, b+n, a+n))
    if bouchons: F += [tuple(range(n))[::-1], tuple(range(len(V)-n, len(V)))]
    return np.array(V, float), F

def membre(arbre, centres, n=18, secours=.04):
    """Anneaux perpendiculaires a l'axe, poses sur la surface par lancer de rayon."""
    C = np.array(centres, float); T = unit(np.gradient(C, axis=0)); R = []
    for c, t in zip(C, T):
        u = unit(np.cross(t, (0, 1, 0))); w = np.cross(u, t); r = []
        for k in range(n):
            a = 2*math.pi*k/n; d = u*math.cos(a) + w*math.sin(a)
            h = arbre.ray_cast(Vector(c), Vector(d))[0]
            r.append(np.array(h) if h else c + d*secours)
        R.append(r)
    return R

def meche(P, centre, n=6, plat=.34, m=3):
    """Meche ou ruban effile. P : (x, y, z, demi-largeur), racine vers pointe."""
    C = courbe(P, m); L = len(C); R = []
    for i in range(L):
        p = C[i, :3]; t = unit(C[min(i+1, L-1), :3] - C[max(i-1, 0), :3])
        o = p - centre; o = unit(o - t*(o @ t)); s = np.cross(o, t); w = max(C[i, 3], 3e-4)
        R.append([p + w*(s*math.cos(2*math.pi*k/n) + o*plat*math.sin(2*math.pi*k/n)) for k in range(n)])
    return grille(R, True, True)

def orienter(V, F):
    """Faces coherentes, normales vers l'exterieur, meme sur un maillage ouvert."""
    me = bpy.data.meshes.new('t'); me.from_pydata([tuple(p) for p in V], [], F)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    c = sum((f.calc_center_median() for f in bm.faces), Vector()) / len(bm.faces)
    if sum(f.calc_area() * f.normal.dot(f.calc_center_median() - c) for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update(); bm.verts.ensure_lookup_table()
    F = [tuple(v.index for v in f.verts) for f in bm.faces]; N = np.array([v.normal[:] for v in bm.verts])
    bm.free(); bpy.data.meshes.remove(me); return F, N

def vetement(V, F, dedans, jeu=.0035, niveaux=2):
    """Copie la peau la ou dedans(p) > 0, coupe exactement au bord, decale vers l'exterieur.
    Renvoie sommets, faces, aretes de bord. Le bord sert a poser l'ourlet."""
    V = np.asarray(V, float); F, N = orienter(V, F); T = []
    for f in F:
        for k in range(1, len(f) - 1):
            T.append([(V[f[i]], N[f[i]]) for i in (0, k, k+1)])
    T = [t for t in T if any(dedans(p) > -.03 for p, _ in t)]
    for _ in range(niveaux):
        U = []
        for t in T:
            m = [((t[i][0]+t[(i+1) % 3][0])/2, (t[i][1]+t[(i+1) % 3][1])/2) for i in range(3)]
            U += [[t[0], m[0], m[2]], [m[0], t[1], m[1]], [m[2], m[1], t[2]], m]
        T = U
    cle, P, G = {}, [], []
    def num(q):
        k = tuple(np.round(q[0], 6))
        if k not in cle: cle[k] = len(P); P.append(q)
        return cle[k]
    for t in T:
        f = [dedans(p) for p, _ in t]; q = []
        for i in range(3):
            j = (i+1) % 3
            if f[i] > 0: q.append(t[i])
            if (f[i] > 0) != (f[j] > 0):
                u = f[i] / (f[i] - f[j])
                q.append((t[i][0]*(1-u) + t[j][0]*u, t[i][1]*(1-u) + t[j][1]*u))
        if len(q) > 2:
            ids = [num(x) for x in q]; ids = [x for i, x in enumerate(ids) if x != ids[i-1]]
            if len(ids) > 2: G.append(tuple(ids))
    W = np.array([p for p, _ in P]) + unit(np.array([n for _, n in P])) * jeu
    E = {(g[i], g[(i+1) % len(g)]) for g in G for i in range(len(g))}
    return W, G, [e for e in E if (e[1], e[0]) not in E]

def retrait(V, F, angle, niveaux):
    """Silhouette : retrait en % de la hauteur, 0 = point le plus saillant.
    Avant du personnage vers -Y. Niveaux strictement entre 0 (sommet) et 1 (bas)."""
    V = np.asarray(V, float); E = np.array([(f[i], f[(i+1) % len(f)]) for f in F for i in range(len(f))])
    h, b = V[:, 2].max(), V[:, 2].min(); t = math.radians(angle); r = []
    for q in niveaux:
        z = h - (h-b)*q; A, B = V[E[:, 0]], V[E[:, 1]]; s = (A[:, 2] < z) != (B[:, 2] < z); A, B = A[s], B[s]
        p = A + (B-A) * ((z-A[:, 2]) / (B[:, 2]-A[:, 2]))[:, None]
        r.append((p[:, 0]*math.cos(t) - p[:, 1]*math.sin(t)).max())
    r = np.array(r); return (r - r.max()) / (h-b) * 100

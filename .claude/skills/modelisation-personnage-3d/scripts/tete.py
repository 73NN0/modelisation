"""D'un releve 2D (json) a une tete 3D en anneaux inclines, puis controle sur les vues.
Depend de numpy et scipy. Usage : python3 tete.py releve.json sortie.obj

Repere : x lateral, y profondeur (avant negatif), z vers le haut ; unite interne : pixel de face.
Idee : chaque anneau relie un point du profil avant a un point du profil arriere situe plus haut.
Le profil est donc respecte par construction. La face donne la largeur. Le trois quarts, lui,
sert a trouver ce que ni la face ni le profil ne disent : la rondeur des joues."""
import json
import sys
import numpy as np
from scipy.optimize import least_squares


class Releve:
    def __init__(s, chemin):
        s.d = json.load(open(chemin)); s.v = s.d["vues"]; f = s.v["face"]
        s.bas = f["bas"]; s.H = f["bas"] - f["haut"]

    def niveau(s, vue, Y):
        """Y d'une vue -> hauteur au-dessus du menton, en pixels de la vue de face."""
        v = s.v[vue]; return (v["bas"] - np.asarray(Y, float)) / (v["bas"] - v["haut"]) * s.H

    def fonction(s, vue, nom, axe=0.):
        """Contour [Y, X] -> fonction de la hauteur."""
        a = np.array(s.d[nom], float); z = s.niveau(vue, a[:, 0]); o = np.argsort(z)
        return lambda q: np.interp(q, z[o], (a[:, 1] - axe)[o])


def long_courbe(P, n):
    """n points a intervalle regulier le long d'une ligne brisee."""
    P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    t = np.linspace(0, s[-1], n); return np.c_[[np.interp(t, s, P[:, k]) for k in range(P.shape[1])]].T


def anneaux(R, rondeur, n_sections=31, n_tour=48, incline=True, nez=True):
    """Tableau (sections, tour, 3). rondeur : exposant avant, du sommet au menton (2 = ellipse)."""
    ap = R.v["profil"]["axe_x"]; W = R.fonction("face", "demi_largeur_face")
    a = np.array(R.d["profil_avant_sans_nez"], float); avant = np.c_[a[:, 1] - ap, R.niveau("profil", a[:, 0])]
    b = np.array(R.d["profil_arriere"], float); arriere = np.c_[b[:, 0] - ap, R.niveau("profil", b[:, 1])]
    base, vrai = R.fonction("profil", "profil_avant_sans_nez", ap), R.fonction("profil", "profil_avant_dessin", ap)
    if incline:
        A, B = long_courbe(avant, n_sections), long_courbe(arriere, n_sections)
    else:  # version naive, gardee pour comparer : tranches horizontales
        z = np.linspace(R.H * .995, 1, n_sections); o = np.argsort(arriere[:, 1], kind="stable")
        A = np.c_[base(z), z]; B = np.c_[np.interp(z, arriere[o, 1], arriere[o, 0]), z]
    e = np.interp(np.linspace(0, 1, n_sections), np.linspace(0, 1, len(rondeur)), rondeur)
    t = 2 * np.pi * np.arange(n_tour) / n_tour; out = np.zeros((n_sections, n_tour, 3))
    for i in range(n_sections):
        p = np.where(np.cos(t) > 0, e[i], 2.); c, s = np.cos(t), np.sin(t)
        r = (np.abs(c)**p + np.abs(s)**p)**(-1 / p); c, s = c * r, s * r   # superellipse
        m = (A[i] + B[i]) / 2; d = (A[i] - B[i]) / 2
        yz = m + np.outer(c, d); w = W(m[1])
        out[i] = np.c_[w * s, yz]
    if nez:  # relief etroit : il n'elargit pas toute la section
        y0 = np.abs(out[..., 0]); av = np.cos(t)[None] > 0; z = out[..., 2]
        out[..., 1] += av * (vrai(z) - base(z)) * np.exp(-(y0 / 9.)**2)
    return out


def bord(P, angle, z):
    """Silhouette avant (minimum lateral) du maillage tourne, aux hauteurs z."""
    a = np.radians(angle); u = P[..., 0] * np.cos(a) + P[..., 1] * np.sin(a); h = P[..., 2]; r = np.full(len(z), np.inf)
    for (u0, h0), (u1, h1) in [((u[:-1], h[:-1]), (u[1:], h[1:])), ((u, h), (np.roll(u, -1, 1), np.roll(h, -1, 1)))]:
        u0, h0, u1, h1 = (q.ravel() for q in (u0, h0, u1, h1))
        for k, q in enumerate(z):
            s = (h0 < q) != (h1 < q)
            if s.any():
                r[k] = min(r[k], (u0[s] + (u1[s] - u0[s]) * (q - h0[s]) / (h1[s] - h0[s])).min())
    return r


def regler(R):
    """Cherche les rondeurs qui collent au trois quarts du dessin. Renvoie rondeurs, ecarts en px."""
    v = R.v["trois_quarts"]; a = np.array(R.d["trois_quarts_avant"], float)
    z = R.niveau("trois_quarts", a[:, 0]); cible = a[:, 1] - v["axe_x"]
    ecart = lambda e: bord(anneaux(R, e, nez=False), v["angle_deg"], z) - cible
    s = least_squares(lambda e: np.r_[ecart(e), .4 * np.diff(e, 2)], np.full(9, 2.2), bounds=(1.3, 5.), diff_step=.02)
    return s.x, z, ecart(s.x), ecart


def faces(P):
    n, m = P.shape[:2]
    return [(i*m + j, (i+1)*m + j, (i+1)*m + (j+1) % m, i*m + (j+1) % m) for i in range(n-1) for j in range(m)]


def obj(chemin, P, F, k):
    with open(chemin, "w") as f:
        for x, y, z in P.reshape(-1, 3) * k: f.write(f"v {x:.5f} {z:.5f} {-y:.5f}\n")
        for q in F: f.write("f " + " ".join(str(i + 1) for i in q) + "\n")


if __name__ == "__main__":
    R = Releve(sys.argv[1]); e, z, d, ec = regler(R); P = anneaux(R, e); F = faces(P)
    print("rondeurs :", np.round(e, 2)); print("ecart trois quarts, px : moyen %.1f, max %.1f" % (abs(d).mean(), abs(d).max()))
    print("avec une simple ellipse : moyen %.1f, max %.1f" % (abs(ec(np.full(9, 2.))).mean(), abs(ec(np.full(9, 2.))).max()))
    obj(sys.argv[2], P, F, R.d["echelle_m_par_px"]); print(P.shape[0]*P.shape[1], "sommets,", len(F), "quads ->", sys.argv[2])

"""Pose les traits du dessin (rouge) sur le volume, dans les trois vues.
Usage : python3 superposer.py releve.json planche.png sortie.jpg"""
import sys
import cv2
import numpy as np
from rendu2d import poser, rendre
from tete import Releve, anneaux, faces, regler

R = Releve(sys.argv[1]); T = cv2.imread(sys.argv[2]); e, _, d, _ = regler(R); P = anneaux(R, e); F = faces(P); k = 2; col = []
for nom, angle in (("face", 0), ("trois_quarts", R.v["trois_quarts"]["angle_deg"]), ("profil", 90)):
    v = R.v[nom]; x0, y0 = int(v["axe_x"]) - 140, v["haut"] - 10; l, h = 280, R.H + 40
    im = cv2.resize(T[y0:y0+h, x0:x0+l], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    r = rendre(P, F, angle, ((v["axe_x"] - x0) * k, (v["bas"] - y0) * k), k * (v["bas"] - v["haut"]) / R.H, (l * k, h * k))
    b = poser(np.full_like(im, 240), r); b[im.min(2) < 70] = (40, 30, 215); col.append(b)
cv2.imwrite(sys.argv[3], np.hstack(col)); print("ecart moyen du trois quarts : %.1f px" % abs(d).mean())

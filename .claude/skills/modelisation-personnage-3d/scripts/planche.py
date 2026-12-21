"""Outils 2D : poser une grille sur une planche, lire un contour, superposer.
Depend de numpy et opencv seulement. Aucune valeur propre a un personnage."""
import cv2
import numpy as np

ROUGE, BLEU, NOIR = (40, 30, 215), (190, 90, 20), (20, 20, 20)


def texte(im, s, p, t=.42, c=NOIR, e=1):
    cv2.putText(im, s, p, cv2.FONT_HERSHEY_SIMPLEX, t, (255, 255, 255), e + 3, cv2.LINE_AA)
    cv2.putText(im, s, p, cv2.FONT_HERSHEY_SIMPLEX, t, c, e, cv2.LINE_AA)


def grille(im, x0, y0, x1, y1, pas=20, gros=100, zoom=3):
    """Agrandit la zone et trace une grille graduee en pixels de la planche D'ORIGINE.
    On lit donc directement les coordonnees a mettre dans le code."""
    o = cv2.resize(im[y0:y1, x0:x1], None, fx=zoom, fy=zoom, interpolation=cv2.INTER_CUBIC)
    f = o.copy()
    for x in range(-(-x0 // pas) * pas, x1, pas):
        cv2.line(f, ((x - x0) * zoom, 0), ((x - x0) * zoom, o.shape[0]), BLEU if x % gros else ROUGE, 1)
    for y in range(-(-y0 // pas) * pas, y1, pas):
        cv2.line(f, (0, (y - y0) * zoom), (o.shape[1], (y - y0) * zoom), BLEU if y % gros else ROUGE, 1)
    o = cv2.addWeighted(f, .55, o, .45, 0)
    for x in range(-(-x0 // pas) * pas, x1, pas):
        texte(o, str(x), ((x - x0) * zoom + 2, 12), .38)
    for y in range(-(-y0 // pas) * pas, y1, pas):
        texte(o, str(y), (2, (y - y0) * zoom - 3), .38)
    return o


def masque(im, seuil=40):
    """Vrai la ou l'image differe du fond (couleur du coin haut gauche)."""
    return np.abs(im.astype(int) - im[2, 2].astype(int)).sum(2) > seuil


def bords(m, x0, x1, y):
    """Premier et dernier pixel de la figure sur la ligne y, entre x0 et x1. None si vide."""
    s = np.where(m[y, x0:x1])[0]
    return None if len(s) == 0 else (x0 + int(s[0]), x0 + int(s[-1]))


def metres(X, Y, axe, sol, echelle):
    """Pixels de la planche -> metres. z monte, Y descend."""
    return (np.asarray(X, float) - axe) * echelle, (sol - np.asarray(Y, float)) * echelle

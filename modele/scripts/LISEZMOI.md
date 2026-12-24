# Mira V21 / scripts

Python avec bpy, numpy, scipy, opencv-python-headless. Lancer depuis ce dossier, dans cet ordre :

1. `python3 build.py` : construit tout (mira.pkl, cles.pkl)
2. `python3 regard.py` : test de l'oeil lointain, de 0 a 90 deg
3. `python3 export.py` : Mira-V21.glb et Mira-V21.blend
4. `python3 verif21.py` : controle des fichiers et des pilotes
5. `python3 planche21.py 14 1000` : planche

## Cheveux (en cours, pas encore dans build.py)

`python3 cheveux_lance.py` : relevé, coque, contrôle, planche `cheveux-controle.png`. La coque n'est pas encore assemblée avec Mira : elle sort en `cheveux_coque.obj`. Voir le guide, 4.7 et 11.

yeux.py contient les traces de l'oeil dans chaque vue (TR_, CILS). Modifier un trace suffit : la cle suit.

## Poids pour le moteur (poids.py)
a = angle horizontal camera/tete en degres, + = camera a la gauche de Mira. x = valeur absolue de a.
P = cote proche (G si a >= 0, sinon D), L = l'autre cote.

- t = lissage(15, 38, x) si x < 38, sinon max(0, (90 - x) / 52)
- p = borne entre 0 et 1 de (x - 38) / 52
- l = lissage(15, 38, x) si x < 38, sinon 1
- lissage(b, h, x) : q = borne 0-1 de (x - b) / (h - b), puis q*q*(3 - 2*q)

| Objet | Cle | Poids |
|---|---|---|
| Tete | trois_quarts_P | t |
| Tete | profil_P | p |
| Aile_P, Sourcil_P | trois_quarts | t |
| Aile_P, Sourcil_P | profil | p |
| Aile_L, Sourcil_L | lointain | l |

Toutes les autres cles a 0. Difference avec l'etude d'Astra : rien ne bouge avant 15 deg, « lointain » reste a 1 jusqu'au profil, et Sourcil a aussi une cle trois_quarts.

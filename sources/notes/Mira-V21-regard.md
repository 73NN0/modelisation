# Mira V21 / le regard change avec l'angle

21 décembre 2026, par Opus, d'après l'étude d'Astra. **En attente de l'avis de Louis.** Sans cheveux.
Livré : Mira-V21.glb, Mira-V21.blend, Mira-V21-scripts.zip, Mira-V21-regard.png.

## Méthode (yeux.py, cles.py)
Reprise du principe d'Astra : tout l'œil change avec l'angle. Au lieu de déplacer des sommets par numéro dans le GLB, l'œil est construit cinq fois avec les mêmes sommets : face, proche à 38°, proche à 90°, lointain à 38°, lointain à 90°. Une clé = un état moins la face.
Les tracés (TR_, CILS) sont relevés sur la planche dans chaque vue. Corriger un tracé corrige la clé.

## Poids pour le moteur
x = |angle| en degrés, + = caméra à la gauche de Mira. P = côté proche (G si angle ≥ 0), L = l'autre.
- lissage(x) : q = borné 0-1 de (x − 15)/23, puis q²(3 − 2q)
- t = lissage(x) si x < 38, sinon max(0, (90 − x)/52)
- p = borné 0-1 de (x − 38)/52
- l = lissage(x) si x < 38, sinon 1

| Objet | Clé | Poids |
|---|---|---|
| Tete | trois_quarts_P / profil_P | t / p |
| Aile_P et Sourcil_P | trois_quarts / profil | t / p |
| Aile_L et Sourcil_L | lointain | l |

**Différences avec l'étude :** rien avant 15° ; « lointain » reste à 1 jusqu'à 90° (il retombait à 0, c'est ce qui détachait les cils) ; une clé trois_quarts en plus sur Sourcil, sinon il s'enfonce dans le front entre 38 et 90°.

## Contrôles [Mesuré]
- Testé à 0, 8, 15, 20, 30, 38, 42, 46, 50, 55, 60, 66, 72, 80, 90° et −38, −55, −72, −90° : iris et blanc ne touchent jamais le fond.
- L'iris lointain disparaît derrière le nez vers 50°.
- Hauteur des iris, lointain contre proche : 650,3 / 649,4 à 15° ; 651,8 / 649,6 à 20° ; 661,8 / 651,1 à 38° (px de planche, visible).
- Blanc visible de face, par œil : 296 px² en V20, 197 en V21. Iris 388, puis 343.
- Oreilles, corps, tenue, nez, bouche : 153 pièces sur 153 identiques à la V20. Peau hors contour des yeux : 0,000 px de déplacement de face.
- GLB réimporté : 31 042 triangles, 10 objets, clés à 0. Pilotes du .blend égaux à poids.py de −90 à 90°.

## Contour
Trait du visage réduit de 25 % dans le rendu de planche. Oreilles et corps non modifiés. Le GLB ne contient pas de contour. Le .blend affiche seulement le liseré fin de Blender.

## Limites
- Le .blend : la rotation libre dans la fenêtre Blender n'a pas pu être testée (pas d'interface ici). Testé en déplaçant la caméra par script.
- Rotation horizontale seulement. Plongée et contre-plongée non testées ; le sourcil proche avance jusqu'à 7 mm vers 38°, ce qui peut se voir de haut.
- Cil lointain de profil : trois pointes, le dessin montre un crochet plus épais.
- L'œil lointain à 55° n'a pas de dessin de référence.

## Suite
Cheveux, sur demande de Louis.

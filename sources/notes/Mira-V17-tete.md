# Mira V17 / tête sans cheveux

21 décembre 2026. **En attente de l'accord de Louis avant les cheveux.** Corps et tenue : géométrie V16 inchangée.

## Méthode (visage.py)
- Unités : pixels de la vue de face, rangée du bas de Planche-tete-Mira.png. Échelle 0,2258 m / 276 px. Axe X 244,5 (face), 1086 (profil), 657,5 (trois quarts, vue à environ 42°).
- Recalage des vues en hauteur sur crâne, yeux, menton : fonctions p2f (profil vers face) et q2f (trois quarts vers face).
- Contours lus sur l'image : largeur (W_), avant (FR), arrière (BK), cou (NF, NB). L'exposant de section avant est ajusté par niveau sur la silhouette de trois quarts, sauf au niveau des yeux (réglé à la main).
- Maillage : rayons depuis le centre du crâne. Un anneau suit l'arête de mâchoire, un autre le pli mâchoire-cou, où se séparent Visage et Cou.
- Yeux, bouche, sourcils : tracés sur la vue de face, posés le long de la normale du visage.

## Fichiers
- tete_seule.py puis planche.py : contrôle rapide de la tête (planche.py [taille] [échantillons]).
- build.py : modèle complet, sans cheveux. 27 498 triangles, dont 10 872 pour la tête.
- Anciens cheveux : tete_mesh.py et build_v16.py.

## Silhouette avant et après [Mesuré]
Écart moyen en px (tête de 276 px, 1 px = 0,82 mm), maillage sans trait de contour, lignes des cils exclues. V16 recentrée au mieux en horizontal, V17 non recentrée. Face et arrière séparés.

| Vue, zone | V16 avant / arrière | V17 avant / arrière |
|---|---|---|
| Trois quarts, crâne | 16,2 / 4,1 | 0,4 / 1,4 |
| Trois quarts, visage | 6,6 / 7,5 | 1,5 / 8,5 |
| Trois quarts, cou | 5,3 / 17,1 | 12,2 / 14,5 |
| Profil, crâne | 10,4 / 8,5 | 0,4 / 0,4 |
| Profil, visage | 7,7 / 2,0 | 0,7 / 0,7 |

Attention : la V17 est construite sur ces contours. Le bon score de profil et de l'avant du trois quarts n'est donc pas une preuve indépendante. L'arrière du trois quarts et le cou, eux, n'ont pas servi au réglage. Le trois quarts suppose un angle de 42°.

À faire : export.py ne connaît pas encore « Cou ombre » et « Conque », qui iraient dans le groupe Armure.

## Écarts connus
- La vue de trois quarts du dessin ne se superpose pas aux deux autres : bouche, cou et oreille y sont décalés d'environ 10 à 15 px (sur 276 de hauteur de tête). Face et profil ont eu la priorité.
- Œil de profil : iris trop large, blanc externe caché, aile des cils trop courte.
- Cils du côté lointain, visibles sur le dessin de profil et de trois quarts : non faits.
- Oreille de face : intérieur peu lisible.

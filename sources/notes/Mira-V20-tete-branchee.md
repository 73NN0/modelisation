# Mira V20 / tête branchée sur le corps

21 décembre 2026, par Opus. Sans cheveux. Oreille et yeux de face : validés par Louis en V19, gelés.
Fichiers livrés à Louis : Mira-V20.glb, Mira-V20-scripts.zip, Mira-V20-controle.png.

## Cou
- **Cause du cou tordu :** la V18 et la V19 l'affinaient pour le garder dans le foulard. Le corps avait en plus son propre moignon de cou (3 anneaux), en double.
- **Correction :** moignon retiré, cou évasé selon le dessin de face, dernière rangée posée exactement sur l'anneau d'épaules du corps (36 sommets, vers 1,44 m). Écart de couture : 0 mm.
- **Demi-largeur [Mesuré, maillage sans trait] :** 40 px en haut, 48 à Y 804, 68 à Y 822. Dessin : environ 40, 48 et 70.
- **Profil :** la base suit le corps, pas le dessin. À Y 822 : 1070 à 1153 px, contre 1058 à 1172 sur le dessin.
- **Foulard :** inchangé, le cou n'en ressort pas. Seul l'avant du tour de cou noir est avancé d'environ 2 mm.

## Ombre du cou
V symétrique peint sur le maillage (Cou ombre, Cou trait). Le cou a un ton de base constant : l'éclairage ne crée plus d'ombre d'un seul côté.

## Lèvres
8 anneaux ajoutés entre nez et menton, déplacement plafonné à 3 px (plafond atteint).

## Clés de forme pour le moteur
- 4 objets séparés : Sourcil_G, Sourcil_D, Aile_G, Aile_D (G = gauche de Mira).
- Clé « profil » : 0 = face (défaut), 1 = tracé du dessin de profil. Sommets posés sur la surface du visage.
- À piloter côté par côté, selon l'angle entre la tête et la caméra. Courbe d'angle non testée dans le moteur.

## Contrôle du GLB [Mesuré, après réimport]
29 994 triangles, dont 13 584 pour la tête et le cou. 4 clés présentes, à 0. Objets : Tete, Corps, Foulard, Cape, Armure, Bottes, plus les 4 ci-dessus. Pas de squelette. Contour noir et tons selon la lumière absents du GLB : seulement des couleurs de sommets.

## Reste ouvert
- De trois quarts, l'aile des cils est trop longue avec la clé à 0. Une valeur intermédiaire est à essayer dans le moteur.
- Œil de profil toujours plus court que le dessin : ouverture gelée.
- Nez et bouche : traits V17.
- L'ombre sous la mâchoire finit un peu carrée de trois quarts, sous l'oreille.
- Contour du crâne anguleux, à couvrir par les cheveux.

## Suite
Cheveux, sur demande de Louis.

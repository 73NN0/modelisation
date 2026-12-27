# Essai 9 · Une racine et deux pointes

25 décembre 2026 · Branche `astra/frange-flux` · Étude locale sur copie. La V21 et les scènes précédentes restent intactes.

[Annotations de Louis et intention](essai-8.md#retour-de-louis-sur-la-tempe--25-décembre) · [Scène à dix vues](../sources/essais/tempe/Mira-tempe-essai9.blend) · [Scène animée](../sources/essais/tempe/Mira-Brise.blend) · [Brise en vidéo](../planches/Mira-brise.mp4)

![Comparaison des rendus de Blender](../planches/Mira-tempe-essai9.png)

## Ce que je retiens

Le bord inférieur de la grande mèche accompagne maintenant la joue jusqu’à la pointe. Au-dessus du pavillon, la branche large suit le carré vers l’arrière. Je préfère ce raccord à celui de l’essai 8. La surface qui accueillera la barrette reste trop uniforme. Sur l’intérieur, une petite arête est encore visible de profil. Le départ au sommet forme encore une marche et le profil opposé montre toujours une pointe isolée devant le nez. La barrette et la queue sont absentes de la scène.

La [planche générée](../planches/Mira-tempe-intention.png) a plu à Louis pour la direction de la tempe. Le [triangle sombre entouré](../sources/louis/25-ouverture-frange.webp) n’est pas à reproduire. En trois-quarts Blender, les couches de la frange opposée sont conservées. Sur la ligne y = 210 de la grille de 760 px, les premiers impacts à partir de x = 144 sont Carre_18, Lame, Diagonale et A, sans vide entre elles. Une ouverture fine existe plus à l’extérieur entre Boucle et Lame à y = 250. Même constat aux images 1 et 43. Ces coupes ne garantissent pas la fermeture sous tous les angles.

## Construction

Les points de départ sont les relevés C et D de [cheveux_flux.py](../modele/scripts/cheveux_flux.py), le chemin de raie de l’essai 7, la pointe de C de l’essai 8 et les directions des croquis 22 et 23. Le partage de la largeur, la profondeur des bords et la suite cachée derrière le pavillon sont des hypothèses de sculpture. La planche générée ne donne aucune cote. Le maillage de Tripo n’a pas été repris.

C et D sont remplacés par un seul maillage C. Un anneau de 24 sommets se sépare en deux anneaux de 10 et 14 qui partagent le sommet de jonction. La pointe de joue conserve ses coordonnées. C2 suit le dessous vers l’arrière. Le shader lit deux attributs sur C pour suivre la longueur et le travers des branches. Les autres mèches gardent leur phase d’encrage.

![Passes et vues de contrôle](../planches/Mira-tempe-controles.png)

| Passe | Constat | Masse en trop de profil |
|---|---|---:|
| 8 | Deux petites pointes et un relief au-dessus | 6,67 % |
| 9.1 | Racine commune, mais Carre_02 traverse encore le bord visible | 6,12 % |
| 9.2 | Carre_02 reculé, C2 reste proéminente sous le retour | 6,23 % |
| 9.3 | C2 plus fine et plus haute, raccord plus lisible | 6,21 % |

Je retiens la troisième passe pour la continuité. La première obtient le meilleur chiffre de silhouette de profil. Les écarts de recalage sont ceux de [l’essai 5](essai-5.md#limites-des-contrôles-historiques). Les deux rendus intermédiaires sont moins échantillonnés.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 38,15 % | 10,51 % | 4,13 % | 8,31 % |
| +38° | 22,95 % | 4,96 % | 6,36 % | 6,64 % |
| Profil | 13,82 % | 16,13 % | 6,21 % | 12,41 % |
| Dos | — | — | 7,23 % | 5,43 % |

De face, la frange en trop augmente de 6,74 à 10,51 %. La couverture baisse sur les trois vues. Les catégories changent localement puisque le retour arrière fait maintenant partie de C. Le contrôle laisse dix excès ouverts, sept au dos, deux de profil et un de trois quarts. Les pointes du dos restent trop régulières. Les cinq mesures des iris sont identiques à celles de l’essai 8. À −38°, l’iris droit reste masqué par Lame et Diagonale. Les avertissements de relevé sur les valeurs manquantes persistent. Aucun seuil ni arbitrage modifié.

## Brise et matière

Une copie fixe la caméra à +38°. Vingt et une mèches ou parties de mèches reçoivent des rotations progressives par section, avec un retard croissant vers la pointe. Les poses sont enregistrées en clés de forme tous les trois pas, puis interpolées. Aucun os ajouté. Le shader conserve son encrage. C’est une brise écrite à la main, sans calcul du vent ni réaction aux collisions.

Sur les 72 images et la première répétée, la partie supérieure de C et sa pointe arrière restent fixes. La pointe de joue se déplace au maximum de 21,2 mm à l’image 43. Aucun croisement détecté entre C et la tête ou entre faces de C sans sommet commun. Les contacts entre mèches ne sont pas contrôlés. C possède 961 sommets, 960 faces et un seul bord ouvert de 24 arêtes à la racine. Le retour à la première pose a été vérifié sur C.

Pour une réaction émotionnelle, une pose volontaire des guides pourrait s’ajouter au mouvement retardé. Les reflets et stries peuvent suggérer des fibres à l’intérieur des masses. Une fusion ou une goutte qui se détache changerait la topologie. Réserver l’essai SDF ou métaballes à ce changement de forme, avec la [goutte](../sources/astra/6-matiere/Mira-goutte.blend) comme point de départ. Ces pistes restent à tester.

## Rejouer

Depuis la racine, avec Blender 4.3.2, les dépendances de l’essai 8 et FFmpeg. Donner 1 ou 2 à la place du 3 pour les passes intermédiaires. Le fichier animé s’ouvre sur la boucle. La scène statique conserve ses dix vues.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_tempe.py "$d" 3
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_encre.py -- "$d" 1 2 3 4 5 6 7 8 9 10
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P flux_iris.py
blender -b --python-exit-code 1 -P profil_tripo.py -- "$d" "$d/Mira-Encre.blend"
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P tempe_brise.py -- "$d"
blender -b "$d/Mira-Brise.blend" --python-exit-code 1 -P tempe_verifier.py
blender -b "$d/Mira-Brise.blend" -o "$d/frames/####" -a
ffmpeg -framerate 24 -i "$d/frames/%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart "$d/Mira-brise.mp4"
```

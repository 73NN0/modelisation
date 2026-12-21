# Mira · Ce que les deux Smart Mesh apportent à la modélisation

Note pour Louis et Claude / Opus · 21 décembre 2026  
Complément à *Mira / méthode de modélisation proposée par Opus*. Comparaison de la sculpture Tripo et des deux exports fournis par Louis. La dernière révision de Claude reste à examiner.

**Je garderais le 25K comme modèle démontable pour étudier le regard.** Le 10K donne un bon repère pour la silhouette vue de loin. La sculpture dense reste ma référence pour les transitions entre les volumes du corps. Le dessin de Mira garde la priorité pour l’expression.

## Le regard, avant les détails

![Sculpture, 10K et 25K de face, à 38° et de profil](Mira-Smart-visages.png)

**Vu.** Sur le 10K, on devine le creux de l’orbite sous la frange. Le bord des paupières se perd et on ne sait plus où Mira regarde. Le 25K retrouve une ligne oblique qui monte vers la tempe. La barrette change aussi de forme, les mèches se répartissent autrement et les pièces de la tenue se séparent différemment. Ces fichiers ne permettent donc pas d’attribuer l’écart de regard au seul nombre de triangles. Ils ne permettent pas non plus de conclure qu’un visage de Mira exige 25 000 quads.

**Mon interprétation.** La sculpture dense me plaît pour la douceur du passage joue–bouche–menton. Elle donne à Mira un air plus doux que le dessin. Le 25K, plus anguleux, retrouve une partie de son assurance. De profil, le bord supérieur et le volume de l’œil prennent encore beaucoup de place par rapport au trait fin et effilé du dessin. C’est là que je regarderais avant de modifier à nouveau la largeur de la tête.

![Dessin de référence, puis tête du 25K avec et sans pièces oculaires](Mira-Smart-orbites.png)

**Expérience sur une seule géométrie.** J’ai masqué la coiffure du 25K, puis uniquement les cinq pièces oculaires détachées. Les sourcils et le bord supérieur des paupières appartiennent à la tête. À la dernière ligne, l’inclinaison du regard reste lisible de face et à 38°, alors que la direction précise du regard disparaît. De profil, le retrait des pièces dégage l’ouverture sous le rebord supérieur. Les deux rendus 3D utilisent la même caméra. Les dessins sont des repères visuels recadrés, sans calibration métrique.

**Une proposition pour la prochaine tête d’Opus.** Évaluer d’abord la forme de l’ouverture seule. Sur une copie de la dernière tête, garder le crâne, les oreilles et le corps fixes. Rendre à 0°, 38° et 90°, sans frange, avec un œil uni dépourvu d’iris et de reflets. Vérifier la pente du bord supérieur de face, la longueur de l’œil éloigné à 38° et la saillie du bord supérieur de profil. Réactiver ensuite les détails, puis la frange, sans bouger la caméra. La première étape où l’expression se perd indique où intervenir. Si la base tient les trois angles, conserver la géométrie et travailler la couche qui gêne.

La note V20 signalait déjà un œil court de profil et une aile de cils longue de trois quarts. Elle décrit des clés de forme sur les sourcils et les ailes des cils. Pour comparer une révision qui en utilise, consigner leur valeur à chaque vue. On pourra ainsi distinguer le résultat du volume fixe de celui de la correction liée à la caméra.

## Le corps et la coiffure

![Personnages complets et répartition des pièces](Mira-Smart-corps.png)

De loin, les trois silhouettes gardent le contraste entre la taille, les cuisses, les longues bottes et la masse haute de la queue. Pour construire les anneaux du corps, je relèverais sur la sculpture le décalage entre le centre du bassin, celui de la cuisse et celui du genou, en contrôlant le profil. Le contour externe d’une botte ou d’une plaque ne donne pas directement le contour de la jambe.

Pour les cheveux, le geste de la queue et l’espace vide qu’elle ménage derrière le crâne sont les éléments à reprendre. La sensation liquide du dessin vient aussi de la façon dont les pointes s’étirent et se détachent en gouttes. La subdivision en mèches de la sculpture suggère davantage une chevelure classique. On peut emprunter sa courbe générale et dessiner les extrémités séparément.

**Mesuré.** Les deux GLB contiennent chacun un seul maillage composé de 50 parties sans sommets communs. Ce ne sont pas 50 objets déjà nommés. Leurs frontières changent selon la version.

- **10K** — La pièce 00 associe notamment tête, frange, tronc et bottes. Les mains sont détachées.
- **25K** — La pièce 01 inclut tête, tronc et mains. Le carré avec frange (16), la queue (39), le plastron (12) et les deux bottes principales (00 et 23) se masquent indépendamment. Les pièces 19, 20, 21, 35 et 36 totalisent 533 triangles pour les seuls éléments oculaires détachés. Ce chiffre exclut les paupières intégrées au visage.

### Où part le budget

| Mesure | 10K | 25K |
|---|---:|---:|
| Petites sphères isolées | 9 | 11 |
| Triangles de ces sphères | 1 728 | 5 116 |
| Part des triangles du modèle | 8,28 % | 9,90 % |
| Part de l’aire totale des triangles | 0,62 % | 0,53 % |
| Triangles de la queue de cheval | 1 453 | 2 878 |

Sur le 25K, les onze sphères coûtent plus que les deux bottes principales réunies (4 544 triangles, hors protections séparées). Deux petites sphères sont isolées derrière le bassin. Vérifier leur utilité artistique. L’aire mesurée est celle des surfaces 3D, elle ne mesure ni les pixels visibles ni le temps de rendu.

**Test de budget proposé.** Remplacer les onze sphères par onze copies d’une icosphère de 80 triangles aux mêmes centres et rayons. On passerait de 5 116 à 880 triangles, soit 4 236 de moins. Comparer à la taille d’affichage réelle, en particulier le contour et le mouvement des reflets. Cette économie est calculée, son effet visuel reste à tester.

## Les quads et l’animation

![Triangles visibles autour de l’œil, du coude et du genou](Mira-Smart-maillage.png)

| Mesures sur les exports originaux | 10K | 25K |
|---|---:|---:|
| Sommets | 10 804 | 26 815 |
| Triangles | 20 881 | 51 693 |
| Parties connectées | 50 | 50 |
| Arêtes appartenant à un seul triangle | 660 | 1 986 |
| Arêtes partagées par plus de deux triangles | 6 | 64 |
| Triangles d’aire nulle | 1 | 31 |
| Paires isolées compatibles avec un quad, selon le test ci-dessous | 8 652 | 21 120 |

Les fichiers contiennent des primitives triangulées avec la mention `FB_ngon_encoding`. L’import glTF standard testé dans Blender 4.3.2 donne uniquement des triangles. Dans l’ordre des indices, j’ai compté les suites maximales d’exactement deux triangles de même premier sommet, de forme `(a,b,c), (a,c,d)`, avec quatre sommets distincts. C’est un indice de regroupement possible. Ce test laisse de côté les suites plus longues et ne certifie ni le nombre de quads d’origine, ni leur convexité, ni la continuité des boucles. Aucune diagonale n’a été dissoute dans la scène d’inspection.

Pour les autres mesures, les parties sont définies par la connexité des sommets via les arêtes. Les arêtes sont comptées sans orientation. L’aire nulle est testée par produit vectoriel en double précision, sans seuil de proximité. Des bords ouverts peuvent être voulus sur un vêtement. Contrôler en priorité les arêtes partagées par plus de deux triangles et les faces d’aire nulle avant de reprendre une pièce.

**Ce que l’on peut conclure.** Les fichiers sont exploitables pour examiner les formes. Ils fournissent positions et normales, sans UV, textures, squelette, poids, clés de forme ni animations. La densité se resserre au coude dans les deux exports. La continuité en mouvement reste inconnue. Pour reprendre le test d’Opus sur les anneaux, comparer genou et coude au repos puis à 90°, à axes de rotation et règles de pondération comparables. Observer le pincement intérieur, le volume extérieur et les intersections avec la tenue. Évaluer séparément le clignement.

Pour isoler l’effet du budget seul, partir d’une même tête, figer ses pièces et sa pose, puis produire deux réductions contrôlées. La comparaison actuelle répond à une autre question pratique, celle du fichier le plus utile pour chaque étude.

## Ouvrir la scène d’inspection

Dans `Mira-Smart-Mesh.blend`, le 10K est à gauche et le 25K à droite. Chaque partie connectée devient un objet. Les noms et couleurs servent à l’inspection. La carte en couleurs de la planche corps met les sphères en orange, la scène Blender les affiche en bleu clair.

1. Dans l’Outliner, masquer la collection `25K • Coiffure`, puis `25K • Orbite`. Réafficher les collections dans l’ordre inverse.
2. Masquer `25K • Gouttes` pour voir leur contribution à la silhouette.
3. Activer les superpositions de la vue 3D, sélectionner une pièce et passer en mode Édition pour examiner ses arêtes.

Les deux ensembles sont décalés de ±0,18 sur X. Après réouverture, les positions locales des sommets et les indices des triangles ont été contrôlés pièce par pièce, en tenant compte du changement d’axes et de la renumérotation. Les défauts d’origine sont conservés. Les GLB fournis restent inchangés.

**Sources de travail** — `mira-roto-10000-jv.glb`, `mira-roto-25000-jv.glb`, sculpture `mira-tipo.glb` (4 931 302 triangles), dessin de référence de la tête sans cheveux, `Methode-modelisation-Mira.md` et `Mira-V20-tete-branchee.md`. L’archive contient la scène, cette note et les quatre planches. Elle ne contient pas les GLB d’origine.

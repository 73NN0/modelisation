# Essai 12 · La boucle passe sous le pan latéral

25 décembre 2026 · `astra/frange-flux` · [Scène Blender](../sources/essais/dessous/Mira-dessous-essai12.blend) · [Essai 11](essai-11.md)

![Ancien et nouveau raccord en lumière douce, séparation des couches, profil et trois-quarts](../planches/Mira-dessous-essai12.png)

## Ce que Louis a précisé

La mèche au-dessus de l’oreille continue vers la nuque. Celle qui revient sur la joue est déjà présente dessous avant que les deux contours divergent. Dans l’essai 11, la boucle naissait à une bifurcation visible et un bout du carré sortait à la jonction. Changer la direction de la pointe ne pouvait pas résoudre le problème.

![Tempe annotée](../sources/louis/30-tempe-superposition.webp)
![Coupe des deux mèches](../sources/louis/31-coupe-rubans.webp)
![Profil annoté](../sources/louis/32-profil-superposition.webp)

## Relevé et construction

Le profil 32 situe la ligne jaune au passage de la rouge vers (121, 174), puis vers (148, 184) et (184, 193) au-dessus de l’oreille. [Le script](../modele/scripts/cheveux_dessous.py) consigne les neuf points et recale le nez, le menton et trois repères du pavillon sur le profil de 1 200 px. Échelle 4,865 et translation (−161,10, −369,84). Les résidus vont de 11 à 39 px. Le dessin donne la trajectoire et la coupe 31 précise l’ordre des surfaces. Les têtes ayant des proportions différentes, je garde la pointe de l’essai 11 et adapte le pan à la longueur du carré de Mira.

[Inference] Deux rubans C et D de 373 sommets chacun partent de la région de la raie. C descend sous D et garde le retour sur la joue. D survole le pavillon. La profondeur, l’épaisseur et le prolongement caché de C sont des choix de sculpture. Carre_01 recule vers l’intérieur et l’arrière pour dégager la jonction. La barrette et la queue restent hors de cet essai.

| Passe | Constat | Excès de profil | Excès à +38° |
|---|---|---:|---:|
| 11 | Petite bosse au raccord | 4,87 % | 6,70 % |
| 12.1 | Bosse retirée, 48 paires de faces C/D se croisent | 5,41 % | 6,70 % |
| 12.2 | Dessous de D moins bombé, racine de C affinée, plus de croisement C/D. Carre_04 coupe le bord à l’arrière | 5,39 % | 6,70 % |
| 12.3 | Pan prolongé et épaissi au-dessus de l’oreille | 5,39 % | 6,70 % |

Le point blanc sur D visible à la première passe a été retiré du matériau à partir de la deuxième, comme sur les autres mèches de la tempe. Le script actuel reproduit cet encrage final sur les trois géométries.

## Contrôles et limites

![Trois passes, vues opposées, retrait de la frange](../planches/Mira-dessous-controles.png)

Dans Blender, image 3, objet D, données du maillage, clés de forme, faire varier **Soulever** entre 0 et 1. La clé est à zéro à l’ouverture. [Le contrôle](../modele/scripts/dessous_lecture.py) teste les valeurs 0, 0,25, 0,5, 0,75 et 1. Aucune intersection entre C et D ni avec la tête sur ces cinq poses. Les couleurs de repérage sont réservées aux rendus de contrôle. Cette clé permet d’inspecter la construction. Le mouvement au vent reste à tester sur cette nouvelle topologie.

Au repos, aucun croisement entre faces sans sommet commun au sein de C ou de D. Des croisements subsistent avec le carré, notamment C avec C2, Carre_00 et Carre_01 et D avec Carre_04 et Carre_05. Le bord arrière de D rentre encore dans le carré. La forme se lit mieux en lumière douce que dans le rendu sombre. Le contrôle de silhouette pénalise un peu plus le profil qu’à l’essai 11.

Sur les dix vues, la comparaison des positions évaluées, indices, matrices, visibilités et caméras avec l’essai 11 ne trouve de changements que sur C et Carre_01, avec D en plus. Les cinq mesures des iris et les deux retraits sont identiques. L’œil droit reste couvert à −38°. De dos, les pointes demeurent régulières et la frange dépasse toujours devant le nez au profil opposé.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 40,71 % | 10,09 % | 4,13 % | 8,31 % |
| +38° | 23,43 % | 6,02 % | 6,70 % | 6,64 % |
| Profil | 18,50 % | 11,46 % | 5,39 % | 12,41 % |
| Dos | — | — | 7,23 % | 5,42 % |

D compte à nouveau dans les guides de frange. Les mesures de frange de l’essai 11 incluaient la fourche dans C. Les onze excès signalés après les trois passes restent classés comme écarts du modèle à corriger (D+1 à D+7, P+1 à P+3, Q+4). Les avertissements de relevé sur les valeurs absentes persistent. Aucun arbitrage ni seuil modifié.

## Reproduire depuis la racine

Blender 4.3.2 et dépendances des essais précédents. Remplacer le numéro de passe 3 par 1 ou 2 pour les géométries intermédiaires.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_dessous.py "$d" 3 --controle
blender -b --python-exit-code 1 -P flux_scene.py -- "$d"
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_encre.py -- "$d"
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P tempe_traits.py -- "$d"
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P dessous_lecture.py -- "$d"
blender -b "$d/Mira-Traits.blend" -o "$d/portrait-#" -f 3,1,2,4,5,6,7,8,9,10
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P tempe_velours.py -- "$d" 790
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P flux_iris.py
```

## Piste de repli proposée par Louis après l’essai 12

![Planche retenue pour les grands volumes](../sources/louis/33-volumes-de-repli.webp)

Louis aime aussi cette coiffure plus simple. Il propose de s’en inspirer si l’essai en cours ne convainc pas. La préférence porte sur l’ensemble de la coupe, au-delà de la seule tempe. Au [retour suivant sur les deux profils](../sources/louis/34-retour-tempe-12.webp), Louis juge l’essai 12 meilleur. Conserver cette superposition pour la suite du travail sur la tempe. La coupe complète reste à évaluer.

La capture 33 reprend la [planche d’intention](../planches/Mira-tempe-intention.png), retouche générée à partir du [montage Tripo et dessin](../sources/louis/20-tripo-et-dessin.webp). Aucun maillage du dépôt ne correspond exactement à la retouche. Le [profil Tripo 25K](profil-tripo.md) fournit un repère de volume. Pour retrouver cette coupe sur la V21, garder le pan continu au-dessus de l’oreille, la boucle indépendante dessous et le bombé du carré qui se resserre vers la nuque. Laisser la queue séparée.

Si cette piste est reprise, comparer à caméra et lumière identiques, en trois temps.

1. Refaire les grandes masses en lumière douce. Vérifier en tournant la tête si la [fente sombre de la frange](../sources/louis/25-ouverture-frange.webp) révèle un vide ou une surface dans l’ombre. Dans le premier cas, prolonger le dessous d’une mèche voisine en gardant la pointe libre et le regard dégagé. Dans le second, ajuster la transition de lumière. L’ouverture de la planche ne suffit pas à diagnostiquer un trou dans le modèle.
2. Sur les mêmes volumes, tester des reflets qui suivent le trajet des mèches. Garder la raie et les grands pans lisibles à petite taille.
3. Ajouter quelques pointes fines uniquement aux endroits où leur silhouette ou leur mouvement apporte quelque chose. Comparer au rendu précédent pour repérer toute nouvelle accumulation au milieu de la frange.

Aucune modification de la scène à ce stade. Cette piste reste dans la branche des cheveux.

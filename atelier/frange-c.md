# De la raie à la frange · Étude C

Astra, 27 décembre 2026. **Résultat partiel.** Conserver [B](frange-b.md). La scène C est une copie de travail de B. La tête V21, les guides de la frange, le pan D, la boucle devant l’oreille, les matériaux et les cinq vues de la caméra animée conservent leurs réglages. La queue et la barrette restent hors étude.

## Ce que j’ai pu déduire du volume existant

Le Smart Mesh 25K permet de détacher la queue et de couper ensemble le carré et la frange. Ils appartiennent à la même composante de 6 775 triangles. Sur le 10K, le carré est solidaire de la tête dans le maillage importé. J’ai donc retenu le 25K pour distinguer la peau et les cheveux. La topologie générée ne permet pas de retrouver avec certitude les mèches cachées ou une méthode d’animation.

Sur B, la vue à +38° montre une longue ouverture claire. Dans la coupe à X −40 mm, la surface extérieure passe de **Couche** à 30° à **A2** à 40° puis **A3** à 60°. A2 plonge entre ses voisines. Aux mêmes angles de lecture sur le 25K, le relief se poursuit avec une légère bosse. On peut tester cette continuité sur la mèche existante, sans ajouter une racine ni fermer toute la tête.

![Relief mesuré dans les coupes, à échelle verticale identique](../planches/frange-coupes.svg)

Huit plans parallèles au profil, de X −55 à −20 mm, pas 5 mm. Le 25K est normalisé à 1,77 m, pieds à zéro. Dans chaque coupe, le centre des rayons est 92 mm sous le sommet de la peau, à Y −36 mm pour Tripo et −20 mm pour Mira. Ces choix de centres sont des conventions. De la verticale vers le front, on relève le dernier contact avec les cheveux de 30° à 60°, par pas de 1°. On soustrait au rayon la droite reliant ses valeurs à 30° et 60°. Le graphique montre cet écart en fonction de l’angle, pas la forme du crâne.

| X en mm | Tripo 25K | B | C |
|---|---:|---:|---:|
| −55 | +1,5 | −12,4 | −0,6 |
| −50 | +2,8 | −13,1 | −0,9 |
| −45 | +2,8 | −13,7 | −1,1 |
| −40 | +2,7 | −15,9 | −3,5 |
| −35 | +3,2 | −17,0 | −6,7 |
| −30 | +3,1 | −18,3 | −10,5 |
| −25 | +3,2 | −19,9 | −16,0 |
| −20 | +4,0 | −9,7 | −9,7 |

Valeurs à 40°, en mm, arrondies. Les deux crânes ont des proportions différentes. La mesure renseigne sur le sens du relief et ne définit aucune épaisseur obligatoire. C réduit le creux sur sept coupes. À −20 mm la surface rencontrée est A3, inchangée. À −40 mm le creux persiste également autour de 45°.

## Trois passes sur une seule pièce

1. Relever le dos du ruban A2 de 14 mm au maximum. L’ouverture disparaît presque à +38° mais le contrôle rejette le croisement avec Rappel. Le pan rencontre aussi Raie. Passe écartée.
2. Raccourcir la zone de déformation à 13 mm d’amplitude maximale et retarder la montée. Les mèches ne se croisent plus, une petite ouverture subsiste.
3. Avancer le début de la montée en atténuant le bord qui passe sous Raie. La grande ouverture à +38° devient un filet sombre avec un point clair. Les pointes et les sections initiales sont conservées. Aucune autre mèche de frange ne se déplace de plus de 0,0001 mm. Le texte Rubans.py intégré à C reproduit la modification à chaque reconstruction.

**Limites.** Au profil, deux petites ouvertures restent visibles sous le sommet. Dans la fenêtre de contrôle, 11 rayons sur 225 ne rencontrent aucune surface, contre 15 sur B. La pénétration de A2 dans Couche existait déjà. On relève 116 paires de faces en intersection contre 104 sur B, ce qui ne mesure pas leur profondeur. Aucun croisement détecté entre les cinq rubans ni avec la tête. Le soulèvement de D au-dessus de la boucle passe sur cinq poses. Le contrôle complémentaire de l’iris droit à −38° retrouve 211 points jaunes visibles sur 343. De dessus, le centre sombre et les départs radiaux du carré restent à traiter. Les vues de face et à −38° changent peu. La suite à examiner concerne le bord supérieur de la sous-couche et le raccord avec A3, surtout à X −25 mm.

## Reproduction

Blender 4.3.2, depuis la racine du dépôt. LOT est le dossier décompressé de Mira-Franges-A-B.zip. Le GLB de Tripo doit être matérialisé par LFS. La mesure travaille en arrière-plan dans un processus distinct qui ouvre les trois fichiers sans les sauvegarder.

```sh
d=$(mktemp -d)
f=modele/scripts/frange
b="$LOT/sources/essais/frange/Mira-Frange-B.blend"
c="$d/Mira-Frange-C.blend"
blender -b -Y "$b" --python-exit-code 1 -P "$f/raccord_c.py" -- "$d" --vues
blender -b -Y "$c" --python-exit-code 1 -P "$f/controle.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$f/coupes_c.py" -- sources/tripo/mira-25000.glb "$b" "$c" "$d"
```

Le dernier script écrit coupes.tsv et frange-coupes.svg. La planche illustrée Mira-Frange-C.png juxtapose les rendus Tripo du [démontage antérieur](profil-tripo.md) à +38° et +90° aux vues 2 et 3 de B et C. Les rendus et la scène sont fournis séparément du commit. Les nouveaux calculs de coupe utilisent le GLB lui-même.

# La carte de la coiffure : neuf pièces, leurs trajets, leurs largeurs

27 décembre 2026, branche `opus/hierarchie-cheveux`. Ce qu'il faut savoir avant
de construire quoi que ce soit. Rien n'est modélisé ici.

À lire avec `planches/Mira-carte-pieces.png` (les trajets) et
`planches/Mira-largeurs.png` (les largeurs). Les chiffres sont dans
`sources/essais/carte/largeurs.tsv`. Les scripts sont
`modele/scripts/cheveux_carte.py` et `cheveux_largeurs.py` ; ni l'un ni l'autre
ne construit de géométrie.

## Pourquoi cette étape existe

Les essais 1 à 13 ont tous commencé par poser des guides — 33 à l'essai 5, 61 à
l'essai 3 — sans s'être accordé d'abord sur le nombre de pièces, leurs trajets
et leur ordre de recouvrement. Le défaut que Louis signale depuis l'essai 6
(« amas autour de la raie », « le milieu est trop fouillis », « PS2 ») est un
défaut de **hiérarchie**, pas de matière. L'essai 4 l'a prouvé en creux : changer
la matière (métaballes) n'a rien corrigé, parce que le défaut était un étage
plus haut.

## Les neuf pièces

| Pièce | Ce que c'est | Rang |
|---|---|---:|
| `A1` `A2` `A3` | la masse balayée vers l'avant, trois départs en escalier le long de la raie ; `A3` est la longue qui descend à la joue | 4, 3, 2 |
| `A4` | la mèche centrale, qui descend au milieu du front | 1 |
| `B1` `B2` | le côté de la barrette ; `B2` fait le tour par le haut avant de tomber droit devant l'oreille | 3, 2 |
| `C` (`C1`…`C6`) | la masse arrière, six arcs partant de l'attache | 4 |
| `D` | la mèche de tempe : descend sous `A3`, file en arrière sous `B2` et sous `C`, ressort derrière l'oreille | 5 |
| la queue | — | — |

Rang 1 = le plus devant. Ordre validé par Louis le 27 décembre ; le rang de `D`
vient de lui.

**La carte est incomplète par le bas, pas par le haut** : les petites mèches de
bord n'y sont pas, et Louis signale qu'il en reste d'autres qu'il n'a pas
tracées. La structure, elle, y est.

## Les trois choses apprises

### 1. Les trajets sont des arcs, pas des cordes

Première version : une droite de la naissance à la pointe. Louis a tout
redessiné en courbes qui épousent le crâne (`sources/louis/38` et `41`). C'est
le plus net de dos, où ses arcs arrivent en bas **verticalement** quand nos
rayons arrivaient en biais.

[Inference] C'est probablement la cause des « grands pans plats », des « murs
droits » et de « la marche à la raie » relevés depuis l'essai 7 : une mèche
posée sur une tête suit la surface, une droite tracée dans le plan de l'image
la traverse, et une corde produit un plat.

### 2. La raie est courte, et elle ne se voit jamais

Louis l'a tracée et nommée (`sources/louis/42`) : du sommet au milieu du crâne
avant, et elle s'arrête là. `A3` naît de son extrémité.

Le guide `Raie` de l'essai 7 « apparaissait par fragments » parce qu'il
essayait de rendre visible un **intervalle**. Une raie n'est pas une mèche :
c'est ce qui sépare deux mèches. Elle est toujours recouverte par la mèche la
plus haute.

### 3. Les bords intérieurs des mèches n'existent pas sur le dessin

Première méthode essayée pour les largeurs : isoler les traits sombres par un
filtre chapeau-bas, puis chercher le premier trait de chaque côté du trajet.
Raté — la moitié des rayons traversaient toute la chevelure sans rien
rencontrer.

La cause vaut pour toute la suite : **sur ce dessin, les mèches intérieures ne
sont pas séparées par des traits**, mais par des dégradés de valeur et des
reflets. Seul le contour extérieur est tracé. Chercher un bord intérieur, c'est
inventer une valeur.

## Ce qui est mesuré

Échelle : `0,818 mm` par pixel de planche (`cheveux_crane.S_`). Tête de 226 mm.

### Les dents du bord bas [Mesuré]

Là où la chevelure se termine, le contour est festonné, et la largeur d'une
dent **est** la largeur d'une mèche à sa pointe. C'est la seule largeur que le
dessin donne franchement.

| Vue | Dents | Mini | Médiane | Maxi |
|---|---:|---:|---:|---:|
| dos | 11 | 4,9 mm | **15,5 mm** | 22,9 mm |
| profil (nuque) | 8 | 8,2 mm | **13,1 mm** | 25,4 mm |

Du simple au quintuple entre la plus fine et la plus large. **Les pointes du
dessin sont très inégales** — à l'opposé des « pointes régulières » reprochées
depuis l'essai 5.

Pas de mesure de face : devant, les pointes de la frange se recouvrent en
longueurs trop inégales, ce n'est pas un feston.

### L'écartement des trajets [Mesuré]

Distance projetée entre trajets voisins. Cette valeur ne fixe aucune limite de diamètre. Une mèche peut recouvrir sa voisine. Les repères D de la carte et du modèle E désignent des rôles différents. Dans E, D est le pan supérieur et C la boucle du dessous.

| Pièce | racine | milieu | pointe |
|---|---:|---:|---:|
| `A3` (face) | 12,2 mm | 33,5 mm | 45,8 mm |
| `A4` (face) | 13,3 mm | 29,8 mm | 43,7 mm |
| `B2` (face) | 9,7 mm | 20,5 mm | 49,1 mm |
| `D` (profil) | 16,5 mm | 32,7 mm | 32,0 mm |
| `C1`…`C6` (dos) | 24,5 mm | 26 à 41 mm | 26 à 42 mm |

**Les trajets se rapprochent vers la raie.** Le dessin ne donne pas directement la largeur des racines. Vérifier les sections et masquer les couches pour lire le recouvrement. Apparier un repère physique entre deux vues, jamais deux bords apparents par leur seule hauteur.

## Ce qui reste à trancher

1. L’ordre et la profondeur des recouvrements à la nuque.
2. La mobilité du carré. L’essai 14 à sillons est écarté. La coque sert uniquement de cible invisible.
3. **Les petites mèches de bord**, non relevées.

## Deux contrôles à ajouter avant le prochain essai

De la planche trouvée par Louis
(`sources/references-externes/planche-controles-vrm/`) :

- un rendu des **normales** en fausses couleurs : un plat devient une grande
  zone d'une seule teinte. C'est le seul contrôle qui aurait montré d'un coup
  d'œil les pans plats que Louis a dû repérer lui-même ;
- une **carte de distance** en fausses couleurs plutôt qu'un pourcentage : un
  écart se situe au lieu d'être résumé ;
- et sa grille **versions × angles**, meilleure que nos planches actuelles.

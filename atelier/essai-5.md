# Essai 5 · Quelle mèche cache le regard ?

25 décembre 2026 · Branche `astra/frange-flux` issue de `ea2b063` · Essai partiel, trois passes de réglage terminées. La V21 reste le modèle de référence. Ni la queue de cheval ni la barrette ne sont traitées.

[Planche de comparaison](../planches/Mira-frange-essai5.png)

À +38°, le front est plus dégagé qu’avec les rubans de l’essai 3. La raie paraît assemblée par plaques. À −38°, l’iris droit disparaît sous deux mèches. De profil, le volume en avant du front reste trop faible et une pointe flotte devant le nez. De dos, la masse reste trop large à droite et les bouts sont trop réguliers.

## Reproduction

Depuis la racine, avec Blender en ligne de commande, NumPy, SciPy, OpenCV et scikit-image. Utiliser un dossier de sortie neuf. Essai rejoué avec Blender 4.3.2.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_flux.py "$d" --champ
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_iris.py
```

La scène contient les rubans. Les images 1 à 7 montrent +38°, face, +90°, −38°, −90°, −142° et dos. Les images 8 et 9 soulèvent B à +38° et −38°. L’image 10 masque la frange à +38°. Ce sont des poses de contrôle. Les retraits du diagnostic s’effectuent en mémoire et ne sont jamais enregistrés dans la scène. Les images `sans-Lame.png` puis `sans-Diagonale.png` sont cumulatives.

## Deux hypothèses indépendantes

- **Tracé.** 13 guides de frange et 20 du carré sur une couche fine. Les correspondances entre les deux dessins, les racines cachées, les épaisseurs, la torsion et les recouvrements restent des hypothèses. Le trois quarts à +38° est utilisé dans la construction, conformément à l’arbitrage. Le côté opposé n’a pas de dessin. Pour la partie cachée du carré, le calcul reprend le recalage du Tripo 25K de la branche de départ.
- **Surface.** Les deux constructeurs relisent les mêmes stations de `guides.json`. Le champ de l’essai 4 fusionne ici B, Diagonale, A et Eclat seulement. Les autres rubans restent en place. Voir `repos38.png` et `fusion.png`. Les couleurs de la fusion viennent du sommet voisin le plus proche, d’où des stries. La fusion locale ne répare pas la disposition des mèches. Ce test n’évalue ni la fusion de Lame ni un liquide animé.

Pour rejouer une édition, copier le JSON, modifier les centres dans cette copie, puis lancer `python3 cheveux_flux.py "$(mktemp -d)" --guides copie.json --champ`. Les centres suivent la convention (x, profondeur, hauteur en pixels de tête), les dimensions sont des demi-axes et la torsion est encodée par la direction extérieure. Le champ groupe quatre noms en dur et ne lit pas encore la propriété de groupe.

## Visibilité mesurée sur les rubans

À chaque angle, les clés du regard sont appliquées. Pour chaque rayon de la grille de 600 × 600 qui rencontre du jaune sur la tête sans cheveux, on relève la première pièce rencontrée avec les cheveux. On exclut pupille, reflets blancs et sclérotique. Le dénominateur varie avec l’angle. Les valeurs sont des échantillons de la partie jaune, jamais un pourcentage de l’œil entier.

| Vue | Jaune droit visible | Première pièce qui le cache |
|---|---:|---|
| Face | 297 / 353 | Diagonale 56 |
| +38° | 117 / 165 | A 48 |
| −38° | 0 / 350 | Lame 338, Diagonale 12 |
| −38° sans Lame | 166 / 350 | Diagonale 184 |
| −38° sans les deux | 349 / 350 | Eclat 1 |

Soulever B ne change aucun des comptes à ±38°. Les 12 rayons touchant Diagonale au repos sous-estiment donc son rôle. Elle se trouve aussi derrière Lame. L’iris gauche garde tous ses points jaunes dans ces vues.

## Limites des contrôles historiques

Le recalage de la face laisse 6,67 / 4,83 / 2,21 / 13,16 px d’erreur sur les quatre repères de `cheveux_releve.REP`. Pour le trois quarts, 6,67 / 3,51 / 3,78 / 6,71 px. Pour le profil, 4,32 / 8,58 / 9,15 / 6,11 px. Un avertissement de moyenne vide apparaît dans `cheveux_coque.cibles` sur des lignes sans relevé. Les guides sérialisés sont finis.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 49,04 % | 6,62 % | 4,40 % | 8,25 % |
| +38° | 26,72 % | 7,55 % | 6,83 % | 6,56 % |
| Profil | 14,91 % | 13,51 % | 4,93 % | 13,14 % |
| Dos | — | — | 7,27 % | 5,44 % |

Ces masques utilisent la tête au repos. Ils ne mesurent pas la visibilité de l’iris. La zone de frange dépend de la peau encore visible sous le carré. Le masque de masse atténue les pointes et le rapport réserve encore des zones à une frange future. Il reste onze taches à corriger, sept de dos, trois de profil et une à +38°. Les deux manques devant le front classés « frange à venir » restent visibles. Aucun seuil ni arbitrage n’a changé.

**Prochaine hypothèse à tester après revue.** Reprendre ensemble les trajectoires de Lame et Diagonale au niveau de la tempe droite. Conserver les pointes caractéristiques de face et à +38°. Vérifier à −38° puis en profil avant de toucher à la matière. Les retraits servent à isoler la cause et ne constituent pas une proposition de coupe.

# Essai 13 · Ce qui passe derrière l’oreille

25 décembre 2026 · [Essai 12](essai-12.md) · [Scène de matière](../sources/essais/plis/Mira-plis-essai13.blend) · [Script](../modele/scripts/tempe_plis.py)

Louis revient sur la [planche 33](../sources/louis/33-volumes-de-repli.webp) pour son style manga. Sa remarque porte sur les cheveux entre la boucle et le pavillon, qui semblent repartir en arrière. L’étude reste donc à la tempe. Elle distingue ce que le shader peut suggérer de ce qui change le contour.

![Référence, cartographie de l’essai 12 et test de matière sur les mêmes volumes](../planches/Mira-tempe-essai13.png)

## Trois indices sur la référence

Sur le profil en bas à droite de la planche d’intention, la boucle s’écarte de l’oreille. Un petit triangle de cheveux descend dans l’espace ainsi dégagé. Deux plis se resserrent vers le haut du pavillon. Une pointe ressort derrière le lobe en direction de la mâchoire. Le trois-quarts en haut à gauche reprend ces indices. Le grand pan qui porte la barrette reste presque lisse.

[Inference] Le regard relie les plis à la pointe derrière le lobe. La planche est une retouche 2D et ne permet pas de savoir si une même mèche fait tout le trajet. Le relief de la tempe s’explique déjà par les recouvrements et les changements de direction.

## Ce que montre réellement le maillage

La carte affecte une teinte à chaque objet visible dans cette zone. D est jaune, C rouge, C2 cyan, Carre_02 orange, Carre_03 rose, Carre_04 bleu grisé et Couche violette. Les matériaux de diagnostic sont retirés avant l’enregistrement de la variante. D seul est soulevé sur la vue de droite de la deuxième rangée.

Premier objet touché de profil, image 3, sur une grille orthographique de 760 × 760. Intervalles inclusifs.

| Ligne | C | Couche | C2 | Carre_02 | Carre_03 | Retour de D |
|---|---|---|---|---|---|---|
| 340 | 317–366 | 367–373 | 374–384 | 385–407 | — | 408 |
| 352 | 327–369 | 370–389 | 390–398 | 399–427 | 428–430 | 431 |
| 364 | 335–371 | 372–411 | — | 412–437 | 438–444 | 445 |

Le triangle est en grande partie la surface de fond. La petite mèche cyan disparaît sous le carré avant le pavillon. Le profil montre à nouveau la surface de fond derrière le lobe. La bordure y descend d’un seul tenant, là où le modèle de référence dessine une pointe libre.

## Test de matière

La première passe appliquait les plis à quatre pièces. Le motif se répétait à +38°. La seconde limite les deux plis à Couche et C2, les incline et diminue le contraste. Sur C et D, une variation de valeur sépare la boucle de la partie supérieure. Le shader utilise les coordonnées locales au repos. Les reflets restent stylisés. Cette étude ne teste ni la simulation ni le mouvement des mèches.

En comparant les dix vues avant et après, les positions évaluées des sommets, les indices, les matrices, les visibilités et les caméras sont identiques. Les onze écarts de silhouette de l’essai 12 restent donc ouverts. Les deux rangées du bas comparent l’encrage au même angle et sous le même éclairage. La première rangée confronte deux modèles différents et ne sert pas à isoler le shader.

**Conclusion provisoire.** En gros plan, les plis suggèrent le sens des cheveux et donnent un peu de profondeur au triangle. À taille de jeu, l’effet reste discret. Le shader ne résout ni le bord large sous la tempe ni l’absence de pointe derrière le lobe. L’impression « PS2 » évoquée par Louis porte aussi sur la coupe entière. Ce test local ne permet pas de l’attribuer à une cause unique.

Pour le prochain test de volume, conserver C et D. Étudier une mèche intérieure dont le bord se resserre devant l’oreille, passe sous D et réapparaît derrière le lobe. Vérifier qu’elle reste sous le pavillon en trois-quarts arrière. Comparer d’abord sans les plis peints pour isoler l’apport du relief. Garder la frange et la queue hors de ce test.

## Reproduire

Depuis la racine, avec Blender 4.3.2. Le script produit la carte au repos, la carte levée, les relevés de profil, la scène et six vues de la variante. Les images de l’encrage initial viennent de l’essai 12.

```sh
d=$(mktemp -d)
blender -b sources/essais/dessous/Mira-dessous-essai12.blend --python-exit-code 1 \
    -P modele/scripts/tempe_plis.py -- "$d" carte plis
```

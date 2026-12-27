# Essai 7 · Décaler la raie de Mira

25 décembre 2026 · Branche `astra/frange-flux`, commit `32c382c` · Proposition partielle après trois passes. Retour de Louis consigné en fin de page. La V21 reste la référence.

[Croquis et diagnostic de départ](essai-6.md#retour-du-25-décembre-après-la-planche) · [Scène avant](../sources/essais/raie/Mira-encre-essai6.blend) · [Scène après](../sources/essais/raie/Mira-raie-essai7.blend)

![Comparaison de la raie avec le dessin](../planches/Mira-raie-essai7.png)

## Ce que je retiens aujourd’hui

La raie se déplace vers la gauche de Mira, à droite sur la vue de face. La grande mèche passe maintenant par-dessus le sommet et rejoint le front en courbe. À +38°, les mèches de la tempe suivent mieux le même mouvement. À l’endroit où elles se séparent de la frange, un petit raccord anguleux et un éclat coupé restent visibles. Le dessin suggère une naissance plus souple.

Le résultat me paraît préférable de face. Le profil reste un compromis. On voit moins la bosse apparue à la deuxième passe, mais la masse dépasse encore davantage le dessin qu’à l’essai 6. La pointe devant le nez reste isolée. Les angles sans dessin confirment deux défauts antérieurs, l’œil droit caché à −38° et les pointes régulières à la nuque. L’essai ne valide ni une coiffure complète ni une solution d’animation.

## Ce qui a changé

- Les guides du carré 19, 00 et 01 s’écartent à partir d’une zone décalée. Les guides Raie et A dessinent le retour vers la frange. C et D orientent les mèches de la tempe.
- Sept guides ont changé sur 33, dont une grande partie du trajet de la courte mèche 00. Les 33 extrémités ont les mêmes coordonnées. La sous-couche, le visage, les oreilles, le regard, les caméras et le shader de l’essai 6 sont conservés. Les reflets sont recalculés sur les nouveaux rubans.
- Le croquis indique un sens. Les repères approximatifs de la raie, sur le dessin original, vont de (275, 88) à (280, 153), en passant par (279, 104) et (275, 128). Leurs correspondances à +38° sont des estimations. Le script imprime ces repères après recalage. Les trajectoires, largeurs, épaisseurs et profondeurs ont été choisies à partir de ces repères et ajustées visuellement. Les erreurs des quatre repères de recalage par vue sont [consignées dans l’essai 5](essai-5.md#limites-des-contrôles-historiques).
- La position suggérée pour l’attache sert uniquement de repère de direction. La queue de cheval et la barrette sont absentes. La longueur des cheveux détachés et la façon de les relever restent à déterminer. [Voir la proposition de Louis](../sources/louis/17-raie-et-queue.webp).

## Les trois passes

![Passes successives et vues sans dessin](../planches/Mira-raie-controles.png)

| Étape | Sous-couche visible, en points | Masse en trop de profil | Observation |
|---|---:|---:|---|
| Essai 6 | 1 099 | 4,93 % | Triangle au centre et morceaux de mèches superposés. |
| Passe 1 | 1 593 | 6,56 % | Le départ se décale, mais des ouvertures apparaissent et un pan carré dépasse à la tempe. |
| Passe 2 | 800 | 8,16 % | La raie se lit mieux. Les guides avancent trop, surtout au-dessus du front. |
| Passe 3 | 424 | 5,98 % | Le volume est ramené vers le crâne. Il reste un raccord en escalier. |

Le [comptage](../modele/scripts/raie_visible.py) réutilise la fenêtre du diagnostic précédent, soit 58 853 rayons en vue de face. Il indique quand la sous-couche apparaît en premier. Il ne dit rien du nombre de surfaces cachées derrière, de la continuité de la séparation ni du goût de Louis. Une sous-couche entièrement cachée ne serait pas une preuve de réussite. Les rendus intermédiaires sont en 600 px, les rendus de comparaison en 1 200 px. Le comptage emploie la même grille indépendante du rendu.

### Vérifications de la passe 3

Les cinq vues et les deux retraits de `flux_iris.py` reproduisent les [comptages de départ](essai-5.md#visibilité-mesurée-sur-les-rubans). Le jaune de l’iris droit reste visible sur 297 points sur 353 de face, 117 sur 165 à +38°, aucun sur 350 à −38°. Soulever B ne le dégage pas. L’image 10 montre la répartition des pièces sous la frange.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 52,29 % | 6,32 % | 4,37 % | 8,30 % |
| +38° | 31,95 % | 7,02 % | 6,84 % | 6,59 % |
| Profil | 17,22 % | 18,58 % | 5,98 % | 13,14 % |
| Dos | — | — | 7,23 % | 5,44 % |

Les masques historiques reposent sur la tête au repos. Onze excès locaux restent à corriger, sept de dos, trois de profil et un à +38°. Les deux manques de profil classés « frange » persistent. Les zones masquées par la queue sur le dessin restent incertaines. Aucun seuil ou arbitrage modifié. Les avertissements de moyenne vide sur le relevé et de triangles dégénérés au tracé Freestyle persistent.

## Rejouer sans modifier les scènes conservées

Avec Blender 4.3.2, NumPy, SciPy, scikit-image et OpenCV, depuis la racine du dépôt. Dans les deux scènes, sélectionner l’image 2 pour la face, 1 pour +38° ou 3 pour le profil, puis F12. Le mode solide affiche les couleurs de contrôle.

```sh
cd modele/scripts
d=$(mktemp -d)
ref=../../sources/essais/raie
python3 cheveux_raie.py "$ref/guides-essai5.json" "$d/raie.json" 3
python3 cheveux_flux.py "$d" --guides "$d/raie.json"
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_encre.py -- "$d" 2 1 3 4 5 6 7 8 9 10
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P flux_iris.py
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P raie_visible.py -- "$d/rayons.json"
```

Le dernier argument de `cheveux_raie.py` permet aussi de rejouer les passes 1 et 2. Le fichier [guides-essai7.json](../sources/essais/raie/guides-essai7.json) conserve la sortie de la passe 3. Le générateur des trois passes a été rejoué et ses fichiers comparés à ceux des essais.

**Piste après revue.** Examiner le raccord au-dessus de la tempe à +38° avec l’attache repérée sur la vue de profil. Distinguer les mèches susceptibles de remonter vers elle de celles qui restent libres autour de l’oreille. Garder la longueur détachée comme hypothèse tant qu’aucune vue ne la confirme.

## Étude après le retour sur le profil

[Comparaison du dessin, de l’essai 7 et de Tripo 25K avec et sans queue](profil-tripo.md). Le croquis 18 de Louis et les relevés de visibilité sont conservés avec cette étude.

## Retour après la comparaison des volumes · 25 décembre

![Groupes de Tripo et dessin](../sources/louis/20-tripo-et-dessin.webp)

![Départs et arêtes signalés par Louis](../sources/louis/21-departs-annotes.webp)

Louis préfère le détail des mèches de Mira, particulièrement la frange et l’arrière. Il apprécie chez Tripo la lisibilité de la raie, de la mèche sous la barrette et de la queue. La silhouette de loin commence à fonctionner. De près, le dessus du front présente un départ bombé, une arche et une mèche qui semble sortir du milieu d’une autre. La tempe montre un grand pan plat et une cassure devant l’oreille. Priorité locale à l’avant. La proposition précédente de commencer par la nuque passe au second plan.

Pour la suite, Louis envisage une queue séparée. Sa courbe sur Tripo et la [scène de la goutte](../sources/astra/6-matiere/Mira-goutte.blend) sont des références pour cette étude ultérieure. Aucun comportement liquide ni état détaché n’est encore validé.

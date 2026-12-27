# Ce que le profil de Tripo suggère pour Mira

25 décembre 2026 · Après l’[essai 7](essai-7.md) · Branche `astra/frange-flux`. Étude des volumes. La géométrie de l’essai 7 reste inchangée.

![Profil annoté par Louis](../sources/louis/18-profil-frange-tempe-nuque.webp)

Le croquis invite à comparer le départ de la frange, le contour de la tempe et le bas des cheveux derrière l’oreille. Les traits sont lus comme des indications de direction. Les deux profils sur ce montage n’ont pas exactement la même taille.

![Mira, Tripo 25K et dessin de référence](../planches/Mira-profil-Tripo.png)

## Ce que montre le démontage du 25K

**Devant l’oreille.** Le groupe sous la barrette se divise en plusieurs pointes courbées vers la joue. L’une passe très près de l’œil à +38°. Sur Mira, la tempe reste dégagée et la mèche est plus courte. Le dessin suggère un compromis. Prolonger la courbe au-dessus de l’oreille, puis ramener la pointe vers la pommette sans traverser le regard.

**Derrière l’oreille.** Dans cette version 25K, le bord supérieur de l’oreille est partiellement recouvert et le pavillon reste visible de profil. La [note sur la sculpture d’origine](../sources/notes/Tripo-reference-revue.md) décrivait une oreille cachée. Il faut distinguer ces modèles. Sur le 25K, une mèche revient vers le cou sous l’oreille et les autres s’arrêtent à des hauteurs différentes. Sur l’essai 7, les grandes pointes descendent loin du cou et le dessous forme un triangle sombre. À +135°, le 25K montre aussi une rangée de petites dents trop régulières pour servir de modèle aux pointes de Mira.

**Frange.** La pointe isolée devant le nez appartient à Lame. À hauteur de l’œil, un espace la sépare du guide A. Tripo donne une idée de l’épaisseur possible du groupe en profondeur. Sa frange cacherait trop l’œil de Mira si on reprenait son chemin. Garder la priorité au trois quarts et contrôler également l’œil éloigné à −38°.

**Queue.** Dans le Smart Mesh 25K, le carré et la frange forment une seule pièce connectée. La queue et la petite pièce de l’attache se masquent séparément. La queue part haut sur la gauche du personnage, puis s’écarte du carré. L’enlever montre la surface cachée du carré. Cela ne simule pas des cheveux détachés et ne renseigne ni sur la longueur libre ni sur les mèches qui seraient prises dans l’attache.

## Première correction à essayer après revue

Commencer derrière l’oreille gauche. Suivre la courbe de la mèche du dessin qui pointe vers la nuque et amener une pointe courte devant le bord inférieur du carré. Examiner d’abord les guides Carre_04 et Carre_05 à leur jonction avec la sous-couche, puis le groupe Carre_06 et Carre_07. Préserver la vue sur le pavillon, la raie de face et le V de nuque du dessin de dos. Tester cette seule modification à +38°, +90°, +135° et de dos. Traiter Lame séparément, puisqu’elle agit aussi sur le regard.

## Ce qui a été mesuré

Les relevés du [profil de l’essai 7](../sources/essais/raie/profil-essai7.tsv) enregistrent le premier objet visible sur sept lignes de la grille de 760 × 760 pixels. L’origine est en haut à gauche. Chaque entrée donne le début d’un intervalle qui se termine à l’entrée suivante. Le signe `-` désigne le fond.

- À y = 420, Lame apparaît de x = 103 à 126, puis le fond de 127 à 176. A commence à 177. Devant l’oreille se succèdent C2 puis C. Derrière elle, Carre_04 puis Carre_05 prennent le relais.
- À y = 500, Couche apparaît entre x = 453 et 510. Une portion de Carre_13, du fond et Carre_12 précèdent la pointe de Carre_05. À y = 540, le fond occupe 61 pixels entre Carre_13 et Carre_05. À y = 570, les dernières pointes visibles appartiennent à Carre_07 et Carre_09.

Ces mesures concernent la projection de Mira et ne décrivent pas une distance physique au cou. L’espace est en partie laissé libre par les mèches du côté proche. Des pointes du côté opposé deviennent alors visibles. Cela explique pourquoi allonger tout le carré risquerait de conserver le même défaut.

## Reproduction et limites

La [scène démontable](../sources/astra/3-smart-mesh/Mira-Smart-Mesh.blend) contient les versions 10K et 25K. Le [script](../modele/scripts/profil_tripo.py) sélectionne les objets du 25K par collection et par nom. Il reprend le recalage de `cheveux_tripo.py` en utilisant la hauteur normalisée de 1,77 m, le facteur 0,97 et les repères du nez et du menton. Le code de construction de la coiffure emploie déjà le bord arrière de Tripo dans la zone cachée par la queue entre les hauteurs 560 et 700. Le présent examen ajoute un contrôle des directions et des recouvrements.

Les modèles sont présentés avec le même éclairage, des matériaux de contrôle, une caméra orthographique de 0,36 m, puis une vue élargie à 0,49 m pour la queue. Les dessins sont des repères visuels. Les proportions et le visage du 25K diffèrent de la V21. Ne pas déduire une translation chiffrée des seules images juxtaposées. Le rendu de contrôle rend les découpes du visage et des yeux plus apparentes. Aucune scène source n’est réenregistrée.

Depuis la racine, avec Blender 4.3.2, pour produire les vues et le relevé dans un dossier temporaire.

```sh
d=$(mktemp -d)
blender -t 7 -b --python-exit-code 1 -P modele/scripts/profil_tripo.py -- "$d"
cmp "$d/profil.tsv" sources/essais/raie/profil-essai7.tsv
```

[Capture de Louis](../sources/louis/19-essai7-trois-quarts.webp) · Première colonne, deuxième rangée. Il s’agit de Mira à +38° (tête V21, cheveux de l’essai 7). Les matériaux de contrôle remplacent temporairement les couleurs du visage et des iris.

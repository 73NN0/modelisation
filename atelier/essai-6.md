# Essai 6 · Une coupe, deux rendus

25 décembre 2026 · Branche `astra/frange-flux`, commit `f486ebc`. [Planche](../planches/Mira-encre-essai6.png). La V21 et les guides de l’essai 5 sont inchangés. Queue de cheval et barrette hors essai.

**Question.** Louis trouve le cinquième essai meilleur mais la coiffure évoque encore un personnage de PS2. Quel écart au dessin persiste avec un rendu manga sur les mêmes rubans ?

## Ce qui se voit

Dans [Cube to Sorin](../sources/references-externes/sorin/cube-to-sorin.mp4), entre 6,3 et 6,7 s, une première couche épouse le crâne. À 7 s, de larges mèches partent de la raie. À 8 s, des mèches plus fines se glissent entre les pointes. À 9,3 s, le reflet passe d’une mèche à l’autre avec des interruptions. Les nombres 26 et 28 sont affichés par l’auteur. La séquence ne montre pas de rig des cheveux et ne permet pas de déduire leur comportement physique.

**Lecture de la planche.** À +38°, le reflet relie plusieurs grandes mèches et les pointes se détachent mieux. Les départs au-dessus du front restent anguleux. De face, le reflet court presque horizontalement sur Mira alors que le dessin le fait plonger le long de la frange. Le profil montre le vide entre la pointe isolée et le nez. De dos et à −142°, la régularité des pointes saute aux yeux. À −38°, Lame et Diagonale cachent toujours tout le jaune de l’iris droit. Aucun arbitrage modifié.

**Trois passes de matière.** Un contour général traçait une couture au milieu du nez. Limiter le trait du visage à la silhouette extérieure a supprimé la couture. La deuxième bande de lumière formait des losanges trop réguliers. Des stries calculées dans la largeur de chaque mèche ont brisé cette répétition. Quelques petits points blancs subsistent côté ombre et le contour s’interrompt à la base du cou. Freestyle signale des triangles dégénérés pendant le tracé. Le maillage source est conservé.

**Limites.** La couleur est attachée aux rubans au repos par des attributs interpolés. Le reflet accompagne la clé de la mèche B et ne réagit pas à l’éclairage. Le dessin du reflet, les valeurs et la palette sont des choix artistiques. Les pièces restent séparées. Pas de test de simulation, de rig ou d’export moteur. Les trois vues dessinées servent de référence visuelle, sans nouveau recalage.

## Rejouer

Depuis la racine avec Blender 4.3.2 et une scène Mira-Flux.blend produite par [l’essai 5](essai-5.md). Ajuster le chemin de la scène. Les images 1 à 10 ont les mêmes angles et poses que dans l’essai 5. Dans Blender, F12 affiche le rendu complet. Le mode solide garde les anciennes couleurs de lecture.

```sh
scene=/chemin/vers/Mira-Flux.blend
d=$(mktemp -d)
blender -b "$scene" --python-exit-code 1 -P modele/scripts/flux_encre.py -- "$d" 1 2 3 4 5 6 7 8 9 10
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P modele/scripts/flux_iris.py
blender -b "$scene" --python-expr 'import bpy; s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=1200; s.cycles.samples=12' -o "$d/avant-#" -f 1,2,3,4,7
```

**Contrôles.** Rendus à 1 200 × 1 200, 12 échantillons, mêmes caméras. Comparaison des positions, de la connectivité, des couleurs d’origine et des transformations sur les dix poses. À l’image 10, il faut réafficher temporairement B dans les deux scènes pour forcer Blender à réévaluer cette mèche masquée. Après évaluation, les données comparées sont identiques. Les cinq comptages et deux retraits de flux_iris.py concordent avec l’essai 5. À −38°, Lame cache 338 points jaunes et Diagonale 12 sur 350. Les écarts de silhouette recensés dans l’essai 5 restent à traiter.

**Prochaine proposition.** Retracer ensemble Lame et Diagonale en gardant la raie et les extrémités reconnaissables. Chercher une grande courbe qui enveloppe le front, puis une pointe fine qui s’en détache. Vérifier les deux trois quarts et le profil avant de poursuivre le carré.

## Retour du 25 décembre après la planche

Louis juge la construction générale satisfaisante et constate l’apport du shader. Il signale un amas local autour de la raie. Il a tracé les directions à la souris. Lire les courbes comme des indications de mouvement, sans chercher à caler un sommet sur chaque pixel.

![Croquis de Louis, essai à gauche et dessin à droite](../sources/louis/17-raie-et-queue.webp)

![Détail du rendu et identification des pièces visibles](../planches/Mira-detail-raie.png)

Dans le rendu de face de l’essai 6, les guides du carré 19 et 00 se séparent au sommet de la tête. Une fenêtre triangulaire laisse voir la sous-couche entre ces deux pièces. Plus bas, la mèche appelée Raie apparaît par fragments entre la frange et la tempe. Elle ne constitue donc pas à elle seule une ligne de séparation continue. Sur la carte, le jaune désigne la sous-couche. Sur le croquis, il marque la direction souhaitée de la raie.

**Méthode de lecture.** Image 2, caméra orthographique, 1 200 × 1 200. Pour chaque point de la grille x ∈ [446, 960[, y ∈ [38, 496[, origine en haut à gauche, pas de deux pixels, on prend le premier objet rencontré par le rayon de la caméra dans Blender. La carte décrit une projection de face. Elle ne mesure pas les collisions internes.

**Hypothèse de Louis.** Les cheveux détachés pourraient être plus longs derrière. Une partie de cette longueur remonterait vers l’attache à gauche de Mira. La demi-queue est une interprétation possible, les mèches courtes restant visibles à la nuque. Ni la longueur défaite ni le mouvement de l’attache ne sont établis par le dessin. Ne pas les présenter comme des décisions. Le test suivant porte sur la naissance des mèches. Garder la silhouette et les extrémités de la frange.

# Mira · Coiffure assemblée

27 décembre 2026, Astra. Étude E sur la tête V21. [La frange D](frange-d.md) reste le témoin. Louis souhaite juger le résultat d’ensemble. Cette proposition reste à valider.

La silhouette qui me convainc le plus est celle du trois-quarts gauche. On suit le mouvement du sommet jusqu’à la pointe sur la joue, et l’espace entre la nuque et la queue reste ouvert. Au dos, les pointes suivent encore une cadence trop régulière. Du côté sans barrette, le relief des mèches du dessus est plus rond et leur découpe plus appuyée que sur le dessin.

![Lecture du sommet, accessoires masqués](../planches/frange-sommet-e.svg)

## Pourquoi le dessus faisait un disque

Sur D, le noir au centre du tourbillon appartient à Couche. Entre les départs du carré, cette surface apparaît aussi plus loin vers le front. Les filets du matériau renforcent la disposition radiale. La [vue de dessus](../sources/astra/8-raie-dessus/raie-dessus-dessin.png) sert d’hypothèse pour la circulation des mèches. Le [profil annoté par Louis](../sources/louis/42-profil-la-raie.png) distingue la raie de l’attache. La [planche de tête](../sources/dessins/planche-tete.png) a guidé la longueur de queue retenue ici. Le dessin du [corps de dos](../sources/dessins/corps-dos-corrige.png) suggère une queue plus longue. Ce choix de portrait reste ouvert pour le corps.

Dix mèches à départ large se répartissent de part et d’autre d’une ligne courte décalée, trois autres relient l’avant et le côté droit. Leurs sections ovales se courbent transversalement. Leurs extrémités libres s’amincissent. Le carré reste dessous. Le bord frontal de Couche remonte le long de ses méridiens, les pointes de nuque tournent vers le cou. Les cinq guides de D et la boucle C sous le pan D restent en place. La tête et les yeux gardent la géométrie V21. Les vues supplémentaires réutilisent les poses existantes.

La queue a sa propre courbe en S, deux mèches plus fines et un anneau. L’attache s’enfonce dans le carré du côté gauche de Mira. La barrette en forme de serrure se pose sur le pan de tempe. J’ai repris la fluidité de la goutte avec une section variable. La clé **Brise** du maillage Queue • courant entraîne les deux filets voisins. C’est une déformation d’essai, sans simulation ni squelette. Les couleurs et les reflets sont préparés sur le maillage au repos.

## Ce que les variantes ont éliminé

- La première lecture isolée du dessus produisait des rayures blanches. L’attribut de reflet négatif restait trop proche de zéro après modulation par la strie. On coupe le reflet sur les zones qui ne le portent pas.
- Premier assemblage. Les pointes au-dessus de la barrette s’alignaient, une mèche se repliait sur elle-même, et la queue sortait du cadre au trois-quarts. J’ai repris les tangentes et la position de la queue.
- Deuxième assemblage. Le raccord central couvrait une partie du jour et les deux contre-courbes donnaient du mouvement à la queue. Il restait un creux devant l’oreille opposée et le pan près de la joue passait très près de l’œil.
- Version retenue. Un pan intérieur occupe le creux. La mèche de joue repart vers l’extérieur et les éclats de la queue suivent son mouvement. Dans la vue verticale sans queue, quelques interstices montrent encore la sous-couche.

## Contrôles effectués

| Lecture | D | E |
|---|---:|---:|
| Sous-couche visible du dessus sur 5 041 rayons | 1 560 | 10 |
| Hauteur à x = 0 au-dessus du sommet du crâne | 26,3 mm | 43,2 mm |
| Fond entouré à 80°, 85°, 90°, 95°, 100° en pixels | 97 / 27 / 0 / 2 / 0 | 20 / 0 / 0 / 2 / 0 |
| Jaune de l’iris droit visible à −38° | 211 sur 343 | 211 sur 343 |

Les rayons verticaux couvrent x de −35 à 35 et y de −50 à 20 mm, pas de 1 mm, accessoires masqués. La projection dessinée échantillonne à 2 mm. Mesurer la première surface distingue la sous-couche d’un passage jusqu’au fond. La baisse du nombre de rayons ne garantit ni la qualité du dessin ni la mobilité.

Sur la coupe au niveau du point le plus haut du crâne de chaque modèle, le [Tripo 25K](../sources/tripo/mira-25000.glb) donne 48,6 mm au centre. Les maxima sur la bande ±65 mm sont 49,3 mm pour Tripo, 30,2 pour D et 44,4 pour E. Le relief de E se rapproche de Tripo. Le maximum est à gauche de l’image dans E et à droite chez Tripo. Les deux têtes diffèrent et ces sections ne permettent pas d’identifier la racine d’une pièce cachée.

Même fenêtre et caméra que D pour les cinq profils. Sommet 11 couvre 77 anciens pixels de fond à 80° et 27 à 85°. Il reste une fente très fine à 80°. Le contrôle de base trouve 0 rayon vide sur 225 à 90°. Aucun nouveau masque sur les iris aux trois angles testés. À −38°, A3 cache 132 points jaunes comme en D.

Les 23 pièces nouvelles sont fermées et sans auto-intersection détectée au repos. Aucune ne rencontre le maillage Tete sur les neuf poses. La queue touche le carré, l’anneau et ses deux filets aux cinq valeurs de Brise testées. La boucle C et le pan D restent séparés sur leurs cinq poses. Les raccords entre pièces utilisent des **interpénétrations**, dont A2 avec Couche et les nouvelles mèches avec le carré. La barrette ne suit pas le soulèvement manuel du pan D. Le test visuel de Sommet 3 soulevé et celui des couches masquées sont dans le lot. Freestyle signale des triangles dégénérés pendant le tracé. Le résultat convient à la revue visuelle. Une déformation libre de chaque mèche demanderait de revoir les contacts.

## Reproduire avec Blender 4.3.2

Le lot remis à Louis réunit les scènes D et E, la rotation muette, les rendus et les contrôles. Les binaires ne sont pas publiés sur LFS par ce commit. Les vues de la scène E sont numérotées de 1 à 9, dans l’ordre face, trois-quarts, profil gauche, opposé, dessus, dos, profil droit, arrière et plongée. Le film suit un tour continu, la ligne du temps de la scène sert à choisir une vue fixe.

À la racine du lot, ou depuis le dépôt avec le chemin de la scène D adapté, lancer les commandes ci-dessous. Le dernier relevé nécessite le GLB Tripo du dépôt avec LFS.

```sh
f=modele/scripts/frange
d=Mira-Frange-D.blend
r=$(mktemp -d)
e="$r/Mira-Coiffure-E.blend"
blender -b -Y "$d" --python-exit-code 1 -P "$f/coiffure_e.py" -- "$r"
blender -b -Y "$e" --python-exit-code 1 -P "$f/tour_e.py" -- "$r/final"
blender -b -Y "$e" --python-exit-code 1 -P "$f/tour_e.py" -- "$r/film" --tour
ffmpeg -framerate 24 -i "$r/film/%03d.png" -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -movflags +faststart -an "$r/Mira-Coiffure-E.mp4"
blender -b -Y "$e" --python-exit-code 1 -P "$f/controle.py"
blender -b -Y "$e" --python-exit-code 1 -P "$f/iris_e.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$f/bilan_e.py" -- "$d" "$e" "$r" --details
blender -b -Y "$e" --python-exit-code 1 -P "$f/profil_e.py" -- "$r/gabarit.blend"
blender -b -Y --factory-startup --python-exit-code 1 -P "$f/profil_d.py" -- "$d" "$r/gabarit.blend" "$r"
blender -b -Y --factory-startup --python-exit-code 1 -P "$f/relief_e.py" -- sources/tripo/mira-25000.glb "$d" "$e" "$r"
```

Le test historique profil_d.py nomme ses colonnes C et D. Elles représentent ici le premier et le second fichier, donc D et E. Le tableau livré reprend ces deux lettres à jour.

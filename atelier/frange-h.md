# Mira H · Du relief à la raie

27 décembre 2026 · Branche astra/frange-bezier · Étude à juger par Louis

Ouvrir en premier [le filaire et le profil droit](../planches/Mira-Raie-G-H.png), puis [les portraits](../planches/Mira-Coiffure-H.png) et [le tour](../sources/essais/frange/Mira-Coiffure-H.mp4). Le fichier Blender porte le même nom que le film. G reste disponible. La V21 est intacte.

## Pourquoi le dessus paraissait rapporté

Les dix guides au sommet de G faisaient chacun le dos rond. Leur épaisseur culminait entre 14,67 et 20 mm. En regardant le crâne de profil, chaque mèche dessinait sa propre bosse. On le voyait déjà sur les arêtes. Changer les ombres avait peu de chances de suffire.

Les bandes larges visibles dans la référence à huit vues et le filaire de flux-27 ont guidé le choix de sections. Le dessin de Mira garde la priorité pour l'asymétrie, la grande frange et la boucle sous le pan devant l'oreille. La vue générée du dessus reste indicative. Le volume de départ est celui de notre propre modèle G. Aucun appel à Tripo ni à un autre service pour cette reprise.

## Comment refaire le mouvement

Imaginer une feuille de papier posée sur une orange. La feuille suit le bombé du fruit, puis son bord passe sous la feuille suivante. La section peut rester très mince même quand la coiffure prend du volume. Pour Mira on mesure d'abord ce bombé sur G, sans la queue et la barrette.

1. Depuis un point intérieur, lancer des rayons vers la coiffure et mesurer la distance jusqu'au premier contact en revenant depuis l'extérieur. Une régression lisse les écarts à un ellipsoïde et conserve l'asymétrie. La surface de calcul ne devient jamais un objet de la scène.
2. Sur ce repère, dix courbes distinctes partent de la raie avec une largeur. Les quatre ordonnées d'une courbe de Bézier règlent le mouvement entre racine et pointe. Chaque section suit le bombé commun sur toute sa largeur. Seule l'extrémité libre finit en pointe.
3. Le bord d'un pan glisse sous son voisin. Chaque pan garde sa propre géométrie. Dans Blender, choisir Sommet 3 et faire varier la clé Soulever de zéro à un. Les deux positions du bas de six pans arrière ont aussi reçu une inflexion en bordure, pour adoucir les marches vues du dessus.
4. Les attributs de lumière des dix pans sont ajustés au repos. Le graphe du matériau G est conservé. Le filaire isole le changement géométrique. La ligne colorée montre le résultat combiné.

## Ce qui a été vérifié

Les trois coupes de [coupes.tsv](../sources/essais/frange/H/coupes.tsv) traversent les rangées du côté de la grande frange. Tous les millimètres, de Y = −80 à +30 mm, on lit la hauteur vue du dessus. Le creux local est la moyenne des hauteurs dix millimètres de chaque côté, moins la hauteur au point considéré. Voici son maximum sur chaque coupe.

| Abscisse X | G | H |
|---|---:|---:|
| −30 mm | 4,00 mm | 0,16 mm |
| −40 mm | 3,77 mm | 0,12 mm |
| −50 mm | 4,07 mm | 0,08 mm |

Ce relevé concerne trois lignes. Il ne juge ni le rythme du dessin ni la réussite de la nuque. L'épaisseur maximale au centre de chaque nouveau ruban est de 2,3 mm. Les cheveux passent de 85 594 à 66 650 triangles au repos selon fils_g.py. Les dix nouveaux pans sont fermés, avec des quadrilatères sur la longueur et des triangles aux extrémités. Les six pans du carré retouchés conservent leur ouverture d'origine à la racine.

- Aucune auto-intersection détectée dans les seize pièces retouchées au repos. Sommet 3 est aussi vérifié à quatre degrés de soulèvement. Pas de contact de ces pièces avec la tête sur les neuf poses. Les pans voisins se recouvrent volontairement.
- Les 39 autres objets maillés conservent leurs coordonnées, faces, transformations et clés à la vue 2. Le pan D et la boucle C restent séparés sur cinq positions. Le lien et ses mèches gardent contact avec la queue sur les cinq positions testées.
- La sous-couche apparaît sur 10 rayons sur 5 041 dans la fenêtre centrale de G et sur aucun dans H. Cela laisse les régions extérieures à contrôler visuellement. Les 116 paires de faces A2 et Couche déjà en intersection restent présentes. Le haut du carré côté frange montre encore quelques raccords courts et les pointes à la nuque restent assez régulières. Freestyle signale des triangles dégénérés pendant le tracé. Le contrôle de surface ci-dessus ne garantit pas une topologie prête pour le jeu.

## Reproduction dans Blender 4.3.2

À la racine, avec les fichiers LFS de G matérialisés. Les sorties vont dans un répertoire temporaire.

```sh
set -eu
p=modele/scripts/frange
g=sources/essais/frange/Mira-Coiffure-G.blend
d=$(mktemp -d)
h="$d/Mira-Coiffure-H.blend"
blender -b -Y "$g" --python-exit-code 1 -P "$p/raie_h.py" -- "$d"
blender -b -Y --factory-startup --python-exit-code 1 -P "$p/controle_h.py" -- "$g" "$h" "$d"
blender -b -Y "$h" --python-exit-code 1 -P "$p/controle.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$p/bilan_e.py" -- "$g" "$h" "$d/controle" --details
blender -b -Y "$h" --python-exit-code 1 -P "$p/fils_g.py" -- "$d"
blender -b -Y "$h" --python-exit-code 1 -P "$p/tour_e.py" -- "$d"
blender -b -Y "$h" --python-exit-code 1 -P "$p/tour_e.py" -- "$d/tour" --tour --g --plongee
ffmpeg -framerate 20 -i "$d/tour/%03d.png" -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart -an "$d/Mira-Coiffure-H.mp4"
```

Le bilan historique appelle ses deux entrées D et E. Ici elles désignent G et H dans cet ordre. Ignorer son SVG légendé pour D et E. Les planches H se refont dans Inkscape avec raie-h.svg et portraits-h.svg, à côté des dossiers G et H.

Le dossier H/variantes conserve les comparaisons. V1 donnait une seconde frange courte côté droit. V2 a été écartée pour une auto-intersection de Sommet 2 en pointe. V3 montre la géométrie retenue avant les retouches de lumière. Utiliser uniquement le script dans modele/scripts/frange pour la scène H.

# Mira I · De la raie à la pointe

27 décembre 2026 · astra/frange-bezier · proposition à juger par Louis

Ouvrir [la comparaison H et I](../planches/Mira-Raie-H-I.png), puis [les portraits](../planches/Mira-Coiffure-I.png). La couleur orange suit une seule mèche au repos et soulevée. Les autres couleurs se répètent.

## Ce que j’avais mal interprété

Dans H, j’ai aplati les bourrelets en conservant une rangée de dix pièces courtes. La mesure des creux prouvait que le dessus était lisse. Elle ne disait rien sur le trajet des mèches. Louis a repéré le second étage au filaire. Son [retour](../sources/louis/48-retour-raie-h.webp) et [son repère vertical](../sources/louis/47-profil-aplomb.webp) sont archivés.

Dans le [dessin 42](../sources/louis/42-profil-la-raie.png), la séparation est courte, vers l'avant du sommet, avant l'attache. Le [dessin 17](../sources/louis/17-raie-et-queue.webp) précise le décalage côté barrette. J'ai interprété la flèche jaune du 47 comme un repère d’aplomb au bord avant de l’oreille. Un profil seul ne détermine ni la position latérale ni la profondeur. La vue de dessus générée reste une hypothèse. Sur le [profil Tripo](../sources/essais/frange/Tripo/tripo-90.png), l'œil peut suivre de larges mouvements sans rangée comparable de pointes au milieu du crâne. Cette observation ne permet pas de déduire la topologie interne de Tripo.

## Reprise

J’ai supprimé Sommet 1 à 10. Les seize mèches du carré, le long pan historiquement nommé Raie et les trois mèches de liaison Sommet 11 à 13 repartent de racines redessinées. Les arêtes existantes vont des racines aux pointes. Les trois derniers numéros sont conservés pour retrouver les pièces de H. La séparation visible s'atténue avant l'aplomb de l'oreille. La profondeur et la longueur exactes restent un choix de sculpture. La courbure mesurée de H sert de guide de calcul. Aucune coque supplémentaire dans la scène.

La pointe intérieure de Carre_01 rencontrait déjà le crâne dans H. Elle est décalée de 3,8 mm vers l'extérieur avec une transition progressive. Les dix-neuf autres extrémités ont gardé leurs coordonnées. Les valeurs d'éclairage et les reflets ont été repris à la racine. Le shader conserve son graphe.

## Vérification

À la vue 2, mesures verticales tous les millimètres dans la fenêtre X de −35 à +35 et Y de −50 à +20, queue et barrette exclues. H montre la sous-couche sur 0 point, H privé des dix pans sur 1 560 et I sur 0, sur un total de 5 041. Dans les trois cas, aucun rayon ne rencontre le crâne en premier et aucun ne passe dans le vide. Le sombre visible dans l'essai de retrait est la sous-couche.

- Les vingt mèches sont chacune connexes et gardent les faces de H. Les racines historiquement ouvertes gardent leur boucle initiale. Aucune auto-intersection détectée au repos dans ces vingt pièces, ni de rencontre avec le crâne sur les neuf poses. Les vingt-cinq autres maillages conservent leurs sommets, faces et clés à la vue 2.
- La clé Soulever de Raie se contrôle sur cinq positions. Le contrôle historique vérifie aussi la séparation du pan D et de la boucle C. L'attache et les mèches satellites restent en contact avec la queue aux cinq positions de Brise.
- Les cheveux passent de 66 650 à 60 270 triangles au repos. Les mèches se recouvrent encore. Les masques de couleur révèlent quelques frontières en dents de scie entre pans très proches au sommet. La nuque reste régulière. Le contrôle de frange signale toujours 116 paires de faces communes à A2 et Couche en intersection. Freestyle signale des triangles dégénérés pendant le tracé. La tête V21 est conservée.
- Les vues de retrait, la première variante et les contrôles sont dans sources/essais/frange/I. La première variante conservait le contact de Carre_01 avec le crâne. La seconde a servi au rendu retenu.

## Refaire les contrôles

Depuis la racine du dépôt, médias matérialisés et Blender 4.3.2 disponible. Aucune génération externe. Les sorties restent dans un dossier temporaire.

```sh
set -eu
p=modele/scripts/frange
h=sources/essais/frange/Mira-Coiffure-H.blend
d=$(mktemp -d)
i="$d/Mira-Coiffure-I.blend"
blender -b -Y "$h" --python-exit-code 1 -P "$p/racines_i.py" -- "$d"
blender -b -Y --factory-startup --python-exit-code 1 -P "$p/controle_i.py" -- "$h" "$i" "$d/controle" --details
blender -b -Y "$i" --python-exit-code 1 -P "$p/controle.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$p/bilan_e.py" -- "$h" "$i" "$d/ancien"
blender -b -Y "$i" --python-exit-code 1 -P "$p/fils_g.py" -- "$d"
blender -b -Y "$i" --python-exit-code 1 -P "$p/tour_e.py" -- "$d"
blender -b -Y "$i" --python-exit-code 1 -P "$p/tour_e.py" -- "$d/tour" --tour --g --plongee
ffmpeg -framerate 20 -i "$d/tour/%03d.png" -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart -an "$d/Mira-Coiffure-I.mp4"
```

Le bilan historique étiquette ses entrées D et E. Ici elles correspondent à H et I. Écarter son SVG historique. Les deux planches sont exportées avec Inkscape depuis raie-i.svg et portraits-i.svg dans sources/essais/frange.

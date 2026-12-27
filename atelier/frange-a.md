# Frange A · Trois mèches sur la V21

27 décembre 2026. Étude de travail. La V21 est conservée. Le point de départ est la scène de l’essai 12 de l’archive Astra, révision e9cbdc8. L’essai 13 étudiait les matériaux sur ces mêmes volumes.

## Référence avant correction des racines


La mèche extérieure A2, la longue mèche A3 et la pointe centrale A4 ont chacune une courbe de Bézier indépendante. La section en croissant est échantillonnée en 16 points. La dernière station se réduit à un sommet. La première mesure 0,78 mm de large, ce qui pince la naissance des trois mèches. Louis trouve cette frange plus propre mais relève les trois départs en pointe et le vide devant le front. Les nouvelles études doivent conserver le front de la V21.

Deux images de Louis accompagnent cette observation. Le jaune indique les racines en profil et le rouge situe le vide entre la frange et le front. La [vue du dessus du maillage](../sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg) montre la continuité souhaitée. La coupe de ce personnage est différente. La raie courte de Mira est indiquée dans [le profil annoté](../sources/louis/42-profil-la-raie.png).

## Refaire l’exercice isolé

Blender 4.3.2, depuis la racine du dépôt, après récupération du vrai fichier LFS modele/mira.glb.

```sh
d=$(mktemp -d)
blender -b --factory-startup --python-exit-code 1 -P modele/scripts/frange/etude_a.py -- "$d"
```

Le script fabrique Isolee-A.blend et cinq rendus de volume. Pour réintégrer les mèches dans la coiffure, remplacer --factory-startup par le chemin de Mira-dessous-essai12.blend. Cette scène est fournie séparément dans le lot LFS. Le script en retire A, B, Lame, Diagonale, Eclat, Carre_16 à Carre_19, Eventail, Retour et Fil. À l’ouverture du résultat, le texte Rubans.py permet de reconstruire les trois pièces après une modification de leurs guides. L’option --scene après le dossier évite de calculer les rendus.

À −38°, 211 des 343 rayons visant le jaune de l’iris droit restent visibles dans A contre zéro dans l’essai 12. C’est une mesure de visibilité au cadrage de cette expérience. La tempe, la nuque et le sommet demandent encore du travail. La queue de cheval et la barrette sont hors étude.

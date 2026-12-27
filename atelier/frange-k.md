# Mira K · De la raie à l’attache

28 décembre 2026 · astra/frange-bezier · étude ouverte

[Planche de comparaison](../planches/Mira-Soie-J-K.png) · [Rotation](../sources/essais/frange/Mira-Coiffure-K.mp4) · [Retour de Louis](../sources/louis/50-retour-casque-j.webp)

J a été reconstitué depuis I (4fd154c) avec les réglages de volume de la séance précédente. L’ancien commit local de J n’était plus disponible. La planche I/J est celle de cette séance. Toutes les colonnes 3D de la nouvelle planche sont recalculées. La première colonne reprend le dessin sans déformer ses proportions. Son cadrage diffère des caméras 3D.

## Ce qui change

- La planche de tête donne le rythme des pointes, les vues 41 et 42 de Louis le sens du mouvement. La vue de dessus générée aide à lire la raie. Sa jonction avec la queue est une hypothèse. La superposition en larges rubans s’inspire des vues maillées et des couches de la vidéo de coiffure. Je retiens de la démonstration VHBM la possibilité d’isoler des mèches pour les diriger vers un point de rassemblement.
- Les deuxième et troisième colonnes utilisent les mêmes positions de sommets. Le matériau Cycles adoucit l’ombre de contact et remplace les aplats brillants par des reflets orientés selon les courbes. Les racines partagent une partie de leur éclairage. Les pointes restent turquoise. Le visage garde son dessin et le doré des iris, avec une ombre moins dure et un trait plus fin. Il s’agit d’un éclairage artistique calculé dans le matériau, à adapter pour un moteur temps réel.
- La dernière colonne garde ce matériau. La tête et la queue conservent leur géométrie. Onze mèches du carré changent de direction et de longueur. Huit pointes indépendantes croisent le bord derrière les oreilles et à la nuque. Cinq rubans partent de zones différentes et se resserrent au contact de la queue. Les deux vues colorées gardent la même caméra. Les cinq bandes se chevauchent sous le lien, sans soudure. Leur départ reste distinct de la raie. Dans la scène K, laisser Volume J à 1. Le réglage historique ne pilote pas les ajouts de la collection 08.
- Sur la coupe K, les cinq rubans rencontrent la queue aux cinq positions de Brise sans traverser l’anneau au repos. Aucune collision avec la tête trouvée sur les neuf vues pour les pièces testées hors sous-couche. Le pan D et la boucle C restent séparés sur cinq poses. Le contrôle historique retrouve les mêmes 114 paires de faces A2 et Couche en intersection dans J et K. Des avertissements Freestyle sur des triangles dégénérés et un ensemble de traits vide persistent. Ce contrôle ne valide ni la totalité des contacts entre pièces ni une déformation libre.
- La masse arrière reste plus large et plus continue que dans le dessin. Les nouveaux retours atténuent la découpe en V. Le centre du dos manque encore de deux grands arcs lisibles et les départs près du lien se devinent en plongée. Les corriger sur les longueurs existantes avant d’ajouter des détails. La queue a perdu une partie de son éclat liquide en gagnant en douceur.

## Reproduire avec Blender 4.3.2

Depuis la racine avec les médias LFS présents, sur des copies dans un dossier de travail. Le test et les rendus ne réenregistrent pas les poses sur la scène. Les SVG utilisent les chemins relatifs des images de ce dépôt.

```sh
set -eu
p=modele/scripts/frange
f=sources/essais/frange
d=$(mktemp -d)
j="$d/Mira-Coiffure-J.blend"
k="$d/Mira-Coiffure-K.blend"
blender -b -Y "$f/Mira-Coiffure-I.blend" --python-exit-code 1 -P "$p/volume_j.py" -- "$d"
blender -b -Y "$j" --python-exit-code 1 -P "$p/soie_k.py" -- "$d/soie.blend"
blender -b -Y "$j" --python-exit-code 1 -P "$p/coupe_k.py" -- "$d/coupe.blend"
blender -b -Y "$d/coupe.blend" --python-exit-code 1 -P "$p/soie_k.py" -- "$k"
blender -b -Y "$k" --python-exit-code 1 -P "$p/test_k.py" -P "$p/controle.py"
mkdir -p "$d/J" "$d/K"
for pair in 'Mira-Coiffure-J.blend J/vue' 'soie.blend J/soie' 'Mira-Coiffure-K.blend K/vue'
do
    set -- $pair
    blender -b -Y "$d/$1" --python-exit-code 1 -P "$p/vues_k.py" -- "$d/$2" 1000 2 3 6 1 5 9 4 7 8
done
blender -b -Y "$k" --python-exit-code 1 -P "$p/attache_k.py" -- "$d/K"
blender -b -Y "$k" --python-exit-code 1 -P "$p/tour_k.py" -- "$d/tour" --tour --g --plongee
ffmpeg -framerate 20 -i "$d/tour/%03d.png" -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart -an "$d/Mira-Coiffure-K.mp4"
inkscape "$f/soie-k.svg" -o "$d/Mira-Soie-J-K.png"
```

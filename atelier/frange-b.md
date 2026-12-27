# Mira · Comment la frange rejoint le front

Astra, 27 décembre 2026. **Étude B, avis de Louis en attente.** Le témoin [A](frange-a.md) et cette variante reprennent la tête V21 et le carré de l’essai 12. La queue de cheval et la barrette restent hors champ.

![Les trois grandes mèches A et B projetées du dessus](../planches/frange-racines.svg)

## Ce que Louis a vu

Sur le profil isolé A, le jaune entoure trois racines pincées et le rouge longe un vide qui donne une impression de grand front. La [référence en huit vues](../sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg) montre des bandes continues au sommet puis des pointes au bord libre. Cette vue seule ne dit pas où les pièces cachées se terminent. La [raie dessinée par Louis](../sources/louis/42-profil-la-raie.png) reste la référence pour Mira.

Dans A, les trois grandes mèches s’amincissent aux deux extrémités. Dans B, leur première section s’appuie sur le crâne sur toute sa largeur. Chaque bord suit la peau avant de rejoindre la trajectoire du guide. La pointe libre reste un sommet unique. Deux mèches de tailles différentes, Voile et Rappel, passent sous les grandes et se rapprochent du front. Le bord de la sous-couche au-dessus du sourcil est adouci. La tête et la boucle C sous le pan D restent en place.

## Lectures appliquées

- [六色, construction d’une frange dans Blender, 2025](https://note.com/rikuhayasaka/n/n0ca6ed441394). Construire les grandes formes de face, régler la courbure sur le profil et vérifier du dessus que les mèches secondaires suivent les principales. Ici le profil est décisif alors que la vue de face varie très peu.
- [しぐにゃも, comparaison de franges et construction par courbes, 2022](https://signyamo.blog/3d_front_hair/). L’auteur montre plusieurs raccords possibles à la tête et utilise le recouvrement pour masquer la peau. Une racine large peut être coupée si la coupe est cachée. Imposer une boucle de bord ouverte à toutes les mèches rejetterait les rubans fermés de cette étude.

## Ce que le test établit

| Mesure dans la scène complète | A | B |
|---|---|---|
| Largeurs initiales A2, A3, A4 en mm | 0,78 chacune | 20,68 / 20,62 / 16,06 |
| Largeurs initiales Voile et Rappel en mm | absentes | 16,87 / 8,30 |
| Rayons sans surface dans la fenêtre du profil | 52 sur 225 | 15 sur 225 |
| Jaune visible de l’iris droit à −38° | 211 sur 343 | 211 sur 343 |

Les largeurs sont des distances 3D entre deux sommets opposés. Les rayons traversent la scène de +X vers −X, de Y −113 à −89 mm au pas de 1 mm et de Z 1665 à 1705 mm au pas de 5 mm. Le test compte les jours sur cette fenêtre locale, toutes surfaces confondues. Il ne mesure ni la hauteur du front ni la qualité artistique. Comme plusieurs changements sont simultanés, le gain ne peut être attribué à la largeur seule. Le contrôle complémentaire de l’iris utilise la couleur de la tête nue comme masque sur une grille de 600 × 600. A3 couvre les 132 autres points dans les deux cas.

Les cinq volumes B sont fermés, sans auto-intersection détectée, sans croisement mutuel ni avec la tête. A2 pénètre la sous-couche. Le pan D se soulève au-dessus de C sans contact sur les cinq positions vérifiées. La reconstruction depuis les guides reproduit les positions à moins de 0,00001 mm. Modifier le rayon d’A3 laisse les quatre autres mèches à cette même tolérance.

**Limites visibles.** Dans le profil isolé, des fentes subsistent entre les étages. Du dessus, les racines coupées droit restent étagées et le centre du carré dessine encore un disque sombre. La frange habillée change peu de face. Le prochain essai devrait courber et décaler les bords de départ le long de la raie courte, puis contrôler le raccord du dessus et le jour de profil en gardant les mêmes pointes et le même regard. Le sommet et la nuque restent à étudier. Aucune validation de coiffure complète.

## Reproduire

Dans le lot séparé Mira-Franges-A-B.zip, les deux images de Louis sont sous sources/louis/45 et 46 (préfixes). Les scènes et les rendus sont sous sources/essais/frange, avec les deux planches sous planches. La scène de départ est sous sources/essais/dessous. Ces fichiers binaires restent hors de ce commit. Les vues 1 à 5 correspondent à face, trois quarts, profil, trois quarts opposé et dessus. Les fichiers test montrent les pièces isolées, vue la coiffure et old le témoin de l’essai 12.

Depuis la racine du dépôt avec Blender 4.3.2, définir LOT sur le chemin absolu du dossier décompressé. Les sorties vont dans un répertoire temporaire.

```sh
d=$(mktemp -d)
f=modele/scripts/frange
base="$LOT/sources/essais/dessous/Mira-dessous-essai12.blend"
SIZE=900 blender -b -Y "$base" --python-exit-code 1 -P "$f/etude_a.py" -- "$d/A"
SIZE=900 blender -b -Y "$base" --python-exit-code 1 -P "$f/etude_a.py" -- "$d/B" --racines
for v in A B
do
    blender -b -Y "$d/$v/Mira-Frange-$v.blend" --python-exit-code 1 -P "$f/controle.py"
done
python3 "$f/planche.py" "$d/A" "$d/B" "$d/Mira-Frange-B.png"
```

La dernière commande requiert Inkscape. Sans le lot, la tête seule suffit pour étudier les mèches isolées avec le vrai fichier LFS modele/mira.glb.

```sh
blender -b --factory-startup --python-exit-code 1 -P modele/scripts/frange/etude_a.py -- "$(mktemp -d)" --racines
```

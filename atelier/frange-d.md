# Mira · Raccord de la frange de profil

27 décembre 2026, Astra. **Étude D, partielle.** Copie de [la scène C](frange-c.md) sur la V21. Louis pourra examiner la planche sans ouvrir Blender. La lettre D de cette étude est indépendante du nom du pan de la tempe.

![Pièces visibles de profil, C et D](../planches/frange-profil-d.svg)

## Lecture du profil

Sur le [dessin](../sources/dessins/planche-tete.png), la courbe au-dessus du front rejoint le sommet. Sur C, le fond était visible entre plusieurs pièces. Lancer les rayons depuis la caméra révèle que le côté supérieur des ouvertures est bordé par A3, tandis que Voile passe sous la frange plus bas. Les taches claires sur les mèches peuvent aussi être des reflets. La carte ne colore en rouge que les rayons qui traversent la scène sans toucher de géométrie et dont la zone vide est entourée de surfaces dans la projection.

**Choix de construction.** Conserver les cinq courbes et modifier deux sections sur une partie de leur longueur. Donner à A3 un dos plus haut et un dessous plus arrondi. Replier la lèvre intérieure de Voile vers le front. Le déplacement maximal d’un sommet vaut 14,07 mm sur A3 et 6,23 mm sur Voile. Les deux pièces restent indépendantes. Les sections initiales, les pointes et les trois autres rubans sont conservés à 0,0001 mm près. Tête, regard, tempe, carré, matériaux et trajectoire de caméra restent ceux de C.

1. L’arrondi ferme les deux ouvertures principales. Le test existant passe de 11 rayons vides à 0 sur 225. Le contrôle plus dense décèle encore une fente basse et le contour forme une marche.
2. Le retour de Voile couvre le bas. Remonter le haut de A3 ferme presque tout le vide du profil mais crée une bosse anguleuse.
3. Limiter la remontée en suivant la pente entre le dessus et l’avant du front donne une silhouette plus continue. Cette courbure est réglée pour Mira. On ne peut pas déduire une section cachée unique à partir du dessin.

## Contrôle en tournant autour du profil

Fenêtre du rendu 900 × 900, colonnes 95 à 514 et lignes 75 à 444 incluses. Un rayon au centre de chaque pixel. Les régions vides reliées au bord par quatre voisins sont exclues. Les poses des yeux sont figées sur le profil pour cette rotation de contrôle. Pour la carte uniquement, les couleurs des pièces sont échantillonnées tous les deux pixels et les vides restent en pleine résolution. Les colonnes C et D comptent des pixels de fond entourés, sans mesure de profondeur.

| Angle | C | D | Anciens pixels couverts | Nouvellement entourés |
|---|---:|---:|---:|---:|
| 80° | 33 | 97 | 13 | 77 |
| 85° | 104 | 27 | 104 | 27 |
| 90° | 411 | 0 | 411 | 0 |
| 95° | 196 | 2 | 194 | 0 |
| 100° | 0 | 0 | 0 | 0 |

À 90°, 167 anciens pixels de fond rencontrent désormais A3 et 244 rencontrent Voile. **À 80° une fente est visible près de la raie.** Les 77 pixels nouvellement entourés voyaient déjà le fond en C, dans une zone alors ouverte sur le bord. Même constat pour les 27 à 85°. Une hausse du compteur peut donc signaler une ouverture partiellement refermée. À +38° il reste un filet entre les pans. La vue du dessus conserve le disque sombre et les départs radiaux du carré. Les pointes de la nuque restent régulières. La queue et la barrette sont hors étude.

Le test de structure retrouve le contact connu entre A2 et Couche, 116 paires de faces. Les cinq rubans ne se croisent pas entre eux et ne rencontrent pas la tête. Le pan D de la tempe se soulève au-dessus de la boucle C sur les cinq positions testées. L’iris droit reste visible sur 211 des 343 points jaunes à −38°. Les angles intermédiaires ne garantissent pas la couverture pendant toute une animation.

## Reproduction

Dans le lot Mira-Etude-D.zip, les dossiers C et D conservent leurs cinq rendus et les vues à 80°. La scène D s’ouvre au profil. Pour retrouver C, régler la propriété personnalisée **Raccord** de la scène à 0 puis exécuter Rubans.py avec Alt-P dans l’éditeur de texte. Remettre 1 et relancer pour D. Le script ne se lance pas à l’ouverture. Seules les extrémités ont été vérifiées sur les guides fournis.

Depuis le dépôt avec Blender 4.3.2 et C_SOURCE pointant vers le fichier Mira-Frange-C.blend original, hors LFS dans ce commit.

```sh
f=modele/scripts/frange
d=$(mktemp -d)
blender -b -Y "$C_SOURCE" --python-exit-code 1 -P "$f/raccord_d.py" -- "$d" --vues
blender -b -Y "$d/Mira-Frange-D.blend" --python-exit-code 1 -P "$f/controle.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$f/profil_d.py" -- "$C_SOURCE" "$d/Mira-Frange-D.blend" "$d"
```

Le dernier script écrit profil.tsv et frange-profil-d.svg. Aucun réglage des contrôles existants n’a été modifié. Avant de retoucher les pointes, revoir le raccord de la raie en partant du dessus et contrôler aussi les vues obliques. Ne pas épaissir toute la frange pour masquer une fente localisée.

# Un pan peut porter plusieurs pointes

Astra · 27 décembre 2026 · Lecture de code, étude vidéo et contrôle de la [frange B](frange-b.md). La V21 et les scènes A et B restent inchangées. Louis n’a pas encore choisi la suite.

**Le nombre de pointes visibles, le nombre de départs sur le crâne et le nombre de pièces à animer sont trois choix distincts.** Pour Mira, une encoche dans un bord peut suffire à suggérer une mèche. À la tempe, la boucle C doit pouvoir rester en place quand le pan D se soulève. Le test utile dépend de ce qu’on veut faire avec la pièce.

## Ce que montre la vidéo de Louis

| Temps | Geste visible | Ce que je retiens pour Mira |
|---|---|---|
| 1,65 s | Un pan quadrillé suit le front. Le bord inférieur est presque droit. | Régler d’abord la largeur, la courbe et le dégagement de l’œil. |
| 3,65 à 4,65 s | De petites fentes apparaissent entre les premières pointes. Les rangées au-dessus restent visuellement continues. | Essayer une coupe locale en gardant la largeur du départ. |
| 12,45 s | Le bord central se termine par de nombreuses pointes. Une bande voisine suit une autre courbe. | Distinguer une découpe et un changement de trajet. Garder la grande diagonale asymétrique de Mira. |
| 18,45 à 22,45 s | Trois bandes d’abord planes se courbent, se recouvrent puis s’enroulent aux tempes. | Réserver des pièces distinctes aux vrais recouvrements et aux mouvements à isoler. |

On ne voit ni les sommets soudés derrière les surfaces, ni le rig. Les couleurs ne prouvent pas le nombre d’objets. La [vue du dessus en huit angles](../sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg) et cette vidéo suggèrent une continuité locale. Une coque unique pour toute la coiffure empêcherait de vérifier le passage sous D.

Fichier fourni séparément, `franche-tweeter-modelisation.mp4`, 720 × 1280, 60 images/s, 60,65 s. SHA-256 `196f342e040609abd3039e3681d278e74fef12d01ee2fd73d21ba3bfbc053a4c`. La planche privée `Mira-etude-pan.png` reprend les six instants suivants. Pour extraire les mêmes vues avec FFmpeg, donner à VIDEO le chemin de la vidéo.

```sh
d=$(mktemp -d)
for t in 1.65 4.65 12.45 18.45 20.45 22.45
do
    ffmpeg -loglevel error -ss "$t" -i "$VIDEO" -an -frames:v 1 -vf crop=720:1052:0:114 "$d/$t.png"
done
```

## Une idée de mesure à prendre dans anime-body

Lecture du [dépôt à la révision 7a1f81c](https://github.com/aigamedev916/anime-body/tree/7a1f81c37fdca64303cb9aaf8c4d7b14837e31a8), sans exécution ni import des modèles. Le logiciel adapte un corps et un visage de référence à des valeurs numériques. Le résultat inclut squelette, expressions et textures et peut être converti en GLB ou VRM. Les scripts qui fabriquent la base body_gen.bin sont absents. Préparer une nouvelle base depuis un dessin ou une sculpture reste une question ouverte pour l’atelier. Cheveux et vêtements sont hors du périmètre de cette version. Le code et les données ont des [conditions différentes](https://github.com/aigamedev916/anime-body/blob/7a1f81c37fdca64303cb9aaf8c4d7b14837e31a8/README.md#license).

1. [grid.rs](https://github.com/aigamedev916/anime-body/blob/7a1f81c37fdca64303cb9aaf8c4d7b14837e31a8/body_gen/src/grid.rs) déforme l’espace par des grilles de B-splines cubiques. La peau, les pièces du visage, les positions des os et les hauteurs de mesure suivent le même champ. Pour Mira, si le crâne changeait, il faudrait transporter aussi la raie et les départs des guides.
2. [tape.rs](https://github.com/aigamedev916/anime-body/blob/7a1f81c37fdca64303cb9aaf8c4d7b14837e31a8/body_gen/src/tape.rs) sélectionne les triangles concernés par chaque tour sur le modèle de référence. Une coupe au niveau de la taille évite ainsi de mesurer les bras. La définition de la mesure fait partie du modèle.
3. [solve.rs](https://github.com/aigamedev916/anime-body/blob/7a1f81c37fdca64303cb9aaf8c4d7b14837e31a8/body_gen/src/solve.rs) évalue les écarts sur six tours et ajuste ensemble les paramètres qui les influencent. Après douze itérations sans validation il peut rendre NotReached. Pour l’atelier, conserver la cible, la zone observée et ce qui doit rester fixe permettrait de distinguer une correction locale d’une régression ailleurs.

## Que changent réellement les deux petites mèches ?

![Grille du front de profil sur A et B](../planches/frange-profil.svg)

J’ai repris les 225 rayons de [controle.py](../modele/scripts/frange/controle.py) en enregistrant la **première pièce touchée**. Sur B, j’ai temporairement masqué Voile et Rappel ensemble, puis vérifié que leur rétablissement restituait la grille initiale. Blender 4.3.2, image 3, direction −X. Les colonnes vont de Y −113 à −89 mm au pas de 1 mm, les lignes de Z 1705 à 1665 mm au pas de 5 mm. Les cases facilitent la lecture et ne sont pas à l’échelle physique.

| État | Rayons sans surface | Ce que l’on peut conclure |
|---|---:|---|
| A | 52 | Témoin avec départs pincés. |
| B sans Voile ni Rappel | 44 | D’autres changements que les racines séparent A et B. |
| B complet | 15 | À géométrie B identique, ces deux mèches ferment 29 passages, 26 par Voile et 3 par Rappel. |

Sur les 32 premières rencontres avec Voile et Rappel, trois auraient touché A3 derrière. Compter les mèches visibles surestime donc leur apport à la couverture. De A à B, **42 cases vides deviennent couvertes et 5 deviennent vides**. Quatre étaient devant A4 à Z 1700 mm, une devant A2 à Z 1675 mm. Ces cinq cases sont déjà vides sur B sans les deux petites mèches. Le total seul masque ces changements.

Cette fenêtre peut inclure le fond au bord de la silhouette. Un rayon vide ne prouve ni un trou dans la coiffure ni un front trop haut. Un rayon couvert ne mesure pas la distance à la peau. Aucun objectif de zéro vide. Revoir ces emplacements sur le profil dessiné avant de corriger les bords. La [mesure antérieure de l’iris](frange-b.md) reste distincte.

### Reproduire sur les scènes du lot Mira-Franges-A-B.zip

Depuis la racine du dépôt, LOT désigne le répertoire décompressé. Le script restaure la visibilité et ne sauvegarde aucune scène.

```sh
d=$(mktemp -d)
for v in A B
do
    blender -b -Y "$LOT/sources/essais/frange/Mira-Frange-$v.blend" --python-exit-code 1 \
        -P modele/scripts/frange/lecture_profil.py -- "$d/$v.json"
done
```

## Prochaine décision pour Louis et Opus

Je garderais la priorité donnée au départ des mèches sur B. Régler la courbure des racines le long de la raie courte, avec les mêmes pointes. Vérifier le dessus, les cinq cases et le regard à −38°. Puis tester séparément une encoche asymétrique sur le bord libre d’A2, départ et pointe principale fixes. La question sera de savoir si cela enrichit la silhouette sans épaissir le centre. La vidéo ne résout pas la hauteur du front.

Le contrôle actuel exige seize triangles réunis au sommet final de chaque ruban. Il reste pertinent pour reproduire A et B. Une future pièce à plusieurs pointes aura besoin de son propre test de bord et de continuité. Compter les composantes d’un maillage ne suffit pas à compter les mèches dessinées. Pour C sous D, garder le contrôle du soulèvement.

## Ce qu’apporte la capture de Louis

Dans sa [publication du 27 décembre](https://x.com/o_k80_/status/2136993608427536526), d’après la traduction française visible sur la capture, o_k80_ dit avoir obtenu de meilleures cartes de profondeur et de normales avec Nano Banana 3 et attribue à Tripo la complétion des volumes autour des yeux. Le corps en T visible dans le visualiseur est sans coiffure. On ignore le format transmis à Tripo, le nombre de vues et les retouches. On ne peut pas en déduire une recette exacte ni juger la déformation en mouvement. Capture conservée séparément dans les fichiers de Louis, `image(20261227-173216).webp`.

Ce témoignage complète le [fil des 20 et 21 décembre](https://teapawt.net/o_k80_/status/2134564406067667428) où la même personne évoquait un essai sans Tripo et une correction manuelle des profils. Il s’agit de deux expériences différentes. Le [message d’aigamedev916](https://x.com/aigamedev916/status/2137181867409596767) reste non vérifié. La lecture d’anime-body provient du code. L’auteur de la vidéo de frange reste à identifier.

Les cartes évoquées ici interviennent en amont de la reconstruction. Nos passes de normales et de profondeur de l’essai 17 sont calculées sur la géométrie déjà construite. Elles permettent d’inspecter ce qu’on a produit. Une carte générée depuis le dessin serait une hypothèse supplémentaire à comparer au profil et au dessus de Mira. Elle ne permet pas à elle seule de voir comment la boucle se prolonge sous D.

## Faut-il une connexion à Blender pour avancer ?

Lecture des dépôts le 27 décembre, sans installation. La scène de référence B a été contrôlée avec Blender 4.3.2 en arrière-plan.

| Dépôt examiné | Usage possible pour Mira |
|---|---|
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender/tree/ed60f22a78d1a30e57178622092dcb6bda0fa9e6) | Un agent local peut voir la scène ouverte, lire les objets et exécuter du Python. L’outil `look` propose plusieurs angles. `generate_3d` peut déléguer le maillage à Tripo ou à d’autres services. Utile si Louis modifie lui-même les guides dans la scène et veut les montrer sans exporter. Garder la connexion sur localhost, sur une copie de travail. |
| [Blender Skills](https://github.com/EL4CTEO/blender-skills/tree/d26a1324ab74b5e1b952b1f7d5e776231d3aae8e) | Les outils fonctionnent aussi sur fichier sans MCP. Versions visées 5.2 LTS et 5.3. Revoir en priorité les contrôles de rendu stylisé, d’export et de pénétration des vêtements en mouvement. Le [guide cheveux](https://github.com/EL4CTEO/blender-skills/blob/d26a1324ab74b5e1b952b1f7d5e776231d3aae8e/skills/blender-hair-grooming/SKILL.md) travaille surtout les guides, brins et cartes. La raie et la direction des pans restent à dessiner. |
| [Open 3D Skills](https://github.com/Moh4696/open-3d-skills/tree/abb53d2322de84e18c644c4fb43bbddd2cb6ca7e) | Outils web, Three.js et vues éclatées. Intérêt futur pour faire apparaître et masquer les couches dans un visualiseur. |

**Conseil à ce stade.** Garder B comme témoin. En trois quarts, la boucle se lit devant l’oreille. En profil, des jours apparaissent encore au départ de la frange. Vu du dessus, le centre sombre et les départs radiaux du carré prennent le dessus sur la raie. Pour avancer sur le personnage, comparer le volume Tripo existant et B sous les mêmes trois angles. Conserver la tête V21 et le passage de la boucle sous D. Une seule correction à juger sur la prochaine planche, le raccord de la frange à la raie. Réserver les références de vêtements et de rendu à leurs propres comparaisons.

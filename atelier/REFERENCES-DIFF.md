# Chaque référence comparée à notre méthode

25 décembre 2026. La « méthode actuelle » est celle du guide (`.claude/skills/modelisation-personnage-3d/references/guide.md`) et d'`AGENTS.md` : mesurer les dessins, construire en anneaux, le dessin passe avant tout, juger au trois quarts, contrôler ce qui se voit, se corriger seul.

Lecture comme un diff Git :
- `=` la référence confirme ce qu'on fait ;
- `+` elle apporte quelque chose qu'on n'a pas ;
- `~` elle oblige à modifier une règle ;
- `−` elle contredit ce qu'on fait.

Chaque `+` ou `~` renvoie à une branche, un opérateur ou un contrôle de `arbre.json`.

## Synthèse : ce qui change dans la méthode

1. **La silhouette ne prouve pas la construction** (Conxel, character-3d, notre coque). Nouveau contrôle `decomposition` : cacher une couche, vérifier ce qui reste.
2. **Les cheveux se construisent mèche par mèche, sur des courbes guides** (Sorin, Manaimovie, character-3d, Astra). La coque passe en branche échouée.
3. **L'agent demande la vue qui lui manque**, une à la fois, au lieu de recevoir toutes les vues générées d'un coup (saruda_ken).
4. **Visibilité exacte pixel par pixel** (character-3d le fait déjà avec un rayon par pixel ; Astra l'a demandé).
5. **Les contrôles sont verrouillés**, les exceptions reviennent à Louis (Astra). Point de désaccord avec character-3d, voir plus bas.
6. **Étudier les références avant de choisir une méthode.** character-3d en fait sa première règle : chercher un tutoriel au premier problème, avant de toucher au modèle. saruda_ken aussi : « faites-lui d'abord rechercher la méthode ».

---

## saruda_ken : tête anime avec Claude Opus 5.6 et Nano Banana 3

`sources/references-externes/saruda-ken-visage/`. Fil du 24 décembre, 24 images, vidéo de 14,5 s.

```
= tête chauve d'abord, les cheveux viendront après            (DECISIONS : tête nue avant les cheveux)
= face d'abord, profil ensuite                                 (V15 : face juste, profil raté → même ordre)
= le profil généré seul était « franchement bizarre »          (nos vues générées aussi se contredisent)
+ carte de normales et carte de profondeur de la face          → branche vues/cartes_normales, opérateur integration_normales
+ l'agent demande lui-même les références qui lui manquent :   → branche vues/demander_vue
  30° vers le bas, bouche « a » de face, bouche « a » de profil
+ yeux fermés pour le profil : les yeux ouverts dessinés en 2D gênent la lecture du volume
+ vue de dessous (30°) : montre menton, mâchoire, narines
+ bouche ouverte : oblige une bouche avec un intérieur, utile pour les expressions
~ « ne fournissez pas d'un coup beaucoup d'images générées,   → règle references_generees
  surtout en perspective »
~ « réglez le raisonnement au maximum »                       → nos consignes disent high pour mesurer ; le garder, ne pas viser plus bas
= « faites-lui d'abord rechercher la méthode »                (notre leçon du 24 décembre)
```

Limite : les images sont générées par IA, et la carte de normales aussi. La religieuse (même méthode) perdait le nez, remarqué par Louis ; ici le nez reste. [Inference] La carte de normales aide le relief doux (joues, front, corps), pas les traits précis du dessin.

## Sorin : « Cube to Sorin »

`sources/references-externes/sorin/cube-to-sorin.mp4`, 30 s.

```
= visage en anneaux autour des yeux et de la bouche           (notre tête V18–V21)
= yeux et sourcils en couches séparées                         (œil en quatre pièces, V19)
= corps tiré d'une boîte, anneaux qui suivent les articulations (corps V16)
+ cheveux en deux étages : 26 mèches plaquées dessous,          → branche cheveux/sous_couche_et_rubans
  28 mèches-rubans dessus, chaque mèche un ruban lisse
+ ombrage du visage par SDF (ombre anime pilotée)              → plus tard, au rendu dans le moteur
− notre coque : un seul volume sans mèches                     → branche coque échouée
```

## Manaimovie (vidéo de la femme-chat)

`sources/lourds/LISEZ-MOI.md`, note `sources/notes/Video-Manaimovie-lecons.md`.

```
= sections inclinées, plus basses devant (déjà repris en V18)
= œil en pièces séparées, bouche corrigée selon l'angle
+ queue de cheval : 14 points guides, 159 sections               → branche cheveux/guides_et_sections, opérateur rubans_bezier
− ma note le disait déjà ; je ne l'ai pas appliqué aux cheveux    → règle : relire les notes de référence avant chaque nouvelle partie
```

## character-3d (CheshireMew, MPL-2.0)

Dépôt lu en entier le 25 décembre (commit `fb4867c`) : `SKILL.md`, `references/hair.md`, `alignment.md`, `review.md`, scripts.

```
= une seule vue fait foi par angle ; une vue générée n'est qu'une supposition
= recalage par une seule transformation globale, résidus vérifiés
= toujours regarder l'image, jamais se contenter d'un chiffre
= tête et corps avant cheveux et tenue
+ chaque mèche principale relevée sur le dessin en une ligne :   → opérateur rubans_bezier
  racine, bords intérieur et extérieur, point le plus large,
  point de séparation, pointes et leur direction, voisins devant ou derrière
+ deux bords de Bézier et une ligne de bombé (4u(1−u))
  par point : largeur, épaisseur, torsion ; continuité G1 puis G2
+ chaque paire de bords voisins classée contact, recouvrement ou fente → contrôle bords_partages
+ cacher la couche du dessus : la couche du dessous doit rester → contrôle decomposition
+ visibilité par un rayon par pixel (visible_lines.py)           → contrôle tampon_profondeur
+ un seul fichier de tâches par projet, mis à jour à chaque changement
+ au premier problème, chercher un tutoriel public avant de corriger
+ choisir une base existante (corps, tête) quand la licence le permet → branche corps/base_adaptee
~ la relecture indépendante y est désactivée par défaut          → nous suivons Astra : contrôles verrouillés, arbitrage par Louis
− « ne dépend pas de Tripo ni d'un second modèle créatif »       → nous gardons Tripo comme référence de volume, jamais comme pièce
```

## Conxel (LinkHUB-Conxel)

Dépôt lu le 25 décembre (commit `fa0d584`). Licence non commerciale pour leurs logiciels ; une réécriture indépendante de la théorie est libre, même pour un usage commercial (article 8 de leur licence).

```
+ chaque pixel d'un dessin porte : sa couleur, sa pièce, son ordre de couche, son mouvement
  → idée pour nos relevés : étiqueter chaque pixel du dessin par mèche et par ordre devant/derrière
+ principe central de leur article : « un rendu identique à l'original ne prouve pas que le découpage est juste »
  → règle silhouette_ne_suffit_pas, contrôle decomposition
= c'est exactement l'échec de la coque : 0 défaut de silhouette, structure fausse
```

C'est de la 2D : utile pour les relevés et les contrôles, pas pour construire le volume.

## TripoSG (code)

Étude complète : `atelier/ETUDE-IA.md`.

```
+ extraction grossière puis fine près de la surface        → opérateur extraction_surface (écrit, testé)
+ simplification par quadriques                             → opérateur simplification
+ une forme décrite par un champ « dedans ou dehors »       → noeud matiere
= l'image d'entrée est d'abord détourée                      (nos masques)
− sortie : une surface fermée sans mèches                    → inutilisable telle quelle pour les cheveux
```

## Hunyuan3D

```
− licence : l'UE, le Royaume-Uni et la Corée du Sud exclus → opérateur hunyuan3d interdit
= même famille que TripoSG [Unverified] : l'étude de TripoSG suffit pour comprendre
```

Le post de bee_fumo (« je l'ai téléchargé et je m'en sers ») ne change rien : être téléchargeable n'est pas une permission.

## Tripo (sculpture, 10 000 et 25 000 faces)

`sources/tripo/`, avis d'Astra dans `sources/astra/2-sculpture/` et `3-smart-mesh/`, `4-relief/`.

```
= corps très bien fait (avis de Louis) → référence de volume
= le 25 000 perd le relief du ventre et du coude (Astra) → mesuré
+ projection du relief de la sculpture sur notre maillage (idée d'Astra) → opérateur projection_surface
+ arrière des cheveux Tripo utilisé pour la coque (zone Y 560 à 700) → reste un instrument de mesure
− tête générée trop molle → la branche tete/genere_puis_retopo reste candidate de second rang
```

## Topologie en boucles (4 images, plus une cinquième jamais comparée)

`sources/references-externes/topologie-boucles/`.

```
= boucles fermées autour de ce qui bouge
+ boucles aux fesses, au buste et au ventre, lignes qui suivent les muscles → corps, prochaine reprise
+ rubans-cheveux-longs.png : des cheveux LONGS en rubans de quadrilatères séparés,  → branche cheveux/guides_et_sections
  larges et peu nombreux, posés sur une calotte continue visible au sommet
~ cette image contredit en apparence la nappe de l'essai 14 : elle montre des pièces  → aucun conflit, voir topologie-8-vues
  séparées partout. Mais ce sont des cheveux longs et libres ; la masse courte et
  plaquée de l'arrière de Mira est un autre cas
```

Ajoutée au dossier le 27 décembre, déjà présente avant mais jamais citée ici.

## Mèches de devant en courbes de Bézier (27 décembre)

`sources/references-externes/bezier-meches/`. Fil d'un modeleur japonais, Opus 5.6.
Quatre reprises et 6 h 30 perdues, puis 78 min en fixant des valeurs précises.

```
= la chaîne guide → section → maillage                            → atelier/cours/01-representations.md
= racine étroite, milieu large, pointe fine                       → guide ch. 11.3, mesuré dans carte-cheveux.md
+ section en CROISSANT : bombée devant, PLATE derrière            → déjà écrit, atelier/operateurs/rubans.py:55 (dos=.35)
+ largeur ET épaisseur à zéro : la pointe est UN sommet           → déjà écrit, rubans.py:66
+ fixer des VALEURS plutôt que demander « plus fin »              → règle de travail : c'est notre échec des essais 5 à 13
+ ordre de grandeur : ~20 mèches, 6 542 triangles pour l'avant    → budget pour la frange de Mira
+ son inspection : pas de pénétration du visage en rotation,      → contrôles meche_soulevee et decomposition
  toutes les pointes en un sommet, le reste des données inchangé
− son personnage : tête ratée, pas de vue de dos ni de dessus     → on ne prend que la méthode des mèches (remarque de Louis)
```

**Le point qui compte** : `atelier/operateurs/rubans.py` fait déjà tout cela et
n'avait jamais servi à construire quoi que ce soit.

## Topologie d'une chevelure sous huit angles, dont le DESSUS (27 décembre)

`sources/references-externes/topologie-8-vues/`. Même auteur que ci-dessus.

```
= nappe continue derrière, pièces séparées devant                 → confirme l'essai 14 et la branche sous_couche_et_rubans
+ une VUE DU DESSUS d'une chevelure, la première du dépôt         → question ouverte depuis le 25 décembre
+ de dessus, les quadrilatères RAYONNENT d'un point du sommet     → la raie est la ligne de partage de l'éventail
+ la nappe est OUVERTE par-dessous : c'est une surface            → notre coque, volume fermé, avait tort sur ce point
+ bord bas festonné porté par la nappe, pas par des mèches        → confirme les dents mesurées dans carte-cheveux.md
+ ils FABRIQUENT la vidéo tournante : planche 3 vues → MiniMAX    → piste à part : se donner plus de vues
  Image → LoRA d'orbite 360° → le modèle. Ils ne partent pas
  d'une vidéo, ils s'en donnent une
− son personnage n'a ni queue, ni barrette, ni mèche de tempe     → la structure vaut, pas le détail
```

## Planche de contrôles d'un modèle VRM (27 décembre)

`sources/references-externes/planche-controles-vrm/`. Référence de **contrôles**,
pas de construction : aucune vue de maillage, aucune courbe guide.

```
= décomposition par pièces, masque de silhouette, visage sans cheveux
+ passe de NORMALES en fausses couleurs : un pan plat devient une zone d'une       → contrôle à écrire
  seule teinte, une cassure une frontière nette
+ carte de DISTANCE en fausses couleurs plutôt qu'un pourcentage : l'écart se situe → contrôle à écrire
+ grille versions × angles : une ligne par version, une colonne par angle           → planche de jugement
+ dégradé le long de la mèche (case bangs) : racine sombre, pointe claire           → matière, pas forme
```

Le propos du fil d'origine, rapporté par Louis : se servir d'OpenCV pour donner au
modèle une vision qui perçoive **aussi la profondeur**, et non seulement la
silhouette. C'est le manque de nos contrôles, qui comparent des masques plats —
deux formes très différentes peuvent donner le même masque. C'est exactement
l'échec de la coque : 0 % de défaut de silhouette, structure fausse.

## Religieuse et sa mise à jour

`sources/references-externes/video-religieuse.mp4`, `religieuse-maj/`.

```
= trois vues dessinées avant toute 3D
= yeux en couches
+ carte de normales générée (même idée que saruda_ken)
~ le nez disparaît (remarque de Louis) : la carte de normales ne garantit pas les traits → à réserver au relief doux
```

## Anastasia (Codex)

```
= validation de face seulement : le piège de la V17 → contrôle trois_quarts
```

## Astra : planches et réponses

| Dossier | Diff |
|---|---|
| `0-dossier-V12` | `=` mesures en coupes, reprises dans la méthode |
| `1-regard-V20` | `=` le regard change avec l'angle (V21) ; `+` à appliquer aussi dans les contrôles des cheveux → contrôle `regard_applique` |
| `2-sculpture`, `3-smart-mesh`, `4-relief` | voir Tripo |
| `5-frange` | `+` guides A, B, C relevés ; `+` trois contrôles à réparer ; `+` modèles fautifs pour tester l'évaluateur ; `+` architecture de l'atelier (adoptée : arbre, opérateurs, contrôles) |
| `6-matiere` | `+` SDF, métaballes, particules, rappel vers la forme ; question sur la nature de Mira → noeud `matiere` ouvert |

## Images de Louis (`sources/louis/01` à `16`)

```
= chacune a produit une règle ou une fiche (voir Mira-reference.md)
+ 12 à 16 : les quatre défauts de la coque → essai cheveux-coque-1
```

## Liens de `A-TRIER.md`

| Lien | État | Diff |
|---|---|---|
| asuka-create, corps CC0 | page lue | `+` base libre en quadrilatères, 16 réglages, sans tête ni squelette → branche `corps/base_adaptee`. Taille par défaut 137 cm jusqu'au cou : à agrandir. |
| NIKKE (image copiée) | vue | `=` objectif de corps, référence visuelle seulement |
| aplaybox | non ouvert | à regarder seulement, site entièrement en chinois, licences inconnues |
| omiomi79, zaramentic, notargs, edamameAI | **non lus** | X refuse la lecture automatique. Envoyer des captures si vous voulez une étude. |
| bee_fumo | lu dans votre note | voir Hunyuan3D |

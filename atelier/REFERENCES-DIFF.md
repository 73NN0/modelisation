# Chaque référence comparée à notre méthode

## Un même point de vue pour la forme et la matière · 27 décembre 2026

[Planche de Mira](../planches/Mira-Maillage-G.png) · [Vue verticale filaire](../sources/essais/frange/G/fil5.png) · [Vidéo de comparaison fournie par Louis](../sources/references-externes/flux-27/9Dk3Mw-OBtphqrK-.mp4)

### Ce que la nouvelle référence a changé

Le [carton coréen](../sources/references-externes/flux-27/image(20261227-194809).webp) présente des bandes séparées en quadrilatères et annonce l’absence de triangles et de n-gones. La vidéo de vingt secondes associe un tour coloré à un tour filaire. Examiner 0 et 10 s pour la frange, 2 et 12 s pour la tempe, 4 et 14 s pour l’arrière. La vue arrière montre une grande zone de courbure calme entre les attaches. De petites variations colorées la traversent, sans séparation de silhouette correspondante. De face, une large pièce couvre le front et une petite virgule passe en dessous. Les anneaux et fins retours se concentrent sur la silhouette des deux queues. Les fichiers ne prouvent ni le nombre de tentatives, ni le détail des surfaces cachées, ni la technique de peinture. L’attribution commune du texte et du modèle reste à confirmer.

Sur Mira, j’ai donc tracé les arêtes des maillages de cheveux de G aux mêmes caméras que les vues colorées. En plongée on peut compter les bosses à la racine des grandes mèches de la rangée gauche. Sur le profil, le pan supérieur de la tempe couvre la racine de la virgule, ce que l’on cherchait. De dos les rainures verticales entre les larges pièces se prolongent haut. Le motif d’accents blancs en G rend cette répétition plus visible. La référence a les cheveux tirés vers deux attaches. Mira porte un carré libre, donc sa nuque demande des séparations plus franches. Reprendre la hiérarchie des masses en conservant la coupe de Mira.

Le témoin coloré reste G. Pour le prochain essai, prendre un groupe de trois mèches du sommet, conserver l’implantation, la largeur et le contour global, réduire la hauteur de leurs sections près de la raie et décaler les endroits où leurs bords se découvrent. **Test décisif** en vue verticale et en plongée, vérifier sous matériau neutre si les trois lobes deviennent un seul mouvement sans que la peau réapparaisse. En cas d’échec, revenir aux guides de E. Garder la tempe, la queue et les clés du visage. Cette modification de forme reste à faire.

### Distinguer les étapes dans les témoignages

| Document de Louis | Ce qui est rapporté | Décision proposée pour Mira |
|---|---|---|
| [Magi et décomposition](../sources/references-externes/flux-27/image(20261227-194827).webp) | Rotation générée, extraction de vues, séparation de calques puis retouches. | Produire une vue manquante si une pièce reste ambiguë. La vue de dessus de Mira existe déjà. Refaire une orbite maintenant apporterait peu. |
| [Tenue, carte de couleurs et normales](../sources/references-externes/flux-27/image(20261227-194919).webp) | Les îlots UV et leurs noms sont visibles avant la retouche. | Modéliser la tenue sur le corps approuvé, contrôler ses plis majeurs, déplier les UV puis tester couture, liseré et plis fins sous une lumière mobile. Une carte de normales modifie la lumière apparente, elle ne soulève pas le tissu. |
| [Religieuse et rendu](../sources/references-externes/flux-27/image(20261227-195021).webp) | L’auteur attribue une amélioration au moteur. | Comparer à caméra et maillage constants, comme F et G. Une scène éclairée et habillée ne mesure pas à elle seule la qualité du maillage. |
| [Génération locale](../sources/references-externes/flux-27/image(20261227-195044).webp) | Une ébauche rapide est montrée. Les chiffres matériels ne sont pas vérifiés. | Exploiter les volumes déjà disponibles de Tripo. Rééchantillonner une pièce avec ses guides conserve mieux l’intention qu’une décimation globale à l’aveugle. |
| [Zarame](../sources/references-externes/flux-27/image(20261227-195119).webp) | L’auteur souligne le rôle de la référence et reporte la retopologie et le budget. | Juger séparément la ressemblance du portrait, le mouvement et le coût en jeu. |
| [Asuka](../sources/references-externes/flux-27/image(20261227-195209).webp) et [site public](https://asuka-create.com/body/) | Le site décrit 16 réglages pour un corps du cou aux pieds, l’export OBJ en quads et la sauvegarde des paramètres JSON. Il ne fournit ni tête ni tenue ni rig. | Garder le couple paramètres et géométrie exportée comme modèle d’architecture. Comparer les profils de notre corps et du 25K avant tout changement de base. |
| [Nocturne](https://06wj.github.io/hilo-vibe-games/cases/nocturne/) | L’interface décrit le cadrage, les couleurs de base, le modèle neutre et les normales. La scène n’a pas démarré dans le navigateur disponible, faute de WebGL 2. | Garder un angle fixe en changeant de mode. Méthode de création et shader exact inconnus. |

### Comment je trierais la prochaine référence

Partir d’une décision encore ouverte. Si la coiffure paraît trop ronde, observer le contour sans texture puis le relief du modèle neutre. Un bord qui dépasse demande de changer la forme. Un contraste interne qui disparaît au changement de matériau relève du rendu. Une pièce qui sort de son logement au mouvement relève du raccord et des poids de déformation. Inscrire dans le graphe le témoin, la référence regardée, le test, le résultat et les limites. Un lien sans hypothèse précise peut rester dans les signets. Le graphisme du personnage et le développement du logiciel ont des calendriers séparés.

**Tripo peut servir de doublure de jeu dès que ses conditions d’usage le permettent.** Pour une simple image fixe, le garder tel quel est une option. Pour Mira animée, commencer par isoler les pièces qui doivent répondre au vent ou se liquéfier. Sur notre 25K, la queue se détache, le carré et la frange appartiennent à une même composante. Une composante commune peut encore être pondérée. Tester le dégagement de la tempe et la stabilité de la raie avant de reconstruire. Garder ce qui passe.

### Coût du témoin G

Le [script de contrôle Blender](../modele/scripts/frange/fils_g.py) compte les triangles après tessellation des faces sur les données de base des objets de cheveux visibles au rendu, avant l’ajout des lignes de visualisation. Les bijoux sont exclus. Les 42 056 quads, 924 triangles et 21 faces de plus de quatre sommets correspondent à **85 594 triangles**. Le sommet en utilise 33 958, la queue et ses deux filets 23 994, le carré 11 712, les autres mèches 10 818 et la sous-couche 5 112. Ce résultat dépasse le budget de 50 000 à 70 000 prévu pour le personnage entier dans DECISIONS.md. C’est une scène d’étude. Garder cette définition pour les gros plans et dériver un maillage de jeu plus léger en réduisant les anneaux sur les parties peu courbées et en conservant les points de flexion. Comparer la silhouette et la pose Brise au témoin dense. Aucune réduction n’a été appliquée ici.

```sh
d=$(mktemp -d)
blender -b -Y sources/essais/frange/Mira-Coiffure-G.blend --python-exit-code 1 -P modele/scripts/frange/fils_g.py -- "$d"
inkscape sources/essais/frange/maillage-g.svg -o "$d/maillage.png"
```

Le SVG lit les vues archivées. Les arêtes suivent les maillages au repos. Les sourcils et les cils sont masqués uniquement pour la passe filaire.

<a id="etude-g"></a>
## Étude G · Pourquoi une mèche prend l’air d’un tube

27 décembre 2026 · [F et G à la même échelle](../planches/Mira-Matieres-F-G.png) · [Rotation G](../sources/essais/frange/Mira-Coiffure-G.mp4) · [Scène à ouvrir](../sources/essais/frange/Mira-Coiffure-G.blend)

**Lecture de Louis.** Le gain entre E et F reste incertain. Le sommet paraît fait de boudins. Louis aime la queue et tient à pouvoir déformer les cheveux. L’étude G attend son avis. La V21 reste la référence.

### Regarder avant de corriger

Sur [le dessin](../sources/dessins/planche-tete.png), suivre la grande marque blanche sur le front. Elle saute d’une mèche à l’autre sans que chaque mèche porte une bande claire en son centre. Le pan qui porte la serrure est beaucoup plus calme. Au [profil annoté](../sources/louis/37-profil-meche-devant-oreille.png), la boucle sort de dessous et un autre trajet contourne l’oreille. [Le dessus](../sources/astra/8-raie-dessus/raie-dessus-dessin.png) suggère une circulation de la matière. [Louis distingue la raie de l’attache](../sources/louis/42-profil-la-raie.png). On garde les deux points de repère.

Dans [les huit vues](../sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg) et [la rotation du carré brun](../sources/references-externes/topologie-8-vues/rendu-tournant.mp4), regarder à quelle hauteur le fond apparaît entre les pointes. Les traits de séparation sont fins sur le dessus. L’écart se lit surtout au bord libre. Ces images renseignent sur la forme visible. Le shader exact, les racines cachées et le nombre de pièces restent inconnus.

### Expérience et limite

En F, le ton du ruban dépend déjà de sa normale au repos et de sa largeur. Assombrir de nouveau les deux bords et les creux lui donne presque partout un centre clair et deux côtés sombres. En G, le ton principal utilise la direction du point par rapport à un ellipsoïde commun au carré. Le détail dépend de la position le long et en travers du ruban. Le coefficient de bord passe de 0,29 à 0,038. La distance d’occlusion passe de 11 à 5 mm. Les éclats et accents fins sont dessinés avec des attributs de sommets. Les 39 pièces traitées peuvent garder leur indépendance. La surface de calcul ne devient jamais une coque visible.

Plusieurs paramètres du matériau changent ensemble. Le test isole le matériau de la géométrie. Il ne chiffre pas la contribution de chaque réglage. L’empreinte des coordonnées, des faces et des transformations est identique avant et après. Les caméras restent celles de F. Queue, visage, barrette et couche de fond restent intacts.

- [Premier essai](../sources/essais/frange/G/variantes/testG/vue9.png). La bande de frange se détache, le haut paraît éteint. [Deuxième](../sources/essais/frange/G/variantes/testG2/vue9.png). Deux accents blancs se répètent. [Choix G](../sources/essais/frange/G/vue9.png). Un seul accent haut, côté opposé au bijou.
- [Profil](../sources/essais/frange/G/vue3.png). La boucle reste distincte. La séparation du pan au-dessus de l’oreille devient plus discrète. [Côté opposé](../sources/essais/frange/G/vue4.png). La bande blanche paraît encore morcelée. [Dos](../sources/essais/frange/G/vue6.png). Le rythme des pointes reste très régulier. [Sommet](../sources/essais/frange/G/controle/raie.png). Les volumes successifs se voient encore dans le contour extérieur.
- La [vue soulevée](../sources/essais/frange/G/controle/soulevee.png) et [la vue sans les mèches du haut](../sources/essais/frange/G/controle/sans-dessus.png) révèlent ce que le rendu au repos masque. Sur la grille centrale, 10 rayons sur 5 041 voient la sous-couche dans E comme dans G. Au profil, aucun des 225 rayons de la fenêtre testée ne passe dans le vide. L’intersection A2 et Couche reste à 116 paires de faces. Le pan D et la boucle C restent séparés sur les cinq positions vérifiées. La barrette ne suit pas encore la levée manuelle du pan. Freestyle signale des triangles dégénérés.
- [Brise](../sources/essais/frange/G/controle/brise.png). La queue garde le contact avec le carré, le lien et les deux filets sur les cinq poses testées. La rotation de six secondes montre la forme de repos. Les reflets restent attachés aux mèches. Ils ne suivent pas encore une lumière mobile dans le moteur.

**Prochain essai de forme.** Garder les racines larges, la frange, la boucle, le regard et le S de la queue. Sur le sommet sans barrette, comparer à largeur constante une section bombée et une section en croissant plus plate, comme dans le [témoignage Bézier](../sources/references-externes/bezier-meches/fil.md). Observer d’abord la silhouette unie en plongée et le côté droit. Si le contour reste festonné, il faut aussi reprendre la hauteur des guides. Ne pas densifier les traits pour camoufler une bosse. Réserver les fines mèches aux endroits où elles interrompent réellement une silhouette. Refaire le test de soulèvement.

### Que prendre dans les ressources externes

| Ressource | Manipulation utile | Limite |
|---|---|---|
| [AREA Japan, partie 2](https://area.autodesk.jp/column/tutorial/celllook-character-modeling/02-edit-rough-model/) | Repérer les mèches qui définissent la silhouette dans plusieurs dessins. Pour Mira, suivre la pointe devant l’œil et la boucle de profil. | Deux contours à la même hauteur ne garantissent pas le même point 3D. |
| [MooaToon, reflets](https://mooatoon.com/en/docs/Tutorial/AddStylizedHairHighlights) | Pour un éclairage mobile, étudier le transfert de tangentes depuis un ellipsoïde et le masque d’éclat. | G peint une valeur au repos. Il n’implémente pas ce modèle spéculaire dynamique. |
| [三视库, guide](https://emaostudio.top/guide) | Dans 三视图库, choisir une tenue puis 面部细节三视图 pour la tête. Comparer les séparations, les mèches qui passent derrière l’oreille et les aplats d’une face à l’autre. 打包下载 ZIP regroupe aussi la palette et les vues du corps. | Une palette donne des couleurs observées. Les réglages du moteur restent inconnus. |
| [AI Pose Gallery](https://ai-pose-gallery.anhao.app/) et [dépôt](https://github.com/anhao/ai-pose-gallery-zh) | Choisir English. Pour les vêtements, regarder le vêtement isolé et les trois vues dans les fiches de personnage. Pour tester une articulation, basculer du mannequin à sa profondeur sur la même pose. | La profondeur du mannequin ne décrit pas l’envers d’une manche. Sur Mira, comparer corps seul et tenue à caméra égale, puis tester les intersections en 3D pendant une flexion. |
| [anime-body](https://github.com/aigamedev916/anime-body) | Étudier la séparation entre paramètres, génération reproductible et conversion GLB ou VRM. | Les conditions des données diffèrent de celles du code. Aucune donnée importée. |

### La matière et l’outil

[Représentations](cours/01-representations.md) puis [matière et animation](cours/02-matiere-et-animation.md) donnent le fil directeur. Conserver un guide, une largeur, une épaisseur et une attache par pièce. Une brise déforme le guide avec un départ stable. Une pointe qui s’étire peut d’abord conserver le même maillage. Une goutte qui se détache change la connectivité. C’est le cas utile pour retester [les métaballes](../sources/astra/6-matiere/Mira-goutte.blend) ou un champ implicite local, avec raccord à la forme de repos. Ce changement de représentation reste à étudier. Aucun fluide simulé dans G.

Pour le futur outil, le graphe doit permettre de retrouver depuis un défaut la décision de Louis, la référence pertinente, le témoin et le résultat. Exemple concret ici, la question « effet de tube » mène à la forme E, aux variantes F et G, au test des sections et au contrôle de séparation. Les anciens utilitaires Python du dépôt restent des prototypes. Le produit garde Python au seul raccord Blender. L’architecture reste à discuter.

### Reproduire sur des copies

Blender 4.3.2, Cycles. Depuis la racine du dépôt, après récupération des objets LFS. Le script de matière attend l’ordre des sommets de F. Après une reconstruction des guides, vérifier cet ordre et recalculer la peinture.

```sh
d=$(mktemp -d)
s=sources/essais/frange
p=modele/scripts/frange
blender -b -Y "$s/Mira-Coiffure-F.blend" --python-exit-code 1 -P "$p/encre_g.py" -- "$d"
g="$d/Mira-Coiffure-G.blend"
blender -b -Y "$g" --python-exit-code 1 -P "$p/controle.py"
blender -b -Y --factory-startup --python-exit-code 1 -P "$p/bilan_e.py" -- "$s/Mira-Coiffure-E.blend" "$g" "$d/controle" --details
blender -b -Y "$g" --python-exit-code 1 -P "$p/tour_e.py" -- "$d/tour" --tour --g
ffmpeg -framerate 20 -i "$d/tour/%03d.png" -c:v libx264 -pix_fmt yuv420p -crf 15 -movflags +faststart -an "$d/G.mp4"
inkscape "$s/compare-fg.svg" -o "$d/FG.png"
```

Le contrôle historique de sommet affiche D et E pour les deux entrées. Ici elles correspondent respectivement à E et G. Le SVG relit les rendus archivés.

## Lecture du 27 décembre · Ce qui change pour Mira

**Coiffure de travail E, variante de matériau F.** Les commandes de reprise et les impasses sont générées dans [ARBRE.md](ARBRE.md). Le [comparatif E et F](../planches/Mira-Matieres-E-F.png) montre les mêmes trois angles. Les scènes sont dans [sources/essais/frange](../sources/essais/frange). Les [neuf captures remises par Louis](../sources/astra/11-retours) et le diagnostic gardent la discussion à côté du résultat.

### Deux témoignages ont été mélangés

Le [texte retrouvé](../sources/references-externes/topologie-8-vues/fils.md) rassemble deux fils. Le premier, **L_ARCH_01**, décrit une orbite fabriquée à partir de vues préparées et l’intervention de plusieurs modèles. Le second, **zenmai_lab555**, privilégie la face et utilise le côté comme indice. La note historique du répertoire attribue trop vite tout le dossier au premier auteur. L’association exacte des pièces jointes aux deux fils reste à confirmer. Le délai, les capacités et les procédés rapportés sont des témoignages.

- En [fil de fer](../sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg), la largeur se maintient sur une bonne partie du trajet. Les divisions se précisent vers les pointes. Les traits du dessus montrent la direction des arêtes. On ne peut en déduire ni la soudure des pièces ni un unique point d’implantation.
- Dans la [rotation](../sources/references-externes/topologie-8-vues/rendu-tournant.mp4), observer les séparations du bas du carré de dos, puis l’écart entre les pointes et la joue quand la tête s’incline. Les grandes masses restent calmes et peu contrastées. Les [expressions](../sources/references-externes/topologie-8-vues/expressions-tournant.mp4) changent les paupières et la bouche. Le [maillage](../sources/references-externes/topologie-8-vues/expressions-maillage.jpeg) sert à choisir les zones de pli à surveiller. Le film ne prouve aucun type de rig.
- Le [fil Bézier](../sources/references-externes/bezier-meches/fil.md) fixe le profil et l’effilement libre. Le [film Sorin](../sources/references-externes/sorin/cube-to-sorin.mp4) distingue la couche plaquée, les grands rubans et les mèches intermédiaires. Pour Mira, reprendre le principe de recouvrement. Le nombre de pièces reste propre au dessin.
- Les [captures Saruda Ken](../sources/references-externes/saruda-ken-visage/fil) montrent d’abord la face, puis le défaut au profil, puis des références ciblées, dont le profil yeux fermés. Dans son [rendu](../sources/references-externes/saruda-ken-visage/video-final-visage.mp4), suivre l’œil lointain, le nez et l’ombre de joue. Garder les clés de regard V21 pour comparer deux coiffures.
- La [planche VRM](../sources/references-externes/planche-controles-vrm/planche-controles.jpeg) isole la tête, les cheveux et les chevauchements. Le contrôle correspondant de Mira est dans [les poses de E](../sources/essais/frange/variantes/controle). Une passe de profondeur calculée sur le modèle donne la position du premier obstacle vu par la caméra. Une normale décrit une orientation. Une carte générée à partir du dessin suggère un relief. OpenCV peut recaler les vues et mesurer des écarts. Une zone cachée demande toujours une hypothèse. Aucun générateur supplémentaire n’est nécessaire pour le test E/F.

### Essai F · Ce que l’éclairage peut résoudre

Les neuf angles de E et F emploient les mêmes caméras. Le script compare l’empreinte des coordonnées, des faces et des transformations des maillages avant et après le changement de matériau. Aucun déplacement de sommet. Dans Cycles, les ombres de proximité sur 11 mm assombrissent les zones recouvertes. Le bord du ruban reçoit un trait plus étroit et les tons intermédiaires remontent. La queue, la peau, le bijou et la sous-couche gardent leurs matériaux. Les [premiers réglages](../sources/essais/frange/variantes/sh1) accentuaient trop la rondeur. F est le compromis retenu pour comparer. Les arcs au-dessus de la barrette se lisent mieux, mais les lobes du sommet restent réguliers. Ne pas ajouter de mèches pour compenser une ombre trop uniforme.

```sh
blender -b -Y sources/essais/frange/Mira-Coiffure-E.blend --python-exit-code 1 -P modele/scripts/frange/lumiere_f.py -- "$(mktemp -d)"
```

Freestyle signale encore des triangles dégénérés au tracé. Le shader Cycles devra être adapté au moteur. La vidéo de la rotation montre E.

### Opus et suite du travail

La [planche corrigée](../sources/astra/11-retours/image(20261227-190520).webp) montre pourquoi les verdicts doivent rester séparés. Sur la révision Opus fe020c2, le garde compare largeur demandée et largeur livrée. Opus rapporte 42 pièces hors seuil sur 43, puis aucune après correction. J’ai lu la recette et le correctif sur cette branche. Je n’ai pas exécuté Odin ici. La position des guides et le raccord de queue restent un autre problème. Sur la branche Astra, éviter l’ancien exporteur cheveux_blender.py pour régénérer le 17. Le chemin de E utilise ses propres scripts. Aucun transfert de code Opus.

**Corps.** Partir de la [fiche P20](../syntheses/Mira-reference.md) et des [quatre dessins](../sources/dessins). Elle signale à la taille environ 9,5 cm de profondeur sur le dessin contre 13,1 sur la base historique. Refaire le relevé à échelle égale avant toute correction. Observer les sections du bassin, de la cuisse et du genou sur le 25K. Les [boucles rouges et jaunes](../sources/references-externes/topologie-boucles) indiquent où suivre les déformations du tronc, de la hanche et du coude. Vérifier ensuite une flexion, puis la distance de la tenue à la peau. Les images du bikini servent au contrôle de la tenue. Le corps reste inchangé dans cette livraison.

## Comparaisons antérieures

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

# Mira   /   revue de la V12

Dossier provisoire pour Opus   •   21 décembre 2026   •   Direction artistique et géométrie

![Mira-armure.png](art/Mira-armure.png)

*Cible validée. La pose donne le caractère. Les vues de droite servent à comparer les proportions.*

![Mira-V12.png](art/Mira-V12.png)

*État de travail. Le maillot sombre permet de juger les volumes avant de remettre les pièces d’armure.*

## Question principale

Peut-on retrouver l’allure de la voleuse du dessin en conservant le profil plus discret de la V12 ? Les hanches ont déjà perdu 21 % de largeur à hauteur fixe. Le prochain essai devrait isoler le contraste taille–bassin et l’aplomb des jambes. La V12 reste à valider.

Commencer par les pages 1, 3, 8 et 9. La dernière page contient une demande de revue à copier dans Opus. Les sources et les fichiers de contrôle sont indexés en fin de dossier.

# Ce qui fait reconnaître Mira

![Mira-combinaison.png](art/Mira-combinaison.png)

*Première piste en combinaison. Retenir la ligne du regard, la mèche en diagonale et le mouvement liquide.*

![Mira-armure.png](art/Mira-armure.png)

*Deuxième planche choisie par Louis. Le costume à conserver est celui du bas.*

## Invariants pour les trois niveaux de rendu

Voleuse et assassine adulte, malicieuse et mobile. Peau menthe, iris ambrés à pupille étroite, menton dessiné, chevelure pétrole brillante aux extrémités translucides. La queue haute asymétrique et les gouttes prolongent le geste. Le trou de serrure doré relie coiffure et armure.

Le foulard rouge porte le mouvement. Les épaulières, les coques noires bordées d’or, la ceinture croisée, la sacoche, les outils et les cuissardes structurent la silhouette. Préserver la lecture à distance avant de multiplier les ornements. L’élasticité du bras reste un objectif ultérieur.

# Lire les proportions du dessin

![Mira-armure.png](art/Mira-armure.png)

## Une estimation que l’on peut refaire

Sur l’original de 1 672 × 941 px, prendre la figure debout au centre droit. Origine en haut à gauche. Lire les bords de peau à l’intérieur des bras. Repères manuels approximatifs, avec quelques pixels d’incertitude de chaque côté. Le profil manque et la pose en action raccourcit les segments.

|Repère de face|Coordonnées approchées|Lecture|
|---|---|---|
|Taille, ligne 297|x ≈ 1 175 à 1 245|70 px|
|Deux cuisses, ligne 432|x ≈ 1 127 à 1 291|164 px, espace compris|
|Cuisse à gauche de l’image|x ≈ 1 127 à 1 203|76 px|
|Menton et bas des bottes|y ≈ 149 à 910|761 px|
|Sommet coiffé et semelles|y ≈ 10 à 910|900 px|

## Une différence de silhouette qui mérite un test

Sur le dessin, largeur de taille divisée par l’envergure des deux cuisses ≈ 0,43. En V12, à Z 110,05 et 82,05 cm, on obtient 20,72 / 33,20 ≈ 0,62. Une seule cuisse occupe environ 46 % de l’envergure dans le dessin et 45 % dans le modèle. L’écart le plus visible concerne donc le rapport au torse.

Ces niveaux sont homologues à l’œil seulement. Le bassin est masqué par la ceinture et le dessin allonge les jambes avec les talons. Ne pas imposer 0,43 au maillage. Vérifier d’abord le rapport avec le même costume, la même pose et une caméra orthographique.

# Trois références, trois usages

![ref4.webp](art/ref4.webp)

*Palier 1   /   référence low poly. Lisibilité des yeux, aplats propres, arêtes choisies, comparaison face–profil–dos.*

![ref3.webp](art/ref3.webp)
![ref2.webp](art/ref2.webp)

*Palier 2 à gauche, palier de finition à droite. Les trois images restent disponibles en résolution d’origine.*

## Comment arbitrer

Maintenant, viser un anime net à faible budget. L’exemple de la religieuse sert à étudier les plans du visage, les mèches et les couches d’ombre. Garder les proportions adultes et l’expression de Mira. Louis juge les premières versions trop rondes, parfois floues et trop proches d’un style fantasy à la Zelda.

Ensuite, tester les paupières fines, les reflets orientés et les volumes superposés de la deuxième référence. Pour la finition anime réaliste, retenir la transition bassin–cuisse, le tombé des matières et la lumière. Une vue de dos en torsion ne donne aucune largeur anatomique fiable.

# La vidéo low poly   /   volumes

![cap6.webp](art/cap6.webp)
![cap7.webp](art/cap7.webp)
![cap8.webp](art/cap8.webp)

*Vers 3–7 s. Même sujet habillé, sans cheveux et en tenue de construction. Source locale de 37 s.*

![cap9.webp](art/cap9.webp)
![cap10.webp](art/cap10.webp)
![cap11.webp](art/cap11.webp)
![cap12.webp](art/cap12.webp)
![cap13.webp](art/cap13.webp)

*Exemples de couples largeur / profondeur affichés. L’unité et la calibration de caméra restent inconnues.*

|Zone visible ou instant approximatif|Largeur / profondeur|Limite|
|---|---|---|
|Sommet, crâne large, mâchoire|60 / 63 • 127 / 134 • 75 / 86|Trois captures distinctes|
|Bas du visage, vers 8,7 s|53 / 79|Coupe voisine du menton|
|Épaules, vers 8,9 s|178 / 108|Contour extérieur|
|Taille, vers 9,1 s|220 / 79|Bras compris de face|
|Bras et bassin, vers 9–9,5 s|272 / 96 • 293 / 111 • 358 / 99|Mains de plus en plus écartées|
|Cuisses, genoux, mollets|154 / 80 • 148 / 64 • 161 / 59|Deux jambes de face|
|Bas des jambes|138 / 38 • 134 / 34|Hauteurs proches|

## Ce qui se transpose à Mira

Aligner les horizons et la hauteur des vues. À chaque niveau, isoler tronc, bras et jambes, relever les bords gauche et droit ainsi que les limites avant et arrière. Conserver les centres décalés. Le couple 358 / 99 illustre le piège d’un relevé global qui donnerait au bassin la largeur des mains écartées.

*Relevés d’écran, temps arrondis. Aucun de ces nombres n’a été converti en centimètres pour Mira.*

# La vidéo low poly   /   couches

![cap14.webp](art/cap14.webp)
![cap15.webp](art/cap15.webp)
![cap16.webp](art/cap16.webp)
![cap17.webp](art/cap17.webp)

*12–18 s. Construction du corps, tenue, cheveux et voile. L’ouverture annonce environ 25 000 triangles.*

![cap18.webp](art/cap18.webp)
![cap19.webp](art/cap19.webp)
![cap20.webp](art/cap20.webp)
![cap21.webp](art/cap21.webp)

*19–22 s. Étapes visibles 2, 6, 9 et 10 du regard. L’auteur annonce dix couches sans texture.*

La zone claire reçoit une ombre supérieure. L’iris se lit par une partie sombre, des masses rouges, une lumière chaude en bas et un éclat ponctuel. Le trait supérieur et les cils ferment la forme. Sur Mira, conserver l’ambre, le coin relevé et le regard en biais. Tester le clignement de trois quarts.

![cap22.webp](art/cap22.webp)
![cap23.webp](art/cap23.webp)

*24–26 s. L’auteur annonce 110 os. Marche, cheveux et vêtement en mouvement, puis gestes des mains vers 27–32 s.*

Le nombre d’os ne précise ni les contraintes ni les poids. Pour Mira, commencer par vérifier le lever du bras et la flexion de hanche avant de multiplier les chaînes secondaires. Les chiffres annoncés décrivent la démonstration et restent indépendants de nos exports.

# Deuxième vidéo   /   finition

![ref3.webp](art/ref3.webp)

*Référence intermédiaire de Manaimovie. Illustration du style, distincte du relevé de la vidéo de 4 min 01 s.*

|Temps approx.|Observation ou chiffre annoncé|Essai pertinent pour Mira|
|---|---|---|
|0:26|Deux rotations de 24 vues, tête et corps|Contrôler la silhouette à angles fixes|
|0:50|Profil sous les cheveux|Masquer la frange pour juger le nez|
|1:13|23 sections, 229 rangées, 300 points par anneau|Interpoler puis réduire selon la courbure|
|1:36|Regard, fermeture et retour|Séparer paupières et direction des yeux|
|1:59|14 points guides sur la queue de cheveux|Préserver le volume à la racine|
|2:23|Col et décalage entre les couches|Définir un jeu local sous les plaques|
|2:46–2:53|Bandes sur les mèches, éclats sur les clips|Affiner les contours près des yeux|
|2:57–3:02|105 os annoncés|Ne pas les confondre avec les 110|
|3:06–3:09|7 os par queue, retard voisin de 0,062 s|Essayer une seule chaîne sur Mira|
|3:32|Séquence de 180 images en 3 s, C++ et FFmpeg|Distinguer durée du plan et temps de calcul|
|3:56|Oreilles 0,12 s, regard 0,25, visage 0,73, main 1,35, sourire 2,10|Décaler regard, tête, geste et foulard|

La densité des anneaux décrit une étape de construction. Elle ne permet pas de déduire le compte final de triangles. La démonstration ne documente pas assez le solveur pour conclure à l’emploi d’IK.

*Fichier analysé séparément, video-explicative-reference-intermediaire-rendu.mp4, 1 920 × 1 080, 30 i/s. Voir le lien Manaimovie en annexe.*

# Bassin   /   ce qui a changé

![Mira-V10-V12.png](art/Mira-V10-V12.png)

*De gauche à droite, V10 et V12 de face, puis V10 et V12 de profil. Même tenue d’étude.*

|Mesure en cm, même plan Z|V10|V11|V12|V10 → V12|
|---|---|---|---|---|
|Largeur, Z 87,05|42,11|37,61|33,21|−21,2 %|
|Profondeur, Z 87,05|26,30|22,07|21,14|−19,6 %|
|Limite arrière Y, Z 90,05|16,78|12,56|12,03|−4,75 cm|
|Limite avant Y, Z 90,05|−9,90|−9,76|−9,35|+0,55 cm|
|Largeur d’une cuisse, Z 82,05|19,29|16,90|15,03|−22,1 %|
|Largeur de taille, Z 110,05|20,72|20,72|20,72|stable|
|Largeur de buste, Z 124,05|28,83|28,83|28,83|stable|

## Deux corrections de nature différente

V11 répond au galbe jugé artificiel. Le déplacement ramène surtout la partie arrière vers le centre, adoucit le côté de la cuisse et lisse les raccords sur 19 passes pondérées. L’amplitude de la clé Galbe arrière est ramenée à 68 % de l’ancienne.

V12 répond à la demande de hanches plus fines. Le masque réduit X jusqu’à 11,9 % localement et Y jusqu’à 4,2 %. Il rapproche aussi les jambes. À 54,05 cm, le bord externe du genou passe de X 17,32 à 15,54 cm entre V11 et V12. Contrôler l’axe hanche–genou–cheville avant le rig.

*Y arrière mesure une position depuis l’origine de la scène. Mesurer une saillie lombaire demanderait un second repère anatomique.*

# V12   /   mensurations

|Zone et boucle|Z en cm|Largeur X|Profondeur Y|Tour de coupe|
|---|---|---|---|---|
|Cou|139,05|9,20|8,30|27,71|
|Épaules, bras inclus|131,05|45,75|18,38|109,33|
|Buste seul|124,05|28,83|24,31|92,13|
|Sous le buste|116,05|23,94|16,68|66,11|
|Taille|110,05|20,72|14,28|55,60|
|Abdomen|105,05|23,65|16,48|63,80|
|Bassin haut|96,05|30,78|20,47|83,55|
|Bassin|90,05|32,89|21,38|92,76|
|Bassin bas|87,05|33,21|21,14|96,32|
|Haut de cuisse, +X|82,05|15,03|19,49|53,71|
|Cuisse, +X|76,05|13,45|16,87|47,34|
|Genou, +X|54,05|9,48|10,12|30,82|
|Mollet, +X|38,05|11,62|12,16|37,35|
|Cheville, +X|12,05|5,80|6,27|18,99|
|Bras, +X|124,05|8,35|8,38|26,26|
|Avant-bras, +X|105,05|6,90|6,33|20,80|

## Méthode et précision

Blender 4.3.2, coordonnées monde, une unité prise pour un mètre. Sur la base neutre de Silhouette, coupe horizontale tous les centimètres décalée de 0,05 cm. Intersections des triangles reliées par arête commune. Largeur et profondeur par extrema, tour par somme des segments d’une seule boucle. Toutes les boucles extraites sont fermées.

Le tour suit aussi les creux du maillage, particulièrement près de l’entrejambe. Une coupe horizontale de bras incliné est oblique par rapport au membre. Ces valeurs servent à comparer les versions. Les centièmes rendent les calculs reproductibles sans prétendre à une précision anatomique.

## Hauteur et tête

Semelle du pied à Z 0,32 cm. Face va de 141,75 à 174,75 cm, cheveux jusqu’à 186,56 cm. Hauteur hors cheveux 174,43 cm, coiffure incluse 186,24 cm. La hauteur hors cheveux représente environ 5,29 fois les 33 cm de l’objet Face. Ce repère stylisé inclut le crâne modélisé.

# Du premier essai au visage

![Mira-V3.png](art/Mira-V3.png)

*V3, 26 106 triangles dans le GLB complet. Le premier enjeu est de conserver l’expression hors de la vue frontale.*

Les premiers essais ont été jugés simplistes et flous. Les remarques se précisent avec le profil trop plat, la mâchoire ronde et l’impression d’une armure posée par-dessus. Les V1 et V2 ne servent pas de base chiffrée ici. Dès la V4, isoler la tête permet de corriger les plans sans reconstruire la tenue.

![Mira-V4-V5.png](art/Mira-V4-V5.png)

*Étude V4–V5. Les budgets de 17 546 et 15 364 triangles concernent uniquement ces études de tête et leur habillage.*

## Ce que le code permet d’évaluer

Le profil combine des sections et des variations locales de relief. Les traits suivent la surface par projection sur le maillage. Examiner la ligne pommette–menton, l’avancée du nez puis le retrait au-dessus de la lèvre. Les joues et le raccord nez–bouche restent à surveiller. Le rendu couleur peut masquer un volume insuffisant.

# Chevelure et expressions

![Mira-Coiffure-V5-V6.png](art/Mira-Coiffure-V5-V6.png)

*V5 en haut, V6 en bas. Le sommet exposé paraissait plat. Les mèches repartent vers l’attache. V6, 16 752 triangles.*

![Mira-Expressions-V7.png](art/Mira-Expressions-V7.png)

*V7, 8 331 triangles. Regard ouvert, clin d’œil et fermeture. Deux clés indépendantes sur Regard.*

## Comment relire ces progrès

La décimation libère du budget pour le corps. Vérifier la silhouette du sommet vue légèrement en plongée et la continuité des reflets entre les mèches. Sur une rotation, une cassure de reflet peut être perçue comme une facette même sur un profil régulier.

Pour le visage, comparer le même angle avec couleur et avec un matériau gris éclairé en biais. Une tête blanche dans une vue de travail peut provenir du mode d’affichage ou des attributs de couleur. Contrôler aussi la présence de Cheveux, Regard et Traits dans la scène.

# Du costume à la base continue

![Mira-V8-V9.png](art/Mira-V8-V9.png)

*V8 et V9. Observer l’axe du bras, le bord des coques et la liaison de l’épaule avec le tronc.*

## V8   /   23 683 triangles

Le corps complet permet de tester les formes généreuses et la tenue. Le mouvement des bras semble tordu et les plaques trop anguleuses. Une transformation centrée sur la hauteur du bassin peut entraîner des sommets de l’avant-bras qui passent à la même altitude.

## V9   /   24 905 triangles

Les sections des bras suivent la tangente locale du membre. Les profils du tronc sont interpolés avec des pentes de type Hermite. Les surfaces de tenue reprennent la fonction du corps avec un décalage. Cela améliore la pose neutre. Des pièces se recoupent encore aux épaules et aux cuisses et le suivi en animation reste à démontrer.

## V10   /   changement de priorité

Retrait des accessoires pour examiner l’anatomie. Le corps en tenue opaque est remaillé par voxels de 0,014 unité de construction, soit environ 3,5 mm après mise à l’échelle × 0,25. Six passes de lissage général, 48 localisées sur les jonctions, puis décimation. Les pieds font partie de la base.

Le journal de construction relève un îlot de 15 902 sommets sur Silhouette. Les trois bases V10 à V12 ont zéro arête non manifold au contrôle Blender. La tête reste séparée. Cette continuité ne garantit ni les bonnes boucles aux articulations ni l’absence d’intersections en mouvement.

# Anatomie technique de la V12

![Mira-V12.png](art/Mira-V12.png)

|Objet ou clé|Fonction|Contrôle ou amplitude|
|---|---|---|
|Silhouette|Corps continu|31 800 triangles|
|Face, Regard, Traits, Cheveux|Ensemble tête|8 059 triangles|
|Regard|Blink.L et Blink.R|Fermetures indépendantes|
|Buste|Volume avant|2,72 cm|
|Taille|Serrage latéral et profondeur|1,47 cm|
|Hanches|Largeur du bassin|2,13 cm|
|Cuisses|Volume haut de jambe|2,02 cm|
|Galbe arrière|Déplacement postérieur|1,68 cm|

*Pour chaque clé du corps, distance maximale d’un sommet entre Basis et +1. Valeurs initiales nulles, plage −1 à +1. La variation de largeur totale se mesure séparément.*

## Affichage dans le moteur de Louis

GLB de 39 859 triangles avec couleurs de sommets COLOR_0 et KHR_materials_unlit. Les valeurs d’éclairage sont déjà suggérées dans Pigment. Vérifier la lecture des couleurs linéaires et une seule conversion vers l’écran. Comparer à l’affichage couleur Blender. Le GLB de travail est sans armure, squelette, animation, textures image ni contour dynamique.

Le MSAA peut lisser le bord des triangles. Il ne rendra pas du relief au profil. Tester à résolution native, caméra fixe, avec et sans MSAA, puis essayer un contour fin sur la silhouette. Protéger les traits internes du visage d’un double trait. La transparence du slime reste à concevoir.

# Trois pistes à mettre en parallèle

## A   /   garder la construction de Mira comme témoin

Partir du .blend V12. Sauvegarder une variante indépendante. Reproduire les quatre vues avec une caméra orthographique et une échelle constantes. Consigner un seul changement à la fois. Coût immédiat faible, car les cinq clés et les mesures sont disponibles. La topologie autour des plis reste à reprendre avant l’animation.

## B   /   BodySlide et Outfit Studio

CBBE est une base de corps pour Skyrim. BodySlide et Outfit Studio sont des outils de personnalisation et d’adaptation des tenues. Le dépôt public des outils est sous GPL-3.0. Les droits sur les modèles sont à examiner séparément. Aucune géométrie CBBE ni bibliothèque BodySlide n’est intégrée à Mira. Les clés Blender sont une réalisation indépendante du principe de réglage par formes.

Dans le flux documenté, on ajuste d’abord la tenue sur une référence, puis on transfère les variations des curseurs avec Conform All. Les données de différences peuvent notamment être conservées dans ShapeData au format .osd. L’outil constitue une référence de méthode. La compatibilité avec notre GLB reste à établir.

## Essai proposé sur une seule coque

Prendre la V9 comme référence visuelle de coupe. Sur la base V12 neutre, limiter chaque recherche à la bonne zone du torse. Pour chaque sommet souple, mémoriser le triangle de support, ses trois poids barycentriques et le décalage local. Recalculer le point et la normale sur la forme modifiée, puis réappliquer le jeu choisi. Vérifier les bords sous le bras et au creux du buste.

Ancrer une boucle rigide par un repère local pour éviter de l’étirer. Tester Basis, ±0,5 de Buste et Taille puis leur combinaison. Mesurer les pénétrations et le jeu maximal. La correspondance doit être refaite si la topologie change. Aucun transfert n’a encore été validé.

## C   /   Tripo comme comparaison optionnelle

L’outil multivue documente deux à quatre images cohérentes. Préparer de face et de dos une même pose, même échelle, sujet isolé. Un profil de Mira reste à dessiner ou à approuver. Éviter la grande pose dynamique de la planche. Aucun dessin n’a été envoyé et aucun résultat Tripo n’est disponible. Comparer après normalisation de hauteur, de caméra et d’éclairage.

# Prochain essai mesurable

## Priorité 1   /   trancher la silhouette

|Variante proposée|Modification unique|Ce qu’il faut regarder|
|---|---|---|
|A|V12, toutes les clés à zéro|Référence commune|
|B|Taille à −0,35|Lecture du creux et du bord costal|
|C|Hanches à +0,20, taille neutre|Test de sensibilité, sans accentuer le galbe|
|D|Base A, ceinture temporaire seule|Effet optique de la diagonale du costume|

Ces essais sont des propositions. La direction demandée reste celle des hanches affinées. L’essai C sert de contre-épreuve uniquement. Si B creuse trop la taille, examiner la hauteur de la ceinture et la transition latérale en premier. Garder la hauteur des pieds et la caméra identiques.

## Priorité 2   /   rendre le budget explicite

|Poste|Enveloppe d’essai|Arbitrage|
|---|---|---|
|Tête et cheveux|8 000|Conserver paupières et ligne du front|
|Corps avec mains et pieds|11 000|Renforcer les plis et réduire les zones planes|
|Tenue et bottes|4 500|Privilégier les bords visibles|
|Foulard et petits objets|1 500|Contrôler le coût des doublures|

Total proposé de 25 000 triangles. Avec la tête actuelle, il reste 16 941 triangles pour l’ensemble corps et tenue. À tenue estimée à 6 000, le corps doit passer de 31 800 à 10 941. Prévoir une retopologie guidée par les déformations. Compter séparément toute coque de contour dupliquée.

## Priorité 3   /   déformation

Geler d’abord les proportions. Tester ensuite épaule levée, coude à 90°, pas haut et accroupissement. Contrôler les poids et la conservation des volumes. Proposer de l’IK pour un pied en appui et une main fixée à une prise, de la FK pour les gestes libres. Les mèches et le foulard suivent ensuite. Traiter l’allongement du bras de slime comme un essai séparé.

# Sources et limites de lecture

## Sources techniques consultables

- [BodySlide et Outfit Studio • code et licence](https://github.com/ousnius/BodySlide-and-Outfit-Studio)
- [Wiki du projet • références et curseurs](https://github.com/ousnius/BodySlide-and-Outfit-Studio/wiki)
- [Exemple CBBE en tenue • Nexus Mods](https://www.nexusmods.com/skyrimspecialedition/mods/74257)
- [Tripo Studio • génération multivue](https://www.tripo3d.ai/fr/product-doc/studio/model-generation/multi-view-to-3d)
## Articles et références de travail

- [0xg4tsby • article long, copie consultée](https://teapawt.org/0xg4tsby/article/2131856636486504915)
- [Dépôt cité dans l’article](https://github.com/petergpt/cpp-3d-styles)
- [Y0urDumble • article, copie consultée](https://teapawt.net/Y0urDumble/article/2132163749146476565)
Application proposée à Mira. Séparer la fiche stable du personnage des essais variables. Garder le protocole de caméra et les mesures dans des fichiers. Pour chaque revue, transmettre d’abord la décision à prendre et deux ou trois images comparables. Évaluer une courte action représentative avant de financer un rig complet. Aucune économie de tokens n’est chiffrée ici.

## Index des posts fournis par Louis

Les liens ci-dessous conservent les pistes d’origine. Hors vidéos fournies et deux articles ci-dessus, le contenu des posts et des réponses reste à vérifier. Les annonces sur le modèle d’IA utilisé ne sont pas des preuves du procédé.

- [gamemangaanime](https://x.com/gamemangaanime/status/2134770008698044802)
- [LidaMidorin](https://x.com/LidaMidorin/status/2134434114975715684)
- [nuvolore • contre-exemple de rendu](https://x.com/nuvolore/status/2134476762075758825)
- [JDespera](https://x.com/JDespera/status/2134518534457983286)
- [grok](https://x.com/grok/status/2134451608515711432)
- [gamemangaanime](https://x.com/gamemangaanime/status/2134377074458816803)
- [nabe_ai_dev_pt](https://x.com/nabe_ai_dev_pt/status/2134499594671366246)
- [Eris_Create_Lab • piste Grok](https://x.com/Eris_Create_Lab/status/2131225609489793165)
- [mothware_](https://x.com/mothware_/status/2133778910630314327)
- [ryanflorence](https://x.com/ryanflorence/status/2133958599965909104)
- [Y0urDumble • article](https://x.com/Y0urDumble/status/2132163749146476565)
- [dzug246751301](https://x.com/dzug246751301/status/2133389668284809320)
- [0xg4tsby • article long](https://x.com/0xg4tsby/status/2131856636486504915)
- [manaimovie • référence intermédiaire](https://x.com/manaimovie/status/2132791365281120381)
# Demande de revue pour Opus

## Texte à transmettre avec le dossier

Tu interviens comme regard extérieur sur Mira, personnage adulte destiné à un moteur de jeu personnel. La planche en bikini-armure définit le design. La V12 en tenue d’étude sert à juger les formes. L’objectif à court terme est une silhouette anime convaincante, lisible en rotation, puis un modèle habillé proche de 25 000 triangles.

Commence par les pages 1, 3, 8 et 9. Donne ton diagnostic visuel indépendant avant d’accepter les hypothèses du dossier. Pour chaque critique, indique la vue, un repère reproductible et le niveau de confiance. Distingue l’effet de la pose, du vêtement, de la perspective et de la géométrie.

1. Le bassin V12 est-il encore trop large ou le contraste vient-il du tronc, de l’écart des jambes ou de la ceinture ? Le profil reste-t-il naturel ? Donne deux arguments qui pourraient contredire ton avis.

2. Quels sont les trois écarts qui nuisent le plus à la ressemblance ? Pour chacun, propose une correction locale, sa plage et un test de rejet. Signale les mesures qu’une vue de profil dessinée devrait lever.

3. Examine les risques de déformation aux épaules, hanches et genoux. Entre retopologie de la V12, adaptation des principes BodySlide et essai Tripo, quelle expérience apporte le plus d’information pour le moins de travail ? Précise ce qui nécessite le fichier source.

4. Termine par une seule recommandation pour la prochaine itération. Donne un tableau court avec observation, preuve, action et critère de validation. N’engage aucune reconstruction et n’envoie rien à un service externe.

## Si une inspection de fichiers est nécessaire

Le ZIP contient art/ avec les dessins, références et captures, modeles/ avec les .blend V10–V12 et les GLB V9 et V12, mesures/ avec le CSV et son script, code/ avec les extraits historiques V9 à V12 avant sauvegarde. Ces extraits servent à lire les formules. Le MP4 court est inclus. La longue vidéo est référencée page 7.

Depuis le répertoire décompressé, la commande suivante recalcule sections.csv en ouvrant successivement les trois fichiers Blender. Elle ne réenregistre aucun modèle.

`blender -b -t 4 --python-exit-code 1 -P mesures/coupes.py`

*La version Markdown de l’archive utilise des chemins relatifs. Les nouveaux posts et commentaires pourront être ajoutés au registre des sources avec leur date et leur degré de vérification.*


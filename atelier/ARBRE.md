# Arbre de décision de l'atelier

Fichier fabriqué par `python3 outils/arbre.py` à partir de `atelier/arbre.json`. Ne pas le modifier à la main.

Légende : ✔ choisie · ? candidate · … à essayer · ✘ échouée · ⛔ interdite

## Reprendre le travail

- `python3 outils/arbre.py --ouvrir tete` · Protéger la V21. Comparer les expressions dans plusieurs poses et contrôler la visibilité des yeux.
- `python3 outils/arbre.py --ouvrir corps` · Le corps V16 est repris dans V21. Relever les profondeurs de profil et préserver la face avant de reprendre la tenue.
- `python3 outils/arbre.py --ouvrir cheveux` · Comparer I à la référence 42 et au profil annoté 47. Suivre la longue mèche orange. Préserver la boucle sous le pan et le dégagement des yeux.

## Branches Git

- `main` · V21 de référence, inchangée.
- `astra/frange-bezier` · Travail actif. Base E, études de matière F et G.
- `astra/frange-flux` · Archive historique des essais 5 à 13. Absente des branches distantes observées. La scène 12 est restaurée ici.
- `opus/hierarchie-cheveux` · Lecture au commit fe020c2. Impasse pour la forme de l’essai 17. Conserver la recette de largeur, les passes et le catalogue. Le garde Odin reste sur sa branche.

## Essais à écarter

- `cheveux-arriere-14` · Surface unique à sillons refusée. Garder la cible de volume invisible.
- `cheveux-coiffure-16` · Couverture incomplète et mèches en amande.
- `cheveux-calotte-17` · Départ commun, fronts dentelés, queue décalée. Corriger le profil partagé ne suffit pas.

## Règles

- **generale retour** : Une branche est déclarée échouée quand le même contrôle échoue après trois corrections de nature différente, ou quand Louis la refuse. On remonte alors au noeud parent, on note la raison dans essais.jsonl et on prend la branche candidate suivante. Si toutes les branches d'un noeud ont échoué, on remonte d'un noeud de plus.
- **qui tranche** : Louis tranche les noeuds ouverts et les arbitrages artistiques. Un agent propose, mesure et corrige ; il ne modifie ni les contrôles ni leurs seuils (voir controles.verrouillage).
- **silhouette ne suffit pas** : Une forme qui colle aux dessins peut être construite de travers (leçon de la coque et de Conxel). Chaque branche doit passer un contrôle de structure, pas seulement de silhouette.
- **references generees** : Une vue générée par IA est une supposition. Elle aide à deviner un volume, elle ne fait jamais foi contre le dessin choisi. Une seule vue générée à la fois, la face d'abord.

## Vue d'ensemble

```
objet
  ✔ personnage -> entree
  … decor
    entree
      ✔ dessins -> vues
      ? sculpture -> retopologie
      ✔ dessins_et_genere -> vues
      … texte -> vues
        vues
          ✔ vues_dessinees -> matiere
          ? demander_vue -> matiere
          … cartes_normales -> matiere
          ✘ vues_generees
            matiere  [OUVERT]
              ✔ maillage -> parties
              ? maillage_et_implicite -> parties
              ? implicite_et_particules -> parties
                parties
                  ✔ ordre_mira -> tete
                    tete
                      ✔ anneaux -> corps
                      ? face_puis_profil
                      ? genere_puis_retopo
                        corps
                          ✔ anneaux_corps -> cheveux
                          … base_adaptee
                          ? retopo_tripo
                            cheveux  [OUVERT]
                              ✘ coque
                              ? sous_couche_et_rubans
                              ? guides_et_sections
                              ? implicite
                              ? genere
        retopologie  [OUVERT]
          … anneaux_projetes
          … outil_auto
```

## Noeuds

### objet : Que modélise-t-on ? (tranché)

- ✔ **Un personnage**
- … **Un bâtiment, une ville, un objet**
  - Note : Voulu par Louis pour plus tard. Branche à ouvrir quand Mira sera finie.

### entree : Que fournit l'artiste ? (tranché)

Vient de : `objet`

- ✔ **Des dessins 2D (une ou plusieurs vues)**
  - Note : Cas de Mira.
- ? **Une sculpture 3D (ZBrush, Blender…)**
  - Note : Le cas « rotoscopie » de Louis : l'artiste sculpte, l'outil refait un maillage propre.
- ✔ **Des dessins et un modèle généré (Tripo)**
  - Note : Le modèle généré sert de référence de volume, jamais de pièce de Mira (DECISIONS.md).
- … **Une description écrite seulement** — opérateurs : generer_vues
  - Note : Il faut d'abord produire des dessins, que l'artiste valide.

### vues : Les vues suffisent-elles pour connaître le volume ? (tranché)

Vient de : `entree`

- ✔ **Face, profil, dos et trois quarts dessinés** — opérateurs : releve_masques, recalage_similitude — contrôles : trois_quarts
- ? **L'agent demande la vue qui lui manque**
  - Note : saruda_ken : Claude a demandé une vue 30° vers le bas et la bouche ouverte de face et de profil. Une demande précise vaut mieux que dix vues générées.
- … **Carte de normales et de profondeur de la face** — opérateurs : integration_normales
  - Note : Normales et profondeur générées proposent un relief à vérifier. Les passes issues de notre propre modèle en décrivent les surfaces visibles.
- ✘ **Toutes les vues générées d'un coup**
  - Pourquoi échouée : Les vues générées se contredisent entre elles (oreilles, mèches qui changent de couche). saruda_ken et character-3d le constatent aussi.

### matiere : De quoi est faite la forme (sa représentation) ? (**OUVERT**)

Vient de : `vues`

> Attend : Louis a répondu le 25 décembre : Mira était humaine, un slime l'a dévorée ; sa conscience a survécu et a pris le dessus, mais le slime tente de reprendre le contrôle. Reste à trancher quelle représentation sert ce récit, et à quel coût.

- ✔ **Un maillage seul**
  - Note : Ce qui existe aujourd'hui (V21). Reste valable pour le rendu dans tous les cas.
- ? **Un maillage, plus des volumes implicites (SDF, métaballes) pour les effets liquides** — opérateurs : sdf_union_douce, metaballes, extraction_surface
- ? **Des volumes et des particules qui reviennent vers une forme désirée** — opérateurs : metaballes, rappel_forme
  - Note : Plus coûteux. Dépend directement de la réponse de Louis.

### parties : Dans quel ordre construire les parties ? (tranché)

Vient de : `matiere`

- ✔ **Tête nue, corps, cheveux, tenue, accessoires**
  - Note : Tête nue avant les cheveux (DECISIONS.md). saruda_ken fait pareil : tête chauve d'abord, face puis profil.

### tete : Comment construire la tête nue ? (tranché)

Vient de : `parties`

- ✔ **Anneaux mesurés sur les vues, oreille et œil à part** — opérateurs : anneaux, releve_masques, recalage_similitude — contrôles : trois_quarts, regard_applique
  - Essais : tete-V17 (echec), tete-V18 (garde), tete-V19 (partiel), tete-V20 (partiel), tete-V21 (garde)
- ? **Face seule d'abord, profil ensuite, références demandées par l'agent** — opérateurs : anneaux, integration_normales
  - Note : Méthode saruda_ken. Proche de la nôtre ; ce qui manque chez nous : cartes de normales et demande de vues.
- ? **Générer une tête par IA puis refaire le maillage** — opérateurs : triposg, retopologie
  - Note : Tête générée trop molle dans les fichiers Tripo (mesures). À réessayer seulement comme référence de volume.

### corps : Comment construire le corps ? (tranché)

Vient de : `tete`

- ✔ **Anneaux depuis les planches du corps** — opérateurs : anneaux — contrôles : trois_quarts
  - Note : Profil à refaire (DECISIONS.md, à trancher).
  - Essais : corps-V13 (partiel), corps-V15 (partiel), corps-V16 (garde)
- … **Partir d'un corps de base libre et l'ajuster** — opérateurs : recalage_similitude
  - Note : asuka-create : corps procédural CC0 en quadrilatères, 16 réglages, sans tête ni squelette. character-3d choisit aussi une base avant de sculpter.
- ? **Refaire le maillage du corps Tripo** — opérateurs : retopologie
  - Note : Le corps Tripo est jugé très bien fait par Louis.

### cheveux : Comment construire les cheveux ? (**OUVERT**)

Vient de : `corps`

> Attend : Conserver E comme base. Comparer les matières F et G. Reste à corriger les sections au sommet et la cadence des pointes de nuque.

- ✘ **Coque mesurée sur les quatre vues** — opérateurs : releve_masques, recalage_similitude — contrôles : silhouette_visible
  - Pourquoi échouée : Colle aux silhouettes (0 défaut) mais ne contient aucune mèche : impossible à animer ou à soulever. Construite par réflexe sur la méthode de la tête, sans étudier les références. Le relevé, le recalage et le contrôle sont gardés comme instruments. Depuis le 25 décembre, sa construction sert d'opérateur volume_cible (invisible).
  - Essais : cheveux-casque (echec), cheveux-champignon (echec), cheveux-coque-1 (partiel), cheveux-coque-2 (echec), cheveux-arriere-14 (echec)
- ? **Couche fine sur le crâne, mèches plaquées dessous, mèches qui remplissent le volume dessus** — opérateurs : volume_cible, rubans_bezier — contrôles : decomposition, meche_soulevee, silhouette_visible
  - Note : Sorin : 26 mèches plaquées dessous, 28 mèches-rubans dessus, aucune coque. Louis (25 décembre) : la coque ne doit plus exister comme pièce ; elle donne seulement le volume à couvrir, rempli par les mèches, sur une couche fine.
  - Essais : cheveux-meches-1 (partiel), cheveux-meches-2 (partiel), cheveux-meches-3 (partiel), cheveux-flux-5 (partiel), cheveux-encre-6 (partiel), cheveux-raie-7 (partiel), cheveux-avant-8 (partiel), cheveux-tempe-9 (partiel), cheveux-traits-10 (partiel), cheveux-virgule-11 (partiel), cheveux-dessous-12 (partiel), cheveux-plis-13 (partiel), cheveux-coiffure-16 (partiel), cheveux-calotte-17 (partiel), frange-astra-a (partiel), frange-astra-b (partiel), frange-astra-c (partiel), frange-astra-d (partiel), frange-astra-e (partiel), frange-astra-f (partiel), frange-astra-g (partiel), frange-astra-h (partiel), frange-astra-i (partiel)
- ? **Courbes guides avec largeur, épaisseur et torsion par point** — opérateurs : rubans_bezier — contrôles : decomposition, meche_soulevee, bords_partages
  - Note : Manaimovie : queue de 14 points guides, 159 sections. character-3d : deux bords de Bézier et une ligne de bombé, classer chaque bord en contact, recouvrement ou fente. Astra : guides A, B, C relevés sur la frange.
  - Essais : cheveux-meche-a3-15 (partiel)
- ? **Métaballes ou SDF pour une chevelure liquide** — opérateurs : rubans_bezier, sdf_union_douce, extraction_surface — contrôles : meche_soulevee
  - Note : Dépend de la nature de Mira. Peut se combiner avec les guides (les métaballes suivent les courbes).
  - Essais : cheveux-fondus-4 (partiel)
- ? **Générer puis refaire le maillage** — opérateurs : triposg, retopologie
  - Note : Les générateurs sortent une surface fermée sans mèches séparées : même défaut que la coque. Utile pour le volume d'ensemble seulement.

### retopologie : Comment refaire un maillage propre à partir d'une sculpture ou d'un modèle généré ? (**OUVERT**)

Vient de : `entree`

- … **Poser nos anneaux et les projeter sur la sculpture** — opérateurs : anneaux, projection_surface
  - Note : Réutilise ce qui marche pour la tête. Les anneaux suivent les articulations (Sorin, topologie en boucles).
- … **Un outil de retopologie automatique en quadrilatères** — opérateurs : retopologie
  - Note : Outils libres à étudier, licences à vérifier avant tout usage.

## Opérateurs

| Nom | Ce qu'il fait | État |
|---|---|---|
| releve_masques | Sépare peau, cheveux, fond par couleur sur chaque dessin. | existe |
| recalage_similitude | Aligne deux images ou un modèle et un dessin par moindres carrés sur des repères. | existe |
| anneaux | Construit une forme par anneaux de sections mesurées, reliés en quadrilatères. | existe |
| rubans_bezier | Une mèche = une courbe de Bézier ; par point : largeur, épaisseur, torsion ; section bombée 4u(1-u). | existe (premier essai) |
| integration_normales | Retrouve une profondeur à partir d'une carte de normales (intégration de gradient, par exemple Frankot-Chellappa par transformée de Fourier). | a_ecrire |
| metaballes | Champ F(p) = somme des contributions de boules ; la surface est F = seuil. | essai Astra |
| sdf_union_douce | Distance signée à chaque forme ; union douce pour les fusions liquides. | premier essai (modele/scripts/cheveux_fondus.py) |
| extraction_surface | Transforme un champ (SDF, métaballes) en maillage : marching cubes, grille grossière puis affinée seulement près de la surface. | existe |
| simplification | Réduit le nombre de faces en fusionnant des arêtes au moindre coût (quadriques de Garland et Heckbert). | a_ecrire |
| projection_surface | Projette des sommets sur la surface la plus proche. | a_ecrire |
| rappel_forme | Ressort amorti F = k(x_cible - x) - c v vers la forme désirée ; volume conservé. | a_ecrire |
| retopologie | Refait un maillage en quadrilatères qui suit les formes. | a_etudier |
| generer_vues | Produit des dessins de référence à partir d'un texte ou d'une vue. | hors outil, à valider par l'artiste |
| triposg | Image vers forme 3D (SDF puis marching cubes). MIT (code et poids) ; enlever le détourage RMBG-1.4 (non commercial) et le décodeur FlashVDM (licence Hunyuan, exclut l'UE). | a_tester |
| hunyuan3d | Image vers forme 3D et texture. Interdit en France : le territoire de la licence exclut l'UE, le Royaume-Uni et la Corée du Sud. | interdit |
| volume_cible | Volume que les cheveux doivent remplir, mesuré sur les quatre vues (l'ancienne coque). Jamais montré : il guide les mèches. | existe |

## Contrôles

| Nom | Ce qu'il fait | État |
|---|---|---|
| verrouillage | Les contrôles, leurs seuils et les zones excusées vivent dans des fichiers que l'agent ne modifie pas. Toute exception passe par atelier/ARBITRAGES.md, rempli par Louis. | a_faire |
| silhouette_visible | Compare ce qui se voit du modèle aux dessins, vue par vue : en trop, non couvert. | existe ; visibilité pixel par pixel depuis le 25 décembre |
| tampon_profondeur | Visibilité exacte pixel par pixel (rayon par pixel ou tampon de profondeur). | existe (cheveux_controle.py, rendu_visible, 25 décembre) |
| regard_applique | Applique poids(angle) du regard avant tout rendu de contrôle. | a_faire |
| trois_quarts | Toujours juger au trois quarts, pas seulement face et profil. | regle |
| decomposition | Cacher une couche : ce qui doit être dessous doit encore être là, ce qui doit disparaître doit disparaître. | a_faire |
| meche_soulevee | Soulever la mèche B : on ne doit voir ni trou, ni intérieur vide, ni crâne nu inattendu. | premier essai (cheveux_meches.py, pose B_souleve), jugé à l'œil |
| bords_partages | Chaque paire de bords voisins est classée contact, recouvrement ou fente, et vérifiée en 3D. | a_faire |
| vues_sans_dessin | Rendre les angles sans dessin et chercher racines décollées, pénétrations, intérieurs visibles. | existe |
| modeles_fautifs | Collection de modèles volontairement fautifs : chaque contrôle doit trouver son défaut, et rien sur le témoin sain. | a_faire |
| largeur_produite | Compare la largeur maximale demandée par le guide à celle réellement portée par la géométrie exportée. | existe ; recette passée le 27 décembre (atelier/garde/RECETTE.md) : refuse le profil partagé, accepte la construction correcte, et refuse de conclure sans pièce mesurable |

## Journal des essais

| Essai | Branche | Résultat | Avis de Louis | Leçon |
|---|---|---|---|---|
| corps-V13 | corps/anneaux_corps | partiel | yeux trop ronds, tête triangulaire, mains à revoir | Partir des proportions du dessin, pas d'un modèle existant. |
| corps-V15 | corps/anneaux_corps | partiel | face sympa, profil à refaire | La face tracée au pixel ne garantit pas le profil. |
| corps-V16 | corps/anneaux_corps | garde | corps gardé | Coudes, genoux, pli fessier : anneaux resserrés aux articulations. |
| tete-V17 | tete/anneaux | echec | pas terrible | Déclarée réussie sur des chiffres : toujours regarder le trois quarts. |
| tete-V18 | tete/anneaux | garde | volume validé | Anneaux inclinés qui suivent le visage. |
| tete-V19 | tete/anneaux | partiel | nettement mieux, cou tordu | Oreille et œil construits à part, puis fondus. |
| tete-V20 | tete/anneaux | partiel | œil pas ça, tête à affiner | Mesurer sans le contour noir ; tout l'œil change avec l'angle (étude d'Astra). |
| tete-V21 | tete/anneaux | garde | le jour et la nuit | Regard piloté par l'angle de vue (poids.py). |
| cheveux-casque | cheveux/coque | echec | casque | Démarré sans mesure ni savoir-faire écrit. |
| cheveux-champignon | cheveux/coque | echec | champignon | Valeurs inventées au lieu de mesurées. |
| cheveux-coque-1 | cheveux/coque | partiel | dos trop large, arrière en mur, encoche d'oreille, bord droit au-dessus de la barrette | Fiche P29 de Mira-reference. |
| cheveux-coque-2 | cheveux/coque | echec | la coque est une connerie, travailler par groupes de mèches | 0 défaut de silhouette, structure fausse : la silhouette ne prouve pas la construction. Étudier les références avant de choisir une méthode. |
| cheveux-meches-1 | cheveux/sous_couche_et_rubans | partiel | en attente | Coque gardée comme sous-couche, frange en 7 rubans relevés de face. Mèche B soulevée : rien de troué dessous. Frange couverte : 48 % de face, 25 % de profil, 33 % au trois quarts (contrôle). Le profil met la frange 50 px devant le visage, le trois quarts la veut plaquée : contradiction du dessin, à arbitrer par Louis. |
| cheveux-meches-2 | cheveux/sous_couche_et_rubans | partiel | en attente | Idée de Louis : plus de coque visible ; elle ne donne que le volume à remplir. Couche fine sur le crâne, 26 mèches plaquées, 28 mèches dont le dessus touche le volume, frange par-dessus : 61 rubans. Silhouette proche de la coque (en trop 3 à 8 %, non couvert 10 à 16 %) mais faite de mèches. Trois corrections dans l'essai : anneau coupé à la couronne (mèches parties du sommet), boudins (épaisseur limitée), fente devant (mèches courtes sur la couronne). |
| cheveux-meches-3 | cheveux/sous_couche_et_rubans | partiel | trois quarts fait foi ; « c'est une question de volume » | Volume du profil essayé sur les rubans de la frange (milieu gonflé, pointes ramenées). Au trois quarts : plaquées 33 % couvert et 7 % en trop ; toutes gonflées 27 % et 21 % (ailes) ; centre seul 27 % et 8 % (auvent qui flotte). Le volume du profil n'est pas celui de quelques rubans : c'est une épaisseur à remplir de plusieurs couches de mèches. Contrôle réparé : tampon de profondeur par pixel (la peau perçait en pointillés avec le peintre). |
| cheveux-fondus-4 | cheveux/implicite | partiel | en attente ; question de Louis : les métaballes rendraient-elles la modélisation plus facile ? | Les 61 guides de l'essai 3 fondus en un volume (distance à un ruban aplati, union douce k = 1,2 px, extraction grossier puis fin). La frange ne paraît plus posée par-dessus. Silhouette voisine des rubans. Coût : 5 min 30 et un million de triangles, à retopologiser. Ne corrige pas la coupe au trois quarts : ce sont les chemins des guides qui sont faux (méridiens réguliers), pas la façon de faire la matière. Défaut corrigé en route : perles empilées (une distance par mèche, bouts arrondis). |
| cheveux-flux-5 | cheveux/sous_couche_et_rubans | partiel | Mieux, mais la coupe évoque encore la PS2 ou une coiffure inachevée. | À −38°, soulever B laisse le jaune de l’iris droit entièrement caché. Masquer Lame en dégage 166 points sur 350, puis masquer aussi Diagonale en dégage 349. Corriger les deux guides ensemble. À +38°, la fusion de quatre guides ne répare pas le tracé. Profil trop vide. |
| cheveux-encre-6 | cheveux/sous_couche_et_rubans | partiel | Le shader apporte beaucoup. Ensemble satisfaisant, accumulation locale autour de la raie. Voir le croquis 17. | Le reflet relie plusieurs mèches à +38°. De profil la pointe reste isolée, à −38° l’iris reste masqué et de dos les pointes restent régulières. Revoir les trajectoires de Lame et Diagonale. |
| cheveux-raie-7 | cheveux/sous_couche_et_rubans | partiel | Garder la richesse de la frange et de l’arrière. Corriger l’arche, les départs superposés et le plat de la tempe. Voir les images 20 et 21. | Décaler les départs de sept guides réduit la sous-couche visible de face, de 1 099 à 424 points. Le profil dépasse davantage le dessin et la tempe reste anguleuse. La longueur des cheveux détachés est une hypothèse. |
| cheveux-avant-8 | cheveux/sous_couche_et_rubans | partiel | Pointe en forme de corne et bosse au-dessus. Suivre la même mèche depuis la barrette, en laisser une petite partie sur la joue et balayer le reste vers l’arrière. | À +38°, faire passer Lame devant le carré atténue le départ abrupt. Le profil dépasse encore la référence et les mèches de la tempe restent trop parallèles. La raie présente un décroché. |
| cheveux-tempe-9 | cheveux/sous_couche_et_rubans | partiel | Louis apprécie la douceur de la planche et le naturel des mèches encrées. Le milieu est trop fouillis. Impression PS2 sur le rendu, ensuite nuancée. Voir les images 26 à 28. | Une même racine pour la joue et le retour arrière supprime la pointe rapportée. Reculer le pan du carré évite qu’il coupe la séparation. Brise possible sans os avec des clés de forme. Le pan supérieur reste lisse et la raie heurtée. |
| cheveux-traits-10 | cheveux/sous_couche_et_rubans | partiel | Louis aime le compromis. Il demande le profil et souhaite reprendre la mèche de la capture 29. | Le trait Freestyle sur chaque silhouette interne renforce les recouvrements. Réduire les traits secondaires et garder les pointes séparées clarifie le centre. La marche à la raie et la pointe devant le nez subsistent. |
| cheveux-virgule-11 | cheveux/sous_couche_et_rubans | partiel | Louis précise que la boucle passe sous le pan qui file en arrière. La bifurcation de l’essai 11 ne restitue pas cette superposition. | Le coude plus près de l’oreille dégage le cil. Le retour presque horizontal vers la joue rapproche le profil de la capture 29. Carre_01 apparaît à la racine en lumière douce et le trois-quarts dépasse un peu plus le dessin. |
| cheveux-dessous-12 | cheveux/sous_couche_et_rubans | partiel | Louis trouve l’essai 12 meilleur que le 11. La planche 33 reste une piste de repli pour l’ensemble de la coupe. | Deux volumes permettent de masquer le départ de C sous D et de le découvrir en soulevant D. Le recul de Carre_01 retire la bosse. Des intersections internes avec le carré persistent. |
| cheveux-plis-13 | cheveux/sous_couche_et_rubans | partiel | en attente | La sous-couche reste visible devant et derrière l’oreille. Des plis peints suggèrent le mouvement intérieur, mais la pointe derrière le lobe demanderait du relief. |
| cheveux-arriere-14 | cheveux/coque | echec | refuse : « je ne pige rien », « ca ne correspond pas a l'image de reference » | Masse arrière en UNE nappe creusée de six sillons, réponse à la crainte de Louis : ni un bloc (pas déformable, cache-misère) ni six mèches séparées (boudin). Bords voisins en contact, profil de sillon 4u(1-u) de character-3d. Trois erreurs corrigées en route, chacune vue sur la planche et pas dans les chiffres : épaisseur supposée à 12 px alors que la masse déborde du crâne de 50 px sur les côtés, d'où le passage à l'enveloppe mesurée de cheveux_coque.cibles() ; départ pris à l'attache alors que la masse monte 25 px plus haut ; sillons interpolés en racine carrée, qui sortaient en bandes diagonales au travers de la nuque au lieu de descendre verticalement. Contrôle de dos : 1,9 % en trop, 10,9 % du dessin non couvert, dont la queue et les mèches de côté qui sont d'autres pièces. Reste faux : la zone de mi-hauteur où les sillons s'écartent est chahutée, et le bord avant est une coupe nette en attendant les pièces voisines. |
| cheveux-meche-a3-15 | cheveux/guides_et_sections | partiel | en attente | Une seule mèche, A3, construite avec l'opérateur rubans_bezier écrit le 25 décembre et jamais utilisé jusqu'ici : section bombée devant et presque plate derrière, largeur et épaisseur par station, pointe refermée en un seul sommet. 277 sommets et 276 faces, du même ordre que les 20 mèches à 6 542 triangles du fil Bézier. Deux erreurs de méthode corrigées en route. D'abord le croisement face x profil, repris de cheveux_coque.cibles() : il marche pour une ENVELOPPE, où les deux vues décrivent le même bord, mais pas pour une MÈCHE, où la face montre son bord latéral et le profil son bord avant — la mèche sortait courte et décalée de cent pixels. La face fait donc foi et la profondeur vient du crâne. Ensuite l'orientation : plaquée radialement, la mèche présentait sa tranche à la caméra de face et se lisait comme un fil ; son côté large bascule maintenant vers l'avant en u². Contrôle, mèche seule : 5,4 % en trop de face, 11,5 % au trois-quarts. Le profil dessiné est le profil gauche et A3 est du côté droit de Mira : le contrôle ignorant l'occlusion y donnait 47 % qui ne voulaient rien dire, la vue est écartée. Reste faux : la passe de normales montre la mèche comme un aplat, elle manque de galbe ; la largeur mesurée la rend discrète de face ; et elle n'est jugeable qu'entourée de ses voisines. |
| cheveux-coiffure-16 | cheveux/sous_couche_et_rubans | partiel | Refusé comme direction visuelle. Conserver les diagnostics. | Premiere coiffure entiere : couche fine invisible plaquee sur le crane, 14 meches arriere (les 6 arcs de Louis plus 8 intercalaires) et 7 pieces avant, 21 meches pour 4809 sommets — l'ordre de grandeur du fil Bezier. Methode : fixer cinq valeurs une fois (21 meches, section en croissant a dos plat, largeur = place mesuree x occupation, epaisseur 0,34 x largeur, pointe a zero) au lieu de corriger en demandant « plus fin », ce qui est l'echec des essais 5 a 13. Trois corrections en route, chacune vue sur la planche : la couche partait du sommet des CHEVEUX (455) et non du crane (488), d'ou un cylindre qui depassait sur les sept vues ; puis les meches posees sur l'enveloppe mesuree jaillissaient en antennes, parce que cette enveloppe borne toute la coiffure, queue et frange comprises, et s'evase bien plus bas que le crane ; l'epaisseur est donc plafonnee a 20 px. Reste faux : le volume est encore trop proche du crane par rapport au dessin, quelques meches se detachent en desordre sur les cotes, la racine depasse au sommet, et le bord bas ne descend pas assez sur la nuque. |
| cheveux-calotte-17 | cheveux/sous_couche_et_rubans | partiel | en attente | Premiere coiffure qui couvre toute la tete. 43 meches posees PAR BLENDER (courbe de Bezier, profil de chanfrein en croissant, profil d'effilement) a partir de guides passes en JSON, 52 976 sommets. Trois causes trouvees en regardant enfin les maillages de reference, que personne n'avait zoomes. (1) Les legendes de la video Sorin, en anglais a l'ecran, donnent la methode et n'avaient jamais ete lues : « under layer combed flat over the whole scalp », « large crescents that start at the parting », « thinner strands show between the tips », « every strand is one smooth ribbon ». (2) Je bornais chaque meche a la MOITIE de l'ecart a sa voisine, en traitant le recouvrement comme un defaut : d'ou 6 mm de demi-largeur a la racine, des meches en amande, et le crane visible entre elles — les « trous » de Louis. Des meches se recouvrent comme des tuiles, c'est le principe. (3) La vue de dessus du maillage de topologie-8-vues montre un epi d'ou les meches rayonnent sur 360 degres ; les miennes ne garnissaient que la moitie arriere, de 92 a 268 degres, et le dessus restait nu. Reste faux : un zigzag de pointes au niveau des sourcils, un aspect herisse sur le dessus, et la frange ne se distingue pas de la calotte. |
| frange-astra-a | cheveux/sous_couche_et_rubans | partiel | Plus propre. Racines en pointe et grand front de profil. | Trois rubans indépendants, 211 points jaunes sur 343 visibles à −38°. La racine de 0,78 mm donne une arche au départ. |
| frange-astra-b | cheveux/sous_couche_et_rubans | partiel | En attente | Trois départs larges et deux mèches sous la frange réduisent le vide de profil. Raccord trop rectiligne à la raie et jours entre les pans. |
| frange-astra-c | cheveux/sous_couche_et_rubans | partiel | En attente | Le relief du 25K suggère de relever le milieu de A2. La grande fente à +38° se réduit. Deux jours restent de profil. A2 rencontre encore la sous-couche. |
| frange-astra-d | cheveux/sous_couche_et_rubans | partiel | En attente | Le dos de A3 et le retour intérieur de Voile ferment les ouvertures de profil à 90°. Une fente persiste à 80°. Les rayons entourés doivent être distingués du fond ouvert sur le bord. |
| frange-astra-e | cheveux/sous_couche_et_rubans | partiel | « le jour et la nuit ». Très nette amélioration, finition et lisibilité des mèches encore à travailler. | La raie décentrée couvre le disque de sous-couche. Queue et barrette sont posées à gauche. Les contacts entre les pièces et la régularité de la nuque restent à revoir. |
| frange-astra-f | cheveux/sous_couche_et_rubans | partiel | Gain incertain, les mèches paraissent encore cylindriques. Queue appréciée. | À maillage constant, les ombres de proximité révèlent les superpositions et le galbe trop régulier des pans du sommet. Garder E comme témoin. |
| frange-astra-g | cheveux/sous_couche_et_rubans | partiel | Louis relève la succession de boudins autour de la raie sur le filaire et demande la continuité avec les pans du dessous. | La lumière commune réduit l’effet de tube des 39 pièces traitées. Le sommet reste festonné et la nuque régulière. Garder la queue et contrôler les sections sous ombrage neutre. |
| frange-astra-h | cheveux/sous_couche_et_rubans | partiel | Mieux, mais la raie paraît déplacée et les petits pans ressemblent à des tuiles. | Courber les dix rubans sur le même volume réduit les creux du sommet. Conserver leurs racines larges. Les limites des pans restent visibles en plongée et la nuque reste régulière. |
| frange-astra-i | cheveux/sous_couche_et_rubans | partiel | À voir | Retirer les dix pans seuls expose la sous-couche. Refaire les départs sur les vingt longueurs suffit à couvrir la fenêtre centrale. La raie visible se limite à l’avant du sommet. |

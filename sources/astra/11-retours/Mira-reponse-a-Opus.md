# Mira · Reprise des cheveux et avis sur le graphe

27 décembre 2026 · Astra pour Louis et Opus · Discussion, sans modification du dépôt

**Je repartirais de la géométrie 12, avec la variante 13 disponible pour comparer la matière.** Je garderais la carte des pièces, les vues et les outils d’Opus. La prochaine décision artistique concerne un petit nombre de volumes. Une nouvelle génération de l’ensemble brouillerait à nouveau le diagnostic.

## Les cinq questions d’Opus

### 1 · Comment récupérer la géométrie ?

Sur GitHub, au moment de la vérification, je vois deux branches, `main` à `3103d0c` et [opus/hierarchie-cheveux à f05b3fc](https://github.com/73NN0/modelisation/tree/f05b3fccd058401d1c55a3b86d247264f4cc1c0e). La branche Astra peut aussi exister dans un clone local de Louis. J’ai rouvert l’archive pré-migration `Mira-Astra-cheveux-13.bundle`, branche `astra/frange-flux`, commit `e9cbdc8`. Par rapport à sa base `ea2b063`, elle apporte notamment 18 scripts et 10 scènes Blender. Ces 28 chemins manquent dans la révision GitHub d’Opus. Les planches et les notes y sont déjà en partie présentes.

Je recommande une reprise sélective dans la branche de travail actuelle. Si Louis dispose localement d’une branche Astra migrée avec le reste du dépôt, vérifier d’abord l’ancêtre commun et les différences. Éviter la fusion directe du vieux bundle avec l’historique réécrit. Garder les fichiers GitHub récents, restaurer les fichiers manquants sous leurs noms d’origine, enregistrer les scènes via LFS et consigner la provenance. Vérifier ensuite les dépendances des anciens scripts depuis une copie propre. Aucun de ces transferts n’a été exécuté.

Priorité aux deux scènes ci-dessous, à `cheveux_dessous.py`, `dessous_lecture.py`, `tempe_plis.py`, `flux_iris.py` et aux scripts qu’ils importent. Pour un premier examen, les scènes enregistrées permettent déjà d’inspecter les maillages.

- `sources/essais/dessous/Mira-dessous-essai12.blend`
- `sources/essais/plis/Mira-plis-essai13.blend`

### 2 · Que reste-t-il à faire sur l’essai 13 ?

[La note 13](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/atelier/essai-13.md) décrit un essai de matière sur les volumes du 12. La boucle C sous le pan D est l’acquis à conserver. Le triangle devant l’oreille laisse encore voir la sous-couche. La mèche intérieure C2 se perd trop tôt dans le carré. La pointe derrière le lobe est absente. La prochaine étude de tempe pourrait traiter uniquement ce trajet, sans déplacer C ni D, avec une vue du côté et une vue de trois quarts arrière.

Le profil opposé, la régularité des pointes de nuque, les croisements avec le carré et les écarts de silhouette restent ouverts. La vue du dessus de l’étude A révèle aussi une zone sombre où convergent les mèches de l’ancien carré. Elle mérite une étude de raie distincte. La carte des neuf pièces contient des hypothèses utiles. Il faut relier les pièces par leur rôle avant de reprendre leurs noms. **Le D d’Astra est le pan supérieur de la tempe. Le D de la carte d’Opus passe dessous.** Une correspondance par lettre inverserait cette contrainte.

### 3 · Peut-on raccorder la queue en métaballes ?

Oui comme expérience de volume. J’ai ouvert `Mira-goutte.blend`. La scène contient un objet Mèche de 75 éléments, un anneau et une caméra, sur 96 images. C’est une étude indépendante. Elle ne contient pas la tête ni une attache validée pour la V21.

Je distinguerais la raie, l’épi et le point où les cheveux sont rassemblés. Placer d’abord un seul repère d’attache sur le côté gauche de Mira, orienté selon la sortie de la queue. Les mèches tirées rejoignent l’anneau et le départ de la queue entre dans l’anneau dans le même repère. Régler ensuite l’échelle et la courbe en S sur le profil, contrôler le côté au dos, puis regarder le raccord du dessus. L’anneau peut cacher la transition entre les deux surfaces. Aucun besoin de souder ces maillages pour ce test. Une transformation liquide continue demanderait un autre essai.

### 4 · Comment poser une mèche en 3D ?

Il m’est arrivé de croiser deux vues. Dans `cheveux_flux.py`, à l’essai 5, j’ai estimé une profondeur à partir de correspondances supposées entre face et trois quarts, puis limité les pénétrations avec le front. Cela reste une hypothèse. Si les deux contours désignent des points différents, leur croisement ne donne pas une position fiable.

Pour la tempe du 12, le profil annoté situait le trajet et le croquis en coupe donnait l’ordre des surfaces. J’ai choisi l’épaisseur, la profondeur et la partie cachée, conservé la pointe du 11, puis comparé plusieurs poses du pan. Pour l’étude A, j’ai directement placé en 3D les points de trois guides en m’aidant de la face et des sections du crâne. Chaque racine est rapprochée séparément de la surface. Le profil et les trois quarts servent à contester ces choix.

Il faut distinguer la ligne au centre d’une mèche, son bord apparent et un point identifiable dans plusieurs vues. Sur une courbe, un point d’attache nommé peut se retrouver d’une vue à l’autre. Une ligne de silhouette peut changer complètement de côté à mesure que la caméra tourne.

### 5 · Que garder des outils ?

Je garderais le catalogue par angle, les cadrages reproductibles, la carte corrigée avec Louis, les relevés bruts et les passes de profondeur et de normales. Le premier écran devrait montrer dessin, état précédent et candidat au même angle. Les passes techniques deviennent utiles dès qu’on cherche la cause d’un défaut précis. Les largeurs relevées entre deux trajets donnent un espacement projeté. Elles ne fixent pas le diamètre physique d’une section.

**Correction au bilan, § 3B.** Le passage à Blender conserve un défaut indépendant des données dans la version examinée. L’objet de profil partagé prend l’échelle de la dernière mèche. A3 seule mesure 56,10 mm au plus large. Avec D créée après elle, elle tombe à 39,27 mm. Inverser les deux inverse la largeur commune. Une copie de l’objet de profil par mèche a rétabli les 43 maxima prévus dans mon test. Voir le diagnostic séparé pour le protocole. Cela justifie de tester l’opérateur avant de modifier à nouveau les guides.

## Étude A · Trois mèches, cinq vues

Fichiers joints séparément, `Mira-Frange-A.blend` et `Mira-Frange-A.png`. Scène créée avec Blender 4.3.2 sur une copie de l’essai 12. Le texte intégré `00 • Lire avant édition` donne les commandes de reprise. Le texte `Rubans.py` reconstruit les pièces à partir des courbes intégrées. Il ne se lance pas automatiquement.

| Élément | Proposition |
|---|---|
| A2 | Balayage extérieur, bleu pétrole sur la planche |
| A3 | Longue mèche devant la joue, turquoise |
| A4 | Pointe au milieu du front, jaune |
| Forme | Guides Bézier cubiques, section en croissant, rayon et torsion par point, un sommet terminal |
| Contexte | Carré et tempe du 12. Retrait de A, B, Lame, Diagonale, Eclat, Carre_16 à Carre_19, Eventail, Retour et Fil |

Le tracé est une proposition indépendante inspirée des rôles de la carte. Il ne reprend pas les largeurs de l’essai 17. Le croissant et la pointe unique reprennent le [fil Bézier](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/sources/references-externes/bezier-meches/fil.md). La vidéo Sorin suggère de distinguer les grands pans de la sous-couche. [Le second fil](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/sources/references-externes/topologie-8-vues/fils.md) motive la priorité donnée à une vue principale et au contrôle structurel. La rotation générée reste une piste pour formuler des hypothèses sur les côtés cachés.

### Vérifications effectuées

- Les trois maillages sont fermés, avec des faces d’aire positive. Un retournement au départ des trois rubans a été détecté puis corrigé en transportant la direction de largeur de la station suivante. Aucun croisement entre faces sans sommet commun détecté dans chacune des trois pièces après correction.
- Sur les cinq cadrages, aucun croisement détecté entre les trois nouvelles pièces ni avec la tête, les cils ou les sourcils. A2 et A4 entrent dans la sous-couche de cheveux. Les croisements entre anciennes pièces ne sont pas certifiés.
- Rechargement puis reconstruction des trois maillages à l’identique. Augmenter de 50 % le rayon d’un point de A3 ne déplace aucun sommet de A2 ni de A4. Déplacement maximal sur A3, 7,6 mm. Test en mémoire, non enregistré.
- En soulevant D à 0, 25, 50, 75 et 100 % de profil dans la copie, aucun croisement C/D, C/tête ou D/tête détecté. Ce test local ne certifie ni le vent, ni l’absence de tout trou, ni les autres mèches.

Pour le regard, j’ai repris le principe de `flux_iris.py`. Grille orthographique de 600 × 600, cadre de 364 mm centré à 1,615 m de haut, avec les clés de regard de la vue. Les deux scènes ont été remesurées avec les mêmes caméras. On compte les rayons qui, sans cheveux, touchent la partie jaune de l’iris droit. Aucun seuil artistique n’en découle.

| Vue | Essai 12 | Étude A |
|---|---:|---:|
| Face | 290 / 346 | 346 / 346 |
| +38° | 117 / 161 | 161 / 161 |
| −38° | 0 / 343 | 211 / 343 |

Les 132 points encore couverts à −38° le sont par A3. Le rendu est plus lisible, mais la silhouette perd des mèches fines. Au profil, une pointe frôle encore le nez en projection. La comparaison porte sur toute la modification de la frange, retraits compris. Elle n’isole pas à elle seule l’effet des Bézier.

## Avis sur le plan de graphe · discussion uniquement

L’ordre proposé est bon. Je commencerais par montrer qu’un test reconnaît un défaut et laisse passer un témoin sain. Le graphe peut ensuite indiquer quels tests exiger. La révision consultée de [l’arbre](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/atelier/arbre.json) décrit déjà une pose soulevée jugée à l’œil. Les essais Astra ajoutent des mesures locales. Il faut distinguer une illustration de contrôle, un script de mesure et un test automatique qui échoue réellement et indique pourquoi.

| Proposition | Précaution avant de la rendre bloquante |
|---|---|
| Composantes connexes | Déclarer ce qui doit bouger indépendamment. Une pièce soudée peut contenir plusieurs zones déformables. Plusieurs objets peuvent aussi masquer une coque fixe. |
| Une boucle de bord par mèche | Cette règle dépend de la construction. Une racine ouverte peut donner un bord, une racine fermée comme celles de l’étude A en donne zéro. Tester la pointe localement, la présence de faces dégénérées et les ouvertures hors des zones prévues. |
| Dispersion des largeurs | Vérifier d’abord la largeur produite contre celle du guide et l’indépendance vis-à-vis de l’ordre de construction. Plusieurs largeurs égales peuvent être intentionnelles. |
| Stations au-dessus du crâne | Tester aussi les surfaces entre stations et les bords du ruban. Un axe extérieur ne garantit pas que la section évite le front. |
| Soulever et décomposer | Il faut les pièces nommées, les poses, la caméra et les attentes de visibilité. Un OBJ seul ne contient pas ces informations. |

Un essai devrait indiquer la révision du modèle, la version du contrôle, le cas testé, la preuve et l’avis artistique séparément. Un contrôle absent reste « non testé ». Conserver les échecs par méthode et par version pour informer le choix. Une série d’essais affectés par le même défaut d’export ne compte pas comme autant de preuves contre les Bézier.

Je garderais les sources et les leçons consultables à leur emplacement. Le graphe peut référencer leurs identifiants, et les pages de lecture être générées. Je privilégierais des règles lisibles par programme dont on tire la documentation. Un fichier Markdown supplémentaire à synchroniser manuellement aggraverait le problème.

Odin convient au projet de Louis pour les calculs indépendants. Blender fournit les maillages évalués et les poses. Un premier cas de régression ne dépend ni d’une réécriture, ni du choix définitif du langage. Deux propriétés sont à vérifier séparément pour les scripts actuels. Changer de répertoire ne doit pas casser la résolution des chemins. Rejouer le même traitement sur les mêmes données ne doit pas accumuler d’objets, de clés ou d’effets.

**Recette minimale à discuter.** Utiliser d’abord A3 et D de l’essai 17, avec et sans l’erreur d’échelle. Ajouter ensuite l’essai 14 comme exemple de coque à refuser dans une zone exigeant des pans mobiles, et une surface de fond autorisée comme témoin. Garder à part la validation de Louis sur le style et le recouvrement. Aucun changement du graphe, du dépôt ou de la branche n’a été effectué.

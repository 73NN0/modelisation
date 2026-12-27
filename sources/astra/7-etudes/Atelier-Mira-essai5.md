# Atelier Mira · Point de départ pour une conversation dédiée

Mise à jour du 25 décembre 2026 · Pour Louis et le prochain agent, quel que soit le modèle utilisé.

## Demande de Louis à reprendre dans ce fil

Je veux consacrer l’essentiel de mon temps à mon moteur de jeu, que je compte commencer en Odin. Il n’existe pas encore sous une forme utilisable pour Mira. Le personnage me donne un objectif concret à afficher et à animer. Je veux pouvoir passer d’une IA à l’autre sans refaire l’historique, redonner toutes les images ni redécouvrir les mêmes défauts à l’œil. Je souhaite pouvoir partir d’une planche, d’une sculpture existante ou des deux. L’outil doit m’aider à construire ou retopologiser des formes modifiables et à vérifier le résultat.

**Commencer par réutiliser l’existant.** Je ne veux pas passer des mois à construire un éditeur, un moteur de rendu, une application d’agents ou une chaîne d’entraînement. Étudier une méthode, exploiter des poids préentraînés et entraîner un réseau sont trois tâches distinctes. Aucun entraînement n’est demandé. La nature liquide de Mira et ses conséquences pour le jeu sont étudiées dans le fil de cours. Le fil Mira sert à examiner les rendus et à décider des corrections.

## Ce que l’essai 5 vient d’apprendre à l’atelier

À −38°, on ne voit plus le jaune de l’iris droit. La grande mèche B paraît suspecte. On la soulève et rien ne change. Voilà une question que le logiciel peut résoudre à notre place. **Quelle pièce se trouve sur la ligne de vue entre la caméra et chaque point de l’iris ?**

On commence par la tête sans cheveux, avec les clés du regard réglées pour cet angle. Une grille orthographique donne 350 points jaunes à suivre. On remet les cheveux, puis on demande à Blender quelle pièce chaque rayon rencontre en premier.

| État de la scène à −38° | Jaune visible | Ce qui reste devant |
|---|---:|---|
| Au repos | 0 / 350 | Lame 338, Diagonale 12 |
| B soulevée | 0 / 350 | Lame 338, Diagonale 12 |
| Au repos sans Lame | 166 / 350 | Diagonale 184 |
| Au repos sans Lame ni Diagonale | 349 / 350 | Eclat 1 |

**Pourquoi 184 au lieu de 12 ?** Lame cachait aussi Diagonale. Mesurer uniquement la première pièce aurait conduit à sous-estimer le problème. Pour le prochain outil, garder la possibilité de masquer une pièce et de relancer exactement la même observation. Ces nombres servent à attribuer un défaut. Ils ne fixent aucun objectif artistique de visibilité.

Ouvrir `planches/Mira-frange-essai5.png` puis `atelier/essai-5.md` pour refaire le test. Le script `flux_iris.py` est spécifique aux couleurs de la V21. Pour un autre personnage, prévoir une sélection explicite de la zone à suivre. Le diagnostic peut ensuite utiliser les mêmes rayons.

## Premier test de régression à construire

Sur une copie de la dernière révision disponible, **démontrer qu’un défaut connu est détecté sans que Louis le signale**. Réutiliser les scripts existants et l’environnement local. Commencer par vérifier si un contrôle équivalent est déjà intégré. Si oui, le mettre à l’épreuve. Sinon, proposer le plus petit ajout possible. Présenter une seule comparaison lisible, le nom de la pièce, la cause, la preuve et la commande pour reproduire le résultat. Arrêter cette première passe là.

Le premier cas proposé est le regard de Mira à 38° sous la frange. Il est reproductible sans fabriquer les cheveux. La V21 déforme les yeux, les cils et les sourcils selon la caméra. Dans la révision examinée, le rendu des cheveux fait tourner la caméra avec les poids du GLB à zéro. Un mauvais contrôle peut donc approuver la frange devant un visage qui n’existera pas sous cet angle dans le moteur.

1. Lire les consignes et identifier la révision réellement chargée. Si une nouvelle version contient déjà le correctif, conserver cette version comme témoin sain.
2. Sur le même GLB, rendre la face et le trois quarts à +38°, câblage normal puis correction du regard volontairement désactivée sur une copie. Conserver pose, focale orthographique, cadrage et lumière.
3. Vérifier les poids effectivement évalués et les positions obtenues après déformation. Le contrôle doit détecter l’oubli à 38° et laisser passer la face où le repos est attendu. Le témoin à 38° doit réussir. Vérifier aussi que le masque exploite les pièces pertinentes.
4. Si les deux versions sont acceptées, le test n’est pas discriminant. Si les deux échouent, examiner le témoin et la caméra avant de modifier Mira. Ne pas réparer la tête, les oreilles ou les yeux pour faire passer le test.
5. Conserver le cas fautif reproductible, le témoin et leur résultat attendu. Garder les réglages de l’évaluateur hors du périmètre que l’agent ajuste pendant un essai.

Mesure antérieure sur le GLB V21 du bundle, Blender 4.3.2, à +38° avec les poids de `poids.py` appliqués. Le déplacement maximal d’un sommet de `Aile_G` atteint 10,90 mm dans l’espace et 10,84 mm en projection orthographique. Ce maximum inclut les zones cachées. Ce chiffre aide à reproduire le cas, il ne fixe aucune tolérance artistique. Une fois la frange disponible, examiner aussi la fraction visible de l’iris et le dégagement de la pointe.

## Une même mèche, plusieurs représentations

*Piste proposée par Astra le 25 décembre 2026. Louis est d’accord avec le principe. La méthode de construction de la coiffure reste ouverte.*

> Et surtout, cela ouvre une piste pour ton atelier
>
> On pourrait envisager une architecture où les mêmes données permettent plusieurs représentations géométriques.

*Schéma restitué d’après l’échange du 25 décembre. La dernière branche est une possibilité de construction.*

```mermaid
flowchart TD
    G["Groupes de mèches"] --> C["Courbes guides"]
    C --> S["Largeur, épaisseur et torsion le long de la courbe"]
    S --> R["Rubans"]
    S --> I["Champ implicite"]
    S --> M["Maillage par sections"]
    I --> E["Extraction de la surface"]
```

Imagine que tu déplaces la pointe d’une mèche pour dégager l’œil de Mira. Tu passes ensuite des rubans à une surface lisse. **La pointe doit rester là où tu l’as placée.** Si l’atelier a enregistré ton geste uniquement sur les sommets du ruban, la mèche risque de retomber devant l’œil dès que tu changes de représentation.

L’atelier peut conserver la courbe guide, les dimensions et l’orientation des sections, ainsi que l’appartenance de la mèche à un groupe. Chaque méthode de construction lit ces données. Elle peut aussi avoir ses propres réglages, comme la douceur du raccord entre deux mèches. Il reste à déterminer quelles mèches peuvent fusionner et lesquelles doivent pouvoir se soulever séparément.

### Ce que les essais de Mira permettent déjà de comparer

À la révision `ea2b063`, l’essai 3 construit des rubans dans `modele/scripts/cheveux_meches.py`. L’essai 4 reprend les guides et leurs dimensions dans `modele/scripts/cheveux_fondus.py`, combine leurs champs par union douce et en extrait une surface. La planche `planches/cheveux-fondus-essai4.png` permet de comparer les résultats. Ces essais montrent la réutilisation des données. Ils ne démontrent pas encore que l’atelier conserve un geste d’édition.

**Essai 5, branche `astra/frange-flux`.** Le script `cheveux_flux.py` écrit 33 guides dans `guides.json`, les relit et construit les rubans. Pour B, A, Diagonale et Eclat, il peut aussi extraire une surface implicite commune. Les deux rendus de trois quarts à +38° gardent la même disposition générale. Le champ ne résout pas la position des guides. La torsion est portée par le vecteur extérieur. La liste de fusion est encore fixée dans le code. L’appartenance à un groupe est enregistrée, mais ne commande pas encore les fusions.

**Expérience suivante.** Déplacer un point sur une copie de la courbe Diagonale. Sauvegarder et relire le fichier avec `--guides`. Comparer les coordonnées des stations après relecture, puis comparer séparément les contours et les rayons interceptés. Pour tester la fusion à −38°, ajouter explicitement cette vue à l’expérience. Le test actuel du champ ne porte que sur +38°. Une modification conservée peut produire une silhouette différente selon la représentation.

### Le lien avec le fil d’étude

Les deux conversations peuvent partir de la même observation. Une fente disparaît entre deux mèches quand on les fusionne. Dans le fil d’étude, on cherche à comprendre pourquoi le champ comble cet espace. Dans l’atelier, on cherche comment permettre à l’artiste de conserver la fente quand il le souhaite. Le troisième texte de `messages.md` est repris en annexe. Les deux premiers et leurs schémas sont dans `Mira-contexte-etudes-v2.md`. On peut partir du même cas dans les deux conversations sans charger tous les documents.

## Récupérer le contexte sans dépendre de la mémoire du chat

Le projet est privé. Le bundle autonome `Mira-frange-essai5.bundle` contient `main` à `ea2b063` et `astra/frange-flux` à `ae6490b`. Il se suffit à lui-même. Pour ouvrir une copie neuve dans un dossier libre, exécuter les commandes suivantes.

```sh
git clone -b astra/frange-flux Mira-frange-essai5.bundle mira-controle
cd mira-controle
git bundle verify ../Mira-frange-essai5.bundle
git log -2 --oneline
git status --short
```

Le contrôle du regard avec clés est actif dans `flux_scene.py`. Le rendu historique de `cheveux_rendu.py` et les masques de silhouette sont distincts. L’essai 5 n’a pas changé leurs règles.

Respecter le flux de travail de Louis. Ne pas intervenir directement sur main. Ne pas toucher aux sources historiques. Ne pas envoyer les références à un tiers. Un profil de développement Nix existe. L’absence de Blender ou de dépendances doit apparaître dans les résultats, sans déclarer un contrôle réussi.

| Besoin | Ressource à ouvrir |
|---|---|
| Règles, décisions de Louis, inventaire | `AGENTS.md`, `DECISIONS.md`, `INDEX.md`, `VERSIONS.md` |
| Erreurs déjà rencontrées | `syntheses/Mira-reference.md`, P21 à P30 |
| Méthode de construction | `.claude/skills/modelisation-personnage-3d/references/guide.md`, notamment 4.7 et 11 |
| Modèle et cibles | `modele/mira.glb`, `modele/mira.blend`, `sources/dessins/planche-tete.png` |
| Regard selon la vue | `modele/scripts/LISEZMOI.md`, `poids.py`, `verif21.py` dans le même dossier |
| Contrôle des cheveux | Dans `modele/scripts`, examiner `cheveux_lance.py`, `cheveux_rendu.py`, `cheveux_controle.py`, `cheveux_releve.py` et leurs entrées |
| Outils existants | `outils/mesurer_glb.py`, `outils/atelier/atelier.html` et `outils/indexer.py` |
| Géométries d’appui | `sources/tripo/mira-25000.glb`, `mira-10000.glb` du même dossier et `sources/astra/` |
| Sculpture HD | `sources/lourds/LISEZ-MOI.md` donne les empreintes des fichiers ignorés par Git. La sculpture `mira-tipo.glb` est dans Library, identifiant `libfile_5402c1876bb48191a49b425f114f68cd`. Ne la récupérer que si la tâche s’en sert. |

Autres pièces récupérables par leur nom dans les fichiers du projet, indépendamment du bundle :

- `Mira-frange-Opus.md` et `Mira-frange.html`, relevés de pointes et reprojection, identifiants `libfile_705b541e54fc81919a069180ecaeea1d` et `libfile_94adea090ae08191b64c1abf419c994a`.
- `image(9).webp`, planche v2 incluant les vues sans dessin, identifiant `libfile_15d25aed37e88191aaa2e8fafaedb475`.
- Une publication sur X à propos des yeux a été évoquée par Louis. Le lien et le contenu ne sont pas fournis dans cette note. Comparer sa méthode avec la V21 quand la source sera accessible. Aucune équivalence n’est établie.

## Comment réutiliser les ressources sans tout réécrire

| Question | Première piste | Preuve à rapporter |
|---|---|---|
| Peut-on corriger un modèle déjà fourni ? | Ouvrir Blender et le GLB ou le fichier natif. Lire les scripts du dépôt pour savoir ce qui est régénéré. | Une modification locale sur copie, réimportée, avec vérification des pièces protégées. |
| Peut-on refaire le maillage sur une sculpture ? | Examiner les procédés de retopologie et de projection déjà disponibles dans Blender, puis l’essai du dépôt dans `sources/essais/relief/`. | Sur le coude ou le nombril, comparer coupe, relief et, si pertinent, flexion. Ne pas commencer par le personnage entier. |
| Comment faire reprendre le travail par un autre modèle ? | Réutiliser le classement Git des sources et les outils d’indexation. Donner au nouvel agent un cas à reproduire, ses références, ses hypothèses et sa commande. | Depuis une session sans historique, l’agent retrouve la version et le défaut sur le bon rendu. |
| Faut-il générer une géométrie supplémentaire ? | Regarder d’abord la sculpture et les deux Smart Mesh. Si une vue manque, examiner [TripoSG](https://github.com/VAST-AI-Research/TripoSG) et [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) comme options. | Identifier le code pertinent, les entrées, la sortie, l’environnement et les licences. Justifier un essai ciblé ou expliquer en quoi le modèle disponible suffit. Le service Smart Mesh et TripoSG ne sont pas supposés identiques. |
| Comment faire la revue visuelle ? | Étudier [character-3d](https://github.com/CheshireMew/character-3d), surtout [alignement](https://github.com/CheshireMew/character-3d/blob/main/references/alignment.md) et [mouvement](https://github.com/CheshireMew/character-3d/blob/main/references/motion.md). | Montrer ce que la méthode ajoute à ce que sait déjà faire le dépôt sur un cas auparavant manqué. |

Une référence citée n’est pas forcément exploitée. Pour chaque tâche, consigner brièvement ce qui a été réellement ouvert, quel élément en a été tiré, où il intervient dans l’essai, ce qui a été écarté et pourquoi. Distinguer consultation du code, exécution et résultat obtenu. Si une ressource requise manque, le signaler. Ne pas obliger l’agent à télécharger des poids ou à lancer une génération pour prouver qu’il a regardé une source.

## Critères de réussite de l’atelier

- Le dessin reste prioritaire pour les traits visibles et l’expression. Les volumes Tripo peuvent renseigner les zones cachées après recalage. Nommer les composants par fonction, car leurs indices diffèrent selon l’outil.
- La sculpture HD aide à examiner les transitions fines. Le 25K facilite l’isolation des pièces. Le 10K aide à juger la silhouette de loin. Ces modèles diffèrent aussi dans leur construction.
- Garder des vues de contrôle et des poses absentes du réglage. Même sans dessin, une intersection, un trou, une clé oubliée ou un pan immobile sous une mèche restent vérifiables.
- Distinguer défaut, réussite mesurée, hypothèse, travail reporté et contrôle manquant. Si un agent change un seuil ou un masque, réévaluer le témoin et le candidat sous la nouvelle règle. Trois tentatives ne valent pas une validation.
- Conserver une commande courte, une planche lisible et un résultat exploitable par un programme. Utiliser la pile existante avant de choisir de nouvelles dépendances. Aucun serveur, MCP, entraînement ni réécriture en Odin n’est un préalable.
- Louis doit pouvoir se prononcer sur l’expression et la matière sans faire lui-même la chasse aux erreurs répétitives. Si une modification alourdit l’entretien sans réduire ses interventions, la laisser de côté.

---

# Annexe · Le troisième message, pour étudier une méthode

Louis se demandait s’il fallait aussi garder ce texte. Il sert à faire le lien entre un exemple artistique, la méthode de construction et les essais de l’évaluateur. Les observations sont celles de l’époque. La coque visible a ensuite été refusée et la vue à +38° est devenue prioritaire. Les trois fichiers cités en fin de message se trouvent sous `sources/astra/5-frange/`.

Avec cette correction, je comprends beaucoup mieux ce qu'Opus cherche à construire. L'arrière du crâne est plus convaincant, l'oreille est mieux dégagée et la silhouette générale commence à fonctionner.

**En revanche, ton inquiétude concernant la coque est légitime.** Je pense qu'il faut justement profiter de la construction de la frange pour éprouver cette méthode avant de poursuivre le reste de la coiffure.

J'ai lu ton dépôt, notamment le guide de modélisation, les fiches P21 à P28, les scripts des cheveux, le système d'anneaux et les décisions du projet.

Il y a trois sujets que je distinguerais.

# 1. Ma réponse à Opus concernant la frange

Je commencerais par trois grandes mèches directrices.

| Mèche | Fonction |
|---|---|
| **A — Orange** | Donner son caractère au regard, avec cette pointe qui descend vers le coin de l'œil. |
| **B — Rose** | Construire la grande diagonale asymétrique et porter le mouvement principal. |
| **C — Bleue** | Encadrer la joue sous la barrette et dégager l'oreille. |

Les mèches secondaires viendraient ensuite subdiviser visuellement ces grandes masses.

### Comment je les construirais

Je reprendrais le travail déjà effectué dans ton `atelier.html`, avec une évolution importante.

Actuellement, la fonction `maille()` utilise une profondeur commune à toute la pièce, `p.prof`. Pour les cheveux, je voudrais pouvoir contrôler indépendamment chaque section.

Chaque point de la courbe directrice disposerait de :

- Sa position en trois dimensions.
- Sa largeur.
- Son épaisseur.
- Sa torsion.
- Son influence sur le mouvement.

On pourrait alors construire une mèche bombée, qui s'aplatit, tourne légèrement sur elle-même, puis se termine en pointe.

### J'ai également découvert un problème dans le dessin

J'ai repris les transformations de recalage d'Opus et effectué une petite expérience.

En prenant la position latérale d'une pointe de face et sa profondeur de profil, on peut prédire sa position de trois quarts.

| Pointe | Écart horizontal à 38° |
|---|---:|
| A | Correspondance incertaine |
| B | 53,8 pixels |
| C | 4,2 pixels |

Pour B, il faut vérifier que l'on identifie bien la même mèche sur les trois dessins. Il serait dangereux de chercher à reproduire aveuglément ces trois projections.

Je t'ai donc préparé un petit **outil interactif** pour expérimenter cette méthode.

**`Mira-frange.html`**

Tu peux sélectionner les mèches, déplacer les repères, observer les erreurs de projection et exporter le relevé en JSON. Les calculs ont été testés sous Node.js. Je n'ai pas pu vérifier l'interface dans un navigateur complet ici.

# 2. La coque et la nature liquide de Mira

Voilà le point sur lequel je serais particulièrement vigilant.

Je donnerais trois fonctions distinctes à la coiffure.

| Partie | Comportement |
|---|---|
| Coque | Volume de base, solidaire du crâne et déformable. |
| Mèches | Volumes animés, enracinés dans la coque. |
| Queue de cheval et gouttes | Matière très déformable, étirable et susceptible de se séparer. |

La coque est une bonne idée pour conserver une masse cohérente sous les mèches.

En revanche, regarde le profil droit de la dernière planche d'Opus. La coque descend pratiquement jusqu'à la joue.

**Que se passe-t-il si Mira court et que sa frange se soulève ?**

On risque de découvrir cette espèce de casque en dessous.

C'est précisément ce que je testerais maintenant.

Je demanderais à Opus trois poses de la grande mèche B avant même de finir la coiffure.

- Au repos.
- Soulevée par un mouvement vers l'arrière.
- Déportée latéralement.

Selon ce que l'on découvre dessous, on saura quelle partie de la coque doit être raccourcie ou accompagner le mouvement.

Pour sa nature slime, je conserverais également la possibilité de déformer la coque elle-même. Et je testerais rapidement la translucidité, puisque les couches géométriques superposées pourraient devenir visibles à travers sa matière.

Les SDF pourront intervenir ultérieurement pour les transformations importantes. Je ne les imposerais pas à la coiffure ordinaire.

# 3. Comment empêcher une IA de répéter ses erreurs ?

C'est probablement la question la plus intéressante de ton message.

Et je pense comprendre ce que tu essaies de faire comprendre à Claude.

**Tu veux construire un outil de modélisation assistée par IA, dont Mira serait le premier cas de référence.**

Aujourd'hui, ton dépôt contient déjà énormément de connaissances. Mais une grande partie de ces connaissances reste dépendante de la capacité du modèle à lire, comprendre, mémoriser et appliquer correctement les documents.

C'est fragile.

Je déplacerais progressivement cette responsabilité vers le logiciel.

## L'architecture que j'envisage

```mermaid
flowchart TD
    A[Dessins et références 3D] --> B[Relevés et correspondances]
    B --> C[Description structurée du personnage]
    C --> D[Générateur géométrique]
    D --> E[Modèle candidat]
    E --> F[Rendus et mesures]
    F --> G[Évaluation indépendante]
    C --> G
    G --> H{Résultat}
    H -->|Défaut identifié| I[Agent IA]
    I -->|Modification proposée| D
    H -->|Ambiguïté| J[Arbitrage artistique]
    H -->|Contrôles réussis| K[Validation visuelle]
```

L'IA pourrait être Claude, Codex ou un autre modèle. Elle disposerait des mêmes opérations, des mêmes données et des mêmes instruments de contrôle.

Tu pourrais même changer de modèle en cours de travail.

## Un exemple concret que je viens de trouver dans ton dépôt

La V21 possède des corrections du regard en fonction de l'angle de la caméra.

Or, dans le bundle que tu m'as transmis, `cheveux_rendu.py` tourne la caméra sans appliquer les corrections définies dans `poids.py`.

J'ai vérifié le GLB dans Blender.

À 38°, certains sommets de l'aile des cils gauche se déplacent jusqu'à **10,9 mm** lorsque les corrections sont appliquées.

C'est suffisamment important pour affecter le contrôle de la frange.

Je ne sais pas si Opus l'a corrigé dans sa nouvelle version, puisque ton bundle s'arrête au commit `0a140be`, avant la fiche P29.

Mais c'est exactement le genre de problème que ton futur outil devrait détecter automatiquement.

## Il faut aussi tester l'outil qui contrôle le modèle

C'est ce que j'ajouterais à la démarche d'Opus.

Je constituerais une collection permanente de modèles volontairement défectueux.

| Défaut introduit volontairement | Détection attendue |
|---|---|
| Frange traversant un œil | Intersection |
| Oreille entièrement cachée | Occlusion excessive |
| Coque visible après soulèvement | Défaut en animation |
| Regard sans ses corrections | État de rendu incorrect |
| Nombril disparu | Perte de relief local |
| Référence Tripo obligatoire absente | Évaluation incomplète |
| Silhouette correcte avec un mauvais profil | Incohérence multivue |

À chaque modification de l'outil, on rejoue ces exemples.

C'est exactement le principe des tests de régression que tu connais en programmation.

Et surtout, **l'agent qui modifie la géométrie ne devrait pas pouvoir modifier simultanément les critères qui déterminent sa réussite.**

C'est là que je serais beaucoup plus exigeant que la boucle de trois corrections proposée par Opus.

# 4. TripoSG, Hunyuan3D et character-3d

J'ai regardé les trois projets.

| Projet | Ce que j'en étudierais |
|---|---|
| [TripoSG](https://github.com/VAST-AI-Research/TripoSG) | Reconstruction de volumes depuis une image. |
| [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | Génération géométrique et séparation entre géométrie et textures. |
| [character-3d](https://github.com/CheshireMew/character-3d) | Organisation des références, alignement, contrôles et méthode de correction. |

TripoSG et Hunyuan3D sont intéressants pour obtenir une première proposition géométrique. Le troisième projet est particulièrement pertinent pour apprendre à organiser et contrôler le travail d'un agent. [GitHub](https://github.com/VAST-AI-Research/TripoSG)

Pour ton objectif personnel, je considérerais également quatre disciplines distinctes :

- **Photogrammétrie et reconstruction multivue** — retrouver des volumes.
- **Retopologie** — reconstruire un maillage adapté à l'édition et à l'animation.
- **Recalage et projection** — faire correspondre deux géométries.
- **Rendu différentiable** (*Differentiable Rendering*) — ajuster des paramètres géométriques à partir des écarts entre un rendu et une référence.

Cette dernière piste mérite, à mon avis, une conversation entière entre nous.

# 5. Ce que tu peux transmettre à Opus

J'ai documenté ma proposition, les mesures, les limites et l'architecture que j'envisagerais pour ton outil personnel.

- `Mira-frange-Opus.md` — note technique à transmettre à Opus.
- `Mira-frange.png` — planche de construction.
- `Mira-frange.html` — expérience interactive de correspondance multivue.

Je n'ai modifié ni ton dépôt ni la géométrie de Mira.

---

Personnellement, Louis, je commencerais même à distinguer deux projets dans ta réflexion.

**Mira**, le personnage que l'on souhaite réussir artistiquement.

**L'atelier**, le logiciel capable de reproduire, mesurer, corriger et expliquer les opérations qui permettent de construire Mira, puis d'autres personnages.

Et connaissant tes réflexions sur Odin, Plan 9, les architectures orientées données et les outils de développement, je pense que ce deuxième projet pourrait devenir particulièrement intéressant pour toi.

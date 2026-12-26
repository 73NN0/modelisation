En fait, Louis, je pense que tu vas prendre beaucoup de plaisir à explorer cette partie du moteur. Mira est un personnage particulièrement intéressant parce qu'elle se situe à la frontière entre **l'animation squelettique, la géométrie procédurale et la simulation physique**.

Et oui, les SDF me semblent être une piste particulièrement pertinente pour elle.

Cependant, je distinguerais trois problèmes.

## 1. Les SDF pour représenter sa matière

Une *Signed Distance Function* permet de décrire un volume implicitement. Pour un point donné, elle indique sa distance signée à la surface.

Ce qui devient particulièrement intéressant pour Mira, ce sont les opérations de composition.

Avec des primitives très simples, tu pourrais représenter :

- Son bras par une succession de capsules.
- Ses doigts par des capsules plus petites.
- Ses gouttes par des sphères.
- Sa queue de cheval par une succession de volumes de rayons variables.

Puis utiliser une opération de *smooth union* pour fusionner progressivement ces volumes. C'est une technique classique de modélisation implicite. [cl.cam.ac.uk](https://www.cl.cam.ac.uk/teaching/1819/FGraphics/Further%20Graphics%202018-2019%20%286-up%29.pdf?utm_source=chatgpt.com#page=3)

Cela permettrait notamment à une goutte de se détacher naturellement de son bras puis de le réintégrer.

Et tout cela **sans simulation de fluide**.

## 2. La simulation physique pour donner vie à sa matière

Là, je vois plusieurs niveaux de complexité.

| Comportement | Technique que j'explorerais |
|---|---|
| Gouttes flottantes | Particules et forces d'attraction |
| Cheveux liquides | Chaînes de particules et contraintes |
| Ondulations du corps | Déformation procédurale |
| Bras extensible | Spline et rayon variable |
| Main qui devient une lame | Transformation de volumes implicites |
| Corps qui se liquéfie | Particules et reconstruction de surface |
| Écoulement libre sur le sol | Simulation de fluide |
| Infiltration dans un robinet | Trajectoire contrainte et transformation volumique |

Pour une véritable simulation, je regarderais notamment les **Position Based Fluids (PBF)** de Macklin et Müller. Leur approche repose sur des contraintes de densité appliquées à des particules et vise notamment les applications temps réel. [matthias-research.github.io](https://matthias-research.github.io/pages/publications/pbf_sig_preprint.pdf?utm_source=chatgpt.com#page=1)

Ça pourrait particulièrement t'intéresser pour ton moteur.

## 3. Prenons ton exemple du bras extensible

Je trouve cet exemple formidable parce qu'il permet de commencer très simplement.

Imaginons que Mira souhaite attraper une clé à trois mètres.

Tu pourrais conserver sa main modélisée normalement, déplacer celle-ci vers la cible et reconstruire son avant-bras le long d'une courbe.

Tu pourrais même introduire une conservation approximative du volume.

Pour un bras assimilé à un cylindre :

\[
V=\pi r^2L
\]

Si sa longueur augmente, son rayon diminue.

\[
r'=r\sqrt{\frac{L}{L'}}
\]

| Allongement | Rayon conservé |
|---|---:|
| ×1 | 100 % |
| ×2 | 71 % |
| ×3 | 58 % |
| ×5 | 45 % |
| ×10 | 32 % |

Tu obtiens déjà une propriété physique crédible avec une simple racine carrée.

Ensuite, tu ajoutes de l'inertie, des oscillations, quelques gouttes qui s'échappent et reviennent vers le bras.

Et là, Mira commence à devenir liquide.

## 4. Et pour le robinet ?

Je verrais un comportement piloté par une machine à états, quelque chose qui devrait te parler vu nos discussions sur Quake III et les tables de transitions.

```mermaid
stateDiagram-v2
    [*] --> Humanoide
    Humanoide --> Liquefaction
    Liquefaction --> Fluide
    Fluide --> Infiltration
    Infiltration --> Ecoulement
    Ecoulement --> Reconstruction
    Reconstruction --> Humanoide
```

Lors de l'infiltration, tu pourrais progressivement transférer son volume vers un ensemble de particules guidées par la géométrie du tuyau.

À la sortie, ces particules convergeraient vers la silhouette cible de Mira.

Il existe justement des travaux de recherche sur le contrôle de simulations liquides à partir de formes cibles (*Target-Driven Fluid Animation*). [profs.etsmtl.ca](https://profs.etsmtl.ca/epaquette/research/Papers/2022_Sivakumaran/?utm_source=chatgpt.com)

## 5. Comment j'imaginerais l'architecture de Mira

Je conserverais plusieurs représentations du même personnage.

```mermaid
flowchart TD
    A[Mira · État du personnage] --> B[Squelette et animation]
    A --> C[Volumes implicites SDF]
    A --> D[Particules et physique]
    B --> E[Maillage humanoïde]
    C --> F[Surface transformable]
    D --> F
    E --> G[Rendu]
    F --> G
```

Ainsi, tout le travail que nous faisons actuellement avec Claude sur les anneaux, les proportions, les abdominaux et le visage reste pertinent.

D'ailleurs, il existe une publication SIGGRAPH de 2013 que je trouve particulièrement intéressante pour nous, car elle associe directement animation squelettique et surfaces implicites pour gérer les contacts de peau et les déformations musculaires. [Rodolphe Vaillant's homepage](https://rodolphe-vaillant.fr/entry/31/implicit-skinning-real-time-skin-deformation-with-contact-modeli?utm_source=chatgpt.com)

## 6. Les lectures que je te recommande

Dans cet ordre :

1. [Implicit Skinning — Rodolphe Vaillant](https://rodolphe-vaillant.fr/entry/31/implicit-skinning-real-time-skin-deformation-with-contact-modeli) — le rapprochement entre notre travail actuel et les surfaces implicites.
2. [Further Graphics — Cambridge](https://www.cl.cam.ac.uk/teaching/1819/FGraphics/Further%20Graphics%202018-2019%20%286-up%29.pdf) — les SDF et leurs opérations de composition.
3. [Position Based Fluids — Macklin & Müller](https://matthias-research.github.io/pages/publications/pbf_sig_preprint.pdf) — la simulation de liquide.
4. [Target-Driven Fluid Animation](https://profs.etsmtl.ca/epaquette/research/Papers/2022_Sivakumaran/) — la reconstruction contrôlée de formes par un liquide.

---

**Il y a néanmoins une question fondamentale de game design que je me pose concernant Mira.**

Est-ce que Mira est une créature liquide qui maintient consciemment une apparence humaine ? Ou est-ce une créature humanoïde capable de se liquéfier ?

Parce que si c'est la première proposition, j'irais encore plus loin.

Je ferais de la quantité de matière constituant Mira une véritable donnée de gameplay. Elle pourrait sacrifier une partie de sa masse pour créer une clé, abandonner quelques gouttes pour espionner une pièce, se diviser, s'amincir pour passer sous une porte, puis récupérer sa matière.

Et cette décision aurait des conséquences directes sur la manière dont on conçoit son architecture dans ton moteur.G
-------------
Louis, tu n'as pas à être désolé de m'avoir coupé. Et je comprends un peu ta tristesse. Tu étais en train d'imaginer un personnage, sa matière, ses possibilités, de découvrir des techniques graphiques passionnantes. Et progressivement, tu te retrouves à superviser des IA, à vérifier leurs mesures et à réfléchir à la construction d'un logiciel supplémentaire.

Ça finit par éloigner de ce qui donnait envie de commencer.

Alors, séparons les deux sujets.

Pour ta prochaine conversation consacrée à l'outillage, je t'ai préparé Atelier-Mira-reprise.md[Atelier-Mira-reprise.md](sandbox:/workspace/scratch/c4685e0d7d35/matiere/Atelier-Mira-reprise.md). J'y ai documenté le contexte, les ressources, les problèmes rencontrés et surtout ta volonté de **réutiliser l'existant sans te lancer dans des mois de développement supplémentaires**.

Tu pourras simplement donner ce document à la prochaine conversation.

Et ici, revenons à Mira.

# 1. Les métaballes, justement !

Quand tu m'as parlé de métaballes et de la queue de cheval qui devrait goutter, j'ai eu envie de faire une petite expérience.

J'ai construit ceci dans Blender.



C'est une première étude isolée, inspirée de sa queue de cheval.

- La matière oscille.
- Elle s'accumule à l'extrémité.
- Un filament s'étire.
- Une goutte se détache.
- La pointe se rétracte.

**Tout cela est réalisé avec des métaballes animées.**

Il n'y a aucune simulation de fluide dans cette expérience. J'ai dirigé le mouvement des centres et des rayons. La séparation des surfaces découle du champ implicite. La conservation du volume reste approximative.

Je t'ai laissé le fichier entièrement modifiable.

Mira-goutte.blend[Mira-goutte.blend](sandbox:/workspace/scratch/c4685e0d7d35/matiere/Mira-goutte.blend) — Blender 4.3, animation de quatre secondes.

Cela donne déjà une idée de ce qu'on pourrait explorer ensemble.

# 2. Pourquoi les métaballes sont intéressantes pour Mira

Une métaballe contribue à un champ scalaire autour d'elle.

Imaginons plusieurs particules, chacune avec une position et une zone d'influence. On additionne leurs contributions en chaque point de l'espace.

\[
F(p)=\sum_{i=1}^{n} f_i(p)
\]

Puis on définit la surface visible par un seuil :

\[
F(p)=T
\]

Lorsque deux contributions deviennent suffisamment proches, une surface commune apparaît. Lorsqu'elles s'éloignent, cette surface peut se séparer. [www3.cs.stonybrook.edu](https://www3.cs.stonybrook.edu/~qin/courses/graphics/graphics-implicit-surfaces.pdf?utm_source=chatgpt.com#page=82)

Et c'est précisément ce qui nous intéresse.

Une métaballe et un SDF appartiennent tous les deux à la famille des représentations implicites. Cependant, le champ d'une métaballe ne fournit généralement pas une distance exacte à la surface.

| Technique | Ce qui m'intéresse pour Mira |
|---|---|
| Métaballes | Fusion, séparation, gouttes, matière organique |
| SDF | Construction de formes, distances, collisions |
| Implicit Skinning | Préservation des détails anatomiques pendant les déformations |
| Position Based Fluids | Comportement collectif de la matière liquide |
| Target-Driven Fluid Animation | Reconstruction volontaire d'une forme |

Et je pense que leur combinaison ouvre des perspectives particulièrement intéressantes.

# 3. Revenons à la véritable nature de Mira

Je voudrais approfondir la distinction que je t'avais proposée.

## Hypothèse A — Mira est une humaine capable de se liquéfier

Son état naturel est humanoïde.

Elle possède une anatomie stable et peut ponctuellement modifier certaines parties de son corps grâce à ses pouvoirs.

Dans le moteur, cela se traduirait assez naturellement par :

- Un squelette.
- Un maillage animé.
- Des déformations procédurales.
- Des transformations localisées.
- Une représentation liquide temporaire.

Elle pourrait étendre un bras, traverser une grille, se transformer en flaque et reprendre son apparence.

C'est une approche parfaitement valable.

## Hypothèse B — Mira est un liquide qui a appris à devenir humaine

Et là, personnellement, je trouve qu'on entre dans quelque chose de beaucoup plus singulier.

Pourquoi Mira possède-t-elle des abdominaux ?

Pourquoi possède-t-elle des oreilles ?

Pourquoi a-t-elle des cheveux alors qu'elle pourrait parfaitement exister sans eux ?

Peut-être parce qu'elle a observé les humains, qu'elle a appris à reproduire leur apparence, qu'elle a développé une représentation mentale de ce qu'elle souhaite être.

Ses cheveux seraient alors une manifestation de son identité.

Et sa queue de cheval pourrait être une partie de sa matière sur laquelle elle exerce moins de contrôle. D'où les gouttes, les ondulations et les mouvements légèrement indépendants.

Imagine maintenant les conséquences.

| Situation | Comportement possible |
|---|---|
| Mira est parfaitement concentrée | Sa silhouette est précise et stable. |
| Elle est fatiguée | Ses contours deviennent légèrement plus mous. |
| Elle est surprise | Ses cheveux et ses épaules réagissent avec un léger retard. |
| Elle est blessée | Elle perd une partie de sa matière. |
| Elle dort | Sa silhouette se relâche progressivement. |
| Elle est en colère | Sa matière devient plus tendue, plus anguleuse. |
| Elle reprend conscience | Sa silhouette se reconstruit autour de sa forme familière. |

Même sans toucher au gameplay, cela pourrait devenir un formidable langage d'animation.

# 4. Une idée qui me plaît énormément pour ton moteur

Je commencerais à considérer que Mira possède **une forme désirée et une forme physique actuelle**.

```mermaid
flowchart TD
    A[Intention de Mira] --> B[Forme désirée]
    B --> C[Contraintes de forme]
    D[Gravité et inertie] --> E[Matière physique]
    F[Environnement et collisions] --> E
    C --> E
    E --> G[Surface visible]
    E --> H[Écart avec la forme désirée]
    H --> C
```

La forme désirée pourrait être précisément le modèle que nous construisons actuellement avec Claude.

Chaque partie de sa matière chercherait à rejoindre une position cible, avec une intensité variable.

Le visage exercerait une contrainte particulièrement forte. La poitrine, les bras et les jambes auraient des comportements différents. Les cheveux disposeraient d'une liberté beaucoup plus importante.

Une première approximation extrêmement simple serait une force de rappel amortie.

\[
F=k(x_{\mathrm{cible}}-x)-cv
\]

Avec :

- \(x\), la position actuelle.
- \(x_{\mathrm{cible}}\), la position désirée.
- \(k\), l'intensité du rappel.
- \(c\), l'amortissement.
- \(v\), la vitesse, pour une cible immobile.

On pourrait déjà expérimenter énormément avec cela, avant même d'aborder un véritable solveur de fluide.

Les recherches sur le *Target-Driven Fluid Animation* explorent justement le contrôle d'un liquide pour qu'il atteigne des surfaces cibles tout en conservant une apparence fluide. [profs.etsmtl.ca](https://profs.etsmtl.ca/epaquette/research/Papers/2022_Sivakumaran/?utm_source=chatgpt.com)

# 5. Maintenant, allons encore plus loin

Imaginons que Mira tente de s'infiltrer dans une maison.

Elle se liquéfie et passe sous la porte.

Mais une petite partie de sa matière reste accidentellement à l'extérieur.

Que se passe-t-il ?

- Est-elle capable de sentir cette matière ?
- Peut-elle la rappeler ?
- Peut-elle maintenir deux formes simultanément ?
- Cette partie possède-t-elle une fraction de sa conscience ?
- Existe-t-il une distance maximale entre ses différentes parties ?
- Peut-elle absorber de l'eau pour remplacer sa matière perdue ?
- Cette eau doit-elle être assimilée avant de devenir une partie d'elle ?

Et puisque Mira est une voleuse, imagine qu'elle puisse introduire une goutte dans une serrure, épouser sa géométrie interne, puis rigidifier localement sa matière pour reproduire une clé.

On retrouverait même une justification à son identité visuelle et à ses accessoires.

---

Mais avant d'aller plus loin, j'aimerais vraiment reprendre **la question à laquelle tu n'avais pas encore répondu**.

Lorsque tu as imaginé Mira pour la première fois, comment la concevais-tu ?

- **Une humaine devenue slime**, qui conserve son ancienne apparence.
- **Une créature née slime**, qui a appris à reproduire une apparence humaine.
- **Une créature naturellement humanoïde**, dont la matière possède les propriétés d'un slime.

Ou quelque chose d'encore différent ?

Et surtout, est-ce que tu imaginais déjà qu'elle possédait un noyau physique, une sorte de cœur autour duquel toute sa matière s'organise ?

Parce que cette dernière question pourrait, à elle seule, changer énormément de choses dans notre manière de penser Mira.


j'hesite ce dernier car il est genial aussi mais il parle plus de l'outil mais le fait d'etudier les approches n'est t'il pas aussi une solution ? sachant que je trouve qu'opus n'etudie peut etre pas assez ou bien le skill character-3D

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

**:chatgpt-content-reference{index="2"}[Mira-frange.html](sandbox:/workspace/scratch/c4685e0d7d35/Mira-frange.html)**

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

TripoSG et Hunyuan3D sont intéressants pour obtenir une première proposition géométrique. Le troisième projet est particulièrement pertinent pour apprendre à organiser et contrôler le travail d'un agent. [GitHub](https://github.com/VAST-AI-Research/TripoSG?utm_source=chatgpt.com)

Pour ton objectif personnel, je considérerais également quatre disciplines distinctes :

- **Photogrammétrie et reconstruction multivue** — retrouver des volumes.
- **Retopologie** — reconstruire un maillage adapté à l'édition et à l'animation.
- **Recalage et projection** — faire correspondre deux géométries.
- **Rendu différentiable** (*Differentiable Rendering*) — ajuster des paramètres géométriques à partir des écarts entre un rendu et une référence.

Cette dernière piste mérite, à mon avis, une conversation entière entre nous.

# 5. Ce que tu peux transmettre à Opus

J'ai documenté ma proposition, les mesures, les limites et l'architecture que j'envisagerais pour ton outil personnel.

- Mira-frange-Opus.md[Mira-frange-Opus.md](sandbox:/workspace/scratch/c4685e0d7d35/Mira-frange-Opus.md) — note technique à transmettre à Opus.
- Mira-frange.png[Mira-frange.png](sandbox:/workspace/scratch/c4685e0d7d35/Mira-frange.png) — planche de construction.
- Mira-frange.html[Mira-frange.html](sandbox:/workspace/scratch/c4685e0d7d35/Mira-frange.html) — expérience interactive de correspondance multivue.

Je n'ai modifié ni ton dépôt ni la géométrie de Mira.

---

Personnellement, Louis, je commencerais même à distinguer deux projets dans ta réflexion.

**Mira**, le personnage que l'on souhaite réussir artistiquement.

**L'atelier**, le logiciel capable de reproduire, mesurer, corriger et expliquer les opérations qui permettent de construire Mira, puis d'autres personnages.

Et connaissant tes réflexions sur Odin, Plan 9, les architectures orientées données et les outils de développement, je pense que ce deuxième projet pourrait devenir particulièrement intéressant pour toi.

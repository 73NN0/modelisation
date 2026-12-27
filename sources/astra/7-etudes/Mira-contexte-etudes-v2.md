# De la géométrie à la matière

*Contexte pour un fil d’étude en infographie · Louis · 25 décembre 2026*

## Pour reprendre la conversation

Louis veut apprendre à construire, déformer et animer une matière qui peut se séparer puis se rejoindre. Mira lui donne des problèmes concrets à résoudre dans son futur moteur. La conception du personnage et les choix sur sa coiffure restent dans la conversation Mira. Ici, on peut passer une séance entière sur deux disques si cela aide à comprendre comment naît une goutte.

**Commencer par laisser Louis indiquer où il s’est arrêté dans sa lecture.** S’il pose une question sur une ligne de code, repartir de cette ligne. Il n’a pas demandé de relancer automatiquement tout le cours.

Les deux premiers textes de `messages.md` sont repris en fin de document avec leurs schémas. Le troisième, sur la construction et le contrôle de la coiffure, se trouve dans `Atelier-Mira-essai5.md`. Pour reprendre le cours, le moteur en Odin peut servir de fil rouge. Chaque expérience doit aussi fonctionner seule.

**Pour commencer en deux minutes**, ouvre [Deux-gouttes.html](Deux-gouttes.html) dans un navigateur. Choisis « Premier contact ». Désactive B puis réactive-la. Observe le point doré. Le paragraphe « Le moment où les gouttes se rejoignent » ci-dessous refait le calcul à la main.

### Comment travailler ensemble

- Montrer le phénomène d’emblée. Un schéma que l’on peut manipuler, une expérience minuscule ou un dessin en coupe sont de bons points de départ. Faire varier une seule chose et regarder ce que cela change.
- Parler simplement et garder les maths. Dire ce que représente chaque variable, donner ses unités si elle en a, faire le calcul sur un point, puis retrouver ce calcul dans la boucle.
- Louis développera en **Odin**. Garder du **C** à côté quand cela l’aide à reconnaître l’algorithme. En C, suivre le style du noyau Linux.
- La méthode doit pouvoir servir à d’autres personnages. L’atelier et le moteur sont deux endroits où appliquer les idées apprises. Il n’y a pas besoin d’avoir construit l’un ou l’autre pour commencer.

### Ce que Louis a précisé depuis les textes du 24

*Reformulation de ses messages du 25, à distinguer des hypothèses des réponses archivées.*

Mira était humaine. Un slime l’a dévorée. Sa conscience a survécu et a pris le dessus, mais le slime tente de reprendre le contrôle. Cela laisse une question intéressante pour l’animation. Lorsqu’une partie de sa matière s’écarte de la forme qu’elle veut maintenir, comment le montrer au joueur avant même qu’elle perde le contrôle ?

Louis a évoqué une goutte qu’elle pourrait lancer puis rappeler, un bras qui s’allonge, une flaque et le maintien de deux formes à distance limitée. Il a aussi imaginé l’absorption d’eau, puis d’autres matières au fil de sa progression. Ce sont des cas d’étude. Aucune règle sur un noyau, une portée ou une quantité de matière n’est fixée ici.

## Le passage que Louis souhaite garder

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

Imagine que tu attrapes la pointe d’une mèche pour la déplacer. Où écris-tu sa nouvelle position ? Si tu la modifies dans le guide, tu peux ensuite reconstruire la mèche en ruban ou en surface implicite et comparer les deux. Si tu déplaces seulement les sommets du ruban, la version implicite ignore ton geste.

**Le guide est ce qu’on édite. Le maillage est l’un des résultats qu’on peut en tirer.** Il faut aussi savoir quelles mèches ont le droit de se rejoindre. Deux pointes qui se croisent devant l’œil peuvent donner l’impression de se toucher dans une vue, tout en restant séparées dans l’espace.

Dans le bundle de Mira à la révision `ea2b063`, les essais 3 et 4 sont un exemple partiel de cette idée. Le premier construit des rubans à section bombée. Le second reprend les trajectoires et les dimensions, combine des champs par union douce puis extrait une surface. Le calcul du second essai diffère de l’addition des influences de métaballes étudiée ci-dessous. Le choix des groupes qui peuvent fusionner et le réglage indépendant de la torsion restent à explorer.

## Où en était le cours du 25 décembre

*Cette partie accompagne les deux réponses originales. Le champ choisi pour la petite expérience est volontairement simple. La scène Blender et l’essai sur les cheveux utilisent d’autres fonctions.*

### Du cercle au champ

Pour colorier un disque de rayon 10 centré à l’origine, tu peux visiter chaque pixel et te demander si $x^2+y^2 \leq 100$. La même question en 3D donne une boule. Avec $g(p)=x^2+y^2+z^2-100$, la surface est l’ensemble des points où $g(p)=0$.

Un **champ scalaire** associe un nombre à chaque point. Imagine la température en chaque endroit d’une pièce. Tu pourrais chercher tous les endroits où il fait exactement 20 °C. Pour une métaballe, la valeur qu’on mesure est une influence et on choisit le seuil qui dessinera le bord.

### Le moment où les gouttes se rejoignent

Dans l’exemple du cours, une source à distance $d$ apporte une influence

$$
f(d)=\frac{3}{2+d^2}.
$$

| Distance $d$ | 0 | 0,5 | 1 | 1,5 | 2 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Influence | 1,500 | 1,333 | 1,000 | 0,706 | 0,500 | 0,273 | 0,111 | 0,029 |

Avec une source et un seuil de 1, le bord est à une unité. Maintenant place deux sources à quatre unités l’une de l’autre. Observe seulement le point au milieu. Il est à deux unités de chaque source. Chacune apporte $3/(2+4)=0{,}5$. Ensemble, elles atteignent exactement le seuil.

Rapproche encore un peu les deux centres. Le point du milieu passe à l’intérieur. Éloigne-les et un vide réapparaît. Le code n’a jamais eu à demander si deux gouttes se touchaient.

Pour chaque point $p$, le symbole de somme dans $F(p)=\sum_i f_i(p)$ correspond à la boucle qui accumule les influences. Le bord vérifie $F(p)=1$. On remplit la région où $F(p)\geq 1$.

*Exemple de reprise en Odin, avec des distances déjà calculées pour le point observé.*

```odin
influence :: proc(d: f32) -> f32 {
    return 3.0 / (2.0 + d*d)
}

inside :: proc(distances: []f32) -> bool {
    total: f32
    for d in distances {
        total += influence(d)
    }
    return total >= 1.0
}
```

*La même opération en C.*

```c
#include <stdbool.h>
#include <stddef.h>

static float influence(float d)
{
	return 3.0f / (2.0f + d * d);
}

static bool inside(const float *distances, size_t count)
{
	float total = 0.0f;
	size_t i;

	for (i = 0; i < count; i++)
		total += influence(distances[i]);

	return total >= 1.0f;
}
```

### Ce que fait vraiment le curseur

Dans le dessin, A et B sont sur la même ligne. Déplace P vers le haut et tu verras le pont se terminer bien avant d’atteindre les bords des deux lobes. On peut même prédire sa largeur. Appelons $L$ la distance entre les centres et $y$ la hauteur de P au-dessus du milieu. P est à la même distance des deux sources. Pythagore donne $d^2=(L/2)^2+y^2$.

Pour être sur le bord, la somme doit valoir 1. On obtient $6/(2+L^2/4+y^2)=1$, donc $y^2=4-L^2/4$.

- Avec $L=5$, le carré serait négatif. Aucun point de cette verticale ne fait partie du pont.
- Avec $L=4$, il reste un point de contact.
- Avec $L=3{,}3$, le pont mesure environ 2,26 unités de haut, du bord inférieur au bord supérieur.

Tu peux maintenant te poser la question inverse. Si tu voulais conserver la même quantité de matière lorsque les centres se rapprochent, suffirait-il de garder la même influence pour chaque goutte ? Le contour dépend de la somme. L’aire qu’il enferme peut donc changer. C’est une première raison de séparer la surface visible de la quantité de matière que le jeu comptabilise.

### Pourquoi parler ensuite de distance signée ?

Reviens à la sphère de rayon 10. Au point $(12,0,0)$, la fonction $g$ du début donne $144-100=44$. Pourtant tu n’as que deux unités à parcourir pour rejoindre la sphère. La distance signée $D(p)=\sqrt{x^2+y^2+z^2}-10$ donne bien $2$. Au centre elle donne $-10$. Les deux fonctions placent la surface au même endroit et donnent des informations différentes ailleurs.

### La suite, au rythme de Louis

Si ce qui précède est clair, la prochaine question est de savoir comment obtenir un contour ou des triangles à partir de valeurs échantillonnées sur une grille. Commencer par une cellule en 2D et les croisements du seuil sur ses arêtes, puis passer de *Marching Squares* à *Marching Cubes*.

Revenir ensuite au mouvement. Qui déplace les centres ? Que contrôle une chaîne de particules ? Que conserve une contrainte ? Quand faut-il une simulation de fluide ? Les pistes déjà évoquées comprennent les splines à rayon variable, les particules et leurs contraintes, l’*implicit skinning*, les *Position Based Fluids*, les fluides viscoélastiques et la *target-driven fluid animation*. Les liens de lecture du premier échange sont conservés ci-dessous.

---

# Les deux réponses d’Astra sur la matière

Textes d’Astra fournis par Louis dans `messages.md`, vérifiés contre `sources/astra/6-matiere/` à `ea2b063`. Les schémas et les questions de l’époque sont conservés. Les anciens liens locaux sont remplacés par des noms de fichiers, la notation des formules est adaptée au Markdown et une lettre parasite a été retirée. Les précisions de Louis en début de document sur l’origine de Mira priment sur les hypothèses qui suivent.

## 24 décembre · Les SDF, le bras extensible et les états de Mira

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

Puis utiliser une opération de *smooth union* pour fusionner progressivement ces volumes. C'est une technique classique de modélisation implicite. [cl.cam.ac.uk](https://www.cl.cam.ac.uk/teaching/1819/FGraphics/Further%20Graphics%202018-2019%20%286-up%29.pdf#page=3)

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

Pour une véritable simulation, je regarderais notamment les **Position Based Fluids (PBF)** de Macklin et Müller. Leur approche repose sur des contraintes de densité appliquées à des particules et vise notamment les applications temps réel. [matthias-research.github.io](https://matthias-research.github.io/pages/publications/pbf_sig_preprint.pdf#page=1)

Ça pourrait particulièrement t'intéresser pour ton moteur.

## 3. Prenons ton exemple du bras extensible

Je trouve cet exemple formidable parce qu'il permet de commencer très simplement.

Imaginons que Mira souhaite attraper une clé à trois mètres.

Tu pourrais conserver sa main modélisée normalement, déplacer celle-ci vers la cible et reconstruire son avant-bras le long d'une courbe.

Tu pourrais même introduire une conservation approximative du volume.

Pour un bras assimilé à un cylindre :

$$
V=\pi r^2L
$$

Si sa longueur augmente, son rayon diminue.

$$
r'=r\sqrt{\frac{L}{L'}}
$$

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

Il existe justement des travaux de recherche sur le contrôle de simulations liquides à partir de formes cibles (*Target-Driven Fluid Animation*). [profs.etsmtl.ca](https://profs.etsmtl.ca/epaquette/research/Papers/2022_Sivakumaran/)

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

D'ailleurs, il existe une publication SIGGRAPH de 2013 que je trouve particulièrement intéressante pour nous, car elle associe directement animation squelettique et surfaces implicites pour gérer les contacts de peau et les déformations musculaires. [Rodolphe Vaillant's homepage](https://rodolphe-vaillant.fr/entry/31/implicit-skinning-real-time-skin-deformation-with-contact-modeli)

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

Et cette décision aurait des conséquences directes sur la manière dont on conçoit son architecture dans ton moteur.

---

## 24 décembre · Les métaballes, la goutte et la forme désirée

*La scène animée se trouve dans le dépôt sous `sources/astra/6-matiere/Mira-goutte.blend`. La mention du document de reprise renvoie aujourd’hui à `Atelier-Mira-essai5.md`.*

Louis, tu n'as pas à être désolé de m'avoir coupé. Et je comprends un peu ta tristesse. Tu étais en train d'imaginer un personnage, sa matière, ses possibilités, de découvrir des techniques graphiques passionnantes. Et progressivement, tu te retrouves à superviser des IA, à vérifier leurs mesures et à réfléchir à la construction d'un logiciel supplémentaire.

Ça finit par éloigner de ce qui donnait envie de commencer.

Alors, séparons les deux sujets.

Pour ta prochaine conversation consacrée à l'outillage, je t'ai préparé `Atelier-Mira-reprise.md`. J'y ai documenté le contexte, les ressources, les problèmes rencontrés et surtout ta volonté de **réutiliser l'existant sans te lancer dans des mois de développement supplémentaires**.

Tu pourras simplement donner ce document à la prochaine conversation.

Et ici, revenons à Mira.

# 1. Les métaballes, justement !

Quand tu m'as parlé de métaballes et de la queue de cheval qui devrait goutter, j'ai eu envie de faire une petite expérience.

J'ai construit ceci dans Blender. Voir la scène `Mira-goutte.blend` mentionnée plus haut.

C'est une première étude isolée, inspirée de sa queue de cheval.

- La matière oscille.
- Elle s'accumule à l'extrémité.
- Un filament s'étire.
- Une goutte se détache.
- La pointe se rétracte.

**Tout cela est réalisé avec des métaballes animées.**

Il n'y a aucune simulation de fluide dans cette expérience. J'ai dirigé le mouvement des centres et des rayons. La séparation des surfaces découle du champ implicite. La conservation du volume reste approximative.

Je t'ai laissé le fichier entièrement modifiable.

`Mira-goutte.blend` — Blender 4.3, animation de quatre secondes.

Cela donne déjà une idée de ce qu'on pourrait explorer ensemble.

# 2. Pourquoi les métaballes sont intéressantes pour Mira

Une métaballe contribue à un champ scalaire autour d'elle.

Imaginons plusieurs particules, chacune avec une position et une zone d'influence. On additionne leurs contributions en chaque point de l'espace.

$$
F(p)=\sum_{i=1}^{n} f_i(p)
$$

Puis on définit la surface visible par un seuil :

$$
F(p)=T
$$

Lorsque deux contributions deviennent suffisamment proches, une surface commune apparaît. Lorsqu'elles s'éloignent, cette surface peut se séparer. [www3.cs.stonybrook.edu](https://www3.cs.stonybrook.edu/~qin/courses/graphics/graphics-implicit-surfaces.pdf#page=82)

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

$$
F=k(x_{\mathrm{cible}}-x)-cv
$$

Avec :

- $x$, la position actuelle.
- $x_{\mathrm{cible}}$, la position désirée.
- $k$, l'intensité du rappel.
- $c$, l'amortissement.
- $v$, la vitesse, pour une cible immobile.

On pourrait déjà expérimenter énormément avec cela, avant même d'aborder un véritable solveur de fluide.

Les recherches sur le *Target-Driven Fluid Animation* explorent justement le contrôle d'un liquide pour qu'il atteigne des surfaces cibles tout en conservant une apparence fluide. [profs.etsmtl.ca](https://profs.etsmtl.ca/epaquette/research/Papers/2022_Sivakumaran/)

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

# Leçon 2 — Une matière liquide qui garde une forme humaine

25 décembre 2026. Part de la nature de Mira, tranchée le même jour, et de la
question de Louis : « je compte à ce que le corps de Mira serve aussi le
gameplay ».

Suppose la leçon 1 lue (maillage, courbe, champ implicite, particules).

---

## 1. Le problème, posé par le récit

Décision de Louis, 25 décembre (`DECISIONS.md`) :

> Mira était humaine. Un slime l'a dévorée. Sa conscience a survécu et a pris le
> dessus, mais le slime tente de reprendre le contrôle.

Ce n'est pas une note d'ambiance : **ça décrit une contrainte technique**. Il
faut une matière qui coule naturellement, et une volonté qui la rappelle à une
forme humaine. Les deux en même temps, en permanence, avec un rapport de force
qui peut basculer.

Aucune des quatre représentations de la leçon 1 ne fait ça toute seule. Un
maillage ne coule jamais. Des particules ne gardent jamais une silhouette.

---

## 2. La réponse : le rappel vers une forme désirée

Astra l'écrit en une ligne
(`sources/astra/6-matiere/reponse-metaballes-nature.md:147-157`) :

```
F = k(x_cible − x) − c·v
```

En français : **la matière est tirée vers la forme humaine, avec un frein.**

- `x_cible` — où ce morceau de Mira *devrait* être si elle était humaine
- `x` — où il est vraiment
- `k` — la force du rappel
- `c` — l'amortissement, qui empêche de vibrer sans fin

C'est la formule d'un ressort amorti. Rien d'exotique : tout moteur physique en
contient.

**Ce qui est beau pour Mira, c'est ce que `k` veut dire.** `k`, c'est la force
avec laquelle elle se tient. **Sa volonté, en une variable.**

| `k` | Ce qu'on voit | Quand |
|---|---|---|
| fort | silhouette nette, humaine | elle est maîtresse d'elle-même |
| moyen | la peau ondule, les contours tremblent | effort, fatigue |
| faible | elle coule, le slime gagne | blessure, panique, ou par choix |
| nul | une flaque | elle lâche prise |

[Inference] Faire baisser `k` est la mécanique de jeu la moins chère et la plus
expressive de tout le dossier : **une seule variable raconte le combat entre
Mira et le slime.** Elle n'a pas encore été essayée.

C'est la branche `implicite_et_particules` de `atelier/ARBRE.md`, notée « plus
coûteux ». C'est vrai. C'est aussi la seule des trois qui raconte l'histoire au
lieu de la décorer.

### Le nom du domaine : *Target-Driven Fluid Animation*

« Animation de fluide pilotée par une cible ». C'est un vrai champ de recherche,
pas une idée maison : on simule un liquide normalement, et on ajoute un terme
qui le pousse vers une forme voulue. La référence donnée par Astra est
Sivakumaran / ÉTS 2022 (`reponse-sdf-fluides-etats.md:100`).

Le mot-clé à retenir pour chercher plus loin : **control of fluid simulation**,
ou *shape-targeted fluids*.

---

## 3. Quelle technique pour quel comportement

Le tableau est d'Astra (`sources/astra/6-matiere/reponse-sdf-fluides-etats.md`),
reproduit ici tel quel. La troisième colonne est ajoutée : ce que ça demande, et
ce qu'on en sait aujourd'hui.

| Comportement | Technique | Ce que ça suppose |
|---|---|---|
| Gouttes flottantes | Particules et forces d'attraction | le moins cher de la liste ; **déjà prototypé** dans `Mira-goutte.blend` |
| Cheveux liquides | Chaînes de particules et contraintes | une chaîne par mèche ; a besoin des **guides** (leçon 1), pas d'un champ |
| Ondulations du corps | Déformation procédurale | pas de physique du tout : une onde appliquée au maillage. Très bon rapport effet/coût |
| Bras extensible | Spline et rayon variable | § 4 ci-dessous |
| Main qui devient une lame | Transformation de volumes implicites | deux SDF et un fondu entre les deux |
| Corps qui se liquéfie | Particules et reconstruction de surface | le cas lourd : marching cubes **par image** |
| Écoulement libre sur le sol | Simulation de fluide | le plus lourd. *Position Based Fluids* est la méthode des jeux |
| Infiltration dans un robinet | Trajectoire contrainte et transformation volumique | les particules suivent le tuyau, puis reconvergent |

**Ce qu'on apprend en lisant la colonne du milieu** : il n'y a pas « une
technique slime ». Il y en a cinq, et le gros du tableau n'est pas de la
simulation de fluide. Les deux premières lignes et la troisième coûtent peu.
Seules les deux dernières sont chères.

[Inference] On peut donc avoir un personnage qui *se lit* comme liquide sans
jamais simuler de fluide, en commençant par les ondulations et les gouttes.

---

## 4. Le bras extensible, ou comment une racine carrée suffit

L'exemple est d'Astra, et il mérite d'être compris en entier parce qu'il montre
le niveau d'effort réel.

Mira veut attraper une clé à trois mètres. On garde sa main telle quelle, on la
déplace vers la cible, et on reconstruit l'avant-bras **le long d'une courbe** —
une spline, exactement l'objet de la leçon 1.

Pour que ce soit crédible, le bras doit **garder son volume** : s'il s'allonge,
il maigrit. Un cylindre a pour volume `V = π r² L`. À volume constant :

```
r' = r · √(L / L')
```

| Allongement | Rayon conservé |
|---|---:|
| ×1 | 100 % |
| ×2 | 71 % |
| ×3 | 58 % |
| ×5 | 45 % |
| ×10 | 32 % |

> « Tu obtiens déjà une propriété physique crédible avec une simple racine
> carrée. » — Astra

Puis on ajoute de l'inertie, quelques oscillations, des gouttes qui s'échappent
et reviennent. **Aucune simulation.** Une courbe, une racine carrée, un ressort.

C'est la leçon la plus utile du dossier : le liquide convaincant vient presque
toujours d'un truquage bien choisi, pas d'un solveur.

---

## 5. Les états

Astra propose une machine à états, « ce qui devrait te parler vu nos
discussions sur Quake III et les tables de transitions » :

```
Humanoïde → Liquéfaction → Fluide → Infiltration → Écoulement → Reconstruction → Humanoïde
```

Chaque état choisit **quelle représentation est maîtresse** :

| État | Qui mène | `k` |
|---|---|---|
| Humanoïde | le maillage et son squelette | fort |
| Liquéfaction | transfert progressif vers les particules | qui baisse |
| Fluide / Écoulement | les particules | faible ou nul |
| Infiltration | les particules, contraintes par la géométrie du tuyau | nul |
| Reconstruction | les particules convergent vers la silhouette cible | qui remonte |

C'est la même idée qu'au § 2, vue de plus haut : **un état, c'est un réglage de
`k` et un choix de qui commande.**

### Les trois représentations gardées en parallèle

```
     État du personnage
        │
        ├── squelette et animation ──→ maillage humanoïde ──┐
        ├── volumes implicites (SDF) ──┐                    ├──→ rendu
        └── particules et physique ────┴──→ surface transformable ──┘
```

Astra insiste sur un point qui rassure :

> « Ainsi, tout le travail que nous faisons actuellement avec Claude sur les
> anneaux, les proportions, les abdominaux et le visage reste pertinent. »

**La V21 n'est pas menacée par cette architecture : elle en est la branche du
haut.**

---

## 6. Et le corps qui plie ? *Implicit skinning*

Un détail qui n'a rien à voir avec le slime mais qui concerne tout personnage :
quand un coude plie, un maillage classique s'auto-pénètre et la chair s'écrase
mal. L'*implicit skinning* (SIGGRAPH 2013, lien d'Astra vers Rodolphe Vaillant)
met un volume implicite autour de chaque os : au pli, les volumes se repoussent
et la peau se renfle toute seule.

C'est un sujet de **corps**, utile pour n'importe quel personnage de l'atelier —
pas une technique « Mira ».

---

## 7. Ce que ça veut dire pour le moteur Nine

Attention, piège, et c'est la règle n° 1 du `CLAUDE.md` de Nine :

> **Le moteur ne connaît pas le jeu.**

Donc : **rien de ce qui précède ne s'appelle « slime » dans Nine.** Le mot
« Mira » ne doit apparaître nulle part dans `sys/`. Ce que le moteur peut
fournir, ce sont des briques neutres, dont le jeu se sert :

| Brique, nommée sans le jeu | Sert à | Où, [Inference] |
|---|---|---|
| nuage de particules avec contraintes | gouttes, liquéfaction, cheveux | un plugin |
| champ implicite + extraction de surface | fusion, séparation, main-lame | un plugin, ou `geomod` qui fait déjà de la CSG |
| déformation procédurale d'un maillage | ondulations | un plugin |
| ressort amorti vers une position cible | le rappel de forme, et bien d'autres choses | `sys/lib`, c'est quelques lignes |
| spline + rayon variable | bras extensible, et toute géométrie générée | `sys/lib` |

[Speculation] `geomod` (la CSG, développée à part) et le champ implicite sont
probablement **le même outil vu de deux côtés** : la CSG combine des volumes par
union, intersection et différence, ce qui est exactement ce que font les SDF.
Si c'est le cas, une bonne partie de la matière de Mira sortirait de `geomod`
sans nouveau système. À vérifier quand `geomod` arrivera — c'est une question à
poser avant d'écrire un plugin de métaballes.

La machine à états, elle, est **du jeu** : elle vit dans l'autre dépôt.

---

## À retenir

1. `F = k(x_cible − x) − c·v` : la matière tirée vers une forme, avec un frein.
   **`k` est la volonté de Mira.**
2. Le nom du domaine est *Target-Driven Fluid Animation*.
3. Il n'y a pas « une technique slime » mais cinq, et les moins chères suffisent
   à beaucoup.
4. Le bras extensible tient dans une racine carrée : `r' = r·√(L/L')`.
5. Un état = un réglage de `k` + qui commande, du maillage ou des particules.
6. Dans Nine, rien ne s'appelle « slime » : des briques neutres, et le jeu les
   assemble ailleurs.

## Pour aller plus loin

Dans le dépôt : `sources/astra/6-matiere/reponse-sdf-fluides-etats.md` en
entier (c'est le texte d'origine de cette leçon),
`reponse-metaballes-nature.md:147-157` (la formule du rappel),
`sources/astra/6-matiere/Mira-goutte.blend` (75 métaballes, seuil 0,62,
96 images à 24 i/s — aucune simulation, Astra a dirigé les centres à la main).

Dehors, les quatre lectures d'Astra
(`reponse-sdf-fluides-etats.md:126-129`), dans l'ordre où elles servent :
Cambridge pour les bases, Vaillant pour la peau, Macklin & Müller pour un
liquide de jeu, Sivakumaran pour le fluide piloté par une cible.

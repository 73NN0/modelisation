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

Et cette décision aurait des conséquences directes sur la manière dont on conçoit son architecture dans ton moteur.
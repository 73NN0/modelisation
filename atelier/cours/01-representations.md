# Leçon 1 — Comment on représente une forme

25 décembre 2026. Part des questions de Louis : « les métaballes rendraient-elles
la modélisation plus facile ? », « les courbes de Bézier, c'est pour optimiser ? »,
et de son souvenir du gel de Portal 2.

---

## 1. Le malentendu à lever d'abord : modéliser n'est pas afficher

Le gel de Portal 2 est bien fait avec des métaballes. Mais le jeu ne fabrique
**jamais** de maillage de gel : il dessine des sphères et les fond dans l'image,
image par image. Il n'y a pas de géométrie. Rien à exporter, rien à animer avec
un squelette, rien à ouvrir dans Blender.

Le même mot recouvre donc deux choses :

| | Métaballes pour **modéliser** | Métaballes pour **afficher** |
|---|---|---|
| Ce qu'on en tire | un maillage, une fois | une image, 60 fois par seconde |
| Où ça tourne | dans l'atelier | dans le moteur |
| Ce qu'on peut en faire | l'exporter, le truquer, l'animer | le regarder |
| Mesuré ici | essai 4 : 5 min 30, 1 M de triangles à retopologiser | — |

Les deux sont bonnes pour Mira, **à des moments différents** : l'affichage pour
les effets en jeu (la queue qui goutte, une flaque), la modélisation seulement
si on veut une forme fixe à exporter.

L'essai 4 (`modele/scripts/cheveux_fondus.py`) est de la colonne de gauche. Il a
coûté cher sans rien corriger. On verra au § 4 pourquoi.

---

## 2. Les quatre façons de décrire une forme

Il n'y en a pas trente-six. Chacune sait faire une chose que les autres font mal.

### Le maillage — une liste de points reliés par des triangles

C'est ce qu'est la V21. C'est ce que tout moteur sait afficher, et c'est le seul
format qui sort du dépôt.

- **Sait faire** : être affiché vite, porter une texture, être déformé par un
  squelette.
- **Ne sait pas faire** : se couper en deux, fusionner avec un autre, changer
  de nombre de morceaux. Un maillage a une forme *fixe* ; on ne peut que la
  tordre.

### La courbe guide — quelques points qui décrivent une ligne

Une **courbe de Bézier**, c'est 4 points qui décrivent une forme lisse. Ce n'est
pas de la compression : l'intérêt est qu'on peut **l'attraper et la tirer**.
Déplacer 4 points et voir une mèche entière bouger, au lieu de pousser 200
sommets un par un.

> **La phrase à retenir** (Astra, gardée par Louis,
> `sources/astra/7-etudes/Mira-contexte-etudes-v2.md:30-52`) :
> **« Le guide est ce qu'on édite. Le maillage est l'un des résultats qu'on peut
> en tirer. »**

- **Sait faire** : être modifiée par un humain, porter des réglages le long de
  son trajet (largeur, épaisseur, torsion en chaque point).
- **Ne sait pas faire** : être affichée. Une courbe n'a pas d'épaisseur ; il
  faut toujours en dériver autre chose.

**Les autres courbes, puisque la question est venue.** Une Bézier ne passe
**pas** par ses points de contrôle intermédiaires : on tire le point, la courbe
s'en approche sans le toucher. Gênant pour nous, parce qu'on **relève des points
sur un dessin** et qu'on veut que la courbe tombe dessus. Les courbes de type
**Catmull-Rom** passent par tous leurs points.

[Inference] Pour le relevé des mèches sur la vue du dessus, Catmull-Rom est
sans doute le bon choix ; Bézier conviendrait mieux à une mèche dessinée à la
main. À trancher sur un essai, c'est peu coûteux.

### Le champ implicite — une fonction qui dit « dedans » ou « dehors »

On ne stocke pas de forme. On stocke une **règle de calcul** : pour un point de
l'espace, elle répond par un nombre. Positif dehors, négatif dedans, zéro pile
sur la surface.

Deux variantes du même principe :

- **Métaballes** : chaque boule ajoute son influence, on somme tout, et la
  surface est là où la somme vaut le **seuil**.
  `F(p) = Σ fᵢ(p)`, surface quand `F(p) = T`.
  Le `Mira-goutte.blend` d'Astra : 75 éléments, seuil 0,62.
- **SDF** (*signed distance field*, champ de distance signée) : la fonction
  répond « à quelle distance es-tu de la surface ». Plus précis, plus pratique
  à combiner.

**Pourquoi c'est intéressant pour Mira** : deux boules qui se rapprochent se
**fondent toutes seules** en un seul volume, avec un raccord lisse. Et quand
elles s'éloignent, le volume se **sépare en deux**. Personne n'a programmé la
séparation : elle découle de l'addition. C'est exactement ce qu'on veut d'une
goutte qui tombe.

La démonstration interactive d'Astra est
`sources/astra/7-etudes/Deux-gouttes.html` : avec le seuil à 1 et l'influence
`f(d) = 3/(2+d²)`, deux gouttes à distance 4 se touchent, à 3,3 elles forment un
pont, à 5 elles sont séparées.

- **Sait faire** : fusionner, séparer, creuser, lisser un raccord. Tout ce que
  le maillage ne sait pas.
- **Ne sait pas faire** : s'afficher. Il faut **en extraire** un maillage —
  c'est le *marching cubes* — et ça coûte cher.
- **Et un défaut qui nous a déjà mordus** : un champ implicite sort une surface
  **fermée, d'un seul tenant**. Les mèches y perdent leur identité. C'est écrit
  dans `atelier/ETUDE-IA.md:41` : « utile pour un volume d'ensemble, **pas pour
  des cheveux** ».

### Les particules — beaucoup de petits points qui bougent

Pas de forme du tout : un nuage de points avec chacun sa vitesse. La forme
n'existe qu'au moment où on la reconstruit à partir du nuage.

- **Sait faire** : couler, éclabousser, se diviser, s'infiltrer.
- **Ne sait pas faire** : garder une silhouette précise sans qu'on l'y force
  (voir leçon 2).

---

## 3. La chaîne complète

Ces quatre représentations ne sont pas des concurrentes : elles s'enchaînent.
C'est le schéma d'Astra que Louis a demandé à garder :

```
groupes de mèches
      ↓
courbes guides  ──→ largeur, épaisseur, torsion en chaque point
      ↓
   ┌──┴──────────────┬───────────────────┐
rubans        champ implicite      maillage par sections
      └──────────────┴───────────────────┘
                     ↓
              extraction de la surface
                     ↓
                un maillage
```

**Les métaballes ne sont pas une alternative aux courbes.** Elles sont une des
trois façons de transformer des courbes en surface. C'est la ligne du milieu,
pas une autre chaîne.

---

## 4. Pourquoi l'essai 4 n'a rien corrigé

Opus a pris les 61 guides de l'essai 3 et les a fondus par union douce
(`modele/scripts/cheveux_fondus.py`, union douce k = 1,2 px, extraction
grossier puis fin). Verdict noté dans `atelier/essais.jsonl`, essai
`cheveux-fondus-4` :

> « Ne corrige pas la coupe au trois quarts : **ce sont les chemins des guides
> qui sont faux** (méridiens réguliers), **pas la façon de faire la matière**. »

Dans le schéma ci-dessus, il a changé la **ligne du milieu** alors que le défaut
était à la **ligne du haut**. Les mèches partaient d'un point unique au sommet du
crâne au lieu de naître le long d'une raie décalée
(`sources/astra/8-raie-dessus/`).

> **La règle à retenir** : avant de changer de technique, regarder à quel étage
> de la chaîne se trouve le défaut. Un défaut de guide ne se répare pas en
> changeant la matière.

Coût de la leçon : 5 min 30 de calcul et un million de triangles.

---

## 5. Ce que ça implique pour l'atelier et les autres personnages

Louis s'inquiète de « pénaliser les autres types de personnage ». La réponse est
non, **à condition de garder la séparation guide / maillage**.

- Un personnage ordinaire s'arrête à « un maillage ». C'est ce que dit déjà
  l'arbre : *« Un maillage seul : reste valable pour le rendu dans tous les
  cas »* (`atelier/ARBRE.md`, nœud `matiere`).
- Mira ajoute une couche par-dessus.
- L'étape commune, celle qui mérite tout le soin, ce sont **les courbes guides**.

Le risque n'est pas technique, il est de discipline : construire l'atelier
*autour* du slime. Il faut le construire autour des guides, et brancher le slime
à côté.

---

## À retenir

1. Métaballes pour **modéliser** ≠ métaballes pour **afficher**. Portal 2, c'est
   la seconde.
2. Une courbe n'est pas une optimisation : c'est **ce qu'on édite**.
3. Bézier ne passe pas par ses points, Catmull-Rom si. On relève des points →
   [Inference] Catmull-Rom.
4. Un champ implicite sait **fusionner et séparer**, mais rend une surface d'un
   seul tenant : bon pour une goutte, mauvais pour des mèches distinctes.
5. Avant de changer de technique, trouver **à quel étage** est le défaut.

## Pour aller plus loin

Dans le dépôt : `sources/astra/6-matiere/reponse-metaballes-nature.md` (le
tableau comparatif des cinq techniques, l. 61-67),
`sources/astra/7-etudes/Mira-contexte-etudes-v2.md` (le cours d'Astra sur les
champs, du cercle au marching squares, l. 58-139),
`atelier/operateurs/extraction.py` (notre marching cubes, noyau de Wyvill),
`sources/astra/7-etudes/Deux-gouttes.html` (à ouvrir dans un navigateur).

Dehors : le cours de Cambridge sur les surfaces implicites, lien donné par Astra
dans `sources/astra/6-matiere/reponse-sdf-fluides-etats.md:127`. À lire en
premier si on veut comprendre le reste.

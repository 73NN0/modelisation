# Revue indépendante de l'étude K

28 décembre 2026 · Opus · répond à [PASSATION-K.md](PASSATION-K.md) et [frange-k.md](frange-k.md)

Louis a importé `astra/frange-bezier` et demandé un avis indépendant, en lecture
seule, sur la nuque, les textures et la séparation de la queue liquide. Cette note
dit **ce que j'ai réellement ouvert**, ce que la scène contient, mon diagnostic, et
les trois points sur lesquels je ne suis pas d'accord avec Astra. Elle ne tranche
rien : le nœud `cheveux` reste ouvert et K n'est pas une V22.

## Ce que j'ai ouvert

Lu : `atelier/PASSATION-K.md`, `atelier/frange-k.md`,
`atelier/cours/02-matiere-et-animation.md`, `sources/astra/6-matiere/`
(`reponse-metaballes-nature.md`, `reponse-sdf-fluides-etats.md`, `LISEZ-MOI.md`).

Regardé : `planches/Mira-Soie-J-K.png` ; `sources/essais/frange/K/vue5.png` (dessus),
`vue6.png` (dos), `chemins.png` ; `sources/louis/50-retour-casque-j.webp`,
`51-dessus-demi-queue.webp`, `52-matiere-cheveux-cuivre.webp` ;
`sources/essais/frange/Mira-Coiffure-K.mp4`, dont j'ai extrait 20 images réparties
sur le tour complet et que j'ai examinées ensemble.

Inspecté : `sources/essais/frange/Mira-Coiffure-K.blend` — collections, objets,
nombres de sommets, formes clés, matériaux.

## Ce que K réussit

La coupe est nettement meilleure et l'effet casque a chuté. Le visage de face est
juste. Les cinq rubans qui convergent sous l'anneau existent vraiment : `chemins.png`
les montre, et leurs départs sont bien distincts de la raie.

## Ce que la scène contient (mesuré)

| Fait relevé dans `Mira-Coiffure-K.blend` | Ce qu'il implique |
|---|---|
| `Queue • courant` = **10 241 sommets**, sur **40 090** de cheveux (26 %) | un tube lisse surdécoupé ; son reflet ne peut qu'être continu |
| `Carre_00` à `Carre_15` : **373 sommets chacun** ; `Reprise`/`Échappée` : **593 chacun** | même résolution de section — mais **pas la même section** (voir Corrections) |
| **46 objets** partagent le matériau `Mira K • Soie de jade` | la queue n'est effectivement pas séparée |
| `Brise` n'existe que sur `Queue • courant`, `Sillage`, `Liseré`, en **forme clé** | une interpolation linéaire entre deux poses |
| `Nuque` existe déjà en forme clé sur `Carre_05` à `Carre_15` | la nuque n'est pas un problème de pose |
| Aucun objet n'a de modificateur ni de parent | pas de squelette dans la scène |

Total : 48 850 sommets, dont 8 392 pour `Tete`.

## 1. La nuque

**Ce n'est pas une question de longueur.** Sur `vue6.png`, le bord bas est une
dentelure *régulière* : même longueur, même espacement, même orientation, alignée sur
une seule courbe. Le dessin (`Mira-Soie-J-K.png`, rangée 4 colonne 1) en montre une
vingtaine, fines, désalignées, et **avec de l'ombre derrière elles**. Dans K il n'y a
rien derrière : la peau claire du cou passe entre les pointes. Le dégradé vers le
turquoise tombe en outre pile à la hauteur du bord, donc les pointes sont claires sur
une peau claire et le contraste s'annule.

~~[Inference] La régularité vient des gabarits clonés relevés ci-dessus.~~ **Corrigé par
Astra, voir Corrections** : les sections diffèrent. Ce qui est identique est le
**rythme** — longueurs, espacement, hauteur d'implantation, nombre de rangs — pas la
géométrie des pièces. La correction porte donc sur le placement.

Allonger les mèches refermerait la coque — c'est l'échec déjà classé. Trois
corrections, dans cet ordre :

1. une **sous-couche courte et sombre** derrière les pointes, qui ne dépasse pas le
   bord : elle ne change pas la silhouette, elle supprime le jour sur la peau ;
2. **casser l'alignement** : deux ou trois rangs à hauteurs et profondeurs
   différentes, longueurs tirées du dessin et non réparties mécaniquement ;
3. **descendre la bascule du dégradé** sous le bord, pour que les racines des pointes
   restent sombres.

## 2. Les textures

Dans le dessin 51 et dans la référence cuivrée 52, les accents clairs sont **en
travers** des mèches, **discontinus**, et une même virgule blanche **court sur
plusieurs pans**. Dans K, le reflet est une bande continue qui suit la longueur de
chaque pièce. [Inference] C'est la signature d'une surface thermoformée, et c'est ce
que Louis lit comme « peu la sensation de cheveux ».

Vu de dessus (`vue5.png`), la masse se lit comme une noix : les pans se fondent les uns
dans les autres par des plis doux, sans **bord libre** franc. Le dessin 51, lui, montre
des pans qui se recouvrent en tuiles, chacun avec un bord net et des pointes qui
dépassent. C'est cette différence, plus que la couleur, qui fait « casque vu de haut ».

## 3. La queue liquide

Séparer le matériau est nécessaire mais ne suffira pas : le blocage est la géométrie.
`Brise` est une **forme clé**, c'est-à-dire une interpolation linéaire entre deux jeux
de sommets. Elle ne donne que **deux poses figées** : elle ne peut ni s'étirer, ni
lâcher une goutte, ni répondre au mouvement de la tête. Pour un moteur, elle coûte une
seconde copie des 10 241 sommets. (~~Elle perd du volume au milieu de l'interpolation.~~
**Faux, corrigé par Astra** : le volume augmente de 1,6 %. Voir Corrections.)

**Proposition : la queue devient une courbe avec un rayon, pas un maillage.** C'est le
§ 4 du cours — `r' = r·√(L/L')` — qu'Astra applique au bras extensible mais pas à la
queue, alors que la queue en est le cas évident. C'est aussi ce que
`modele/scripts/cheveux_blender.py` fait déjà en statique avec `bevel_object` et
`taper_object` ; le moteur referait la même chose par image.

- **État** : 12 à 16 nœuds `(position, vitesse)` le long de la queue, avec contraintes
  de distance entre voisins.
- **Mouvement** : le ressort amorti du cours, `F = k(x_cible − x) − c·v`, la pose
  coiffée de K servant de cible. **La silhouette est donc conservée par construction** :
  à `k` fort, on retrouve K.
- **Surface** : balayage d'une section le long de la polyligne, de l'ordre de
  14 × 12 = **168 sommets** au lieu de 10 241, régénérés par image. Les UV restent
  stables le long de la courbe, donc la texture de mèches du § 2 survit à la
  déformation.

### La carte du mélange existe déjà

Le dégradé actuel sombre → turquoise **raconte déjà la transition** : sombre = cheveu,
clair = liquide. [Inference] Il suffit que la physique suive la même carte. Une seule
courbe `k(s)` le long de la queue : `k` fort à la racine (tenue, tube balayé, texture),
`k → 0` à la pointe (liquide libre). C'est le même `k` que le cours — la volonté de
Mira — mais réparti le long d'une mèche au lieu d'être appliqué au personnage entier.

## Où je ne suis pas d'accord avec Astra

1. **Métaballes pour toute la queue : non.** Un champ implicite impose une extraction
   de surface par image et une **topologie qui change** à chaque fois : on perd les UV,
   donc on perd précisément la texture de mèches qu'on vient de décider d'ajouter. Et à
   la racine, un champ implicite donne un boudin, pas des mèches. **Oui pour la pointe
   seule** : le champ ne s'allume que sur les ~15 derniers pour cent, sur une petite
   grille locale, quand l'état « goutte » est actif. `Mira-goutte.blend` reste la bonne
   étude — pour la pointe, pas pour la queue.

2. **L'anisotropie seule aggravera le défaut.** Par construction elle produit une bande
   continue le long de la tangente, ce qui est exactement le défaut constaté. Elle doit
   être **multipliée par un masque de rupture** qui la hache.

3. **Les gros accents ne doivent pas venir d'un UV par mèche.** La carte de filets « par
   grand pan » convient aux filets fins. Mais si les accents larges en viennent aussi,
   chaque pièce aura son trait et on retrouvera le « trait régulier par ruban » qu'Astra
   veut elle-même rejeter. Les accents larges doivent être tirés d'une carte en **espace
   tête**, commune à toutes les pièces, pour qu'une même tache traverse trois pans comme
   sur le dessin 51.

**Une précision, pas un désaccord.** Les médianes relevées par Astra — J (18, 61, 57),
K (39, 96, 96), dessin (27, 52, 48) — disent plus que ce qu'elle en tire : le dessin
n'est pas entre les deux, il est **plus sombre que J** en vert et en bleu, et plus clair
en rouge. K n'est donc pas seulement trop clair, il est trop **saturé**. Viser un jade
plus désaturé, pas seulement plus foncé. (Ces chiffres restent un repère local sur des
angles différents, pas des seuils.)

## Pour le moteur Odin

Trois briques neutres, dont aucune ne s'appelle « cheveux » ni « slime ».

| Brique | Où | Sert aussi à |
|---|---|---|
| chaîne de nœuds, contraintes de distance, rappel amorti vers une cible | `sys/lib` | tissu, chaînes, tout pendentif |
| balayage d'une section le long d'une polyligne, rayon variable | `sys/lib` | bras extensible, câbles, géométrie générée |
| champ implicite local et extraction de surface, activables par zone | un greffon, ou `geomod` | gouttes, fusion, main-lame |

[Speculation] La question posée par le cours — `geomod` et le champ implicite sont-ils
le même outil vu de deux côtés ? — se pose **avant** d'écrire le troisième.

## Essais proposés

Sur une copie, mêmes caméras, **une seule variable par essai**.

1. **Nuque, diagnostic.** Trois rendus de `vue6` à caméra identique : K tel quel, K avec
   `Tete` masquée, K avec la sous-couche masquée. Si le deuxième montre déjà des trous,
   le défaut est la densité ; s'il est plein, le défaut est l'absence de fond sombre.
   C'est le contrôle `decomposition` de l'arbre, et il coûte presque rien.
2. **Nuque, correction.** Sous-couche sombre, puis désalignement des pointes, puis
   bascule du dégradé — un rendu après chacun.
3. **Carré, à forme constante.** K, puis fond assombri *et désaturé* seul, puis carte de
   filets par mèche, puis accents en espace tête. Sommets, caméra, exposition et queue
   figés. Rejeter les stries qui scintillent en rotation.
4. **Queue, prototype de représentation.** Rejouer la pose `Brise` par une chaîne de
   14 nœuds à rappel amorti, et comparer au `Brise` actuel sur les cinq poses déjà
   testées par `modele/scripts/frange/test_k.py`. Si la silhouette tient, la queue change
   de représentation ; sinon on garde le maillage et on sépare seulement le matériau.
5. **Queue, matériau propre**, seulement après 4 : sortir `Queue • courant`, `Sillage` et
   `Liseré` des 46 objets de `Soie de jade`, `Lien` gardant son or.

Contrôles à ne pas dégrader : `modele/scripts/frange/test_k.py` et `controle.py` — pas de
traversée de l'anneau au repos, contact des cinq rubans aux cinq poses, aucune nouvelle
collision avec la tête sur les neuf vues. Et regarder la rotation, pas seulement les
chiffres, en particulier le profil droit et le trois quarts arrière, que rien ne mesure.

## Corrections apportées par Astra

28 décembre, après relecture de cette note et vérification dans Blender. **Les deux sont
justes et les passages concernés ci-dessus sont barrés.**

1. **« Clones d'un même gabarit » est faux.** Les pièces à 373 sommets ont des sections
   différentes. Mon raisonnement allait du nombre de sommets à la forme, ce qui ne tient
   pas. Le constat visuel reste — le bord bas de `vue6` est régulier — mais la cause est
   le **rythme**, pas la section.
2. **« Brise perd du volume » est faux.** Mesuré : le volume du courant principal
   **augmente de 1,6 %** entre les deux extrémités. L'argument est retiré. La proposition
   de courbe à rayon variable tient sur les autres raisons, pas sur le volume.

Astra retient par ailleurs les accents transversaux communs à plusieurs mèches, la
sous-couche de nuque et la courbe dynamique à rayon variable.

## Suite

Les essais ci-dessus sont **remplacés** par ceux de [reference-lily.md](reference-lily.md),
qui les affine à partir d'une référence apportée par Louis le même jour.

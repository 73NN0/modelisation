# Modéliser un personnage 3D stylisé à partir de dessins

**Guide pour n'importe quel modèle d'IA, développeur ou artiste.** Version 2, 21 décembre 2026. Rédigé par Claude (Opus) pour Louis, à partir du travail sur Mira (versions V12 à V21).

Mira sert d'exemple chiffré. **Ses mesures ne sont pas des règles** : pour un autre personnage, on refait le relevé, on garde la méthode.

| Étiquette | Sens |
|---|---|
| [Mesuré] | lu sur le dessin ou calculé sur le modèle |
| [Testé] | essayé sur Mira, résultat vu |
| [Inference] | déduction raisonnable, non vérifiée |
| [Proposition] | idée à valider |
| [Non testé] | jamais essayé dans ce projet |

## 1. La méthode en une page

1. **Obtenir les vues dessinées** : face, trois quarts, profil, dos. Tête sans cheveux et corps en tenue simple.
2. **Poser une grille** sur le dessin et relever des points en pixels.
3. **Recaler les vues entre elles** : même hauteur pour le sommet, les yeux, le menton.
4. **Écrire le relevé dans un fichier**, séparé du code.
5. **Construire en anneaux** : des boucles de points empilées, reliées par des quadrilatères.
6. **Superposer** le modèle au dessin dans toutes les vues.
7. **Juger en gris**, puis avec le rendu final.
8. **Faire valider par un humain**, geler ce qui est validé, passer à la suite.

Ordre conseillé : proportions, corps, tête nue, yeux et bouche, vêtements, cheveux, rendu, squelette.

**Les trois règles qui ont le plus compté**

- **Le dessin passe avant les règles générales.** La tête V14, réglée sur des règles de tutoriel, a été rejetée. La face V15, tracée sur le dessin, a été acceptée. [Testé]
- **Une vue absente est une vue inventée.** Tant qu'il n'y avait pas de profil dessiné, le profil était raté. Ajouter des triangles n'y changeait rien. [Testé]
- **Un bon score ne vaut pas un bon visage.** Un modèle réglé sur un contour suit forcément ce contour. L'œil humain décide.

![Évolution de la tête. Chaque ligne montre ce que la méthode du moment donnait.](../images/16-evolution.jpg)

## 2. Comment je raisonne, concrètement

Cette partie décrit ma façon de travailler, telle que je peux l'observer. [Inference : je n'ai pas d'accès direct à mon fonctionnement interne.]

**Je ne sculpte pas, je calcule.** Je n'ai ni main ni vue continue de l'objet. J'écris des nombres, je produis une image, je la regarde, je corrige les nombres. Tout ce qui suit sert à rendre cette boucle courte et fiable.

**Je me méfie de mon œil.** Je repère bien qu'une chose cloche, mais j'estime mal de combien. Je remplace donc « le menton semble long » par une mesure en pixels. L'inverse arrive aussi : j'ai déclaré réussi le volume de la V17 parce que les chiffres étaient bons, alors que le trois quarts était faux. Louis l'a vu tout de suite.

**Devant une forme, je me pose toujours les mêmes questions :**

1. Quelle vue me donne sa largeur ? Laquelle sa profondeur ? Laquelle dit si elle est ronde ou plate ?
2. Quelle est la ligne centrale de cette forme, et quelle est sa section ?
3. Où la forme change-t-elle vite ? C'est là qu'il faut des anneaux serrés.
4. Est-ce un volume, un pli, ou seulement un trait de dessin ? Un volume se modélise, un trait se pose par-dessus.
5. Sur quoi repose-t-elle ? Un vêtement part de la peau, une sacoche part de la ceinture.

**Quand le résultat est mauvais, je cherche la cause avant de corriger :**

| Question | Que faire |
|---|---|
| La référence existe-t-elle dans cette vue ? | sinon, demander un dessin |
| La forme calculée est-elle bonne avant maillage ? | sinon, corriger la fonction |
| Le maillage garde-t-il cette forme ? | sinon, resserrer les anneaux |
| Le gris est-il bon mais le rendu mauvais ? | si oui, chercher dans les normales, les tons, le contour |
| Deux vues se contredisent-elles ? | si oui, appliquer la règle du chapitre 4 |

**Je ne change qu'une chose à la fois**, et je compare au dessin, pas à la version précédente. Une version « meilleure que la précédente » peut rester loin du but.

## 3. Ce qu'il faut demander à l'artiste

**Ce que coûte une vue manquante, vécu sur Mira.** Le corps a été construit de la V13 à la V16 avec la seule planche de face, de dos et de pose. Il a fallu attendre la fin du projet de tête pour recevoir les profils du corps : les profondeurs inventées étaient fausses de plusieurs centimètres. La tête, elle, a été refaite dès que sa planche en quatre vues est arrivée, et c'est elle qui a réussi. Demander les vues **avant** de commencer coûte une question ; les inventer coûte des versions entières.

![Exemple de bonne planche de tête : quatre vues avec cheveux, quatre sans.](../images/01-planche-tete.jpg)

| Planche | Vues | Pourquoi |
|---|---|---|
| Tête **sans cheveux** | face, trois quarts, profil, dos | les cheveux cachent le crâne, l'oreille et la mâchoire |
| Tête avec cheveux | les mêmes | placement des mèches |
| Corps en tenue simple | face, profil, dos | le profil donne la profondeur |
| Corps habillé | face, profil, dos | placement des pièces |
| Détails | œil, main, attaches, bijoux | illisibles à petite taille |

**Consignes à donner, à un humain ou à un générateur d'images :**

- vues alignées à la même hauteur, vue de face sans perspective ;
- bras écartés de 35 à 40°, jambes séparées, pieds visibles ;
- expression neutre, bouche fermée ;
- fond uni, contour net, pas d'ombre portée au sol ;
- même personnage dans toutes les vues : mêmes yeux, même côté pour les accessoires ;
- tête d'au moins 270 px de haut, et 500 px ou plus si possible [Inference].

Une **courte rotation filmée** de la tête aide à lever les contradictions entre les vues. La vidéo de Manaimovie en tire 24 images. [Non testé ici]

**Avant de commencer, vérifier la planche.** Celle de Mira change le côté de la queue de cheval et du foulard entre la face et le dos. Il faut faire trancher l'auteur, pas deviner.

## 4. Le relevé : grille, échelle, recalage

### 4.1 Poser la grille

Agrandir la zone 3 ou 4 fois et tracer une ligne tous les 20 px, une rouge tous les 100 px. **Les graduations sont celles de l'image d'origine**, pas de l'agrandissement. On copie donc directement ce qu'on lit.

![Grille de relevé de la tête, face et profil.](../images/03-grille-tete.jpg)

Fonction prête : `grille()` dans `scripts/planche.py`.

### 4.2 Passer des pixels aux mètres

Il faut trois nombres : l'axe vertical du personnage, la ligne du sol, l'échelle.

```text
x (m) = (X − axe) × échelle
z (m) = (sol − Y) × échelle        Y descend dans l'image, z monte
```

Pour Mira, corps : axe 1210, sol 910, échelle 0,00197 m par pixel. Un pixel vaut donc 2 mm : **aucun détail plus fin que 2 mm n'est lisible sur cette planche**, il faut un gros plan. [Mesuré]

![Grille du corps.](../images/02-grille-corps.jpg)

### 4.3 Quels points relever

- **Contours :** bord gauche et droit, tous les 10 à 15 px, plus serré là où la courbe tourne.
- **Repères :** sommet, sourcil, œil, nez, bouche, menton, oreille.
- **Coins :** sur une plaque ou un vêtement, chaque angle.
- **Séparer** tronc, bras et jambes. Garder les centres décalés au lieu de tout ramener à l'axe.

Un contour se lit aussi par programme : la figure est ce qui diffère du fond. Attention, ce contour inclut les oreilles, les cils et le cou. À ces niveaux, relire à la main.

### 4.4 Recaler les vues

Deux vues dessinées n'ont jamais exactement la même hauteur. On convertit chaque Y en hauteur relative entre le menton et le sommet, puis on compare.

![Mêmes repères dans les trois vues : ils ne tombent pas à la même hauteur.](../images/04-niveaux.jpg)

Pour Mira : tête de 276 px de face, 271 de trois quarts, 268 de profil. [Mesuré]

**Trouver l'angle du trois quarts.** Il n'est presque jamais écrit. On fait tourner le modèle à plusieurs angles et on garde celui où les iris et le menton tombent juste. Pour Mira, on a cru 42°, c'était 38°. [Testé]

### 4.5 Quand les vues se contredisent

Règle décidée par Louis :

- **Si les vues se contredisent, on garde un volume cohérent.** On ne cherche pas à les suivre toutes. Priorité à la face et au profil.
- **Si c'est la forme qui est fausse, on la corrige.**

Test pour savoir si c'est une contradiction : calculer où le point devrait être pour satisfaire deux vues, puis regarder si la troisième devient absurde. L'oreille de Mira aurait dû avancer de plus d'une demi-oreille : c'était bien le dessin qui se contredisait. [Mesuré, approximatif]

### 4.6 Le fichier de relevé

Le relevé est une **donnée**, pas du code. L'exemple `exemple/releve-tete.json` contient l'échelle, les axes des trois vues et les contours. Un artiste peut le corriger sans toucher au programme.

### 4.7 La procédure complète, pas à pas

Cette procédure est **obligatoire avant toute forme**. Deux essais de cheveux ont échoué en décembre 2026 parce qu'elle avait été sautée. Le code de référence est dans `modele/scripts/cheveux_releve.py` (projet Mira) : il fait exactement ce qui suit.

1. **Masques par couleur.** Fond, peau claire, peau dans l'ombre : trois couleurs relevées au pixel. Ce qui n'est ni fond ni peau est l'objet mesuré. Garder la peau reliée au visage, et retirer les reflets isolés.
2. **Afficher chaque masque en couleur sur le dessin**, et le regarder avant de continuer. On y voit tout de suite l'ombre du cou comptée comme cheveux, ou les yeux pris pour des cheveux. [Vécu]
3. **Séparer à la main ce que la couleur ne sépare pas.** La queue de cheval de Mira a la même couleur et le même trait que le reste. On la retire avec un polygone tracé sur la grille, vue par vue, puis on le vérifie à l'image. Un outil automatique qui échoue ne justifie jamais des valeurs inventées.
4. **Retirer les détails parasites.** Les yeux sont enlevés par des ellipses relevées à la loupe. Pour une **masse**, on efface ensuite les mèches fines par une ouverture morphologique, avec un disque de 15 px. Pour un **contour fin**, on n'efface rien.
5. **Recaler deux dessins différents.** Une planche peut avoir deux rangées à des échelles différentes : chez Mira, la tête nue et la tête coiffée. On relève quatre repères par vue, présents dans les deux rangées (iris, nez, menton, haut de l'oreille). On calcule la meilleure échelle et le meilleur décalage par moindres carrés, et on **affiche l'erreur restante de chaque repère**. Chez Mira, elle va de 2 à 13 px : un dessin d'IA n'est pas cohérent au pixel près. Ne jamais recaler sur deux points seulement, ni sur le bas du cou.
6. **Prolonger les interpolations.** `np.interp` bloque aux bornes : tout ce qui dépasse le crâne était ramené sur son sommet, et la calotte perdait sa hauteur. Utiliser une interpolation linéaire prolongée. [Vécu]
7. **Construire en colonnes.** Chaque colonne part du sommet et descend jusqu'à **son** bord. Le bord devient une courbe lisse. Découper ligne par ligne produit l'escalier vu sur les deux premiers essais.
8. **Contrôler ce qui se voit,** pas la silhouette remplie. On rend la tête et la pièce ensemble, de la plus loin à la plus proche. Puis on compare pixel par pixel aux cheveux du dessin : **rouge** pour la pièce en trop, **bleu** pour le dessin non couvert, **jaune** pour ce qui revient à une autre pièce. Donner un pourcentage par vue.
9. **Vérifier le contrôle lui-même.** Le contour du dessin doit tomber sur le dessin. Un contour rouge collé au bord de l'image veut dire que le recalage est faux, et que les chiffres ne valent rien. [Vécu]
10. **Dire quelle vue a servi au réglage.** Chez Mira, la face, le profil et le dos donnent les cotes, et le trois quarts règle la carrure de l'arrière. Le dos reste donc le seul contrôle indépendant.
11. **Marquer ce que le dessin cache.** Sous une queue de cheval, derrière un bras : rien à mesurer. Ne jamais laisser la forme suivre le bord d'un polygone de séparation : chez Mira, l'arrière des cheveux est devenu un mur droit. Remplir ces zones avec une autre source (Tripo), recalée sur des repères qui ne bougent pas, et étiqueter la valeur [Inference]. [Vécu]
12. **Lister les défauts locaux**, pas seulement un pourcentage. Chaque tache d'erreur, avec sa place et son type ; puis la corriger, ou la classer : contradiction du dessin, zone cachée, pièce à venir. Une pièce **en trop** n'est jamais excusée par une pièce à venir. [Vécu]
13. **Rendre aussi des vues sans dessin** (l'autre profil, un trois quarts arrière) et les regarder : aucun contrôle ne les mesure.
14. **Boucler seul** : corriger, relancer, jusqu'à ce que la liste soit vide ou trois tours. L'auteur ne doit pas avoir à trouver les défauts à la place de l'agent.

## 5. Proportions

Compter en **hauteurs de tête** (sommet du crâne au menton) avant tout le reste. Une tête trop grosse ruine un personnage plus sûrement qu'un détail manquant.

| Style | Têtes environ |
|---|---|
| Super-déformé | 2 à 4 |
| Enfant ou personnage mignon | 4 à 6 |
| Adulte stylisé | 6,5 à 8 |
| Héroïque | 8 et plus |

Ce tableau est un usage courant de dessin, pas une mesure de ce projet. **Relever sur le dessin.** Mira : environ 7,3 têtes, cheveux et talons compris. Sa version V12 n'en faisait que 5,3, hors cheveux : c'était son défaut principal. [Mesuré]

### Mesures du corps de Mira (V16) [Mesuré, profondeurs fausses]

**Attention : ce tableau a été fait sans aucun dessin de profil du corps.** Seules la face, le dos et la pose existaient. Quand les quatre planches du corps sont arrivées, les profondeurs se sont révélées fausses : buste trop avancé (5,2 cm au lieu de 1,4), taille trop épaisse (13,1 cm au lieu d'environ 9,5). Voir `syntheses/Mira-reference.md`, fiche P20. Garder les largeurs ; ne pas réutiliser les profondeurs.

Hauteur totale 1,77 m, queue de cheval et talons compris. Menton à 1,50 m.

| Hauteur (m) | Repère | Largeur (cm) | Profondeur (cm) | Largeur / hauteur totale |
|---|---|---|---|---|
| 1,450 | base du cou | 10,8 | 7,1 | 0,061 |
| 1,330 | buste | 23,4 | 19,9 | 0,132 |
| 1,215 | taille | 15,5 | 11,6 | 0,088 |
| 1,150 | ventre | 19,6 | 14,4 | 0,111 |
| 1,080 | haut des hanches | 26,1 | 17,9 | 0,148 |
| 1,030 | hanches | 29,5 | 20,4 | 0,167 |
| 0,985 | bassin | 30,8 | 20,0 | 0,174 |
| 0,930 | haut de cuisse, une jambe | 13,7 | 17,1 | 0,078 |
| 0,850 | cuisse, une jambe | 11,8 | 14,2 | 0,067 |

Les largeurs viennent du dessin. **Les profondeurs sont des choix**, faute de profil du corps dessiné, et ces choix étaient faux. C'est exactement ce que le chapitre 3 demande d'éviter : sans profil, on invente.

![Contour du modèle posé sur le dessin. À droite, le profil a été inventé.](../images/17-corps-superpose.jpg)

## 6. Le principe des anneaux

Un membre, un tronc, une tête, une mèche : tout est une **pile de boucles**. Chaque boucle a le même nombre de points que sa voisine, donc on les relie par des quadrilatères réguliers.

**Pourquoi pas une sculpture remaillée automatiquement ?** Le remaillage par voxels puis la réduction donnent des triangles sans ordre, qui s'écrasent aux articulations. Comparaison sur le corps de Mira, même pose et même budget : [Mesuré]

| | Remaillé et réduit | En anneaux |
|---|---|---|
| Triangles | 4 535 | 4 536 |
| Qualité médiane des triangles (1 = équilatéral) | 0,60 | 0,80 |
| Triangles écrasés en pose | 4,3 % | 0,0 % |

**Placer les points.** Deux moyens :

- **par formule** : la section est une ellipse ou une superellipse dont on connaît largeur et profondeur ;
- **par lancer de rayon** : on part de l'axe, on tire dans chaque direction et on garde le point touché sur une surface guide.

**Superellipse** : `|x/a|^n + |y/b|^n = 1`. Avec n = 2, c'est une ellipse. Plus grand, c'est plus carré. Plus petit, c'est plus pointu. Ce seul nombre décrit la rondeur d'une joue.

### Combien d'anneaux ?

![Un relief de 9 mm sur 12 mm de demi-largeur. Trop peu d'anneaux : il en reste la moitié.](../images/08-densite.jpg)

Les coudes de Mira étaient bien calculés, mais invisibles : la pointe tombait entre deux anneaux. **Règle : au moins trois anneaux sur un relief, dont un sur sa crête.**

| Zone | Écart entre anneaux |
|---|---|
| Milieu d'un membre | 3 cm |
| Genou, coude | 1 à 2 cm |
| Pli net (sous la fesse, l'aine) | 5 à 8 mm |
| Lèvres, nez | 2 à 3 mm [Inference] |

### Partir d'un modèle généré (Tripo et semblables)

Un générateur d'images vers 3D donne un bon **brouillon de volume**, pas un modèle de jeu. Celui de Mira : 4,9 millions de triangles, un seul bloc, sans couleurs ni textures. [Mesuré]

- L'utiliser comme **surface guide** pour le lancer de rayon, et pour les vues non dessinées.
- Le réduire à environ 100 000 triangles et le mettre à l'échelle avant de travailler.
- Le dessin garde la priorité : le générateur invente ce qu'il ne voit pas.
- Tout reconstruire en anneaux et en pièces séparées. [Proposition, pas encore testé]

**Contrôler le fichier reçu avant de s'en servir.** Les deux exports allégés de Mira contiennent des arêtes partagées par plus de deux triangles (6 et 64), des triangles d'aire nulle (1 et 31) et des bords ouverts. [Mesuré par Astra, recalculé à l'identique] Ils servent à regarder et à mesurer, pas à animer.

**À chaque version son usage :**

| Version | Sert à |
|---|---|
| sculpture dense | transitions douces entre les volumes |
| environ 50 000 triangles, pièces séparées | démonter, isoler, couper |
| environ 20 000 triangles | silhouette de loin |

Deux exports ne diffèrent pas seulement par leur nombre de triangles : la forme des mèches et le découpage changent aussi. On ne peut donc pas en déduire « combien de triangles il faut pour un visage ». Pour le savoir, réduire **un même modèle** de deux façons. (Astra)

**Reprendre le relief d'une sculpture dense.** Idée d'Astra, essayée sur le ventre et le pli du coude de Mira : on pose peu de points sur la sculpture, mais aux bons endroits. [Mesuré]

| Zone | Sculpture | Tripo allégé | Suffisant à l'essai |
|---|---|---|---|
| ventre | 43 215 triangles | 190, nombril effacé | 480, nombril et côtes lisibles |
| pli du coude | 4 983 | 42, pli effacé | 180, si les arêtes suivent le pli |

1. **Le placement compte autant que le nombre.** Au coude, une grille droite de 180 triangles rate le pli en V ; le même nombre posé le long du pli le garde.
2. **Copier aussi les normales** de la sculpture sur les points. À nombre égal, l'erreur d'ombrage baisse d'environ un tiers à moitié.
3. **Limites :** essai sur la vue de face, avec des triangles libres. Il reste à le refaire avec des anneaux raccordés et à plier le coude. [Non testé]
4. En rendu dessin à trois tons, un relief faible peut disparaître. Garder alors un trait peint en plus. [Inference]

## 7. La tête

C'est la partie la plus difficile et la plus regardée. **Une tête nue validée d'abord, puis les yeux, puis les cheveux.**

### 7.1 Des anneaux inclinés, pas des tranches plates

![Chaque anneau relie l'avant à un point plus haut à l'arrière. Son centre avance vers le menton.](../images/05-sections.jpg)

Une tête n'est pas une pile de tranches horizontales. En bas, la mâchoire remonte vers l'oreille : l'anneau du menton doit suivre cette pente. Chaque anneau relie donc un point du profil avant à un point du profil arrière situé plus haut.

Ce que ça apporte :

- **le profil suit le dessin par construction**, puisque ses points en viennent ;
- la mâchoire est une vraie ligne, pas un escalier ;
- le menton avance naturellement.

### 7.2 Qui donne quoi

| Vue | Ce qu'elle donne |
|---|---|
| Profil | position avant et arrière de chaque anneau |
| Face | largeur de chaque anneau |
| Trois quarts | rondeur de l'avant : l'exposant de la superellipse |

**Le trois quarts est la clé.** Face et profil peuvent être parfaits avec un visage faux : ils ne disent rien des joues.

### 7.3 Les étapes

1. Relever la demi-largeur de face, sans les oreilles.
2. Relever le profil avant **deux fois** : une ligne sans nez ni lèvres, et le vrai contour.
3. Relever le profil arrière : crâne, nuque, puis dessous de la mâchoire jusqu'au menton.
4. Poser 25 à 35 anneaux inclinés.
5. Régler automatiquement la rondeur sur le contour de trois quarts, par moindres carrés.
6. Ajouter nez et lèvres comme **reliefs étroits au milieu**. S'ils élargissent toute la section, le visage prend un museau.
7. Superposer dans les trois vues, puis regarder en gris.

![Résultat du script fourni. Colonne de droite : des tranches plates et de simples ellipses, pour comparer.](../images/06-tete-exemple.jpg)

`scripts/tete.py` fait tout cela depuis le fichier de relevé. Sur l'exemple, l'écart moyen au trois quarts est de **0,6 px**, contre **2,9 px** pour la version naïve, sur une tête de 276 px. [Mesuré]

Limites de cet exemple : pas de cou, pas d'oreille, nez simplifié, menton au bord de la plage autorisée pour la rondeur. Il démontre le principe, ce n'est pas une tête finie.

### 7.4 Relevé de la tête de Mira [Mesuré]

Demi-largeur de face, en pixels, axe X = 245. Un pixel vaut 0,82 mm.

| Y | 487 | 500 | 524 | 548 | 572 | 596 | 620 | 640 | 660 | 680 | 700 | 716 | 728 | 740 | 757 | 763 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| px | 3 | 54 | 81,5 | 96,5 | 104 | 105,5 | 102,5 | 95 | 88 | 81 | 73 | 64 | 53,5 | 40 | 15 | 4 |

Le reste est dans `exemple/releve-tete.json`.

### 7.5 Le cou et la nuque

- Tête et cou forment **un seul maillage**, sinon une cassure apparaît sous l'oreille. [Testé]
- De face, le cou **s'évase vers les épaules**. Affiné vers le bas, il paraît tordu. [Testé]
- Si un col ou un foulard traverse le cou, **élargir le tissu**, pas amincir le cou.
- L'ombre sous le menton se dessine en V, symétrique de face.

### 7.6 L'oreille

- Une dizaine d'anneaux, du dos de l'oreille vers le creux.
- Le bord avant **s'ouvre et se fond dans la joue**. Fermé, il ressemble à une coque collée.
- De face elle est arrondie, jamais triangulaire.
- Les plis fins peuvent être de simples traits posés sur un relief doux.

![Oreille : dessin, rendu, volume.](../images/14-oreille.jpg)

## 8. Yeux, sourcils, bouche

### 8.1 L'œil en quatre pièces

![Yeux : dessin en haut, modèle V19 en bas.](../images/12-yeux.jpg)

| Pièce | Forme | Piège |
|---|---|---|
| **Blanc** | coque en retrait derrière l'ouverture | collé en surface, il part sur le côté |
| **Iris** | **disque complet**, légèrement tourné vers l'extérieur (18° pour Mira) | coupé à la forme de l'œil, il devient faux de profil |
| **Paupière** | épaisseur du bord, trait fin côté nez, épais dehors | trop fine, le regard disparaît |
| **Cils** | quelques pointes effilées, très petites en bas | une masse uniforme écrase l'œil |

Avec un iris en disque, la vue de profil se règle presque seule : il devient étroit de lui-même. [Testé]

Ajouter ensuite, par couches décalées de 0,5 à 1 mm : ombre haute du blanc, iris foncé en haut et clair en bas, pupille, reflet.

**Garder l'ouverture réellement découpée** dans le visage si l'on veut un clignement. Piège rencontré : la découpe attrapait aussi des faces à l'arrière du crâne. Limiter la zone à l'avant.

### 8.2 Traits plats

Sourcil, bouche, narine et pli de paupière sont des **rubans effilés** posés sur la peau par lancer de rayon, à environ 1 mm. On donne une suite de points et une épaisseur par point : presque nulle aux bouts, maximale au milieu.

### 8.3 Tricher selon l'angle : tout l'œil change

Un dessin manga n'est pas un objet : l'œil, le sourcil et la bouche changent de forme quand la tête tourne. Un seul volume ne peut pas suivre toutes les vues.

**Ne corriger que les cils et les sourcils ne suffit pas.** C'était l'erreur de la V20. Astra a montré qu'il faut déformer tout l'œil : ouverture, blanc, iris, paupière et cils. La V21 reprend cette idée. [Testé, jugé très réussi par Louis]

**Construction :** bâtir l'œil cinq fois avec les mêmes sommets, chaque tracé étant relevé dans sa vue.

1. face ;
2. côté proche, trois quarts ;
3. côté proche, profil ;
4. côté lointain, trois quarts ;
5. côté lointain, profil.

Une clé de forme est la différence entre un état et la face. Le moteur la dose selon l'angle horizontal entre la caméra et la tête :

```text
a = |angle| en degrés
lisse(a) = q²(3 − 2q)  avec  q = borné(0, 1, (a − 15) / 23)
trois_quarts = lisse(a)            si a < 38, sinon (90 − a) / 52
profil       = borné(0, 1, (a − 38) / 52)
lointain     = lisse(a)            si a < 38, sinon 1
```

- **Rien ne bouge avant 15°**, sinon le personnage louche presque de face.
- La clé lointaine **reste à 1 jusqu'au profil**. Si elle retombe, les cils se détachent.
- Tester aussi les angles **entre** les dessins (20, 55, 72°) et des deux côtés : c'est là que ça casse.
- Livrer le fichier de face, clés à 0. Dans une vue libre qui ne pilote pas les clés, les yeux paraissent de travers : c'est un réglage, pas un défaut.
- Deux caméras simultanées demandent deux réglages. Plongée et contre-plongée : [Non testé].

À réserver aux traits dessinés. Une oreille ou un cou qui glisse risque de se voir. [Inference]

### 8.4 Le regard doit exister sans l'iris

Expérience d'Astra sur le Tripo 25 000 : on retire les pièces de l'œil, et l'expression reste lisible de face et à 38°. Elle vient de la pente des paupières, des sourcils et de l'orbite. L'iris ne donne que la direction. [Vu]

Pour trouver ce qui casse un regard, remettre les couches une par une, **sans bouger la caméra**, à 0, 38 et 90° :

1. l'ouverture seule, remplie d'une couleur unie, sans iris ni reflet, sans frange ;
2. les paupières, les cils et les sourcils ;
3. l'iris et les reflets ;
4. la frange.

La première étape où l'expression se perd est celle qu'il faut corriger. Noter la valeur des clés de forme à chaque vue, pour distinguer le volume de sa correction. [Proposition d'Astra, pas encore appliquée à Mira]

## 9. Le corps

![Corps V16 : 1 975 sommets, 1 920 faces.](../images/07-corps-anneaux.jpg)

### 9.1 Recette de topologie [Testé]

1. **Tronc :** 24 anneaux de 36 points, du bassin au cou. Colonne 0 devant, colonne 18 derrière : la symétrie est exacte.
2. **Bassin :** l'anneau du bas se sépare en deux. Trois points ajoutés sous l'entrejambe relient l'avant à l'arrière. Ils servent aux deux jambes.
3. **Épaule :** retirer un bloc de 4 colonnes sur 5 rangées. Le bord du trou a 18 points : c'est le premier anneau du bras.
4. **Membres :** anneaux perpendiculaires à l'axe du membre, pas horizontaux.
5. **Raccord :** sur 5 ou 6 anneaux, les points glissent de leur angle de départ vers une répartition régulière.
6. **Aisselle et aine :** relâcher les points (moyenne des voisins) puis les reposer sur la surface, une quarantaine de fois.

### 9.2 Reliefs : des bosses et des creux lisses

Chaque relief est une fonction en cloche ajoutée à la profondeur :

```text
déplacement = amplitude × exp(−((x−cx)/lx)²) × exp(−((z−cz)/lz)²)
```

Valeurs utilisées sur Mira, pour 1,77 m : [Testé]

| Relief | Amplitude | Largeur de la cloche |
|---|---|---|
| Coude, pointe arrière | +9 mm | 12,5 mm |
| Coude, creux avant | −2 mm | 12 mm |
| Sillon du dos | −8,5 mm | 11,5 mm |
| Muscles le long du dos | +3 mm | 16 mm |
| Omoplate | +4 mm | 22 × 35 mm |
| Fossettes du bas du dos | −3 mm | 10 mm |
| Fessier, volume | +11 mm | 50 mm |
| Pli sous la fesse | −8,5 mm | 8,5 mm |
| Pli sous le buste | −8,5 mm | 36 × 11 mm |
| Ligne du ventre | −2,6 mm | 7,5 mm |

**Un pli est court, un volume est large.** Le pli sous la fesse paraissait plat parce qu'il descendait en pente douce sur 2 cm. Il a fallu raccourcir la transition, pas augmenter la profondeur.

### 9.3 Mains et pieds

- **Main :** paume en 8 anneaux de 14 points, doigts en tubes à trois phalanges, pliure nette aux articulations. Doigts repliés de plus en plus de l'index à l'auriculaire : la main paraît détendue.
- Écarter légèrement les doigts, sinon ils forment un bloc vu de face. **Défaut encore présent sur Mira.**
- **Pied et botte :** construits à part, puis raccordés à la cheville.

## 10. Vêtements et accessoires

**Tout vêtement part du corps terminé.** Décider d'abord de sa famille :

| Famille | Exemple | Construction |
|---|---|---|
| Moulant | maillot, collant, gant | peau copiée, découpée, décalée |
| Sangle | ceinture, bretelle | ruban épais dont la hauteur dépend de l'angle autour du corps |
| Rigide | plaque, coque | points relevés, facettes plates, un seul os |
| Flottant | cape, écharpe, jupe | nappe de rangées, écartée du corps |
| Tube | botte, manche, bracelet | anneaux du membre, décalés |

### 10.1 Moulant : la peau découpée

![Les trois étapes du vêtement moulant.](../images/09-vetement.jpg)

Une bande de tissu séparée décroche et se déchire. La bonne solution, valable pour un maillot, un short ou un gant : [Testé]

1. Copier les faces de la peau.
2. **Réorienter toutes les faces vers l'extérieur.** Une jambe retournée crée un faux bord au milieu du tissu.
3. Écrire une **fonction de bord** : positive dedans, négative dehors. On combine plusieurs limites avec un minimum.
4. Couper chaque triangle exactement là où la fonction vaut zéro.
5. Décaler de 3 à 3,5 mm le long des normales.
6. Poser un ourlet en tube sur la chaîne de bord.

```python
# ceinture de tissu entre deux hauteurs, limitée au tronc
dedans = lambda p: min(haut - p[2], p[2] - bas, 0.12 - abs(p[0]))
sommets, faces, bord = vetement(V, F, dedans, jeu=0.0035)
```

Pour une échancrure, `bas` devient une courbe de `x`. Le bord se dessine alors comme sur le croquis, sans dépendre du maillage de la peau.

### 10.2 Plaques et coques

![Treize points relevés suffisent pour une coque à facettes.](../images/11-plaques.jpg)

Relever les angles, donner à chacun un écart à la peau (5 à 15 mm), relier en triangles **sans lissage**. Poser le galon en tube fin sur les arêtes.

### 10.3 Valeurs utiles [Testé]

| Pièce | Valeur |
|---|---|
| Tissu moulant | 3 à 3,5 mm de la peau |
| Botte | 5,5 mm |
| Bracelet | 5 mm de jeu, section qui suit l'avant-bras |
| Ceinture | 26 mm de haut, 6 mm d'épaisseur |
| Galon | 2,6 à 3,3 mm de rayon |
| Cape | jamais à moins de 9 mm de la peau |

Une sacoche se **pose contre** ce qui la porte, avec des pattes autour de la ceinture. Sinon elle flotte.

## 11. Cheveux

![Coque de Mira, étape 1 : le dessin, le rendu gris, le contrôle (rouge en trop, bleu non couvert, jaune réservé à la frange).](../images/14-cheveux-coque.jpg)

**On mesure avant de placer quoi que ce soit** : le relevé de 4.7 reste obligatoire. **Mais la méthode de construction n'est pas tranchée** (25 décembre 2026). La coque, essayée sur Mira, colle aux dessins et ne contient aucune mèche : impossible à animer ou à soulever. Elle est classée échouée dans l'arbre de l'atelier (`atelier/ARBRE.md`, noeud `cheveux`).

**Leçon générale.** Une forme qui colle à toutes les silhouettes peut être construite de travers. Un contrôle de silhouette ne suffit pas : il faut aussi un contrôle de structure (cacher une couche et vérifier ce qui reste dessous, soulever une mèche).

**Branches candidates, à départager par Louis** (détail et sources dans `atelier/REFERENCES-DIFF.md`) :
- une sous-couche plaquée faite de mèches, puis des rubans par-dessus (vidéo Sorin) ;
- des courbes guides avec largeur, épaisseur et torsion par point (Manaimovie, `character-3d`, guides A, B, C d'Astra) ;
- des métaballes ou des SDF, si la matière de Mira l'exige (Astra) ;
- une forme générée puis refaite, pour le volume d'ensemble seulement.

Les sections 11.1 et 11.2 décrivent la branche coque, gardée comme trace de ce qui a été essayé.

### 11.1 Les pièces, dans l'ordre (branche coque, échouée)

1. **La coque** : une seule surface, du sommet au bord bas des grandes masses. Pas de queue, de frange ni de mèches.
2. **La frange** : une pièce à part, posée devant la coque. Sur le dessin, c'est elle qui couvre le front et parfois un œil.
3. **Les mèches** des côtés et de la nuque, par-dessus la coque.
4. **La queue de cheval**, s'il y en a une.
5. **Les pointes**, qui découpent le bord.

On montre la coque seule, puis on attend l'accord avant la frange.

### 11.2 La coque (branche échouée, instruments gardés)

- **Relevé :** masse des cheveux sur chaque vue, queue retirée, mèches fines effacées (4.7).
- **Cotes à chaque hauteur :** côtés pris sur la face **et** le dos, avant et arrière pris sur le profil.
- **Carrure :** chaque coupe est une superellipse. Le trois quarts dit si l'arrière est rond ou carré. Pour Mira, l'exposant vaut 2,4 devant et 4 derrière ; le trois quarts demanderait 6. [Mesuré]
- **Jamais dans le crâne :** à chaque point, le rayon reste au moins 2,5 mm au-dessus de la tête. On le revérifie après le lissage.
- **Bord bas :** une hauteur par angle autour de la tête, relevée sur les masques. Là où une oreille est visible, le bord remonte au-dessus d'elle : c'est une encoche.
- **Devant :** sous le haut du front, la coque vient se poser sur le crâne. Le volume dessiné devant le visage appartient à la frange, pas à la coque.
- **Lisser :** les contours d'un dessin de cheveux sautent de quelques pixels d'une ligne à l'autre. On les lisse en hauteur, puis on lisse le rayon autour de la tête.

### 11.3 Mèches, frange, queue

- **Une mèche** : 5 à 8 points `(x, y, z, demi-largeur)`, une courbe lisse, une section aplatie (épaisseur environ 0,34 fois la largeur).
- **Forme** : racine étroite, milieu large, pointe fine. Une mèche de largeur constante fait saucisse.
- **Courbes :** dans le code, une courbe de Catmull-Rom passe par les points relevés. Pour qu'un humain la retouche, on la convertit en Bézier : ses poignées se tirent à la souris dans Blender. Les deux sont aussi lisses l'une que l'autre.
- **Pas de tubes posés au hasard.** Une mèche part d'une ligne tracée sur le dessin, jamais d'une position inventée.
- **Queue** : courbe guide et section qui varie en taille **et** en inclinaison (Manaimovie : 14 points de guidage). Pour une queue liquide comme celle de Mira, les pointes s'étirent et se détachent en gouttes.

### 11.4 Ce qui a raté sur Mira, et pourquoi

| Essai | Ce qu'on a vu | Cause |
|---|---|---|
| 1 | casque, tentacule, front en escalier | aucune mesure ; tubes à 5 cm du crâne ; calotte découpée dans les triangles de la tête |
| 2 | champignon, écart de 130 à 190 px | queue non séparée, valeurs inventées « à l'œil » ; contour de contrôle hors de l'image ; bord découpé ligne par ligne |
| 3 | carré reconnaissable | procédure 4.7 suivie : masques regardés, queue retirée à la main, recalage sur quatre repères, contrôle de ce qui se voit |
| 4 | 0 défaut de silhouette ; refusée par Louis : « travailler par groupes de mèches » | méthode de la tête appliquée par réflexe, sans étudier les références ; aucune mèche dans le volume |

**Résultat de l'essai 3** [Mesuré] : coque en trop 0 à 2 % de face, de trois quarts et de profil, 6 % de dos. Cheveux dessinés non couverts, hors frange : 8 % de face, 9 % de trois quarts, 19 % de profil (frange avancée devant le front, mèches derrière l'oreille), 5 % de dos.

## 12. Rendu façon dessin

![Le volume, deux versions des tons, la carte d'ombre, puis l'image finale.](../images/15-rendu.jpg)

1. **Tons à seuil :** on compare l'orientation de la surface à la lumière. Sous le seuil, couleur d'ombre ; au-dessus, couleur de base ; très au-dessus, couleur claire. Pas de dégradé.
2. **Reflet à seuil :** une tache nette, seulement sur les matières brillantes.
3. **Contour :** copie du modèle gonflée d'environ 3 mm, faces retournées, noire. Plus fine, ou absente, autour des yeux et de la bouche.
4. **Ombre portée :** calculée à part, puis utilisée pour choisir la version « ombre » de l'image.
5. **Visage :** normales simplifiées, comme si la tête était un ovoïde. Sinon le nez et les joues créent des taches.

Exemple de palette, peau de Mira : ombre `3FAE93`, base `74D9B4`, clair `8DE6C6`, reflet `E9FFF6`.

**Toujours juger d'abord en gris.** Le rendu cache les défauts de volume, et il en crée d'autres.

Le format `.glb` transporte la géométrie, les couleurs de sommets, les os et les clés de forme. **Il ne transporte pas ce rendu** : il faut le réécrire dans le moteur.

## 13. Contrôler

![Contrôle de la V18 : traits du dessin en rouge, volume en gris.](../images/13-controle.jpg)

**Une planche unique, toujours la même :** face, trois quarts, profil, dos, caméra sans perspective, cadrage fixe. En haut le rendu avec les traits du dessin, en bas le gris.

| Contrôle | Repère |
|---|---|
| Contour du corps | écart sous 2 % de la hauteur [Proposition] |
| Contour de la tête | 1 à 2 px sur 276 est atteignable [Mesuré] |
| Trois quarts | **obligatoire** |
| Yeux | largeur et hauteur d'iris dans chaque vue |
| Vêtement | aucune traversée de la peau |
| Maillage | faces orientées, pas de trou, pas d'arête à trois faces |
| Budget | triangles totaux et par pièce |

**Ce que la mesure ne prouve pas.** Si un contour a servi à régler le modèle, son bon score n'est pas une preuve. Garder une vue qui n'a pas servi au réglage, ou demander l'avis de l'auteur.

**Le contour noir ajoute de la largeur.** Il se pose à l'extérieur du volume. Mesurer la géométrie sans lui, sinon on croit la tête trop large et on l'amincit à tort. [Testé]

**La superposition peut mentir.** Sur la V18, les traits rouges posés sur le visage cachaient des lèvres plates. Regarder aussi l'image sans les traits.

### Budget de triangles

Mira vise 50 000 à 70 000 triangles au maximum, avec une version allégée à 25 000 si le jeu en a besoin. La V16 en a 27 538. Ce sont des choix de projet : fixer le budget selon le moteur, le nombre de personnages à l'écran et la distance de vue.

**Regarder où part le budget, pas seulement le total.** Sur le Tripo 25 000, onze petites gouttes coûtent 5 116 triangles, soit 9,9 % du modèle, plus que les deux bottes. Avec des sphères de 80 triangles, il en resterait 880. [Mesuré par Astra ; l'effet à l'écran reste à voir] Compter par pièce avant de réduire partout.

## 14. Squelette et expressions [Non testé]

Rien de ce chapitre n'a été validé sur Mira.

- Tester une **flexion** (genou, hanche, bras levé) dès que le corps est fait, avant le costume.
- Donner aux vêtements moulants les mêmes poids que la peau dessous.
- Attacher chaque plaque rigide à un seul os.
- Prévoir des chaînes d'os séparées pour cheveux, écharpe et cape.
- Clés de forme minimales : clignement, bouche ouverte, sourire, « profil » pour bouche et sourcils.

Repères des vidéos étudiées : 110 os annoncés pour la religieuse, 105 os et 29 variations d'expression pour la femme-chat.

## 15. Les erreurs et leurs remèdes

Chaque erreur a été commise sur Mira. Sa fiche, dans `syntheses/Mira-reference.md`, raconte comment on l'a vue, les fausses pistes, la solution en détail et la preuve.

| Ce qu'on voit | Cause trouvée | Remède | Fiche |
|---|---|---|---|
| Personnage enfantin | tête trop grosse | compter les têtes, reproportionner | P01 |
| Bon de face, gênant de profil | profil inventé | demander une planche | P03 |
| Bon de face et de profil, faux de trois quarts | rondeur des joues non réglée | régler l'exposant sur le trois quarts | P09 |
| Museau | nez et lèvres élargissent la section | reliefs étroits au milieu | P11 |
| Menton interminable | règle générale appliquée au lieu du dessin | tracer au pixel | P04 |
| Coudes invisibles | anneaux trop espacés | un anneau sur la crête | P06 |
| Pli mou | transition trop longue | la raccourcir | P06 |
| Tissu déchiré, nœud au milieu | faces retournées sur une moitié | réorienter avant de couper | P05 |
| Tissu qui décroche | bande séparée du corps | découper la peau | P05 |
| Zones noires ou transparentes | normales inversées sur maillage ouvert | réorienter chaque morceau séparément | partie 5 |
| Bracelet traversé | section ronde sur un bras ovale | suivre la section du membre |  |
| Tête creuse vue de dos | arrière supprimé pour économiser | crâne fermé |  |
| Œil faux de profil | iris collé à la peau | disque séparé |  |
| Cassure sous l'oreille | tête et cou en deux maillages | un seul maillage | P13 |
| Cou tordu | aminci pour éviter le foulard | évaser le cou, élargir le tissu | P14 |
| Yeux de travers presque de face | clés de forme réglées pour un autre angle | piloter les clés par la caméra, zone neutre jusqu'à 15° | P18 |
| Œil faux de profil malgré de bons cils | seuls les cils et sourcils changent | déformer tout l'œil | P19 |
| Bandes sur la joue | découpe qui touche l'arrière du crâne | limiter la zone |  |
| Cheveux en casque | mèches posées sans mesure, trop loin du crâne | relever la masse, construire une coque (11.2) | P27 |
| Bord en escalier | découpe ligne par ligne, ou dans les triangles d'un autre maillage | colonnes qui descendent chacune jusqu'à leur bord | P27 |
| Écart énorme annoncé comme « timide » | valeurs inventées quand la mesure automatique échouait | séparer à la main, ne jamais inventer (4.7) | P27 |
| Contrôle qui ne contrôle rien | contour du dessin mal recalé, collé au bord de l'image | regarder le contrôle avant de lire ses chiffres | P27 |
| Haut des cheveux tassé | interpolation qui bloque aux bornes | interpolation prolongée | P27 |

## 16. Adapter à un autre personnage

| Ce qui change | Ce qui reste |
|---|---|
| relevé, proportions, exposants, reliefs, palette, budget | grille, recalage, anneaux, superposition, ordre des étapes |

- **Carrure large :** plus de colonnes au tronc, épaules plus basses et trou de bras plus grand. Reliefs plus larges, pas seulement plus hauts.
- **Enfant ou style mignon :** tête plus grosse, reliefs du corps presque nuls, articulations peu marquées.
- **Visage réaliste :** cette méthode donne la base. Il faut ensuite des boucles autour des yeux et de la bouche, et de la sculpture. [Inference]
- **Oreilles d'animal, cornes, queue :** ce sont des membres : une ligne centrale et des sections.
- **Créature à quatre pattes :** même tronc en anneaux, quatre trous au lieu de deux. [Non testé]
- **Armure complète :** construire quand même le corps dessous, au moins simplifié. Il porte les pièces et sert aux poids.
- **Personnage asymétrique :** modéliser symétrique, puis casser la symétrie à la fin.

## 17. Travailler avec une IA sans se ruiner

- **Un seul modeleur à la fois.** Un second peut relire, coder le moteur ou produire les planches.
- **Geler ce qui est validé**, et l'écrire.
- **Une passe, une planche, un accord.** Grouper les retours.
- **Nouvelle conversation par grande étape.** L'essentiel est dans les notes, pas dans l'historique.
- **Donner le fichier de relevé et les scripts**, pas seulement des images.
- Décrire ce qui choque avec un **contour dessiné sur la capture** : c'est ce qui a le mieux marché avec Louis.
- **Un agent qui démarre à froid n'a que ce qui est écrit.** Avant de lui confier une étape nouvelle, vérifier que sa procédure existe noir sur blanc, avec le script de référence. Les deux échecs des cheveux venaient d'un chapitre qui disait « placez des mèches » sans dire « mesurez d'abord ».
- **Demander les images intermédiaires** : masques, polygones, recalage. Une erreur s'y voit en une seconde, alors qu'elle se cache dans un chiffre.
- **Refuser un bilan sans planche superposée**, et regarder la planche avant le texte. Un agent juge souvent son travail trop gentiment.
- **Effort de raisonnement :** le relevé est l'étape qui demande le plus de soin. Ne pas l'économiser. [Inference]

Demande type :

```text
Lis references/guide.md. Personnage : [nom, style, moteur, budget].
Planches jointes : [liste]. 
Étape demandée : [une seule].
Déjà validé, à ne pas toucher : [liste].
Livre une planche de contrôle : face, trois quarts, profil, dos, en gris et
en rendu, avec les traits du dessin. Dis ce qui reste faux. Attends mon accord.
```

## 18. Un outil pour réunir développeur et artiste [Proposition]

L'idée d'Astra a un bon point d'appui : **le fichier de relevé est le terrain commun.** L'artiste y pose des points sur son dessin, le développeur génère le modèle depuis ce fichier, et chacun voit l'effet de l'autre.

**Écrans**

1. **Planche :** charger l'image, placer l'axe, le sol, l'échelle, les vues.
2. **Relevé :** cliquer les contours et les repères, avec grille et loupe.
3. **Accord des vues :** l'outil signale les contradictions, l'artiste tranche.
4. **Volume :** modèle en direct, traits du dessin par-dessus, angle libre.
5. **Pièces :** bords de vêtement tracés à la main, mèches en points et largeur.
6. **Validation :** l'artiste entoure un défaut, gèle une zone, commente.

**Règles de conception**

- Données en texte lisible, avec numéro de version, unités et source de chaque valeur : relevée, inventée ou validée.
- Le calcul reste séparé de l'interface, donc utilisable en ligne de commande et par une IA.
- Une zone gelée refuse toute modification au-delà d'un seuil affiché.
- Chaque export garde la planche de contrôle qui l'accompagne.
- Un fichier reçu d'un tiers est lu comme une donnée. Il n'est jamais exécuté.

**Première version utile :** écrans 1, 2 et 4, pour la tête seule. Les scripts fournis font déjà le calcul ; il manque l'interface.

**À décider avant de coder :** application de bureau ou page web, langage, lien avec Blender, format d'échange avec le moteur.

## 19. Les scripts fournis

| Fichier | Rôle | Dépend de |
|---|---|---|
| `scripts/planche.py` | grille, masque, lecture de contour, conversion | numpy, opencv |
| `scripts/tete.py` | relevé vers tête en anneaux, export `.obj` | numpy, scipy |
| `scripts/superposer.py` | planche de contrôle à trois vues | les deux, et `rendu2d.py` |
| `scripts/rendu2d.py` | petit rendu sans Blender | numpy, opencv |
| `scripts/formes.py` | courbe, membre, mèche, vêtement découpé, orientation, silhouette | module `bpy` de Blender |
| `exemple/` | planche, relevé et tête obtenue | |

```text
python3 scripts/tete.py exemple/releve-tete.json tete.obj
python3 scripts/superposer.py exemple/releve-tete.json exemple/planche-tete.png controle.jpg
```

## 20. Petit glossaire

- **Anneau :** boucle de points autour d'une forme.
- **Quad :** face à quatre côtés.
- **Normale :** direction vers laquelle une face regarde.
- **Topologie :** la façon dont les points sont reliés, indépendamment de la forme.
- **Superellipse :** ovale dont on règle la rondeur avec un exposant.
- **Lancer de rayon :** tirer une ligne et garder le point touché.
- **Clé de forme :** déformation enregistrée, que le moteur dose de 0 à 1.
- **Coque inversée :** copie gonflée et retournée qui dessine le contour.

## 21. Ce qui n'est pas réglé

Doigts, traits du coude, cheveux sur la nouvelle tête, squelette et animation. Les chapitres concernés seront à compléter quand Louis aura validé ces parties.

## Sources

- Dessins et planches de Mira fournis par Louis, dont la planche de tête produite avec Astra.
- Skill `character-3d` (CheshireMew, licence MPL-2.0), `references/alignment.md` : recalage sur des repères fixes, classement des écarts, zones cachées laissées ouvertes. Idées reprises, pas de code.
- Étude des deux Smart Mesh par Astra, 21 décembre 2026 : regard sans iris, budget des gouttes, défauts des fichiers.
- `syntheses/Mira-reference.md` : le cas de Mira, problème par problème.
- Notes du projet « modelisation », versions V12 à V19, dont les V17 à V21 réalisées dans une autre conversation Claude.
- Vidéo low poly de 37 s (religieuse) et vidéo Manaimovie de 4 min (femme-chat), fournies par Louis. La seconde a été vue par images, sans le son.
- Tutoriels d'Inari Sensei, utilisés comme vérification et non comme règle.

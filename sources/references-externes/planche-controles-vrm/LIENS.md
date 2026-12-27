# Planche de contrôles d'un modèle VRM anime

Trouvée par Louis le 27 décembre 2026, origine non notée. Planche de travail
d'un modeleur japonais sur un personnage anime (cheveux courts noirs, style
VRM). **Ce n'est pas une référence de construction de mèches : c'est une
référence de CONTRÔLES.**

Ce qu'elle montre, case par case :

| Case | Ce que c'est | Ce qu'on en retient |
|---|---|---|
| `shape` | normales affichées en couleur | repère les plats et les cassures que le rendu gris cache |
| `jaw_compare`, `head_compare`, `compare2` | la même tête en 4 ou 5 angles, sur 3 lignes : avant, dernière version, version en cours | **une ligne par version, un angle par colonne** : on voit l'évolution d'un coup |
| `gap` | carte de distance en fausses couleurs entre deux états | mesure un écart sans le lire en chiffres |
| `parts`, `head_parts` | le modèle décomposé : tout, corps, visage, cheveux, yeux | c'est notre contrôle `decomposition` |
| `jaw_dent` | zoom sur un défaut, entouré en rouge, vu en couleur et en gris | la bonne façon de montrer un défaut local |
| `peek` | le visage seul, sans cheveux, sous 6 angles | ce que les cheveux cachent |
| `hidden` | masque noir et blanc de la silhouette des cheveux | notre masque de relevé |
| `bangs` | la frange, avec deux cartes de gradient et deux masques | des dégradés le long de la mèche, pas une couleur unie |
| `hair_tex` | l'atlas de texture des cheveux | les cheveux sont texturés, pas seulement modelés |

Ce qui est directement utile pour Mira :

- La grille **versions × angles** est meilleure que nos planches actuelles :
  elle met l'ancienne et la nouvelle version côte à côte au même angle.
- `peek` et `hidden` confirment nos contrôles existants.
- `bangs` rappelle qu'une mèche porte un **dégradé le long de sa longueur**.
  Sur la planche de Mira, les racines sont presque noires et les pointes vert
  menthe clair : ce n'est pas qu'une couleur, c'est une information de forme.

Ce qu'elle ne dit pas : comment les mèches sont construites. Aucune vue de
maillage, aucune courbe guide.

## Le propos du fil d'origine, rapporté par Louis

L'auteur hésitait à partager sa méthode. Son idée, en une phrase : se servir
d'OpenCV pour **donner au modèle de langage une vision qui perçoive aussi la
profondeur**, et non seulement la silhouette.

C'est le point à retenir, et il nous manque. Nos contrôles comparent des
**masques plats** : un pourcentage en trop, un pourcentage manquant. Deux
formes très différentes peuvent donner le même masque — c'est exactement
l'échec de la coque, 0 % de défaut de silhouette et structure fausse.

Les deux cases `shape` et `gap` sont la réponse :

- **`shape`** affiche les **normales** en fausses couleurs. Un plat devient une
  grande zone d'une seule teinte ; une cassure, une frontière nette. C'est le
  seul contrôle qui aurait montré d'un coup d'œil les « grands pans plats » et
  les « murs droits » que Louis a dû repérer lui-même depuis l'essai 7.
- **`gap`** affiche une **distance** en fausses couleurs. Un écart se voit et
  se situe, au lieu d'être résumé par un pourcentage.

[Inference] Les deux sont peu coûteux : Blender sait déjà sortir une passe de
normales et une passe de profondeur, et `cheveux_rendu.py` fait déjà le rendu.
À ajouter aux contrôles avant le prochain essai de construction.

# La calotte et les mèches, montrées pièce par pièce

Vidéo transmise par Louis le 27 décembre 2026, 1 min, 720 × 1280. Un modeleur
montre sa chevelure **colorée par pièce, maillage apparent**, sous plusieurs
angles.

**C'est la référence la plus directe du dépôt pour la structure d'une
coiffure.** Aucune autre ne montre à la fois le découpage en pièces, le
maillage et leur recouvrement.

## Ce qu'on y voit

- **La calotte, en bleu** : une nappe continue qui couvre tout le crâne, en
  quadrilatères réguliers, avec une **rosace au sommet** — l'épi — d'où partent
  des bandes qui descendent en éventail. Elle est une seule pièce et elle porte
  toute la couverture.
- **La frange, en vert** : des mèches séparées, larges, posées **par-dessus** la
  calotte et se recouvrant entre elles.
- **Les mèches de côté**, en rose et jaune : chacune une pièce distincte, d'où
  les couleurs différentes.
- De dos : la calotte bleue est continue, plissée radialement depuis l'épi, et
  **la queue part de cette rosace**.

## Ce que ça change pour nous

```
= calotte continue sous des meches separees                → confirme DECISIONS.md:22 et la video Sorin
= l'epi est une rosace au sommet, pas un point abstrait    → confirme sources/astra/8-raie-dessus
+ la calotte est UNE piece, large, qui couvre tout         → nos essais 16 et 17 la fragmentaient
+ les meches de devant se recouvrent LARGEMENT             → l'erreur de l'essai 16 : largeurs bornees
+ une couleur par piece pour lire le decoupage             → a reprendre dans cheveux_rendu.py
~ le nombre de pieces visibles est faible : une dizaine    → nos 43 meches de l'essai 17 etaient trois fois trop
```

Le dernier point est celui qui coûte le plus cher. L'essai 17 posait 43 mèches
réparties mécaniquement ; cette référence en montre une dizaine, larges et
lisibles, plus une calotte. La densité n'est pas un détail de réglage : c'est
ce qui distingue une coiffure d'un artichaut.

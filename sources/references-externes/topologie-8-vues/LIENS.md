# Topologie d'une chevelure anime, vue sous huit angles — dont le DESSUS

Trouvée par Louis le 27 décembre 2026. Fil de `L_ARCH_01` sur X
(`https://x.com/L_ARCH_01/status/2136502974646259902`), texte traduit au
moment de la copie dans `tmp/tweet-generation-opus.md`. Le même auteur que la
référence `bezier-meches/`.

| Fichier | Ce que c'est |
|---|---|
| `topologie-8-vues.jpeg` | **La pièce maîtresse** : le maillage d'une chevelure courte, vu de face, trois quarts droit et gauche, profil droit et gauche, dos, **dessus (真上)**, et de dessous-derrière (後ろの下から) |
| `expressions-maillage.jpeg` | 16 expressions du visage en fil de fer, face et trois quarts — pour le visage, pas pour les cheveux |
| `rendu-tournant.mp4` | le même modèle fini, en rotation |

## Pourquoi elle compte plus que tout le reste

**C'est la première référence du dépôt qui montre une vue du dessus d'une
chevelure.** Les dessins de Mira n'en ont pas (`sources/dessins/planche-tete.png`
a quatre vues : face, trois quarts, profil, dos), et l'étude d'Astra
`sources/astra/8-raie-dessus/` est une image générée, pas un relevé. Cette
question — comment les mèches s'organisent vues de haut — était ouverte depuis
le 25 décembre.

## Ce qu'on y lit

**Vue du dessus.** La chevelure est **une seule nappe continue** dont les
quadrilatères rayonnent en éventail depuis un point du sommet. La raie s'y voit
comme la ligne où l'éventail se partage. Aucune mèche séparée sur le dessus.

**Vue de dos.** La même nappe, en grille régulière, **lisse et sans couture**.
Le bord bas est découpé en pointes triangulaires. Pas de mèches distinctes.

**Vue de dessous-derrière.** La nappe est **ouverte** par en dessous : c'est une
surface, pas un volume fermé.

**Vue de face.** Là, et là seulement, la frange est faite de **pièces séparées**
qui se recouvrent, avec des longueurs inégales.

## La conclusion, qui tranche une question ouverte

```
arriere + dessus  = UNE nappe continue, bord bas festonne
frange + cotes    = des pieces separees, posees par-dessus
```

C'est exactement la structure de la vidéo Sorin lue à `atelier/essai-6.md:9`
(« une première couche épouse le crâne, puis de larges mèches partent de la
raie »), et c'est ce que fait l'essai 14 pour l'arrière
(`modele/scripts/cheveux_arriere.py`). **La nappe à sillons n'était donc pas une
invention : c'est la pratique.**

```
= nappe continue derriere, pieces separees devant       → confirme l'essai 14 et la branche sous_couche_et_rubans
+ une VUE DU DESSUS d'une chevelure, enfin              → la question ouverte depuis le 25 decembre
+ de dessus, les quads RAYONNENT d'un point du sommet   → la raie est la ligne de partage de l'eventail
+ la nappe est OUVERTE par-dessous, c'est une surface   → pas un volume ferme : notre coque avait tort
+ bord bas festonne sur la nappe, pas des meches        → confirme les dents mesurees dans carte-cheveux.md
- son personnage a des cheveux plus simples que Mira    → pas de queue de cheval, pas de barrette, pas de meche de tempe
```

## Et la question de Louis sur les vidéos rotatives

Louis demande comment d'autres obtiennent un personnage à partir d'une seule
vidéo tournante. Réponse de l'auteur lui-même
(`tmp/tweet-generation-opus.md:23-25`) : **il ne part pas d'une vidéo, il la
fabrique.** La planche trois vues passe dans MiniMAX Image, un LoRA d'orbite
360° en tire une rotation, et c'est cette rotation qui est donnée au modèle.

Autrement dit, ils se donnent **plus de vues**. C'est précisément ce qui nous
manque, et c'est une piste à part entière — avec la réserve d'usage du dépôt :
une vue générée est une supposition, jamais une référence contre le dessin
(`atelier/arbre.json`, règle `references_generees`).

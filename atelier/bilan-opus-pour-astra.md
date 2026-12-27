# Bilan d'Opus sur les cheveux — où j'échoue, et pourquoi

Écrit le 27 décembre 2026 à la demande de Louis, pour qu'Astra puisse débloquer.
Branche `opus/hierarchie-cheveux`, 23 commits depuis `main`, arbre propre.

Je raconte les échecs, pas les réussites. C'est ce qui est utile.

---

## 1. Le résultat en une phrase

**Trois essais de coiffure (14, 16, 17), aucun acceptable.** Louis les a jugés
« je ne pige rien », « on dirait qu'elle a un cancer », « des trous comme s'il
manquait des cheveux », « ça ne ressemble à rien, surtout pas au dessin ».

Et à la fin de la session, en cherchant pourquoi, j'ai ouvert
`planches/Mira-tempe-controles.png` sur la branche `astra/frange-flux` : **il y
a Mira coiffée, sous huit angles, à un niveau sans commune mesure avec tout ce
que j'ai produit.** J'ai reconstruit depuis zéro, trois jours durant, une chose
qui existait déjà et en mieux.

---

## 2. Ce que j'ai produit, et ce que chacun a raté

### Essai 14 — la masse arrière en « nappe à sillons » → **échec**

Une seule surface creusée de six sillons, censée éviter à la fois le bloc et les
boudins. En réalité : **l'enveloppe mesurée de la coque, posée en surface**.
C'est une coque. Louis l'avait refusée le 24 décembre, et le 25 il avait tranché
(`DECISIONS.md:22`) que la coque ne servirait plus que de volume cible invisible.

Je l'ai ressortie en l'appelant « nappe », rangée sous la branche
`guides_et_sections`, et justifiée par une référence externe
(`topologie-8-vues`, un autre personnage aux cheveux plus simples) **contre une
décision de Louis**. La règle du dépôt dit l'inverse : `DECISIONS.md` gagne
contre toute source.

### Essai 16 — 21 mèches, couche fine → **partiel, refusé**

Structure juste (celle de `DECISIONS.md:22`, déjà codée dans
`cheveux_meches.py` depuis le 25 décembre et que je n'ai pas réutilisée).
Exécution ratée : mèches en amande, trous, hérissement.

### Essai 17 — 43 mèches posées par Blender → **partiel, refusé**

Meilleure couverture, mais hérissé, zigzag de pointes aux sourcils, frange
indistincte. Queue ajoutée en fin de session : elle **flotte à côté de la tête**.

---

## 3. Les erreurs qui reviennent — c'est le plus utile

### A. Croiser deux vues indépendantes en supposant qu'elles décrivent le même point

**Trois fois, dont deux après l'avoir moi-même diagnostiqué.**

- Essai 15, mèche `A3` : la face montre son bord latéral, le profil son bord
  avant. Les apparier par la hauteur donne une mèche courte et décalée de cent
  pixels. Corrigé : la face fait foi, la profondeur vient du crâne.
- Essai 17, la queue : le profil la fait monter haut au-dessus de l'attache, le
  dos presque pas. Apparier par la hauteur puis par la longueur d'arc échoue des
  deux façons. La queue finit à côté de la tête.

La méthode `cheveux_coque.cibles()` marche pour une **enveloppe** — les deux
vues y décrivent le même bord. Elle ne marche pour aucune **pièce**.

### B. Réimplémenter en numpy ce que Blender fait nativement

Chaque réimplémentation a eu son bug :

- un **cylindre** dépassait du crâne sur les sept vues : la couche partait du
  sommet des *cheveux* (Y 455) et non du *crâne* (488), et faute de coupe là-haut
  le rayon tombait sur sa valeur de secours ;
- des **antennes** : les mèches posées sur l'enveloppe mesurée, qui borne toute
  la coiffure et s'évase bien plus bas que le crâne ;
- des **amandes** effilées aux deux bouts.

Aucun de ces trois défauts n'existe quand Blender pose la géométrie.
`modele/scripts/cheveux_blender.py` fonctionne maintenant (courbe de Bézier,
`bevel_object` en croissant, `taper_object`) — **mais il ne corrige pas de
mauvaises données**, c'est le point suivant.

### C. Traiter le recouvrement comme un défaut

J'ai écrit dans `atelier/carte-cheveux.md` : *« une mèche ne peut pas dépasser
sans recouvrir sa voisine »*, et j'ai borné chaque mèche à la **moitié** de
l'écart au trajet voisin. Résultat : 6 mm de demi-largeur à la racine, et le
crâne visible entre les mèches — les « trous » de Louis.

**Des mèches se recouvrent comme des tuiles. C'est le principe.**

### D. Remplacer un relevé par une formule

La carte des pièces (`cheveux_carte.LECTURE`) a 9 pièces relevées sur le dessin
et corrigées six fois par Louis. En route, j'y ai ajouté 22 mèches de calotte
**réparties mécaniquement tous les 16 degrés** et 8 intercalaires interpolées.
Le dessin montre une dizaine de mèches larges et lisibles ; j'en ai posé 43,
petites, régulières. Louis : « ça ne ressemble à rien ».

### E. Confondre deux repères

J'ai placé l'**épi** (point d'où rayonnent les cheveux) sur l'**attache de la
queue**. La queue est nouée à gauche ; les cheveux naissent le long de la raie.
D'où l'asymétrie que Louis a vue : « tu t'évertues à partir sur un côté ».

### F. Ne pas lire ce qui est sous mes yeux

Le plus grave, et il revient quatre fois.

1. **Les légendes de la vidéo Sorin**, en anglais à l'écran, donnent toute la
   méthode : *under layer combed flat over the whole scalp* / *large crescents
   that start at the parting* / *thinner strands show between the tips* / *every
   strand is one smooth ribbon*. La vidéo est dans le dépôt depuis le
   24 décembre ; `atelier/essai-6.md` décrit ce qu'on *voit* et ne cite pas ce
   qui est *écrit*. Lues le 27 au soir.
2. **La vue de dessus** : `sources/astra/8-raie-dessus/raie-dessus-dessin.png`.
   J'ai écrit sa description moi-même le premier jour, puis affirmé pendant
   trois jours qu'aucune vue du dessus n'existait.
3. **Le profil droit dessiné** : `sources/dessins/corps-profil-droit.png`,
   décrit comme « référence du corps », donc introuvable pour qui cherche des
   cheveux. Les planches portaient « profil droit : aucun dessin ».
4. **La géométrie d'Astra**, voir plus bas.

---

## 4. Ce que je n'ai pas vu et qui change tout

`AGENTS.md`, première section, que j'ai lue au premier message :

> « Les 5 à 13 ont été faits par Astra sur `astra/frange-flux` : cette branche
> garde **leur géométrie** (scripts `cheveux_flux.py`, `cheveux_raie.py`,
> `tempe_*.py`…). La branche `opus/hierarchie-cheveux` en a repris les sources,
> les notes et les planches, **sans la géométrie** […] les lire avec
> `git show astra/frange-flux:<chemin>`. »

Je ne l'ai jamais appliqué. Sur cette branche il y a :

- `planches/Mira-tempe-controles.png` — Mira coiffée sous huit angles, avec
  **`meche_soulevee` et `decomposition` déjà faits**, les deux contrôles que je
  répétais comme « jamais réalisés » ;
- `planches/Mira-tempe-essai13.png` — le détail autour de l'oreille, avec le
  découpage en pièces nommées : pan supérieur, boucle, sous-couche, mèche
  intérieure, voisine du carré ;
- `modele/scripts/` : `cheveux_flux.py`, `cheveux_raie.py`, `cheveux_avant.py`,
  `cheveux_virgule.py`, `cheveux_dessous.py`, `cheveux_tempe.py`,
  `tempe_brise.py`, `tempe_plis.py`, `tempe_traits.py`, `tempe_velours.py`.

Et `sources/astra/6-matiere/Mira-goutte.blend` (queue en métaballes) est sur
**ma** branche depuis le début.

---

## 5. Ce qui est acquis et réutilisable par-dessus

Tout ceci est commité et me semble juste :

| Quoi | Où |
|---|---|
| **La carte des 9 pièces** : trajets en arcs, rangs de recouvrement validés par Louis, raie courte | `modele/scripts/cheveux_carte.py`, `planches/Mira-carte-pieces.png` |
| **Les largeurs mesurées** : 11 dents du bord bas de 4,9 à 22,9 mm ; écartement des trajets de 12 à 46 mm | `modele/scripts/cheveux_largeurs.py`, `sources/essais/carte/largeurs.tsv` |
| **La synthèse** | `atelier/carte-cheveux.md` (⚠ contient l'erreur C, à corriger) |
| **La planche de jugement** : 7 angles × états, dessin en première ligne | `modele/scripts/cheveux_planche.py` |
| **Deux contrôles de profondeur** : normales et profondeur en fausses couleurs, au cadrage exact du rendu | `modele/scripts/cheveux_passes.py` |
| **La vue du dessus** ajoutée aux contrôles — c'est elle qui a révélé la calotte nue | idem |
| **Le catalogue des vues** par angle, avec vérification | `atelier/CATALOGUE-VUES.md`, `outils/vues.py` |
| **La chaîne Blender** : guides JSON → courbe + profil + effilement | `cheveux_coiffure.py --guides`, `cheveux_blender.py` |
| **Les références rangées et comparées** : fil Bézier, topologie 8 vues, planche de contrôles VRM, rotation 360 | `sources/references-externes/`, `sources/astra/10-rotation-360/` |

---

## 6. Ce que je demanderais à Astra

1. **La géométrie des essais 5 à 13 vaut-elle d'être reprise telle quelle sur
   `opus/hierarchie-cheveux`, ou vaut-il mieux fusionner les deux branches ?**
   Je ne veux pas écraser son travail ni le dupliquer.
2. **Que reste-t-il à faire sur l'essai 13 ?** Ses propres notes citent : pointes
   de dos trop régulières, profil trop vide, défaut de tempe. Et la queue n'est
   pas sur ces contrôles, coupés au cou.
3. **La queue en métaballes de `Mira-goutte.blend` est-elle raccordable** à la
   coiffure en rubans, ou les deux matières ne se marient-elles pas ?
4. **Comment pose-t-elle une mèche en 3D sans croiser deux vues ?** C'est mon
   échec central et je n'ai pas trouvé sa méthode dans les notes.
5. Mes ajouts — planche à 7 angles, passes de normales et profondeur, catalogue,
   largeurs mesurées — **servent-ils, ou sont-ils une couche de plus** ?

---

## 7. Mon avis sur la cause de fond

Les raisons secondaires sont réelles : réimplémenter en numpy ce que Blender
fait, juger sur des vignettes de 300 px, seize essais de dette, et des sources
que je n'ai pas lues assez attentivement.

Mais la cause principale est plus simple. **J'ai reconstruit depuis zéro ce qui
existait déjà**, parce que j'ai traité une consigne d'`AGENTS.md` comme un
renseignement et non comme une instruction. La première chose à faire devant un
nœud ouvert n'est pas de proposer une méthode : c'est d'aller voir ce que les
autres branches contiennent déjà.

# Référence · Lily, Azur Promilia

28 décembre 2026 · Opus · fait suite à [revue-k-opus.md](revue-k-opus.md)

Référence apportée par Louis pour la **finition** des cheveux. Elle ne remplace pas le
dessin de Mira, qui reste la source de la forme : elle sert à comprendre comment une
coiffure de ce style est **structurée et éclairée** une fois en 3D.

- Fiche de vues : <https://emaostudio.top/games/azur-promilia/lily/lily-default>
- Modèle : <https://www.aplaybox.com/details/model/lcJAFfF7eZQo>

**Ouvert pour cette note** : la vue `面部细节` (détail du visage) en pleine résolution,
3072 × 1024, découpée en trois — face, profil, dos — plus un agrandissement de la nuque
et de la frange. Les observations ci-dessous viennent de ces images, rien d'autre.

> **Précaution.** La page `aplaybox` est une application à rendu client : ses conditions
> d'utilisation n'ont pas pu être lues. **Aucun fichier de Lily n'entre dans ce dépôt**
> tant que Louis n'a pas vu sa licence. Ces plateformes portent souvent des restrictions
> d'usage et de redistribution, et Mira est un projet de jeu. Les images publiques
> d'`emaostudio` suffisent à tout ce qui suit.

> **Lily sert la structure et la technique, pas la palette.** Elle est claire et laiteuse.
> La direction recherchée est manga avec une ambiance plus sombre et matérielle, proche de
> *Styx: Shards of Darkness*. Copier son niveau de valeur reproduirait exactement le
> défaut que Louis a signalé sur K.

---

## Observations

Ce qui est **vu sur les images**. Les hypothèses sur la façon dont c'est fait sont dans
la section suivante.

### Hiérarchie des mèches

Trois niveaux nets, jamais plus, sur les trois vues :

1. une **masse de fond continue**, sans trou ;
2. des **pans moyens** posés dessus, de largeurs franchement inégales ;
3. quelques **mèches fines isolées** par-dessus encore, dont certaines décollées, avec un
   bord libre dans le vide.

K possède les niveaux 1 et 3. Son niveau 2 est trop uniforme.

### Séparation visuelle

Aucun trait de contour nulle part. Deux mèches voisines se distinguent par un **liseré
sombre doux, d'un seul côté** — une ombre de contact, pas un trait d'encre.

### La nuque

C'est la vue qui nous manquait, et elle est sévère pour K.

- Les pointes sont à **hauteurs très inégales**, réparties sur **au moins trois
  profondeurs**. Aucune ligne de coupe commune.
- Elles sont **larges à la base** et effilées — rapport largeur sur longueur bien plus
  grand que les dents fines de `sources/essais/frange/K/vue6.png` — et elles **se
  recouvrent**.
- Entre les pointes apparaît une **sous-couche froide et désaturée**, bleu-gris : ni la
  peau, ni la couleur des cheveux. C'est elle qui bouche le jour.
- Là où le cou est visible, il est **assombri** et porte des **ombres en forme de pointes**
  projetées par les mèches. On ne voit jamais de peau franche contre un bord de cheveux.

### Variations longitudinales

Sur chaque pan, des filets orientés racine vers pointe, de **largeurs très inégales** —
des traits de deux ou trois pixels à côté de bandes larges — et **certains interrompus en
cours de route**. Jamais un trait régulier par mèche.

### Accents transversaux

Des bandes claires **horizontales qui traversent plusieurs pans**, et qui sont
**interrompues** là où un pan passe devant. Elles ne suivent pas les bords des pièces. Au
sommet du crâne, en profil, ce sont de **petits traits courts groupés en V**, situés dans
la zone de courbure maximale — pas une bande continue.

### Valeur le long de la mèche

En profil : **clair en haut du crâne, sombre à mi-longueur, puis plus clair vers la
pointe**. Non monotone. K applique un dégradé monotone racine vers pointe, et c'est une
partie de ce qui l'aplatit.

---

## Hypothèses techniques

Non vérifiables à partir d'images seules. Étiquetées comme telles.

- [Inference] La sous-couche de nuque est une **pièce de géométrie distincte**, avec son
  propre matériau froid et sombre — pas un assombrissement du matériau des cheveux.
- [Inference] Les accents transversaux viennent d'une carte en **espace tête ou écran**,
  pas d'un UV par mèche. C'est ce qui expliquerait qu'une même bande traverse plusieurs
  pans et s'interrompe aux recouvrements. Cela conforte le troisième désaccord de
  [revue-k-opus.md](revue-k-opus.md).
- [Inference] La rupture sombre à mi-longueur combine un gradient racine vers pointe **par
  mèche** et l'accent global : deux cartes multipliées, pas une seule.
- [Speculation] Les ombres portées sur le cou sont sans doute **peintes dans la texture de
  peau**, pratique courante en rendu cel. Dans Cycles elles seraient calculées — donc pour
  Mira c'est à obtenir par la géométrie de la sous-couche, pas à peindre.

---

## Essais

Ils **remplacent** ceux de [revue-k-opus.md](revue-k-opus.md). Sur une copie, mêmes
caméras, **une seule variable par essai**. La scène K reste intacte.

1. **Nuque, diagnostic.** Trois rendus de `vue6` à caméra identique : K tel quel, K avec
   `Tete` masquée, K avec la sous-couche masquée. Dit en une passe si le défaut est la
   densité ou l'absence de fond. C'est le contrôle `decomposition` de l'arbre.
2. **Nuque, correction**, dans cet ordre, un rendu après chacune :
   1. **sous-couche froide et désaturée** derrière les pointes, sans dépasser le bord ;
   2. **trois rangs de profondeur**, hauteurs et longueurs inégales tirées du dessin ;
   3. **pointes élargies à la base**, pour quitter la dent fine ;
   4. **bascule du dégradé descendue** sous le bord.
3. **Carré, à forme constante.** K, puis fond assombri **et désaturé** seul, puis carte de
   filets par mèche à largeurs inégales et interrompus, puis accents transversaux en
   espace tête, puis valeur non monotone le long de la mèche. Sommets, caméra, exposition
   et queue figés. Rejeter les stries qui scintillent en rotation, et tout trait régulier
   par ruban.
4. **Queue, prototype de représentation.** Rejouer `Brise` par une chaîne de 14 nœuds à
   rappel amorti, et comparer sur les cinq poses de `modele/scripts/frange/test_k.py`. Si
   la silhouette tient, la queue change de représentation ; sinon on garde le maillage et
   on sépare seulement le matériau.
5. **Queue, matériau propre**, seulement après 4 : sortir `Queue • courant`, `Sillage` et
   `Liseré` des 46 objets de `Soie de jade`, `Lien` gardant son or.

Contrôles à ne pas dégrader : `modele/scripts/frange/test_k.py` et `controle.py` — pas de
traversée de l'anneau au repos, contact des cinq rubans aux cinq poses, aucune nouvelle
collision avec la tête sur les neuf vues. Et regarder la rotation, pas seulement les
chiffres, en particulier le profil droit et le trois quarts arrière, que rien ne mesure.

Chaque essai réellement lancé se note dans `atelier/essais.jsonl`, réussi ou raté, avec
l'avis de Louis et la leçon, puis `python3 outils/arbre.py`.

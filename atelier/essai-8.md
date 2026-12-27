# Essai 8 · De la raie à la tempe

25 décembre 2026 · Branche `astra/frange-flux` · Proposition à comparer après trois passes. La V21 et la scène de l’essai 7 restent inchangées.

[Retour de Louis et captures 20 et 21](essai-7.md#retour-après-la-comparaison-des-volumes--25-décembre) · [Scène Blender de l’essai 8](../sources/essais/avant/Mira-avant-essai8.blend) · [Guides](../sources/essais/avant/guides-essai8.json)

![Comparaison des deux coiffures avec les mêmes matériaux](../planches/Mira-avant-essai8.png)

## Ce que montre la capture annotée

Le problème de l’arche persiste même en retirant l’encrage. Dans l’essai 7, une mèche du dessus (Carre_19) cache le milieu de Lame. L’œil suit la courbe de la première jusqu’à son bord et y voit apparaître soudain la seconde. La transition est particulièrement abrupte à +38°. De l’autre côté, C et C2 se croisent près de l’oreille. Plusieurs départs rapprochés laissent lire un escalier au niveau de la raie.

**Vérification.** Vue 1, image de 760 × 760, même grille que pour le [profil](profil-tripo.md), origine en haut à gauche. Sur la ligne y = 180, le premier ruban visible à x = 200 passe de Carre_19 à Lame. On observe le même changement en (180, 210) et (170, 240). À (150, 270), Lame était déjà visible. Ces rayons confirment un changement du recouvrement. Ils ne prouvent pas que les surfaces ne se traversent plus.

## Choix de sculpture

Repartir des repères de la frange de l’essai 5 et de la raie de l’essai 7, sur la tête recalée. Les incertitudes du dessin et les [erreurs de recalage](essai-5.md#limites-des-contrôles-historiques) restent les mêmes. Les annotations donnent des directions. Les trajectoires et les largeurs entre ces repères sont des hypothèses artistiques.

- Faire passer Lame devant le carré dès le haut de la frange. Garder les petites mèches en dessous pour conserver la profondeur que Louis apprécie.
- Rassembler visuellement les départs près de la future barrette. Faire revenir C devant le pavillon en ménageant la joue. La lecture en grands groupes vient de l’observation du 25K. Aucun morceau de son maillage n’a été importé dans la scène.
- Reprendre huit guides sur 33, Lame, A, C, C2, D, Carre_00, Carre_01 et Carre_19. Conserver les coordonnées des 33 pointes. Les 25 autres guides sont identiques, y compris les mèches de la nuque. Ni la queue ni la barrette ne sont encore présentes. La queue séparée et le travail sur la matière liquide restent une piste ultérieure.

## Résultat et limites

![Essais intermédiaires et contrôles](../planches/Mira-avant-controles.png)

| Passe | Constat à +38° | Masse en trop de profil |
|---|---|---:|
| Essai 7 | Lame semble naître au milieu d’un autre ruban. | 5,98 % |
| 1 | La grande courbe devient lisible. La tempe avance trop sur la joue. | 11,01 % |
| 2 | La joue se dégage. Deux bords restent parallèles sur la tempe. | 8,13 % |
| 3 | Le raccord devant l’oreille est plus doux. Un petit décroché persiste à la raie. | 6,67 % |

Je retiendrais la nouvelle trajectoire de Lame au trois quarts. La masse de la tempe reste trop régulière et un petit creux sombre interrompt encore la raie. La vue de profil montre toujours une pointe isolée devant le nez. Le profil de la troisième passe reste en retrait sur l’essai 7 pour le dépassement du contour. Les vues de face et de l’autre côté rappellent qu’une frange continue peut aussi cacher une partie des mèches fines. Les deux rendus intermédiaires de contrôle sont moins échantillonnés que les rendus de comparaison.

**Contrôles existants.** Les cinq vues de l’iris conservent les mêmes comptes visibles qu’à l’essai 7. Le jaune de l’iris droit reste visible sur 117 points sur 165 à +38°, 297 sur 353 de face, aucun sur 350 à −38°. Sur cette dernière vue, Lame intercepte 339 rayons, Diagonale 11. Enlever Lame en dégage 166, puis retirer aussi Diagonale en dégage 349. Soulever B ne résout pas ce problème.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 41,20 % | 6,74 % | 4,16 % | 8,31 % |
| +38° | 27,82 % | 5,99 % | 6,62 % | 6,64 % |
| Profil | 18,86 % | 23,22 % | 6,67 % | 12,41 % |
| Dos | — | — | 7,23 % | 5,44 % |

La couverture du masque de frange de face baisse de 52,29 % à 41,20 %. Ce masque dépend de ce qui reste visible derrière la frange. Les écarts ne sont donc pas des notes de qualité artistique. Dix excès locaux restent classés à corriger, sept de dos, deux de profil et un de trois quarts. Aucun contrôle ou arbitrage modifié. Les avertissements de moyenne vide sur le relevé et de triangles dégénérés au tracé Freestyle persistent.

## Rejouer

Depuis la racine, avec les dépendances de l’essai 7 et Blender 4.3.2. Utiliser 1, 2 ou 3 comme dernier argument de cheveux_avant.py pour comparer les passes. Les trois sorties ont été reproduites et comparées à celles des essais.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_avant.py ../../sources/essais/raie/guides-essai7.json "$d/avant.json" 3
python3 cheveux_flux.py "$d" --guides "$d/avant.json"
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_encre.py -- "$d" 1 2 3 4 5 6 7 8 9 10
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P flux_iris.py
blender -b --python-exit-code 1 -P profil_tripo.py -- "$d" "$d/Mira-Encre.blend"
```

La scène conservée affiche le rendu manga avec F12. La dernière commande produit les vues de volume avec les matériaux de contrôle, en mémoire, sans sauvegarder de nouvelle scène.

## Retour de Louis sur la tempe · 25 décembre

![La pointe en relief et le raccord entouré sur l’essai 8](../sources/louis/22-tempe-essai8.webp)
![Le trajet du dessin selon Louis](../sources/louis/23-tempe-dessin.webp)

Louis voit une petite corne avec une bosse au-dessus. J’avais pris le lissage du profil pour un raccord. La petite virgule doit naître du bord de la grande mèche qui porte la barrette. Une partie passe devant le pavillon, la plus grande partie le contourne par le haut et les mèches intérieures se couchent vers la nuque.

**Contrôle dans la scène.** De profil, dans la grille de 760 × 760 pixels de l’essai, à y = 420, le premier objet rencontré par la caméra est C de x = 314 à 342, puis C2 de 343 à 370. À y = 350, Carre_02 prend la suite de C dès x = 358. Les deux petites mèches finissent devant l’oreille et un pan du carré coupe la lecture de leur départ. Les rayons décrivent les surfaces visibles. Ils ne donnent aucune information sur la topologie de Tripo.

[Source choisie par Louis](../sources/louis/20-tripo-et-dessin.webp) · [Retouche générée](../planches/Mira-tempe-intention.png) · [Retour sur la planche](../sources/louis/24-intention-tempe.webp) · [Ouverture signalée](../sources/louis/25-ouverture-frange.webp)

Louis apprécie la direction de la planche retouchée. La fente sombre dans la frange opposée est à écarter. La retouche a aussi réinterprété le visage et le dessin. Elle sert à discuter des volumes autour de l’oreille. Le dessin d’origine garde la priorité pour les mesures.

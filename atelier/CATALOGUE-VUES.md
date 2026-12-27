# Catalogue des vues

**À lire avant tout relevé.** Il répond à une question que `INDEX.md` ne sait pas
traiter : *qu'est-ce qui me montre cet angle ?*

`INDEX.md` et `outils/descriptions.tsv` classent les fichiers par leur **rôle**.
Une image rangée « référence du corps » peut très bien montrer la tête sous un
angle qu'on a nulle part ailleurs — et personne ne la trouvera jamais en
cherchant des cheveux. C'est arrivé deux fois, et cher :

- **`sources/dessins/corps-profil-droit.png`** est le seul dessin d'origine du
  **profil droit** de Mira, le côté sans barrette. Il était décrit comme
  « RÉFÉRENCE du corps, profil droit ». Pendant trois jours, les planches de
  cheveux ont porté la mention « profil droit : aucun dessin ».
- **`sources/astra/8-raie-dessus/raie-dessus-dessin.png`** montre la coiffure
  **vue de dessus**. Sa description était pourtant exacte. Opus l'avait rangée
  lui-même, puis a répété pendant trois jours qu'aucune vue du dessus n'existait.

La leçon n'est pas « mieux décrire » : la deuxième description était bonne. C'est
qu'une information rangée par fichier ne se retrouve pas quand on la cherche par
angle.

`outils/vues.py --verifier` refuse toute image de `sources/` ou `planches/` qui
n'apparaît pas ici. On ne peut donc pas en ajouter une sans dire ce qu'elle
montre.

## Ce qui couvre chaque angle

<!-- DEBUT TABLE ANGLES : fabriquée par outils/vues.py, ne pas modifier à la main -->

| Angle | Ce qui le montre |
|---|---|
| **face** | `sources/astra/2-sculpture/visage.png` (dessin) ; `sources/astra/5-frange/Mira-frange.png` (dessin) ; `sources/dessins/corps-face.png` (dessin) ; `sources/dessins/planche-armure.png` (dessin) ; `sources/dessins/planche-combinaison.png` (dessin) ; `sources/dessins/planche-tete.png` (dessin) ; `planches/*` (rendu) ; `planches/*controles*.png` (rendu) ; `planches/Mira-Soie-J-K.png` (rendu) ; `planches/Mira-Volumes-I-J.png` (rendu) ; `planches/Mira-carte-pieces.png` (annote) ; `planches/Mira-detail-raie.png` (rendu) ; `planches/Mira-largeurs.png` (annote) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/2-sculpture/corps.png` (rendu) ; `sources/astra/3-smart-mesh/*` (rendu) ; `sources/essais/*` (rendu) ; `sources/essais/frange/J/soie1.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue1.png` (rendu) ; `sources/louis/1[2-6]-*.png` (annote) ; `sources/louis/1[7-9]-*.webp` (annote) ; `sources/louis/2*-*.webp` (annote) ; `sources/louis/3[5-9]-*.png` (annote) ; `sources/louis/46-*.webp` (externe) ; `sources/references-externes/flux-27/*194809*.webp` (externe) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) ; `sources/references-externes/topologie-boucles/rubans-cheveux-longs.png` (externe) |
| **trois-quarts** | `sources/astra/2-sculpture/visage.png` (dessin) ; `sources/astra/5-frange/Mira-frange.png` (dessin) ; `sources/dessins/planche-armure.png` (dessin) ; `sources/dessins/planche-combinaison.png` (dessin) ; `sources/dessins/planche-tete.png` (dessin) ; `planches/*` (rendu) ; `planches/*controles*.png` (rendu) ; `planches/Mira-Coiffure-H.png` (rendu) ; `planches/Mira-Coiffure-I.png` (rendu) ; `planches/Mira-Maillage-G.png` (rendu) ; `planches/Mira-Matieres-E-F.png` (rendu) ; `planches/Mira-Matieres-F-G.png` (rendu) ; `planches/Mira-Raie-G-H.png` (rendu) ; `planches/Mira-Raie-H-I.png` (rendu) ; `planches/Mira-Soie-J-K.png` (rendu) ; `planches/Mira-Volumes-I-J.png` (rendu) ; `planches/Mira-carte-pieces.png` (annote) ; `planches/Mira-largeurs.png` (annote) ; `planches/Mira-profil-Tripo.png` (rendu) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/3-smart-mesh/*` (rendu) ; `sources/essais/*` (rendu) ; `sources/essais/frange/G/variantes/*/vue[249].png` (rendu) ; `sources/essais/frange/H/variantes/*/*[29].png` (rendu) ; `sources/essais/frange/I/controle/droite.png` (rendu) ; `sources/essais/frange/I/controle/soulevee.png` (rendu) ; `sources/essais/frange/I/variantes/*/*[29].png` (rendu) ; `sources/essais/frange/J/soie2.png` (rendu) ; `sources/essais/frange/J/soie4.png` (rendu) ; `sources/essais/frange/J/soie9.png` (rendu) ; `sources/essais/frange/K/chemins.png` (rendu) ; `sources/essais/frange/K/guides.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue2.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue4.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue9.png` (rendu) ; `sources/essais/frange/[GHI]/fil9.png` (rendu) ; `sources/essais/frange/[GH]/controle/*.png` (rendu) ; `sources/louis/06-*.png` (annote) ; `sources/louis/1[2-6]-*.png` (annote) ; `sources/louis/1[7-9]-*.webp` (annote) ; `sources/louis/2*-*.webp` (annote) ; `sources/louis/3[0-4]-*.webp` (annote) ; `sources/louis/3[5-9]-*.png` (annote) ; `sources/louis/46-*.webp` (externe) ; `sources/louis/48-retour-raie-h.webp` (rendu) ; `sources/louis/4[0-2]-*.png` (annote) ; `sources/louis/52-matiere-cheveux-cuivre.webp` (externe) ; `sources/references-externes/flux-27/*194809*.webp` (externe) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) |
| **profil-gauche** | `sources/astra/2-sculpture/visage.png` (dessin) ; `sources/astra/5-frange/Mira-frange.png` (dessin) ; `sources/dessins/corps-profil-gauche.png` (dessin) ; `sources/dessins/planche-tete.png` (dessin) ; `planches/*` (rendu) ; `planches/*controles*.png` (rendu) ; `planches/Mira-Coiffure-H.png` (rendu) ; `planches/Mira-Coiffure-I.png` (rendu) ; `planches/Mira-Maillage-G.png` (rendu) ; `planches/Mira-Matieres-E-F.png` (rendu) ; `planches/Mira-Raie-H-I.png` (rendu) ; `planches/Mira-Soie-J-K.png` (rendu) ; `planches/Mira-Volumes-I-J.png` (rendu) ; `planches/Mira-carte-pieces.png` (annote) ; `planches/Mira-largeurs.png` (annote) ; `planches/Mira-profil-Tripo.png` (rendu) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/3-smart-mesh/*` (rendu) ; `sources/essais/*` (rendu) ; `sources/essais/frange/G/variantes/*/vue3.png` (rendu) ; `sources/essais/frange/H/variantes/*/*3.png` (rendu) ; `sources/essais/frange/I/variantes/*/*3.png` (rendu) ; `sources/essais/frange/J/soie3.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue3.png` (rendu) ; `sources/essais/frange/[GHI]/fil3.png` (rendu) ; `sources/louis/07-*.png` (annote) ; `sources/louis/1[2-6]-*.png` (annote) ; `sources/louis/1[7-9]-*.webp` (annote) ; `sources/louis/2*-*.webp` (annote) ; `sources/louis/3[0-4]-*.webp` (annote) ; `sources/louis/3[5-9]-*.png` (annote) ; `sources/louis/45-*.webp` (annote) ; `sources/louis/46-*.webp` (externe) ; `sources/louis/47-profil-aplomb.webp` (annote) ; `sources/louis/4[0-2]-*.png` (annote) ; `sources/louis/50-retour-casque-j.webp` (annote) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) |
| **profil-droit** | `sources/dessins/corps-profil-droit.png` (dessin) ; `planches/*controles*.png` (rendu) ; `planches/Mira-Raie-G-H.png` (rendu) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/9-vues-manquantes/*-1.png` (genere) ; `sources/astra/9-vues-manquantes/*-2-*.png` (genere) ; `sources/essais/frange/H/variantes/*/*7.png` (rendu) ; `sources/essais/frange/I/variantes/*/*7.png` (rendu) ; `sources/essais/frange/J/soie7.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue7.png` (rendu) ; `sources/louis/43-*.png` (annote) ; `sources/louis/46-*.webp` (externe) ; `sources/louis/48-retour-raie-h.webp` (rendu) ; `sources/references-externes/flux-27/*194809*.webp` (externe) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) |
| **dos** | `sources/dessins/corps-dos-corrige.png` (dessin) ; `sources/dessins/planche-armure.png` (dessin) ; `sources/dessins/planche-combinaison.png` (dessin) ; `sources/dessins/planche-tete.png` (dessin) ; `sources/louis/03-*.png` (dessin) ; `sources/louis/05-*.png` (dessin) ; `planches/*` (rendu) ; `planches/*controles*.png` (rendu) ; `planches/Mira-Maillage-G.png` (rendu) ; `planches/Mira-Soie-J-K.png` (rendu) ; `planches/Mira-Volumes-I-J.png` (rendu) ; `planches/Mira-carte-pieces.png` (annote) ; `planches/Mira-largeurs.png` (annote) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/2-sculpture/corps.png` (rendu) ; `sources/essais/*` (rendu) ; `sources/essais/frange/G/variantes/*/vue6.png` (rendu) ; `sources/essais/frange/J/soie6.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue6.png` (rendu) ; `sources/essais/frange/[GHI]/fil6.png` (rendu) ; `sources/louis/1[2-6]-*.png` (annote) ; `sources/louis/3[5-9]-*.png` (annote) ; `sources/louis/46-*.webp` (externe) ; `sources/louis/4[0-2]-*.png` (annote) ; `sources/references-externes/flux-27/*194809*.webp` (externe) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) |
| **trois-quarts-arriere** | `planches/*controles*.png` (rendu) ; `planches/Mira-profil-Tripo.png` (rendu) ; `sources/astra/10-rotation-360/*` (genere) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/2-sculpture/corps.png` (rendu) ; `sources/astra/9-vues-manquantes/*-1.png` (genere) ; `sources/astra/9-vues-manquantes/*-2-*.png` (genere) ; `sources/essais/frange/J/soie8.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue8.png` (rendu) ; `sources/louis/02-*.png` (rendu) ; `sources/louis/44-*.png` (annote) |
| **dessus** | `sources/dessins/planche-armure.png` (dessin) ; `planches/Mira-Raie-G-H.png` (rendu) ; `planches/Mira-Raie-H-I.png` (rendu) ; `planches/Mira-Soie-J-K.png` (rendu) ; `sources/astra/11-retours/image(20261227-190520).webp` (rendu) ; `sources/astra/8-raie-dessus/raie-dessus-dessin.png` (genere) ; `sources/astra/8-raie-dessus/raie-dessus-planche.png` (genere) ; `sources/essais/frange/H/variantes/*/*5.png` (rendu) ; `sources/essais/frange/I/controle/pans.png` (rendu) ; `sources/essais/frange/I/controle/raie.png` (rendu) ; `sources/essais/frange/I/variantes/*/*5.png` (rendu) ; `sources/essais/frange/J/soie5.png` (rendu) ; `sources/essais/frange/K/chemins.png` (rendu) ; `sources/essais/frange/K/guides.png` (rendu) ; `sources/essais/frange/[EFGHIJK]/vue5.png` (rendu) ; `sources/essais/frange/[GHI]/fil5.png` (rendu) ; `sources/essais/frange/[GH]/controle/raie.png` (rendu) ; `sources/louis/46-*.webp` (externe) ; `sources/louis/48-retour-raie-h.webp` (rendu) ; `sources/louis/51-dessus-demi-queue.webp` (genere) ; `sources/references-externes/flux-27/*194809*.webp` (externe) ; `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` (externe) |
<!-- FIN TABLE ANGLES -->

## Comment lire les colonnes

- **Image** : un chemin, ou un motif avec `*` quand tout un dossier se résume en
  une ligne. La première ligne qui convient gagne, comme dans `descriptions.tsv`.
- **Angle** : `face`, `trois-quarts`, `profil-gauche`, `profil-droit`, `dos`,
  `trois-quarts-arriere`, `dessus`, plusieurs angles separes par des virgules si l'image en montre plusieurs,
  `aucun` (elle ne montre pas Mira : schéma, réglages, gros plan de maillage).
- **Nature** : `dessin` (de la main de l'auteur, fait foi), `genere` (une
  supposition, jamais contre un dessin), `rendu` (notre modèle), `externe` (un
  autre personnage), `annote` (une capture commentée par Louis).
- **Netteté** : hauteur approximative de la tête, en pixels. C'est ce qui décide
  si on peut relever dessus.

## Les sources, une ligne par chose montrée

| Image | Sujet | Angle | Nature | Netteté | Ce qu'on y voit |
|---|---|---|---|---|---|
| `sources/essais/frange/[EFGHIJK]/vue1.png` | cheveux | face | rendu | 1000 px | E à K, vue 1. Face |
| `sources/essais/frange/[EFGHIJK]/vue2.png` | cheveux | trois-quarts | rendu | 1000 px | E à K, vue 2. Côté barrette |
| `sources/essais/frange/[EFGHIJK]/vue3.png` | cheveux | profil-gauche | rendu | 1000 px | E à K, vue 3. Boucle |
| `sources/essais/frange/[EFGHIJK]/vue4.png` | cheveux | trois-quarts | rendu | 1000 px | E à K, vue 4. Opposé |
| `sources/essais/frange/[EFGHIJK]/vue5.png` | cheveux | dessus | rendu | 1000 px | E à K, vue 5. Raie |
| `sources/essais/frange/[EFGHIJK]/vue6.png` | cheveux | dos | rendu | 1000 px | E à K, vue 6. Nuque |
| `sources/essais/frange/[EFGHIJK]/vue7.png` | cheveux | profil-droit | rendu | 1000 px | E à K, vue 7. Côté sans barrette |
| `sources/essais/frange/[EFGHIJK]/vue8.png` | cheveux | trois-quarts-arriere | rendu | 1000 px | E à K, vue 8. Attache |
| `sources/essais/frange/[EFGHIJK]/vue9.png` | cheveux | trois-quarts | rendu | 1000 px | E à K, vue 9. Plongée |
| `sources/astra/11-retours/image(20261227-190520).webp` | cheveux | face, trois-quarts, profil-gauche, dos, profil-droit, trois-quarts-arriere, dessus | rendu | 240 px | Essai 17 avant et après correction. |
| `sources/astra/11-retours/*` | atelier | aucun | annote | — | Captures de la discussion et étude du pan. |
| `sources/louis/45-*.webp` | cheveux | profil-gauche | annote | — | Racines sur A. |
| `sources/louis/46-*.webp` | externe | dessus, face, dos, profil-droit, profil-gauche, trois-quarts | externe | — | Maillage sous huit angles. |
| `planches/Mira-Matieres-E-F.png` | cheveux | trois-quarts, profil-gauche | rendu | 750 px | Même géométrie, deux matériaux. |
| `planches/Mira-Matieres-F-G.png` | cheveux | trois-quarts | rendu | 752 px | F et G en portrait et plongée. |
| `planches/Mira-Maillage-G.png` | cheveux | trois-quarts, profil-gauche, dos | rendu | 674 px | G en couleur et en filaire. |
| `planches/Mira-Raie-G-H.png` | cheveux | trois-quarts, dessus, profil-droit | rendu | 814 px | Comparaison du relief autour de la raie. |
| `sources/louis/47-profil-aplomb.webp` | cheveux | profil-gauche | annote | 366 px | Aplomb de l'oreille indiqué sur H. |
| `sources/louis/48-retour-raie-h.webp` | cheveux | trois-quarts, dessus, profil-droit | rendu | 814 px | Retour sur la construction en tuiles. |
| `planches/Mira-Raie-H-I.png` | cheveux | profil-gauche, dessus, trois-quarts | rendu | 590 px | Comparaison H, retrait et I. Dessin annoté à gauche. |
| `planches/Mira-Coiffure-I.png` | cheveux | trois-quarts, profil-gauche | rendu | 1240 px | Portrait, profil et trois-quarts opposé. |
| `planches/Mira-Volumes-I-J.png` | cheveux | face, trois-quarts, profil-gauche, dos | rendu | 1540 px | Comparaison I et J. |
| `planches/Mira-Soie-J-K.png` | cheveux | face, trois-quarts, profil-gauche, dos, dessus | rendu | 1960 px | Matière sur J, coupe K et attache. |
| `sources/louis/50-retour-casque-j.webp` | cheveux | profil-gauche | annote | 1221 px | Volume de la nuque et attache de J. |
| `sources/louis/51-dessus-demi-queue.webp` | cheveux | dessus | genere | 1254 px | Après K. Flux vers le lien, séparation avant et reflets. Angle non recalé. |
| `sources/louis/52-matiere-cheveux-cuivre.webp` | cheveux | trois-quarts | externe | 163 px | Traits cuivrés de la frange, peau plus uniforme. Référence de matière. |
| `sources/essais/frange/K/chemins.png` | cheveux | dessus, trois-quarts | rendu | 1000 px | Cinq mèches tirées, queue masquée. |
| `sources/essais/frange/K/guides.png` | cheveux | dessus, trois-quarts | rendu | 1000 px | Les cinq mèches seules sous l’anneau. |
| `sources/essais/frange/J/soie1.png` | cheveux | face | rendu | 1000 px | J avec matière de K, vue 1. Face |
| `sources/essais/frange/J/soie2.png` | cheveux | trois-quarts | rendu | 1000 px | J avec matière de K, vue 2. Côté barrette |
| `sources/essais/frange/J/soie3.png` | cheveux | profil-gauche | rendu | 1000 px | J avec matière de K, vue 3. Boucle |
| `sources/essais/frange/J/soie4.png` | cheveux | trois-quarts | rendu | 1000 px | J avec matière de K, vue 4. Opposé |
| `sources/essais/frange/J/soie5.png` | cheveux | dessus | rendu | 1000 px | J avec matière de K, vue 5. Raie |
| `sources/essais/frange/J/soie6.png` | cheveux | dos | rendu | 1000 px | J avec matière de K, vue 6. Nuque |
| `sources/essais/frange/J/soie7.png` | cheveux | profil-droit | rendu | 1000 px | J avec matière de K, vue 7. Côté sans barrette |
| `sources/essais/frange/J/soie8.png` | cheveux | trois-quarts-arriere | rendu | 1000 px | J avec matière de K, vue 8. Attache |
| `sources/essais/frange/J/soie9.png` | cheveux | trois-quarts | rendu | 1000 px | J avec matière de K, vue 9. Plongée |
| `sources/essais/frange/I/controle/raie.png` | cheveux | dessus | rendu | 900 px | Dessus, queue et barrette masquées. |
| `sources/essais/frange/I/controle/pans.png` | cheveux | dessus | rendu | 900 px | Répartition des mèches. |
| `sources/essais/frange/I/controle/droite.png` | cheveux | trois-quarts | rendu | 900 px | Longue mèche Raie au repos. |
| `sources/essais/frange/I/controle/soulevee.png` | cheveux | trois-quarts | rendu | 900 px | Longue mèche Raie soulevée. |
| `sources/essais/frange/I/variantes/*/*[29].png` | cheveux | trois-quarts | rendu | 720 px | Retrait et reprise en plongée. |
| `sources/essais/frange/I/variantes/*/*5.png` | cheveux | dessus | rendu | 720 px | Retrait et reprise vus du dessus. |
| `sources/essais/frange/I/variantes/*/*3.png` | cheveux | profil-gauche | rendu | 720 px | Variantes côté barrette. |
| `sources/essais/frange/I/variantes/*/*7.png` | cheveux | profil-droit | rendu | 720 px | Variantes côté frange. |
| `planches/Mira-Coiffure-H.png` | cheveux | trois-quarts, profil-gauche | rendu | 1240 px | Portrait, profil et trois-quarts opposé. |
| `sources/essais/frange/H/variantes/*/*[29].png` | cheveux | trois-quarts | rendu | 850 px | Étapes du raccord des pans. |
| `sources/essais/frange/H/variantes/*/*5.png` | cheveux | dessus | rendu | 850 px | Étapes du sommet. |
| `sources/essais/frange/H/variantes/*/*3.png` | cheveux | profil-gauche | rendu | 850 px | Étapes côté barrette. |
| `sources/essais/frange/H/variantes/*/*7.png` | cheveux | profil-droit | rendu | 850 px | Étapes côté frange. |
| `sources/essais/frange/[GHI]/fil9.png` | cheveux | trois-quarts | rendu | 1500 px | Plongée filaire. |
| `sources/essais/frange/[GHI]/fil3.png` | cheveux | profil-gauche | rendu | 1500 px | Profil filaire. |
| `sources/essais/frange/[GHI]/fil6.png` | cheveux | dos | rendu | 1500 px | Nuque filaire. |
| `sources/essais/frange/[GHI]/fil5.png` | cheveux | dessus | rendu | 1500 px | Raie filaire. |
| `sources/references-externes/flux-27/*194809*.webp` | externe | face, profil-droit, dos, trois-quarts, dessus | externe | 2047 px | Bandes en quadrilatères, attaches et virgule. |
| `sources/references-externes/flux-27/*.webp` | externe | aucun | externe | — | Captures de procédés, voir REFERENCES-DIFF. |
| `sources/essais/frange/[GH]/controle/raie.png` | cheveux | dessus | rendu | 900 px | Raie sans queue ni barrette. |
| `sources/essais/frange/[GH]/controle/*.png` | cheveux | trois-quarts | rendu | 900 px | Brise, décomposition, soulèvement et accessoires. |
| `sources/essais/frange/G/variantes/*/vue[249].png` | cheveux | trois-quarts | rendu | 691 px | Premiers tests des éclats et de la raie. |
| `sources/essais/frange/G/variantes/*/vue3.png` | cheveux | profil-gauche | rendu | 691 px | Premiers tests du pan. |
| `sources/essais/frange/G/variantes/*/vue6.png` | cheveux | dos | rendu | 691 px | Premiers tests de la nuque. |
| `sources/dessins/planche-tete.png` | tete | face, trois-quarts, profil-gauche, dos | dessin | 400 px | **La référence de la tête.** Rangée du haut : face, trois-quarts, profil gauche, dos, avec les cheveux. Rangée du bas : les mêmes, crâne nu. La barrette est visible sur les trois premières, donc c'est toujours le côté gauche de Mira. |
| `sources/dessins/corps-profil-droit.png` | tete | profil-droit | dessin | 110 px | **Le seul dessin du côté sans barrette.** Mira tournée dans l'autre sens : mèche courte devant l'œil, pas de pan de tempe long, nuque dégagée devant la queue. Petit, donc à ne pas relever au pixel, mais c'est un dessin d'origine. |
| `sources/dessins/corps-profil-gauche.png` | corps | profil-gauche | dessin | 110 px | Même côté que la planche de tête. Donne la hauteur et l'inclinaison de l'attache par rapport à la ligne d'épaule, ce que la planche de tête, coupée au cou, ne donne pas. |
| `sources/dessins/corps-face.png` | corps | face | dessin | 110 px | Corps entier de face. Montre la longueur réelle de la queue, qui descend jusqu'au milieu du dos. |
| `sources/dessins/corps-dos-corrige.png` | corps | dos | dessin | 110 px | **La queue entière vue de dos**, avec sa courbure en S et sa pointe recourbée — la planche de tête la coupe. Nuque dégagée, carré de mèches en dents au-dessus du col. |
| `sources/dessins/corps-dos-original-INVERSE.png` | corps | aucun | dessin | 110 px | Le même en miroir : queue et foulard du mauvais côté. **Ne pas utiliser.** |
| `sources/dessins/planche-armure.png` | tenue | trois-quarts, dessus, face, dos | dessin | 300 px | La tenue retenue. Son panneau de gauche est une grande tête en trois-quarts avec les **cheveux en mouvement** : queue soufflée vers l'arrière, mèches de tempe en éventail, et le dessus-avant du crâne mieux visible que sur la planche de tête. |
| `sources/dessins/planche-combinaison.png` | tenue | trois-quarts, face, dos | dessin | 300 px | Première piste de costume, non retenue. Mêmes cheveux que la planche d'armure. |
| `sources/astra/8-raie-dessus/raie-dessus-dessin.png` | cheveux | dessus | genere | 500 px | **La vue de dessus de la coiffure**, deux fois : sans la queue, puis avec. On y lit la raie décalée, les deux nappes de part et d'autre, le point de convergence en arrière du sommet, la barrette dans le plan horizontal, et le départ de la queue. Aucune autre image du dépôt ne donne cela. |
| `sources/astra/8-raie-dessus/raie-dessus-planche.png` | cheveux | dessus | genere | 500 px | La même paire, plus le modèle de l'essai 12 vu de dessus en dessous. Document de travail à ouvrir en premier pour tout ce qui touche à la raie. |
| `sources/astra/10-rotation-360/*` | cheveux | face, trois-quarts, profil-gauche, profil-droit, dos, trois-quarts-arriere | genere | 150 px | **Une rotation complete de Mira en tenue**, corps entier, 300 images. Seule source ou la coiffure est coherente d'un angle a l'autre : nos quatre dessins sont independants et se contredisent parfois. Generee : ne jamais relever dessus. |
| `sources/astra/9-vues-manquantes/*-1.png` | cheveux | profil-droit, trois-quarts-arriere | genere | 400 px | **Profil droit et trois-quarts arrière droit**, les deux angles sans dessin dans la planche de tête. Mèche de joue longue, jusqu'à la bouche — version retenue par Louis. Générée : à contrôler contre `corps-profil-droit.png` avant de servir de relevé. |
| `sources/astra/9-vues-manquantes/*-2-*.png` | cheveux | profil-droit, trois-quarts-arriere | genere | 400 px | La même paire d'angles, mèche de joue courte, jusqu'au nez. Variante écartée, gardée comme trace. |
| `sources/astra/2-sculpture/visage.png` | tete | face, trois-quarts, profil-gauche | dessin | 900 px | **Le plus gros grossissement des dessins** : face, trois-quarts à 38°, profil, recadrés serré. La frange et le pan de tempe s'y lisent mèche par mèche. C'est l'échelle à laquelle relever. En dessous, le relief Tripo correspondant. |
| `sources/astra/5-frange/Mira-frange.png` | cheveux | face, trois-quarts, profil-gauche | dessin | 700 px | Les trois mêmes vues recadrées grand, avec les guides A, B et C de la frange tracés par Astra. Porte une mesure : à 38°, les deux abscisses diffèrent de 54 px. |
| `sources/astra/2-sculpture/corps.png` | corps | face, dos, trois-quarts-arriere | rendu | 200 px | Dessin de face et dessin de dos aux deux bouts ; entre eux six vues 3D en pied dont un **trois-quarts dos**, le seul sur un corps entier. |
| `sources/astra/3-smart-mesh/*` | corps | face, trois-quarts, profil-gauche | rendu | 200 px | Silhouettes et têtes Tripo en 10 000 et 25 000 faces, pour comparer les volumes. La queue y est une pièce séparée, bien lisible de profil. Pas de mèche. |
| `sources/astra/4-relief/*` | corps | aucun | rendu | — | Relief du ventre et des bras. Rien sur les cheveux. |
| `sources/louis/02-*.png` | cheveux | trois-quarts-arriere | rendu | 300 px | Rendu gris de la V14 vu de trois-quarts arrière : grosses mèches-pétales séparées, nuque, départ de la queue. Un des rares cadrages de cet angle. |
| `sources/louis/03-*.png` | cheveux | dos | dessin | 250 px | En haut, deux dessins encrés dont un **dos / trois-quarts dos** absent de la planche de tête : nuque, masse arrière avec ses reflets en bandes verticales, dégradé vers le clair, base de la queue. En bas, les rendus V14 correspondants. |
| `sources/louis/05-*.png` | cheveux | dos | dessin | 200 px | Gros plan du dos de la tête : nuque, pointes en dents sur le col, attache et premier coude de la queue. Recadrage de `corps-dos`, peu net. |
| `sources/louis/06-*.png` | tete | trois-quarts | annote | 300 px | Crâne **nu** annoté en rouge. Aucun cheveu. |
| `sources/louis/07-*.png` | tete | profil-gauche | annote | 300 px | Crâne **nu** annoté en rouge. Aucun cheveu. |
| `sources/louis/1[2-6]-*.png` | cheveux | face, trois-quarts, profil-gauche, dos | annote | 300 px | Les quatre défauts de la coque, entourés en rouge sur des recadrages de la planche de tête : largeur de dos, bord arrière droit, oreille au trois-quarts, ligne de front. |
| `sources/louis/1[7-9]-*.webp` | cheveux | face, trois-quarts, profil-gauche | annote | 300 px | Retours sur les essais 6 et 7 : tracé de la raie, profil annoté, trois-quarts contre Tripo. |
| `sources/louis/2*-*.webp` | cheveux | face, trois-quarts, profil-gauche | annote | 300 px | Retours sur les essais 7 à 10 : départs, tempe, intention de direction, frange encrée. |
| `sources/louis/3[0-4]-*.webp` | cheveux | trois-quarts, profil-gauche | annote | 300 px | Retours sur les essais 11 et 12 : superposition devant l'oreille, coupe des rubans, planche de volumes de repli. |
| `sources/louis/3[5-9]-*.png` | cheveux | face, trois-quarts, profil-gauche, dos | annote | 400 px | Corrections de la carte des pièces, 26 et 27 décembre : mèche qui passe dessous, mèches du haut, mèche devant l'oreille, arcs du dos, attache recalée. |
| `sources/louis/4[0-2]-*.png` | cheveux | trois-quarts, profil-gauche, dos | annote | 400 px | Suite des corrections : mèche D au trois-quarts, lignes des mèches de dos, la raie tracée et nommée. |
| `sources/louis/43-*.png` | cheveux | profil-droit | annote | 300 px | Retour sur l'essai 15 : la pointe de la mèche A3 ne se referme pas, entourée en rouge. |
| `sources/louis/44-*.png` | cheveux | trois-quarts-arriere | annote | 200 px | Retour sur l'essai 14 : les sillons tracés en jaune, avec des points d'interrogation. Le centre corrigé en rouge. |
| `sources/louis/*` | — | aucun | annote | — | Les autres retours de Louis : bikini déchiré, visage souhaité, yeux de travers, schéma de machine, réglages Tripo. Rien sur les cheveux. |
| `sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg` | externe | face, trois-quarts, profil-gauche, profil-droit, dos, dessus | externe | 300 px | **Un maillage de chevelure sous huit angles, dont le dessus et le dessous-arrière.** La seule référence montrant qu'une nappe arrière continue est la pratique courante, et que son dessous est ouvert. |
| `sources/references-externes/planche-controles-vrm/*` | externe | aucun | externe | — | Une planche de **contrôles** d'un autre personnage : normales en fausses couleurs, carte de distance, grille versions × angles, masques. Référence de méthode, pas de forme. |
| `sources/references-externes/topologie-boucles/rubans-cheveux-longs.png` | externe | face | externe | 400 px | Cheveux longs en rubans de quadrilatères séparés, larges et peu nombreux, posés sur une calotte continue visible au sommet. |
| `sources/references-externes/*` | externe | aucun | externe | — | Autres références : topologie du corps, visage de saruda_ken, religieuse, Conxel, character-3d, captures à trier. Aucune ne montre Mira. |
| `sources/essais/*` | cheveux | face, trois-quarts, profil-gauche, dos | rendu | 300 px | Vues et coulisses des essais 5 à 13 : passes écartées, contrôles par angle, recadrages. Historique, pas référence. |
| `planches/Mira-profil-Tripo.png` | cheveux | profil-gauche, trois-quarts, trois-quarts-arriere | rendu | 400 px | Profil, trois-quarts avant et arrière de l'essai 7 et de Tripo, avec les dessins recadrés grands en colonne de droite. Sa dernière ligne pose explicitement le trois-quarts arrière. |
| `planches/Mira-detail-raie.png` | cheveux | face | rendu | 500 px | Gros plan du départ de la frange, avec la carte des pièces en couleurs : carré, frange, mèche « Raie », tempe, sous-couche. |
| `planches/Mira-carte-pieces.png` | cheveux | face, trois-quarts, profil-gauche, dos | annote | 400 px | La carte de lecture : les neuf pièces, leurs trajets en arcs, leur rang de recouvrement, sur les quatre vues dessinées. |
| `planches/Mira-largeurs.png` | cheveux | face, trois-quarts, profil-gauche, dos | annote | 400 px | Les largeurs mesurées : écartement des trajets, et les dents du bord bas relevées sur le contour. |
| `planches/*controles*.png` | cheveux | face, trois-quarts, profil-gauche, profil-droit, dos, trois-quarts-arriere | rendu | 200 px | Rangées de contrôle d'un essai sur huit à dix angles, dont le profil droit et le trois-quarts arrière que ne mesure aucun chiffre. |
| `planches/*` | cheveux | face, trois-quarts, profil-gauche, dos | rendu | 300 px | Planches des versions et des essais, V03 à V21 puis essais 1 à 15. Historique du modèle : utile pour comparer deux états, jamais comme source. |

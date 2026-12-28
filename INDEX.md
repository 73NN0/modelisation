# Index

Fabriqué par `outils/indexer.py`. Ne pas modifier à la main.

## Racine

| Fichier | Contenu |
|---|---|
| `.gitattributes` | Dit à Git comment traiter les modèles et les images |
| `.gitignore` | Ce que Git ne garde pas |
| `AGENTS.md` | Consignes et état du projet, pour toutes les IA |
| `CLAUDE.md` | Renvoie Claude Code vers AGENTS.md |
| `DECISIONS.md` | Ce qui est tranché, par qui, pourquoi, et ce qui attend |
| `INDEX.md` | Cette page |
| `README.md` | Page d'accueil, pour Louis |
| `REVUE-OPUS.md` | Guide de revue indépendante, état des cheveux et intégration dans le dépôt de Louis |
| `VERSIONS.md` | Chaque version : ce qui change, avis de Louis, où la trouver |
| `flake.lock` | Versions exactes des paquets du flake |
| `flake.nix` | Environnement de travail Nix : Python, numpy, scipy, opencv, pandoc, chromium |

## .claude/skills/modelisation-personnage-3d

| Fichier | Contenu |
|---|---|
| `SKILL.md` | Le skill : résumé de la méthode pour une IA |

## .claude/skills/modelisation-personnage-3d/exemple

| Fichier | Contenu |
|---|---|
| `*` | Exemple complet : planche, relevé et tête obtenue |

## .claude/skills/modelisation-personnage-3d/images

| Fichier | Contenu |
|---|---|
| `*` | Images du guide |

## .claude/skills/modelisation-personnage-3d/references

| Fichier | Contenu |
|---|---|
| `guide.md` | Le guide complet, texte source du PDF |

## .claude/skills/modelisation-personnage-3d/scripts

| Fichier | Contenu |
|---|---|
| `*` | Scripts réutilisables pour un autre personnage |

## atelier

| Fichier | Contenu |
|---|---|
| `ARBITRAGES.md` | Exceptions aux contrôles : seul Louis y écrit |
| `ARBRE.md` | L'arbre en version lisible (fabriqué) |
| `CATALOGUE-VUES.md` | Quelle image montre quel angle : à ouvrir avant tout relevé |
| `ETUDE-IA.md` | Étude du code de TripoSG, entraînement d'une IA, ROCm, plan du cours |
| `LISEZ-MOI.md` | L'atelier, second projet : ce qu'il vise, ses fichiers |
| `PASSATION-K.md` | Reprise pour Opus et Louis, scènes, vues, bilan K et séparation à étudier entre queue liquide et carré |
| `REFERENCES-DIFF.md` | Chaque référence comparée à la méthode, comme un diff |
| `arbre.json` | L'arbre de décision : noeuds, branches, opérateurs, contrôles |
| `carte-cheveux.md` | La carte de la coiffure : neuf pièces, leurs trajets, leurs largeurs mesurées, et ce qui reste à trancher |
| `discussion-cheveux.md` | Fil des remarques de Louis sur les cheveux, croquis 17 à 34 et corrections de lecture |
| `essai-10.md` | Préférences de Louis, encrage et limites visibles de profil |
| `essai-11.md` | Retour de la pointe vers la joue, contrôles et recouvrement par Carre_01 |
| `essai-12.md` | Profondeur de la boucle de joue sous le pan latéral, résultats et limites |
| `essai-13.md` | Lecture des plis et de la pointe derrière le lobe, limites du shader |
| `essai-5.md` | Reproduire l’essai 5, interpréter les contrôles et leurs limites |
| `essai-6.md` | Observations de Sorin, reproduction et limites du rendu Encre et jade |
| `essai-7.md` | Raie, hypothèses de départ, trois passes, mesures et limites |
| `essai-8.md` | Frange, étude des recouvrements et résultats des trois passes sur l’avant |
| `essai-9.md` | Tempe bifurquée, trois passes, test de brise et limites |
| `essais.jsonl` | Le journal des essais, un par ligne, jamais effacé |
| `frange-a.md` | Retour de Louis sur la frange A et reproduction du témoin |
| `frange-b.md` | Comparaison des racines, avis sur les deux références japonaises et limites de l’étude B |
| `frange-c.md` | Frange C, raccord du pan A2 guidé par huit coupes de Tripo 25K |
| `frange-d.md` | Frange D, continuité au profil et limites à 80° |
| `frange-e.md` | Coiffure E assemblée, lecture du dessus, neuf angles et limites de mouvement |
| `frange-h.md` | Méthode, contrôles et limites du sommet H |
| `frange-i.md` | Retour au profil de Louis et comparaison au témoin sans les dix pans |
| `frange-k.md` | Observations de J et K, limites de la matière et géométrie du raccord |
| `galerie-cheveux.html` | Galerie locale des planches, références, passes et vues de diagnostic de la coiffure |
| `pans-et-mesures.md` | Frange, étude vidéo par pans, lecture d’anime-body et contribution de Voile et Rappel |
| `profil-tripo.md` | Étude du profil après l’essai 7, annotation de Louis et pistes tirées du 25K |
| `reference-lily.md` | Ce que Lily d’Azur Promilia apprend pour la finition : hiérarchie des mèches, nuque à trois rangs, accents transversaux, et précaution de licence |
| `revue-k-opus.md` | Revue indépendante de K par Opus : nuque, textures, queue liquide, désaccords avec Astra et essais proposés |

## atelier/cours

| Fichier | Contenu |
|---|---|
| `01-representations.md` | Cours : maillage, courbes, champs implicites, particules ; pourquoi l'essai 4 n'a rien corrigé |
| `02-matiere-et-animation.md` | Cours : rappel vers une forme désirée, quelle technique pour quel comportement, ce que Nine doit fournir |
| `LISEZ-MOI.md` | À quoi sert le dossier cours, et ce qu'une leçon doit respecter |

## atelier/operateurs

| Fichier | Contenu |
|---|---|
| `extraction.py` | Opérateur : d'un champ (métaballes, SDF) à un maillage, grossier puis fin |
| `rubans.py` | Opérateur : une mèche en ruban (guide, largeur, épaisseur, bombé) |

## modele

| Fichier | Contenu |
|---|---|
| `mira.blend` | Mira, version actuelle, pour Blender |
| `mira.glb` | Mira, version actuelle, pour le moteur |

## modele/scripts

| Fichier | Contenu |
|---|---|
| `LISEZMOI.md` | Comment reconstruire Mira, et les formules du regard pour le moteur |
| `armure.py` | Toute la tenue |
| `build.py` | Lance toute la construction : corps, mains, tête, tenue |
| `cheveux_arriere.py` | Essai 14 : la masse arrière en une nappe creusée de six sillons, avec son contrôle de dos |
| `cheveux_blender.py` | Construit les meches avec Blender a partir des guides JSON : courbe, profil en croissant, effilement |
| `cheveux_carte.py` | Carte de lecture de la coiffure : combien de pièces et qui passe devant qui, sans rien construire |
| `cheveux_coiffure.py` | Essai 16 : la coiffure entiere en 21 meches — couche fine, 14 meches arriere, 7 pieces avant |
| `cheveux_controle.py` | Cheveux : contrôle de ce qui se voit, rouge, bleu, jaune |
| `cheveux_coque.py` | Cheveux : construction de la coque, bord bas par angle |
| `cheveux_crane.py` | Cheveux : coupes du crâne V21, pour ne jamais rentrer dans la tête |
| `cheveux_fondus.py` | Cheveux, essai implicite : guides de mèches fondus par union douce, surface extraite |
| `cheveux_lance.py` | Cheveux : refait relevé, coque, contrôle et planche en une commande |
| `cheveux_largeurs.py` | Relevé des largeurs : dents du bord bas et écartement des trajets, sans rien construire |
| `cheveux_meche_a3.py` | Essai 15 : la mèche A3 seule, construite avec l'opérateur rubans_bezier, et son contrôle |
| `cheveux_meches.py` | Cheveux, essai de mèches : coque en sous-couche, frange en rubans, mèche B soulevée |
| `cheveux_passes.py` | Contrôles de normales et de profondeur en fausses couleurs, rastérisés en numpy au cadrage de cheveux_rendu |
| `cheveux_planche.py` | Planche de jugement : une ligne par état, une colonne par angle, avec les deux contrôles de profondeur |
| `cheveux_releve.py` | Cheveux : relevé sur la planche (masques, queue, yeux, recalage) |
| `cheveux_rendu.py` | Cheveux : rendu gris avec Blender, dont deux vues sans dessin |
| `cheveux_tripo.py` | Cheveux : l'arrière caché par la queue, pris sur Tripo et recalé sur la tête V21 |
| `cles.py` | Déformations du regard selon l'angle |
| `corps.py` | Proportions du corps |
| `export.py` | Écrit le .glb et le .blend |
| `lib.py` | Formes de base communes |
| `oreille.py` | Oreille |
| `oreille_validee.pkl` | Oreille acceptée par Louis, figée |
| `planche21.py` | Fabrique la planche de contrôle |
| `poids.py` | Dosage du regard selon l'angle |
| `regard.py` | Teste l'œil lointain, de 0 à 90° |
| `releve.py` | Lecture des contours sur la planche |
| `rendu.py` | Rendu façon dessin |
| `scene.py` | Prépare la scène Blender |
| `sec38.json` | Réglages des sections de la tête |
| `sections.py` | Volume de la tête, en anneaux inclinés |
| `tete.py` | Assemble la tête et le cou |
| `v20.pkl` | Géométrie de la V20, pour comparer |
| `verif21.py` | Contrôle les fichiers exportés |
| `yeux.py` | Yeux, cils et sourcils, tracés pour chaque vue |

## modele/scripts/frange

| Fichier | Contenu |
|---|---|
| `attache_k.py` | Afficher les cinq bandes de l’attache en couleur sur la tête et isolées |
| `bilan_e.py` | Cartographie la raie, vérifie les contacts et montre les couches de E |
| `coiffure_e.py` | Construit la coiffure E, la queue et la barrette à partir de D |
| `controle.py` | Contrôle de largeur, de vide au front, des intersections et de la boucle sous le pan |
| `controle_h.py` | Épaisseurs, coupes, ouvertures et pièces inchangées de G à H |
| `controle_i.py` | Contrôle de continuité, exposition de la sous-couche, contacts et soulèvement de la mèche longue |
| `coupe_k.py` | Orienter cinq mèches vers la demi-queue et reprendre les pointes du carré dans Blender |
| `coupes_c.py` | Mesurer le relief du raccord sur Tripo 25K, B et C |
| `encre_g.py` | Adaptateur Blender de la matière G sur les rubans de F |
| `etude_a.py` | Scènes Blender des franges A et B à partir de la tête V21 ou de l’essai 12 |
| `fils_g.py` | Contrôle Blender des arêtes au repos et du coût par groupe |
| `iris_e.py` | Compte les points jaunes visibles au cadrage de D |
| `lecture_profil.py` | Première surface de profil avant et après masquage des deux petites mèches, sans sauvegarde de la scène |
| `lumiere_f.py` | Étude F, ombres de contact sur la géométrie E |
| `notice_a.txt` | Notice embarquée de la scène A |
| `notice_b.txt` | Notice embarquée de la scène B |
| `planche.py` | Assemblage des deux séries de vues à cadrage constant |
| `profil_d.py` | Comparer les ouvertures entre 80° et 100° sur les scènes C et D |
| `profil_e.py` | Recadre une copie de E pour la fenêtre de contrôle de D |
| `raccord_c.py` | Construire la scène C à partir de B, sans déplacer les racines ni les pointes |
| `raccord_d.py` | Construire la copie D et régler les sections de A3 et Voile dans Blender |
| `racines_i.py` | Adaptateur Blender de H vers I. Reprendre les racines des vingt mèches et retirer les dix pans |
| `raie_h.py` | Reconstruire les dix rubans supérieurs sur la courbure mesurée de G |
| `relief_e.py` | Compare les coupes du sommet des coiffures Tripo, D et E |
| `rubans_a.py` | Reconstruction des trois mèches A depuis leurs courbes |
| `rubans_b.py` | Projection des racines et reconstruction des cinq mèches B |
| `soie_k.py` | Matière douce de K, applicable à J sans changer sa coupe |
| `test_k.py` | Vérifier les contacts de la demi-queue sur cinq poses et les passages dans le crâne |
| `tour_e.py` | Rend les neuf angles fixes ou les 168 vues de la rotation de Mira |
| `tour_k.py` | Rotation autour de K avec une légère plongée au dos |
| `volume_j.py` | Reconstituer la variation du sommet et des largeurs de J à partir de I |
| `vues_k.py` | Rendre des angles fixes à résolution identique pour la comparaison J et K |

## modele/scripts/sources

| Fichier | Contenu |
|---|---|
| `Mira-V12.blend` | Surface de départ du corps, lue par les scripts |
| `*` | Planches lues par les scripts, copies de sources/dessins |

## outils

| Fichier | Contenu |
|---|---|
| `arbre.py` | Vérifie l'arbre de décision et fabrique atelier/ARBRE.md |
| `descriptions.tsv` | Les descriptions de cet index |
| `entree.py` | Lecture du graphe par tâche et vérification des octets contre les pointeurs Git LFS |
| `indexer.py` | Fabrique cet index |
| `mesurer_glb.py` | Mesure un modèle : triangles, pièces, défauts |
| `pdf.css` | Apparence des PDF |
| `pdf.sh` | Refait les deux PDF |
| `test_entree.py` | Recette hors ligne du graphe et des erreurs LFS |
| `vues.py` | Vérifie le catalogue des vues et refait la table « quelle image montre cet angle ? » |

## outils/atelier

| Fichier | Contenu |
|---|---|
| `atelier.html` | Premier prototype de dessin : points sur un dessin, volume en anneaux. Double-clic |

## planches

| Fichier | Contenu |
|---|---|
| `Mira-Coiffure-E.png` | Face, trois-quarts, profil et dos de la coiffure E |
| `Mira-Coiffure-H.png` | Trois portraits de Mira avec les racines reprises |
| `Mira-Coiffure-I.png` | I sous trois angles avec le dessin de lumière mis à jour |
| `Mira-Frange-A.png` | Frange A, essai 12 et décomposition |
| `Mira-Frange-B.png` | Racines A et B de profil et du dessus, puis en contexte |
| `Mira-Frange-C.png` | Relief du front comparé au témoin B |
| `Mira-Frange-D.png` | Ouvertures de profil et raccord D |
| `Mira-Maillage-G.png` | G, rendu et arêtes au même angle |
| `Mira-Matieres-E-F.png` | Trois vues identiques avec deux variantes de matériau |
| `Mira-Matieres-F-G.png` | Lumière commune et ombres individuelles, même géométrie |
| `Mira-Raie-G-H.png` | Raie en filaire et profil droit en couleur sous les mêmes angles, G et H |
| `Mira-Raie-H-I.png` | Référence, retrait des pans, reconstruction et soulèvement dans I |
| `Mira-Soie-J-K.png` | Dessin et trois rendus à angle constant, raccord de cinq mèches sous la queue |
| `Mira-Volumes-I-J.png` | Comparaison de la hauteur et des largeurs de I et J |
| `Mira-arriere-controle.png` | Contrôle de dos de l'essai 14 : rouge en trop, bleu non couvert, contour vert du masque du dessin |
| `Mira-arriere-essai14.png` | Masse arrière, essai 14 : trois vues en gris de la nappe à six sillons |
| `Mira-avant-controles.png` | Raccords de l’avant, trois passes, vues opposées et décomposition |
| `Mira-avant-essai8.png` | Essais 7 et 8, avant et après en relief et en rendu manga |
| `Mira-brise.mp4` | Brise de trois secondes à 24 images par seconde, sans os |
| `Mira-carte-pieces.png` | Les sept pièces lues sur les quatre vues du dessin, à valider par Louis avant tout relevé |
| `Mira-coiffure-essai16.png` | Planche de l'essai 16 : dessin, essais 15 et 16 sur sept angles, normales et profondeur |
| `Mira-coiffure-essai17.png` | Planche de l'essai 17 : 43 meches posees par Blender, calotte rayonnant sur 360 degres |
| `Mira-dessous-controles.png` | Trois passes de la tempe et contrôles sur huit vues |
| `Mira-dessous-essai12.png` | Comparaison des tempes 11 et 12, pan au repos et levé, profil et trois-quarts |
| `Mira-detail-raie.png` | Essai 6, identification des pièces visibles à la naissance de la frange |
| `Mira-encre-essai6.png` | Comparaison des deux rendus de la même coupe avec le dessin |
| `Mira-frange-essai5.png` | Frange, essai 5, vue de référence et retrait temporaire des mèches à −38° |
| `Mira-largeurs.png` | Les largeurs mesurées sur le dessin : place disponible entre pièces, et dents du bord bas |
| `Mira-meche-a3-controle.png` | La mèche A3 comparée au dessin de face et au trois-quarts : vert dedans, rouge dehors |
| `Mira-meche-a3-essai15.png` | Planche de jugement de l'essai 15 : dessin, essais 14 et 15, normales et profondeur |
| `Mira-profil-Tripo.png` | Profil, trois quarts avant et arrière de l’essai 7 et de Tripo, avec le dessin |
| `Mira-profil-controles.png` | Évolution de la virgule, vues opposées et contrôle des couches |
| `Mira-profil-essai11.png` | Profil des essais 10 et 11, détail sous lumière douce et trois-quarts |
| `Mira-raie-controles.png` | Détail des trois passes et angles complémentaires |
| `Mira-raie-essai7.png` | Raie, avant et après correction avec le dessin |
| `Mira-tempe-controles.png` | Trois passes sur le raccord et huit vues de contrôle |
| `Mira-tempe-essai13.png` | Référence, pièces autour de l’oreille et comparaison encrée à géométrie constante |
| `Mira-tempe-essai9.png` | Comparaison Blender des essais 8 et 9, détail de la joue et encrage |
| `Mira-tempe-intention.png` | Retouche générée de la source 20 pour la direction de la tempe, hors Blender |
| `Mira-traits-controles.png` | Trois variantes de trait et neuf contrôles complémentaires |
| `Mira-traits-essai10.png` | Comparaison des encrages 9 et 10 et trois vues de volume sans traits |
| `V03.jpg` | V3, premiers essais d'Astra |
| `V04-V05.jpg` | V4 et V5, études de tête |
| `V05-V06-coiffure.jpg` | V5 et V6, coiffure |
| `V07-expressions.jpg` | V7, clin d'œil et fermeture |
| `V08-V09.jpg` | V8 et V9, tenue |
| `V10-V12.jpg` | V10 et V12, corps seul |
| `V12.jpg` | V12, corps sous tous les angles |
| `V13-*` | V13 : comparaison au dessin, portrait, vues, rotation |
| `V14-*` | V14 : comparaison, détails, portrait, vues, rotation |
| `V15-*` | V15 : comparaison, détails, gris, portrait, visage, vues |
| `V16-controle.jpg` | V16 : coudes et fessiers |
| `V17-tete.png` | V17 : tête nue, dessin en haut |
| `V18-volume.png` | V18 : volume, traits du dessin en rouge |
| `V19-oreille.png` | V19 : oreille |
| `V19-tete.png` | V19 : tête et yeux |
| `V20-controle.png` | V20 : tête branchée au corps |
| `V21-regard.png` | V21 : le regard sous tous les angles |
| `cheveux-coque-etape1.png` | Cheveux, étape 1 : dessin, rendu gris, contrôle de la coque |
| `cheveux-fondus-essai4.png` | Cheveux, essai 4 : les mêmes guides fondus en un volume (union douce) |
| `cheveux-meches-essai1.png` | Cheveux, essai de mèches : contrôle, repos, mèche B soulevée, vues sans dessin |
| `cheveux-meches-essai2.png` | Cheveux, essai 2 : sans coque visible, couche fine et 61 mèches |
| `cheveux-meches-essai3.png` | Cheveux, essai 3 : frange plaquée (le trois quarts fait foi), contrôle pixel par pixel |
| `frange-coupes.svg` | Relief à 40 mm du milieu, côté frange, pour Tripo 25K, B et C |
| `frange-profil-d.svg` | Première surface de profil avant et après correction de A3 et Voile |
| `frange-profil.svg` | Couverture du front de profil sur A et B et localisation des cinq nouveaux jours |
| `frange-racines.svg` | Projection des bords des trois grandes mèches A et B, vues du dessus |
| `frange-sommet-e.svg` | Projection du dessus sans accessoires, sous-couche visible de D et E |

## sources/astra/0-dossier-V12

| Fichier | Contenu |
|---|---|
| `Mira-Opus.*` | Astra : dossier complet sur la V12 |
| `*` | Astra : mesures en coupes de V10 à V12 |

## sources/astra/1-regard-V20

| Fichier | Contenu |
|---|---|
| `*` | Astra : modèle de l'étude du regard |
| `*.zip` | Astra : scripts et explication de l'étude du regard |

## sources/astra/10-rotation-360

| Fichier | Contenu |
|---|---|
| `*` | Mira en rotation 360 degres, corps entier, generee par Astra : la coiffure sous tous les angles d'un seul tenant |

## sources/astra/11-retours

| Fichier | Contenu |
|---|---|
| `*` | Neuf captures transmises par Louis, diagnostic de l’essai 17, réponse à Opus et étude du pan |

## sources/astra/2-sculpture

| Fichier | Contenu |
|---|---|
| `avis.md` | Astra : avis complet sur la sculpture Tripo |
| `*` | Astra : planches de comparaison avec la sculpture |

## sources/astra/3-smart-mesh

| Fichier | Contenu |
|---|---|
| `Mira-Smart-Mesh.blend` | Astra : les deux Smart Mesh démontés, 100 pièces |
| `Mira-Smart-Mesh.md` | Astra : note détaillée, mesures et propositions |
| `*` | Astra : planches visages, orbites, corps, maillage |
| `avis.md` | Astra : message à Louis sur les deux Smart Mesh |

## sources/astra/4-relief

| Fichier | Contenu |
|---|---|
| `*` | Astra : planche du relief perdu |
| `avis.md` | Astra : ce que le 25 000 perd au ventre et au coude, et son idée de projection |

## sources/astra/5-frange

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Astra : ce que contient le dossier de la frange |
| `Mira-frange-Opus.md` | Astra : guides A, B, C de la frange, trois contrôles à réparer |
| `*` | Astra : planche des guides de la frange |
| `reponse-*` | Astra : réponse complète sur la frange, la coque et l'architecture de l'atelier |

## sources/astra/6-matiere

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Astra : ce que contient le dossier de la matière |
| `Mira-goutte.blend` | Astra : essai de mèche en métaballes, animée |
| `reponse-metaballes-*` | Astra : métaballes et nature de Mira (question à Louis) |
| `reponse-sdf-*` | Astra : SDF, fluides, bras extensible, états de Mira |

## sources/astra/7-etudes

| Fichier | Contenu |
|---|---|
| `Atelier-Mira-essai5.md` | Étude de l’atelier, masquage des iris et comparaison des représentations |
| `Deux-gouttes.html` | Démonstration interactive du pont entre deux gouttes |
| `Mira-contexte-etudes-v2.md` | Contexte du cours sur la matière et les transformations, archive du 25 décembre |
| `messages.md` | Trois textes transmis par Louis sur les gouttes, la matière et la construction des cheveux |

## sources/astra/8-raie-dessus

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Astra : ce que contient le dossier de la raie vue du dessus |
| `raie-dessus-dessin.png` | Astra : dessin d'intention de la raie vue du dessus, sans et avec la queue |
| `raie-dessus-planche.png` | Astra : la même vue comparée au modèle de l'essai 12 |
| `reponse-raie-dessus.md` | Astra : les mèches naissent le long d'une raie décalée, pas d'un point |

## sources/astra/9-vues-manquantes

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Astra : ce que montrent les deux vues générées du profil droit, laquelle Louis a retenue, et ce qui reste à comparer au dessin d'origine |
| `profil-droit-et-trois-quarts-arriere-1.png` | Astra, image générée : profil droit (côté sans barrette) et trois quarts arrière droit, mèche de joue descendant jusqu'à la bouche — version retenue par Louis |
| `profil-droit-et-trois-quarts-arriere-2-frange-courte.png` | Astra, image générée : le même profil droit et trois quarts arrière droit, mais la mèche de joue s'arrête vers le nez |

## sources/dessins

| Fichier | Contenu |
|---|---|
| `corps-dos-corrige.png` | RÉFÉRENCE du corps, dos remis à l'endroit |
| `corps-dos-original-INVERSE.png` | Dos d'origine, queue et foulard du mauvais côté : ne pas utiliser |
| `corps-face.png` | RÉFÉRENCE du corps, face |
| `corps-profil-droit.png` | RÉFÉRENCE du corps, profil droit — et le SEUL dessin du côté droit de la TÊTE, celui sans barrette |
| `corps-profil-gauche.png` | RÉFÉRENCE du corps, profil gauche |
| `planche-armure.png` | RÉFÉRENCE de la tenue et de la pose — son panneau gauche montre aussi les CHEVEUX EN MOUVEMENT et le dessus-avant du crâne |
| `planche-combinaison.png` | Première piste de costume, non retenue |
| `planche-tete.png` | RÉFÉRENCE de la tête : quatre vues, avec et sans cheveux |

## sources/essais/anneaux

| Fichier | Contenu |
|---|---|
| `*` | Démonstrateur du corps en anneaux |

## sources/essais/carte

| Fichier | Contenu |
|---|---|
| `largeurs.tsv` | Chiffres du relevé des largeurs, par pièce et par station |

## sources/essais/cheveux-coque

| Fichier | Contenu |
|---|---|
| `*` | Coque des cheveux, étape 1, en .obj (mètres, Z vers le haut) |

## sources/essais/dessous

| Fichier | Contenu |
|---|---|
| `Mira-dessous-essai12.blend` | Scène de départ de la frange, essai 12 de l’archive Astra |

## sources/essais/frange

| Fichier | Contenu |
|---|---|
| `*` | Scènes A à K, rendus, rotations et variantes de géométrie et de matériau |

## sources/essais/relief

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Essai de projection sur la sculpture : résultat et limites |
| `essai-relief.png` | Essai de projection : la planche |
| `essai_relief.py` | Essai de projection : le script |

## sources/louis

| Fichier | Contenu |
|---|---|
| `01-*` | Louis : bikini déchiré en V14 |
| `02-*` | Louis : arrière des cheveux troué en V14 |
| `03-*` | Louis : dessin contre modèle V14 |
| `04-*` | Louis : le visage à atteindre |
| `05-*` | Louis : la nuque à atteindre |
| `06-*` | Louis : trois quarts faux de la V17, entouré |
| `07-*` | Louis : profil de la V17, entouré |
| `08-*` | Louis : yeux de travers dans l'étude d'Astra |
| `09-*` | Louis : schéma de sa machine et de sa VM |
| `10-*` | Louis : réglages de Tripo |
| `11-*` | Louis : option Smart Mesh de Tripo |
| `12-*` | Louis : coque trop large à droite, de dos |
| `13-*` | Louis : arrière de la coque en mur droit, de profil |
| `14-*` | Louis : la queue cache l'arrière sur le contrôle de profil |
| `15-*` | Louis : encoche de l'oreille, de trois quarts |
| `16-*` | Louis : bord droit sur le front, côté barrette |
| `17-raie-et-queue.webp` | Louis, tracé de la raie et hypothèse de longueur détachée |
| `18-profil-frange-tempe-nuque.webp` | Louis, profil annoté après l’essai 7, frange, tempe, attache et nuque |
| `19-essai7-trois-quarts.webp` | Louis, détail de la première colonne de la planche Tripo, Mira essai 7 à +38° en matériaux de contrôle |
| `20-tripo-et-dessin.webp` | Louis, volumes de Tripo et dessin de référence, avec et sans queue |
| `21-departs-annotes.webp` | Louis, départs, arche et raccords de la tempe à +38° sur l’essai 7 |
| `22-tempe-essai8.webp` | Louis, raccord en relief et petite pointe isolée de l’essai 8 |
| `23-tempe-dessin.webp` | Louis, trajet commun sous la barrette et séparation autour de l’oreille |
| `24-intention-tempe.webp` | Louis, copie de la planche de direction retenue pour la tempe |
| `25-ouverture-frange.webp` | Louis, fente injustifiée à éviter dans la frange de la planche d’intention |
| `26-volume-doux.webp` | Louis, préférence pour la douceur du profil et de la nuque sur la planche d’intention |
| `27-frange-encree.webp` | Louis, frange encrée de l’essai 9 et superpositions au-dessus de l’œil |
| `28-tempe-encree.webp` | Louis, mouvement de la mèche devant l’oreille et pointes de la nuque |
| `29-virgule-profil.webp` | Louis, la mèche en virgule devant l’oreille sur le profil avec queue |
| `30-tempe-superposition.webp` | Louis, gros plan des chemins rouge et jaune devant l’oreille |
| `31-coupe-rubans.webp` | Louis, coupe des deux mèches superposées |
| `32-profil-superposition.webp` | Louis, trajets de la boucle et du pan sur le profil entier |
| `33-volumes-de-repli.webp` | Louis, planche d’intention retenue comme piste de repli pour les grands volumes de la coupe |
| `34-retour-tempe-12.webp` | Louis, comparaison des essais 11 et 12 avec préférence pour la tempe de l’essai 12 |
| `35-profil-meche-qui-passe-dessous.png` | Louis, la mèche de tempe qui passe sous A3, sous B2 et sous C et ressort derrière l'oreille |
| `36-face-meches-du-haut-et-du-milieu.png` | Louis, de face : les mèches passent par le haut du crâne, et une mèche descend au milieu du front |
| `37-profil-meche-devant-oreille.png` | Louis, de profil : la mèche fait le tour par le haut avant de tomber droit devant l'oreille ; croix sur l'attache |
| `38-dos-meches-en-arcs.png` | Louis, de dos : six arcs qui redescendent verticalement, à la place de rayons droits |
| `39-profil-et-dos-attache-corrigee.png` | Louis, attache de la queue barrée et corrigée de profil et de dos, sillon resitué en rose, mèche D retracée |
| `40-trois-quarts-meche-dessous.png` | Louis, la mèche D au trois-quarts : elle file vers l'arrière et une partie descend devant l'oreille |
| `41-dos-lignes-des-meches.png` | Louis, de dos : six arcs redessinés sur les lignes claires du dessin, et centre de l'élastique ramené à droite |
| `42-profil-la-raie.png` | Louis, de profil : la raie, courte, du sommet au milieu du crâne avant ; ma version trop longue rayée en jaune |
| `43-essai15-pointe-coupee.png` | Louis, l'essai 15 de profil, cheveux à gauche et crâne nu à droite : un rond rouge entoure une pointe de mèche coupée net devant l'oreille |
| `44-sillons-incompris.png` | Louis, trois vues empilées de la masse de cheveux (rendu gris, puis deux en fausses couleurs) : des sillons tracés en jaune et des points d'interrogation, il ne comprend pas d'où ils viennent |
| `45-racines-front.webp` | Profil A annoté par Louis, racines et vide devant le front |
| `46-dessus-racines.webp` | Maillage en huit vues indiqué par Louis pour le départ des mèches |
| `47-profil-aplomb.webp` | Louis repère la verticale au-dessus du bord antérieur de l’oreille |
| `48-retour-raie-h.webp` | Louis décrit les petits pans de la raie de H comme des tuiles |
| `50-retour-casque-j.webp` | Louis repère sur J la hauteur, la nuque et le départ de la demi-queue |
| `51-dessus-demi-queue.webp` | Illustration de dessus transmise par Louis après K, directions des mèches et reflets du jade |
| `52-matiere-cheveux-cuivre.webp` | Référence de Louis après K pour le contraste entre la matière des cheveux et celle de la peau |

## sources/lourds

| Fichier | Contenu |
|---|---|
| `LISEZ-MOI.md` | Les deux fichiers trop lourds pour Git |

## sources/notes

| Fichier | Contenu |
|---|---|
| `Corps-planches-4-vues.md` | Lecture des quatre planches du corps |
| `Methode-modelisation-Mira.md` | Claude : première méthode, celle qu'Astra a retrouvée. Remplacée par le guide |
| `Mira-V13-notes.md` | Note de la V13 |
| `Mira-V14-notes.md` | Note de la V14 |
| `Mira-V15-construction.md` | V15 : comment elle est construite, corps et tenue |
| `Mira-V15-etat.md` | V15 : état et pourquoi le profil échoue |
| `Mira-V17-tete.md` | Note de la V17 |
| `Mira-V18-volume.md` | Note de la V18 |
| `Mira-V19-oreille-yeux.md` | Note de la V19 |
| `Mira-V20-revue.md` | Critique de la V20 et de l'étude d'Astra |
| `Mira-V20-tete-branchee.md` | Note de la V20 |
| `Mira-V21-regard.md` | Note de la V21, avec les formules pour le moteur |
| `Revue-Opus-V12.md` | Claude : revue de la V12 |
| `Tete-V16-ecarts-mesures.md` | V16 : écarts de la tête avec le dessin |
| `Tete-V17-revue.md` | Critique de la V17 |
| `Tripo-reference-revue.md` | Première lecture de la sculpture Tripo |
| `Video-Manaimovie-lecons.md` | Leçons de la vidéo de Manaimovie |

## sources/references-externes

| Fichier | Contenu |
|---|---|
| `A-TRIER.md` | Liens non triés vus sur X, à évaluer avant usage |
| `cap*` | Captures de cette vidéo |
| `ref2.webp` | Niveau 3 visé plus tard, d'un autre auteur |
| `ref3.webp` | Femme-chat de Manaimovie, niveau 2, d'un autre auteur |
| `ref4.webp` | Religieuse, niveau 1, d'un autre auteur |
| `video-religieuse.mp4` | Vidéo low poly de 37 s, d'un autre auteur |

## sources/references-externes/A-TRIER

| Fichier | Contenu |
|---|---|
| `*` | Images collées en vrac depuis A-TRIER.md |

## sources/references-externes/anastasia-codex

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Modèle 3D de tête fait avec Codex dans Blender, validé de face seulement |
| `*` | Capture liée à anastasia-codex/LIENS.md |

## sources/references-externes/bezier-meches

| Fichier | Contenu |
|---|---|
| `*` | Mèches de devant refaites en courbes de Bézier : section en croissant, pointe en un sommet, 78 min contre 6 h 30 |
| `fil.md` | Texte intégral du fil sur les mèches en courbes de Bézier, tel que transmis par Louis |

## sources/references-externes/character-3d

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Dépôt CheshireMew/character-3d, licence MPL-2.0, scripts à lire avant installation |

## sources/references-externes/conxel

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Dépôt Conxel : un pixel porte sa pièce et sa couche ; licence et leçon |

## sources/references-externes/flux-27

| Fichier | Contenu |
|---|---|
| `*` | Vidéo et sept captures de Louis sur maillage, retouches et génération. Lecture dans REFERENCES-DIFF. |

## sources/references-externes/planche-controles-vrm

| Fichier | Contenu |
|---|---|
| `*` | Planche de contrôles d'un modèle VRM anime trouvée par Louis : grille versions x angles, masques, décomposition |

## sources/references-externes/religieuse-maj

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Religieuse refaite avec Opus 5.6 et nano banana 3, chiffres de l'auteur non vérifiés |
| `*` | Vidéo liée à religieuse-maj/LIENS.md |

## sources/references-externes/saruda-ken-visage

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Fil de saruda_ken : tête anime avec Claude et des cartes de normales |
| `*.mp4` | Rendu final de la tête de saruda_ken, 14,5 s |

## sources/references-externes/saruda-ken-visage/fil

| Fichier | Contenu |
|---|---|
| `*` | Capture du fil de saruda_ken, traduite |

## sources/references-externes/saruda-ken-visage/images

| Fichier | Contenu |
|---|---|
| `*` | Image jointe au fil de saruda_ken (vues, normales, profondeur, maillage) |

## sources/references-externes/sorin

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Vidéo « Cube to Sorin » : d'où elle vient |
| `*.mp4` | Vidéo « Cube to Sorin », 30 s : anneaux, cheveux en deux étages |

## sources/references-externes/topologie-8-vues

| Fichier | Contenu |
|---|---|
| `*` | Topologie d'une chevelure anime sous huit angles, dont la première vue du dessus du dépôt |
| `expressions-tournant.mp4` | Vidéo du fil : la tête tourne en montrant les expressions faciales et les cheveux posés sur le maillage |
| `fils.md` | Textes intégraux des deux fils d'origine (L_ARCH_01 et zenmai_lab555), avec leurs adresses |

## sources/references-externes/topologie-boucles

| Fichier | Contenu |
|---|---|
| `LIENS.md` | Images de topologie (boucles et lignes musculaires) trouvées par Louis, auteur à retrouver |
| `rubans-cheveux-longs.png` | Topologie de cheveux longs en rubans de quadrilatères, trouvée par Louis |
| `*` | Image de topologie liée à topologie-boucles/LIENS.md |

## sources/tripo

| Fichier | Contenu |
|---|---|
| `mira-10000.glb` | Tripo 10 000 quads : pour la silhouette de loin |
| `mira-25000.glb` | Tripo 25 000 quads : pour démonter et mesurer |

## syntheses

| Fichier | Contenu |
|---|---|
| `Guide-modelisation.pdf` | Le comment : la méthode complète, à lire |
| `Mira-reference.md` | Le cas de référence : chaque problème, son raisonnement, sa solution, sa preuve (remplace le carnet) |
| `Mira-reference.pdf` | Le cas de référence, à lire |

## syntheses/images

| Fichier | Contenu |
|---|---|
| `*` | Images du cas de référence |

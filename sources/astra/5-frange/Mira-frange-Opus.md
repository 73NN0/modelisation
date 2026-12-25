# Mira · Frange, mouvement et contrôle indépendant

Avis pour Louis et Opus · 24 décembre 2026  
Base lue et vérifiée dans `mira-lrf.bundle` · `main` à `0a140beaaf089ae6f0030f2984761241ebfe21dd`. La planche corrigée fournie ensuite montre la coque v2. Le code de cette correction et P29 sont absents de cette révision. Contrôler les remarques sur la version intégrée avant toute modification. Aucune modification du dépôt ou du modèle.

## Consigne proposée pour la prochaine passe

Sur une copie de la coque corrigée, faire un essai du seul mouvement de la grande mèche droite de Mira. Garder tête, oreilles, regard, corps et tenue V21 intacts. Conserver les clés du regard et les évaluer selon la vue. Montrer la coque seule, la grande mèche au repos, puis la même mèche soulevée et rejetée sur le côté. Inclure la face, les deux trois quarts à ±38° et les deux profils. Pour le profil droit, indiquer l’absence de dessin de référence.

Le critère décisif est ce qu’on découvre sous la mèche. Si une lame rigide reproduit le contour de la mèche baissée, raccourcir la partie cachée de la coque ou entraîner son bord avec la mèche selon que cette matière doit rester ou partir. Si le dessous de la coiffure reste plausible, garder la coque. Examiner le décroché frontal au-dessus du sourcil et la jonction au niveau de la tempe. Une pointe doit pouvoir se soulever sans laisser de trou, de tranche creuse ou de second exemplaire de sa silhouette au repos.

![Hypothèse de découpe et contrôle de la pointe B](Mira-frange.png)

### Lecture du dessin

Trois guides indiquent trois fonctions. A et B peuvent partager une nappe à la racine et se séparer vers les pointes. Les petits éclats graphiques viennent ensuite. Le nombre de guides ne fixe ni le nombre de maillages ni celui des os.

| Guide | À préserver | Mouvement proposé |
|---|---|---|
| A · central | Le triangle ouvert sur le front et la pointe vers le coin interne de l’œil droit de Mira. L’iris reste lisible. | Base solidaire de la raie, petite flexion du dernier tiers. |
| B · droite de Mira, à gauche pour le spectateur de face | La grande diagonale en travers du front, l’espace entre joue et pointe, le retour en crochet. | Mouvement principal, retard de la pointe à l’arrêt. Tester le dessous de la coque avec cette mèche en premier. |
| C · gauche de Mira | La courte virgule entre barrette et joue. Garder le haut de l’oreille visible. | Barrette fixée à la zone stable. L’extrémité de C peut se décoller légèrement. |

Relever les deux bords des mèches sur le dessin non filtré. Pour chaque station du guide, stocker le centre 3D, une direction transversale, deux demi-largeurs si la section est asymétrique, une épaisseur et une influence de la racine. Transporter le repère le long du guide sans retournement puis régler la torsion. Construire des anneaux aplatis, bombés côté lumière, assez épais pour que le profil tienne. Faire suivre les arêtes dans le sens de l’écoulement. Finir chaque pointe par une convergence propre, sans empilement de sommets confondus. Préserver une racine commune visuellement continue. Éviter les surfaces coplanaires.

Dans `outils/atelier/atelier.html`, `maille()` place le centre de toutes les sections d’une pièce à la même profondeur `p.prof`. Ajouter la profondeur et l’orientation **par station** rendrait l’atelier beaucoup plus utile pour B. Une largeur constante ne donnera pas le retour fin de la pointe.

**Pour le caractère liquide**, tester une racine stable, un milieu qui se courbe et une extrémité qui s’affine en s’étirant puis reprend son volume. Commencer par des poses pilotées. Une chaîne courte ou des clés de forme suffisent pour cet essai. Donner aux mèches voisines un mouvement commun, avec un léger décalage aux extrémités. Contrôler le reflet en travers de la racine. Une coque interne opaque risque de devenir visible à travers une matière translucide. Tester le matériau final et son contre-jour. Si Mira se liquéfie entièrement, prévoir aussi la déformation ou le retrait de cette coque. La coque ouverte de construction ne définit pas à elle seule un volume de liquide.

## Relevé indépendant de deux pointes

La planche `Mira-frange.html` permet de refaire le test hors ligne, de modifier les repères et d’exporter les coordonnées en JSON. Les courbes en pointillé sont des propositions graphiques. Les points sont mes relevés manuels sur `sources/dessins/planche-tete.png`, image de 1 774 × 887 px, origine en haut à gauche. Les correspondances entre pointes sont des hypothèses.

| Pointe | Face | Profil gauche | Trois quarts lu | Trois quarts calculé | Écart horizontal absolu |
|---|---|---|---|---|---|
| A | 218, 275 | incertaine | 571, 273 | non calculé | inconnu |
| B | 131, 369 | 952, 334 | 528, 358 | 474,2 et 354,0 | 53,8 px |
| C | 298, 293 | 1 037, 288 | 667, 291 | 662,8 et 289,5 | 4,2 px |

Calcul reproduit avec `recale` et `vers_planche` du dépôt. La face donne x, le profil donne la profondeur d. Pour la démonstration, la hauteur est la moyenne des deux hauteurs recalées. L’abscisse à 38° est indépendante de cette moyenne. Pour B, les deux hauteurs recalées diffèrent déjà de 34 px dans le repère de la V21. Pour C, elles diffèrent de 0,2 px. Précision de lecture limitée à quelques pixels. Résidus des quatre repères de recalage par vue sur la rangée du bas, dans l’ordre de `REP` :

| Face | Trois quarts | Profil |
|---|---|---|
| 6,7 · 4,8 · 2,2 · 13,2 | 6,7 · 3,5 · 3,8 · 6,7 | 4,3 · 8,6 · 9,2 · 6,1 |

B exige de vérifier quelle pointe passe devant l’autre. Une vue peut cacher une branche ou la dessiner autrement. Ne pas déformer le crâne pour combler les 54 px. Si le doute persiste, conserver la diagonale de face et l’ouverture de l’œil à 38°, puis documenter la profondeur choisie. Une fois la vue à 38° utilisée pour le réglage, elle devient une vue de réglage.

**Tripo.** La planche `sources/astra/3-smart-mesh/Mira-Smart-visages.png` montre un passage de la frange devant le front différent entre sculpture, 10K et 25K. Le 25K fourni permet d’isoler le carré, de le couper au sourcil et à la tempe et d’estimer une plage de profondeur. Recaler sur des repères communs stables et publier les résidus. Comparer les séparations entre mèches et front. La HD sert à regarder les transitions. Son GLB est répertorié dans `sources/lourds/LISEZ-MOI.md` et absent de ce bundle. Je n’ai pas transféré de mesures 3D Tripo dans les tracés. Ne pas présenter une profondeur supposée comme une observation du dessin.

## Trois contrôles que je vérifierais avant la frange

1. **Regard évalué.** Dans le bundle, `cheveux_rendu.py` tourne la caméra sans appliquer `poids(angle)`. Le GLB donne des poids initiaux nuls. `cheveux_crane.lire_glb` lit les positions de base. Le masque de `cheveux_lance.py` ne rend que Tete et la coque. J’ai appliqué `poids.py` dans Blender 4.3.2 sur le GLB livré. À +38°, un sommet de l’aile des cils gauche se déplace de 10,90 mm au maximum dans l’espace, soit 10,84 mm en projection orthographique. C’est le maximum sur cette pièce, sans filtrage des parties occultées. Aucune collision n’en est déduite. Vérifier les poids, les cils et les sourcils dans le rendu **et** le masque. Évaluer une copie pour chaque angle, sans modifier la V21.
2. **Occultation.** `rendu_visible` trie les triangles entiers par profondeur moyenne. Pour des surfaces qui se croisent, utiliser un tampon de profondeur par pixel et un identifiant par pièce, avec les mêmes caméras que les mesures. Conserver les masques de l’œil, de l’iris, de la tempe, de l’oreille et de chaque mèche. La zone jaune de l’étape coque désigne un travail reporté. Elle ne décrit pas le tracé de la frange. L’ouverture morphologique de 15 px, utile pour les masses, peut effacer les pointes à juger ici.
3. **Vues sans dessin.** On peut vérifier une racine décollée, la pénétration dans la joue, la continuité d’un mouvement et un intérieur visible sans avoir de dessin. La fidélité de la silhouette reste non documentée. Rapporter ces deux états séparément.

## Concevoir un outil qui survive au changement d’agent

Séparer le moteur de mesure, les données du personnage et l’agent qui propose des modifications. Le même outil doit accepter un dessin seul, un modèle existant ou les deux. L’agent choisit les correspondances sémantiques, propose une déformation ou un changement de topologie et explique les conflits. Le programme calcule les preuves. Louis garde les arbitrages artistiques.

| Élément par tâche | Ce qu’un autre agent doit retrouver |
|---|---|
| Entrées | Révision du dépôt, empreintes des fichiers réellement lus, échelle, axes, pièces identifiées par rôle, sources absentes et usages autorisés. |
| Cible | Contours bruts, repères nommés, visibilité par vue, incertitude, priorité du dessin, zones à préserver, étape responsable de chaque manque. |
| Candidat | Maillage ou guides, paramètres, hypothèse et liste des pièces modifiables. Pour la retopologie, conserver la sculpture de départ et la correspondance avec la nouvelle surface. |
| Mesures | Caméra, pose, clés réellement appliquées, superposition et vues en gris et en couleur. Par défaut local, enregistrer sa position, la grandeur mesurée et le lien vers la preuve. |
| Verdict | Séparer échec, conforme aux tests, reporté, ambigu et non testé. Les contrôles obligatoires absents laissent la tâche ouverte. La validation graphique appartient à Louis. |

**Boucle conseillée.** Reproduire d’abord le dernier état accepté. Figer les cibles et les règles d’évaluation hors des fichiers que l’agent peut modifier pendant l’essai. Rendre un candidat sous les mêmes caméras, puis dans des vues ou poses exclues du réglage. Comparer localement avec le dessin et la version précédente. Garder le candidat seulement si l’objectif progresse sans régression sur les zones protégées. Si l’essai stagne, changer d’hypothèse ou signaler le blocage. Trois essais épuisés signifient que le temps de recherche est écoulé. Une modification de masque ou de tolérance exige une réévaluation de la base et du candidat.

**Tester l’évaluateur lui-même.** Conserver une série d’exemples volontairement fautifs sur copies, chacun avec son défaut attendu et un témoin sain. Inclure le pan fixe quand B se lève, une pupille masquée malgré une silhouette correcte, des clés du regard oubliées à 38°, un mauvais échange gauche/droite et un Tripo requis absent. Exiger que chaque défaut ressorte au bon endroit, sans fausse alerte sur le témoin. Rejouer ces cas après chaque modification du contrôle. Si une règle peut simplement reclasser le défaut en « prévu plus tard », le test doit échouer.

**Pour une sculpture existante.** La retopologie reconstruit les faces et le cheminement des arêtes. Le recalage met les références dans un repère commun. La projection ajuste les sommets sur une surface. Conserver une erreur de distance dans les deux sens, les écarts de normales et les sections locales, puis tester les plis en mouvement. Une faible erreur moyenne peut masquer la disparition du nombril. Une bonne silhouette au repos peut masquer un mauvais coude.

### Sources consultées

- Dépôt Mira, notamment `AGENTS.md`, `DECISIONS.md`, guide 4.7 et 11, fiches P21 à P28, scripts des cheveux et du regard, atelier d’anneaux, planches Tripo et GLB V21.
- [character-3d, alignement](https://github.com/CheshireMew/character-3d/blob/main/references/alignment.md) pour les sources par vue, la distinction entre dessin et hypothèse, et les protections à vérifier.
- [TripoSG](https://github.com/VAST-AI-Research/TripoSG) et [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) comme sources possibles de géométries de travail. Aucune inférence lancée. Aucun lien supposé entre le code de TripoSG et le service Smart Mesh.

# Consignes pour tout agent (Claude, Codex, Astra)

**Périmètre.** Les commandes Python ci-dessous appartiennent au dépôt de recherche existant. Pour le futur outil, partir du graphe et réserver Python à l’interfaçage avec Blender. Voir DECISIONS.md.

**Entrée par le graphe.** Lancer `python3 outils/arbre.py --ouvrir cheveux`, `--ouvrir corps` ou `--ouvrir tete`. Ajouter `--angle dessus` ou `--json` au besoin. `--ouvrir tout` vérifie les fichiers LFS de l’index. Lire les médias indiqués. Une anomalie signale un fichier absent, un pointeur ou des octets différents de l’index. Vérifier les changements locaux avant récupération.

## Où vivent les choses

**`main` porte le savoir commun** : les dessins, les références externes, les
images annotées de Louis, les notes et décisions, le graphe, et l'outillage —
relevé, contrôles, planches de jugement, garde. Tout ce dont les deux côtés ont
besoin.

**Les essais restent sur leur branche** : scripts de construction, planches de
rendu, `.obj`, `.blend` d'essai, `sources/essais/`. Un essai est une tentative,
pas un acquis.

**Mais le graphe sur `main` sait où ils sont.** `atelier/essais.jsonl` liste les
38 essais, chacun avec son champ `ou` : la branche, le SHA, et la commande pour
lire sa trace sans changer de branche.

```
git show astra/frange-bezier:sources/essais/frange/I/vue1.png > /tmp/x.png
```

`atelier/arbre.json` et `atelier/CATALOGUE-VUES.md` désignent de la même façon
ce qui vit ailleurs, avec la syntaxe de git : **`branche:chemin`**.
`outils/arbre.py` et `outils/vues.py` vérifient alors l'objet dans la branche
au lieu du disque.

C'est né d'un échec : la géométrie des essais 5 à 13 existait sur
`astra/frange-flux` depuis trois jours, et rien sur la branche de travail ne
disait où la lire. Opus a reconstruit depuis zéro, en moins bien.


## État
- **Version actuelle : V21**, dans `modele/`. Tête, oreilles et regard jugés très réussis par Louis : **ne pas y toucher**.
- **Cheveux : méthode non tranchée.** La coque (branche `opus/cheveux-mesure`, puis main) a été refusée par Louis le 24 décembre : « travailler par groupes de mèches ». Elle est classée échouée dans `atelier/arbre.json`. Le relevé, le recalage et les contrôles restent valables.
- **Reprise des cheveux.** Consulter [le graphe généré](atelier/ARBRE.md) et les scènes de `sources/essais/frange/`. Les références à astra/frange-flux dans les anciennes notes sont historiques. La scène 12 est dans `sources/essais/dessous/`. Pour les transferts à Louis, fournir le bundle incrémental et ses objets LFS ensemble. Louis se charge du push.
- **Ne rien publier en V22** sans l'accord de Louis. La méthode des cheveux reste ouverte (noeud `cheveux`).
- **Deux projets dans ce dépôt :** Mira, et l'**atelier** (`atelier/`), l'outil qui doit servir à modéliser Mira puis d'autres personnages, des bâtiments, des villes.
- Ensuite : corps de profil, tenue qui suit, mains, squelette, moteur Odin.

## Que lire
Ne pas tout lire. Commencer par cette page. **Avant toute étape, lire dans `syntheses/Mira-reference.md` les fiches qui la concernent** : chaque erreur déjà faite y est décrite avec sa cause et sa solution.

**Et avant tout relevé, ouvrir `atelier/CATALOGUE-VUES.md`** pour voir ce qu'on a déjà sur l'angle qu'on travaille. `INDEX.md` range les fichiers par leur rôle ; le catalogue les range **par angle**, ce qui n'est pas la même chose. Une image classée « référence du corps » peut être la seule à montrer la tête d'un côté qu'on n'a nulle part ailleurs. C'est arrivé deux fois : `sources/dessins/corps-profil-droit.png` est le seul dessin du profil droit, et `sources/astra/8-raie-dessus/raie-dessus-dessin.png` la seule vue de dessus — les deux ont été déclarées inexistantes pendant trois jours de travail sur les cheveux. `python3 outils/vues.py --angle dessus` répond en une ligne.

Puis :

| Tâche | Lire |
|---|---|
| Cheveux | **guide 4.7 puis 11** ; section « Mesurer » et « Cheveux » plus bas ; `modele/scripts/cheveux_*.py` |
| Corps | `sources/notes/Corps-planches-4-vues.md` ; `syntheses/Mira-reference.md` fiches P06, P20, P24 ; guide ch. 6, 9, 10 |
| Regard, moteur | `modele/scripts/LISEZMOI.md` ; `sources/notes/Mira-V21-regard.md` ; guide 8.3 |
| Tripo | `syntheses/Mira-reference.md` fiches P21 à P24 ; `sources/astra/3-smart-mesh/` et `4-relief/` |
| Autre personnage | le guide entier |
| Choisir une méthode, ouvrir une nouvelle partie | `atelier/ARBRE.md`, puis `atelier/REFERENCES-DIFF.md` |
| Comprendre les IA 3D (TripoSG) | `atelier/ETUDE-IA.md` |
| Chercher un fichier | `INDEX.md` |

Le guide est `.claude/skills/modelisation-personnage-3d/references/guide.md`. Dans les notes d'époque, `claude/X.md` désigne `sources/notes/X.md`.

## Construire et contrôler
```text
cd modele/scripts
python3 build.py && python3 export.py      # bpy, numpy, scipy, opencv
python3 outils/mesurer_glb.py modele/mira.glb   # depuis la racine
```
`export.py` écrit `Mira-V21.glb` et `.blend` sur place : les copier en `modele/mira.glb` et `modele/mira.blend` une fois la version acceptée.

**Sur la machine de Louis (NixOS) :** `nix develop` à la racine, puis les commandes ci-dessus. Le flake fournit Python, numpy, scipy, opencv, pandoc, chromium et git-lfs ; Blender est celui du système (5.1.1 au 24 décembre). Dans une VM, Blender exige un affichage virtio, les pilotes graphiques et l'accélération graphique activée dans NixOS ; sinon il plante (« Failed loading SDL3 library », puis erreur EGL au rendu). Les messages EGL qui restent ensuite sont sans effet : les images sont écrites.

## Git LFS (depuis le 25 décembre)
Le dépôt vit sur GitHub et les gros fichiers passent par **Git LFS** : `.blend`, `.glb`, `.pkl`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.pdf`, `.mp4`, `.zip` (liste dans `.gitattributes`).
- **Sans `git-lfs` installé, un clone ne donne que des pointeurs texte** (quelques lignes) à la place des vraies images, planches, `.blend` et `.glb` : rien ne s'ouvre, rien ne se regarde. C'est bloquant pour toute étape qui demande de comparer une planche à un dessin.
- `nix develop` l'installe (paquet `git-lfs` du flake). Sinon : installer `git-lfs`, puis `git lfs install` une fois par machine.
- **Toute commande git qui touche aux fichiers** (`switch`, `checkout`, `merge`, `pull`, `clean`) doit tourner **dans `nix develop`**, sinon : `git-lfs: command not found`, `fatal: the remote end hung up`, et un arbre de travail laissé à moitié écrasé. Vu le 25 décembre sur un `git switch -c`.
- Après un `clone` ou un `pull`, vérifier que les gros fichiers sont bien là : `git lfs pull` au besoin, puis `file planches/*.png` doit dire « PNG image data », jamais « ASCII text ».
- **L'historique complet a été réécrit le 25 décembre** (migration LFS, `git lfs migrate import --everything`) : tous les hash de commit ont changé sur toutes les branches. Un clone fait avant cette date ne correspond plus à rien ; repartir d'un clone frais.
- Un nouveau gros fichier binaire : vérifier qu'il tombe dans une des extensions ci-dessus avant de le committer. Sinon, ajouter son extension à `.gitattributes` (`*.ext filter=lfs diff=lfs merge=lfs -text`) **avant** le premier commit qui l'ajoute.

## Se corriger seul
Louis ne doit pas avoir à repérer les défauts à votre place. Tout ce qu'il fait, c'est comparer le rendu au dessin : faites-le d'abord.

**La boucle, à chaque modification :**
1. `python3 cheveux_lance.py` (ou l'équivalent de l'étape) : planche, pourcentages et `cheveux-defauts.txt`.
2. Lire la section **À CORRIGER** de `cheveux-defauts.txt`. Chaque ligne est une tache d'erreur, avec sa place sur la planche.
3. Pour chaque défaut : le corriger dans les **données** (relevé, bord, cotes), jamais en déplaçant des sommets à la main. S'il vient d'une vraie contradiction entre deux vues du dessin, le **proposer** à Louis avec les deux vues à l'appui. Seul Louis l'écrit dans `atelier/ARBITRAGES.md`. **Un agent ne modifie jamais un contrôle, ses seuils ni ses zones excusées** (la liste `CONTRADICTIONS` de `cheveux_controle.py` sera déplacée hors du code).
4. Relancer. S'arrêter quand la liste À CORRIGER est vide, ou après trois tours. Au-delà, montrer à Louis ce qui résiste, sans s'acharner.
5. **Regarder la planche, pas seulement les chiffres.** En particulier la dernière rangée : les vues **sans dessin** (profil droit, trois quarts arrière). Aucun contrôle ne les mesure. Y chercher les murs droits, les angles vifs, les bandes et les plis, et les comparer au modèle Tripo, qui y sert de référence.
6. Seulement alors, une planche et un compte rendu pour Louis.

**Une silhouette juste ne prouve pas une construction juste** (la coque : 0 défaut, refusée). Chaque partie passe aussi un contrôle de structure : cacher une couche et vérifier ce qui reste dessous, soulever une mèche (contrôles `decomposition` et `meche_soulevee` de l'arbre).

**Chaque essai se note** dans `atelier/essais.jsonl`, réussi ou raté, avec l'avis de Louis et la leçon. Puis `python3 outils/arbre.py`.

**Avant de choisir une méthode** pour une partie nouvelle : lire l'arbre et les références qui la concernent. La coque est née d'une méthode appliquée par réflexe.

**Classer chaque écart** (idée reprise du skill `character-3d`) : écart du modèle, à corriger ; contradiction du dessin, à écrire ; zone cachée, à remplir avec Tripo et à étiqueter [Inference]. Jamais un écart « gommé » sans être classé.

**Pièges déjà vécus :**
- Une zone que le dessin cache (sous la queue de cheval) ne se mesure pas : la coque y copiait le bord du polygone tracé pour retirer la queue, d'où un mur droit. On la remplit avec Tripo.
- Un pourcentage global cache les défauts locaux : 1 % d'une vue peut être un bord bien visible.
- Une coque **en trop** ne s'excuse jamais par une pièce à venir. Seules la frange et la queue peuvent la couvrir.
- Les retours de Louis sont des images annotées dans `sources/louis/`. Une consigne qui en cite une demande de l'**ouvrir** et de la regarder.
- **Dans `tmp/`, le nom groupe les fichiers.** Quand Louis transmet un fil, il dépose le message dans `<sujet>.md` et ses pièces jointes sous le même préfixe : `<sujet>-image1.jpeg`, `<sujet>-video1.mp4`. Tout ce qui partage le préfixe va ensemble, et le `.md` donne le texte — inutile d'essayer de lire X, qui refuse la lecture automatique. Le 27 décembre, Opus a cherché à lire les liens et déclaré les fils « non lus » alors que leur contenu était là, sous ses yeux, dans `tmp/`.
- **`tmp/` se vide.** Son `README.md` dit « les déplacer », pas les copier : après rangement il ne doit rester que ce `README.md`. Vérifier avant de rendre la main.

## Ranger son travail
1. Travailler dans une branche à son nom : `claude/cheveux`, `astra/regard`. Ne jamais écrire dans `main` sans l'accord de Louis.
2. `sources/` : ajouter, jamais modifier ni supprimer.
3. Une version acceptée : remplacer `modele/`, ajouter une planche dans `planches/`, une ligne dans `VERSIONS.md`, mettre à jour « État » ci-dessus.
4. Une décision de Louis : une ligne dans `DECISIONS.md`.
5. Décrire tout nouveau fichier dans `outils/descriptions.tsv`, puis `python3 outils/indexer.py`.
6. Un commit = une seule chose, message en français. L'étiquette (`git tag V22`) vient après l'accord de Louis.

## Travailler avec Louis
- Développeur, pas modélisateur. Lui parler de ce qui se voit ; les mesures vont dans les notes.
- **Une étape, une planche, un accord.** Peu de fichiers, et dire à quoi chacun sert.
- Dire franchement ce qui reste faux. Son œil a corrigé nos mesures plusieurs fois.
- Séparer ce qui est mesuré, vu, déduit et proposé. Ne jamais supprimer les commentaires du code. La sécurité passe avant la performance.

## Mesurer : règles absolues
Ces règles viennent d'erreurs réelles (guide 4.7 et 15). Ne pas les discuter.
0. **Chercher ses sources avant de mesurer.** Ouvrir `atelier/CATALOGUE-VUES.md` et vérifier ce qu'on a pour l'angle travaillé. Ne jamais écrire « aucun dessin pour cet angle » sans l'avoir consulté. Une image ajoutée se décrit là aussi, sinon `python3 outils/vues.py --verifier` échoue.
1. **Mesurer avant de construire.** Aucune forme sans relevé sur la planche.
2. **Ne jamais inventer une valeur.** Si la séparation automatique échoue, tracer un polygone à la main sur la grille. Sinon, s'arrêter et le dire.
3. **Regarder chaque étape en image** avant de s'en servir : masque en couleur sur le dessin, polygone, recalage.
4. **Recaler sur au moins quatre repères** par vue, et donner l'erreur restante de chacun.
5. **Contrôler ce qui se voit** (pièce devant la tête), avec un pourcentage en trop et un pourcentage manquant par vue.
6. **Vérifier le contrôle :** le contour du dessin doit tomber sur le dessin. Sinon, les chiffres sont faux.
7. **Dire honnêtement ce qui reste faux**, en commençant par le plus visible.

## Cheveux
- **Méthode non tranchée** : voir État. Branches candidates et sources : `atelier/ARBRE.md`, noeud `cheveux`.
- **Essai en cours (25 décembre)** : `python3 cheveux_meches.py` → `cheveux-meches.png`. **Plus de coque visible** (décision de Louis) : `cheveux_coque.py` ne donne que le volume à remplir. Couche fine sur le crâne, 26 mèches plaquées, 28 mèches qui remplissent le volume, frange en 7 rubans relevés de face. La profondeur de la frange est réglée par une seule valeur sur le trois quarts (`AVANCE`) ; le profil la met 50 px plus en avant : Louis a tranché : le trois quarts fait foi (`atelier/ARBITRAGES.md`). Le volume du profil, essayé sur les rubans, abîme le trois quarts : il faudra le remplir de plusieurs couches de mèches (essai 3).
- Le dessin gagne : rangée du haut de `planche-tete.png`.
- **Instruments gardés** dans `modele/scripts`, depuis ce dossier : `python3 cheveux_lance.py` refait le relevé, la coque, le contrôle et la planche. Lire l'en-tête de chaque `cheveux_*.py` avant de modifier.
- Relevé (`cheveux_releve.py`) : couleurs, polygones de la queue, ellipses des yeux, repères de recalage. Corriger une donnée là, jamais dans la construction.
- Contrôles à réparer avant de servir à une nouvelle branche (Astra) : appliquer `poids(angle)` du regard au rendu, ouverture de 15 px qui efface les pointes, collection de modèles fautifs.
- Oreille gauche visible ; masse arrière en V sur la nuque ; queue et barrette à la **gauche de Mira**.
- Queue **liquide** : pointes étirées qui se détachent en gouttes (Astra). Essai de métaballes : `sources/astra/6-matiere/Mira-goutte.blend`.
- Les dessins se contredisent : la face montre le côté droit de Mira plus large que le dos. On suit le dos (retour de Louis, P29).

## Corps
- Garder la face. Reprendre l'avant et l'arrière sur les profils dessinés : buste trop haut et trop avancé, ventre trop creusé, taille et hanches hautes trop épaisses vers l'arrière.
- Relever aussi le décalage entre les centres du bassin, de la cuisse et du genou. Le contour d'une botte n'est pas celui de la jambe (Astra).
- Relief : nombril, sillon central, arc des côtes et pli du coude dans la géométrie, comme sur le dessin. Projeter nos anneaux sur la sculpture HD (`sources/lourds/`), avec des arêtes **le long** des plis. Lire `sources/essais/relief/LISEZ-MOI.md` avant.
- Position et proportions : profils dessinés. Relief fin : sculpture. Ne pas mélanger les deux.
- La tenue doit suivre. Le raccord du cou reste à 0 mm d'écart.
- La planche de dos d'origine est inversée : utiliser `corps-dos-corrige.png`.
- Tête V21 : 32 arêtes à plus de deux triangles et 140 triangles plats, points superposés réunis. Invisible aujourd'hui, à nettoyer avant l'animation, sans changer la forme.

## Anciennes affirmations corrigées
| Dans une ancienne note | Correction |
|---|---|
| Les profondeurs du corps (V15, guide 5) sont de bons choix | fausses de profil |
| Aucun profil du corps n'existe | quatre planches existent |
| Trois quarts à 42° | 38° |
| Corriger cils et sourcils selon l'angle suffit | tout l'œil change |
| La tête est trop large | c'était le contour noir ajouté |
| Creuser les côtés du visage | ne convient pas à Mira |
| « Le Tripo HD est la meilleure référence » | 25 000 pour démonter et mesurer, HD pour les transitions de volume, 10 000 pour la silhouette de loin |
| « Cheveux : calotte puis mèches » (ancien guide, ch. 11) | relevé puis coque mesurée ; les mèches viennent après |
| Numéros de pièces du Tripo 25 000 | ils diffèrent entre Claude et Astra : désigner une pièce par son nom, pas par son numéro |

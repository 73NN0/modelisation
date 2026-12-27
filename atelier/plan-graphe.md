# Plan — faire de l'arbre le graphe de la méthode

Écrit le 27 décembre 2026 par Opus, à la demande de Louis, après la discussion
sur l'organisation du dépôt. **Rien de ce plan n'est fait.** Il est posé ici
pour être discuté, pas exécuté.

## Pourquoi

Le dépôt sait **nommer** ses erreurs ; il ne sait pas les **détecter**. La coque
est classée échouée dans `atelier/arbre.json` depuis le 24 décembre, la règle
est répétée dans `AGENTS.md:7` et `:74`, la décision de Louis est dans
`DECISIONS.md:22` — et le 27 décembre Opus a quand même produit une coque
(essai 14), en l'appelant « nappe » et en la rangeant sous une autre branche.

Ce qui tient dans ce dépôt, ce sont les trois outils qui **échouent** quand on
se trompe : `outils/indexer.py` refuse un fichier sans description,
`outils/arbre.py` refuse un essai orphelin, `outils/vues.py` refuse une image
hors catalogue. Rien d'équivalent n'existe pour la géométrie.

## Le graphe existe déjà

`atelier/arbre.json` porte la structure : 9 nœuds, des branches avec leur
`suite` (donc des arêtes), 16 opérateurs, 10 contrôles déclarés avec leur
`fait`, leur `fichier` et leur `etat`, les références, et des règles. **Ce n'est
pas un graphe à créer, c'est un graphe qu'on n'exécute pas.**

Sa règle `verrouillage` prévoit déjà où vivent les seuils :

> « Les contrôles, leurs seuils et les zones excusées vivent dans des fichiers
> que l'agent ne modifie pas. Toute exception passe par `atelier/ARBITRAGES.md`,
> rempli par Louis. »

## Les quatre manques

### 1. Les contrôles n'ont pas de code

`decomposition`, `meche_soulevee` et `bords_partages` sont marqués `a_faire`
depuis le premier jour. Ce sont exactement ceux qui distinguent une coque de
mèches, et `AGENTS.md:63` les cite comme la règle centrale : *« une silhouette
juste ne prouve pas une construction juste »*. Personne ne l'a relevé en
dix-sept essais.

**À écrire** — et ils sont purs, un maillage entre, un verdict sort :

| Contrôle | Ce qu'il mesure | Ce qu'il aurait attrapé |
|---|---|---|
| `pieces` | composantes connexes du maillage | l'essai 14 : une seule pièce pour toute une zone déclarée « en mèches » |
| `pointe` | boucles de bord par composante — une mèche en a **une**, sa racine | le défaut entouré par Louis dans `sources/louis/43` |
| `largeur` | variation du diamètre le long d'une pièce, et dispersion entre pièces voisines | le boudin (guide 11.3) et le peigne (pointes régulières, reproché depuis l'essai 5) |
| `au-dessus-du-crane` | aucune station ne traverse la tête | déjà réimplémenté à la main dans trois scripts |

### 2. Les poids d'échec, calculés et non saisis

Chaque arête porte un poids tiré de `atelier/essais.jsonl` : combien d'essais
sur cette branche, combien d'échecs, et la dernière leçon. **Calculé par
`arbre.py`, jamais écrit à la main** — un poids saisi est faux au bout de trois
jours, comme `decomposition: a_faire` l'a été pendant une semaine.

### 3. Les méta-nœuds d'entrée

Aujourd'hui le point d'entrée est `AGENTS.md`, cent lignes de prose lues en
diagonale. Il faut pouvoir demander « je veux faire les cheveux » et recevoir :
le chemin dans le graphe, les branches échouées avec leur raison, les contrôles
à passer, et les sources de l'angle travaillé (que `CATALOGUE-VUES.md` sait
déjà donner).

### 4. La séparation Mira / générique

Le graphe décrit comment modéliser **un** personnage ; les valeurs de Mira
vivent dans l'instance. La discipline qui protège de l'abstraction prématurée
est simple : **écrire le graphe comme la méthode de Mira, mais sans jamais y
mettre une valeur de Mira.** C'est le deuxième personnage qui dira s'il est
générique.

Réserve honnête : on n'a modélisé qu'un personnage, et pas encore fini. Le guide
s'est déjà fait avoir — « cheveux : calotte puis mèches » y figurait comme règle
générale, et c'était faux.

## Ce que le graphe absorbe plutôt que de s'y ajouter

- `atelier/REFERENCES-DIFF.md` → les apports deviennent des attributs de branche
- `atelier/CATALOGUE-VUES.md` → les sources deviennent des attributs de nœud
- `atelier/INTERDITS.md` (à créer) → les signes mesurables des erreurs connues,
  avec leurs seuils, dans le fichier verrouillé que la règle réclame

Sinon c'est une huitième source de vérité, après `arbre.json`, `essais.jsonl`,
`REFERENCES-DIFF.md`, `Mira-reference.md`, `DECISIONS.md`, `INDEX.md` et
`CATALOGUE-VUES.md`.

## Langage

**Odin** pour le cœur — le graphe et les contrôles géométriques, qui sont purs.
Data-oriented, pas de GC, bindings C triviaux. `nixpkgs#odin` existe
(`dev-2026-05`) ; ni Odin ni Go ne sont installés aujourd'hui, il faut une
ligne dans `flake.nix`.

**Python reste la coquille**, là où une bibliothèque l'impose : Blender pour le
rendu et la géométrie, OpenCV pour le relevé. On échange des **données** entre
les deux, jamais des appels — c'est déjà fait pour les guides de mèches
(`cheveux_coiffure.py --guides` écrit un JSON que `cheveux_blender.py` lit).

Condition préalable : **les scripts Python doivent devenir idempotents**. Tout
chemin déduit de `__file__` ou passé en argument, jamais du répertoire courant.
Trois scripts cassaient encore ce matin ; `cheveux_tripo.py` a été corrigé parce
qu'il bloquait, les autres non.

## Ordre

Les contrôles d'abord, le graphe ensuite. Si on fait le graphe en premier, on y
inscrira des contrôles qu'on n'a jamais fait tourner — exactement ce qui s'est
passé avec `decomposition`.

**Test de recette du garde** : le lancer sur l'OBJ de l'essai 14 et vérifier
qu'il le **refuse**. Un garde-fou qui ne rattrape pas l'erreur qu'on vient de
commettre ne vaut rien.

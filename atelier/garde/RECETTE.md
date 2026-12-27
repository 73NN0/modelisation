# Recette du garde

Un contrôle qui ne refuse jamais rien, ou qui refuse tout, ne vaut rien. Avant
qu'un contrôle devienne bloquant, il doit **reconnaître un défaut connu et
laisser passer un témoin sain**. Règle donnée par Astra le 27 décembre, après
avoir trouvé le bug de l'essai 17.

Chaque contrôle a sa section ici, avec ses cas et le résultat mesuré. Un
contrôle sans recette reste une mesure, pas un test.

---

## `--largeurs` · la géométrie respecte-t-elle son guide ?

Compare, pour chaque pièce, la largeur maximale demandée par le guide JSON à
celle réellement portée par l'OBJ.

### Le défaut qu'il doit attraper

`cheveux_blender.py` donnait le **même objet de profil** à toutes les courbes,
et chaque mèche en réécrivait l'échelle. La conversion en maillage ayant lieu
après la boucle, la dernière mèche imposait sa largeur à tout le groupe : 43
mèches à 39,27 mm là où les guides en demandaient de 8,84 à 73,98.

Trouvé par Astra (`tmp/Mira-diagnostic-essai17.md`), pas par nous — parce
qu'aucun contrôle ne regardait.

### Comment rejouer le défaut

L'option `--profil-partage` de `cheveux_blender.py` réactive l'ancien
comportement. Elle n'existe **que** pour cette recette.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_coiffure.py --guides
blender -b -P cheveux_blender.py -- cheveux_guides.json "$d/sain.obj" A3 D
blender -b -P cheveux_blender.py -- cheveux_guides.json "$d/bug.obj"  A3 D --profil-partage
cd ../..
odin build atelier/garde -out:/tmp/garde
/tmp/garde --largeurs modele/scripts/cheveux_guides.json "$d/sain.obj"; echo "code $?"
/tmp/garde --largeurs modele/scripts/cheveux_guides.json "$d/bug.obj";  echo "code $?"
```

### Les cas et leur verdict, mesurés le 27 décembre 2026

| Cas | Attendu | Obtenu | Code |
|---|---|---|---:|
| A3 et D, construction correcte | passe | écart maximal **0,000 mm** | **0** |
| A3 et D, profil partagé | **échoue** | A3 demandé 56,10 mm, produit **39,27 mm**, écart **16,83 mm** | **1** |
| un OBJ sans guide correspondant (`cheveux_couche.obj`) | ne conclut pas | « aucune pièce mesurable : le contrôle ne prouve rien » | **2** |

Les valeurs 56,10 et 39,27 mm sont exactement celles mesurées indépendamment
par Astra dans Blender 4.3.2. La reproduction est donc exacte, sur deux
implémentations distinctes.

Le troisième cas compte autant que les deux autres : un contrôle qui ne trouve
rien à mesurer doit le **dire**, pas renvoyer « tout va bien ».

### Ce que ce contrôle ne dit pas

Rien sur la justesse artistique des largeurs choisies. Il vérifie que la
géométrie porte les valeurs du guide, pas que ces valeurs soient les bonnes.
Astra, à propos des largeurs relevées entre deux trajets : « elles donnent un
espacement projeté, elles ne fixent pas le diamètre physique d'une section ».

Il ne mesure pas non plus la queue de cheval, qui a un profil rond de 14 points
et non le croissant de 16 : elle est exclue par `--sauf Queue`. Deviner la
taille de section donnerait une mesure fausse sans rien signaler.

---

## Contrôles en attente de recette

Ils sont nommés dans `atelier/INTERDITS.tsv` et dans `atelier/arbre.json`.
Aucun ne doit bloquer tant qu'il n'a pas réussi sa recette ici. Les précautions
sont d'Astra, qui a corrigé chacune de mes propositions initiales.

| Contrôle | Témoin sain à trouver d'abord | Précaution |
|---|---|---|
| pièces mobiles | une surface de fond légitime, qui doit passer | déclarer *ce qui doit bouger indépendamment* : une pièce soudée peut contenir plusieurs zones déformables, et plusieurs objets peuvent masquer une coque fixe |
| pointe refermée | une racine fermée comme celles de l'étude A, qui donne zéro bord | la règle « une boucle de bord par mèche » dépend de la construction ; tester plutôt la pointe localement et les faces dégénérées |
| boudin | une mèche volontairement cylindrique, qui doit échouer | vérifier d'abord la largeur produite et l'indépendance à l'ordre de construction |
| jeu au crâne | une mèche plaquée légitime, qui doit passer | tester les surfaces *entre* stations et les bords du ruban, pas seulement l'axe |
| décomposition, mèche soulevée | — | demandent les pièces nommées, les poses, la caméra et les attentes de visibilité ; un OBJ seul ne les contient pas |

Le cas « essai 14, coque dans une zone exigeant des pans mobiles » que propose
Astra relève du contrôle de **pièces mobiles**, pas de celui des largeurs : il
attend donc que ce contrôle existe.

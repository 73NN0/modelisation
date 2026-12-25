# L'atelier

Le second projet du dépôt, à côté de Mira : l'outil qui doit permettre de modéliser Mira, puis d'autres personnages, des bâtiments et des villes.

**Ce que veut Louis (24 et 25 décembre 2026).** Un jeu vidéo, et un outil de modélisation gratuit dont il garde les droits, que d'autres peuvent rejoindre. L'outil ne remplace pas l'artiste : l'artiste garde la vision, l'outil fait le travail pénible (passer des dessins au volume, refaire le maillage d'une sculpture) et permet aussi à un non-artiste de modéliser. Plusieurs IA peuvent y travailler ; elles doivent se corriger seules, avec les mêmes données, les mêmes opérations et les mêmes contrôles.

**Comment il marche.** Trois étages, proposés par Astra :
- l'**arbre** choisit la méthode, enchaîne les étapes et revient en arrière quand une branche échoue ;
- les **opérateurs** font le travail (anneaux, rubans de Bézier, métaballes, extraction de surface, TripoSG…) ;
- les **contrôles** jugent le résultat. Ils sont verrouillés : un agent ne les modifie pas.

| Fichier | À quoi il sert |
|---|---|
| `arbre.json` | L'arbre lui-même : noeuds, branches, opérateurs, contrôles. Lisible par un humain et par un programme. |
| `essais.jsonl` | Le journal : un essai par ligne, réussi ou raté. Rien ne s'efface, chaque essai est une donnée. |
| `ARBRE.md` | La version à lire, fabriquée par `python3 outils/arbre.py`. |
| `REFERENCES-DIFF.md` | Chaque référence comparée à la méthode, comme un diff Git. |
| `ETUDE-IA.md` | Comment TripoSG transforme une image en forme 3D, comment on entraîne une IA, plan du cours de maths. |
| `ARBITRAGES.md` | Les exceptions aux contrôles. **Seul Louis y écrit.** |
| `operateurs/` | Le code des opérateurs écrits pour l'atelier. |

Le langage final reste à choisir (Odin conseillé, comme le moteur). Le Python d'ici sert à mettre au point ; le JSON est lisible par Odin sans dépendance.

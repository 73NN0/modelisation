# Consignes pour tout agent (Claude, Codex, Astra)

État au 21 décembre 2026. Remplace l'ancienne note « COMMENCER-ICI ». Si une note de `sources/` contredit cette page ou `DECISIONS.md`, **cette page gagne** : les sources sont des photos d'époque.

## État
- **Version actuelle : V21**, dans `modele/`. Tête, oreilles et regard jugés très réussis par Louis : **ne pas y toucher**.
- **Prochaine étape : les cheveux.** Pas commencés sur cette tête.
- Ensuite : corps de profil, tenue qui suit, mains, squelette, moteur Odin.

## Que lire
Ne pas tout lire. Commencer par cette page, puis :

| Tâche | Lire |
|---|---|
| Cheveux | guide ch. 11 ; section « Cheveux » plus bas ; `sources/dessins/planche-tete.png` |
| Corps | `sources/notes/Corps-planches-4-vues.md` ; carnet partie 5 ; guide ch. 6, 9, 10 |
| Regard, moteur | `modele/scripts/LISEZMOI.md` ; `sources/notes/Mira-V21-regard.md` ; guide 8.3 |
| Tripo | carnet parties 5 à 6 ter ; `sources/astra/3-smart-mesh/` et `4-relief/` |
| Autre personnage | le guide entier |
| Chercher un fichier | `INDEX.md` |

Le guide est `.claude/skills/modelisation-personnage-3d/references/guide.md`. Dans les notes d'époque, `claude/X.md` désigne `sources/notes/X.md`.

## Construire et contrôler
```text
cd modele/scripts
python3 build.py && python3 export.py      # bpy, numpy, scipy, opencv
python3 outils/mesurer_glb.py modele/mira.glb   # depuis la racine
```
`export.py` écrit `Mira-V21.glb` et `.blend` sur place : les copier en `modele/mira.glb` et `modele/mira.blend` une fois la version acceptée. Testé avec bpy 5.3.1 ; Louis utilise Blender 4.3.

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

## Cheveux
- Le dessin gagne : rangée du haut de `planche-tete.png`.
- D'abord la calotte et les grandes masses, sans petites mèches. Planche face, trois quarts, profil, dos à côté du dessin, puis attendre l'accord.
- Oreille gauche visible ; masse arrière en V sur la nuque ; queue et barrette à la **gauche de Mira**.
- `sources/tripo/mira-25000.glb` : carré et queue sont des pièces séparées. Étudier la courbe générale de la queue et le vide derrière le crâne ; ne pas copier le maillage.
- Queue **liquide** : pointes étirées qui se détachent en gouttes, dessinées à part (Astra).
- Gouttes : une sphère de 80 triangles suffit à essayer. Celles de Tripo mangent un dixième du modèle.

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
| Numéros de pièces du Tripo 25 000 | ils diffèrent entre Claude et Astra : désigner une pièce par son nom, pas par son numéro |

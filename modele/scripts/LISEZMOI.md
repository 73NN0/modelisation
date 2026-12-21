# Mira / dossier de reprise

Mira est une voleuse slime adulte, destinée à un moteur de jeu personnel. Propriétaire du projet : Louis.
Version actuelle : **V16**. Corps et tenue avancés. **La tête est à refaire** à partir de la planche.

## Contenu

- `Planche-tete-Mira.png` : référence de la tête. Rangée du haut avec cheveux, rangée du bas sans. Face, trois quarts, profil, dos.
- `Mira-armure.png` : référence du corps et de la tenue.
- `Mira-V12.blend` : surface de départ lue par les scripts. Ce n'est pas la version actuelle.
- `corps.py` proportions, `build.py` corps et mains, `tete_mesh.py` tête et cheveux, `armure.py` tenue, `lib.py` formes, `rendu.py` shader et vues grises, `export.py` GLB, `gros.py` et `final.py` planches.

## Démarrer

1. Installer Blender en module Python : `pip install bpy` (5.3.1 utilisé, Python 3.13), avec numpy et opencv.
2. Remplacer les chemins `/home/claude/...` dans les scripts par ceux du dossier.
3. `final.py` lit aussi `v14/f0.png`, absent d'ici : retirer cette partie de la comparaison.
4. `python3 build.py`, puis `python3 export.py`.

## Travail demandé

1. Refaire le crâne et le visage sans cheveux, en traçant sur face, trois quarts et profil. Faire valider avant la suite.
2. Refaire les cheveux d'après la rangée du haut. Queue et barrette du côté gauche de Mira.
3. Garder le corps et la tenue tels quels.

## Règles

- Le dessin passe avant toute règle générale de proportion.
- Les vues de la planche ne sont pas parfaitement alignées en hauteur : recaler chaque vue sur le sommet du crâne, les yeux et le menton avant de mesurer.
- Montrer le visage avec le shader. En gris, les couches de l'œil paraissent empilées.
- Rester économe : une planche de contrôle par étape, pas de vidéo sans demande.
- Budget : 50 000 à 70 000 triangles au maximum, sans chercher à les remplir.
- Détails : document `claude/Mira-V15-construction.md` du projet.

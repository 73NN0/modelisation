---
name: modelisation-personnage-3d
description: Modéliser, corriger ou relire un personnage 3D stylisé (anime, jeu) à partir de dessins, par code ou dans Blender. À utiliser pour relevé sur planche, tête, corps, vêtements, cheveux, yeux, rendu dessin, contrôle.
---

# Modéliser un personnage 3D à partir de dessins

Méthode : **relever sur le dessin, construire en anneaux, superposer, faire valider.** Elle vaut pour tout personnage. Mira n'est qu'un exemple : ne jamais réutiliser ses mesures pour un autre.

## Avant de commencer

1. Lister les vues fournies. S'il manque le profil ou le trois quarts, **les demander**. Une vue absente est une vue inventée : le dire si l'on continue sans.
2. Vérifier que les vues se correspondent (côté des accessoires, hauteur des yeux). Faire trancher l'auteur en cas de contradiction.
3. Demander, si ce n'est pas dit : moteur, budget de triangles, étape voulue, parties déjà validées.
4. Lire dans `references/guide.md` les chapitres utiles à l'étape.

| Étape | Chapitres |
|---|---|
| Raisonner, demander des planches | 2, 3 |
| Relevé, grille, recalage (4.7 : procédure obligatoire) | 4, 5 |
| Tête, cou, oreille | 6, 7 |
| Yeux, sourcils, bouche | 8 |
| Corps, reliefs, mains | 6, 9 |
| Vêtements, plaques, sangles | 10 |
| Cheveux | 11 |
| Rendu | 12 |
| Contrôle, relecture d'un modèle | 13, 15 |
| Squelette (non testé) | 14 |
| Autre type de personnage | 16 |
| Outil développeur et artiste | 18 |

Regarder les images de `images/` citées dans ces chapitres : elles montrent ce que le texte décrit.

Dans le dépôt de Mira, `syntheses/Mira-reference.md` raconte chaque erreur déjà commise, avec sa cause et sa solution. C'est l'exemple complet de la méthode appliquée : le lire avant une étape nouvelle.

## Marche à suivre

1. **Relever** avec `scripts/planche.py` (`grille`). Mettre les points dans un fichier `.json` comme `exemple/releve-tete.json`.
2. **Proportions d'abord** : compter les hauteurs de tête.
3. **Tête nue** : `python3 scripts/tete.py releve.json tete.obj`, puis `python3 scripts/superposer.py releve.json planche.png controle.jpg`.
4. **Corps** en anneaux, bassin partagé en deux, trou d'épaule pour le bras.
5. **Vêtement moulant** : peau découpée par une fonction de bord (`vetement` dans `scripts/formes.py`), jamais une bande séparée.
6. **Cheveux** après validation du visage, et **après relevé** (guide 4.7 et 11). La méthode de construction n'est pas tranchée : la coque a échoué, les branches candidates sont dans `atelier/ARBRE.md`. Jamais des mèches posées sans mesure, et jamais une silhouette juste prise pour une construction juste.
7. **Contrôler** en gris, puis au rendu.

`formes.py` demande le module `bpy` de Blender. Les autres scripts n'ont besoin que de numpy, scipy et opencv.

## Règles

- Le dessin passe avant les règles générales et les tutoriels.
- **Ne jamais inventer une mesure.** Si l'outil échoue, séparer à la main ou s'arrêter et le dire.
- Regarder chaque masque, chaque polygone et chaque superposition **en image** avant de s'en servir.
- Vérifier le contrôle lui-même : le contour du dessin doit tomber sur le dessin.
- Le trois quarts est obligatoire dans chaque contrôle.
- Vues contradictoires : garder un volume cohérent, priorité à la face et au profil. Forme fausse : la corriger.
- Au moins trois anneaux par relief, dont un sur la crête.
- Réorienter les faces avant toute découpe ou tout décalage.
- Iris en disque complet, séparé de la peau. Tout l’œil change avec l’angle (guide, 8.3), pas seulement les cils.
- Un modèle généré (Tripo) est un brouillon de volume : surface guide, jamais modèle final.
- Si un vêtement traverse le corps, corriger le vêtement.
- Une seule chose changée à la fois. Comparer au dessin, pas à la version précédente.
- Un modèle réglé sur un contour suit ce contour : ce score n'est pas une preuve.
- Geler ce qui est validé. Attendre l'accord avant l'étape suivante.

## Ce qu'il faut livrer

Une planche unique (face, trois quarts, profil, dos ; rendu avec les traits du dessin, et gris), le modèle, les scripts, le relevé, et une courte liste de **ce qui reste faux**. À l'auteur, parler de ce qui se voit ; garder les mesures pour les notes techniques.

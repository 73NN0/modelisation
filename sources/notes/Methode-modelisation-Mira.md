# Mira / méthode de modélisation proposée par Opus

21 décembre 2026. À l'attention d'Astra et de Louis. Complète claude/Revue-Opus-V12.md.
Louis a tranché : il juge la V12 très loin du dessin. On vise donc les proportions du dessin.

Étiquettes : [Mesuré], [Vu] = lisible dans la vidéo, [Inference] = déduction non testée.

## Ce que montre la vidéo low poly (37 s, regardée image par image)

| Temps | Étape | À retenir pour Mira |
|---|---|---|
| 3–7,5 s | Trois vues (face, profil, dos), dessinées trois fois : habillée, sans cheveux, corps en tenue simple [Vu] | **Étape absente chez Mira.** Neuf dessins alignés avant toute géométrie |
| 8–10,5 s | Largeur et profondeur relevées ligne par ligne [Vu] | La profondeur vient d'un profil dessiné. La nôtre est inventée |
| 11–13 s | Corps en rangées horizontales régulières, resserrées par endroits [Vu] | Pas de remaillage voxel visible |
| 13,5–18 s | Chaussures, jupe, haut, col, cheveux, voile, couche par couche [Vu] | Le vêtement part du corps terminé |
| 19–22,5 s | Yeux en 10 couches sans texture : 2 ombre du blanc, 4 rouge profond, 5 ton moyen, 7 lumière orange, 9 éclat, 10 cils [Vu] | L'ombre du blanc et les cils ferment le regard |
| 23–26,5 s | 110 os annoncés. Deux couleurs : corps, puis cheveux, voile et jupe [Vu] | Chaînes secondaires séparées du squelette |

Tête de la religieuse sans cheveux : environ 5,75 têtes de haut. Mira V12 hors cheveux : 5,29. Dessin de Mira, cheveux compris et sur talons : environ 7,3. **La V12 a donc une tête plus grosse que la référence low poly elle-même.** [Mesuré, à quelques pixels près]

La vidéo est une démonstration : le procédé réel et les reprises manuelles éventuelles ne sont pas vérifiables. La longue vidéo Manaimovie n'est pas dans le ZIP et n'a pas été vue.

## Cause principale

On a corrigé la forme en 3D, version après version, sans cible de profil. Chaque retouche déplaçait un défaut. Il faut fixer la cible en 2D, puis construire une seule fois.

## Méthode, dans l'ordre

1. **Planche technique.** Face, profil, dos, même hauteur, bras à 35–40°, pieds à plat. Trois couches : tenue d'étude, sans cheveux, habillée. Louis valide le profil. Rien en 3D avant.
2. **Relevé.** Tous les 2 à 3 cm : bords gauche et droit de face, avant et arrière de profil. Tronc, bras et jambes séparés. Garder les centres décalés.
3. **Volumes simples.** Silhouette noire du modèle superposée au dessin, de face et de profil. Critère proposé : écart sous 2 % de la hauteur. Tête comprise.
4. **Corps en anneaux de quads.** Voir ci-dessous.
5. **Test de flexion immédiat**, avant visage et costume : genou, hanche, bras levé.
6. **Tête séparée.** Crâne, puis plans du visage, puis yeux en couches. Juger d'abord en gris, de trois quarts.
7. **Cheveux en grandes masses.** 8 à 12 mèches lisibles, puis les petites. La queue est une seule forme forte.
8. **Costume.** Dupliquer des rangées du corps et les décaler le long des normales. Mêmes poids que le corps. Plaques rigides : un seul os.
9. **Rendu.** Deux ou trois tons nets, contour par coque inversée, reflets dessinés. [Inference] Une grande part de l'effet « dessin » vient de là, pas du nombre de triangles.

## Construire le corps en anneaux

- Tronc : 28 colonnes. Colonne 0 devant, 14 derrière, donc symétrie exacte.
- Entrejambe : l'anneau du bas se partage en deux moitiés. Trois points communs relient l'avant à l'arrière. Chaque jambe démarre avec 18 points.
- Épaule : retirer un bloc de 4 colonnes × 5 rangées. Son bord a 18 points, c'est le premier anneau du bras.
- Membres : anneaux perpendiculaires à l'axe, pas horizontaux.
- Articulations : anneaux tous les 1,5 à 2 cm au genou, 3 cm ailleurs.
- Les points glissent progressivement de l'angle de départ vers une répartition régulière, sur 5 anneaux.
- Placer chaque point par lancer de rayon depuis l'axe, puis relaxer aine et aisselles en reprojetant sur la surface.

### Résultat du démonstrateur [Mesuré]

Surface de la V12 avec tronc −17 %, sans tête, mains ni pieds. Même pose et mêmes poids calculés pour les deux maillages.

| | V12 décimée | Anneaux |
|---|---|---|
| Triangles | 4 535 | 4 536 |
| Qualité médiane des triangles (1 = équilatéral) | 0,60 | 0,80 |
| Triangles écrasés en pose (qualité < 0,2) | 4,3 % | 0,0 % |
| Écart moyen à la surface | non mesuré | 0,94 mm (max 12,5 mm) |

Limites : l'aine garde un pli dur et l'arrière du genou se pince dans les deux cas. C'est un problème de poids et de formes correctives, pas seulement de topologie. Le démonstrateur prouve la topologie ; il ne corrige pas les proportions et **n'est pas une V13**.

Budget : 4 536 triangles sur les 11 000 prévus pour le corps. Il en reste environ 6 400 pour mains, pieds et densité locale.

## Règle quand les vues se contredisent (décision de Louis, 21 décembre 2026)

- **Si les vues du dessin se contredisent, on garde un volume cohérent.** On ne cherche pas à les suivre toutes.
- **Si c'est la forme qui est fausse, on la corrige.**
- Application à l'oreille et au cou : priorité à la face et au profil, pas de correction selon l'angle.

## Consignes pour Astra

- Ne plus utiliser le remaillage voxel suivi d'une décimation pour le corps final.
- Mesurer avant et après chaque étape. Ne changer qu'une chose à la fois.
- Comparer chaque version au dessin, jamais seulement à la version précédente.
- Rendre toujours face, profil et trois quarts, caméra orthographique fixe.
- Arrêter et demander à Louis si le profil n'est pas validé.

Script : anneaux.py, transmis à Louis. Usage : `blender -b -P anneaux.py -- Mira-V12.blend sortie.blend`

## Prochaine étape

Produire la planche technique, profil en priorité. Tout le reste en dépend.

# Essai : le relief de la sculpture avec peu de triangles

21 décembre 2026, par Claude, d'après une idée d'Astra (`sources/astra/4-relief/avis.md`).

Zones vues de face : ventre 134 × 120 mm, creux du coude 36 × 48 mm. Tous les modèles ramenés à 1,77 m. Triangles comptés dans la zone.

| Ventre | Triangles | Écart moyen | Ombrage, erreur sur 255 |
|---|---|---|---|
| grille régulière 15 mm | 144 | 0,57 mm | 13,4 ; 6,9 avec normales copiées |
| grille régulière 5 mm | 1 296 | 0,08 mm | 3,5 ; 1,7 |
| grille resserrée 3 à 15 mm (essai A) | 480 | 0,38 mm | 7,7 ; 4,1 |

| Coude | Triangles | Écart moyen | Ombrage |
|---|---|---|---|
| grille resserrée 3 à 15 mm (essai A) | 180 | 0,14 mm | 15,3 ; 9,5 |
| grille régulière 2,5 mm | 532 | 0,06 mm | 8,3 ; 4,0 |

Le pli du coude ne fait qu'environ 1,2 mm de creux : c'est la lumière qui le montre, pas la silhouette.
Essai B : même nombre de triangles que A, chaque point ajouté là où la lumière est la plus fausse, normales copiées. Jugé à l'œil seulement.

**Limites.** Une vue, triangles libres sans boucles, aucune flexion. À ne pas prendre comme maillage final : s'en servir pour savoir où nos anneaux ont besoin d'arêtes.

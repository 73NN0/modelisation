# Mira V12 / revue d'Opus

21 décembre 2026. Réponse à la demande de revue de Mira-Opus.md. Statut : proposition, rien n'est validé par Louis. Aucun fichier source modifié, aucun envoi à un service externe.

Étiquettes : [Mesuré] = calculé depuis le dessin ou Mira-V12.blend. [Inference] = déduction non testée.

## Méthode

Hauteur de référence : menton–semelle. Dessin de face 761 px (y 149 à 910), modèle 141,43 cm (Z 0,32 à 141,75). Le dessin porte des talons : seconde lecture avec 721 px, en supposant environ 40 px de talon [Inference]. Lecture du dessin à quelques pixels près.

| Rapport à menton–semelle | Dessin (761 / 721) | V12 | Écart V12 |
|---|---|---|---|
| Tête + cheveux, sans la queue | 0,158 / 0,166 | 0,262 | +57 à +66 % |
| Largeur du carré de cheveux | 0,154 / 0,162 | 0,283 | +74 à +84 % |
| Taille | 0,093 / 0,098 | 0,147 | +49 à +57 % |
| Envergure des deux cuisses | 0,216 / 0,227 | 0,235 | +3 à +9 % |
| Une cuisse | 0,100 / 0,105 | 0,106 | +1 à +6 % |
| Hauteur d'entrejambe | 0,653 / 0,689 | 0,595 | −9 à −14 % |

## 1. Le bassin est-il trop large ?

Non, plus en V12. Il est à moins de 10 % du dessin ; le contraste manquant vient du torse et de la tête. Confiance élevée de face. Profil plausible, confiance moyenne faute de profil dessiné.

Contre-arguments :
- Les jambes du dessin sont écartées : l'envergure des cuisses y inclut un vide et peut masquer un bassin plus étroit.
- La ceinture et les plaques cachent le bord réel du bassin dessiné.

## 2. Trois écarts principaux

1. **Tête trop grande** (face, menton à sommet des cheveux). Correction : échelle uniforme 0,75 à 0,85, pivot à la base du cou. Rejet : regard illisible à la distance de jeu, ou cou qui paraît trop épais. Confiance élevée sur la mesure ; la valeur finale est un choix de style.
2. **Torse trop large** (face, Z 96 à 136). Correction : −12 à −20 % en X sur le tronc, en ramenant les bras d'autant. Essai à −17 % : taille de 20,7 à 17,3 cm. Rejet : cage thoracique tubulaire de trois quarts. Confiance élevée sur la taille, moyenne sur le buste et les épaules, masqués par le costume.
3. **Regard trop rond et ouvert** (face). Le dessin a une paupière haute qui coupe l'iris, un coin externe relevé et une bouche presque neutre. Correction : Blink.L et Blink.R entre 0,15 et 0,30, à tester, puis coin externe. Rejet : air endormi. Diagnostic visuel, amplitudes [Inference].

À lever par un profil dessiné : profondeur du buste, de la taille et du bassin, cambrure, avancée du menton et du nez, inclinaison du cou.

## Remarque sur le plan d'essais A à D

L'essai B (Taille −0,35) retire environ 1 cm : 19,7 / 33,2 = 0,59 contre 0,62. Trop faible pour trancher. La clé à −1 atteint environ 17,8 cm mais creuse seulement la taille sous une cage inchangée. Aucun des quatre essais ne teste la tête.

## 3. Déformation

[Inference] Aucun test de flexion effectué. Le corps est issu d'un remaillage voxel puis d'une décimation : pas de boucles d'arêtes garanties. Risques attendus : aisselle bras levé, pli de l'aine en accroupissement, arrière du genou.

Axe de jambe de face [Mesuré] : centre du genou à environ 0,2 cm de la droite haut de cuisse–cheville. Pas d'alerte de face.

Expérience la plus rentable : trois os provisoires sur une copie de V12 (cuisse, tibia, bras), poids automatiques, trois poses. Elle dit où placer les boucles avant la retopologie. Outfit Studio devient utile au retour de l'armure. Tripo n'apporte rien tant qu'il manque un profil. Nécessite le .blend.

## 4. Recommandation unique

Faire une V13 de proportions seules : tête × 0,80 et tronc −17 % en X, bassin inchangé.

| Observation | Preuve | Action | Validation |
|---|---|---|---|
| Haut du corps surdimensionné, bassin proche du dessin | Tableau ci-dessus, planche comparative | Tête × 0,80, tronc −17 % en X, bassin gelé | Louis choisit entre V12 et V13 sur face, trois quarts et profil, même caméra, puis avec épaulières et ceinture provisoires |

Décision attendue de Louis : proportions élancées du dessin, ou tête plus grande assumée comme style low poly.

# Essai 10 · Le dessin des mèches

25 décembre 2026 · Étude de matière sur la [scène de l’essai 9](essai-9.md) · [Ouvrir la variante Blender](../sources/essais/traits/Mira-Traits.blend)

![Deux encrages et trois vues sous une lumière douce](../planches/Mira-traits-essai10.png)

## Ce que Louis relève

[Douceur du volume](../sources/louis/26-volume-doux.webp) · [Frange encrée](../sources/louis/27-frange-encree.webp) · [Tempe encrée](../sources/louis/28-tempe-encree.webp)

Louis préfère le rendu doux de la planche d’intention, avec une réserve sur la mèche avant. Il nuance ensuite son impression de rendu PS2. Les deux recadrages ont aussi quelque chose de plus naturel et le milieu reste confus. Je comprends « milieu » comme la zone qui va de la raie aux superpositions au-dessus de l’œil partiellement caché. Cette interprétation reste à confirmer.

Je garderais les différences de longueur, le petit fil détaché et les jours entre pointes. Près de l’œil, plusieurs lignes courtes d’épaisseur comparable décrivent chaque chevauchement. À petite taille, elles prennent presque autant de place que le bord de la grande mèche. À la tempe, la virgule se lit grâce au contraste avec la peau.

## Trois passes sur le même maillage

![Passes et contrôles](../planches/Mira-traits-controles.png)

1. Donner aux racines une lumière commune, diminuer l’opacité des séparations dans le matériau. Des traits noirs persistent car Freestyle ajoute encore ses propres silhouettes par-dessus.
2. Limiter Freestyle aux contours extérieurs. Le dessus se lit d’un seul regard mais les pointes sur la joue se confondent un peu.
3. Élargir légèrement les traits du matériau et varier leur opacité par zone. Conserver les reflets de la frange et réduire les petits éclats isolés côté tempe. Je retiens ce compromis pour comparaison. La pointe devant l’oreille est moins contrastée qu’à l’essai 9.

**Contre-épreuve.** Les trois vues du bas sont de vrais rendus de l’essai 9 sous deux grandes sources diffuses. Le matériau mélange une normale générale du crâne et la normale locale. Les mèches restent indépendantes. Cette lecture adoucit le dessus. Elle révèle aussi la grande pointe suspendue devant le nez de profil, la cassure au départ de la raie et le rythme régulier des pointes derrière. Le shader ne résout pas ces écarts. La queue et la barrette de l’image 26 ne figurent pas dans la scène.

**Vérifications.** Sommets évalués, indices des sommets par coin de face, matrices, visibilité au rendu et caméra orthographique identiques sur les dix vues des scènes encrées. Les mesures de silhouette de l’essai 9 restent applicables. Les cinq mesures des iris et les deux retraits ont été rejoués, avec les mêmes résultats. À −38°, l’iris droit reste caché par Lame et Diagonale. Les avertissements de triangles dégénérés de Freestyle persistent. La copie animée de l’essai 9 est inchangée. Le nouveau trait n’a pas été évalué en mouvement.

## Reproduire avec Blender 4.3.2

Depuis la racine du dépôt. Le script de trait produit la troisième passe et préserve les dix vues. La scène de volume est temporaire.

```sh
d=$(mktemp -d)
s=sources/essais/tempe/Mira-tempe-essai9.blend
blender -b "$s" --python-exit-code 1 -P modele/scripts/tempe_traits.py -- "$d" 1 2 3 4 5 6 7 8 9 10
blender -b "$s" --python-exit-code 1 -P modele/scripts/tempe_velours.py -- "$d" 790
blender -b --python-exit-code 1 -P modele/scripts/traits_verifier.py -- "$d/Mira-Traits.blend"
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P modele/scripts/flux_iris.py
```

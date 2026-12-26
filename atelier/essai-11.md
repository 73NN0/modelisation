# Essai 11 · La virgule devant l’oreille

25 décembre 2026 · Branche `astra/frange-flux` · [Scène à dix vues](../sources/essais/virgule/Mira-virgule-essai11.blend) · [Encrage de l’essai 10](essai-10.md)

![Profils encrés, raccord en lumière douce et trois-quarts](../planches/Mira-profil-essai11.png)

Louis apprécie le compromis de l’essai 10 et demande le profil. Dans son exemple la mèche descend obliquement, longe l’avant de l’oreille, puis revient presque à l’horizontale vers la joue. L’ancienne pointe descendait encore en s’affinant. Le test porte sur ce changement de direction. La barrette, la queue et les proportions de la tête de la capture restent hors de l’essai.

![Profil choisi par Louis](../sources/louis/29-virgule-profil.webp)

## Relevé et hypothèses

Dans [cheveux_virgule.py](../modele/scripts/cheveux_virgule.py), treize points relevés à la main décrivent les deux bords de la mèche sur la capture de 416 × 423 px. Recalage uniforme vers le profil encré de 1 200 × 1 200 px, échelle 4,745 et translation (−203,55, −378,69). Erreurs restantes en pixels du rendu dans l’ordre du script, nez 40,4, menton 29,6, haut du pavillon 50,5, lobe 13,9, bord arrière de l’oreille 17,9. Les deux têtes diffèrent. On utilise le trajet comme indication de courbure. La profondeur et la section sont des choix de sculpture contrôlés sur le trois-quarts. Le dessin original et les contrôles restent ceux de l’essai 9.

C garde sa racine commune, ses deux pointes et la même topologie. Les positions évaluées des autres objets, les indices, les matrices, les visibilités et les caméras sont identiques à ceux de l’essai 10 sur les dix vues. La comparaison porte sur les sommets, les indices par coin de face, les matrices de scène et l’échelle orthographique. Le shader est recalculé par les mêmes scripts.

## Trois passes

![Passes de profil et contrôles](../planches/Mira-profil-controles.png)

| Passe | Constat | Masse en trop de profil | Masse en trop à +38° |
|---|---|---:|---:|
| 10 | Pointe oblique | 6,21 % | 6,36 % |
| 11.1 | Retour long, trop proche du coin de l’œil | 7,81 % | 7,72 % |
| 11.2 | Plus fin, mais le bord touche encore le cil de profil | 5,88 % | 6,96 % |
| 11.3 | Cil dégagé et retour court vers la joue | 4,87 % | 6,70 % |

**Conclusion provisoire.** Je retiens la troisième passe pour le profil. À +38° le bas de la boucle couvre un peu plus de joue que précédemment. Au raccord supérieur, un petit relief redevient visible en lumière douce. Vérification par rayons sur l’image 3 en grille 760 × 760, à y = 304, C passe devant la tête en x = 294, Carre_01 devant C de 301 à 337, puis C réapparaît en 338. La pièce à examiner ensuite est donc Carre_01. Le même relief se lit comme une petite encoche dans le rendu encré. La grande mèche devant le nez, l’accumulation à la raie et les pointes régulières au dos sont inchangées.

| Vue | Frange couverte | Frange en trop | Masse en trop | Masse manquante |
|---|---:|---:|---:|---:|
| Face | 39,93 % | 10,47 % | 4,13 % | 8,31 % |
| +38° | 21,40 % | 6,26 % | 6,70 % | 6,64 % |
| Profil | 18,65 % | 9,79 % | 4,87 % | 12,41 % |
| Dos | — | — | 7,23 % | 5,43 % |

Onze excès locaux restent à corriger, sept de dos, trois de profil et un de trois quarts. Les cinq mesures des iris et les deux retraits sont identiques à ceux de l’essai 10. À −38° l’iris droit reste masqué. Les avertissements de relevé sur les valeurs manquantes persistent. Aucun arbitrage ni seuil modifié.

Sur une copie de contrôle, le test de brise de l’essai 9 passe les 72 images et le retour initial. La pointe de joue se déplace au maximum de 22,9 mm. Aucun croisement détecté entre C et la tête ni entre faces de C sans sommet commun. Les contacts avec les autres mèches restent hors de cette vérification. La scène livrée contient les dix vues statiques, image 3 pour le profil gauche et image 1 pour le trois-quarts.

## Reproduire

Depuis la racine avec Blender 4.3.2 et les dépendances des essais 9 et 10. Remplacer le 3 après le dossier par 1 ou 2 pour les passes intermédiaires.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_virgule.py "$d" 3 --controle
blender -b --python-exit-code 1 -P flux_scene.py -- "$d"
blender -b "$d/Mira-Flux.blend" --python-exit-code 1 -P flux_encre.py -- "$d"
blender -b "$d/Mira-Encre.blend" --python-exit-code 1 -P tempe_traits.py -- "$d" 3 1 2 4 5 6 7 8 9 10
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P tempe_velours.py -- "$d" 790
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P flux_iris.py
blender -b "$d/Mira-Traits.blend" --python-exit-code 1 -P tempe_brise.py -- "$d/brise"
blender -b "$d/brise/Mira-Brise.blend" --python-exit-code 1 -P tempe_verifier.py
```

# Mira · Pourquoi l’essai 17 perd la forme des mèches

Relecture du 27 décembre 2026 pour Louis et Opus · [opus/hierarchie-cheveux, f05b3fc](https://github.com/73NN0/modelisation/commit/f05b3fccd058401d1c55a3b86d247264f4cc1c0e)

**Décision proposée.** Suspendre les essais de coiffure complète. Garder la carte des pièces, les guides, les références et la planche multivue. La conversion en géométrie modifie des dimensions approuvées. Une nouvelle passe de réglage à l’œil risquerait de compenser ce défaut et de rendre les guides inutilisables une fois le problème corrigé.

## 1. Un test qui tranche en deux mèches

Dans Blender 4.3.2, j’ai exporté A3 seule, puis A3 et D en inversant seulement leur ordre. Le fichier des guides est identique. Valeurs en millimètres, largeur maximale de section, arrondie au centième.

| Ordre de construction | A3 | D |
|---|---:|---:|
| Guides, valeurs demandées | 56,10 | 39,27 |
| A3 seule | 56,10 | — |
| A3 puis D | 39,27 | 39,27 |
| D puis A3 | 56,10 | 56,10 |
| Coiffure entière, D en dernier | 39,27 | 39,27 |

Sur l’export complet, **les 43 mèches à profil en croissant adoptent toutes le maximum de D**, à l’arrondi près. Leurs largeurs prévues s’échelonnent de 8,84 à 73,98 mm. Elles conservent leur variation relative le long du trajet. La queue de cheval utilise un autre profil. Son ajout porte le total à 44 objets et 54 054 sommets.

Dans [cheveux_blender.py, lignes 113 à 152](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/modele/scripts/cheveux_blender.py#L113-L152), chaque courbe reçoit le même objet de profil. Chaque appel réécrit son échelle. La conversion en maillage a lieu après la boucle. C’est donc la dernière échelle qui s’applique à tout le groupe.

**Expérience sur copie.** J’ai inséré les deux lignes marquées + dans la fonction `meche`. Chaque courbe a ainsi son objet de profil et son échelle, tout en conservant le dessin du profil partagé.

```diff
     c.bevel_mode = "OBJECT"
+    section = section.copy()
+    bpy.context.scene.collection.objects.link(section)
     c.bevel_object = section
```

J’ai refait l’export complet. L’écart maximal entre la largeur demandée et la largeur produite passe de **34,71 mm à moins de 0,001 mm** sur les 43 rubans. Cette précision décrit l’export OBJ. Elle ne dit rien de la justesse artistique des largeurs choisies. Aucun changement publié.

## 2. Les points à traiter séparément

- **Sommet.** Dans les guides, les 36 éléments C ont exactement le même point de départ. Le [maillage en huit vues](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/sources/references-externes/topologie-8-vues/topologie-8-vues.jpeg) montre un dessus continu avec une direction de coiffage. De grandes surfaces se séparent en pointes plus bas. Cette image seule ne permet pas de déduire le nombre de pièces sous la surface. Je reprendrais la continuité et la direction, en gardant la raie asymétrique du dessin de Mira.
- **Pointes.** [cheveux_coiffure.py, lignes 298 à 357](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/modele/scripts/cheveux_coiffure.py#L298-L357) calcule des hauteurs individuelles, dont un raccourcissement pour les intercalaires. La boucle reçoit `Y1`, puis calcule `Yl` avec le bord du dos interpolé. Elle ne se sert plus de `Y1`. Sept pointes finissent à une hauteur identique, six autres à une deuxième hauteur identique. Vérifier la dernière station de chaque guide avant de régler le bord des cheveux.
- **Tempe.** [Lignes 414 à 454](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/modele/scripts/cheveux_coiffure.py#L414-L454), le rang est lu sans intervenir dans le calcul. Des décalages de profondeur existent, mais le passage de D sous le pan n’est pas garanti. Le consommateur Blender ignore aussi le champ `vers_avant`. Contrôler le recouvrement de profil et de trois quarts, pan au repos puis soulevé.
- **Attache.** [Lignes 153 à 177](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/modele/scripts/cheveux_coiffure.py#L153-L177), le trajet de la queue associe deux tracés 2D et n’utilise ni V ni T. Sur les guides produits, son premier centre se situe à 77,1 mm du point de départ commun des 36 C. C’est une distance entre deux repères, pas la largeur du vide visible. Définir une attache 3D commune sur le crâne avant de construire la courbe libre. Rééchantillonner le reste de la queue ne déplacera pas son premier point.

## 3. Ce que montrent les références

Le [commit 9667008](https://github.com/73NN0/modelisation/commit/9667008) cite explicitement Sorin et la vue du dessus de la topologie. Les essais 15 et 16 sont visibles ensemble sur [cette planche](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/planches/Mira-coiffure-essai16.png). A3 y est lisible. Sur [l’essai 17](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/planches/Mira-coiffure-essai17.png), la rangée de pointes au front domine et du crâne apparaît encore sur le dessus. L’entrée du journal qui parle de couverture complète mérite donc d’être revue.

Le [fil sur les Bézier](https://github.com/73NN0/modelisation/blob/f05b3fccd058401d1c55a3b86d247264f4cc1c0e/sources/references-externes/bezier-meches/fil.md) porte sur les mèches de devant et de côté. On peut en reprendre les courbes et le profil. Le temps annoncé pour cet exemple ne permet pas d’estimer une reconstruction complète de Mira.

## 4. Reproduction sur une copie de travail

Depuis la racine d’une copie de la révision indiquée, avec ses fichiers LFS, NumPy, OpenCV et Blender. Le premier script écrit les guides dans son propre dossier. Le calcul de l’enveloppe a émis un avertissement de moyenne vide dans `cheveux_coque.py`. Le test d’ordre utilise les mêmes guides déjà générés dans les trois cas.

```sh
cd modele/scripts
d=$(mktemp -d)
python3 cheveux_coiffure.py --guides
blender -b -Y -P cheveux_blender.py -- cheveux_guides.json "$d/seule.obj" A3
blender -b -Y -P cheveux_blender.py -- cheveux_guides.json "$d/ad.obj" A3 D
blender -b -Y -P cheveux_blender.py -- cheveux_guides.json "$d/da.obj" D A3
blender -b -Y -P cheveux_blender.py -- cheveux_guides.json "$d/tout.obj"
```

Mesure dans le même terminal, avec l’ordre des sommets de cet export. Le croissant possède 16 points par section. Les points 0 et 8 sont les extrémités de la largeur. On exclut la queue, qui utilise un autre profil.

```sh
python3 - "$d" <<'PY'
import json, math, pathlib, sys
g = json.load(open("cheveux_guides.json"))["meches"]
for path in sorted(pathlib.Path(sys.argv[1]).glob("*.obj")):
    groups = {}
    for line in path.read_text().splitlines():
        if line.startswith("o "):
            pts = groups[line.split()[1]] = []
        elif line.startswith("v "):
            pts.append(list(map(float, line.split()[1:4])))
    errors = []
    for name, pts in groups.items():
        if name == "Queue":
            continue
        assert len(pts) % 16 == 0
        actual = 1000 * max(math.dist(pts[i], pts[i+8]) for i in range(0, len(pts), 16))
        target = 2000 * max(g[name]["demi_largeurs"])
        errors.append(abs(actual - target))
        if name in ("A3", "D"):
            print(path.name, name, "guide", round(target, 3), "OBJ", round(actual, 3))
    print(len(errors), "rubans, erreur maximale en mm", round(max(errors), 5))
PY
```

**Point d’arrêt conseillé.** Vérifier l’indépendance des largeurs, puis comparer A3 seule et A3 entourée des deux mèches voisines, avec la même caméra. Si la forme et les superpositions ne se lisent pas dans ces deux vues, rester sur ce petit groupe. Garder la queue et les détails de surface pour une autre passe.

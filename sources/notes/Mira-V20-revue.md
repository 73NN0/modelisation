# Revue de la V20 : œil, contour du visage, piste CBBE

21 décembre 2026, par Opus (conversation de relecture). Mesures sur la planche de contrôle V20, tête d'environ 410 px. À lire avec claude/Mira-V20-tete-branchee.md.

## Décision
Louis juge que l'œil n'est pas bon et que la tête doit être un peu affinée. **Le gel des yeux de face est levé.** Il venait de mon message sur la V19 (« yeux de face validés »), pas d'une demande de Louis. L'oreille n'est pas remise en cause.

## Œil [Mesuré]
| | Dessin | V20 |
|---|---|---|
| Ouverture de face, largeur × hauteur | 68 × 31 | 70 × 33 |
| Surface visible, blanc et iris | 1 049 px | 1 342 px (+28 %) |
| Iris visible de face | 33 × 29 | 33 × 29 |
| Iris visible de profil | 9 × 31 | 12 × 29 |

L'iris a la bonne taille. L'encombrement de l'ouverture est presque bon, mais **sa forme est trop pleine** : le dessin est une amande inclinée, dont le bas remonte en biais vers l'extérieur.
- De face : paupière du haut plus inclinée, bas extérieur coupé en biais par les cils.
- Blanc trop pur et trop visible. Le dessin l'ombre largement en haut.
- Trois quarts : aile des cils trop longue et trop plate ; cils de l'œil lointain absents.
- Profil : ouverture presque rectangulaire ; le dessin montre un triangle qui finit en pointe en bas.

## Contour du visage [Mesuré]
**Correction.** J'avais écrit que joues et mâchoire dépassaient le dessin. C'était faux : je mesurais le modèle avec son contour noir, qui s'ajoute à l'extérieur. Sur la géométrie du GLB, sans trait, la tête fait 2 à 4 px de moins que le dessin trait compris, de Y 524 à 728 de la planche (exemple à Y 700 : 144 contre 146). C'est l'épaisseur du trait : **la largeur est juste.** Ne pas amincir le maillage ; affiner le contour sur le visage, puis rejuger avec les cheveux.

## CBBE et BodySlide
- Ne pas intégrer le maillage CBBE : la page Nexus interdit la vente des fichiers et des tenues qui l'utilisent.
- Reprendre le principe : curseurs de corps, tenues qui suivent. La tenue moulante de Mira est déjà une découpe de la peau, donc bien placée pour cela [Inference].
- Base libre à étudier plus tard : MakeHuman / MPFB, éléments graphiques sous CC0.
- Pas avant la validation de la tête.

## En cours
Retour d'Astra reçu : Mira-V20-etude.glb, .blend et Mira-V20-reprise-regard.zip (LIRE.md). Rendu et contrôlé par Opus à 0, 19, 38, 55, 72 et 90°, d'un seul côté.

**À reprendre :** tout l'œil change avec l'angle, pas seulement cils et sourcils. Clés de Tete : trois_quarts_G/D, profil_G/D. Clés des ailes : profil, trois_quarts, lointain. Clés des sourcils : profil, lointain. Avec a = angle absolu : t = max(0, min(a/38, (90−a)/52)) et p = borné(0, 1, (a−38)/52). Trois quarts et profil nettement plus proches du dessin. Oreilles, corps et tenue : non modifiés selon son script, qui le vérifie.

**Reste faux :**
- Œil lointain à 55 et 72° : iris et blanc visibles au ras du bord, cils détachés, liseré noir du sourcil sur la silhouette.
- À 90° le cil lointain disparaît, alors que le dessin le montre.
- Œil de face presque inchangé : encore trop de blanc, coin bas extérieur trop plein.

**Yeux de travers vus par Louis (corrigé en test) :** le .blend s'ouvre à l'image 129, donc réglé pour 38°. En tournant librement la vue, les clés restent à 38° et l'œil lointain paraît trop bas. Vue de Louis reproduite ainsi à 8° ; avec les clés du bon angle, l'écart de hauteur entre iris passe de 5,7 à 1,4 px de planche. Les deux côtés existent et sont en miroir (testé à ±19 et ±38°).
À prévoir : descente de l'œil lointain nulle jusqu'à 15° environ, puis progressive [Proposition] ; fichier livré à l'image de face, clés à 0.

**Attention :** son script corrige le GLB V20 par numéro de sommet et vérifie son empreinte. À reporter dans les scripts source (yeux.py), sinon toute nouvelle version le casse.

# Mira V13 / premier essai en armure

21 décembre 2026, par Opus. Statut : essai à juger par Louis, rien n'est validé.
Fichiers transmis à Louis : Mira-V13.glb, .blend (Blender 5.3), scripts, vues, rotation.

## Ce qui change par rapport à la V12

- Proportions relevées sur Mira-armure.png et contrôlées par superposition de face. Échelle : 1 px = 1,97 mm, semelle à y 910, axe à x 1210.
- Corps reconstruit en anneaux de quads. Plus de remaillage voxel. Mains V12 décimées.
- Tête V12 à l'échelle 0,66. Yeux, sourcils et bouche refaits. Cheveux refaits en grandes mèches partant de l'attache.
- Costume complet : foulard, cape, coques, ceintures, tassettes, sacoche, bracelets, cuissardes à talon.

## Triangles du GLB : 23 159

Corps 4 615, tête 2 566, cheveux 7 788, foulard 968, cape 1 380, armure 3 042, bottes 2 800. Contour non compté.

## À savoir

- Le profil et toutes les profondeurs sont une proposition : aucun profil dessiné n'existe.
- Le rendu des images (tons nets, contour, reflets, ombres portées) est calculé hors du GLB. Le GLB contient seulement des couleurs de sommets adoucies. À refaire dans le moteur : coque inversée d'environ 3 mm, seuils sur N.L, reflet à seuil sur N.H.
- Visage : ombrage calculé depuis un ellipsoïde, pas depuis le relief. C'est ce qui évite les taches d'ombre.
- Piège rencontré : recalc_face_normals inverse les maillages ouverts. Voir fixn dans rendu.py.
- Pas de squelette, pas de poids, pas de clignement. Flexion non testée sur cette version.
- Pièces du costume posées sur le corps, sans soudure. Intersections en mouvement non testées.

## Défauts connus

1. Foulard dorsal trop plat, bord déchiqueté trop régulier.
2. Cheveux arrière encore un peu en casque ; queue moins fluide que sur le dessin.
3. Mains petites et doigts peu lisibles.
4. Plis de cheville des bottes trop discrets, bout moins pointu de face.
5. Coques du buste plus rondes que les facettes du dessin.

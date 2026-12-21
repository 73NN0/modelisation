# Mira V15 / comment elle est construite

21 décembre 2026, par Opus, pour Louis et Astra. Décrit l'état réel de la V15, défauts compris.
[Mesuré] = relevé sur le dessin ou le modèle. [Proposition] = à valider par Louis.

## 1. Où on en est

| Palier | Référence | État |
|---|---|---|
| 1. Low poly net | Religieuse, environ 25 000 triangles annoncés | Dépassé sur le corps et la tenue |
| 2. Anime détaillé | Femme-chat de Manaimovie (ref3) | En cours. Tête de profil et de trois quarts non acquise |
| 3. Finition réaliste | ref2 | Pas commencé |

V15 : 27 146 triangles. Le plafond de 25 000 était une enveloppe d'essai d'Astra, pas une limite connue du moteur.

**Validé par Louis le 21 décembre :** palier 2, 50 000 à 70 000 triangles pour le modèle principal, puis version allégée à 25 000 si le jeu en a besoin. Le nombre de triangles de la femme-chat n'est pas connu. Louis demande de rester économe en tokens : une passe, une planche de contrôle.

**V16 :** coudes, genoux et pli fessier corrigés, 27 538 triangles. Tête inchangée, en attente de la planche.

Deux blocages différents, à ne pas confondre :
- **Coudes et petits reliefs :** maillage trop espacé.
- **Visage de profil et de trois quarts :** aucune référence dessinée. Plus de triangles n'y changera rien.

## 2. Principe général

1. Relever des points en pixels sur la planche, avec une grille.
2. Les convertir en mètres : x = (X − axe) × 0,00197 ; z = (910 − Y) × 0,00197. Axe du corps X 1210, de la tête X 1211,5. Semelle à Y 910.
3. Choisir une profondeur. La planche ne la donne pas : elle est inventée puis jugée.
4. Construire en anneaux ou en rubans, jamais par remaillage voxel.
5. Contrôler par superposition au dessin, puis en gris, puis avec le shader.

## 3. Proportions conservées [Mesuré]

| Élément | Valeur |
|---|---|
| Hauteur totale, queue de cheval et talons compris | 1,77 m |
| Menton à semelle | 1,50 m |
| Taille, à 1,215 m | 15,5 cm de large, 11,6 de profondeur |
| Buste, à 1,33 m | 23,4 × 19,9 cm |
| Bassin, à 0,985 m | 30,8 × 19,9 cm |
| Yeux au menton, sur le dessin | 42 px, soit 8,3 cm |
| Centre d'un œil à l'axe | 18,2 px, soit 3,6 cm |

Les largeurs suivent le dessin. Les profondeurs sont des choix.

## 4. Corps

- Surface de départ : V12, reproportionnée niveau par niveau (corps.py).
- Volumes ajoutés par bosses et creux lisses : fessiers, sillon, fossettes, colonne, omoplates, séparation des seins et pli dessous, ventre, coudes.
- Maillage final : 36 colonnes sur le tronc. L'anneau du bassin se partage en deux jambes. Un bloc retiré à l'épaule devient le premier anneau du bras.
- Points posés par lancer de rayon depuis l'axe du membre.

### Pourquoi les coudes ne se voient pas [Mesuré]

Ils sont sculptés mais perdus au maillage. La pointe est à 1,16 m ; les anneaux voisins sont à 1,143 et 1,17 m environ. La saillie tombe entre deux et perd 4 mm sur les 5 environ qu'elle fait.
Corrigé en V16 : anneaux tous les 1 cm autour de la pointe, saillie portée à 9 mm dans la sculpture. L'arrière du bras passe de 27,6 à 31,1 mm à la pointe. Visible en gris, encore discret au shader : ajouter les deux petits traits de pli du dessin.

### Pourquoi le pli sous les fesses est faible [Mesuré]

Ce n'est ni l'ombrage ni le maillage, fidèle à 2 mm près. Le relief est trop doux : la fesse avance de 2 cm sur 2 cm de hauteur, en pente régulière, sans pli.
Corrigé en V16 : passage plus court, creux net près de l'axe qui s'efface vers l'extérieur, anneaux tous les 5 à 8 mm.

## 5. Bikini

Échecs : une bande de tissu séparée décroche aux cuisses et se déchire dessous.

Solution retenue :
1. Copier les faces de la peau.
2. Définir deux courbes, bord haut et échancrure, devant et derrière.
3. Couper exactement les triangles le long de ces courbes.
4. Décaler de 3,2 mm vers l'extérieur, puis alléger.
5. Poser l'ourlet sur la chaîne de bord et le galon doré en ruban.

Piège : les faces d'une jambe étaient orientées à l'envers. La coupe voyait alors un faux bord au milieu. Recalculer l'orientation avant toute découpe.

## 6. Accessoires

- **Ceintures :** hauteur donnée en fonction de l'angle autour du corps. Sangle de 26 mm, 6 mm d'épaisseur.
- **Sacoche :** dos posé contre la tassette, deux pattes passées autour de la ceinture.
- **Tassettes :** deux plaques par hanche, plus basses et plus écartées sur le côté.
- **Coques :** 13 points relevés sur le dessin, reliés en facettes plates, galons sur les arêtes.
- **Bracelets :** section qui suit l'avant-bras, 5 mm de jeu.
- **Foulard :** onze anneaux, col évasé et ouvert devant.
- **Bottes :** anneaux de la jambe décalés de 5,5 mm, pied construit à part.

## 7. Yeux

Couches superposées, posées sur le visage par lancer de rayon, sans texture : blanc, ombre du blanc, iris en quatre tons, pupille fendue, éclat, paupière, cils, trait bas, pli, sourcil en goutte.
Chaque couche est décalée de 0,5 à 1 mm. En gris elles paraissent empilées : c'est normal, juger avec le shader.
Limite : sur un visage courbe, le coin externe part sur le côté. C'est une des causes du mauvais trois quarts.

## 8. Cheveux

- Calotte fermée, puis mèches : une ligne de points (X, Y, demi-largeur) et une section aplatie.
- Devant, chaque mèche est tracée sur le dessin. Derrière, la masse centrale converge en V sur la nuque et les côtés s'évasent.
- Dégradé vers le turquoise par un attribut de pointe. Transparence dans le shader ; dans le GLB elle est seulement stockée dans l'alpha des couleurs, à activer dans le moteur.

## 9. Rendu

Trois tons selon la lumière, reflet à seuil, ombres portées calculées à part, contour par coque inversée d'environ 3 mm. Rien de cela n'est dans le GLB, sauf des couleurs de sommets.

## 10. Reste à faire

1. Tête : attendre la planche face, trois quarts, profil, dos.
2. Trancher le côté de la queue de cheval et du foulard : la planche se contredit entre face et dos.
3. Traits de pli au coude dans le shader.
4. Doigts encore groupés de face.
5. Ensuite seulement : squelette, poids, clignement, test de flexion.

## 11. Ce que valent les tutoriels d'Inari Sensei pour Mira

- Utiles comme contrôle : un œil de large entre les yeux, nez seul élément à dépasser de la ligne front-menton, contour rentrant au niveau des yeux, menton féminin pointu, mèches fines au bout.
- Insuffisants pour la ressemblance : la tête V14, réglée sur ces règles, a été rejetée. La face V15, tracée sur le dessin de Mira, a été acceptée.
- Consigne : le dessin de Mira passe avant toute règle générale. Ne pas donner ces tutoriels par défaut à un modèle.
- Non lus : ses tutoriels sur les mains et les seins.

## Fichiers

Scripts : corps.py (proportions), build.py (corps et mains), tete_mesh.py (tête et cheveux), armure.py (tenue), rendu.py (shader), export.py (GLB). Les chemins sont ceux de l'espace de travail d'Opus, à adapter.

# Tête V17 / revue avant les cheveux

21 décembre 2026, par Opus. Avis de Louis : « pas terrible, il y a mieux ».

## Verdict

**Correction du 21 décembre, 10 h 21 : le volume du visage n'est pas validé.** Louis a entouré l'avant du visage de trois quarts et il a raison. Le crâne est bon, face et profil suivent le dessin, mais le trois quarts est faux. À corriger **avant** les yeux.

### Volume de trois quarts [Mesuré]

Bord avant du visage, dessin et V17 recalés sur sommet, bas de l'iris et menton. Pixels, tête d'environ 500 px. 0 = œil, 1 = menton.

| Niveau | Écart V17 | Lecture |
|---|---|---|
| 0,05 juste sous l'œil | +15 | creux trop profond |
| 0,25 à 0,45 joue et nez | −2 à −3 | correct |
| 0,55 à 0,75 bouche | −3 à −5 | déborde un peu |
| 0,85 à 0,93 menton | −7 à −10 | déborde |

Sur le dessin, le contour descend en ligne presque droite de l'œil au menton. Sur la V17, il se pince à l'œil puis ressort au museau. La bouche est aussi trop près du bord, d'environ 25 px.

Cause probable du creux : Mira-V17-tete.md indique que la section avant est ajustée sur le trois quarts partout, sauf au niveau des yeux, réglé à la main.

### À faire en premier

Lire aussi claude/Video-Manaimovie-lecons.md : sections inclinées, centre qui avance vers le menton, creux latéral vers l'avant.

1. Ajuster aussi la section au niveau des yeux sur la silhouette de trois quarts : remplir le creux sous l'œil.
2. Arrondir la section de la bouche et du menton pour reculer leurs côtés, sans toucher à la ligne de profil.
3. Tester la vue à 35, 38 et 42° et garder l'angle où contour, nez et bouche s'accordent le mieux.
4. Si les trois vues restent incompatibles, partager l'écart au lieu de tout sacrifier au profil : le trois quarts est la vue la plus parlante pour Louis.
5. Montrer le volume seul et attendre son accord, puis passer aux yeux.

## Mesures sur la planche de contrôle

Pixels de Mira-V17-tete-controle.png, tête d'environ 500 px. Partie orange de l'iris, à quelques pixels près.

| Vue | Dessin, largeur × hauteur | V17 |
|---|---|---|
| Face, œil gauche de l'image | 39 × 28 | 41 × 18 |
| Face, œil droit de l'image | 38 × 24 | 41 × 18 |
| Trois quarts, œil proche | 37 × 26 | 48 × 18 |
| Profil | 8 × 33 | 28 × 18 |

L'œil est donc trop fermé dans **toutes** les vues, pas seulement de profil.

## Causes

1. Ouverture trop basse : il manque environ un tiers de la hauteur visible de l'iris.
2. Iris collé sur la surface courbe du visage. De profil, on voit le blanc interne devant et l'iris large derrière. Le dessin montre l'inverse : iris étroit devant, blanc derrière.
3. Cils : une masse noire épaisse et quelques grosses pointes. Le dessin a un trait net, une longue aile et des cils fins.
4. Sourcil : bout interne trop épais, qui s'enroule vers le nez de profil et de trois quarts.
5. Secondaire : cou en colonne droite, alors que le dessin le resserre puis l'évase ; traits de même épaisseur partout ; nez moins marqué de trois quarts.

## Corrections des traits, après le volume

1. Rouvrir l'œil : iris visible à 24-28 px de haut de face sur cette planche.
2. Séparer l'œil du visage : ouverture en amande, blanc légèrement en retrait, iris sur un disque presque plat orienté vers l'avant, un peu derrière la paupière. À tester : de profil, il doit devenir étroit de lui-même.
3. Refaire paupière et cils : trait fin vers le nez, plus épais dehors, aile longue, 3 à 5 cils fins.
4. Sourcil : affiner le bout interne et l'arrêter avant que la surface tourne vers le nez.
5. Si le trois quarts ou le profil reste faux : tracer les formes d'œil et de sourcil des trois vues avec les mêmes points, puis passer de l'une à l'autre par clés de forme selon l'angle de caméra.
6. Oreille et cou.

## Critère de validation

Face, trois quarts et profil côte à côte avec le dessin, plus un agrandissement des yeux à la même échelle. Une seule planche.

# Mira V18 / étape 1, volume de la tête

21 décembre 2026, par Opus. **En attente de l'accord de Louis.** Sans yeux, bouche ni cheveux. Pas encore branché dans build.py ni export.py.

## Méthode (sections.py, puis volume.py)
- 31 sections inclinées : chacune relie un point du profil avant à un point du profil arrière placé plus haut. Au menton, l'avant est 51 px plus bas que l'arrière. Le profil est donc imposé.
- Largeur et forme latérale ajustées par moindres carrés sur la face et le trois quarts.
- La dernière section est courbée pour suivre la mâchoire. Le dessous et le cou repartent de cet anneau.
- Nez et lèvres : reliefs étroits au milieu, ils n'élargissent plus toute la section (cause supposée du museau).
- Vue de trois quarts : 38° (testé 35, 38, 42).

## Repères de trois quarts, écart en px au dessin [Mesuré]
| Angle | nez | bouche | menton | iris proche / lointain | oreille | cou |
|---|---|---|---|---|---|---|
| 35° | 12 | −6 | 4 | 5 / 3 | 16 | −16 |
| 38° | 6 | −11 | 0 | 0 / 1 | 14 | −16 |
| 42° | −1 | −17 | −5 | −6 / −2 | 11 | −15 |

Aucun angle ne met tout d'accord : nez et bouche tirent en sens opposé.

## Silhouette, écart moyen en px (tête de 276 px) [Mesuré]
| Zone | V17 | V18 |
|---|---|---|
| Trois quarts à 38°, avant, niveau des yeux | 4,6 | 0,5 |
| Trois quarts à 38°, avant, bas du visage | 1,1 | 0,3 |
| Trois quarts à 38°, cou (avant / arrière) | 15 / 16 | 14 / 18 |
| Profil, avant, bas du visage | 1,2 | 0,9 |

Les contours avant servent au réglage : ce ne sont pas des preuves indépendantes.

## Creux latéral
Demandé d'après la vidéo. Imposé aux joues, il éloigne le contour de trois quarts de 9 px en moyenne (14 au plus). L'ajustement ne l'a donc pas gardé : côtés aplatis, presque droits au menton, mais pas creux.

## Compromis et corrections
- Oreille avancée de 4 px et resserrée d'environ 3 px pour partager l'écart entre les vues.
- Cou affiné sous le foulard. La V17 le traversait de 4,4 mm, défaut non signalé alors.

## Suite
Yeux en quatre pièces, puis bouche avec correction selon l'angle (11 px d'écart au trois quarts).

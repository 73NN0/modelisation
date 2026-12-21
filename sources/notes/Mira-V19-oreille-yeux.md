# Mira V19 / oreille, raccords et yeux

21 décembre 2026, par Opus. **En attente de l'avis de Louis.** Sans cheveux. Avant du visage : volume V18 validé par Louis, gelé.

## Avant du visage gelé [Mesuré]
Sommets en avant de X 1040 (profil) : déplacement de 0,37 px au plus (0,3 mm). Seule modification voulue : l'ouverture des yeux, découpée dans la surface sans la déplacer.

## Raccords
- **Ligne verticale du crâne :** l'avant et l'arrière des sections se rejoignaient avec des tangentes différentes. L'avant finit maintenant parallèle au côté (r > 0,86, dans sections.py).
- **Cassure sous l'oreille :** tête et cou étaient deux maillages. Un seul maintenant, avec lissage local derrière la mâchoire. L'attribut « tip » passe de la normale simplifiée du visage à la vraie normale du cou.

## Oreille (oreille.py)
- 14 anneaux, du dos vers la conque. Côté joue, ils s'aplatissent sur la peau : plus de bord avant fermé.
- Position : contour de profil et écartement de face du dessin. De trois quarts, elle ressort d'environ 11 px : accepté par la règle de Louis.
- Matériau « oreille » sans ton d'ombre ; plis peints par-dessus le relief.

## Yeux (yeux.py)
1. Blanc : coque en retrait derrière l'ouverture.
2. Iris : disque complet et plat, tourné de 18° vers l'extérieur. Il devient étroit de lui-même de profil : environ 8 px, comme sur le dessin.
3. Paupière : épaisseur de l'ouverture, trait fin vers le nez, longue aile dehors.
4. Cils : trois en haut, quatre petits en bas, trois vers l'avant visibles de profil.
Piège : limiter la découpe aux faces de l'avant (y < −0,045), sinon elle prend aussi l'arrière du crâne.

## Reste faux
- Sourcil de profil : il s'enroule encore vers le front et s'arrête trop tôt. Candidat à une correction selon l'angle.
- Œil de profil : plus court que le dessin, car le visage gelé tourne moins vite à cet endroit.
- Nez et lèvres de profil : les anneaux de la V18 sont trop espacés, les lèvres ne sortent pas. La superposition rouge de la V18 le masquait. Ajouter des anneaux demande l'accord de Louis.
- Nez et bouche : traits V17, provisoires.
- Pas encore branché dans build.py ni export.py (export.py doit ignorer « tip » hors cheveux).

10 866 triangles pour la tête sans cheveux.

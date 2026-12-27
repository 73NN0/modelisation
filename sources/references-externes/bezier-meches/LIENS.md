# Mèches de devant refaites en courbes de Bézier

Fil transmis par Louis le 27 décembre 2026. Auteur : un modeleur japonais
travaillant avec Opus 5.6 sur un personnage de style anime. `procedure.mp4`
(1 min 32, 1280 × 720) est la vidéo du fil ; elle déroule la méthode en
panneaux illustrés. Le texte traduit est dans `tmp/tweet-cheveux-bezier.md`
au moment de la copie ; l'essentiel est reproduit ici.

Le **texte intégral du fil** est désormais rangé à côté, dans `fil.md`.

## Ce que l'auteur raconte

Quatre reprises et **5 h à 6 h 30** passées à corriger les mèches de devant,
« au point d'en pleurer presque ». Puis, en demandant « dessine avec des
courbes de Bézier » et en fixant des valeurs précises : **réussi du premier
coup, en 78 minutes**. Et les mèches de devant et de côté passent de
**18 295 à 6 542 triangles**, soit −64 %.

Sa phrase la plus utile :

> « Plus je répétais les corrections partielles en demandant "plus fin" ou
> "des pointes de cheveux naturelles", plus le maillage grossissait et
> devenait irrégulier. Tout a changé dès que j'ai fixé ces paramètres par des
> valeurs précises. »

C'est exactement notre trajectoire des essais 5 à 13 : des corrections
partielles, demandées en mots, qui n'ont jamais convergé.

## La procédure, en quatre temps (panneaux de la vidéo)

1. **曲線を引く** — tracer les courbes. 20 mèches, courbes de Bézier cubiques.
2. **断面を沿わせる** — faire suivre une **section** le long de la courbe.
   Section en **croissant mince** : `表：ゆるい山` face avant, une colline
   douce ; `裏：平ら` face arrière, **plate**.
3. **毛先を1点に絞る** — ramener la pointe à **un seul sommet** : largeur et
   épaisseur à zéro au bout.
4. **塗りと検査** — peindre, puis inspecter.

## Son inspection, à reprendre telle quelle

- rotation de tête et marche : **aucune pénétration dans le visage** ;
- pointes : **les 20 mèches finissent toutes en un sommet unique** ;
- cheveux arrière et visage : **données identiques à la version précédente**
  (on ne touche qu'à ce qu'on refait).

## Pourquoi c'était facile, selon lui

1. **Quatre points et des valeurs suffisent** : pour une mèche courte, quatre
   points plus une largeur et une épaisseur déterminent la forme.
2. **On peut reprendre une seule mèche** : déplacer un point n'en bouge aucune
   autre.

## Ce que ça change chez nous

```
= la chaine guide -> section -> maillage                → atelier/cours/01-representations.md
= racine etroite, milieu large, pointe fine             → guide ch. 11.3, et mesure dans carte-cheveux.md
+ section en CROISSANT : bombee devant, PLATE derriere  → deja code, atelier/operateurs/rubans.py:55 (dos=.35)
+ largeur ET epaisseur a zero : la pointe est UN sommet → deja code, rubans.py:66
+ fixer des VALEURS plutot que demander « plus fin »    → regle de travail, c'est notre echec des essais 5 a 13
+ ordre de grandeur : ~20 meches, 6 542 triangles       → budget pour la frange de Mira
~ il fait des meches SEPAREES pour tout l'avant         → compatible : nappe derriere, pieces separees devant
```

Le point qui compte : **`atelier/operateurs/rubans.py` fait déjà tout cela** et
n'avait jamais servi. Son en-tête cite character-3d et Manaimovie ; la section
en croissant et la pointe en un sommet y sont écrites depuis le 25 décembre.

## Réserve de Louis

> « Je trouve son personnage dégueulasse vis-à-vis de la tête. Et on ne voit
> que de profil et de face, pas l'arrière ni le dessus. Je ne regarde que les
> cheveux, car le reste est un downgrade par rapport à notre méthode. »

À suivre : on prend la méthode des mèches, pas le reste.

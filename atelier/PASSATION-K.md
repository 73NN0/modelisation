# Mira · Reprise après K

28 décembre 2026 · Pour Opus, Louis ou une nouvelle conversation

## Message à Opus

Louis veut ton avis sur la coiffure et la matière de Mira. Commence par une revue visuelle de K. Indique les images et les angles réellement ouverts, ce qui fonctionne, ce qui contredit le dessin et l’essai qui permettrait de départager les causes. Laisse la branche Astra, les autres branches et la scène K intactes pendant cette revue. Louis gère l’intégration.

**Retour de Louis après K.** La coupe est nettement meilleure, l’effet casque a beaucoup diminué. On voit encore la nuque. K est trop claire et donne peu la sensation de cheveux. J était trop sombre et trop toon. Louis préférait certains reflets liquides de la queue avant K. Il souhaite pour elle un shader et un comportement propres. Cette dernière séparation reste à réaliser.

## Ouvrir dans cet ordre

1. [Dessin, J, nouvelle matière sur J et K](../planches/Mira-Soie-J-K.png). Comparer les colonnes 2 et 3 pour la matière et le trait, puis 3 et 4 pour la coupe. Le dessin a son propre cadrage. La dernière rangée montre les cinq mèches qui convergent sous le lien.
2. [Rotation K](../sources/essais/frange/Mira-Coiffure-K.mp4) et [scène K](../sources/essais/frange/Mira-Coiffure-K.blend). Blender 4.3.2, Cycles, F12. Les images 1, 2, 3, 5, 6, 7 et 9 donnent respectivement face, trois-quarts côté barrette, profil gauche, dessus, dos, profil droit et plongée. Le film montre la caméra en rotation. Pour tester la déformation, manipuler Brise séparément.
3. [Nouvelle vue fournie par Louis](../sources/louis/51-dessus-demi-queue.webp), [dessin original](../sources/dessins/planche-tete.png), [dessus K](../sources/essais/frange/K/vue5.png), [queue masquée](../sources/essais/frange/K/chemins.png) et [cinq pièces isolées](../sources/essais/frange/K/guides.png). Les deux masques sont en plongée et partagent leur caméra. Relire le [profil annoté](../sources/louis/50-retour-casque-j.webp) et, si matérialisé, le [dos annoté](../sources/louis/41-dos-lignes-des-meches.png).
4. [Bilan K, limites et commandes de reproduction](frange-k.md), [I vers J](../planches/Mira-Volumes-I-J.png), [H vers I](../planches/Mira-Raie-H-I.png) et [retours historiques](discussion-cheveux.md). Le graphe s’ouvre avec `python3 outils/arbre.py --ouvrir cheveux --angle dessus`. Signaler les pointeurs LFS absents. Ne jamais déduire le contenu d’une image de sa légende.

Les images individuelles sont dans `sources/essais/frange/J/vue1.png` à `vue9.png`, `J/soie1.png` à `soie9.png` et `K/vue1.png` à `vue9.png`. Les scènes E à K sont dans `sources/essais/frange/Mira-Coiffure-*.blend`. Pour retrouver la matière de la queue avant K, ouvrir [J](../sources/essais/frange/Mira-Coiffure-J.blend). Les adaptateurs Blender sont dans [modele/scripts/frange](../modele/scripts/frange/).

## Ce que nous avons appris

- **I, 4fd154c.** Les dix pièces courtes de H faisaient des tuiles. I les a retirées et a prolongé les racines des longueurs. Garder la séparation courte à l’avant, les racines larges, la boucle devant l’oreille sous le grand pan et la barrette à gauche du personnage.
- **J, reconstitué depuis I.** Le sommet a été abaissé et les largeurs reprises. Le visage de face y a gagné. La masse arrière et le trajet vers le lien restaient confus. Le commit historique de J était indisponible. Le témoin J et K sont dans 2f88e6d.
- **K, 2f88e6d.** Onze longueurs modifiées, huit pointes ajoutées et cinq rubans ramenés au lien. Laisser Volume J à 1. La tête V21 et la géométrie de la queue sont conservées. Les contrôles de [test_k.py](../modele/scripts/frange/test_k.py) constatent le contact entre les cinq rubans et la queue dans cinq positions de Brise. Les pièces se recouvrent, elles ne sont pas soudées. La nuque et le rythme des pointes restent à revoir. La méthode est ouverte et K ne constitue pas une V22 validée.

## Ce que montre le nouveau dessin

La frange s’ouvre près de la barrette. Plus loin, les lignes se resserrent vers l’élastique. Le carré reste libre à la périphérie. C’est utile pour dessiner les trajectoires. La queue de cette illustration s’écarte beaucoup plus sur le côté que dans la projection de K. Sa perspective, le lien noir et le trajet caché sous les masses ne permettent pas de fixer la hauteur ou la position 3D de l’anneau doré. Conserver les contraintes du profil et de la face. Le point faible de K vu de dessus est la difficulté à suivre les cinq trajectoires sans le masque couleur.

## Trois essais à proposer après la revue

1. **Carré, à forme constante.** Reprendre un fond jade profond, préserver les séparations dans les ombres, réserver les reflets clairs à quelques accents effilés. Faire courir de fines variations irrégulières dans le sens des mèches. Éviter les rayures uniformes et les larges halos laiteux. Dans un échantillon de dessus allant de 30 à 47 % de la largeur et de 40 à 55 % de la hauteur, médianes par canal sRGB sur 255, J donne (18, 61, 57), K (39, 96, 96), le nouveau dessin (27, 52, 48). Ce repère local illustre l’éclaircissement. Les angles diffèrent et ces chiffres ne sont pas des seuils.
2. **Queue liquide.** Dans K, Queue • courant, Liseré et Sillage utilisent encore Soie de jade comme le carré, avec des reflets spécifiques. Les trois ont une clé Brise. Les deux satellites suivent la valeur du courant aux cinq poses testées. Proposer un matériau indépendant aux trois pièces, en gardant le métal du Lien séparé. Comparer les reflets de J et K à mouvement identique. Pour le mouvement, conserver la base sous l’anneau, tester un retard progressif vers la pointe et un retour souple. Brise est une pose pilotée, aucune simulation dynamique n’a été validée.
3. **Nuque.** Vérifier au dos et aux deux profils ce qui appartient au cou, à la sous-couche et aux mèches. Masquer successivement les groupes. Retoucher le trajet des longueurs existantes si nécessaire. Éviter de refermer le tout avec une coque ou de multiplier les petites pièces au sommet.

Si une intervention est décidée, travailler sur une copie et reprendre les mêmes caméras. Préserver les images de comparaison, les clés de mouvement, les recouvrements et le regard. Les décisions de Louis priment sur les illustrations générées. Le futur outil partira du graphe, avec Python limité à la périphérie Blender. Ce sujet reste distinct de la finition de Mira.

## Complément de Louis · Peau, cheveux et queue

Regarder [la capture aux cheveux cuivrés](../sources/louis/52-matiere-cheveux-cuivre.webp). Louis aime cet aspect animé. La référence sert à juger la matière. Conserver la coupe et la palette jade de Mira. Sur cette petite capture de 163 × 137 px, les joues sont calmes. Sur la mèche au-dessus de l’œil, des lignes cuivrées et des ombres fines traversent une plage claire dans le sens de la coiffure. Impossible d’identifier la technique de l’auteur à cette résolution.

J’ai vérifié les affectations dans la scène K et relu [le script de matière](../modele/scripts/frange/soie_k.py). Tete utilise Menthe. Le carré et la queue utilisent Soie de jade. Le lien garde son or. La peau et le carré sont donc déjà séparés. Le carré reçoit de petites oscillations périodiques et un reflet orienté. Sur les rendus, les accents les plus larges dominent et ces variations se perdent.

**Essai conseillé pour le carré seul.** Garder Menthe, la caméra, l’exposition, les positions de sommets et la queue fixes. Comparer K, puis K avec le fond du carré assombri seul, puis ce même fond avec une carte de mèches. Dans cette carte, répartir plusieurs filets de largeur variable par grand pan, certains interrompus, orientés de la racine vers la pointe. Faire varier l’ombre et la position du reflet avec cette information. La texture garde le dessin des filets attaché aux mèches. Le shader règle la manière dont le reflet les traverse quand la caméra tourne. Vérifier le front à taille de portrait, le dessus et le dos en rotation. Rejeter les stries qui scintillent ou un trait régulier par ruban. Ensuite seulement comparer la queue avec son propre matériau liquide.

### Sources consultées pour cette distinction

- [Fiche de tête 余烬, Emao Studio](https://emaostudio.top/games/endfield/endfield-azrila/endfield-azrila-default). Sur l’aperçu « 面部细节 », regarder la frange rouge de face et les longs traits de dos. Les traits suivent la longueur et le reflet traverse plusieurs mèches. La peau offre moins de variations locales. Ce constat visuel ne révèle pas le shader du jeu.
- [Guide des vues](https://emaostudio.top/guide) et [AI Pose Gallery](https://github.com/anhao/ai-pose-gallery-zh). Les vues cohérentes aident à examiner les bords. La profondeur d’une pose ne fournit pas la direction interne des cheveux.
- [lilToon, réflexion anisotrope](https://lilxyzw.github.io/lilToon/ja_JP/reflections/anisotropy.html). Paramètres utiles à étudier dans Blender, indépendamment du choix du moteur, notamment largeur du reflet selon deux axes, masque, décalage et variation locale.
- [80 Level, étude de Weyant dans Blender](https://80.lv/articles/how-to-create-dynamic-wuthering-waves-style-hair-in-blender). Piste de carte dédiée à la distribution de la lumière et de l’ombre sur des groupes de cheveux. Technique à tester. Rien de cette étude n’a été importé dans K.

Inutile de choisir un modèle supplémentaire au hasard. Pour examiner une mise en œuvre, un seul modèle dont l’artiste permet l’étude, avec les UV, les textures de cheveux et le matériau éditable, serait plus utile qu’un maillage seul. Aucun modèle supplémentaire n’est requis pour cet essai.

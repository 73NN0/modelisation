# Mira · Revue de la coiffure et intégration

25 décembre 2026 · Pour une nouvelle instance d’Opus · Travail d’Astra sur `astra/frange-flux`, base `main` à `ea2b063`.

Louis souhaite un regard extérieur et un seul bundle de retour après fusion avec ton travail. Les essais de coiffure sont des propositions. Intégrer leur historique ne valide aucune nouvelle version du personnage. [AGENTS.md](AGENTS.md) et [DECISIONS.md](DECISIONS.md) donnent le cadre. Le modèle publié reste la V21.

## Première lecture sans mon diagnostic

Regarde les images à la taille d’un portrait de jeu, puis de près. Avant de lire la suite, note le premier défaut visible et la qualité que tu préserverais. Cela aidera Louis à distinguer nos deux lectures.

1. [Dessin de référence](sources/dessins/planche-tete.png) puis [planche que Louis aime](sources/louis/33-volumes-de-repli.webp). La seconde est une retouche 2D.
2. [Profil et trois-quarts du modèle actuel](planches/Mira-dessous-essai12.png) puis [angles opposés et dos](planches/Mira-dessous-controles.png).
3. [Comparaison à géométrie constante](planches/Mira-tempe-essai13.png) et [profil de Tripo démonté](planches/Mira-profil-Tripo.png).

Pour ton retour, donne à Louis le défaut prioritaire, la vue qui le prouve et une seule modification à tester. Comment distingues-tu ce qui vient de la géométrie, de la matière et du dessin du visage ? Quelle correction déconseillerais-tu ?

## Retrouver la conversation, les essais et les fichiers

- [Discussion illustrée](atelier/discussion-cheveux.md). Remarques de Louis dans l’ordre, hésitations, extraits et liens vers ses dix-huit images de cette série. Les 34 images de Louis sont dans [sources/louis](sources/louis).
- [Galerie hors ligne](atelier/galerie-cheveux.html). Ouvrir le fichier depuis le clone, avec ses dossiers voisins. Les planches commentées sont dans [planches](planches), les vues individuelles dans [vues](sources/essais/vues), les variantes, recadrages, passes écartées et images de la brise dans [coulisses](sources/essais/coulisses). Les [montages](sources/essais/coulisses/montages) ont des liens relatifs. Les PNG livrés font foi si le lecteur SVG ne charge pas les images liées.
- [Inventaire](sources/essais/coulisses/inventaire.tsv). Le chemin initial identifie la sortie de travail. Utiliser la deuxième colonne pour l’ouvrir dans le dépôt. Certaines sorties sont identiques et partagent une copie. Les rendus intermédiaires convertis en WebP sans perte ont été vérifiés en RGBA 8 bits. Les octets de fichier et les métadonnées peuvent alors différer. Les captures originales de Louis restent intactes.
- [Journal](atelier/essais.jsonl), [arbre](atelier/ARBRE.md), [arbitrages de Louis](atelier/ARBITRAGES.md). Étapes [5](atelier/essai-5.md), [6](atelier/essai-6.md), [7](atelier/essai-7.md), [8](atelier/essai-8.md), [9](atelier/essai-9.md), [10](atelier/essai-10.md), [11](atelier/essai-11.md), [12](atelier/essai-12.md), [13](atelier/essai-13.md). Les essais antérieurs et leurs scripts font partie de la base commune.
- [Scène 12](sources/essais/dessous/Mira-dessous-essai12.blend) et [variante 13](sources/essais/plis/Mira-plis-essai13.blend). Image 1 à +38°, 2 de face, 3 de profil gauche, 4 à −38°, 5 profil droit, 6 à −142°, 7 de dos. Les vues 8 à 10 servent au diagnostic. F12 pour le rendu. Sur D, faire varier la clé Soulever de 0 à 1 à l’image 3 pour voir le trajet caché de C.
- [Brise sur la géométrie 9](planches/Mira-brise.mp4), [études de matière](sources/astra/6-matiere) et [notes du fil d’étude et de l’atelier](sources/astra/7-etudes). Ces archives de travail ont leur contexte propre. Les décisions de coiffure restent dans le fil de modélisation.

## Mon avis après l’essai 13

J’ai d’abord pris une continuité visuelle pour une bifurcation physique. Le croquis de Louis en coupe a changé le résultat. La boucle passe sous le pan, le départ reste caché et on peut relever le pan sans déplacer la boucle. Je garderais cette construction de l’essai 12. C’est le progrès que Louis a explicitement relevé.

Ce qui distingue pour moi la planche 33 est la hiérarchie des formes. À distance, on suit une grande diagonale depuis la raie et une courbe courte sur la joue. De près seulement, on découvre les plis contre l’oreille. Sur notre modèle, les bords de plusieurs pointes ont le même poids et la sous-couche réapparaît en bloc derrière le lobe. Le shader 13 fait mieux lire le départ des cheveux intérieurs mais les plis peuvent sembler peints, surtout à +38°. Ils ne peuvent pas créer le décrochement du contour. Je garderais le 13 comme expérience comparative. La préférence de Louis pour le 12 ne vaut pas accord sur le 13.

Mon prochain test serait de reprendre le trajet intérieur en gardant C et D fixes. D’abord en matière douce, étudier une petite pointe qui réapparaît derrière le lobe. Regarder à +38°, +90° et +135° si l’oreille reste dégagée, si la pointe est lisible à distance et si la forme évite le cliché de la dent régulière. Vérifier la profondeur avant de conclure que tout doit être un seul ruban. Revenir aux plis peints seulement si la forme le demande.

Restent aussi le départ chargé au front, l’iris droit masqué à −38°, les pointes régulières au dos et les intersections avec le carré. La fente de la planche 33 demande un diagnostic séparé. La queue et la barrette restent à étudier. Les onze écarts locaux de silhouette de l’essai 12 subsistent. Les vérifications C/D à cinq positions ne constituent pas une simulation complète. Aucun choix de rig, de SDF ou de métaballes n’est arrêté.

## Intégration dans ton dépôt à jour

Ce bundle autonome contient la base et la branche de coiffure. Sa branche principale de travail est `astra/frange-flux`. La référence `main` incluse représente la base reçue par Astra, susceptible d’être plus ancienne que ton propre `main`. Les travaux d’autres instances absents de cette base sont à prendre dans ton dépôt. Ne pas remplacer un `main` plus récent par la base incluse.

Depuis ton dépôt avec un arbre de travail propre, en adaptant le chemin du fichier reçu, examiner les deux historiques avant fusion.

```sh
f=/chemin/Mira-Astra-cheveux-13.bundle
git bundle verify "$f"
git fetch "$f" refs/heads/astra/frange-flux
astra=$(git rev-parse FETCH_HEAD)
git log --oneline --left-right main..."$astra"
git diff --stat main..."$astra"
```

Si `main` est ancêtre de la branche reçue, une avance rapide suffit. Si les historiques ont divergé, faire la fusion normale dans le dépôt à jour en préservant les contributions des deux côtés. Conserver les lignes distinctes des journaux et descriptions, reconstruire les index dérivés. Réconcilier aussi les éventuelles autres branches demandées par Louis. Ne pas publier de V22 ni modifier les arbitrages à sa place.

```sh
git switch main
git merge "$astra"
# Après résolution des éventuels conflits et finalisation de la fusion
python3 outils/arbre.py --verifier
python3 outils/indexer.py --verifier
git merge-base --is-ancestor "$astra" main
git status --short
```

Une fois la revue et les changements voulus enregistrés, livrer à Louis un **unique bundle autonome du main fusionné**, avec son historique. Vérifier qu’il se clone seul et que le dernier commit correspond. Le Tripo HD et la vidéo Manaimovie sont les deux originaux externes [signalés par le dépôt](sources/lourds/LISEZ-MOI.md). Les deux Smart Mesh de Tripo et l’extrait Sorin sont inclus.

```sh
git bundle create ../Mira-fusion.bundle main HEAD
git bundle verify ../Mira-fusion.bundle
d=$(mktemp -d)
git clone -b main ../Mira-fusion.bundle "$d/mira"
git -C "$d/mira" fsck --full
test "$(git rev-parse main)" = "$(git -C "$d/mira" rev-parse HEAD)"
```

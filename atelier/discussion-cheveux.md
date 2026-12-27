# Ce que Louis nous a montré sur les cheveux de Mira

25 décembre 2026 · [Galerie locale](galerie-cheveux.html) · [Dossier de revue](../REVUE-OPUS.md)

Reconstitution chronologique de la discussion de modélisation, avec des extraits de Louis et les images qui les accompagnaient. Le reste est une synthèse. Les comptes rendus techniques gardent leurs conclusions d’époque, y compris les interprétations corrigées depuis. Le journal de suivi est dans [essais.jsonl](essais.jsonl).

## 1 · Quand la forme est juste de loin et que le style gêne de près

> « Je trouve beaucoup plus reussi mais pas encore convaincante. »
>
> « J'ai l'impression d'une coupe digne des perso de ps2 ou non aboutie. »

Louis se demande si son goût pour le manga joue sur sa perception. Il relève aussi le progrès par rapport au premier travail d’Opus. La crainte du rendu « PS2 » revient même quand il aime certains aspects naturels de la coiffure. Il ne demande pas de tout simplifier. Il s’interroge sur les grappes de mèches de Sorin, le risque de les figer et l’éventuel besoin d’un rig. [Extrait de Sorin](../sources/references-externes/sorin/cube-to-sorin.mp4) · [Observation et limites de ce que la vidéo permet de conclure](essai-6.md).

[Essai 5, diagnostic de l’œil](essai-5.md) · [Essai 6, effet de l’encrage](essai-6.md). À −38°, soulever B ne libère pas l’iris droit. Lame et Diagonale passent devant. Le changement de shader améliore la lecture sans corriger ce masquage.

## 2 · La raie et les cheveux relevés

Louis précise qu’il annote à main levée à la souris. Lire les flèches comme des directions. Le trait jaune désigne une raie qui devrait organiser les départs. Au milieu, la superposition se lit comme une accumulation.

[17 · Dessin de face, raie et attache](../sources/louis/17-raie-et-queue.webp) · [18 · Profil, nuque et cheveux relevés](../sources/louis/18-profil-frange-tempe-nuque.webp)

Il propose une hypothèse sur l’arrière. Détachés, les cheveux pourraient être plus longs et la queue viendrait en relever une partie. Masquer la queue de Tripo ne donne donc pas nécessairement la coupe détachée de Mira. La longueur libre et la part réellement attachée restent à décider. La queue et la barrette sont à gauche du personnage.

[Essai 7, trois passes sur la raie](essai-7.md) · [Démontage du profil Tripo](profil-tripo.md). Louis demande que les travaux convergents restent dans une seule branche de coiffure. On conserve `astra/frange-flux`. Une nouvelle piste Git se justifierait en cas d’impasse.

## 3 · Ce que Louis garde de chaque version

[19 · Notre rendu identifié à +38°](../sources/louis/19-essai7-trois-quarts.webp) · [20 · Tripo et dessin](../sources/louis/20-tripo-et-dessin.webp) · [21 · Racines et passages à reprendre](../sources/louis/21-departs-annotes.webp)

Dans Tripo, Louis lit immédiatement la raie, le pan qui porte l’épingle, la masse arrière et la courbe de la queue. Il trouve l’ensemble très lisse. Dans notre essai il aime les mèches de la frange sur le côté, le naturel de l’arrière et une sensibilité manga qui lui évoque Ghost in the Shell. De loin, l’ensemble commence à fonctionner. De près, un départ en boule, un grand plat, une arche au front et une mèche qui semble sortir de nulle part rompent le mouvement. L’[essai 8](essai-8.md) examine notamment la transition de Carre_19 à Lame.

Il envisage de traiter la queue à part, en reprenant plus tard la courbe de Tripo et les recherches de [Mira-goutte](../sources/astra/6-matiere/Mira-goutte.blend). Aucun choix définitif de simulation.

## 4 · La petite corne et la première erreur d’interprétation

[22 · Détail de profil et trajet jusqu’à la joue](../sources/louis/22-tempe-essai8.webp) · [23 · Trajets sur le dessin](../sources/louis/23-tempe-dessin.webp)

Louis décrit une pointe qui semble pousser de la tempe et une bosse par-dessus. Il veut qu’on puisse suivre le chemin depuis la mèche sous l’épingle. Il explique qu’une partie passe devant l’oreille, qu’une autre va derrière et que les cheveux intérieurs remontent vers l’arrière.

J’ai interprété la continuité perçue comme une obligation de racine commune dans un seul maillage. C’est l’[essai 9](essai-9.md), une fourche avec deux pointes. Les croquis ultérieurs ont montré la limite de cette interprétation. L’apparence continue pouvait venir de mèches distinctes qui se couvrent.

## 5 · Pourquoi la planche douce revient souvent

[24 · Intention retenue](../sources/louis/24-intention-tempe.webp) · [25 · Fente à éviter dans la frange](../sources/louis/25-ouverture-frange.webp) · [26 · Préférence de volume et de rendu](../sources/louis/26-volume-doux.webp)

> « c'est juste la meche de devant que je trouvais cheap... »

La [planche d’intention](../planches/Mira-tempe-intention.png) est une retouche générée à partir d’une comparaison avec Tripo. Elle réinterprète aussi le visage et le dessin. Il n’existe pas de scène Blender identique à cette image. Louis aime la lisibilité des volumes, la courbe derrière l’oreille et la queue. La fente sombre dans la frange de gauche sur l’image est injustifiée. Il faut vérifier dans la scène si la zone correspond à un vide ou à une mèche dans l’ombre avant d’ajouter de la matière.

Louis souhaite garder de la liberté pour le vent, les émotions et la nature de slime de Mira. La [brise filmée](../planches/Mira-brise.mp4) et la [scène animée](../sources/essais/tempe/Mira-Brise.blend) montrent une possibilité sur l’essai 9. Les clés de forme sont écrites à la main. Le vent physique, les collisions, les changements de topologie et la transposition au moteur restent à étudier.

## 6 · Le compromis entre naturel et manga

[27 · Frange encrée](../sources/louis/27-frange-encree.webp) · [28 · Tempe encrée](../sources/louis/28-tempe-encree.webp) · [29 · Profil que Louis veut retrouver](../sources/louis/29-virgule-profil.webp)

> « très fouillit au millieu »
>
> « Mais il y a un coté plus naturel »

Louis nuance son premier jugement. L’[essai 10](essai-10.md) allège les traits intérieurs sans déplacer les mèches. Louis aime le compromis, demande à le voir de côté et attire notre attention sur la boucle devant l’oreille. À l’[essai 11](essai-11.md), je modifie le retour vers la joue. La pointe gagne en naturel mais je laisse la fourche visible et Carre_01 ressort encore au raccord.

## 7 · Le croquis qui change la construction

> « si tu regarde bien la meche elle est en dessous »

[30 · Détail rouge et jaune](../sources/louis/30-tempe-superposition.webp) · [31 · Coupe des deux volumes](../sources/louis/31-coupe-rubans.webp) · [32 · Profil complet](../sources/louis/32-profil-superposition.webp)

![Coupe dessinée par Louis](../sources/louis/31-coupe-rubans.webp)

Le pan jaune poursuit sa route vers la nuque. La boucle rouge existe déjà dessous. Deux rubans distincts permettent de cacher son départ et de le découvrir quand on soulève D. Le recul de Carre_01 élimine la petite bosse. Voir [l’essai 12](essai-12.md) et la clé Soulever de D à l’image 3.

[33 · Piste de repli pour l’ensemble de la coupe](../sources/louis/33-volumes-de-repli.webp) · [34 · Retour sur la comparaison 11 et 12](../sources/louis/34-retour-tempe-12.webp)

Louis propose de reprendre les grands volumes de la 33 si la direction actuelle ne convient pas, en corrigeant la fente et en explorant le shader ou quelques mèches supplémentaires. Sur la planche 34 il dit « c'est mieux sache le ». C’est une préférence pour le progrès local. La coupe complète n’est pas validée.

## 8 · Dernière demande artistique avant la revue

> « juste à côté, il y a des cheveux qui partent derrière l'oreille »
>
> « ça montre qu'il y a une superposition et ce n'est pas qu'un seul bloc. »

Louis revient sur le style manga de la planche douce et l’impression PS2 que peut laisser la tentative plus réaliste. Il demande quelle part revient au shader. Je proposais de passer à la frange. Sa précision ramène la priorité à la tempe.

L’[essai 13](essai-13.md) compare les matières sur la géométrie 12. Il y a bien plusieurs pièces, mais une surface de fond occupe le triangle devant l’oreille et réapparaît derrière le lobe. Le shader suggère des plis sur cette surface. La pointe libre de la référence reste absente. Louis n’a pas donné de verdict sur la variante 13. Il demande maintenant un avis extérieur d’une nouvelle instance d’Opus, la fusion des travaux et un retour en un seul bundle.

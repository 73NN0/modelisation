# Mira, le cas de référence

**Ce document raconte comment Mira a été modélisée, erreur par erreur.** Pour chaque problème, on y trouve l'objectif, l'essai, ce qui s'est vu et qui l'a vu, le raisonnement avec ses fausses pistes, la solution en détail, la preuve, et la leçon à retenir. Il remplace l'ancien « Carnet de recherche ».

Le **comment faire en général** est dans le guide (`.claude/skills/modelisation-personnage-3d/references/guide.md`). Le guide dit quoi faire. Ce document dit **pourquoi**, avec ce que cela a coûté de l'apprendre. Chaque erreur du tableau du guide (chapitre 15) renvoie à une fiche d'ici.

Tenu par Claude (Opus), à partir de toutes les sources du dépôt et de la conversation de relecture des 21 au 24 décembre 2026. État : 24 décembre 2026.

**Étiquettes.** [Mesuré] : calculé sur un fichier. [Vu] : visible sur une image, par Louis ou par une IA. [Inference] : déduction non testée. [Proposition] : à essayer. [Vécu] : erreur réellement commise.

**Qui parle.** Louis : l'auteur, développeur, pas modélisateur. Astra : GPT-6.3, critique et propositions. Claude 2 : la conversation qui a construit la tête V17 à V21. Opus : la conversation de relecture, qui mesure, contrôle et écrit ces notes. Claude Code : l'agent local de Louis, dans le dépôt.

## Comment lire ce document

| Vous voulez | Lire |
|---|---|
| savoir où en est Mira | partie 1 |
| comprendre une décision | partie 4, la fiche concernée |
| éviter une erreur déjà faite | partie 4, puis partie 5 pour les pièges de code |
| organiser le travail avec des IA | partie 6 |
| des chiffres de référence | partie 7 |

Une IA qui reprend le projet lit `AGENTS.md`, puis la partie 1, puis seulement les fiches de son étape.

## 1. En deux minutes

Mira est une voleuse slime adulte : peau menthe, armure-bikini noir et or, foulard rouge. On la modélise pour le moteur de jeu que Louis écrit en Odin.

| Partie | État au 24 décembre |
|---|---|
| Tête, oreilles, regard | V21, jugés très réussis par Louis : **ne pas y toucher** |
| Cheveux | coque refusée le 24 décembre (P30) ; méthode non tranchée, branches candidates dans `atelier/ARBRE.md` |
| Tenue | faite, à réajuster quand le corps changera |
| Corps | bon de face, **faux de profil** (fiche P20) |
| Mains | doigts encore groupés |
| Squelette, animation, moteur | pas commencés |

**Trois sources, trois rôles** (formulation d'Astra) :

- le **dessin** donne l'identité, l'expression et les proportions ;
- la sculpture **Tripo** donne la profondeur et les volumes ;
- le **modèle en anneaux** donne un maillage maîtrisé, animable et reproductible.

Quand elles se contredisent, **le dessin gagne**.

## 2. Les images de référence

![Planche de tête, avec et sans cheveux. Générée avec Astra.](images/01-planche-tete.jpg)

![Planche du corps : face, gauche de Mira, droite de Mira, dos. Le dos a été retourné : l'original plaçait la queue et le foulard du mauvais côté.](images/02-planche-corps.jpg)

À savoir avant de s'en servir :

- la **gauche de Mira** porte la queue, le foulard, la sacoche et la barrette ;
- la sacoche manque sur la vue de dos ;
- les profils du corps sont dessinés 15 à 30 px plus bas que la face : recaler par repères, pas par échelle ;
- la rangée coiffée de la planche de tête est dessinée environ 8 à 11 % plus petite que la rangée nue (fiche P27) ;
- ces planches sont générées par IA : **elles se contredisent par endroits**, de quelques pixels à plus d'un centimètre.

### Ce qu'on avait sous les yeux, et quand

**On ne juge une décision qu'en sachant de quoi elle partait.** Une bonne partie du travail a été faite sans les références arrivées ensuite.

| Moment | Références disponibles | Travail fait avec |
|---|---|---|
| jusqu'au 21 décembre, matin | planche en armure (face, dos, pose), planche en combinaison, images d'inspiration | V3 à V12 (Astra), puis corps et tenue V13 à V16 (Opus) : **toute la profondeur du corps est inventée** |
| 21 décembre, 10 h | **planche de tête** en quatre vues, avec et sans cheveux | tête V17 à V21 : construite sur de vrais profils |
| 21 décembre, vers 15 h 45 | sculpture Tripo HD | premières comparaisons de volume |
| 21 décembre, 16 h 55 | **quatre planches du corps**, dont deux profils | lecture du corps : profondeurs fausses (P20). **Le corps n'a pas encore été refait** avec elles |
| 21 décembre, 17 h 30 | Tripo Smart Mesh, 10 000 et 25 000 quads | démontage, coupes, avis d'Astra (P21 à P24) |
| 22 et 23 décembre | topologie en boucles, mise à jour de la religieuse, skill `character-3d` | pistes (P28) |
| 24 décembre | même planche de tête, rangée coiffée | coque des cheveux (P27) |
| 24 et 25 décembre | Sorin, saruda_ken, Conxel, TripoSG, Hunyuan3D, réponses d'Astra | méthode en arbre, coque refusée (P30) |

Conséquence : **tout ce qui concerne la profondeur du corps dans les notes V13 à V16 et dans le guide (chapitre 5) date d'avant les profils.** Les largeurs restent bonnes ; les profondeurs sont à refaire.

## 3. Le parcours en un tableau

![De la V12 à la V19. La V21 est plus bas.](images/03-evolution.jpg)

| Version | Idée essayée | Ce qu'on a appris | Fiches |
|---|---|---|---|
| V3 à V12, Astra | sculpture remaillée | tête trop grosse, maillage sans ordre | P01, P02 |
| V13 | proportions prises sur le dessin | mesurer avant de sculpter | P01, P03 |
| V14 | règles de tutoriel pour le visage | le dessin passe avant les règles | P04 |
| V15 | face tracée au pixel, bikini découpé dans la peau | face aimée, profil raté faute de dessin | P03, P05 |
| V16 | anneaux resserrés | un relief sans anneau sur sa crête disparaît | P06 |
| V17 | tête sur trois vues dessinées | de bons chiffres peuvent cacher un mauvais trois quarts | P09 |
| V18 | anneaux inclinés | le trois quarts devient juste | P09 à P12 |
| V19 | oreille fondue, œil en quatre pièces | l'iris est un disque, pas un autocollant | P13, P15 |
| V20 | cou évasé, cils et sourcils selon l'angle | insuffisant pour le regard | P14, P16, P17 |
| Étude d'Astra | **tout l'œil** change avec l'angle | l'idée qui a débloqué le regard | P18, P19 |
| V21 | cette idée, refaite dans les scripts | « le jour et la nuit », selon Louis | P19 |
| Cheveux 1 et 2 | mèches, puis coque sans mesure | casque, puis champignon | P27 |
| Cheveux 3 | relevé mesuré, coque en colonnes | un carré reconnaissable | P27 |

![Le regard de la V21, sous six angles, à côté du dessin.](images/04-regard-v21.jpg)

### Qui a trouvé quoi

- **Louis :** le trois quarts faux de la V17, le cou tordu, le regard raté, la tête « pas ça », l'idée d'introduire Tripo, les deux styles en présence, le nez qui disparaît chez la religieuse.
- **Astra :** l'œil entier piloté par l'angle, le regard qui existe sans l'iris, le budget des gouttes, le relief perdu par le Smart Mesh, les coupes comparées, la queue liquide.
- **Claude 2 :** la tête V17 à V21, les anneaux inclinés, l'oreille, les clés du regard.
- **Opus :** les anneaux du corps, le relevé sur grille, le vêtement découpé dans la peau, les contrôles, le dépôt, la coque des cheveux.

## 4. Le journal des problèmes

Chaque fiche suit le même plan. Les fiches sont dans l'ordre où les problèmes sont apparus.

---

### P01. Le modèle d'Astra ne ressemble pas au dessin (V12)

**Objectif.** Juger la V12 d'Astra et dire quoi corriger en premier. Astra soupçonnait un bassin trop large.

**Ce qui s'est vu.** Louis : « très loin du dessin ». Personnage enfantin, haut du corps massif.

**Raisonnement.** Pour comparer un dessin et un modèle qui n'ont pas la même taille, il faut une longueur commune. Opus prend la hauteur menton–semelle : 761 px sur le dessin, 141,43 cm sur le modèle. Le dessin porte des talons : on fait une seconde lecture avec environ 40 px de moins, pour encadrer l'incertitude. Toutes les mesures sont ensuite divisées par cette longueur. [Mesuré]

| Rapport à menton–semelle | Dessin | V12 | Écart |
|---|---|---|---|
| Tête et cheveux | 0,158 à 0,166 | 0,262 | +57 à +66 % |
| Largeur du carré de cheveux | 0,154 à 0,162 | 0,283 | +74 à +84 % |
| Taille | 0,093 à 0,098 | 0,147 | +49 à +57 % |
| Envergure des cuisses | 0,216 à 0,227 | 0,235 | +3 à +9 % |

**Fausse piste.** Le bassin. Il est à moins de 10 % du dessin : c'est le torse et la tête qui manquent de contraste avec lui. Autre fausse piste : la clé de forme « Taille −0,35 » prévue par Astra ne retire qu'environ 1 cm, trop peu pour trancher. Aucun des essais prévus ne testait la tête.

**Solution.** Louis tranche : viser les proportions du dessin. La V13 est refaite entièrement sur des mesures prises sur la planche, au lieu de corriger la V12.

**Leçon.** Normaliser par une longueur commune avant de comparer. Compter les têtes. Mesurer avant de sculpter. → guide 5.

**Sources.** `sources/notes/Revue-Opus-V12.md`, `sources/astra/0-dossier-V12/`, tag `V12`.

---

### P02. Un maillage sans ordre ne se plie pas (V12)

**Objectif.** Savoir si le corps de la V12, remaillé en voxels puis décimé, peut s'animer.

**Ce qui s'est vu.** Des triangles de toutes les formes, sans boucles autour des articulations.

**Raisonnement.** On ne peut pas juger une topologie à l'œil. Opus construit un démonstrateur : la même surface, refaite en anneaux de quads, avec exactement le même nombre de triangles, puis les deux sont pliés avec le même squelette provisoire et les mêmes poids. [Mesuré]

| | V12 décimée | Anneaux |
|---|---|---|
| Triangles | 4 535 | 4 536 |
| Qualité médiane (1 = équilatéral) | 0,60 | 0,80 |
| Triangles écrasés en pose | 4,3 % | 0,0 % |
| Écart à la surface | | 0,94 mm en moyenne |

**Solution.** Tronc en 28 colonnes, symétrie exacte ; bassin partagé en deux jambes ; un bloc retiré à l'épaule devient le premier anneau du bras ; points posés par lancer de rayon depuis l'axe du membre.

**Ce qui reste.** L'aine et l'arrière du genou se pincent dans les deux cas : c'est un problème de poids et de formes correctives, pas seulement de topologie. [Mesuré]

**Leçon.** Les anneaux donnent un maillage propre ; ils ne donnent pas les proportions. → guide 6, 9.1.

**Sources.** `sources/notes/Methode-modelisation-Mira.md`, `sources/essais/anneaux/`.

---

### P03. Bonne de face, gênante de profil (V13 à V15)

**Objectif.** Une Mira qui tient sous tous les angles.

**Ce qui s'est vu.** Louis, sur la V15 : visage de face « sympa », de trois quarts et de profil « à revoir entièrement ».

**Raisonnement.** La planche ne montrait la tête que de face, de dos et inclinée dans la pose. Toute la profondeur était inventée. Ajouter des triangles n'y changerait rien. C'était déjà l'étape 1 de la méthode écrite le matin même (planche technique de profil avant toute 3D), et elle avait été sautée.

**Solution.** Arrêter la tête et demander des dessins. Louis fournit une planche de tête en quatre vues, avec et sans cheveux (21 décembre, 10 h), puis quatre planches du corps (16 h 55).

**Conséquence découverte plus tard.** Les profondeurs du corps choisies en V15 étaient fausses (fiche P20). La tête a été refaite dès l'arrivée de sa planche ; le corps, lui, attend toujours d'être refait avec ses profils.

**Leçon.** Une vue absente est une vue inventée. La demander, ou dire qu'on invente. → guide 3.

**Sources.** `sources/notes/Mira-V15-etat.md`, `sources/notes/Mira-V15-construction.md`.

---

### P04. Le visage réglé sur des tutoriels (V14)

**Objectif.** Corriger les retours de Louis sur la V13 : yeux trop ronds, sourcils trop épais, tête triangulaire, menton en pointe, nez invisible de profil.

**Essai.** Règles d'Inari Sensei et d'Animeoutline : visage en quatre parties égales, un œil de large entre les yeux, menton sur la quatrième ligne, nez seul à dépasser de la ligne front–menton, yeux étroits avec mâchoire très fine.

**Ce qui s'est vu.** Louis : la tête devient rectangulaire, puis le visage trop long. Tête rejetée.

**Raisonnement.** Les règles décrivent un visage moyen. Mira a ses propres proportions : yeux un peu sous la mi-hauteur du crâne, par exemple. En V15, la face tracée au pixel sur le dessin de Mira a été acceptée tout de suite.

**Nuance apportée ensuite.** Le tutoriel de trois quarts d'Inari, pas lu en V14, s'est révélé utile comme contrôle de la pommette (fiche P08).

**Leçon.** Le dessin passe avant toute règle générale. Un tutoriel sert à vérifier, jamais à décider. → guide 2 et 7.

**Sources.** `sources/notes/Mira-V14-notes.md`, `sources/notes/Mira-V15-construction.md` partie 11.

---

### P05. Le bikini qui se déchire (V13 à V15)

**Objectif.** Une armure-bikini qui colle à la peau sans la traverser.

**Ce qui s'est vu.** Louis, capture à l'appui : tissu déchiré sous l'entrejambe, bande qui décroche aux cuisses (`sources/louis/01-V14-bikini-dechire.png`).

**Fausse piste.** Une bande de tissu séparée, qu'on élargit ou qu'on épaissit. Elle ne suit jamais la peau en mouvement.

**Raisonnement.** Un vêtement moulant **est** de la peau, décalée. Il faut donc partir de la peau. En le faisant, un second problème apparaît : la découpe voyait un faux bord au milieu de la jambe. Cause : les faces d'une jambe étaient orientées à l'envers dans le corps. [Vécu]

**Solution.**
1. Réorienter toutes les faces du corps.
2. Copier les faces de la peau.
3. Définir deux courbes, bord haut et échancrure, devant et derrière.
4. Couper exactement les triangles le long de ces courbes.
5. Décaler de 3,2 mm vers l'extérieur, puis alléger.
6. Poser l'ourlet sur la chaîne de bord, et le galon doré comme un ruban.

**Preuve.** Plus de déchirure, ourlet continu (V15). [Vu]

**Leçon.** Moulant = peau découpée. Réorienter les faces avant toute découpe. → guide 10.1.

**Sources.** `sources/notes/Mira-V15-construction.md` partie 5, tag `V15`.

---

### P06. Les coudes et le pli fessier invisibles (V15 à V16)

**Objectif.** Que les reliefs sculptés se voient.

**Ce qui s'est vu.** Coudes absents, pli sous les fesses mou.

**Raisonnement : deux causes différentes sous le même symptôme.** [Mesuré]
- **Coude :** la pointe est à 1,16 m, les anneaux voisins à 1,143 et 1,17 m. La saillie tombe entre deux et perd 4 mm sur les 5 environ qu'elle fait. C'est le maillage.
- **Fesse :** le maillage est fidèle à 2 mm près. C'est la sculpture qui est trop douce : la fesse avance de 2 cm sur 2 cm de hauteur, en pente régulière, sans pli.

**Solution.** Coude : anneaux tous les centimètres autour de la pointe, saillie portée à 9 mm ; l'arrière du bras passe de 27,6 à 31,1 mm. Fesse : transition plus courte, creux net près de l'axe qui s'efface vers l'extérieur, anneaux tous les 5 à 8 mm.

**Ce qui reste.** Le coude est encore discret au rendu : ajouter les deux petits traits de pli du dessin. Les images de topologie trouvées par Louis suggèrent aussi des boucles autour des fesses, que nos anneaux horizontaux n'ont pas. [Inference]

**Leçon.** Au moins trois anneaux par relief, dont un sur la crête. Avant de corriger, savoir si c'est le maillage ou la sculpture. → guide 9.2.

**Sources.** `sources/notes/Mira-V15-construction.md` partie 4, tag `V16`, `sources/references-externes/topologie-boucles/`.

---

### P07. Les dessins qui se contredisent sur les côtés

**Objectif.** Savoir de quel côté vont la queue, le foulard, la sacoche et la barrette.

**Ce qui s'est vu.** La vue de dos plaçait queue et foulard à l'opposé de la face et des profils. [Vu]

**Raisonnement.** Trois vues contre une : c'est le dos qui est faux. Il a été dessiné en miroir.

**Solution.** Retourner l'image de dos (`sources/dessins/corps-dos-corrige.png`). Garder l'original sous un nom qui avertit (`corps-dos-original-INVERSE.png`). Règle de Louis : si les vues se contredisent, garder un volume cohérent ; si c'est la forme qui est fausse, la corriger.

**Leçon.** Vérifier que les vues se correspondent avant de mesurer. → guide 4.5.

**Sources.** `sources/notes/Corps-planches-4-vues.md`, `DECISIONS.md`.

---

### P08. L'avis d'Astra sur la pommette (V16)

**Objectif.** Vérifier l'avis d'Astra : « la pommette ne ressort pas de trois quarts ».

**Raisonnement.** Astra avait mesuré le modèle seul. Opus compare au dessin, en retrait du contour, niveau par niveau. [Mesuré] La pommette est juste un écart parmi d'autres : le bas du visage est trop avancé (menton à −10,2 % au lieu de −17,7 % de trois quarts), les yeux sont trop bas de 5 à 6 points de hauteur de tête, le creux à l'œil est deux fois trop faible.

**Leçon.** Un avis se vérifie contre le dessin, pas contre le modèle. Astra avait raison sur un point et a ouvert la bonne question. → guide 13.

**Sources.** `sources/notes/Tete-V16-ecarts-mesures.md`.

---

### P09. Le trois quarts faux malgré de bons chiffres (V17)

**Objectif.** Une tête nue fidèle aux trois vues dessinées.

**Essai.** Claude 2 construit la V17 sur les contours de face, de trois quarts et de profil. Les écarts de silhouette sont minuscules, 0,4 à 1,5 px.

**Erreur.** Opus a d'abord déclaré le volume réussi sur ces chiffres. [Vécu]

**Ce qui s'est vu.** Louis : « pas terrible ». Il entoure l'avant du visage de trois quarts (`sources/louis/06-V17-trois-quarts-annote.png`).

**Raisonnement.** Mesure du bord avant de trois quarts, dessin et V17 recalés sur sommet, iris et menton : creux de 15 px juste sous l'œil, menton qui déborde de 7 à 10 px. Sur le dessin, le contour descend presque droit de l'œil au menton. Deux causes :
1. la section avant était ajustée sur le trois quarts partout **sauf** au niveau des yeux, réglé à la main ;
2. les bons scores venaient de contours qui avaient servi au réglage : ce n'était pas une preuve.

**Solution (V18).** Idée tirée de la vidéo de Manaimovie : des sections **inclinées**, plus basses devant que derrière. Chaque section relie un point du profil avant à un point du profil arrière placé plus haut ; le profil est donc imposé. La largeur et la forme latérale sont ajustées par moindres carrés sur la face et le trois quarts. 31 sections.

**Preuve.** Bord avant de trois quarts au niveau des yeux : 4,6 px d'écart en V17, 0,5 px en V18. Louis valide le volume. [Mesuré, Vu]

**Leçon.** Le trois quarts est obligatoire dans chaque contrôle. Un score obtenu sur un contour de réglage ne prouve rien. → guide 7.1 et 13.

**Sources.** `sources/notes/Tete-V17-revue.md`, `Mira-V17-tete.md`, `Mira-V18-volume.md`, `Video-Manaimovie-lecons.md`.

---

### P10. L'angle du trois quarts

**Objectif.** Savoir sous quel angle le trois quarts est dessiné. Rien ne l'indique.

**Fausse piste.** 42°, choisi à l'œil en V17. [Vécu]

**Raisonnement.** Tourner le modèle à plusieurs angles et regarder où tombent les repères. [Mesuré]

| Angle | nez | bouche | menton | iris proche / lointain |
|---|---|---|---|---|
| 35° | 12 | −6 | 4 | 5 / 3 |
| 38° | 6 | −11 | 0 | 0 / 1 |
| 42° | −1 | −17 | −5 | −6 / −2 |

**Solution.** 38° : iris et menton tombent juste. Nez et bouche tirent en sens opposé, donc aucun angle ne met tout d'accord.

**Leçon.** L'angle d'un trois quarts se mesure, il ne se devine pas. → guide 4.4.

---

### P11. Le museau (V18)

**Ce qui s'est vu.** Un visage qui avance en museau.

**Raisonnement.** Le nez et les lèvres élargissaient toute la section où ils se trouvaient. [Inference, confirmé par le résultat]

**Solution.** Nez et lèvres deviennent des reliefs étroits, au milieu seulement.

**Leçon.** Un détail central ne doit pas élargir toute la section. → guide 15.

---

### P12. Le creux latéral de la vidéo ne convient pas à Mira (V18)

**Objectif.** Appliquer une leçon de Manaimovie : vue de dessus, la section du visage se creuse vers l'avant.

**Ce qui s'est vu.** Imposé aux joues, ce creux éloigne le contour de trois quarts de 9 px en moyenne, 14 au plus. [Mesuré]

**Solution.** Laisser l'ajustement décider : il ne garde pas le creux. Côtés aplatis, presque droits au menton.

**Leçon.** Une technique vue sur un autre personnage se teste ; elle ne s'impose pas. Le dessin décide.

**Sources.** `sources/notes/Mira-V18-volume.md`.

---

### P13. L'oreille impossible, la ligne du crâne, la cassure sous l'oreille (V19)

**Ce qui s'est vu.** De trois quarts, l'oreille ne tombe jamais au bon endroit. Une ligne verticale sur le crâne. Une cassure sous l'oreille.

**Raisonnement.**
- **Oreille :** pour satisfaire la face et le profil, elle aurait dû avancer de plus d'une demi-oreille de trois quarts. C'est le dessin qui se contredit. [Mesuré, approximatif]
- **Ligne du crâne :** l'avant et l'arrière des sections se rejoignaient avec des tangentes différentes.
- **Cassure :** tête et cou étaient deux maillages.

**Solution.** Oreille en 14 anneaux, du dos vers la conque, aplatis sur la joue côté visage ; position prise sur la face et le profil, 11 px d'écart accepté de trois quarts, selon la règle de Louis. Avant des sections parallèle au côté au raccord. Un seul maillage tête et cou, lissé derrière la mâchoire.

**Leçon.** Quand une vue est impossible, le volume cohérent prime. Une couture entre deux maillages finit toujours par se voir. → guide 7.6.

**Sources.** `sources/notes/Mira-V19-oreille-yeux.md`.

---

### P14. Le cou tordu (V19 à V20)

**Ce qui s'est vu.** Louis : « le cou est tordu ».

**Raisonnement.** Deux causes cachées. La V18 et la V19 affinaient le cou pour qu'il reste dans le foulard. Et le corps gardait son propre moignon de cou de trois anneaux, en double.

**Solution.** Moignon retiré. Cou évasé selon le dessin de face. Dernière rangée posée exactement sur l'anneau d'épaules du corps (36 sommets, vers 1,44 m). L'avant du tour de cou noir avance d'environ 2 mm pour que le foulard passe. [Mesuré]

**Preuve.** Écart de couture : 0 mm. Demi-largeur 40, 48 et 68 px, contre 40, 48 et 70 sur le dessin.

**Leçon.** Si un vêtement traverse le corps, on corrige le vêtement, jamais le corps. → guide 7.5.

**Sources.** `sources/notes/Mira-V20-tete-branchee.md`.

---

### P15. La superposition qui ment (V18 à V19)

**Ce qui s'est vu.** De profil, des lèvres plates et un nez sans relief, découverts seulement en V19.

**Raisonnement.** Sur les planches V18, les traits du dessin en rouge étaient posés sur le visage. Ils cachaient exactement ce qui manquait.

**Leçon.** Regarder aussi l'image sans les traits. → guide 13.

---

### P16. « La tête est trop large » (V20)

**Erreur.** Opus a écrit que les joues et la mâchoire dépassaient le dessin. [Vécu]

**Raisonnement.** La mesure portait sur le modèle **avec** son contour noir, qui s'ajoute à l'extérieur du volume. Sur la géométrie seule, la tête fait 2 à 4 px de moins que le dessin trait compris (144 contre 146 px au niveau de la mâchoire). C'est l'épaisseur du trait. [Mesuré]

**Solution.** Ne pas amincir. Affiner le trait sur le visage (25 % plus fin en V21).

**Leçon.** Mesurer la géométrie sans son contour. → guide 13.

**Sources.** `sources/notes/Mira-V20-revue.md`.

---

### P17. L'œil gelé sans raison (V19 à V20)

**Erreur.** Opus avait écrit « yeux de face validés » après la V19. Ce gel a été repris comme une décision. Louis n'avait rien demandé. [Vécu]

**Ce qui s'est vu.** Louis, sur la V20 : « l'œil, c'est pas ça ».

**Raisonnement.** L'iris a la bonne taille (33 × 29 px de face). L'ouverture a presque le bon encombrement, mais sa surface visible est 28 % trop grande : la forme est trop pleine. Le dessin est une amande inclinée, dont le bas remonte en biais vers l'extérieur, avec beaucoup d'ombre en haut du blanc. [Mesuré]

**Solution.** Gel levé. Travail repris avec Astra (fiches P18, P19).

**Leçon.** Ne geler une partie que si l'auteur le demande, et l'écrire comme sa décision.

---

### P18. « Astra n'a fait qu'un œil » (étude du regard)

**Ce qui s'est vu.** Louis ouvre le `.blend` d'Astra : en tournant la vue, les yeux sont de travers et l'œil lointain semble manquer (`sources/louis/08-etude-V20-yeux-de-travers.png`).

**Raisonnement.** Le fichier s'ouvrait à l'image 129, donc avec les clés réglées pour 38°. En vue libre, les clés restent à 38° quel que soit l'angle réel. Opus reproduit la vue de Louis à 8° : avec les clés du bon angle, l'écart de hauteur entre iris passe de 5,7 à 1,4 px. Les deux yeux existent, en miroir. [Mesuré]

**Solution.** Livrer les fichiers à l'image de face, clés à 0. Piloter les clés par l'angle de la caméra. Ne rien bouger avant 15°.

**Leçon.** Avant de conclure qu'un objet manque, vérifier l'état dans lequel le fichier s'ouvre.

**Sources.** `sources/notes/Mira-V20-revue.md`, `sources/astra/1-regard-V20/`.

---

### P19. Le regard : tout l'œil change avec l'angle (V21)

**Objectif.** Un regard fidèle au dessin de face, de trois quarts et de profil.

**Ce qui ne suffisait pas.** En V20, seuls les cils et les sourcils changeaient selon l'angle.

**L'idée d'Astra.** Un dessin manga n'est pas un volume : l'œil y est redessiné à chaque angle. Il faut donc déformer **tout** l'œil selon l'angle : ouverture, blanc, iris, cils, sourcils.

**Ce qui restait faux dans son étude.** Œil lointain à 55 et 72° qui déborde, cils détachés, cil lointain absent à 90°. Et son script corrigeait le fichier par numéro de sommet : la prochaine version l'aurait cassé.

**Solution (Claude 2).** L'œil est construit cinq fois avec les mêmes sommets : face, proche à 38°, proche à 90°, lointain à 38°, lointain à 90°. Chaque clé = un état moins la face. Les tracés sont relevés sur la planche dans chaque vue : corriger un tracé corrige la clé (`yeux.py`, `cles.py`). Poids pour le moteur, avec x = angle absolu :
- zone neutre : rien avant 15°, puis montée douce jusqu'à 38° ;
- la clé « lointain » **reste à 1 jusqu'à 90°** : elle retombait à 0, c'est ce qui détachait les cils ;
- une clé « trois quarts » en plus sur le sourcil, sinon il s'enfonçait dans le front entre 38 et 90°.

Formules complètes : `modele/scripts/LISEZMOI.md`.

**Preuve.** Testé à 19 angles des deux côtés : iris et blanc ne touchent jamais le fond. L'iris lointain passe derrière le nez vers 50°. Blanc visible de face : 296 px² en V20, 197 en V21. 153 pièces sur 153 identiques à la V20 hors des yeux. Louis : « c'est le jour et la nuit ». [Mesuré, Vu]

**Ce qui reste.** Plongée non testée : le sourcil proche avance jusqu'à 7 mm vers 38°. Cil lointain de profil en trois pointes au lieu d'un crochet.

**Leçon.** Tricher selon l'angle, sur toutes les couches, piloté par la caméra. Reporter toute correction dans les scripts source. → guide 8.3.

**Sources.** `sources/notes/Mira-V21-regard.md`, tag `V21`.

---

### P20. Le corps est faux de profil

**Objectif.** Vérifier le corps sur les premières planches de profil reçues.

**Ce qui s'est vu.** Louis : le corps de Tripo est « très bien fait ». Opus compare les deux corps au profil dessiné.

**Raisonnement.** Lecture à la main sur le profil, puis coupes horizontales de la peau isolée du Tripo 25 000. [Mesuré]

| Zone | Dessin | Notre corps (V16 à V21) |
|---|---|---|
| Avancée du buste | 1,4 cm | 5,2 cm |
| Profondeur à la taille | environ 9,5 cm | 13,1 cm |
| Profondeur du bassin | environ 17 cm | 19,5 cm |
| Profondeur de cuisse | 14,8 cm | 15,6 cm |

Les coupes du Tripo vont dans le même sens que le dessin.

**Solution prévue.** Garder la face, reprendre l'avant et l'arrière sur les profils dessinés, puis faire suivre la tenue. Relever aussi le décalage entre les centres du bassin, de la cuisse et du genou (Astra). Pas encore fait.

**Leçon.** Les profondeurs choisies faute de dessin (fiche P03) étaient fausses. Une ancienne note peut avoir tort : `AGENTS.md` liste les affirmations corrigées.

**Sources.** `sources/notes/Corps-planches-4-vues.md`, partie 7 de ce document.

---

### P21. Quel fichier Tripo sert à quoi

**Objectif.** Se servir de Tripo sans le copier.

**Raisonnement.** Trois générations du même personnage, comparées par Opus puis par Astra. [Mesuré]
- **Sculpture HD**, 4 931 302 triangles, un seul bloc : transitions douces, plis, mains.
- **25 000 quads** (51 693 triangles), 50 pièces séparées : démonter, isoler, couper.
- **10 000 quads** (20 881 triangles) : silhouette de loin ; les yeux y sont presque effacés.

**Pièges relevés par Astra.** La mention `FB_ngon_encoding` ne garantit pas des quads : Blender importe des triangles. Les fichiers ont des arêtes partagées par plus de deux triangles (6 et 64), des triangles plats (1 et 31), des bords ouverts. Comparer le 10 000 au 25 000 ne dit rien du nombre de triangles nécessaire, car leur forme diffère aussi. Opus a recalculé tous ces chiffres : ils sont justes.

**Piège relevé entre nous.** Claude et Astra ne numérotent pas les pièces dans le même ordre. Désigner une pièce par son nom, jamais par son numéro.

**Leçon.** Un modèle généré est un brouillon de volume : référence de mesure, jamais modèle final. → guide 6 et 13.

**Sources.** `sources/notes/Tripo-reference-revue.md`, `sources/astra/3-smart-mesh/`, `outils/mesurer_glb.py`.

---

### P22. Où part le budget de triangles

**Ce qu'Astra a trouvé.** Sur le Tripo 25 000, onze petites gouttes coûtent 5 116 triangles, 9,9 % du modèle, plus que les deux bottes. Remplacées par des sphères de 80 triangles, elles en coûteraient 880. [Mesuré par Astra, recalculé ; effet à l'écran non testé]

**Leçon.** Compter par pièce avant de réduire partout. → guide 13.

---

### P23. Le regard existe sans l'iris

**Ce qu'Astra a trouvé.** Sur la tête du 25 000, pièces de l'œil retirées, l'expression reste lisible de face et à 38°. Elle vient de la pente des paupières, des sourcils et de l'orbite ; l'iris ne donne que la direction. [Vu]

**Proposition.** Pour trouver ce qui casse un regard, remettre les couches une par une sans bouger la caméra : ouverture seule, paupières et cils, iris, frange. Noter la valeur des clés à chaque vue. [Proposition, pas encore appliquée]

**Leçon.** → guide 8.4.

---

### P24. Le relief perdu par le Smart Mesh

**Objectif.** Tester l'idée d'Astra : retrouver le relief de la sculpture (nombril, sillon du ventre, pli du coude) avec peu de triangles, en projetant une topologie maîtrisée sur la sculpture.

**Essai d'Opus.** Deux petites zones vues de face, ramenées à 1,77 m. Des points posés sur la sculpture, en grille régulière, en grille resserrée, puis aux endroits où la lumière se trompe le plus. [Mesuré]

| Zone | Sculpture | Tripo 25 000 | Suffisant à l'essai |
|---|---|---|---|
| Ventre | 43 215 triangles | 190, nombril effacé | 480 |
| Creux du coude | 4 983 | 42, pli effacé | 180, si les arêtes suivent le pli |

**Ce qui s'est appris en route.** Le pli du coude ne fait qu'environ 1,2 mm de creux : c'est la lumière qui le montre. Copier les normales de la sculpture baisse l'erreur d'ombrage d'un tiers à la moitié. Deux erreurs de l'essai lui-même : des triangles orientés à l'envers (erreur d'ombrage de 103 sur 255 au lieu de 13), puis une zone de coude mal placée sur le bras. [Vécu]

**Conclusion.** Astra a raison : la répartition compte autant que le nombre. Nuance : dans le creux du coude, le 25 000 manque aussi de triangles.

**Ce qui reste.** Refaire avec de vrais anneaux raccordés, et plier le coude. L'objectif de 30 000 à 50 000 triangles pour tout le corps n'est pas prouvé. Le dessin montre un relief plus discret que la sculpture.

**Leçon.** → guide 6, « reprendre le relief d'une sculpture dense ».

**Sources.** `sources/astra/4-relief/`, `sources/essais/relief/`.

---

### P25. Les fichiers qui se perdent entre les IA

**Ce qui s'est vu.** Louis : « la foire à la saucisse ». Des fichiers dans trois conversations, des notes en double, Astra qui retrouve une vieille note et la prend pour le guide.

**Raisonnement.** Chaque IA ne voit que ce qu'on lui transfère. Tout transfert manuel finit par oublier quelque chose.

**Solution.** Un dépôt Git unique sur la machine de Louis. Synthèses tenues à jour d'un côté, sources jamais modifiées de l'autre. Une étiquette par version. Un index fabriqué par script, qui refuse un fichier sans description. Des consignes communes à toutes les IA (`AGENTS.md`).

**Ce qui manque encore.** Les modèles et scripts de V17 à V20, restés dans une autre conversation. L'historique de V9 à V12 est reconstitué.

**Leçon.** Ce qui n'est pas dans le dépôt n'existe pas. → `README.md`.

---

### P26. Trop de documents : l'auteur perdu

**Ce qui s'est vu.** Louis, plusieurs fois : « je suis perdu », « je donne quoi ? ».

**Raisonnement.** Chaque réponse livrait trois à cinq fichiers et plusieurs actions possibles. Pour un développeur qui n'est pas modélisateur, c'est illisible.

**Solution.** Une étape, une planche, un accord. Une seule action à la fois. Dire à quoi sert chaque fichier. Parler de ce qui se voit et garder les mesures pour les notes.

**Leçon.** → `AGENTS.md`, « Travailler avec Louis ».

---

### P27. Les cheveux : casque, champignon, puis carré

**Objectif.** Les grandes masses des cheveux sur la tête V21.

**Essai 1, Claude Code.** Une calotte découpée dans les triangles de la tête, puis huit mèches en tubes. Résultat : un **casque**, une tentacule, un front en escalier. Causes : aucune mesure ; centre des tubes à environ 5 cm du crâne ; calotte qui suit les marches du maillage de la tête. Son bilan disait que la silhouette « suit bien le crâne ». [Vu]

**Essai 2, Claude Code.** Une coque par sections. Résultat : un **champignon**, avec un écart de 130 à 190 px. Causes : la séparation par couleur ne détachait pas la queue de cheval, alors les largeurs ont été **inventées à l'œil** ; recalage sur l'iris et le bas du cou, faux, si bien que le contour rouge de contrôle tombait au bord de l'image ; bord découpé ligne par ligne, d'où l'escalier. [Vu]

**Pourquoi un agent compétent a échoué deux fois.** Il démarrait à froid. Le guide disait « placez 8 à 12 mèches », sans jamais dire « mesurez d'abord le contour des cheveux sur les quatre vues ». Le savoir-faire de la tête n'était écrit que dans les scripts. C'était un trou dans nos consignes.

**Essai 3, Opus, pas à pas.**
1. **Masques par couleur,** affichés sur le dessin : fond, peau claire, et peau dans l'ombre. Sans cette dernière, l'ombre du cou comptait comme cheveux. [Vécu]
2. **Les yeux** passaient pour des cheveux : retirés par des ellipses relevées à la loupe. [Vécu]
3. **La queue de cheval** retirée par un polygone tracé à la main sur la grille, vue par vue, puis vérifié en image.
4. **La masse** : ouverture morphologique de 15 px pour effacer les mèches fines.
5. **Recalage** de la rangée coiffée sur la rangée nue avec quatre repères par vue (iris, nez, menton, haut de l'oreille). Échelle trouvée : 1,08 à 1,11. Erreur restante : 2 à 13 px, car un dessin d'IA n'est pas cohérent au pixel près. [Mesuré]
6. **`np.interp` bloque aux bornes :** tout ce qui dépassait le haut du crâne était ramené à son sommet, et la calotte perdait sa hauteur. Remplacé par une interpolation prolongée. [Vécu]
7. **Coque en colonnes :** chaque colonne descend jusqu'à **son** bord bas, d'où un bord lisse. Le bord bas est donné par angle autour de la tête, relevé sur les masques. Il remonte au-dessus de l'oreille gauche, en encoche.
8. **La queue cachait le haut du crâne d'un côté** : on prend le côté visible des deux.
9. **De profil, le dessin inclut la frange** qui avance au-dessus des yeux : elle faisait une visière. Devant, la coque est donc plafonnée à 1,5 cm du crâne, puis vient se poser sur lui au bord. Le passage se fait progressivement entre les hauteurs 535 et 575, sinon un pli se forme. [Vécu]
10. **Contradictions du dessin.** De face, le côté droit de Mira mesure 178 à 206 px ; de dos, 127 à 165. On prend la moyenne. Le trois quarts demande un arrière très carré (exposant 6) ; on garde 4.
11. **Contrôle de ce qui se voit.** Un premier contrôle remplissait toute la silhouette, visage compris : il comptait faux. Le bon contrôle rend la tête et la coque ensemble, de la plus loin à la plus proche, puis compare pixel par pixel. [Vécu]

**Preuve.** [Mesuré] Coque en trop : 0 % de face, 2 % de trois quarts, 1 % de profil, 6 % de dos. Cheveux dessinés non couverts, hors frange : 8 %, 9 %, 19 %, 5 %. Rendu gris : un carré, l'oreille gauche dégagée, le V de la nuque.

![La coque, étape 1 : dessin, rendu gris, contrôle.](images/13-cheveux-coque.jpg)

**Ce qui reste.** Frange, mèches derrière l'oreille, queue, pointes, épaisseur de la coque, assemblage dans le modèle.

**Leçon.** Mesurer avant de construire. Ne jamais inventer une valeur. Regarder chaque étape en image. Vérifier le contrôle lui-même. → guide 4.7 et 11, `AGENTS.md`.

**Sources.** `modele/scripts/cheveux_*.py`, `planches/cheveux-coque-etape1.png`, branche `claude/cheveux` (essais abandonnés).

---

### P29. Ce que les pourcentages ne voyaient pas (coque des cheveux)

**Objectif.** Une coque acceptable comme brouillon, avant la frange.

**Ce qui s'est vu, par Louis, sur la planche** (`sources/louis/12` à `16`) :
1. de dos, la coque déborde à droite de Mira et finit en angle ;
2. de profil, l'arrière est un mur droit, alors que le crâne est rond ;
3. de trois quarts, une encoche rectangulaire autour de l'oreille ;
4. de face, côté barrette, un bord droit en travers du front.

Les pourcentages étaient bons (0 à 6 % en trop). Aucun de ces défauts n'y apparaissait. [Vécu]

**Raisonnement, défaut par défaut.**
1. Le côté droit prenait la moyenne de la face et du dos. Or, de face, ce côté est élargi par les mèches balayées de la frange. → Côté droit pris sur le dos seulement ; le volume de face reviendra à la frange.
2. De profil, la queue cache l'arrière. La mesure tombait sur le bord du polygone tracé pour retirer la queue : la coque a copié **mon trait de coupe**. → Zone cachée remplie avec l'arrière du carré de Tripo, recalé sur le nez et le menton, échelle 0,97 (`cheveux_tripo.py`), avec une entrée et une sortie douces pour ne pas plisser le dos. Tripo bombe l'arrière jusqu'à environ 1,4 cm de plus vers le bas du crâne.
3. et 4. Le bord bas avait été choisi à l'œil autour de l'oreille et de la tempe. → Relevé sur le dessin : haut de la peau visible de face pour le devant, de profil pour le côté, converti en angle avec le crâne V21. L'encoche suit le haut de l'oreille ; la ligne d'implantation monte de la tempe vers le front. Côté barrette, le bord se pose sur le crâne jusqu'à 80°.

**Puis, l'outil.** Pour qu'un agent trouve seul ce que Louis a vu : `cheveux_controle.py` liste chaque tache d'erreur (`cheveux-defauts.txt`), la classe (frange à venir, pointes à venir, bord de la queue, contradiction écrite) et laisse le reste « à corriger ». La planche gagne une rangée de vues **sans dessin**, profil droit et trois quarts arrière. Trois tours de boucle ont suffi : la liste « à corriger » est vide.

**Une erreur pendant la correction.** Le premier tri classait « pointes à venir » une zone où la coque était **en trop**. Une pièce à venir ne couvre jamais un excès. Règle corrigée. [Vécu]

**Preuve.** [Mesuré] En trop : face 0 %, trois quarts 2 %, profil 1 %, dos 1 % (6 % avant). Défauts à corriger : 0 sur 16, tous classés.

**Ce qui reste.** De profil droit, sans dessin, le devant de la coque descend comme un rabat le long de la joue ; la frange le couvrira, à revoir ensuite. De légères bandes horizontales dans le dos, au rendu lissé.

**Leçon.** Un pourcentage ne remplace pas une liste de défauts localisés. Ce que le dessin cache ne se mesure pas : il se remplit avec une autre source, et s'étiquette. Et l'agent doit trouver ces défauts avant l'auteur. → guide 4.7, points 11 à 14 ; `AGENTS.md`, « Se corriger seul ».

**Sources.** `sources/louis/12-*` à `16-*`, `modele/scripts/cheveux_*.py`, skill `character-3d` (`references/alignment.md`).

---

### P28. Les pistes vues ailleurs, et leurs limites

- **Religieuse refaite avec une carte de normales** : une IA d'image colore le visage selon l'orientation de la surface, et ces couleurs deviennent du relief. Louis remarque que le nez y disparaît, alors que la V21 le garde. Une carte de normales donne du relief doux ; elle ne garantit pas les traits du dessin. À essayer pour le corps, pas pour le visage. [Vu, Inference]
- **Topologie en boucles** : boucles fermées autour de ce qui bouge, lignes qui suivent les muscles. Nos anneaux horizontaux restent valables pour les membres ; il nous manque des boucles aux fesses, au buste et au ventre. [Inference]
- **Skill `character-3d`** : fait presque ce que fait notre guide. Licence MPL-2.0. Lance des scripts : à lire avant toute installation.
- **Validation de face seulement** (capture d'Anastasia, Codex) : le même piège que la V17.

**Sources.** `sources/references-externes/`.

### P30. La coque refusée : une silhouette juste ne prouve rien

**Objectif.** Les cheveux de Mira, étape 1.

**Erreur.** La coque v2 passait tous les contrôles (0 défaut à corriger) et Louis l'a refusée : « travailler par groupes de mèches ». Le volume ne contenait aucune mèche, donc rien à animer ni à soulever.

**Cause.** La méthode de la tête (relevé, sections, contrôle de silhouette) a été appliquée par réflexe. Les références qui montraient des mèches guidées (Manaimovie, déjà notée ; Sorin ; `character-3d`) n'ont pas été étudiées avant de choisir. Le contrôle ne mesurait que la silhouette.

**Solution.** Méthode en arbre de décision (`atelier/arbre.json`) : chaque partie a des branches, chaque essai est noté, une branche échouée garde sa raison. Nouvelle règle : un contrôle de structure en plus de la silhouette (cacher une couche, soulever une mèche). Le dépôt Conxel en fait son principe central : un rendu identique ne prouve pas que le découpage est juste. Avant chaque nouvelle partie : lire l'arbre et `atelier/REFERENCES-DIFF.md`.

**Sources.** `atelier/`, `sources/references-externes/sorin/`, `conxel/`, `character-3d/`.

## 5. Pièges de code

Des erreurs courtes, chacune vécue, à vérifier avant d'accuser autre chose.

| Piège | Symptôme | Remède |
|---|---|---|
| `recalc_face_normals` sur un maillage ouvert | zones noires ou transparentes | réorienter chaque morceau séparément (`fixn` dans `rendu.py`) |
| Faces d'une moitié orientées à l'envers | faux bord au milieu d'une découpe | réorienter avant de couper ou de décaler |
| Découpe des yeux sans limite | bandes sur l'arrière du crâne | limiter aux faces de l'avant (y < −0,045) |
| Couches de l'œil en gris | elles paraissent empilées | juger avec le shader |
| `.blend` ouvert sur une image animée | clés figées à cet angle | livrer à l'image de face, clés à 0 |
| Correction d'un `.glb` par numéro de sommet | cassée à la version suivante | corriger les scripts source |
| Decimate de Blender sur 5 millions de triangles | mémoire épuisée, processus tué | `fast_simplification` |
| Axes glTF | modèle couché ou retourné | glTF (x, y, z) = Blender (x, −z, y) |
| Sommets dédoublés pour la couleur | trop de pièces, faux bords | ressouder par position avant de compter |
| `np.interp` | valeurs bloquées aux bornes | interpolation prolongée |
| `np.c_` sur des tableaux à trois dimensions | coordonnées mélangées | `np.stack(..., -1)` |
| Ordre des sommets d'une grille | normales vers l'intérieur | `(a, a+1, a+m)` et `(a+1, a+m+1, a+m)` |
| Silhouette remplie pour contrôler | le visage compte comme cheveux | contrôler ce qui se voit |
| `FB_ngon_encoding` dans un `.glb` | on croit avoir des quads | Blender importe des triangles |
| `export.py` et l'attribut « tip » | erreur hors des cheveux | l'ignorer pour les autres pièces |
| Blender dans la VM NixOS, au démarrage | « Failed loading SDL3 library », abandon | affichage virtio et pilotes graphiques. Le `shellHook` du flake ajoute aussi la bibliothèque SDL3 de nixpkgs à `LD_LIBRARY_PATH`, parade connue pour sdl2-compat |
| Blender dans la VM NixOS, au rendu | erreur EGL, plantage | activer l'accélération graphique de NixOS ; les messages EGL restants sont sans effet |

## 6. Travailler avec des IA : ce qui a marché

- **Trois regards.** Un modeleur, un critique (Astra), un relecteur (Opus). Chacun a corrigé les autres au moins une fois.
- **L'œil de Louis a corrigé nos mesures plusieurs fois** : trois quarts de la V17, cou, regard, casque. Les chiffres ne remplacent pas un regard d'auteur.
- **Contour dessiné sur une capture** : la façon la plus efficace pour Louis de dire ce qui choque.
- **Un agent qui démarre à froid n'a que ce qui est écrit** (fiche P27). Avant de lui confier une étape nouvelle, écrire sa procédure et lui donner le script de référence.
- **Circuit pour l'agent local** : Opus écrit la consigne ; Claude Code travaille dans une branche et s'arrête ; Louis rapporte la réponse, la planche et `git log` ; Opus relit avant toute fusion.
- **Demander les images intermédiaires**, pas seulement le bilan. Un agent juge souvent son travail trop gentiment.
- **Un tri hebdomadaire des trouvailles** (`sources/references-externes/A-TRIER.md`) : une ligne par lien, rien de plus, pour ne pas se noyer.
- **Sécurité** : un skill ou un script trouvé en ligne est lu avant d'être installé.
- **Se corriger seul** (P29) : la liste des défauts locaux et les vues sans dessin permettent à un agent de trouver ce que Louis trouvait à l'œil. La boucle est écrite dans `AGENTS.md`.

## 7. Chiffres de référence

### Tripo contre notre corps

| | Sculpture HD | 25 000 quads | 10 000 quads |
|---|---|---|---|
| Triangles | 4 931 302 | 51 693 | 20 881 |
| Pièces séparées | non, un seul bloc | **oui, 50** | en partie, 50 |
| Peau, bottes, soutien-gorge | soudés | séparés | soudés entre eux |
| Yeux | en relief | en relief, grossiers | presque effacés |
| Oreille | cachée | visible | à peine visible |
| Textures, squelette | non | non | non |

![Le 25 000 quads, une couleur par pièce.](images/07-tripo-pieces.jpg)

![Les têtes : 10 000 en haut, 25 000 en bas.](images/08-tripo-tetes.jpg)

![Coupes vues de dessus. Bleu : Tripo. Rouge : notre corps.](images/09-coupes.jpg)

| Niveau | Tripo, largeur × profondeur | Notre corps |
|---|---|---|
| Buste, 1,33 m | 22,4 × 16,9 cm | 21,8 × 19,9 cm |
| Taille, 1,18 m | 13,5 × 11,1 cm | 17,3 × 13,0 cm |
| Hanches hautes, 1,08 m | 21,8 × 13,6 cm | 22,5 × 18,0 cm |
| Bassin, 0,985 m | 28,5 × 18,4 cm | 30,8 × 20,0 cm |
| Une cuisse, 0,89 m | 14,7 × 15,4 cm | 12,8 × 15,6 cm |

Le niveau « sous le buste » n'est pas dans le tableau : les deux corps n'ont pas leurs repères à la même hauteur.

![Contours posés sur le profil dessiné. À gauche notre corps, à droite Tripo.](images/10-profil.jpg)

### Le regard d'Astra sur la sculpture

![Astra : visage dessiné, relief Tripo, relief en aplats.](images/05-astra-visage.jpg)

![Astra : silhouette et volumes.](images/06-astra-corps.jpg)

Deux directions artistiques en présence : illustration animée contre figurine de collection. Louis n'a pas encore tranché. Texte complet : `sources/astra/2-sculpture/avis.md`.

![Astra : la tête du 25 000 sans la frange, avec puis sans les pièces de l'œil.](images/11-astra-orbites.jpg)

![Essai de relief sur deux zones.](images/12-essai-relief.jpg)

### Notre tête n'est pas parfaite non plus

Tête V21, points superposés réunis : 32 arêtes à plus de deux triangles et 140 triangles plats. Rien de visible sur les planches. À nettoyer avant l'animation. [Mesuré]

**Droits.** Louis a un abonnement Tripo. Avant de mettre une pièce de Tripo dans le jeu, relire ses conditions. Pour comprendre et mesurer, la question ne se pose pas.

## 8. Questions ouvertes

| Question | Comment y répondre |
|---|---|
| La coque des cheveux convient-elle ? | avis de Louis sur `planches/cheveux-coque-etape1.png` |
| Corriger le corps avec les profils dessinés suffit-il ? | reprendre les anneaux, comparer aux mêmes coupes |
| Le relief de la sculpture tient-il dans de vrais anneaux ? | refaire l'essai P24 avec des anneaux, plier le coude |
| Visage plus sculpté ou trait anime ? | décision de Louis |
| Comment rendre la queue liquide ? | courbes, gouttes, transparence, puis mouvement |
| Les clés du regard tiennent-elles dans le moteur ? | charger la V21 en Odin et tourner autour |
| Le corps se plie-t-il bien ? | squelette d'essai : genou, hanche, bras levé |
| Un autre modèle d'IA peut-il suivre le guide et ce document ? | lui confier un second personnage |

## 9. Outillage

- **Le dépôt**, avec une étiquette par version, des consignes communes, un index et un outil de mesure (`outils/mesurer_glb.py`).
- **L'atelier** (`outils/atelier/atelier.html`) : première version de l'outil de Louis. On pose des points sur un dessin, le volume se construit en anneaux. Sans IA, sans réseau. Une seule vue ; pas de visage, de vêtement ni de couleur.
- **Les scripts des cheveux** : relevé, coque, contrôle et rendu, en une commande (`cheveux_lance.py`).
- **Ordre proposé ensuite** : Claude Code dans la VM NixOS ; Blender sans fenêtre ; Codex dans sa propre branche ; atelier natif en Odin ; MCP Blender en dernier.
- **TripoSG** : modèle gratuit de Tripo, image vers forme, carte Nvidia de 8 Go au moins. Il devine ; l'atelier obéit. Changer de langage rendrait l'atelier plus rapide, pas plus intelligent.

## 10. Autres sources étudiées

- **Vidéo de la religieuse** (37 s) : trois vues dessinées avant toute 3D, yeux en dix couches sans texture. Sa mise à jour : fiche P28.
- **Vidéo de Manaimovie** (4 min) : sections inclinées, œil en pièces séparées, bouche corrigée selon l'angle. Vue sans le son.
- **Tutoriels d'Inari Sensei** : utiles pour vérifier, pas pour décider (fiche P04).
- **CBBE et BodySlide** : bon principe de curseurs et de tenues qui suivent, mais leurs conditions excluent la vente. MakeHuman est l'alternative libre.
- **Générateurs locaux** : TripoSG et TRELLIS.2, sous licence MIT. Hunyuan3D exclut l'Union européenne.

## 11. Tenir ce document

À chaque problème nouveau, ajouter une fiche avec le même plan : objectif, essai, ce qui s'est vu et par qui, raisonnement et fausses pistes, solution en détail, preuve, leçon et renvoi au guide, sources. Mettre à jour la partie 1. Ne jamais effacer une fiche : si elle se révèle fausse, ajouter une correction datée en dessous.

`INDEX.md` décrit chaque fichier, `VERSIONS.md` chaque version, `DECISIONS.md` chaque choix.

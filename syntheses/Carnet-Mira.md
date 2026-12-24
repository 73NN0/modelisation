# Carnet de recherche : Mira

**Ce carnet garde le pourquoi** : ce qu'on a essayé, vu, décidé, et ce qui reste ouvert. Le **comment faire** est dans le guide de modélisation.

Pour Louis, Astra, Claude, ou tout autre agent qui reprend le projet. État au 21 décembre 2026, 18 h 30. Tenu par Claude (Opus).

Étiquettes : **[Mesuré]**, **[Vu]** par Louis ou sur image, **[Inference]** déduction, **[Proposition]** à valider.

## 1. En deux minutes

Mira est une voleuse slime adulte : peau menthe, armure noir et or, foulard rouge. On la modélise pour le moteur que Louis écrit en Odin.

| Partie | État |
|---|---|
| Tête, oreilles, regard | V21, jugés très réussis par Louis |
| Tenue | faite, à réajuster quand le corps changera |
| Corps | bon de face, **à corriger de profil** |
| Cheveux | prochaine étape, pas commencés |
| Mains | doigts encore groupés |
| Squelette, animation, moteur | pas commencés |

**Trois sources, trois rôles** (formulation d'Astra, reprise ici) :

- le **dessin** donne l'identité, l'expression et les proportions ;
- la sculpture **Tripo** donne la profondeur et les volumes ;
- le **modèle en anneaux** donne un maillage maîtrisé, animable et reproductible.

Quand elles se contredisent, **le dessin gagne**.

## 2. Décisions et règles de travail

| Règle | Raison |
|---|---|
| Viser le niveau « anime détaillé », 50 000 à 70 000 triangles au plus | compromis entre détail et jeu |
| Garder un volume cohérent quand les vues se contredisent | on ne peut pas suivre un dessin impossible |
| Corriger la forme quand c'est elle qui est fausse | à ne pas confondre avec le cas précédent |
| Une étape à la fois, avec accord avant la suivante | éviter de tout refaire |
| Un Claude modélise, Astra critique et propose, un autre Claude relit | trois regards indépendants |

**À trancher par Louis :** le style final du visage, dessin anime ou figurine sculptée. Louis trouve le visage de Tripo proche du nôtre et son corps très bien fait. Astra aime les deux directions.

## 3. Les images de référence

![Planche de tête, avec et sans cheveux. Générée avec Astra.](images/01-planche-tete.jpg)

![Planche du corps : face, gauche de Mira, droite de Mira, dos. Le dos a été retourné : l'original plaçait la queue et le foulard du mauvais côté.](images/02-planche-corps.jpg)

À savoir avant de s'en servir :

- la **gauche de Mira** porte la queue, le foulard, la sacoche et la barrette ;
- la sacoche manque sur la vue de dos ;
- les profils sont un peu plus bas que la face : recaler par repères ;
- l'oreille et le cou de trois quarts ne correspondent pas exactement aux deux autres vues.

## 4. Le parcours

![De la V12 à la V19. La V21 est plus bas.](images/03-evolution.jpg)

| Version | Idée essayée | Ce qu'on a appris |
|---|---|---|
| V12, Astra | sculpture remaillée | tête trop grosse, maillage sans ordre |
| V13 | proportions prises sur le dessin | mesurer avant de sculpter |
| V14 | règles de tutoriel pour le visage | visage trop long : le dessin passe avant les règles |
| V15 | face tracée au pixel | face aimée, profil raté faute de dessin de profil |
| V16 | anneaux resserrés | un relief sans anneau sur sa crête disparaît |
| V17 | trois vues dessinées | de bons chiffres peuvent cacher un mauvais trois quarts |
| V18 | anneaux inclinés | le trois quarts devient juste |
| V19 | oreille fondue, œil en quatre pièces | l'iris est un disque, pas un autocollant |
| V20 | cou évasé, cils et sourcils selon l'angle | insuffisant pour le regard |
| Étude d'Astra | **tout l'œil** change avec l'angle | l'idée qui a débloqué le regard |
| V21 | cette idée, refaite dans les scripts | « le jour et la nuit », selon Louis |

![Le regard de la V21, sous six angles, à côté du dessin.](images/04-regard-v21.jpg)

### Qui a trouvé quoi

- **Louis :** le trois quarts faux de la V17, le cou tordu, le regard raté, l'idée d'introduire Tripo, les deux styles en présence.
- **Astra :** l'œil entier piloté par l'angle, la largeur de tête correcte, les coupes comparées.
- **Claude :** les anneaux, le relevé sur grille, le vêtement découpé dans la peau, les contrôles.

### Erreurs de jugement à ne pas refaire

- Déclarer un volume réussi sur des chiffres, sans le regarder de trois quarts.
- Mesurer la tête avec son contour noir et la croire trop large.
- Geler une partie sans que Louis l'ait demandé.

## 5. Ce que Tripo nous apprend

Trois générations du même personnage : [Mesuré]

| | Sculpture HD | 25 000 quads | 10 000 quads |
|---|---|---|---|
| Triangles | 4 931 302 | 51 693 | 20 881 |
| Pièces séparées | non, un seul bloc | **oui, 50** | en partie, 50 |
| Peau, bottes, soutien-gorge | soudés | séparés | soudés entre eux |
| Yeux | en relief | en relief, grossiers | presque effacés |
| Oreille | cachée | visible | à peine visible |
| Textures, squelette | non | non | non |

![Le 25 000 quads, une couleur par pièce. La peau, les cheveux, la queue, chaque botte et l'armure sont séparés.](images/07-tripo-pieces.jpg)

![Les têtes : 10 000 en haut, 25 000 en bas.](images/08-tripo-tetes.jpg)

**Le 25 000 est la meilleure référence pour démonter et mesurer.** On peut isoler chaque pièce, et l'oreille est visible comme sur le dessin. La sculpture HD garde l'avantage pour les transitions douces, les plis et les mains ; le 10 000, pour la silhouette de loin.

Défauts du 25 000 : barrette déformée, bandes de triangles visibles sur les mèches et le foulard, bords ouverts, aucune couleur. Le visage est moins fidèle au regard dessiné que la V21.

### Corps contre corps

Astra proposait de comparer des coupes horizontales. C'est fait, en isolant la peau du 25 000 : [Mesuré]

![Coupes vues de dessus. Bleu : Tripo. Rouge : notre corps.](images/09-coupes.jpg)

| Niveau | Tripo, largeur × profondeur | Notre corps |
|---|---|---|
| Buste, 1,33 m | 22,4 × 16,9 cm | 21,8 × 19,9 cm |
| Taille, 1,18 m | 13,5 × 11,1 cm | 17,3 × 13,0 cm |
| Hanches hautes, 1,08 m | 21,8 × 13,6 cm | 22,5 × 18,0 cm |
| Bassin, 0,985 m | 28,5 × 18,4 cm | 30,8 × 20,0 cm |
| Une cuisse, 0,89 m | 14,7 × 15,4 cm | 12,8 × 15,6 cm |

Les deux corps n'ont pas leurs repères exactement à la même hauteur : au niveau « sous le buste », on ne compare donc pas la même chose. Il n'est pas dans le tableau.

![Contours posés sur le profil dessiné. À gauche notre corps, à droite Tripo.](images/10-profil.jpg)

**Conclusion :** de profil, Tripo suit mieux le dessin. Notre buste est trop haut et trop en avant, notre ventre trop creusé, nos hanches hautes trop épaisses vers l'arrière. Les cuisses sont proches.

**Droits :** Louis a pris un abonnement Tripo. Avant de mettre une pièce de Tripo dans le jeu, relire les conditions de cet abonnement. Pour comprendre et mesurer, la question ne se pose pas.

## 6. Le regard d'Astra sur la sculpture

![Astra : visage dessiné, relief Tripo, relief en aplats.](images/05-astra-visage.jpg)

![Astra : silhouette et volumes.](images/06-astra-corps.jpg)

L'essentiel de son avis. Texte complet : `sources/astra/2-sculpture/avis.md`.

- deux directions artistiques : illustration animée contre figurine de collection ;
- la transition sourcil, orbite, pommette et nez de Tripo mérite d'être étudiée ;
- le corps doit servir de référence de volume ;
- la queue doit garder son **caractère liquide** : courbes continues, bouts en gouttes, transparence, mouvement ;
- vérifier les hypothèses par l'expérience, avec des coupes.

**Ma lecture :** je suis d'accord sur ces points, et les coupes confirment celui du corps. Une nuance : la planche d'Astra utilise encore le dos non retourné. La queue liquide est maintenant dans les consignes des cheveux (`AGENTS.md`), après les grandes masses.

## 6 bis. Astra démonte les deux Smart Mesh

![Astra : la tête du 25 000 sans la frange, avec puis sans les pièces de l'œil.](images/11-astra-orbites.jpg)

Texte complet, scène Blender et planches : `sources/astra/3-smart-mesh/`.

**Ce qu'il a trouvé**

- **L'expression existe sans l'iris.** Pièces de l'œil retirées, le regard reste assuré de face et à 38°.
- **Le budget se cache dans les détails.** Onze gouttes coûtent près d'un dixième du modèle, plus que les bottes.
- **Les fichiers ont des défauts** : arêtes à plus de deux triangles, triangles plats, bords ouverts.
- **La comparaison 10 000 contre 25 000 ne prouve rien sur le nombre de triangles nécessaire** : les deux modèles diffèrent aussi par leur forme.

**Ce que j'ai vérifié :** sommets, triangles, pièces, défauts, gouttes et queue. Tout retombe sur ses chiffres. [Mesuré] `outils/mesurer_glb.py` refait le compte.

**Notre propre modèle n'est pas parfait non plus.** Le même outil trouve sur la tête V21 32 arêtes à plus de deux triangles et 140 triangles plats, une fois les points superposés réunis. [Mesuré] Rien de visible sur les planches, mais à nettoyer avant l'animation.

**Ce qu'Astra n'avait pas vu**

- la **V21** : ses remarques sur le regard visent la V20, et l'œil change maintenant entièrement avec l'angle ;
- le **guide** et ce **carnet** : le document qu'il a retrouvé est l'ancienne note `Methode-modelisation-Mira.md` ;
- les **coupes** du corps qu'il réclame : elles sont faites, partie 5.

**Ce qu'il apporte de neuf :** le test du regard couche par couche (guide, 8.4), le compte par pièce (guide, 13), et l'écart entre les centres du bassin, de la cuisse et du genou, à relever pour le corps.

**Reste à faire de sa liste :** le test de flexion au genou et au coude, sur nos anneaux et sur Tripo.

## 6 ter. Peut-on garder le relief de la sculpture ?

Astra regrette que le 25 000 perde le nombril, le sillon du ventre et le pli du coude. Il propose de projeter nos anneaux sur la sculpture HD. Texte : `sources/astra/4-relief/avis.md`.

![Essai sur deux zones. À droite, les points posés là où la lumière se trompe le plus.](images/12-essai-relief.jpg)

**Essai :** peu de points, posés sur la sculpture, au ventre et au coude.

**Vu :** au ventre, 480 triangles gardent le nombril, le sillon et les côtes. Au coude, une grille droite échoue, mais le même nombre de triangles posé le long du pli réussit.

**Conclusion :** Astra a raison, c'est la répartition qui manque au 25 000. Une nuance : au creux même du coude, il n'a que 42 triangles, donc le nombre manque aussi à cet endroit.

**Ce que dit le dessin :** le nombril, l'ombre des côtes et un léger pli au coude y sont. Des abdominaux aussi marqués que ceux de Tripo n'y sont pas.

**Reste ouvert :** refaire l'essai avec de vrais anneaux raccordés, puis plier le coude. L'objectif d'Astra, tout le corps entre 30 000 et 50 000 triangles, n'est pas encore prouvé.

## 6 quater. Les cheveux : deux échecs, puis une méthode

24 décembre. Claude Code, lancé dans le dépôt, fait deux essais de cheveux. Le premier donne un **casque** : des tubes posés sans mesure, à 5 cm du crâne, et un front en escalier. Le second donne un **champignon** : l'outil ne sait pas séparer la queue de cheval, alors les valeurs sont inventées « à l'œil », et le contour de contrôle tombe hors de l'image.

**Pourquoi.** L'agent démarrait à froid. Le guide lui disait « placez des mèches », sans jamais dire « mesurez d'abord le contour des cheveux sur les quatre vues ». Le savoir-faire de la tête V21 n'était écrit que dans les scripts. **C'est un trou dans nos consignes**, pas une faiblesse de l'agent.

**Ce qui a marché (Opus, essai 3) :**
- masques par couleur, regardés en image, avec la peau dans l'ombre comptée comme peau ;
- queue de cheval retirée avec un polygone tracé à la main, yeux retirés avec des ellipses ;
- recalage entre la rangée coiffée et la rangée nue sur quatre repères par vue, erreur affichée (2 à 13 px) ;
- coque en colonnes qui descendent chacune jusqu'à leur bord : plus d'escalier ;
- contrôle de ce qui se voit, en rouge, bleu et jaune.

![La coque, étape 1 : dessin, rendu gris, contrôle.](images/13-cheveux-coque.jpg)

**Résultat :** un carré reconnaissable, l'oreille gauche dégagée, le V de la nuque. Coque en trop : 0 à 2 % de face, de trois quarts et de profil, 6 % de dos. Ce qui manque est surtout la frange, réservée à l'étape suivante.

**Les dessins se contredisent :** la face montre le côté droit de Mira plus large que le dos, et le trois quarts demande un arrière plus carré que les autres vues. La coque prend une moyenne.

**Ce qui est écrit maintenant :** la procédure de mesure (guide 4.7), les cheveux pièce par pièce (guide 11), les règles absolues de mesure (`AGENTS.md`), et les erreurs dans le tableau du guide (15).

## 7. Questions ouvertes

| Question | Comment y répondre |
|---|---|
| Corriger le corps avec les profils dessinés suffit-il ? | reprendre les anneaux, comparer aux mêmes coupes |
| Peut-on relever un visage plus sculpté sans perdre le regard ? | essai séparé sur la transition sourcil, orbite, pommette |
| Comment rendre la queue liquide ? | courbes, gouttes, transparence, puis mouvement |
| Les clés du regard tiennent-elles dans le moteur ? | charger la V21 en Odin et tourner autour |
| Le corps se plie-t-il bien ? | squelette d'essai : genou, hanche, bras levé |
| Un modèle plus simple peut-il suivre le guide ? | lui confier un second personnage |

## 8. L'outillage

**Fait :** ce dépôt Git, avec une étiquette par version, des consignes communes aux IA, un index fabriqué par script, un outil de mesure et l'atelier.

**L'atelier** (`outils/atelier/atelier.html`) est la première version de l'outil de Louis : on pose des points sur un dessin, le volume se construit en anneaux. Sans IA, sans réseau. La queue de cheval de Mira sort avec neuf points. Limites : une seule vue, pas de visage, de vêtement ni de couleur.

**Ensuite, dans l'ordre proposé :** Claude Code dans la VM NixOS, sur ce dossier ; Blender sans fenêtre ; Codex dans sa propre branche ; atelier natif en Odin ; MCP Blender en dernier.

**TripoSG** est le modèle gratuit de Tripo : une image en entrée, une forme en sortie, sans doute sans couleur ni pièces séparées. Il devine, l'atelier obéit. Les deux se complètent.

## 9. Autres sources étudiées

- **Vidéo de la religieuse** (37 s) : trois vues dessinées avant toute 3D, yeux en dix couches sans texture.
- **Vidéo de Manaimovie** (4 min) : sections inclinées, œil en pièces séparées, bouche corrigée selon l'angle, rotation filmée pour vérifier. Vue sans le son.
- **Tutoriels d'Inari Sensei** : utiles pour vérifier, pas pour décider.
- **CBBE et BodySlide** : bon principe de curseurs et de tenues qui suivent, mais les conditions de CBBE excluent la vente. MakeHuman est l'alternative libre.
- **Générateurs locaux** : TripoSG et TRELLIS.2, sous licence MIT. Hunyuan3D exclut l'Union européenne.

## 10. Où trouver le reste

`INDEX.md` décrit chaque fichier, `VERSIONS.md` chaque version, `DECISIONS.md` chaque choix.

**Pour tenir ce carnet :** à chaque étape, ajouter cinq lignes. La question, l'essai, ce qu'on a vu, la décision de Louis, ce qui reste ouvert.

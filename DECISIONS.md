# Décisions

Une ligne par décision. « Louis » a tranché ; « usage » est une règle de travail née d'une erreur ; « à trancher » attend Louis. Date : 21 décembre 2026, sauf mention contraire. Mise à jour le 27 décembre.

## Tranché
| Décision | Par | Pourquoi | Source |
|---|---|---|---|
| Le graphe est la structure principale du futur outil. Aucun Python dans son cœur ou son interface. Réserver Python au raccord avec Blender. | Louis | Distinguer les scripts de recherche existants du produit à concevoir | 27 décembre 2026 |
| Poursuivre les essais de coiffure sur `astra/frange-flux`. Ouvrir une nouvelle branche en cas d'impasse. | Louis | Conserver ensemble les essais qui suivent la même piste. | 25 décembre, après l'essai 7 |
| Reprendre sur `opus/hierarchie-cheveux` les sources et la mémoire des essais 5 à 13, sans leur géométrie | Louis, 26 décembre | la branche d'Astra peut être une impasse ; ses sources et ses mesures, non | conversation du 26 décembre |
| Le costume est celui de la planche en armure | Louis | choisi entre deux planches | `sources/astra/0-dossier-V12/Mira-Opus.md` |
| Viser les proportions du dessin | Louis | V12 jugée très loin | `Methode-modelisation-Mira.md` |
| Niveau « anime détaillé », 50 000 à 70 000 triangles, version légère à 25 000 si besoin | Louis | compromis entre détail et jeu | `Mira-V15-construction.md` |
| Vues qui se contredisent : garder un volume cohérent. Forme fausse : la corriger | Louis | on ne peut pas suivre un dessin impossible | `Methode-modelisation-Mira.md` |
| Refaire la tête nue avant les cheveux | Louis | profil raté en V15 | `Mira-V15-etat.md` |
| Tête, oreilles et regard de la V21 : gardés | Louis | « le jour et la nuit » | conversation |
| Tripo devient une référence de travail | Louis | son corps est très bien fait | `sources/astra/2-sculpture/` |
| Un outil personnel plutôt que dépendre de Tripo | Louis | indépendance, coût | conversation |
| Tout centraliser dans un dépôt Git, synthèses d'un côté, sources de l'autre | Louis | les fichiers se perdaient entre les IA | conversation |
| Le but est un jeu vidéo et un outil de modélisation gratuit, aux droits de Louis, ouvert à d'autres ; l'outil sert l'artiste sans le remplacer | Louis | Mira n'est que le premier cas | conversation du 24 décembre, `atelier/LISEZ-MOI.md` |
| Deux projets : Mira et l'atelier | Louis, sur proposition d'Astra | ne pas mélanger le personnage et l'outil | `sources/astra/5-frange/` |
| Coque des cheveux refusée : travailler par groupes de mèches | Louis | aucune mèche dans le volume | conversation du 24 décembre |
| La coque n'est plus une pièce : elle donne le volume à remplir ; une couche fine sur le crâne et des mèches le remplissent | Louis, 25 décembre | dans la vidéo Sorin, il n'y a pas de coque | `planches/cheveux-meches-essai2.png` |
| Méthode en arbre de décision avec retour arrière, chaque essai noté | Louis | garder la trace de ce qui marche et de ce qui rate | `atelier/arbre.json` |
| Hunyuan3D : lecture seulement, pas d'usage | Claude, à confirmer par Louis | la licence exclut l'UE | `atelier/ETUDE-IA.md` |
| Opus garde la main sur ce que fait Claude Code : consignes écrites par Opus, branche, arrêt, relecture avant fusion | Louis | éviter les dérives | conversation du 24 décembre |
| Nature de Mira : elle était humaine, un slime l'a dévorée ; sa conscience a survécu et a pris le dessus, mais le slime tente de reprendre le contrôle | Louis, 25 décembre | réponse à la question d'Astra ; débloque les noeuds `matiere` et `cheveux` | `sources/astra/7-etudes/Mira-contexte-etudes-v2.md:26` (branche `astra/frange-flux`) |

## Règles d'usage
| Règle | Née de |
|---|---|
| Le dessin passe avant Tripo, les tutoriels et les mesures | tête V14 rejetée |
| Toujours contrôler le trois quarts | V17 déclarée réussie sur des chiffres |
| Mesurer la géométrie sans son contour noir | tête crue trop large en V20 |
| Ne geler une partie que si Louis le demande | yeux gelés à tort en V20 |
| Un modèle généré est un brouillon : jamais fusionné avec Mira | défauts mesurés dans les fichiers Tripo |
| Mesurer avant de construire, ne jamais inventer une valeur, regarder chaque étape en image | deux essais de cheveux ratés, 24 décembre |
| Opus mesure et contrôle ; l'agent local construit sur des mesures fournies | même cause : l'agent local démarrait sans le savoir-faire |

## À trancher par Louis
| Question | Ce qu'on en sait |
|---|---|
| Visage plus sculpté, ou garder le trait anime ? | Astra aime les deux directions ; la V21 suit le dessin |
| Corriger le corps de profil juste après les cheveux ? | recommandé par Claude, preuves dans `syntheses/Mira-reference.md`, fiche P20 |
| Relief du corps : jusqu'où ? | le dessin montre nombril, côtes et pli du coude, discrets ; la sculpture est plus musclée. Essai réussi sur deux zones, `sources/essais/relief/` |
| Méthode des cheveux | branches candidates dans `atelier/ARBRE.md` ; Louis en discute avec Astra |
| Atelier natif : Odin, Go ou C ? | Claude recommande Odin, comme le moteur |
| TripoSG sur la machine de Louis ? | Radeon RX 7800 XT (16 Go) : prise en charge par ROCm ; code de TripoSG compatible sur le papier, à tester sur l'hôte Arch (`atelier/ETUDE-IA.md`) |

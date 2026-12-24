# Les versions de Mira

`git checkout V14` remet `modele/` dans l'état de la V14. `git checkout main` ramène à aujourd'hui.

| Version | Par | Ce qui change | Avis de Louis | Dans Git | Planche | Note |
|---|---|---|---|---|---|---|
| V3 à V8 | Astra | premiers essais, coiffure, expressions, armure | | planches seules | `planches/V03.jpg` à `V08-V09.jpg` | `sources/astra/0-dossier-V12/` |
| V9 | Astra | bras et tronc refaits, 24 905 triangles | | **V9** | `V08-V09.jpg` | idem |
| V10 | Astra | corps d'une seule pièce, en maillot sombre | | **V10** | `V10-V12.jpg` | idem |
| V11 | Astra | profil arrière réduit | | **V11** | `V10-V12.jpg` | idem |
| V12 | Astra | hanches resserrées | très loin du dessin | **V12** | `V12.jpg` | `Revue-Opus-V12.md` |
| V13 | Claude | tout refait aux proportions du dessin, tenue complète | yeux trop ronds, tête triangulaire, mains à revoir | **V13** | `V13-*` | `Mira-V13-notes.md` |
| V14 | Claude | visage, mains, ceintures, fesses | bikini déchiré, tête rejetée | **V14** | `V14-*` | `Mira-V14-notes.md` |
| V15 | Claude | bikini découpé dans la peau, face tracée au pixel | face sympa, profil à refaire | **V15** | `V15-*` | `Mira-V15-etat.md`, `Mira-V15-construction.md` |
| V16 | Claude | coudes, genoux, pli fessier | corps gardé | **V16** | `V16-controle.jpg` | `Tete-V16-ecarts-mesures.md` |
| V17 | Claude 2 | tête nue sur trois vues dessinées | pas terrible | planche et note | `V17-tete.png` | `Mira-V17-tete.md`, `Tete-V17-revue.md` |
| V18 | Claude 2 | volume du visage refait, anneaux inclinés | volume validé | planche et note | `V18-volume.png` | `Mira-V18-volume.md` |
| V19 | Claude 2 | oreille fondue, œil en quatre pièces | nettement mieux, cou tordu | planches et note | `V19-*` | `Mira-V19-oreille-yeux.md` |
| V20 | Claude 2 | cou refait, tête branchée au corps | œil pas ça, tête à affiner | planche et note | `V20-controle.png` | `Mira-V20-tete-branchee.md`, `Mira-V20-revue.md` |
| Étude V20 | Astra | tout l'œil change avec l'angle | yeux de travers en vue libre | dans `sources/astra/1-regard-V20/` | | `LIRE.md` dans le zip |
| **V21** | Claude 2 | le regard d'Astra refait dans les scripts | **« le jour et la nuit »** | **V21** | `V21-regard.png` | `Mira-V21-regard.md` |
| Cheveux, essais 1 et 2 | Claude Code | mèches en tubes, puis coque à valeurs inventées | casque, puis champignon : abandonnés | branche `claude/cheveux` | | |
| Cheveux, étape 1 | Opus | coque mesurée sur les quatre vues | en attente | branche `opus/cheveux-mesure` | `cheveux-coque-etape1.png` | guide 4.7 et 11 |

« Claude 2 » est l'autre conversation, celle qui a refait la tête.

## Ce qu'il faut savoir sur cet historique

- Il a été **reconstitué le 21 décembre 2026** à partir des fichiers conservés. Les heures de V9 à V12 sont celles du dossier transmis par Astra, pas celles de leur création.
- **V17 à V20 : ni modèle ni scripts ici.** Ils sont restés dans l'autre conversation. Il reste les planches et les notes. Si Louis retrouve `Mira-V20.glb` ou `Mira-V20-scripts.zip`, les ranger dans `sources/versions-retrouvees/`.
- Les scripts de V13 à V16 contiennent les chemins de l'ancienne machine, à adapter pour les relancer. Ceux de la **V21 se relancent tels quels** (vérifié).

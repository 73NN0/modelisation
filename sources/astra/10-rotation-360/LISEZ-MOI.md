# Mira en rotation 360°, corps entier

Demandé par Louis à Astra le 27 décembre 2026, après la discussion sur la
méthode des fils japonais : « la piste de l'image rotative n'est pas à exclure…
mais je vois ça comme une piste pour comprendre comment générer ».

| Fichier | Format | Ce que c'est |
|---|---|---|
| `Mira-360.mp4` | 1080 × 1920, 10 s, 300 images | Mira en tenue, corps entier, une rotation complète |
| `Mira-360-duo.mp4` | 1920 × 1080, 10 s, 300 images | la même rotation, deux cadrages côte à côte |

## Ce que ça apporte, et ce que ça ne vaut pas

**Généré, donc une supposition.** Règle `references_generees` de
`atelier/arbre.json` : « Une vue générée par IA est une supposition. Elle aide à
deviner un volume, elle ne fait jamais foi contre le dessin choisi. »

Ce que ça apporte quand même, et qui n'existait nulle part :

- **la coiffure sous tous les angles d'un seul tenant**, donc cohérente entre
  les vues — là où nos dessins sont quatre images indépendantes qui se
  contredisent parfois (voir `ARBITRAGES.md`) ;
- les angles intermédiaires, entre les quatre vues dessinées ;
- la coiffure **sur un corps entier**, avec la longueur réelle de la queue par
  rapport au dos.

Ce qu'il ne faut pas en faire : relever dessus. La silhouette y diffère du
dessin, et c'est le dessin qui fait foi.

## Comment la méthode marche, chez ceux qui l'emploient

D'après l'auteur du fil rangé dans
`sources/references-externes/topologie-8-vues/fils.md` : la planche trois vues
passe dans MiniMAX Image, un LoRA d'orbite 360° en tire une rotation, et c'est
cette rotation qui est donnée au modèle. **Ils ne partent pas d'une vidéo, ils
s'en fabriquent une** — pour se donner plus de vues.

Un autre fil du même dossier dit l'inverse et réussit aussi : « beaucoup de gens
utilisent des vidéos de plateau tournant, moi je prends la vue de face comme
référence principale et la vue de côté comme simple indication ». Les deux
méthodes coexistent ; la seconde est plus proche de la nôtre.

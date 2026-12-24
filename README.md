# Mira

Mira est une voleuse slime, modélisée pour un moteur de jeu écrit en Odin. Ce dossier contient **tout** : le modèle, les dessins, les recherches, les avis des IA et les outils.

**Règle : ce qui n'est pas dans ce dossier n'existe pas.** Un fichier reçu d'une IA se range ici, sinon il sera perdu.

## Où aller

| Je veux… | Ouvrir |
|---|---|
| voir Mira | `modele/mira.blend` ou `modele/mira.glb` (version actuelle, V21) |
| comprendre où on en est | `VERSIONS.md` |
| savoir pourquoi on a fait un choix | `DECISIONS.md` |
| comprendre chaque erreur et sa solution | `syntheses/Mira-reference.pdf` |
| apprendre la méthode générale | `syntheses/Guide-modelisation.pdf` |
| essayer l'outil de dessin | double-clic sur `outils/atelier/atelier.html` |
| retrouver un fichier précis | `INDEX.md`, qui les décrit tous |

## Comment c'est rangé

| Dossier | Contenu | Règle |
|---|---|---|
| `modele/` | la version **actuelle** seulement | les anciennes sont dans l'historique Git |
| `syntheses/` | ce qu'on a compris, tenu à jour | on corrige et on complète |
| `sources/` | dessins, avis d'Astra, retours de Louis, notes d'époque, Tripo | **on ajoute, on ne modifie jamais** |
| `planches/` | une image de contrôle par version | on ajoute |
| `outils/` | atelier, mesure d'un modèle, index | |

## Les quatre commandes utiles

```text
git log --oneline          voir l'histoire du projet
git checkout V14           revenir voir la V14 (modele/ redevient la V14)
git checkout main          revenir à aujourd'hui
git add -A && git commit   enregistrer une étape
```

## Travailler avec une IA dans ce dossier

Lancer Claude Code ou Codex **depuis ce dossier**. Ils ont leurs consignes : `CLAUDE.md` et `AGENTS.md`. Il n'y a rien à leur recopier. Pour commencer : « Lis AGENTS.md et dis-moi où on en est. »

## Avant de publier ce dossier

Il contient des images et une vidéo d'autres auteurs (`sources/references-externes/`) et des modèles Tripo. Le garder **privé**.

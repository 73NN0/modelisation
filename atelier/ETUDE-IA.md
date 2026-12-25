# Comment une IA fabrique une forme 3D : étude du code de TripoSG

Étude faite le 25 décembre 2026 sur le code public de TripoSG (commit `a2fce33`, licence MIT). Tout ce qui vient de la lecture du code est vérifié. Ce qui n'est pas dans le code est marqué [Inference] ou [Unverified].

## 1. Le chemin d'une image jusqu'au maillage

Le code d'utilisation fait environ 4 500 lignes de Python. Il suit six étapes.

| Étape | Fichier | Ce qui se passe | En mots simples |
|---|---|---|---|
| 1. Préparer l'image | `scripts/image_process.py` | Détourage du personnage, fond blanc, recentrage. Si l'image a déjà un canal de transparence valable, le détourage automatique est sauté. | On isole le sujet. Nos masques par couleur font déjà ce travail. |
| 2. Voir | `pipeline_triposg.py`, `encode_image` | Un réseau déjà entraîné (DINOv2-large, de Meta, licence Apache 2.0) transforme l'image en une suite de vecteurs. | La partie « voir » : chaque vecteur résume un morceau de l'image (un bord, un œil, une matière). |
| 3. Partir du hasard | `prepare_latents` | On tire 2 048 vecteurs de 64 nombres au hasard. | Une forme encore inconnue, du bruit pur. |
| 4. Débruiter | boucle de `__call__`, `scheduling_rectified_flow.py` | 50 fois : le transformeur (1,5 milliard de paramètres) regarde le bruit et l'image, et prédit une direction v. On avance d'un pas : `x ← x + (σ − σ_suivant) · v`. | La méthode d'Euler, vue au lycée pour les équations différentielles : avancer pas à pas dans la direction indiquée. |
| 5. Guider | même boucle | Chaque pas est calculé deux fois, avec l'image et sans image. On amplifie l'écart : `v = v_sans + 7 · (v_avec − v_sans)`. | « Ressemble davantage à l'image que ce que tu ferais seul. » |
| 6. Décoder puis extraire | `autoencoder_kl_triposg.py`, `inference_utils.py` | Le décodeur répond, pour n'importe quel point 3D, « dedans ou dehors » (une distance signée). On l'interroge sur une grille de 256³, puis de 512³ seulement près de la surface, puis marching cubes. | Les 2 048 vecteurs décrivent une forme ; l'extraction la transforme en triangles. |
| 7. Simplifier (option) | `scripts/inference_triposg.py` | Fusion d'arêtes au moindre coût (quadriques de Garland et Heckbert, via pymeshlab). | Moins de triangles, même forme. |

Ce qu'il faut retenir : **l'IA ne produit pas de triangles.** Elle produit une description compacte (2 048 × 64 nombres) d'un volume. Les triangles viennent ensuite de mathématiques classiques (étapes 6 et 7). C'est la même fin de chaîne que les métaballes d'Astra.

## 2. Comment on l'a entraînée

Le code d'entraînement n'est **pas** publié. Le README annonce trois choses : 2 millions de paires image et distance signée, une perte qui combine la distance signée, les normales de surface et une perte « eikonale », et un transformeur à flot rectifié.

[Inference] D'après ces trois éléments et la forme du code, l'entraînement se fait en deux temps.

1. **Le compresseur (VAE).** On lui donne des points pris sur la surface d'un vrai modèle 3D. Il doit les résumer en 2 048 vecteurs, puis répondre « dedans ou dehors » pour des points de test. L'erreur mesure trois choses : la distance est-elle juste ; la normale (la direction de la pente) est-elle juste ; la pente vaut-elle bien 1 partout, comme une vraie distance (c'est la perte eikonale, |∇f| = 1).
2. **Le générateur.** On prend les 2 048 vecteurs d'un vrai objet, on les mélange à du bruit dans une proportion t au hasard, et on demande au réseau la direction qui va du bruit vers l'objet. Erreur : le carré de l'écart entre la direction prédite et la vraie. Chaque erreur corrige un peu les 1,5 milliard de paramètres : c'est la **descente de gradient**. Répété des millions de fois sur 2 millions d'exemples.

Ce qui rend le résultat bon n'est donc pas une formule secrète. C'est surtout **la quantité et la qualité des données** (2 millions de paires triées) et la puissance de calcul. [Unverified] Un entraînement de cette taille demande des dizaines à des centaines de cartes graphiques de centre de calcul pendant des semaines. Il n'est pas à notre portée ; une adaptation légère sur nos propres exemples l'est peut-être [Speculation].

## 3. Ce que nous reprenons, ce que nous laissons

| Élément | Décision | Pourquoi |
|---|---|---|
| Extraction grossière puis fine près de la surface | **Repris** : `atelier/operateurs/extraction.py` | Sur une mèche de métaballes : exactement le même maillage que la grille dense, avec 5,5 % des évaluations du champ. Avec une seule case de marge, une pointe fine était ratée : il en faut deux (mesuré). TripoSG prend aussi deux cases de marge (noyau de 5 dans `expand_edge_region_fast`). |
| Simplification par quadriques | À écrire, branche `simplification` | Classique, bien documenté. |
| Champ « dedans ou dehors » puis surface | Adopté comme représentation possible (noeud `matiere`) | Rejoint les SDF et métaballes d'Astra. |
| Détourage RMBG-1.4 | **Laissé** | Licence non commerciale, signalée dans le README de TripoSG. Nos masques le remplacent. |
| Décodeur rapide FlashVDM (dossier `triposg/flashvdm/`) | **Laissé** | Dérivé de Hunyuan : licence qui exclut l'UE, plus une dépendance (diso) non commerciale. Désactivé par défaut. |
| TripoSG lui-même | À tester comme opérateur `triposg` | Code et poids sous MIT. Sortie : une surface fermée sans mèches, donc utile pour un volume d'ensemble, pas pour des cheveux. |

## 4. Hunyuan3D

Lire ses articles pour comprendre : oui. L'utiliser, le modifier ou utiliser ses résultats depuis la France : non, la licence exclut l'UE, le Royaume-Uni et la Corée du Sud. Je n'ai pas copié son code dans ce dépôt.

[Unverified] Son architecture publique est de la même famille que TripoSG : un compresseur de forme, un transformeur de débruitage, puis un second modèle pour la texture. L'étude de TripoSG suffit donc à comprendre le principe.

## 5. Votre carte graphique (Radeon RX 7800 XT)

- **CUDA** est la couche logicielle de Nvidia qui permet de calculer sur la carte graphique. **ROCm** est l'équivalent chez AMD. PyTorch, la bibliothèque qu'utilise TripoSG, existe dans les deux versions.
- La version ROCm de PyTorch garde exprès les noms « cuda » : le code de TripoSG, qui écrit `device="cuda"`, n'a donc pas besoin d'être modifié pour ça.
- Vérifié en lisant le code : le chemin par défaut n'utilise aucun morceau écrit spécialement pour Nvidia (le seul, `diso`, sert au décodeur FlashVDM, qu'on laisse de côté).
- Points à surveiller [Inference] : `requirements.txt` impose `numpy==1.22.3`, une version ancienne qui risque de ne pas s'installer avec un Python récent ; la carte est sur l'hôte Arch, pas dans la VM.
- Rien n'est installé pour l'instant. Le test se fera sur l'hôte Arch ou dans un environnement à part, quand vous le déciderez.

## 6. Plan du cours de mathématiques

Chaque leçon part d'un morceau du projet et finit par une page où l'on voit les maths bouger.

1. Vecteurs, produit scalaire, normales : pourquoi une face « regarde » quelque part. (Le rendu de contrôle.)
2. Moindres carrés : la formule qui a recalé vos dessins. (`recalage_similitude`.)
3. Courbes de Bézier et continuité G1, G2 : une mèche. (`rubans_bezier`.)
4. Champs et surfaces implicites : métaballes et distance signée. (`extraction.py`.)
5. Marching cubes : du champ aux triangles.
6. Dérivée, gradient, méthode d'Euler : avancer pas à pas. (Le débruitage de TripoSG, le rappel de forme d'Astra.)
7. Descente de gradient : comment une IA apprend. (L'entraînement de TripoSG.)
8. Probabilités de base : pourquoi on part du bruit.

Sources : code de TripoSG (`github.com/VAST-AI-Research/TripoSG`, commit `a2fce33`, fichiers cités) ; documentation PyTorch « HIP (ROCm) semantics » ; matrice de compatibilité ROCm 6.4.4 d'AMD ; licence Tencent Hunyuan 3D 2.0.

#!/usr/bin/env python3
"""Vérifie le catalogue des vues et en refait la table de synthèse.

    python3 outils/vues.py             vérifie, puis réécrit la table par angle
    python3 outils/vues.py --verifier  vérifie seulement (code 1 si une image manque)
    python3 outils/vues.py --angle dessus    ce qui couvre un angle donné

POURQUOI CET OUTIL EXISTE. Le 27 décembre 2026, après trois jours de travail sur
les cheveux, Louis a rappelé que le dépôt contenait des images oubliées. Les
deux plus coûteuses :

- `sources/astra/8-raie-dessus/raie-dessus-dessin.png` montre la coiffure VUE DE
  DESSUS. Opus a pourtant écrit plusieurs fois, dans deux scripts et une note,
  qu'aucune vue du dessus n'existait — alors qu'il avait lui-même rangé l'image
  et écrit sa description quatre jours plus tôt.
- `sources/dessins/corps-profil-droit.png` est le seul dessin d'origine qui
  montre l'autre côté de la tête. Il est décrit dans `descriptions.tsv` comme
  « RÉFÉRENCE du corps, profil droit » : rien n'indique qu'on y voit la tête,
  donc qui cherche des cheveux ne le trouve jamais.

Deux causes, donc, et deux remèdes.

1. `INDEX.md` et `descriptions.tsv` répondent à « que contient ce fichier ? ».
   Le catalogue répond à « QU'EST-CE QUI ME MONTRE CET ANGLE ? », qui est la
   question qu'on se pose vraiment avant un relevé. Une image y apparaît autant
   de fois qu'elle montre de choses.
2. Une description juste ne sert à rien si personne ne la relit au bon moment.
   D'où la vérification : toute image de `sources/` ou `planches/` absente du
   catalogue fait échouer ce script. On ne peut pas ajouter une image sans dire
   ce qu'elle montre, ni en retirer une sans s'en apercevoir.

Même mécanique que `outils/indexer.py`, qui a fait ses preuves : des motifs,
la première ligne qui convient gagne. Un motif avec `*` couvre un dossier entier
quand ses images n'apportent aucune vue de référence.
"""
import fnmatch
import pathlib
import re
import subprocess
import sys

R = pathlib.Path(__file__).resolve().parent.parent
CAT = R / "atelier/CATALOGUE-VUES.md"
IMAGES = ("*.png", "*.jpg", "*.jpeg", "*.webp")
DOSSIERS = ("sources/", "planches/")

# Les sept angles, dans l'ordre où on les regarde. « aucun » est un angle
# valable : un schéma, une capture de réglages ou un gros plan de maillage ne
# montre aucune vue de Mira, et doit le dire plutôt que d'être oublié.
ANGLES = ["face", "trois-quarts", "profil-gauche", "profil-droit", "dos",
          "trois-quarts-arriere", "dessus", "aucun"]


def angles(champ):
    """Les angles d'une ligne : plusieurs, separes par des virgules.

    Une image qui montre deux choses les ecrit toutes les deux. Pas de mot-cle
    « plusieurs » : il obligeait a deviner lesquelles en relisant la
    description, et la devinette se trompait."""
    return [a.strip() for a in champ.split(",") if a.strip()]

DEBUT = "<!-- DEBUT TABLE ANGLES : fabriquée par outils/vues.py, ne pas modifier à la main -->"
FIN = "<!-- FIN TABLE ANGLES -->"


def images():
    """Les images suivies par Git dans sources/ et planches/."""
    s = subprocess.run(["git", "-C", R, "ls-files", "-z"],
                       capture_output=True, check=True).stdout.decode()
    out = []
    for f in s.split("\0"):
        if not f or not f.startswith(DOSSIERS):
            continue
        if any(fnmatch.fnmatch(f.lower(), m) for m in IMAGES):
            out.append(f)
    return sorted(out)


def lignes():
    """Les lignes du catalogue : (motif, sujet, angle, nature, netteté, vu)."""
    if not CAT.exists():
        raise SystemExit(f"catalogue absent : {CAT}")
    out = []
    for n, l in enumerate(CAT.read_text("utf-8").splitlines(), 1):
        l = l.strip()
        if not l.startswith("|") or l.startswith("|---") or "| Image |" in l:
            continue
        c = [x.strip() for x in l.strip("|").split("|")]
        if len(c) < 6:
            continue
        motif = c[0].strip("`")
        if motif in ("Image", ""):
            continue
        out.append((motif, c[1], c[2], c[3], c[4], c[5], n))
    return out


def sur_branche(motif):
    """Une image d'essai vit sur sa branche, pas sur main. On la désigne comme
    git le fait, « branche:chemin », et on vérifie qu'elle y est vraiment.

    Sans cela, séparer les essais des sources viderait le catalogue de tout ce
    qu'on a rendu — alors que c'est justement lui qui doit garder leur trace et
    dire où aller les voir."""
    branche, _, interne = motif.partition(":")
    out = subprocess.run(["git", "-C", R, "ls-tree", "-r", "--name-only", branche],
                         capture_output=True, text=True).stdout.splitlines()
    return any(fnmatch.fnmatch(f, interne) for f in out)


def verifier(ls, ims):
    """Signale les images hors catalogue, les motifs morts et les angles inconnus."""
    manque, morts, faux = [], [], []
    touche = {m: False for m, *_ in ls}
    for f in ims:
        for (m, _s, _a, _n, _q, _v, _k) in ls:
            if ":" not in m and fnmatch.fnmatch(f, m):
                touche[m] = True
                break
        else:
            manque.append(f)
    for (m, _s, a, _n, _q, _v, k) in ls:
        if ":" in m:
            if not sur_branche(m):
                morts.append((m, k))
        elif not touche[m] and "*" not in m and not (R / m).exists():
            morts.append((m, k))
        for un in angles(a):
            if un not in ANGLES:
                faux.append((m, un, k))
    return manque, morts, faux


def table(ls):
    """La synthèse : pour chaque angle, ce qui le couvre, dessins d'abord.

    Les angles d'une ligne sont lus tels qu'écrits, séparés par des virgules.
    Première version : on devinait l'angle en cherchant son nom dans la
    description. Mauvaise idée — « trois-quarts arrière » ne répondait pas à
    « trois-quarts-arriere » à cause du tiret et de l'accent, et les deux seules
    vues de cet angle restaient invisibles dans la table. Exactement le genre
    d'oubli silencieux que ce catalogue existe pour empêcher."""
    s = ["", "| Angle | Ce qui le montre |", "|---|---|"]
    for a in ANGLES:
        if a == "aucun":
            continue
        q = [(m, n) for (m, _su, an, n, _net, _v, _k) in ls if a in angles(an)]
        if not q:
            s.append(f"| **{a}** | *rien* |")
            continue
        q.sort(key=lambda x: (0 if x[1].startswith("dessin") else 1, x[0]))
        s.append(f"| **{a}** | " + " ; ".join(f"`{m}` ({n})" for m, n in q) + " |")
    s.append("")
    return "\n".join(s)


def main():
    ls = lignes()
    ims = images()
    manque, morts, faux = verifier(ls, ims)
    for f in manque:
        print("hors catalogue :", f)
    for m, k in morts:
        print(f"motif mort, ligne {k} : {m}")
    for m, a, k in faux:
        print(f"angle inconnu « {a} », ligne {k} : {m}  (attendu : {', '.join(ANGLES)})")

    if "--angle" in sys.argv:
        a = sys.argv[sys.argv.index("--angle") + 1]
        for (m, su, an, n, net, v, _k) in ls:
            if a in angles(an):
                print(f"{m}\n    {su} · {n} · {net}\n    {v}")
        return

    mauvais = bool(manque or morts or faux)
    if "--verifier" not in sys.argv and not mauvais:
        t = CAT.read_text("utf-8")
        if DEBUT in t and FIN in t:
            a, b = t.index(DEBUT) + len(DEBUT), t.index(FIN)
            CAT.write_text(t[:a] + "\n" + table(ls) + t[b:], "utf-8")
            print(CAT, "mis à jour :", len(ls), "lignes,", len(ims), "images couvertes")
        else:
            print(f"marqueurs {DEBUT} / {FIN} absents : table non réécrite")
    elif not mauvais:
        print(f"catalogue correct : {len(ls)} lignes, {len(ims)} images couvertes")
    sys.exit(bool(mauvais))


if __name__ == "__main__":
    main()

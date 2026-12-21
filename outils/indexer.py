#!/usr/bin/env python3
"""Fabrique INDEX.md : tous les fichiers du dépôt, avec leur description.

    python3 outils/indexer.py             écrit INDEX.md
    python3 outils/indexer.py --verifier  signale ce qui manque, n'écrit rien

Les descriptions sont dans outils/descriptions.tsv : un motif, une tabulation, un texte.
La première ligne qui convient gagne. Un fichier sans description est une erreur.
"""
import fnmatch
import pathlib
import subprocess
import sys

R = pathlib.Path(__file__).resolve().parent.parent
MOTIFS = [l.split("\t") for l in (R / "outils/descriptions.tsv").read_text("utf-8").splitlines()
          if l.strip() and not l.startswith("#")]


def fichiers():
    # -co : suivis par Git, plus les nouveaux ; les fichiers ignorés restent dehors
    s = subprocess.run(["git", "-C", R, "ls-files", "-coz", "--exclude-standard"],
                       capture_output=True, check=True).stdout.decode()
    return sorted({f for f in s.split("\0") if f and (R / f).exists()} | {"INDEX.md"})


def main():
    vus, manque, blocs = set(), [], {}
    for f in fichiers():
        for motif, texte in MOTIFS:
            if fnmatch.fnmatch(f, motif):
                break
        else:
            manque.append(f)
            continue
        # un motif avec * regroupe plusieurs fichiers sur une seule ligne
        nom = motif if "*" in motif else f
        if nom not in vus:
            vus.add(nom)
            blocs.setdefault(str(pathlib.PurePosixPath(nom).parent), []).append((nom, texte))
    for f in manque:
        print("sans description :", f)
    if "--verifier" not in sys.argv and not manque:
        s = ["# Index", "", "Fabriqué par `outils/indexer.py`. Ne pas modifier à la main.", ""]
        for d in sorted(blocs, key=lambda d: (d != ".", d)):
            s += [f"## {'Racine' if d == '.' else d}", "", "| Fichier | Contenu |", "|---|---|"]
            s += [f"| `{pathlib.PurePosixPath(n).name}` | {t} |" for n, t in blocs[d]] + [""]
        (R / "INDEX.md").write_text("\n".join(s), "utf-8")
    sys.exit(bool(manque))


main()

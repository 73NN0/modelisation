#!/usr/bin/env python3
"""Vérifie l'arbre de décision de l'atelier et en fabrique la version lisible.

    python3 outils/arbre.py --ouvrir cheveux --angle dessus [--json]
    python3 outils/arbre.py --ouvrir tout   contrôle tous les médias LFS
    python3 outils/arbre.py             vérifie, puis écrit atelier/ARBRE.md
    python3 outils/arbre.py --verifier  vérifie seulement (code 1 si erreur)
    python3 outils/arbre.py --ouverts   liste les noeuds ouverts et ce qu'ils attendent

Les données sont dans atelier/arbre.json (l'arbre) et atelier/essais.jsonl
(un essai par ligne). Rien n'est effacé : une branche échouée garde sa raison.
Format JSON choisi parce que Python et Odin (core:encoding/json) le lisent sans
dépendance.
"""
import entree
import json
import subprocess
import pathlib
import sys

R = pathlib.Path(__file__).resolve().parent.parent
A = R / "atelier"
STATUTS = {"choisie", "candidate", "a_essayer", "echouee", "interdite"}
SIGNES = {"choisie": "✔", "candidate": "?", "a_essayer": "…", "echouee": "✘", "interdite": "⛔"}


def charger():
    arbre = json.loads((A / "arbre.json").read_text("utf-8"))
    essais = {}
    for n, l in enumerate((A / "essais.jsonl").read_text("utf-8").splitlines(), 1):
        if l.strip():
            e = json.loads(l)
            if e["id"] in essais:
                raise ValueError(f"Essai dupliqué, ligne {n}")
            essais[e["id"]] = e | {"_ligne": n}
    # La relation essai → branche est enregistrée une seule fois dans le journal.
    for nid, node in arbre["noeuds"].items():
        for b in node["branches"]:
            b["essais"] = [k for k,e in essais.items()
                           if e["noeud"] == nid and e["branche"] == b["id"]]
    return arbre, essais


def verifier(arbre, essais):
    err = []
    N, O, C, Rf = arbre["noeuds"], arbre["operateurs"], arbre["controles"], arbre["references"]
    for nid, n in N.items():
        if n["parent"] is not None and n["parent"] not in N:
            err.append(f"{nid} : parent inconnu {n['parent']}")
        if n["etat"] == "ouvert" and "attend" not in n and nid != "retopologie":
            err.append(f"{nid} : noeud ouvert sans « attend »")
        for b in n["branches"]:
            ou = f"{nid}/{b['id']}"
            if b["statut"] not in STATUTS:
                err.append(f"{ou} : statut {b['statut']}")
            if b["statut"] == "echouee" and "raison" not in b:
                err.append(f"{ou} : échouée sans raison")
            if "suite" in b and b["suite"] not in N:
                err.append(f"{ou} : suite inconnue {b['suite']}")
            for k, table in (("operateurs", O), ("controles", C), ("sources", Rf), ("essais", essais)):
                for x in b.get(k, []):
                    if x not in table:
                        err.append(f"{ou} : {k[:-1]} inconnu {x}")
    for oid, o in O.items():
        for x in o.get("sources", []):
            if x not in Rf:
                err.append(f"opérateur {oid} : source inconnue {x}")
        if "fichier" in o and not (R / o["fichier"]).exists():
            err.append(f"opérateur {oid} : fichier absent {o['fichier']}")
    for cid, c in C.items():
        if "fichier" in c and not (R / c["fichier"]).exists():
            err.append(f"contrôle {cid} : fichier absent {c['fichier']}")
    for rid, chemin in Rf.items():
        # Un essai vit sur sa branche, pas sur main : le graphe doit pouvoir le
        # désigner quand même. On reprend la syntaxe de git, « branche:chemin »,
        # et on vérifie l'objet dans cette branche plutôt que sur le disque.
        # Sans cela, séparer les essais des sources casserait le graphe, alors
        # que c'est précisément lui qui doit garder leur trace.
        if ":" in chemin:
            branche, _, interne = chemin.partition(":")
            vu = subprocess.run(["git", "-C", R, "cat-file", "-e", f"{branche}:{interne}"],
                                capture_output=True)
            if vu.returncode:
                err.append(f"référence {rid} : absente de {branche} — {interne}")
        elif not (R / chemin).exists():
            err.append(f"référence {rid} : chemin absent {chemin}")
    for eid, e in essais.items():
        n = N.get(e["noeud"])
        if n is None or e["branche"] not in {b["id"] for b in n["branches"]}:
            err.append(f"essai {eid} (ligne {e['_ligne']}) : noeud ou branche inconnus")
    return err + entree.valider(arbre, essais)


def rendu(arbre, essais):
    N = arbre["noeuds"]
    out = ["# Arbre de décision de l'atelier", "",
           "Fichier fabriqué par `python3 outils/arbre.py` à partir de `atelier/arbre.json`. Ne pas le modifier à la main.", "",
           "Légende : ✔ choisie · ? candidate · … à essayer · ✘ échouée · ⛔ interdite", "", "## Règles", ""]
    out[-2:] = ["## Reprendre le travail", ""]
    for nid, n in N.items():
        if "reprise" in n:
            out.append(f"- `python3 outils/arbre.py --ouvrir {nid}` · {n['reprise']['action']}")
    out += ["", "## Branches Git", ""]
    for name, note in arbre["branches_git"].items():
        out.append(f"- `{name}` · {note}")
    out += ["", "## Essais à écarter", ""]
    for name, note in arbre["impasses"].items():
        out.append(f"- `{name}` · {note}")
    out += ["", "## Règles", ""]
    for k, v in arbre["regles"].items():
        out.append(f"- **{k.replace('_', ' ')}** : {v}")
    out += ["", "## Vue d'ensemble", "", "```"]

    def plan(nid, prof, vus):
        # une ligne par noeud ; les branches qui mènent plus loin en dessous
        if nid in vus:
            return
        vus.add(nid)
        n = N[nid]
        out.append(f"{'    ' * prof}{nid}{'  [OUVERT]' if n['etat'] == 'ouvert' else ''}")
        for b in n["branches"]:
            fleche = f" -> {b['suite']}" if "suite" in b else ""
            out.append(f"{'    ' * prof}  {SIGNES[b['statut']]} {b['id']}{fleche}")
        for b in n["branches"]:
            if "suite" in b:
                plan(b["suite"], prof + 1, vus)

    vus = set()
    for nid in N:
        if N[nid]["parent"] is None:
            plan(nid, 0, vus)
    for nid in N:
        plan(nid, 0, vus)
    out += ["```", "", "## Noeuds", ""]

    def noeud(nid, prof, vus):
        if nid in vus:
            return
        vus.add(nid)
        n = N[nid]
        etat = "**OUVERT**" if n["etat"] == "ouvert" else "tranché"
        # titres tous au même niveau : un arbre profond reste lisible
        out.append(f"### {nid} : {n['question']} ({etat})")
        out.append("")
        if n["parent"]:
            out.append(f"Vient de : `{n['parent']}`")
            out.append("")
        if "attend" in n:
            out.append(f"> Attend : {n['attend']}")
            out.append("")
        for b in n["branches"]:
            l = f"- {SIGNES[b['statut']]} **{b['nom']}**"
            if b.get("operateurs"):
                l += f" — opérateurs : {', '.join(b['operateurs'])}"
            if b.get("controles"):
                l += f" — contrôles : {', '.join(b['controles'])}"
            out.append(l)
            for k in ("note", "raison"):
                if k in b:
                    out.append(f"  - {'Pourquoi échouée' if k == 'raison' else 'Note'} : {b[k]}")
            if b.get("essais"):
                r = [f"{e} ({essais[e]['resultat']})" for e in b["essais"]]
                out.append(f"  - Essais : {', '.join(r)}")
        out.append("")
        for b in n["branches"]:
            if "suite" in b:
                noeud(b["suite"], prof + 1, vus)

    vus = set()
    for nid, n in N.items():
        if n["parent"] is None:
            noeud(nid, 0, vus)
    for nid in N:
        noeud(nid, 0, vus)  # noeuds atteints par un autre chemin (retopologie)

    for titre, cle in (("Opérateurs", "operateurs"), ("Contrôles", "controles")):
        out += [f"## {titre}", "", "| Nom | Ce qu'il fait | État |", "|---|---|---|"]
        for k, v in arbre[cle].items():
            extra = "".join(f" {v[x]}" for x in ("licence",) if x in v)
            out.append(f"| {k} | {v['fait']}{extra} | {v['etat']} |")
        out.append("")
    out += ["## Journal des essais", "", "| Essai | Branche | Résultat | Avis de Louis | Leçon |", "|---|---|---|---|---|"]
    for e in essais.values():
        out.append(f"| {e['id']} | {e['noeud']}/{e['branche']} | {e['resultat']} | {e['avis_louis']} | {e['lecon']} |")
    return "\n".join(out) + "\n"


def main():
    arbre, essais = charger()
    err = verifier(arbre, essais)
    for e in err:
        print("ERREUR", e)
    if "--ouvrir" in sys.argv and not err:
        sys.exit(entree.ouvrir(arbre, essais, sys.argv[1:]))
    if "--ouverts" in sys.argv and not err:
        for nid, n in arbre["noeuds"].items():
            if n["etat"] == "ouvert":
                print(f"{nid} : {n.get('attend', '(à explorer)')}")
        return
    if err:
        sys.exit(1)
    if "--verifier" in sys.argv:
        print("arbre correct :", len(arbre["noeuds"]), "noeuds,", len(essais), "essais")
        return
    (A / "ARBRE.md").write_text(rendu(arbre, essais), "utf-8")
    print("atelier/ARBRE.md écrit")


if __name__ == "__main__":
    main()

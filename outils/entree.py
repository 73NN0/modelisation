"""Lecture ciblée du graphe et vérification des fichiers demandés au premier plan."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from collections import Counter
import vues

R = Path(__file__).resolve().parents[1]
SIGNATURE = b"version https://git-lfs.github.com/spec/v1"


def index_lfs():
    """Manifeste du véritable index, y compris si git-lfs n'est pas installé."""
    def git(*args, data=None):
        return subprocess.run(["git", "-C", str(R), *args], input=data,
                              capture_output=True, check=True).stdout

    paths = git("ls-files", "-z")
    attrs = git("check-attr", "--cached", "-z", "--stdin", "filter", data=paths)
    it = iter(attrs.split(b"\0"))
    names = [name for name, _, value in zip(it, it, it) if value == b"lfs"]
    if not names:
        return {}
    if any(b"\n" in name for name in names):
        raise ValueError("Nom de fichier LFS multiligne non pris en charge")
    # Une seule lecture pour tous les identifiants. Refuser les vrais binaires
    # non filtrés avant d'essayer d'en charger le contenu en mémoire.
    req = b"".join(b":" + n + b"\n" for n in names)
    sizes = git("cat-file", "--batch-check=%(objectsize)", data=req).splitlines()
    if any(not s.isdigit() or int(s) > 1024 for s in sizes):
        raise ValueError("Pointeur LFS absent ou invalide dans l’index")
    raw = git("cat-file", "--batch", data=req)
    pointers = {}
    for name in names:
        header, _, raw = raw.partition(b"\n")
        size = int(header.split()[-1])
        blob, raw = raw[:size], raw[size+1:]
        pointers[name.decode()] = blob
    return pointers


def etat(p, ptr):
    if not p.is_file():
        return "absent"
    if not p.stat().st_size:
        return "vide"
    with p.open("rb") as f:
        if f.read(len(SIGNATURE)) == SIGNATURE:
            return "pointeur LFS"
        if ptr is None:
            return "présent"
        if not ptr.startswith(SIGNATURE):
            return "index LFS invalide"
        spec = dict(x.split(b" ", 1) for x in ptr.splitlines() if b" " in x)
        if str(p.stat().st_size).encode() != spec.get(b"size"):
            return "taille différente de l’index"
        f.seek(0)
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
        if b"sha256:" + h.hexdigest().encode() != spec.get(b"oid"):
            return "contenu différent de l’index"
    return "LFS vérifié"


def chemin(nodes, n):
    path = []
    while n is not None:
        if n in path:
            raise ValueError("Cycle dans les parents de " + n)
        path.append(n)
        n = nodes[n]["parent"]
    return path[::-1]


def valider(a, es):
    errors = []
    for nid, n in a["noeuds"].items():
        try:
            chemin(a["noeuds"], nid)
        except (ValueError, KeyError) as err:
            errors.append(str(err))
        f = n.get("reprise")
        if not f:
            continue
        if f["branche"] not in [b["id"] for b in n["branches"]
                                if b["statut"] not in ("echouee", "interdite")]:
            errors.append(nid + " reprend une voie absente ou abandonnée")
        for key in ["base", "variante"]:
            if key not in f:
                continue
            eid = f[key]
            if (es.get(eid, {}).get("noeud") != nid or eid in a["impasses"]
                    or es.get(eid, {}).get("branche") != f["branche"]
                    or es.get(eid, {}).get("resultat") == "echec"):
                errors.append(nid + " reprend un essai absent ou écarté " + eid)
        for ref in f["ouvrir"]:
            if ref not in a["references"]:
                errors.append("Source inconnue " + ref)
    for eid, note in a["impasses"].items():
        if eid not in es or not note.strip():
            errors.append("Impasse invalide " + eid)
    return errors


def fiche(a, es, node, angle, pointers):
    nodes = a["noeuds"]
    n = nodes[node]
    f = n.get("reprise", {})
    branches = []
    for b in n["branches"]:
        js = [es[i] for i in b.get("essais", [])]
        branches.append(dict(id=b["id"], statut=b["statut"], raison=b.get("raison"),
                             suite=b.get("suite"), bilan=dict(Counter(j["resultat"] for j in js)),
                             ecartes=[j["id"] for j in js if j["id"] in a["impasses"]],
                             derniere_lecon=js[-1]["lecon"] if js else None,
                             sources={k:a["references"][k] for k in b.get("sources", [])},
                             controles={k:a["controles"][k] for k in b.get("controles", [])}))
    paths = {a["references"][k]:role for k,role in f.get("ouvrir", {}).items()}
    catalogue = vues.lignes()
    for path in f.get("vues", []):
        row = next((r for r in catalogue if fnmatch.fnmatch(path, r[0])), None)
        if row is None:
            raise ValueError("Vue hors catalogue " + path)
        if not angle or angle in vues.angles(row[2]):
            paths[path] = row[3] + " · " + row[2]
    items = [{"fichier": p, "role": label, "etat": etat(R/p, pointers.get(p))}
             for p,label in paths.items()]
    return dict(noeud=node, chemin=chemin(nodes,node), question=n["question"],
                etat=n["etat"], reprise={k:v for k,v in f.items() if k not in ("ouvrir","vues")},
                fichiers=items, branches=branches, branches_git=a["branches_git"],
                impasses={k:v for k,v in a["impasses"].items() if es[k]["noeud"]==node})


def ouvrir(a, es, args):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ouvrir", required=True, choices=list(a["noeuds"])+["tout"])
    p.add_argument("--angle", choices=vues.ANGLES)
    p.add_argument("--json", action="store_true")
    opts = p.parse_args(args)
    try:
        index = index_lfs()
        if opts.ouvrir == "tout":
            data = dict(fichiers=[dict(fichier=name,role="LFS",etat=etat(R/name,ptr))
                                  for name,ptr in index.items()])
        else:
            data = fiche(a,es,opts.ouvrir,opts.angle,index)
    except (OSError,ValueError,subprocess.CalledProcessError) as err:
        print("Lecture impossible",err,file=sys.stderr)
        return 2
    try:
        client = subprocess.run(["git","lfs","version"],capture_output=True).returncode == 0
    except OSError:
        client = False
    bad = [i for i in data["fichiers"] if i["etat"] not in ("LFS vérifié","présent")]
    data.update(git_lfs=client, fichiers_invalides=len(bad))
    if opts.json:
        print(json.dumps(data,ensure_ascii=False,indent=2))
    else:
        if "chemin" in data:
            print(" → ".join(data["chemin"]))
            print(data["question"],data["etat"])
            for k,v in data["reprise"].items():
                print(k, "·", v)
            for k,v in data["impasses"].items():
                print("Écarter", k, "·", v)
            for b in data["branches"]:
                if b["raison"]:
                    print("Écarter",b["id"],"·",b["raison"])
                if b["id"]==data["reprise"].get("branche"):
                    print("Journal",b["bilan"],"· dont",len(b["ecartes"]),"écartés")
                    for name,ctrl in b["controles"].items():
                        print("Contrôle",name,"·",ctrl["etat"])
        print("Git LFS", "installé" if client else "introuvable", "·",
              len(data["fichiers"]), "fichiers examinés ·",len(bad),"anomalies")
        for i in bad if opts.ouvrir=="tout" else data["fichiers"]:
            print(i["etat"],"·",i["fichier"],"·",i["role"])
        if bad:
            print("Vérifier git status. Pour les pointeurs, utiliser git lfs pull.")
    return 2 if bad or not client else 0

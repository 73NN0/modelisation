#!/usr/bin/env python3
"""Mesure un .glb, sans dépendance : objets, triangles, pièces, défauts, clés.

    python3 outils/mesurer_glb.py modele/mira.glb

Sert aussi à git diff (voir .gitattributes). Le fichier est lu, jamais modifié.
Les sommets sont comptés tels que le fichier les range : un sommet dédoublé pour sa
couleur ou sa normale compte deux fois. On les ressoude donc par position exacte
avant de chercher les pièces et les bords ouverts.
"""
import json
import struct
import sys

LIRE = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}


def ouvrir(chemin):
    d = open(chemin, "rb").read()
    if d[:4] != b"glTF":
        sys.exit(f"{chemin} : ce n'est pas un .glb")
    n = struct.unpack_from("<I", d, 12)[0]
    return json.loads(d[20:20 + n]), d[28 + n:]


def valeurs(j, b, i):
    a = j["accessors"][i]
    if "bufferView" not in a or "sparse" in a:
        sys.exit("format de données non pris en charge")
    v = j["bufferViews"][a["bufferView"]]
    k = {"SCALAR": 1, "VEC3": 3}[a["type"]]
    f = "<" + str(k) + LIRE[a["componentType"]]
    pas = v.get("byteStride") or struct.calcsize(f)
    o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    return [struct.unpack_from(f, b, o + pas * n) for n in range(a["count"])]


def racine(p, x):
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    return x


def nul(a, b, c):
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    return u[1] * v[2] == u[2] * v[1] and u[2] * v[0] == u[0] * v[2] and u[0] * v[1] == u[1] * v[0]


def mesurer(j, b, m):
    pos, tri, bruts, plats = {}, [], 0, 0
    for p in m["primitives"]:
        v = valeurs(j, b, p["attributes"]["POSITION"])
        bruts += len(v)
        s = [pos.setdefault(q, len(pos)) for q in v]
        x = [q[0] for q in valeurs(j, b, p["indices"])]
        for i in range(0, len(x), 3):
            q = x[i:i + 3]
            tri.append([s[k] for k in q])
            plats += nul(*[v[k] for k in q])
    aretes, parent = {}, list(range(len(pos)))
    for t in tri:
        for x, y in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            if x == y:
                continue
            e = (min(x, y), max(x, y))
            aretes[e] = aretes.get(e, 0) + 1
            parent[racine(parent, x)] = racine(parent, y)
    return (bruts, len(tri), len({racine(parent, t[0]) for t in tri}),
            sum(n == 1 for n in aretes.values()), sum(n > 2 for n in aretes.values()), plats)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    j, b = ouvrir(sys.argv[1])
    print(f"{'objet':<22}{'sommets':>9}{'triangles':>11}{'pièces':>8}{'bords':>7}{'>2':>5}{'plats':>7}  clés")
    total = 0
    noms = {n["mesh"]: n.get("name", "?") for n in j["nodes"] if "mesh" in n}
    for i, nom in sorted(noms.items(), key=lambda x: x[1]):
        m = j["meshes"][i]
        r = mesurer(j, b, m)
        total += r[1]
        print(f"{nom[:21]:<22}{r[0]:>9}{r[1]:>11}{r[2]:>8}{r[3]:>7}{r[4]:>5}{r[5]:>7}  "
              + " ".join(m.get("extras", {}).get("targetNames", [])))
    print(f"TOTAL {total} triangles, squelette : {'oui' if j.get('skins') else 'non'}")
    print("bords = arêtes d'un seul triangle ; >2 = arêtes de plus de deux triangles ; plats = aire nulle")


main()

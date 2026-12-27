"""Tester sans écrire dans le dépôt. Lancer python3 outils/test_entree.py."""
import copy
import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import arbre
import entree


class Reprise(unittest.TestCase):
    def test_octets(self):
        data = b"contenu"
        digest = hashlib.sha256(data).hexdigest()
        ptr = entree.SIGNATURE + f"\noid sha256:{digest}\nsize 7\n".encode()
        with TemporaryDirectory() as d:
            p = Path(d) / "media"
            self.assertEqual(entree.etat(p, ptr), "absent")
            for v, state in [(ptr, "pointeur LFS"), (data, "LFS vérifié"),
                             (b"contenU", "contenu différent de l’index"),
                             (b"abc", "taille différente de l’index"), (b"", "vide")]:
                p.write_bytes(v)
                self.assertEqual(entree.etat(p, ptr), state)

    def test_graphe(self):
        a, es = arbre.charger()
        self.assertFalse(arbre.verifier(a, es))
        for key, bad in [("base", "cheveux-calotte-17"), ("branche", "coque")]:
            x = copy.deepcopy(a)
            x["noeuds"]["cheveux"]["reprise"][key] = bad
            self.assertTrue(entree.valider(x, es))
        a["noeuds"]["corps"]["parent"] = "cheveux"
        self.assertTrue(entree.valider(a, es))

    def test_dessus(self):
        a, es = arbre.charger()
        f = entree.fiche(a, es, "cheveux", "dessus", entree.index_lfs())
        names = [e["fichier"] for e in f["fichiers"]]
        self.assertIn("sources/essais/frange/F/vue5.png", names)
        self.assertNotIn("sources/essais/frange/F/vue6.png", names)
        self.assertIn("sources/astra/8-raie-dessus/raie-dessus-dessin.png", names)
        self.assertEqual(sum(sum(b["bilan"].values()) for b in f["branches"]),
                         sum(e["noeud"] == "cheveux" for e in es.values()))


if __name__ == "__main__":
    unittest.main()

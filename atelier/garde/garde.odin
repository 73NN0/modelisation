package garde

// Le garde : des contrôles de géométrie qui ÉCHOUENT quand on se trompe.
//
//     garde --largeurs <guides.json> <sortie.obj> [--section N] [--sauf nom,nom]
//
// POURQUOI IL EXISTE. Le dépôt sait nommer ses erreurs, il ne sait pas les
// détecter. La coque est classée échouée depuis le 24 décembre, la règle est
// répétée dans AGENTS.md et DECISIONS.md — et le 27 décembre un essai a quand
// même produit une coque, sous un autre nom.
//
// Ce qui tient dans ce dépôt, ce sont les outils qui refusent : indexer.py
// refuse un fichier sans description, arbre.py un essai orphelin, vues.py une
// image hors catalogue. Rien n'existait pour la géométrie.
//
// LE PREMIER CONTRÔLE, ET POURQUOI CELUI-LÀ. Astra a trouvé le 27 décembre que
// cheveux_blender.py donnait le MÊME objet de profil à toutes les courbes, et
// que chaque mèche en réécrivait l'échelle : les 43 mèches sortaient à 39,27 mm
// quand les guides en demandaient de 8,8 à 74. Tous les réglages de largeur de
// l'essai 17 étaient donc sans effet, et les conclusions qu'on en a tirées
// reposaient sur une mesure faussée.
//
// Un contrôle qui compare la largeur DEMANDÉE à la largeur PRODUITE l'aurait vu
// avant qu'une seule image soit rendue. C'est celui-ci.
//
// LA RÈGLE DE RECETTE, donnée par Astra : « commencer par montrer qu'un test
// reconnaît un défaut et laisse passer un témoin sain ». Un contrôle qui ne
// refuse jamais rien, ou qui refuse tout, ne vaut rien. Voir atelier/garde/
// RECETTE.md pour les quatre cas.
//
// Les seuils vivent dans atelier/INTERDITS.tsv, jamais dans ce code : règle
// `verrouillage` de atelier/arbre.json, « les contrôles, leurs seuils et les
// zones excusées vivent dans des fichiers que l'agent ne modifie pas ».

import "core:fmt"
import "core:math"
import "core:os"
import "core:strconv"
import "core:strings"

Resultat :: struct {
	nom:      string,
	demandee: f64, // largeur maximale voulue par le guide, en mm
	produite: f64, // largeur maximale réellement dans l'OBJ, en mm
	ecart:    f64,
}

// Largeur maximale d'un ruban dans l'OBJ.
//
// Les sommets arrivent anneau par anneau, `section` points par anneau. Deux
// points diamétralement opposés d'un anneau sont séparés de section/2 dans la
// liste : leur distance donne la largeur à cette station. On prend le maximum.
//
// La queue de cheval a un autre profil (rond, 14 points) : on l'exclut avec
// --sauf plutôt que de deviner, parce qu'une mauvaise taille de section donne
// une mesure fausse sans rien signaler.
largeur_produite :: proc(p: Piece, section: int) -> (f64, bool) {
	n := len(p.sommets)
	if section < 4 || n < section || n % section != 0 {
		return 0, false
	}
	demi := section / 2
	maxi := 0.0
	for base := 0; base < n; base += section {
		for i in 0 ..< demi {
			a := p.sommets[base + i]
			b := p.sommets[base + i + demi]
			d := math.sqrt(
				(a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y) + (a.z - b.z) * (a.z - b.z),
			)
			if d > maxi {
				maxi = d
			}
		}
	}
	return maxi * 1000, true // les OBJ sont en mètres, on rend des millimètres
}

controle_largeurs :: proc(
	chemin_guides, chemin_obj: string,
	section: int,
	sauf: []string,
	seuil_mm: f64,
) -> int {
	guides, ok_g := lire_guides(chemin_guides)
	if !ok_g {
		fmt.eprintfln("guides illisibles : %s", chemin_guides)
		return 2
	}
	pieces, ok_o := lire_obj(chemin_obj)
	if !ok_o {
		fmt.eprintfln("OBJ illisible : %s", chemin_obj)
		return 2
	}

	resultats := make([dynamic]Resultat)
	ignorees := make([dynamic]string)
	boucle: for p in pieces {
		for s in sauf {
			if s == p.nom {
				continue boucle
			}
		}
		g, connue := guides[p.nom]
		if !connue || len(g.demi_largeurs) == 0 {
			append(&ignorees, p.nom)
			continue
		}
		produite, mesurable := largeur_produite(p, section)
		if !mesurable {
			fmt.printfln(
				"  %-12s NON MESURABLE : %d sommets, pas un multiple de %d",
				p.nom,
				len(p.sommets),
				section,
			)
			append(&ignorees, p.nom)
			continue
		}
		demandee := 0.0
		for w in g.demi_largeurs {
			if w > demandee {
				demandee = w
			}
		}
		demandee *= 2000 // demi-largeur en mètres -> largeur en millimètres
		append(
			&resultats,
			Resultat {
				nom = p.nom,
				demandee = demandee,
				produite = produite,
				ecart = abs(produite - demandee),
			},
		)
	}

	if len(resultats) == 0 {
		fmt.eprintfln("aucune pièce mesurable : le contrôle ne prouve rien")
		return 2
	}

	pire := resultats[0]
	for r in resultats {
		if r.ecart > pire.ecart {
			pire = r
		}
	}
	fautives := 0
	for r in resultats {
		if r.ecart > seuil_mm {
			fautives += 1
			if fautives <= 6 {
				fmt.printfln(
					"  %-12s demandé %7.2f mm   produit %7.2f mm   écart %7.2f mm",
					r.nom,
					r.demandee,
					r.produite,
					r.ecart,
				)
			}
		}
	}
	if fautives > 6 {
		fmt.printfln("  … et %d autres", fautives - 6)
	}
	if len(ignorees) > 0 {
		fmt.printfln("  %d pièce(s) non mesurée(s) : %s", len(ignorees), strings.join(ignorees[:], " "))
	}
	fmt.printfln(
		"largeurs : %d pièces mesurées, %d hors seuil (%.3f mm), écart maximal %.3f mm sur %s",
		len(resultats),
		fautives,
		seuil_mm,
		pire.ecart,
		pire.nom,
	)
	return fautives > 0 ? 1 : 0
}

main :: proc() {
	args := os.args[1:]
	if len(args) < 3 || args[0] != "--largeurs" {
		fmt.eprintln("garde --largeurs <guides.json> <sortie.obj> [--section N] [--sauf a,b]")
		os.exit(2)
	}
	section := 16 // le croissant de cheveux_blender.py
	sauf: []string = {"Queue"} // autre profil : mesurée à part ou pas du tout
	seuil := lire_seuil("largeur_produite_mm", 0.05)

	i := 3
	for i < len(args) {
		switch args[i] {
		case "--section":
			if i + 1 < len(args) {
				section, _ = strconv.parse_int(args[i + 1])
				i += 1
			}
		case "--sauf":
			if i + 1 < len(args) {
				sauf = strings.split(args[i + 1], ",")
				i += 1
			}
		}
		i += 1
	}
	os.exit(controle_largeurs(args[1], args[2], section, sauf, seuil))
}

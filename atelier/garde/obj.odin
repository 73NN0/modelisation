package garde

// Lecture d'un OBJ et d'un fichier de guides JSON. Rien d'autre : ce fichier ne
// juge pas, il ne fait que lire.

import "core:encoding/json"
import "core:os"
import "core:strconv"
import "core:strings"

Piece :: struct {
	nom:     string,
	sommets: [dynamic][3]f64,
}

Guide :: struct {
	nom:             string,
	demi_largeurs:   []f64,
	demi_epaisseurs: []f64,
}

// Les pièces d'un OBJ, dans l'ordre où elles apparaissent. Une pièce commence à
// une ligne « o <nom> ». Les sommets sont globaux dans un OBJ, mais on les
// attribue à la pièce courante : c'est ce qui nous intéresse ici.
lire_obj :: proc(chemin: string) -> ([dynamic]Piece, bool) {
	brut, errf := os.read_entire_file_from_path(chemin, context.allocator)
	if errf != nil {
		return nil, false
	}
	defer delete(brut)
	texte := string(brut)

	pieces := make([dynamic]Piece)
	courante := -1
	for ligne in strings.split_lines_iterator(&texte) {
		if strings.has_prefix(ligne, "o ") {
			nom := strings.clone(strings.trim_space(ligne[2:]))
			append(&pieces, Piece{nom = nom, sommets = make([dynamic][3]f64)})
			courante = len(pieces) - 1
		} else if strings.has_prefix(ligne, "v ") {
			if courante < 0 {
				append(&pieces, Piece{nom = strings.clone("sans_nom"), sommets = make([dynamic][3]f64)})
				courante = 0
			}
			champs := strings.fields(ligne[2:])
			defer delete(champs)
			if len(champs) < 3 {
				continue
			}
			p: [3]f64
			for i in 0 ..< 3 {
				p[i], _ = strconv.parse_f64(champs[i])
			}
			append(&pieces[courante].sommets, p)
		}
	}
	return pieces, true
}

// Les guides, écrits par `cheveux_coiffure.py --guides`. On n'en lit que les
// largeurs : c'est ce que le contrôle compare.
lire_guides :: proc(chemin: string) -> (map[string]Guide, bool) {
	brut, errf := os.read_entire_file_from_path(chemin, context.allocator)
	if errf != nil {
		return nil, false
	}
	defer delete(brut)

	racine, err := json.parse(brut)
	if err != .None {
		return nil, false
	}
	defer json.destroy_value(racine)

	obj, est_obj := racine.(json.Object)
	if !est_obj {
		return nil, false
	}
	meches, a_meches := obj["meches"]
	if !a_meches {
		return nil, false
	}
	table := make(map[string]Guide)
	for nom, valeur in meches.(json.Object) {
		m, est := valeur.(json.Object)
		if !est {
			continue
		}
		g := Guide{nom = strings.clone(nom)}
		if tab, a := m["demi_largeurs"]; a {
			arr := tab.(json.Array)
			g.demi_largeurs = make([]f64, len(arr))
			for v, i in arr {
				g.demi_largeurs[i] = v.(json.Float)
			}
		}
		if tab, a := m["demi_epaisseurs"]; a {
			arr := tab.(json.Array)
			g.demi_epaisseurs = make([]f64, len(arr))
			for v, i in arr {
				g.demi_epaisseurs[i] = v.(json.Float)
			}
		}
		table[g.nom] = g
	}
	return table, true
}

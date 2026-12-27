package garde

// Les seuils ne sont PAS dans le code. Règle `verrouillage` de
// atelier/arbre.json : « les contrôles, leurs seuils et les zones excusées
// vivent dans des fichiers que l'agent ne modifie pas. Toute exception passe
// par atelier/ARBITRAGES.md, rempli par Louis. »
//
// Un agent peut écrire un contrôle. Il ne décide pas de ce qui est acceptable.

import "core:os"
import "core:strconv"
import "core:strings"

CHEMIN_SEUILS :: "atelier/INTERDITS.tsv"

// Cherche un seuil par son nom dans INTERDITS.tsv. Format : nom TAB valeur TAB
// commentaire. Rend `defaut` si le fichier ou la ligne manque — le contrôle
// tourne alors quand même, et le dit.
lire_seuil :: proc(nom: string, defaut: f64) -> f64 {
	brut, errf := os.read_entire_file_from_path(CHEMIN_SEUILS, context.allocator)
	if errf != nil {
		return defaut
	}
	defer delete(brut)
	texte := string(brut)
	for ligne in strings.split_lines_iterator(&texte) {
		if len(ligne) == 0 || ligne[0] == '#' {
			continue
		}
		champs := strings.split(ligne, "\t")
		defer delete(champs)
		if len(champs) >= 2 && strings.trim_space(champs[0]) == nom {
			v, bon := strconv.parse_f64(strings.trim_space(champs[1]))
			if bon {
				return v
			}
		}
	}
	return defaut
}

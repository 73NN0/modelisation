#!/bin/sh
# Refait les deux PDF de syntheses/. Demande pandoc et google-chrome (ou chromium).
set -eu
cd "$(dirname "$0")/.."
G=.claude/skills/modelisation-personnage-3d/references
CHROME=$(command -v google-chrome || command -v chromium || command -v google-chrome-stable)

pdf() { # source sortie
	d=$(dirname "$1")
	pandoc "$1" -f markdown-tex_math_dollars+lists_without_preceding_blankline -s \
		--embed-resources --resource-path="$d" -c outils/pdf.css \
		--metadata pagetitle="$2" --metadata lang=fr -o "$tmp/p.html"
	# CHROME_FLAGS : options en plus si besoin, vide d'habitude
	"$CHROME" ${CHROME_FLAGS:-} --headless --disable-gpu --no-pdf-header-footer \
		--print-to-pdf="syntheses/$2.pdf" "file://$tmp/p.html" 2>/dev/null
}

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
pdf "$G/guide.md" Guide-modelisation
pdf syntheses/Mira-reference.md Mira-reference

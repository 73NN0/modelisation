"""Assembler les rendus Blender A et B à échelle identique avec Inkscape."""

from pathlib import Path
from argparse import ArgumentParser
import subprocess
from tempfile import TemporaryDirectory

args = ArgumentParser(description=__doc__)
args.add_argument("a", type=Path)
args.add_argument("b", type=Path)
args.add_argument("sortie", type=Path)
p = args.parse_args()
w, h = 1800, 1994
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}">'
]
dark, cream, mint = "#103835", "#fcf8ed", "#b4f1d9"


def rect(x, y, b, h, c):
    svg.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="{c}"/>')


def title(x, y, s, size=28, c=dark, bold=False, font="Inter", align="start"):
    svg.append(
        f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="{font}" font-size="{size}" fill="{c}" font-weight="{700 if bold else 400}">{s}</text>'
    )


def view(d, name, x, y, width=420, height=420, left=0, top=0, span=1):
    tag = "v" + str(len(svg))
    uri = (d / (name + ".png")).resolve(strict=True).as_uri()
    z = width / span
    svg.append(
        f'<clipPath id="{tag}"><rect x="{x}" y="{y}" width="{width}" height="{height}"/></clipPath><g clip-path="url(#{tag})"><image x="{x-left*z}" y="{y-top*z}" width="{z}" height="{z}" xlink:href="{uri}"/></g>'
    )


rect(0, 0, w, h, cream)
rect(0, 0, w, 140, dark)
title(48, 90, "Mira   /   La naissance de la frange", 62, cream, False, "DejaVu Serif")
title(w - 50, 60, "V21     •     ÉTUDE B", 27, mint, True, align="end")
title(w - 50, 105, "27 DÉCEMBRE 2026", 23, cream, align="end")
for j, (d, label, line) in enumerate(
    [
        (p.a, "A    Trois départs en pointe", "Les mèches se soulèvent dès la racine."),
        (
            p.b,
            "B    Trois pans et deux mèches dessous",
            "Les racines s’aplatissent. Un jour subsiste entre les pans.",
        ),
    ]
):
    x = 44 + j * 868
    rect(x, 175, 844, 75, ["#e7eae3", "#bdeedd"][j])
    title(x + 22, 224, label, 34, dark, True)
    view(d, "test3", x, 254, 844, 525, 0.101, 0.099, 0.49)
    title(x + 20, 815, line, 27)
    for k, (name, angle) in enumerate(
        [
            ("test5", "Dessus"),
            ("test2", "Trois quarts"),
            ("vue1", "Face"),
            ("vue3", "Profil"),
        ]
    ):
        y = 854 + 507 * (k // 2)
        u = x + (k % 2) * 424
        rect(u, y, 420, 59, "#e7ede6" if j == 0 else "#d3f0e5")
        title(u + 18, y + 40, angle, 27, dark, True)
        view(d, name, u, y + 62)
rect(0, 1874, w, 120, dark)
title(
    48,
    1923,
    "Au-dessus, la frange est isolée sur la même tête. En bas, elle rejoint le carré de l’essai 12.",
    31,
    cream,
)
title(
    48,
    1968,
    "Les mèches de dessous réduisent le vide devant le front. Le raccord des racines à la raie reste à travailler.",
    26,
    mint,
)
svg.append("</svg>")
with TemporaryDirectory() as tmp:
    doc = Path(tmp) / "planche.svg"
    doc.write_text("".join(svg), encoding="utf-8")
    subprocess.run(["inkscape", str(doc), "-o", str(p.sortie.resolve())], check=True)

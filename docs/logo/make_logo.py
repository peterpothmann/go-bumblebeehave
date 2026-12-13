"""Draws the go-Bumble-BEEHAVE logo as SVG, for dark backgrounds (go-bumblebeehave-logo-dark.svg).

The logo is the word mark only, set in Go Bold: "go-" in Go blue, the model name Bumble-BEEHAVE in honey.
(An icon with nest, foraging range, flower patches and a bumblebee was drawn up to commit 8bff9eb.)

Usage:  python make_logo.py [--font path/to/Go-Bold.ttf]
Needs:  fontTools (pip install fonttools). Without --font, Go-Bold.ttf is taken from the Go module cache
        (module golang.org/x/image).
"""

import argparse
import glob
import math
import os
import subprocess

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))

GO_BLUE = "#00ADD8"  # Go brand colour
HONEY = "#F5B72A"

SIZE = 120  # font size
MARGIN = 20


def find_font():
    gomodcache = subprocess.run(["go", "env", "GOMODCACHE"], capture_output=True, text=True, check=True).stdout.strip()
    hits = sorted(glob.glob(os.path.join(gomodcache, "golang.org", "x", "image@*", "font", "gofont", "ttfs", "Go-Bold.ttf")))
    if not hits:
        raise SystemExit("Go-Bold.ttf not found in the Go module cache, pass --font")
    return hits[-1]


def word_mark(font, text, x, baseline, size, colours):
    """Returns SVG paths for text and the end x. colours: one colour per character."""
    s = size / font["head"].unitsPerEm
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    out = []
    for ch, col in zip(text, colours):
        name = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        out.append(f'<path transform="translate({x:.2f},{baseline:.2f}) scale({s:.5f},{-s:.5f})" '
                   f'd="{pen.getCommands()}" fill="{col}"/>')
        x += font["hmtx"][name][0] * s
    return "\n  ".join(out), x


def logo(font):
    # Height: ascender above and descender below the baseline (the "g" reaches below it), plus the margins.
    s = SIZE / font["head"].unitsPerEm
    ascent, descent = font["hhea"].ascent * s, -font["hhea"].descent * s
    baseline = MARGIN + ascent
    height = math.ceil(baseline + descent + MARGIN)
    text, end = word_mark(font, "go-Bumble-BEEHAVE", MARGIN, baseline, SIZE, [GO_BLUE] * 3 + [HONEY] * 14)
    width = math.ceil(end + MARGIN)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <title>go-Bumble-BEEHAVE</title>
  {text}
</svg>
'''


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--font", help="path to Go-Bold.ttf")
    args = ap.parse_args()
    font = TTFont(args.font or find_font())
    path = os.path.join(HERE, "go-bumblebeehave-logo-dark.svg")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(logo(font))
    print("wrote", path)


if __name__ == "__main__":
    main()

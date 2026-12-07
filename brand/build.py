"""Build the go-fast marks: the saucer disc and the banner.

The andrewoshei.com brand: Bone #F4F1EA, Ink #0E0D0B, Signal #D9531E,
Smoke #6B6862; Inter 800 for the wordmark, JetBrains Mono for the line
under it, both outlined to paths so that nothing needs the fonts.

    python3 -I brand/build.py <fonts-dir>

where <fonts-dir> holds Inter.woff2 and JetBrainsMono.woff2 (the brand's
packages/ui/fonts). Needs fontTools and brotli; the PNGs need rsvg-convert.
"""
import subprocess
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

BONE, INK, SIGNAL, SMOKE, SMOKE_ON_INK = "#F4F1EA", "#0E0D0B", "#D9531E", "#6B6862", "#A39F97"
TAGLINE = "The truth is out there. go-fast helps you find it."
HERE = Path(__file__).resolve().parent
PROFILE = HERE.parent / "profile"


def font(path: Path, weight: int) -> TTFont:
    f = TTFont(path)
    return instancer.instantiateVariableFont(f, {"wght": weight}) if "fvar" in f else f


def run(f: TTFont, text: str, size: float, tracking: float = 0.0) -> tuple[str, float]:
    """The outline of a line of text at the origin (baseline y=0), and its width."""
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    s = size / f["head"].unitsPerEm
    paths, x = [], 0.0
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        if pen.getCommands():
            paths.append(pen.getCommands())
        x += hmtx[g][0] * s + tracking * size
    return " ".join(paths), x - tracking * size


def disc(fill: str, cut: str) -> str:
    """The mark on a 64x64 canvas: a disc with a saucer cut out of it in one
    colour, tilted as it moves. The dome is a half-circle standing on the
    saucer's upper face."""
    cx, cy, rx, ry, r = 32, 39, 23, 5.8, 10.5
    base = cy - ry * 0.35
    return (f'<circle cx="32" cy="32" r="31" fill="{fill}"/>'
            f'<g transform="rotate(-12 {cx} {cy})" fill="{cut}">'
            f'<path d="M{cx - r:.2f} {base:.2f}A{r} {r} 0 0 1 {cx + r:.2f} {base:.2f}Z"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></g>')


def svg(body: str, viewbox: str, title: str = "go-fast") -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}"><title>{title}</title>{body}</svg>\n'


def banner(inter: TTFont, mono: TTFont, text: str, line: str) -> str:
    """The disc, then "go-fast", as the AO banner: the disc about the cap
    height of the wordmark; the line under it in mono."""
    size = 120
    word, word_w = run(inter, "go-fast", size, tracking=-0.04)
    cap = inter["OS/2"].sCapHeight * size / inter["head"].unitsPerEm
    d, gap, pad = cap * 1.05, 0.32 * size, 24
    # The line spans the lockup (disc to the end of the wordmark), at most 21px.
    _, unit_w = run(mono, TAGLINE, 1, tracking=0.02)
    tag, tag_w = run(mono, TAGLINE, min(21, (d + gap + word_w - 2) / unit_w), tracking=0.02)
    base = pad + size * 0.98
    tag_y = base + size * 0.56
    width = max(pad + d + gap + word_w, pad + 2 + tag_w) + pad
    height = tag_y + 14 + pad
    k = d / 62
    disc_y = base - cap - (d - cap) / 2
    body = (f'<g transform="translate({pad - k:.2f} {disc_y - k:.2f}) scale({k:.4f})">{disc(SIGNAL, BONE)}</g>'
            f'<path transform="translate({pad + d + gap:.2f} {base:.2f})" d="{word}" fill="{text}"/>'
            f'<path transform="translate({pad + 2:.2f} {tag_y:.2f})" d="{tag}" fill="{line}"/>')
    return svg(body, f"0 0 {width:.1f} {height:.1f}")


def png(src: Path, out: Path, size: int, background: str | None = None) -> None:
    args = ["rsvg-convert", "-w", str(size), "-h", str(size), str(src), "-o", str(out)]
    if background:
        args[1:1] = ["-b", background]
    subprocess.run(args, check=True)


def main() -> int:
    fonts = Path(sys.argv[1])
    inter = font(fonts / "Inter.woff2", 800)
    mono = font(fonts / "JetBrainsMono.woff2", 400)
    icons = {
        "gofast-icon.svg": disc(SIGNAL, BONE),       # primary
        "gofast-icon-ink.svg": disc(INK, BONE),      # one-colour uses
    }
    for name, body in icons.items():
        (HERE / name).write_text(svg(body, "0 0 64 64"))
    (PROFILE / "banner-light.svg").write_text(banner(inter, mono, INK, SMOKE))
    (PROFILE / "banner-dark.svg").write_text(banner(inter, mono, BONE, SMOKE_ON_INK))
    for n in (512, 256, 128, 64, 32, 16):
        png(HERE / "gofast-icon.svg", HERE / f"gofast-icon-{n}.png", n)
    # The organisation's avatar: the disc on a Bone square (GitHub rounds the corners).
    png(HERE / "gofast-icon.svg", HERE / "gofast-avatar-1024.png", 1024, BONE)
    print("built")
    return 0


if __name__ == "__main__":
    sys.exit(main())

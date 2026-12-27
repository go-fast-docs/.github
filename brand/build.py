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


def logo(inter: TTFont, text: str) -> str:
    """The banner without its line: the disc and "go-fast"."""
    size, pad = 120, 24
    word, word_w = run(inter, "go-fast", size, tracking=-0.04)
    cap = inter["OS/2"].sCapHeight * size / inter["head"].unitsPerEm
    d, gap = cap * 1.05, 0.32 * size
    k, base = d / 62, pad + d - (d - cap) / 2
    descent = 0.22 * size
    body = (f'<g transform="translate({pad - k:.2f} {pad - k:.2f}) scale({k:.4f})">{disc(SIGNAL, BONE)}</g>'
            f'<path transform="translate({pad + d + gap:.2f} {base:.2f})" d="{word}" fill="{text}"/>')
    return svg(body, f"0 0 {pad + d + gap + word_w + pad:.1f} {base + descent + pad:.1f}")


def badge(inter: TTFont, mono: TTFont, ground: str, text: str, line: str) -> str:
    """"built with", the disc and "go-fast" in a frame, 40 high, for a
    README or the foot of a page."""
    h, pad, d, size = 40, 14, 22, 20
    built, built_w = run(mono, "built with", 13)
    word, word_w = run(inter, "go-fast", size, tracking=-0.04)
    cap = inter["OS/2"].sCapHeight * size / inter["head"].unitsPerEm
    base = (h + cap) / 2
    x, k = pad + built_w + 10, d / 62
    w = x + d + 7 + word_w + pad
    body = (f'<rect x="0.5" y="0.5" width="{w - 1:.2f}" height="{h - 1}" rx="8" fill="{ground}" stroke="{line}" stroke-opacity="0.5"/>'
            f'<path transform="translate({pad} {base:.2f})" d="{built}" fill="{line}"/>'
            f'<g transform="translate({x - k:.2f} {(h - d) / 2 - k:.2f}) scale({k:.4f})">{disc(SIGNAL, BONE)}</g>'
            f'<path transform="translate({x + d + 7:.2f} {base:.2f})" d="{word}" fill="{text}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h}" viewBox="0 0 {w:.2f} {h}">'
            f'<title>built with go-fast</title>{body}</svg>\n')


def png(src: Path, out: Path, width: int, height: int | None = None) -> None:
    """The picture in this width; the height follows unless given."""
    subprocess.run(["rsvg-convert", "-w", str(width), *(["-h", str(height)] if height else []), str(src), "-o", str(out)],
                   check=True)


# What each repository reads, for its social preview card.
CARDS = {
    "go-fast": ["PDF · Office · OpenDocument · email", "HTML · XML · archives"],
    "go-fast-core": ["Core utilities · document model"],
    "go-fast-pdf": ["PDF · XPS · OpenXPS"],
    "go-fast-ooxml": ["Word · Excel · PowerPoint 2007+", "Visio"],
    "go-fast-msbin": ["Word · Excel · PowerPoint 97–2003", "Word 6/95 · Excel 5/95"],
    "go-fast-odf": ["OpenDocument text · spreadsheets", "presentations · drawings"],
    "go-fast-rtf": ["Rich Text Format"],
    "go-fast-html": ["HTML · Markdown · text · EPUB", "CSV · notebooks · JSON · YAML"],
    "go-fast-email": [".eml · .mbox · Outlook .msg", "TNEF · calendars · contacts"],
    "go-fast-xml": ["XML · Any schema"],
}


W, H, LEFT, D = 1280, 640, 112, 272
X = LEFT + D + 72
ROOM = W - X - LEFT


def card_size(inter: TTFont) -> float:
    """One size for every card's name: the largest, up to 112px, at which the
    longest fits."""
    return min(112, min(ROOM / run(inter, n, 1, tracking=-0.04)[1] for n in CARDS))


def card(inter: TTFont, mono: TTFont, name: str, lines: list[str], size: float) -> str:
    """A repository's social preview, 1280x640: the disc, the repository's
    name, what it reads, and the line, on Bone."""
    left, d, x, room = LEFT, D, X, ROOM
    word, _ = run(inter, name, size, tracking=-0.04)
    cap = inter["OS/2"].sCapHeight * size / inter["head"].unitsPerEm
    # What it reads, in mono, 34px (smaller only if a line would not fit).
    rs = min(34, room / max(run(mono, t, 1)[1] for t in lines))
    lead = rs * 1.45
    block = cap + 0.62 * size + lead * (len(lines) - 1) + rs * 0.75
    top = (H - 64 - block) / 2 + 8
    base = top + cap
    k = d / 62
    disc_y = (H - 64) / 2 - d / 2 + 8
    body = [f'<rect width="{W}" height="{H}" fill="{BONE}"/>',
            f'<g transform="translate({left - k:.2f} {disc_y - k:.2f}) scale({k:.4f})">{disc(SIGNAL, BONE)}</g>',
            f'<path transform="translate({x:.2f} {base:.2f})" d="{word}" fill="{INK}"/>']
    y = base + 0.62 * size + rs * 0.75
    for t in lines:
        path, _ = run(mono, t, rs)
        body.append(f'<path transform="translate({x + 2:.2f} {y:.2f})" d="{path}" fill="{INK}"/>')
        y += lead
    tag, tag_w = run(mono, TAGLINE, 22, tracking=0.02)
    body.append(f'<rect x="{left}" y="{H - 104}" width="{W - 2 * left}" height="1.5" fill="{SMOKE}" opacity="0.35"/>')
    body.append(f'<path transform="translate({left:.2f} {H - 58:.2f})" d="{tag}" fill="{SMOKE}"/>')
    site, site_w = run(mono, "github.com/go-fast-docs", 22)
    body.append(f'<path transform="translate({W - left - site_w:.2f} {H - 58:.2f})" d="{site}" fill="{SMOKE}"/>')
    return svg("".join(body), f"0 0 {W} {H}", title=name)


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
    # What others may show (TRADEMARKS.md in go-fast): copied to its brand/.
    (HERE / "gofast-logo-light.svg").write_text(logo(inter, INK))
    (HERE / "gofast-logo-dark.svg").write_text(logo(inter, BONE))
    (HERE / "built-with-gofast-light.svg").write_text(badge(inter, mono, BONE, INK, SMOKE))
    (HERE / "built-with-gofast-dark.svg").write_text(badge(inter, mono, INK, BONE, SMOKE_ON_INK))
    for name in ("gofast-logo-light", "gofast-logo-dark"):
        png(HERE / f"{name}.svg", HERE / f"{name}.png", 1200)
    for n in (512, 256, 128, 64, 32, 16):
        png(HERE / "gofast-icon.svg", HERE / f"gofast-icon-{n}.png", n)
    # The organisation's avatar: the disc on a transparent background, so that
    # no square shows around it on GitHub's dark theme.
    png(HERE / "gofast-icon.svg", HERE / "gofast-avatar-1024.png", 1024)
    # Each repository's social preview (Settings > Social preview), 1280x640.
    social = HERE / "social"
    social.mkdir(exist_ok=True)
    size = card_size(inter)
    for name, lines in CARDS.items():
        src = social / f"{name}.svg"
        src.write_text(card(inter, mono, name, lines, size))
        png(src, social / f"{name}.png", 1280, 640)
    print("built")
    return 0


if __name__ == "__main__":
    sys.exit(main())

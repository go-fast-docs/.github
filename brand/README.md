# The go-fast marks

These files, and the banners in `profile`, are not under this repository's licence.
Copyright 2025-2026 Andrew O'Shei, all rights reserved; what they may be used
for is in [TRADEMARKS.md](https://github.com/go-fast-docs/go-fast/blob/main/TRADEMARKS.md).

The saucer disc: a Signal disc with a saucer cut out of it in Bone, tilted
as it moves. It follows the andrewoshei.com brand (its design system's
colours, type and disc shape), as the AO monogram does.

| Token | Hex | Use here |
|---|---|---|
| Bone | `#F4F1EA` | the saucer; light backgrounds |
| Ink | `#0E0D0B` | the wordmark on light backgrounds; the one-colour disc |
| Signal | `#D9531E` | the disc |
| Smoke | `#6B6862` | the line under the wordmark (`#A39F97` on Ink) |

The wordmark is Inter 800 and the line JetBrains Mono, outlined to paths.

| File | For |
|---|---|
| `gofast-icon.svg`, `gofast-icon-{512,256,128,64,32,16}.png` | the mark, on a transparent background |
| `gofast-icon-ink.svg` | where one colour is needed |
| `gofast-logo-{light,dark}.svg` and `.png` | the disc and the wordmark, for light and dark backgrounds |
| `built-with-gofast-{light,dark}.svg` | the badge for those who use go-fast |
| `gofast-avatar-1024.png` | avatars: the disc on a transparent background, so no square shows on a dark theme |
| `../profile/banner-{light,dark}.svg` | the banner: disc, wordmark and line, for light and dark backgrounds |
| `social/<repository>.png` (and `.svg`) | each repository's social preview, 1280×640: the disc, its name, what it reads and the line; uploaded in the repository's Settings > General > Social preview |

The files that others may show are copied to `brand` in
[go-fast](https://github.com/go-fast-docs/go-fast/tree/main/brand): after a
rebuild, copy them again.

The saucer is always one colour, cut out of the disc. Signal stays the
disc's colour only.

Rebuild everything with `python3 -I brand/build.py <fonts-dir>`, where the
directory holds the brand's `Inter.woff2` and `JetBrainsMono.woff2`.

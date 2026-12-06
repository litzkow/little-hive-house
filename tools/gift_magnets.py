"""The shop's gift magnets (only given away, never sold): 100 designs in the brand's palette, 2 x 2 in.

Each order gets some of them on its print sheet (functions/gifts.js picks which, so a returning customer gets ones
they haven't had). Writes:
  assets/print/_gift/<slug>.jpg   1200 px print picture (what the magnet sheet prints)
  assets/art/_gift/<slug>.webp    600 px picture for Hive Admin
  functions/gift-designs.json     [{slug, title, bg}] (bg = the border colour around the printed piece)
  admin/gift-designs.json         the same list, for Hive Admin's "Swap" picker
  and, with --preview DIR, contact sheets of 25 for checking by eye.
Needs rsvg-convert and the fonts in functions/fonts (copied to ~/.fonts). Run: python3 tools/gift_magnets.py
Everything important sits inside the visible front of the magnet (the outer ~3% rolls over the edge)."""
import json
import math
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
FONTS = ROOT / "functions" / "fonts"

# ---------- palette ----------
HONEY, HONEY_D, HONEY_L = "#F2A81D", "#E39B14", "#F9D88A"
CREAM, CREAM_L, BEIGE = "#FFF6E5", "#FFFCF4", "#F3E7CF"
INK, SOFT = "#2B2118", "#6A5845"
PAL = {
    "cream":    dict(bg=CREAM, ink=INK, soft=SOFT, acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#8C9A74", pink="#EBB8A6"),
    "honey":    dict(bg=HONEY, ink=INK, soft="#5A4026", acc=CREAM_L, light=HONEY_L, line=INK, wing=HONEY_L, body=CREAM_L, petal=CREAM_L, leaf="#5E6B45", pink="#F3CDB8"),
    "beige":    dict(bg=BEIGE, ink=INK, soft=SOFT, acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#8C9A74", pink="#E4A894"),
    "sage":     dict(bg="#B7C2A6", ink=INK, soft="#3F4A33", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#56633F", pink="#F3CDB8"),
    "peach":    dict(bg="#F3CDB8", ink=INK, soft="#7A5442", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#7E8C66", pink="#E39A80"),
    "blue":     dict(bg="#C9D6DC", ink=INK, soft="#46586A", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#7E8C66", pink="#EBB8A6"),
    "blush":    dict(bg="#F5DCD6", ink=INK, soft="#7A5050", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#7E8C66", pink="#D98C80"),
    "lavender": dict(bg="#E2DAEC", ink=INK, soft="#5A4A6E", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#7E8C66", pink="#A792C4"),
    "butter":   dict(bg="#FBE9B0", ink=INK, soft=SOFT, acc=HONEY, light="#FFF4D2", line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#7E8C66", pink="#EBB8A6"),
    "mint":     dict(bg="#D8E6D6", ink=INK, soft="#46604A", acc=HONEY, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#5F7A5A", pink="#EBB8A6"),
    "ink":      dict(bg="#2B2118", ink=CREAM, soft=HONEY_L, acc=HONEY, light=HONEY_L, line=CREAM, wing="#4A3A2C", body=HONEY, petal=CREAM, leaf="#9DAA84", pink="#EBB8A6"),
    "clay":     dict(bg="#E7B897", ink=INK, soft="#6B4430", acc=CREAM_L, light=HONEY_L, line=INK, wing=CREAM_L, body=HONEY, petal=CREAM_L, leaf="#5E6B45", pink="#F5DCD6"),
}

# ---------- type ----------
# family in the SVG, weight, style, font file (for measuring), default size, line gap factor, letter spacing (em)
STY = {
    "script": ("Caveat", 600, "normal", "Caveat-SemiBold.ttf", 118, 0.18, 0),
    "dance":  ("Dancing Script", 600, "normal", "DancingScript-SemiBold.ttf", 104, 0.22, 0),
    "serif":  ("DM Serif Display", 400, "normal", "DMSerifDisplay-Regular.ttf", 92, 0.16, 0),
    "ital":   ("Playfair Display", 700, "italic", "PlayfairDisplay-BoldItalic.ttf", 78, 0.2, 0),
    "corm":   ("Cormorant Garamond", 600, "italic", "CormorantGaramond-SemiBoldItalic.ttf", 98, 0.16, 0),
    "cinzel": ("Cinzel", 600, "normal", "Cinzel-SemiBold.ttf", 62, 0.3, 0.06),
    "caps":   ("Josefin Sans", 700, "normal", "JosefinSans-Bold.ttf", 28, 0.7, 0.2),
    "capsL":  ("Josefin Sans", 700, "normal", "JosefinSans-Bold.ttf", 52, 0.35, 0.12),
    "jost":   ("Jost", 500, "normal", "Jost-Medium.ttf", 40, 0.4, 0.02),
}
_fonts = {}


def font(style, size):
    k = (style, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(str(FONTS / STY[style][3]), size)
    return _fonts[k]


def width(style, text, size):
    if style in ("caps", "capsL", "cinzel"):
        text = text.upper()
    ls = STY[style][6] * size
    return font(style, size).getlength(text) + ls * max(0, len(text) - 1)


def ink_box(style, text, size):
    """(top, bottom) of the letters relative to the baseline (negative is above)."""
    b = font(style, size).getbbox(text, anchor="ls")
    return b[1], b[3]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def text_block(lines, cx, top, bottom, maxw, color, colors=None, z=1.0):
    """Lines [(style, text)], each as big as its style allows and fits maxw (lines of one style share a size),
    the whole block scaled down to fit between top and bottom and centred there."""
    sizes = []
    for st, t in lines:
        s = round(STY[st][4] * z)
        while s > 10 and width(st, t, s) > maxw:
            s -= 1
        sizes.append(s)
    for st in {st for st, _ in lines}:
        idx = [i for i, (s2, _) in enumerate(lines) if s2 == st]
        m = min(sizes[i] for i in idx)
        for i in idx:
            sizes[i] = m

    def layout(k):
        ys, y = [], 0.0
        for i, (st, t) in enumerate(lines):
            s = sizes[i] * k
            a, d = ink_box(st, t if st not in ("caps", "capsL", "cinzel") else t.upper(), max(8, round(s)))
            # letters without ascenders/descenders still take a normal line
            a = min(a, -0.62 * s) if st not in ("caps", "capsL", "cinzel") else a
            d = max(d, 0.1 * s) if st not in ("caps", "capsL", "cinzel") else d
            if i:
                y += STY[st][5] * s + max(0, STY[lines[i - 1][0]][5] * 0)  # gap
            y -= a
            ys.append(y)
            y += d
        return ys, y

    k = 1.0
    ys, h = layout(k)
    while h > bottom - top and k > 0.4:
        k -= 0.02
        ys, h = layout(k)
    off = top + (bottom - top - h) / 2
    out = []
    for i, (st, t) in enumerate(lines):
        fam, wt, sty, _, _, _, ls = STY[st]
        s = round(sizes[i] * k)
        txt = t.upper() if st in ("caps", "capsL", "cinzel") else t
        col = (colors or {}).get(i, color)
        spacing = f' letter-spacing="{ls * s:.1f}"' if ls else ""
        # letter spacing adds space after the last letter too: shift back by half of it to stay centred
        x = cx + (ls * s / 2 if ls else 0)
        out.append(f'<text x="{x:.1f}" y="{off + ys[i]:.1f}" font-family="{fam}" font-weight="{wt}" font-style="{sty}" '
                   f'font-size="{s}"{spacing} fill="{col}" text-anchor="middle">{esc(txt)}</text>')
    return "".join(out)


# ---------- motifs (each centred on 0,0, drawn about 200 units wide at scale 1) ----------
def g(x, y, s, body, rot=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({s})">{body}</g>'


def bee(p, flip=False):
    f = ' transform="scale(-1 1)"' if flip else ""
    L, B, W = p["line"], p["body"], p["wing"]
    stripe = INK if p["line"] == INK else INK
    return f'''<g{f}>
  <ellipse cx="-6" cy="-30" rx="22" ry="30" fill="{W}" stroke="{L}" stroke-width="3" transform="rotate(-25 -6 -30)"/>
  <ellipse cx="14" cy="-28" rx="17" ry="24" fill="{W}" stroke="{L}" stroke-width="3" transform="rotate(20 14 -28)"/>
  <ellipse cx="0" cy="0" rx="40" ry="27" fill="{B}" stroke="{L}" stroke-width="3"/>
  <path d="M-14 -25 Q-8 0 -14 25" stroke="{stripe}" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M6 -26 Q12 0 6 26" stroke="{stripe}" stroke-width="9" fill="none" stroke-linecap="round"/>
  <circle cx="44" cy="-2" r="15" fill="{stripe}" stroke="{L}" stroke-width="{3 if L != INK else 0}"/>
  <circle cx="49" cy="-6" r="3.2" fill="{CREAM_L}"/>
  <path d="M-40 0 L-52 0" stroke="{L}" stroke-width="4" stroke-linecap="round"/>
  <path d="M50 -15 Q58 -34 70 -36" stroke="{L}" stroke-width="3" fill="none" stroke-linecap="round"/>
  <circle cx="71" cy="-36" r="3.5" fill="{L}"/>
</g>'''


def m_bee(p):
    return g(0, 10, 1.55, bee(p), -8)


def m_bee_loop(p):
    return (f'<path d="M-200 40 C -165 -75, -45 -85, -25 -5 C -10 55, -85 65, -80 10 C -75 -45, 35 -55, 100 -20" '
            f'stroke="{p["soft"]}" stroke-width="4" stroke-dasharray="2 13" stroke-linecap="round" fill="none"/>' + g(150, -10, 1.2, bee(p), -12))


def m_two_bees(p):
    heart = f'<path d="M0 22 C -26 4, -28 -24, -10 -28 C -3 -29, 0 -22, 0 -18 C 0 -22, 3 -29, 10 -28 C 28 -24, 26 4, 0 22 Z" fill="{p["pink"]}"/>'
    return g(-95, 10, 1.05, bee(p), 8) + g(95, 10, 1.05, bee(p, True), -8) + g(0, -50, 1.3, heart)


def m_queen(p):
    crown = (f'<path d="M-34 0 L-40 -40 L-18 -20 L0 -48 L18 -20 L40 -40 L34 0 Z" fill="{HONEY_L if p["bg"] != HONEY_L else HONEY}" '
             f'stroke="{p["line"]}" stroke-width="3" stroke-linejoin="round"/>'
             f'<circle cx="0" cy="-48" r="5" fill="{p["pink"]}"/><circle cx="-40" cy="-40" r="4" fill="{p["pink"]}"/><circle cx="40" cy="-40" r="4" fill="{p["pink"]}"/>')
    return g(0, 25, 1.45, bee(p), -6) + g(55, -58, 1.15, crown, 14)


def m_hive(p):
    L, A, Lt = p["line"], HONEY, HONEY_L
    return f'''<g transform="scale(1.05)">
  <path d="M-95 95 L95 95 L95 105 L-95 105 Z" fill="{p["soft"]}"/>
  <path d="M-88 95 Q-92 60 -80 40 L80 40 Q92 60 88 95 Z" fill="{A}" stroke="{L}" stroke-width="3"/>
  <path d="M-80 40 Q-80 12 -64 -5 L64 -5 Q80 12 80 40 Z" fill="{Lt}" stroke="{L}" stroke-width="3"/>
  <path d="M-64 -5 Q-60 -30 -42 -45 L42 -45 Q60 -30 64 -5 Z" fill="{A}" stroke="{L}" stroke-width="3"/>
  <path d="M-42 -45 Q-30 -75 0 -80 Q30 -75 42 -45 Z" fill="{Lt}" stroke="{L}" stroke-width="3"/>
  <path d="M-18 95 L-18 72 Q0 52 18 72 L18 95 Z" fill="{INK}" stroke="{L}" stroke-width="{2 if L != INK else 0}"/>
</g>''' + g(-150, -60, .5, bee(p), -15) + g(150, -85, .45, bee(p, True), 15)


def hexagon(cx, cy, r, fill, stroke="none", sw=0, op=1):
    pts = " ".join(f"{cx + r * math.cos(math.radians(60 * i - 30)):.1f},{cy + r * math.sin(math.radians(60 * i - 30)):.1f}" for i in range(6))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'


def heart_path(fill, s=1.0):
    return f'<path transform="scale({s})" d="M0 26 C -32 6, -34 -26, -12 -31 C -3 -33, 0 -24, 0 -19 C 0 -24, 3 -33, 12 -31 C 34 -26, 32 6, 0 26 Z" fill="{fill}"/>'


def m_comb_heart(p):
    r = 46
    dark = INK if p["bg"] != INK else HONEY_D
    cells = [(0, -80, HONEY), (-40, -11, HONEY), (40, -11, HONEY_L), (-80, 58, HONEY), (0, 58, dark), (80, 58, HONEY)]
    return "".join(hexagon(x, y, r, c, p["line"] if p["bg"] == INK else "none", 2 if p["bg"] == INK else 0) for x, y, c in cells) + g(0, 60, 0.95, heart_path(p["pink"]))


def m_dipper(p):
    return f'''<g transform="rotate(-28) translate(-40 0)">
  <rect x="-190" y="-9" width="230" height="18" rx="9" fill="{p["soft"]}"/>
  <g fill="{HONEY}" stroke="{p["line"]}" stroke-width="3">
    <ellipse cx="60" cy="0" rx="16" ry="42"/><ellipse cx="92" cy="0" rx="18" ry="50"/><ellipse cx="126" cy="0" rx="18" ry="50"/><ellipse cx="158" cy="0" rx="16" ry="42"/>
  </g>
</g>
<path d="M70 20 C 70 52, 58 62, 58 84 C 58 104, 82 104, 82 84 C 82 64, 70 52, 70 20 Z" fill="{HONEY}" stroke="{p["line"]}" stroke-width="3"/>'''


def m_jar(p):
    L = p["line"]
    return f'''<g>
  <path d="M-62 -40 Q-80 -30 -80 0 L-80 70 Q-80 95 -55 95 L55 95 Q80 95 80 70 L80 0 Q80 -30 62 -40 Z" fill="{HONEY}" stroke="{L}" stroke-width="3"/>
  <path d="M-60 -10 Q-60 40 -40 80" stroke="{CREAM_L}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>
  <rect x="-58" y="-62" width="116" height="24" rx="6" fill="{p["soft"]}" stroke="{L}" stroke-width="3"/>
  <path d="M-78 -66 Q-40 -96 0 -80 Q40 -96 78 -66 L70 -50 Q40 -62 0 -54 Q-40 -62 -70 -50 Z" fill="{p["pink"]}" stroke="{L}" stroke-width="3" stroke-linejoin="round"/>
  {hexagon(0, 30, 34, CREAM_L, L, 3)}
  <path d="M0 42 C -14 33, -15 20, -5 18 C -2 17, 0 21, 0 23 C 0 21, 2 17, 5 18 C 15 20, 14 33, 0 42 Z" fill="{HONEY_D}"/>
</g>''' + g(120, -70, .55, bee(p, True), 10)


def petals(n, rx, ry, dist, fill, stroke, sw=3, rot0=0):
    return "".join(f'<ellipse cx="0" cy="{-dist}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate({rot0 + i * 360 / n:.1f})"/>' for i in range(n))


def m_daisy(p):
    stem = f'<path d="M0 40 Q 6 110 -4 160" stroke="{p["leaf"]}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    leaf = f'<path d="M2 115 Q 40 85 62 100 Q 38 124 2 115 Z" fill="{p["leaf"]}"/>'
    head = petals(12, 15, 38, 44, p["petal"], p["line"], 3) + f'<circle r="26" fill="{HONEY}" stroke="{p["line"]}" stroke-width="3"/>'
    return g(0, -40, 1, stem + leaf + head) + g(105, -95, .5, bee(p, True), 10)


def m_sunflower(p):
    stem = f'<path d="M0 50 Q -6 110 2 165" stroke="{p["leaf"]}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    leaf = f'<path d="M0 120 Q -44 92 -66 110 Q -40 134 0 120 Z" fill="{p["leaf"]}"/>'
    head = (petals(16, 13, 34, 62, HONEY, p["line"], 2.5) + petals(16, 11, 26, 56, HONEY_L, p["line"], 2.5, 11.25)
            + f'<circle r="40" fill="#6B4430" stroke="{p["line"]}" stroke-width="3"/>'
            + "".join(f'<circle cx="{14 * math.cos(a):.1f}" cy="{14 * math.sin(a):.1f}" r="3" fill="#3A2A1C"/>' for a in [i * math.pi / 3 for i in range(6)])
            + '<circle r="4" fill="#3A2A1C"/>')
    return g(0, -45, .95, stem + leaf + head)


def m_tulips(p):
    def tulip(x, rot, col):
        return (f'<g transform="translate({x} 0) rotate({rot})"><path d="M0 0 Q 4 70 0 130" stroke="{p["leaf"]}" stroke-width="6" fill="none"/>'
                f'<path d="M-26 -50 Q -30 -6 0 2 Q 30 -6 26 -50 L 13 -32 L 0 -56 L -13 -32 Z" fill="{col}" stroke="{p["line"]}" stroke-width="3" stroke-linejoin="round"/></g>')
    leaves = f'<path d="M0 120 Q -50 70 -60 30 Q -10 60 0 120 Z" fill="{p["leaf"]}"/><path d="M0 120 Q 50 70 60 30 Q 10 60 0 120 Z" fill="{p["leaf"]}"/>'
    return g(0, -40, 1, tulip(-50, -14, p["pink"]) + tulip(50, 14, HONEY) + tulip(0, 0, p["petal"]) + leaves)


def m_lavender(p):
    def sprig(rot, h):
        buds = "".join(f'<ellipse cx="{(-7 if i % 2 else 7)}" cy="{-h + i * 12}" rx="7" ry="10" fill="#9C86C0" stroke="{p["line"]}" stroke-width="2" transform="rotate({(-20 if i % 2 else 20)} {(-7 if i % 2 else 7)} {-h + i * 12})"/>' for i in range(7))
        return f'<g transform="rotate({rot})"><path d="M0 0 L0 {-h + 70}" stroke="{p["leaf"]}" stroke-width="5" stroke-linecap="round"/>{buds}</g>'
    tie = f'<path d="M-18 -8 Q 0 4 18 -8 L 14 6 Q 0 14 -14 6 Z" fill="{HONEY}" stroke="{p["line"]}" stroke-width="2.5"/>'
    return g(0, 95, 1, sprig(-18, 190) + sprig(0, 210) + sprig(18, 190) + tie) + g(100, -60, .5, bee(p, True), 10)


def m_wildflowers(p):
    def flower(x, y, col, n=5):
        return g(x, y, 1, petals(n, 11, 17, 17, col, p["line"], 2.5) + f'<circle r="9" fill="{HONEY}" stroke="{p["line"]}" stroke-width="2.5"/>')
    stems = (f'<path d="M0 110 Q -20 20 -70 -40" stroke="{p["leaf"]}" stroke-width="5" fill="none"/>'
             f'<path d="M0 110 Q 0 10 0 -75" stroke="{p["leaf"]}" stroke-width="5" fill="none"/>'
             f'<path d="M0 110 Q 20 20 70 -40" stroke="{p["leaf"]}" stroke-width="5" fill="none"/>'
             f'<path d="M0 110 Q -10 40 -38 10" stroke="{p["leaf"]}" stroke-width="4" fill="none"/>'
             f'<path d="M0 110 Q 10 40 40 5" stroke="{p["leaf"]}" stroke-width="4" fill="none"/>')
    wrap = f'<path d="M-30 70 L30 70 L18 130 L-18 130 Z" fill="{p["soft"]}" opacity=".85"/><path d="M-30 86 Q0 96 30 86" stroke="{HONEY}" stroke-width="6" fill="none"/>'
    return g(0, -25, 1, stems + flower(-70, -40, p["pink"]) + flower(0, -75, p["petal"], 6) + flower(70, -40, p["pink"]) + flower(-38, 10, HONEY_L) + flower(40, 5, p["petal"]) + wrap)


def m_heart(p):
    return g(0, 0, 3.1, heart_path(p["pink"] if p["bg"] not in ("#F5DCD6",) else "#D98C80")) + g(95, -75, .6, bee(p, True), 15)


def m_sun(p):
    rays = "".join(f'<path d="M0 -70 L0 -100" stroke="{HONEY}" stroke-width="9" stroke-linecap="round" transform="rotate({i * 30})"/>' for i in range(12))
    face = (f'<circle r="56" fill="{HONEY}" stroke="{p["line"]}" stroke-width="3"/>'
            f'<path d="M-24 -6 Q -17 -14 -10 -6" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M10 -6 Q 17 -14 24 -6" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M-16 14 Q 0 28 16 14" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-32" cy="10" r="7" fill="{p["pink"]}" opacity=".8"/><circle cx="32" cy="10" r="7" fill="{p["pink"]}" opacity=".8"/>')
    return g(0, 0, 1.05, rays + face)


def m_rainbow(p):
    cols = [p["pink"], HONEY, HONEY_L if p["bg"] != "#FBE9B0" else CREAM_L, p["leaf"]]
    arcs = "".join(f'<path d="M{-120 + 22 * i} 60 A {120 - 22 * i} {120 - 22 * i} 0 0 1 {120 - 22 * i} 60" stroke="{c}" stroke-width="20" fill="none" stroke-linecap="round"/>' for i, c in enumerate(cols))
    cloud = lambda x: f'<g transform="translate({x} 62)"><circle cx="-18" r="20" fill="{CREAM_L}"/><circle cx="8" cy="-8" r="24" fill="{CREAM_L}"/><circle cx="30" r="18" fill="{CREAM_L}"/><rect x="-38" y="0" width="86" height="20" rx="10" fill="{CREAM_L}"/></g>'
    return g(0, -10, 1.05, arcs + cloud(-112) + cloud(104))


def m_branch(p):
    leaves = "".join(
        f'<path d="M0 0 Q 18 -14 34 0 Q 18 14 0 0 Z" fill="{p["leaf"]}" transform="translate({x} {y}) rotate({r})"/>'
        for x, y, r in [(-110, 10, -150), (-80, -6, -40), (-60, 18, 140), (-30, -10, -50), (-5, 14, 130), (25, -8, -40), (50, 14, 130), (80, -2, -35)])
    berries = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>' for x, y, c in [(-90, 22, HONEY), (10, 26, p["pink"]), (100, 10, HONEY)])
    return g(0, 0, 1.15, f'<path d="M-130 10 Q 0 -10 120 0" stroke="{p["soft"]}" stroke-width="4" fill="none" stroke-linecap="round"/>' + leaves + berries)


def m_moon(p):
    moon = f'<path d="M30 -70 A 74 74 0 1 0 30 74 A 58 58 0 1 1 30 -70 Z" fill="{HONEY_L if p["bg"] != INK else HONEY}" stroke="{p["line"]}" stroke-width="3"/>'

    def star(x, y, s):
        pts = " ".join(f"{x + s * (1 if i % 2 == 0 else .42) * math.cos(math.radians(-90 + 36 * i)):.1f},{y + s * (1 if i % 2 == 0 else .42) * math.sin(math.radians(-90 + 36 * i)):.1f}" for i in range(10))
        return f'<polygon points="{pts}" fill="{HONEY}" stroke="{p["line"]}" stroke-width="2" stroke-linejoin="round"/>'
    return g(-25, 0, 1.05, moon) + star(85, -55, 20) + star(110, 30, 13) + star(55, 70, 10) + star(-120, -70, 9)


def m_house(p):
    L = p["line"]
    return g(0, 0, 1.1, f'''<path d="M-80 -5 L0 -78 L80 -5" stroke="{L}" stroke-width="0" fill="{HONEY}"/>
  <path d="M-92 4 L0 -82 L92 4" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="-66" y="-8" width="132" height="100" fill="{p["petal"]}" stroke="{L}" stroke-width="3"/>
  <rect x="38" y="-74" width="20" height="40" fill="{p["soft"]}" stroke="{L}" stroke-width="3"/>
  <path d="M-16 92 L-16 44 Q0 30 16 44 L16 92 Z" fill="{HONEY}" stroke="{L}" stroke-width="3"/>
  <rect x="-54" y="14" width="30" height="26" fill="{HONEY_L}" stroke="{L}" stroke-width="3"/>
  <rect x="24" y="14" width="30" height="26" fill="{HONEY_L}" stroke="{L}" stroke-width="3"/>
  {g(0, -30, .55, heart_path(p["pink"]))}''') + g(120, -70, .5, bee(p, True), 12)


def m_teacup(p):
    L = p["line"]
    steam = "".join(f'<path d="M{x} -60 q -10 -16 0 -30 q 10 -14 0 -30" stroke="{p["soft"]}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x in (-25, 0, 25))
    return g(-20, 10, 1.15, f'''{steam}
  <path d="M-75 -40 L75 -40 Q 72 40 0 50 Q -72 40 -75 -40 Z" fill="{p["petal"]}" stroke="{L}" stroke-width="3"/>
  <path d="M73 -22 Q 108 -22 104 6 Q 100 30 62 24" stroke="{L}" stroke-width="7" fill="none"/>
  <ellipse cx="0" cy="58" rx="100" ry="12" fill="{HONEY_L}" stroke="{L}" stroke-width="3"/>
  {hexagon(0, 0, 18, HONEY, L, 2.5)}''') + g(105, 55, .55, m_jar_small(p))


def m_jar_small(p):
    L = p["line"]
    return (f'<path d="M-40 -26 Q-52 -20 -52 0 L-52 46 Q-52 62 -36 62 L36 62 Q52 62 52 46 L52 0 Q52 -20 40 -26 Z" fill="{HONEY}" stroke="{L}" stroke-width="4"/>'
            f'<rect x="-38" y="-42" width="76" height="18" rx="5" fill="{p["soft"]}" stroke="{L}" stroke-width="4"/>')


def m_mug(p):
    L = p["line"]
    steam = "".join(f'<path d="M{x} -62 q -10 -14 0 -28 q 10 -14 0 -28" stroke="{p["soft"]}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x in (-22, 8))
    return g(-10, 10, 1.15, f'''{steam}
  <rect x="-62" y="-50" width="112" height="120" rx="16" fill="{p["petal"]}" stroke="{L}" stroke-width="3"/>
  <path d="M50 -24 Q 92 -24 92 10 Q 92 42 50 42" stroke="{L}" stroke-width="9" fill="none"/>
  {g(-6, 12, .9, heart_path(p["pink"]))}''')


def m_hex_band(p):
    """Little honeycomb across, with two bees: goes behind short words."""
    row = ""
    for i in range(-3, 4):
        row += hexagon(i * 52, 0 if i % 2 == 0 else 30, 30, HONEY if i % 3 else HONEY_L, p["line"], 2.5)
    return g(0, -10, 1.05, row) + g(-150, -90, .5, bee(p), -12) + g(150, -80, .5, bee(p, True), 12)


def m_dandelion(p):
    seeds = "".join(f'<g transform="rotate({i * 360 / 18:.1f})"><path d="M0 0 L0 -62" stroke="{p["soft"]}" stroke-width="2"/><circle cy="-64" r="5" fill="{p["petal"]}" stroke="{p["soft"]}" stroke-width="1.5"/></g>' for i in range(18))
    flying = "".join(f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0 L0 -20" stroke="{p["soft"]}" stroke-width="2"/><circle cy="-22" r="4" fill="{p["petal"]}" stroke="{p["soft"]}" stroke-width="1.5"/></g>' for x, y, r in [(95, -70, 30), (130, -30, 50), (115, 20, 70)])
    return g(-30, 0, 1, f'<path d="M0 0 Q 8 80 -4 150" stroke="{p["leaf"]}" stroke-width="5" fill="none"/>' + seeds + f'<circle r="10" fill="{p["soft"]}"/>') + flying


def m_clover(p):
    leaf = lambda r: f'<g transform="rotate({r})">{g(0, -30, 1, heart_path(p["leaf"]))}</g>'
    return g(0, 0, 1.6, leaf(0) + leaf(120) + leaf(240) + f'<path d="M0 0 Q 10 40 25 60" stroke="{p["leaf"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')


def m_magnet(p):
    L = p["line"]
    return g(0, 5, 1.2, f'''<path d="M-70 -70 L-30 -70 L-30 10 A 30 30 0 0 0 30 10 L30 -70 L70 -70 L70 10 A 70 70 0 0 1 -70 10 Z" fill="{p["pink"]}" stroke="{L}" stroke-width="3" stroke-linejoin="round"/>
  <rect x="-70" y="-70" width="40" height="26" fill="{p["petal"]}" stroke="{L}" stroke-width="3"/><rect x="30" y="-70" width="40" height="26" fill="{p["petal"]}" stroke="{L}" stroke-width="3"/>
  <path d="M-100 -95 l-14 -14 M-90 -112 l-4 -20 M-112 -82 l-20 -4" stroke="{HONEY}" stroke-width="5" stroke-linecap="round"/>
  <path d="M100 -95 l14 -14 M90 -112 l4 -20 M112 -82 l20 -4" stroke="{HONEY}" stroke-width="5" stroke-linecap="round"/>''')


def m_hearts(p):
    return g(-70, 10, 1.7, heart_path(p["pink"]), -12) + g(60, -10, 2.2, heart_path(HONEY), 10) + g(150, -70, .45, bee(p, True), 10)


def m_flower_bee(p):
    flower = petals(6, 22, 34, 36, p["petal"], p["line"], 3) + f'<circle r="22" fill="{HONEY}" stroke="{p["line"]}" stroke-width="3"/>'
    return (f'<path d="M-60 120 Q -40 40 -60 -10" stroke="{p["leaf"]}" stroke-width="6" fill="none"/>' + g(-60, -20, 1, flower)
            + f'<path d="M-50 60 Q -10 40 0 60 Q -20 76 -50 60 Z" fill="{p["leaf"]}"/>'
            + f'<path d="M15 -40 C 40 -90, 80 -20, 110 -60" stroke="{p["soft"]}" stroke-width="3.5" stroke-dasharray="2 11" stroke-linecap="round" fill="none"/>'
            + g(120, -60, .8, bee(p), -15))


def m_drip(p):
    """Honey dripping from the top edge (used as a band, not a centred motif)."""
    return ""


MOTIFS = {k[2:]: v for k, v in globals().items() if k.startswith("m_") and callable(v)}


def drip_band(p):
    d = "M0 0 L600 0 L600 92 "
    xs = [560, 505, 440, 385, 318, 262, 198, 140, 80, 30]
    lens = [40, 95, 50, 130, 60, 100, 45, 120, 55, 85]
    for i, x in enumerate(xs):
        y = lens[i]
        d += f"C {x + 14} 92, {x + 14} {y + 70}, {x} {y + 70} C {x - 14} {y + 70}, {x - 14} 92, {x - 30} 92 "
    d += "L0 92 Z"
    col = HONEY if p["bg"] != HONEY else HONEY_D
    return f'<path d="{d}" fill="{col}"/><path d="M0 0 L600 0 L600 30 L0 30 Z" fill="{col}"/>'


def corner_hexes(p):
    c = p["light"] if p["bg"] not in (HONEY_L, "#FBE9B0") else HONEY
    return (hexagon(540, 60, 46, c, op=.6) + hexagon(462, 18, 46, c, op=.38) + hexagon(60, 540, 46, c, op=.55) + hexagon(138, 582, 46, c, op=.35))


def frame(p):
    return f'<rect x="52" y="52" width="496" height="496" rx="20" fill="none" stroke="{p["soft"]}" stroke-width="2.5" opacity=".7"/>'


def mark(p, y=546):
    return (f'<text x="302.5" y="{y}" font-family="Josefin Sans" font-weight="700" font-size="16" letter-spacing="5" '
            f'fill="{p["soft"]}" text-anchor="middle">LITTLE HIVE HOUSE</text>')


def render(d):
    p = PAL[d["pal"]]
    lay = d.get("lay", "top")
    inner = ""
    if lay == "drip":
        inner += drip_band(p)
    if lay == "frame":
        inner += frame(p)
    if lay == "hex":
        inner += corner_hexes(p)
    mot = d.get("m")
    ms = d.get("ms", 1.0)
    lines = d["t"]
    colors = d.get("c")
    mark_y = 546 if lay != "frame" else 522
    if lay == "top":            # motif above, words below
        inner += g(300, d.get("my", 180), ms, MOTIFS[mot](p))
        inner += text_block(lines, 300, d.get("tt", 318), d.get("tb", 492), 470, p["ink"], colors, d.get("z", 1.0))
    elif lay == "bottom":       # words above, motif below
        inner += text_block(lines, 300, d.get("tt", 70), d.get("tb", 270), 470, p["ink"], colors, d.get("z", 1.0))
        inner += g(300, d.get("my", 400), ms, MOTIFS[mot](p))
    elif lay in ("drip", "hex", "frame", "center"):
        top, bot = (170, 470) if lay == "drip" else (110, 470) if lay != "frame" else (100, 470)
        if mot:
            inner += g(300, d.get("my", 165 if lay != "drip" else 190), ms, MOTIFS[mot](p))
            top = d.get("tt", 270 if lay != "drip" else 270)
        inner += text_block(lines, 300, d.get("tt", top), d.get("tb", bot), 440 if lay == "frame" else 470, p["ink"], colors, d.get("z", 1.0))
    inner += mark(p, mark_y)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600"><rect width="600" height="600" fill="{p["bg"]}"/>{inner}</svg>'


S, D, SE, I, CO, CI, C, CL, J = "script", "dance", "serif", "ital", "corm", "cinzel", "caps", "capsL", "jost"

# slug, title, lines, motif, palette, layout (+ optional tweaks)
DESIGNS = [
    # thank you, plainly
    dict(s="thank-you-handmade", n="Thank you for supporting handmade", t=[(SE, "thank you"), (C, "for supporting"), (C, "handmade")], m=None, pal="honey", lay="hex"),
    dict(s="thank-you-small-business", n="Thank you for supporting small business", t=[(S, "thank you"), (C, "for supporting"), (C, "small business")], m="house", pal="cream", my=150, tt=275, tb=500, ms=.85),
    dict(s="thanks-for-shopping-small", n="Thanks for shopping small", t=[(C, "thanks for"), (S, "shopping small")], m="bee", pal="sage", my=175),
    dict(s="thank-you-serif", n="Thank you", t=[(SE, "thank you")], m="comb_heart", pal="beige", my=175, tt=330),
    dict(s="thanks-a-bunch", n="Thanks a bunch", t=[(S, "thanks a bunch")], m="wildflowers", pal="blue", my=175),
    dict(s="thank-you-so-much", n="Thank you so much", t=[(D, "thank you"), (C, "so much")], m="hearts", pal="blush", my=170),
    dict(s="thank-you-friend", n="Thank you, friend", t=[(C, "thank you,"), (S, "friend")], m="two_bees", pal="mint", my=185),
    dict(s="thank-you-honey", n="Thank you, honey", t=[(C, "thank you,"), (S, "honey")], m="jar", pal="peach", my=170),
    dict(s="thanks-a-latte", n="Thanks a latte", t=[(S, "thanks a latte")], m="mug", pal="beige", my=180),
    dict(s="thanks-a-million", n="Thanks a million", t=[(C, "thanks a"), (CO, "million")], m="moon", pal="ink", my=170),
    dict(s="thank-you-sweetly", n="Thank you sweetly", t=[(CO, "thank you"), (C, "sweetly")], m="dipper", pal="cream", my=165),
    dict(s="sweet-thanks", n="Sweet thanks", t=[(S, "sweet thanks")], m=None, pal="cream", lay="drip", z=1.25),
    dict(s="thank-you-languages", n="Thank you · Gracias · Obrigado", t=[(SE, "thank you"), (D, "gracias"), (C, "obrigado")], m=None, pal="butter", lay="frame"),
    dict(s="thank-you-for-your-order", n="Thank you for your order", t=[(S, "thank you"), (C, "for your order")], m="flower_bee", pal="lavender", my=170),
    dict(s="thanks-for-your-order-friend", n="Thanks for your order, friend", t=[(C, "thanks for your order"), (D, "friend")], m="tulips", pal="cream", my=165),
    dict(s="thank-you-for-choosing-us", n="Thank you for choosing us", t=[(SE, "thank you"), (C, "for choosing us")], m="heart", pal="sage", my=165, ms=.85),
    dict(s="thanks-for-choosing-handmade", n="Thanks for choosing handmade", t=[(C, "thanks for choosing"), (S, "handmade")], m="comb_heart", pal="peach", my=170, tt=330),
    dict(s="thank-you-for-the-love", n="Thanks for the love", t=[(C, "thanks for"), (D, "the love")], m="hearts", pal="cream", my=175),
    dict(s="thanks-for-all-the-love", n="Thanks for all the love", t=[(S, "thanks for all"), (S, "the love")], m="heart", pal="blush", my=160, ms=.8, tt=290),
    dict(s="thanks-for-your-kindness", n="Thanks for your kindness", t=[(C, "thanks for your"), (CO, "kindness")], m="daisy", pal="mint", my=165),
    dict(s="thank-you-for-being-so-sweet", n="Thank you for being so sweet", t=[(C, "thank you for"), (S, "being so sweet")], m="jar", pal="blush", my=165),
    dict(s="thank-you-for-being-you", n="Thank you for being you", t=[(C, "thank you for being"), (S, "you")], m="hearts", pal="lavender", lay="frame", ms=.75, my=170, z=1.2),
    # from our hive to you
    dict(s="from-our-hive-to-yours", n="From our hive to yours", t=[(S, "from our hive"), (C, "to yours")], m="hive", pal="cream", my=185, tt=345),
    dict(s="from-our-hive-to-your-home", n="From our hive to your home", t=[(C, "from our hive"), (S, "to your home")], m="house", pal="sage", my=170),
    dict(s="from-our-little-hive", n="From our little hive to you", t=[(C, "from our little hive"), (D, "to you")], m="hive", pal="blue", my=180, tt=340),
    dict(s="gift-from-our-hive", n="A little gift from our hive", t=[(C, "a little gift"), (S, "from our hive")], m="comb_heart", pal="peach", my=175, tt=330),
    dict(s="with-love-from-our-hive", n="With love from our hive", t=[(D, "with love"), (C, "from our hive")], m="hearts", pal="peach", my=175),
    dict(s="hugs-from-our-hive", n="Hugs from our hive", t=[(S, "hugs"), (C, "from our hive")], m="two_bees", pal="blush", my=170, z=1.2),
    dict(s="our-hive-thanks-you", n="Our hive thanks you", t=[(C, "our hive"), (SE, "thanks you")], m="hive", pal="butter", my=185, tt=340),
    dict(s="the-whole-hive-thanks-you", n="The whole hive thanks you", t=[(C, "the whole hive"), (S, "thanks you")], m="hex_band", pal="cream", my=165),
    dict(s="thank-you-bottom-of-our-hive", n="Thank you from the bottom of our hive", t=[(S, "thank you"), (C, "from the bottom"), (C, "of our hive")], m="comb_heart", pal="cream", my=150, tt=285, tb=505, ms=.85),
    dict(s="thank-you-bottom-of-our-hearts", n="Thank you from the bottom of our hearts", t=[(CO, "thank you"), (C, "from the bottom"), (C, "of our hearts")], m="heart", pal="peach", my=145, tt=270, tb=505, ms=.75),
    dict(s="sending-sweet-thanks", n="Sending sweet thanks", t=[(C, "sending"), (S, "sweet thanks")], m="bee_loop", pal="peach", my=165),
    dict(s="sending-honey-hugs", n="Sending you honey hugs", t=[(C, "sending you"), (S, "honey hugs")], m="jar", pal="lavender", my=170),
    dict(s="buzzing-with-gratitude", n="We're buzzing with gratitude", t=[(C, "we’re buzzing with"), (CO, "gratitude")], m="bee_loop", pal="cream", my=165),
    dict(s="buzzing-with-thanks", n="Buzzing with thanks", t=[(S, "buzzing"), (C, "with thanks")], m="bee", pal="blue", my=175, z=1.1),
    dict(s="welcome-to-the-hive", n="Welcome to the hive", t=[(C, "welcome to"), (SE, "the hive")], m="hive", pal="sage", my=185, tt=345),
    dict(s="welcome-to-our-hive-family", n="Welcome to our hive family", t=[(S, "welcome"), (C, "to our hive family")], m="two_bees", pal="cream", my=175),
    dict(s="part-of-our-hive", n="You're part of our hive now", t=[(C, "you’re part of"), (S, "our hive now")], m="comb_heart", pal="mint", my=170, tt=330),
    dict(s="hive-five-thanks", n="Hive five! Thanks!", t=[(S, "hive five!"), (C, "thank you")], m="hex_band", pal="blue", my=170),
    dict(s="see-you-at-the-hive", n="See you again at the hive", t=[(C, "see you again"), (S, "at the hive")], m="hive", pal="peach", my=185, tt=345),
    dict(s="xo-the-hive", n="Until next time, xo the hive", t=[(C, "until next time"), (D, "xo, the hive")], m="hearts", pal="butter", my=170),
    # grateful, appreciated
    dict(s="grateful-for-you", n="Grateful for you", t=[(D, "grateful"), (C, "for you")], m="flower_bee", pal="beige", my=170),
    dict(s="so-grateful-for-you", n="So grateful for you", t=[(C, "so grateful"), (S, "for you")], m="sunflower", pal="blue", my=165),
    dict(s="we-appreciate-you", n="We appreciate you", t=[(C, "we"), (CO, "appreciate"), (C, "you")], m="wildflowers", pal="cream", my=165),
    dict(s="we-appreciate-you-honey", n="We appreciate you, honey", t=[(SE, "we appreciate you"), (S, "honey")], m="dipper", pal="sage", my=150, tt=315),
    dict(s="your-support-means-the-world", n="Your support means the world", t=[(C, "your support"), (S, "means the world")], m="sun", pal="butter", my=165),
    dict(s="your-support-makes-our-hive-hum", n="Your support makes our hive hum", t=[(C, "your support makes"), (S, "our hive hum")], m="hive", pal="cream", my=180, tt=340),
    dict(s="you-keep-our-hive-buzzing", n="You keep our hive buzzing", t=[(C, "you keep our"), (S, "hive buzzing")], m="bee_loop", pal="mint", my=165),
    dict(s="thanks-for-helping-our-hive-grow", n="Thanks for helping our hive grow", t=[(C, "thanks for helping"), (S, "our hive grow")], m="tulips", pal="sage", my=160),
    dict(s="every-order-helps-our-hive-grow", n="Every order helps our little hive grow", t=[(C, "every order helps"), (S, "our little hive"), (C, "grow")], m="sunflower", pal="cream", my=140, tt=255, tb=505, ms=.8),
    dict(s="you-helped-a-dream-grow", n="You helped a small dream grow", t=[(C, "you helped a"), (S, "small dream grow")], m="dandelion", pal="lavender", my=165),
    dict(s="youre-supporting-a-dream", n="You're supporting a dream", t=[(C, "you’re supporting"), (CO, "a dream")], m="moon", pal="blue", my=170),
    dict(s="thanks-for-supporting-a-family-business", n="Thanks for supporting our family business", t=[(S, "thank you"), (C, "for supporting our"), (C, "family business")], m="house", pal="peach", my=150, tt=275, tb=505, ms=.85),
    dict(s="with-love-karina-thiago", n="With love, Karina & Thiago", t=[(C, "with love,"), (D, "Karina & Thiago")], m="two_bees", pal="cream", lay="frame", ms=.75, my=175),
    dict(s="small-shop-big-thanks", n="Small shop, big thanks", t=[(C, "small shop"), (SE, "big thanks")], m="heart", pal="butter", my=170, ms=.9),
    dict(s="customers-like-you", n="Customers like you make our day", t=[(C, "customers like you"), (S, "make our day")], m="sun", pal="peach", my=165),
    dict(s="you-made-our-day", n="You made our day", t=[(S, "you made our day")], m="sun", pal="blue", my=175),
    dict(s="you-made-our-hive-happy", n="You made our hive happy", t=[(C, "you made our"), (S, "hive happy")], m="hive", pal="lavender", my=185, tt=345),
    dict(s="you-made-us-do-a-happy-dance", n="You just made us do a happy dance", t=[(C, "you just made us do a"), (S, "happy dance")], m="two_bees", pal="peach", my=175),
    dict(s="you-made-a-maker-smile", n="You made a maker smile", t=[(C, "you made a"), (S, "maker smile")], m="sun", pal="sage", my=165),
    dict(s="you-made-a-small-business-happy", n="You made a small business very happy", t=[(C, "you made a"), (S, "small business"), (C, "very happy")], m="bee", pal="butter", my=150, tt=270, tb=505),
    dict(s="reason-we-make", n="You're the reason we make", t=[(C, "you’re the reason"), (D, "we make")], m="comb_heart", pal="blush", my=170, tt=330),
    dict(s="thanks-for-bee-ing-awesome", n="Thanks for bee-ing awesome", t=[(C, "thanks for"), (S, "bee-ing awesome")], m="bee", pal="mint", my=170),
    dict(s="thanks-for-bee-ing-here", n="Thanks for bee-ing here", t=[(C, "thanks for"), (D, "bee-ing here")], m="flower_bee", pal="peach", my=170),
    dict(s="bees-knees-thank-you", n="Thank you, you're the bee's knees", t=[(C, "thank you, you’re the"), (S, "bee’s knees")], m="bee", pal="peach", my=170),
    dict(s="bee-happy-thank-you", n="Thank you & bee happy", t=[(C, "thank you &"), (S, "bee happy")], m="bee_loop", pal="cream", my=165),
    dict(s="un-bee-lievably-grateful", n="Un-bee-lievably grateful", t=[(C, "un-bee-lievably"), (CO, "grateful")], m="bee", pal="blush", my=170),
    # stuck on you: the magnet ones
    dict(s="thanks-for-sticking-with-us", n="Thanks for sticking with us", t=[(C, "thanks for"), (S, "sticking with us")], m="magnet", pal="cream", my=165, ms=.85),
    dict(s="stuck-on-you", n="We're stuck on you (thank you!)", t=[(C, "we’re"), (S, "stuck on you"), (C, "thank you!")], m="magnet", pal="mint", my=145, tt=255, tb=505, ms=.75),
    dict(s="magnetic-thanks", n="You're simply magnetic, thank you", t=[(C, "you’re simply"), (D, "magnetic"), (C, "thank you")], m="magnet", pal="lavender", my=145, tt=255, tb=505, ms=.75),
    dict(s="little-sunshine-fridge", n="A little sunshine for your fridge, with thanks", t=[(C, "a little"), (S, "sunshine"), (C, "for your fridge")], m="sun", pal="butter", my=140, tt=255, tb=505, ms=.8),
    dict(s="little-honey-fridge", n="A little honey for your fridge, with thanks", t=[(C, "a little"), (S, "honey"), (C, "for your fridge")], m="jar", pal="cream", my=140, tt=255, tb=505, ms=.8),
    dict(s="something-sweet-fridge", n="Something sweet for your fridge", t=[(C, "something sweet"), (D, "for your fridge")], m="dipper", pal="blush", my=160),
    dict(s="a-hug-for-your-fridge", n="A little hug for your fridge", t=[(C, "a little hug"), (S, "for your fridge")], m="hearts", pal="mint", my=170),
    # a little extra
    dict(s="this-ones-on-us", n="This one's on us", t=[(S, "this one’s on us")], m="comb_heart", pal="butter", my=170, tt=330),
    dict(s="a-little-extra-for-you", n="A little extra, just for you", t=[(C, "a little extra"), (S, "just for you")], m="wildflowers", pal="peach", my=165),
    dict(s="sweet-little-extra", n="A sweet little extra, with thanks", t=[(C, "a sweet"), (S, "little extra"), (C, "with thanks")], m="jar", pal="sage", my=140, tt=255, tb=505, ms=.8),
    dict(s="little-something-to-say-thanks", n="Just a little something to say thanks", t=[(C, "just a little"), (S, "something"), (C, "to say thanks")], m="flower_bee", pal="blue", my=145, tt=260, tb=505, ms=.85),
    dict(s="a-gift-with-thanks", n="A gift for you, with thanks", t=[(C, "a gift for you"), (CO, "with thanks")], m="tulips", pal="blush", my=165),
    dict(s="happy-mail", n="Happy mail! Thank you", t=[(S, "happy mail!"), (C, "thank you")], m="wildflowers", pal="butter", my=170),
    dict(s="enjoy-your-happy-mail", n="Enjoy your happy mail", t=[(C, "enjoy your"), (D, "happy mail")], m="hearts", pal="blue", my=175),
    # made / packed with love
    dict(s="made-with-love-hive", n="Made with love in our little hive", t=[(S, "made with love"), (C, "in our little hive")], m="comb_heart", pal="cream", my=175, tt=330),
    dict(s="made-just-for-you", n="Made just for you", t=[(C, "made"), (D, "just for you")], m="heart", pal="sage", my=170, ms=.9),
    dict(s="handmade-with-love-for-you", n="Handmade with love, for you", t=[(C, "handmade"), (S, "with love"), (C, "for you")], m="comb_heart", pal="cream", lay="frame", ms=.55, my=160, tt=250),
    dict(s="made-by-hand-sent-with-love", n="Made by hand, sent with love", t=[(C, "made by hand"), (S, "sent with love")], m="hearts", pal="beige", my=170),
    dict(s="packed-with-love", n="Packed with love, thank you", t=[(S, "packed with love"), (C, "thank you")], m="comb_heart", pal="blush", my=170, tt=330),
    dict(s="handmade-in-our-little-hive", n="Handmade in our little hive, thank you", t=[(C, "handmade in"), (SE, "our little hive"), (C, "thank you")], m="hive", pal="mint", my=160, tt=310, tb=505, ms=.85),
    # hope you love it
    dict(s="hope-it-makes-you-smile", n="Hope this makes you smile", t=[(C, "hope this"), (S, "makes you smile")], m="sun", pal="cream", my=165),
    dict(s="hope-it-brings-a-smile", n="Hope it brings a smile, thank you", t=[(C, "thank you!"), (S, "hope it brings"), (S, "a smile")], m="daisy", pal="butter", my=140, ms=.75, tt=265, tb=500),
    dict(s="we-hope-you-love-it", n="We hope you love it", t=[(C, "we hope"), (D, "you love it")], m="heart", pal="lavender", my=170, ms=.9),
    dict(s="love-it-as-much", n="Hope you love it as much as we loved making it", t=[(C, "hope you love it"), (S, "as much as we"), (C, "loved making it")], m="hearts", pal="cream", my=140, tt=255, tb=505, ms=.8),
    dict(s="so-glad-you-found-us", n="So glad you found us", t=[(S, "so glad"), (C, "you found us")], m="flower_bee", pal="blue", my=170),
    dict(s="thanks-for-stopping-by", n="Thanks for stopping by our hive", t=[(C, "thanks for stopping by"), (S, "our hive")], m="hive", pal="beige", my=185, tt=345),
    dict(s="lucky-to-have-you", n="Lucky to have you, thank you", t=[(S, "lucky to have you"), (C, "thank you")], m="clover", pal="cream", my=170),
    dict(s="thank-you-sunshine", n="Thank you, sunshine", t=[(C, "thank you,"), (S, "sunshine")], m="sun", pal="ink", my=170),
    dict(s="thank-you-pure-gold", n="You're pure gold, thank you", t=[(CI, "pure gold"), (C, "thank you")], m=None, pal="ink", lay="drip"),
    dict(s="life-is-sweeter", n="Life is sweeter with you, thanks", t=[(CO, "life is sweeter"), (C, "with you · thanks")], m=None, pal="honey", lay="drip"),
    dict(s="thanks-for-the-sweet-support", n="Thanks for the sweet support", t=[(C, "thanks for the"), (S, "sweet support")], m="dipper", pal="mint", my=165),
    dict(s="thank-you-tea-and-honey", n="Thank you, from our kitchen table", t=[(C, "thank you, from our"), (S, "kitchen table")], m="teacup", pal="butter", my=175),
]


def main():
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    slugs = [d["s"] for d in DESIGNS]
    assert len(slugs) == len(set(slugs)), "two designs share a slug"
    pr = ROOT / "assets" / "print" / "_gift"
    ar = ROOT / "assets" / "art" / "_gift"
    pr.mkdir(parents=True, exist_ok=True)
    ar.mkdir(parents=True, exist_ok=True)
    meta, pics = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for d in DESIGNS:
            svg = pathlib.Path(tmp, d["s"] + ".svg")
            svg.write_text(render(d))
            png = pathlib.Path(tmp, d["s"] + ".png")
            subprocess.run(["rsvg-convert", "-w", "1200", "-h", "1200", str(svg), "-o", str(png)], check=True)
            im = Image.open(png).convert("RGB")
            im.save(pr / f"{d['s']}.jpg", "JPEG", quality=92, optimize=True)
            im.resize((600, 600), Image.LANCZOS).save(ar / f"{d['s']}.webp", "WEBP", quality=82)
            meta.append({"slug": d["s"], "title": d["n"], "bg": PAL[d["pal"]]["bg"]})
            pics.append((d["n"], im))
    txt = json.dumps(meta, indent=0, ensure_ascii=False) + "\n"
    (ROOT / "functions" / "gift-designs.json").write_text(txt)
    (ROOT / "admin" / "gift-designs.json").write_text(txt)   # Hive Admin's "Swap" picker reads this copy
    print(len(meta), "designs")
    if preview:
        out = pathlib.Path(preview)
        out.mkdir(parents=True, exist_ok=True)
        T, G, LAB = 300, 22, 44
        f = ImageFont.truetype(str(FONTS / "Jost-Medium.ttf"), 19)
        for k in range(0, len(pics), 25):
            chunk = pics[k:k + 25]
            W, H = 5 * T + 6 * G, 5 * (T + LAB) + 6 * G
            sheet = Image.new("RGB", (W, H), "#FFFFFF")
            dr = ImageDraw.Draw(sheet)
            for i, (name, im) in enumerate(chunk):
                x, y = G + (i % 5) * (T + G), G + (i // 5) * (T + LAB + G)
                sheet.paste(im.resize((T, T), Image.LANCZOS), (x, y))
                dr.rectangle([x - 1, y - 1, x + T, y + T], outline="#E8D6B3", width=1)
                dr.text((x + T / 2, y + T + 10), f"{k + i + 1}. {name}"[:34], fill=INK, font=f, anchor="ma")
            sheet.save(out / f"presentes-{k // 25 + 1}.png")


if __name__ == "__main__":
    main()

"""Themed styles for the Faith collections (Nov 2026): every religion gets the same range of looks as the Christian
set (wreath, stained glass, gold line art on a deep colour, soft landscapes, night sky, big original-script plaque,
retro sunburst, watercolour heart, sweet and simple, boho rainbow, farmhouse home blessing, botanical corners,
three words with symbols, patterned tile frame, illuminated page, big leaf, hanging scroll, harvest) plus a few
painted scenes. A theme sets the colours and emblems; the phrase sets the words.

Readability rule (Thiago, Nov 2026): it's a 2 x 2 in magnet, so the words lead. Main words are big, the small line is
never below ~44 px and the reference never below ~22 px (on 600 px); the art frames the words, never squeezes them.
"""
import math
import random

from fall_gouache_a import blooms, cast, catmull, finish, painted, pline, soft_glow, taper
from gouache import blob, blob_pts, ink, paper, smooth_open, wash
from storybook_classics_painted import ell_pts, pd, flourish, leaf_simple, rose_bloom, stars_field, gilt_fill
from faith_scenes import GLASS, pane, words, gilded, shadowed, challah, zellige_tile, lotus_flower, lily_pad
from faith_set import stack, wreath, olive_sprig, wheat, icon, lavender, laurel_arc, SAGE, OLIVE_L
from wise_words_painted import karst, mist_band
import faith_painted as FP
import holidays_gouache as hg
import textpath as TP

INK = "#3A2418"


def fit(t, font, size, w, wght=None, ls=0):
    return TP.fit(t, font, size, w, ls, wght)


def one(rows, font, size, w, wght=None):
    return min(fit(r, font, size, w, wght) for r in rows)


def scr(p, L=None):
    return p.get("script")


# ================================================================ emblems
def motif(name, D, cx, cy, s, col, col2=None, line=False):
    """A small emblem centred at (cx, cy), about 2*s across. line=True draws it as gold line art."""
    col2 = col2 or col
    sw = max(2.0, s * 0.06)
    st = f' fill="none" stroke="{col}" stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round"' if line else f' fill="{col}"'
    if name == "star":  # star of David
        def tri(rot):
            return " ".join(f"{cx + s * math.cos(math.radians(rot + i * 120)):.1f},{cy + s * math.sin(math.radians(rot + i * 120)):.1f}" for i in range(3))
        return (f'<polygon points="{tri(-90)}" fill="none" stroke="{col}" stroke-width="{s * 0.13:.1f}" stroke-linejoin="round"/>'
                f'<polygon points="{tri(90)}" fill="none" stroke="{col2}" stroke-width="{s * 0.13:.1f}" stroke-linejoin="round"/>')
    if name == "menorah":
        out = [f'<path d="M {cx} {cy + s * 0.9} V {cy - s * 0.5} M {cx - s * 0.45} {cy + s * 0.9} H {cx + s * 0.45}" stroke="{col}" stroke-width="{sw * 1.4:.1f}" stroke-linecap="round" fill="none"/>']
        for k in range(1, 4):
            r = s * 0.27 * k
            out.append(f'<path d="M {cx - r:.1f} {cy - s * 0.5:.1f} Q {cx - r:.1f} {cy + r * 0.9:.1f} {cx:.1f} {cy + r * 0.9:.1f} Q {cx + r:.1f} {cy + r * 0.9:.1f} {cx + r:.1f} {cy - s * 0.5:.1f}" stroke="{col}" stroke-width="{sw:.1f}" fill="none"/>')
        for k in range(-3, 4):
            x = cx + k * s * 0.27
            out.append(f'<path d="M {x:.1f} {cy - s * 0.95:.1f} c {s * 0.08:.1f} {s * 0.12:.1f} {s * 0.06:.1f} {s * 0.26:.1f} 0 {s * 0.3:.1f} c {-s * 0.06:.1f} {-s * 0.04:.1f} {-s * 0.08:.1f} {-s * 0.18:.1f} 0 {-s * 0.3:.1f} Z" fill="{col2}"/>')
            out.append(f'<rect x="{x - s * 0.05:.1f}" y="{cy - s * 0.62:.1f}" width="{s * 0.1:.1f}" height="{s * 0.12:.1f}" fill="{col}"/>')
        return "".join(out)
    if name == "hamsa":
        k = s / 40
        d = (f"M {cx} {cy + 40 * k} C {cx - 30 * k} {cy + 38 * k} {cx - 36 * k} {cy + 14 * k} {cx - 34 * k} {cy - 6 * k} L {cx - 40 * k} {cy - 16 * k} "
             f"Q {cx - 42 * k} {cy - 24 * k} {cx - 34 * k} {cy - 22 * k} L {cx - 24 * k} {cy - 10 * k} L {cx - 24 * k} {cy - 34 * k} Q {cx - 18 * k} {cy - 42 * k} {cx - 12 * k} {cy - 34 * k} "
             f"L {cx - 10 * k} {cy - 14 * k} L {cx - 6 * k} {cy - 40 * k} Q {cx} {cy - 48 * k} {cx + 6 * k} {cy - 40 * k} L {cx + 10 * k} {cy - 14 * k} L {cx + 12 * k} {cy - 34 * k} "
             f"Q {cx + 18 * k} {cy - 42 * k} {cx + 24 * k} {cy - 34 * k} L {cx + 24 * k} {cy - 10 * k} L {cx + 34 * k} {cy - 22 * k} Q {cx + 42 * k} {cy - 24 * k} {cx + 40 * k} {cy - 16 * k} "
             f"L {cx + 34 * k} {cy - 6 * k} C {cx + 36 * k} {cy + 14 * k} {cx + 30 * k} {cy + 38 * k} {cx} {cy + 40 * k} Z")
        return (f'<path d="{d}"{st}/>' + f'<ellipse cx="{cx}" cy="{cy + 12 * k:.1f}" rx="{11 * k:.1f}" ry="{6 * k:.1f}" fill="{col2 if not line else "none"}" stroke="{col2 if line else "#FFFFFF"}" stroke-width="{2 * k:.1f}"/>'
                f'<circle cx="{cx}" cy="{cy + 12 * k:.1f}" r="{3.5 * k:.1f}" fill="{col if line else "#FFFFFF"}"/>')
    if name == "crescent":
        m = D.nid()
        return (f'<defs><mask id="{m}"><rect width="600" height="600" fill="#fff"/><circle cx="{cx + s * 0.42:.1f}" cy="{cy - s * 0.18:.1f}" r="{s * 0.82:.1f}" fill="#000"/></mask></defs>'
                f'<circle cx="{cx}" cy="{cy}" r="{s}" fill="{col}" mask="url(#{m})"/>'
                f'<polygon points="{FP.star(cx + s * 0.62, cy - s * 0.16, s * 0.28, s * 0.12)}" fill="{col2}"/>')
    if name == "lantern":
        return FP.emblem_lantern(cx, cy, s, ("", "", "", "#3A2418", col, col2))
    if name == "niche":  # the lamp in the niche (light upon light)
        out = [f'<path d="M {cx - s * 0.7:.1f} {cy + s:.1f} V {cy - s * 0.2:.1f} Q {cx - s * 0.7:.1f} {cy - s:.1f} {cx:.1f} {cy - s * 1.1:.1f} Q {cx + s * 0.7:.1f} {cy - s:.1f} {cx + s * 0.7:.1f} {cy - s * 0.2:.1f} V {cy + s:.1f}" fill="none" stroke="{col}" stroke-width="{sw:.1f}"/>']
        out.append(f'<path d="M {cx} {cy - s * 0.75:.1f} V {cy - s * 0.35:.1f}" stroke="{col}" stroke-width="{sw * 0.7:.1f}"/>')
        out.append(soft_glow(D, cx, cy + s * 0.1, s * 0.8, "#FFE09A", 0.55))
        out.append(f'<path d="M {cx - s * 0.3:.1f} {cy - s * 0.35:.1f} L {cx + s * 0.3:.1f} {cy - s * 0.35:.1f} L {cx + s * 0.22:.1f} {cy + s * 0.25:.1f} Q {cx:.1f} {cy + s * 0.42:.1f} {cx - s * 0.22:.1f} {cy + s * 0.25:.1f} Z" fill="none" stroke="{col}" stroke-width="{sw:.1f}"/>')
        out.append(f'<path d="M {cx} {cy - s * 0.2:.1f} c {s * 0.1:.1f} {s * 0.12:.1f} {s * 0.08:.1f} {s * 0.24:.1f} 0 {s * 0.3:.1f} c {-s * 0.08:.1f} {-s * 0.06:.1f} {-s * 0.1:.1f} {-s * 0.18:.1f} 0 {-s * 0.3:.1f} Z" fill="{col2}"/>')
        return "".join(out)
    if name == "diya":
        if line:
            return (f'<path d="M {cx - s:.1f} {cy:.1f} Q {cx:.1f} {cy + s * 0.15:.1f} {cx + s * 0.7:.1f} {cy - s * 0.15:.1f} L {cx + s:.1f} {cy - s * 0.25:.1f} Q {cx + s * 0.8:.1f} {cy + s * 0.65:.1f} {cx:.1f} {cy + s * 0.65:.1f} Q {cx - s * 0.9:.1f} {cy + s * 0.65:.1f} {cx - s:.1f} {cy:.1f} Z"{st}/>'
                    f'<path d="M {cx + s * 0.72:.1f} {cy - s * 0.3:.1f} c {s * 0.25:.1f} {-s * 0.3:.1f} {s * 0.12:.1f} {-s * 0.6:.1f} {-s * 0.04:.1f} {-s * 0.8:.1f} c 0 {s * 0.3:.1f} {-s * 0.25:.1f} {s * 0.45:.1f} {s * 0.04:.1f} {s * 0.8:.1f} Z" fill="{col2}"/>')
        return FP.emblem_diya(cx, cy, s, ("", "", "", "#3A2418", col, col2))
    if name == "lotus":
        if line:
            out = []
            for ang, ln in ((-60, 0.7), (60, 0.7), (-30, 0.9), (30, 0.9), (0, 1.0)):
                L = s * ln
                d = f"M {cx} {cy} C {cx - s * 0.3:.1f} {cy - L * 0.4:.1f} {cx - s * 0.18:.1f} {cy - L * 0.85:.1f} {cx} {cy - L:.1f} C {cx + s * 0.18:.1f} {cy - L * 0.85:.1f} {cx + s * 0.3:.1f} {cy - L * 0.4:.1f} {cx} {cy} Z"
                out.append(f'<path d="{d}" transform="rotate({ang} {cx} {cy})"{st}/>')
            out.append(f'<path d="M {cx - s:.1f} {cy + s * 0.12:.1f} Q {cx} {cy + s * 0.4:.1f} {cx + s:.1f} {cy + s * 0.12:.1f}"{st}/>')
            return "".join(out)
        return FP.emblem_lotus(cx, cy + s * 0.4, s, ("", "", "", "#3A2418", col, col2))
    if name == "wheel":
        return FP.emblem_wheel(cx, cy, s * 0.8, ("", "", "", col, col, col))
    if name == "leaf":  # bodhi leaf
        d = (f"M {cx} {cy + s:.1f} C {cx - s * 0.2:.1f} {cy + s * 0.6:.1f} {cx - s * 0.95:.1f} {cy + s * 0.3:.1f} {cx - s * 0.8:.1f} {cy - s * 0.3:.1f} "
             f"C {cx - s * 0.65:.1f} {cy - s * 0.8:.1f} {cx - s * 0.1:.1f} {cy - s * 0.8:.1f} {cx:.1f} {cy - s * 1.3:.1f} "
             f"C {cx + s * 0.1:.1f} {cy - s * 0.8:.1f} {cx + s * 0.65:.1f} {cy - s * 0.8:.1f} {cx + s * 0.8:.1f} {cy - s * 0.3:.1f} "
             f"C {cx + s * 0.95:.1f} {cy + s * 0.3:.1f} {cx + s * 0.2:.1f} {cy + s * 0.6:.1f} {cx} {cy + s:.1f} Z")
        v = "".join(f'<path d="M {cx} {cy + s * (0.6 - i * 0.35):.1f} q {sg * s * 0.3:.1f} {-s * 0.1:.1f} {sg * s * 0.55:.1f} {-s * 0.4:.1f}" fill="none" stroke="{col2 if not line else col}" stroke-width="{sw * 0.6:.1f}" opacity="0.8"/>' for i in range(3) for sg in (-1, 1))
        return f'<path d="{d}"{st}/>' + f'<path d="M {cx} {cy + s * 1.2:.1f} V {cy - s * 1.1:.1f}" stroke="{col2 if not line else col}" stroke-width="{sw * 0.7:.1f}"/>' + v
    if name == "dove":
        return FP.emblem_dove(cx, cy, s, ("", "", "", "#3A2418", col, col2))
    if name == "candle":
        return (f'<path d="M {cx} {cy - s:.1f} c {s * 0.16:.1f} {s * 0.2:.1f} {s * 0.14:.1f} {s * 0.42:.1f} 0 {s * 0.5:.1f} c {-s * 0.14:.1f} {-s * 0.08:.1f} {-s * 0.16:.1f} {-s * 0.3:.1f} 0 {-s * 0.5:.1f} Z" fill="{col2}"/>'
                f'<rect x="{cx - s * 0.16:.1f}" y="{cy - s * 0.42:.1f}" width="{s * 0.32:.1f}" height="{s * 1.3:.1f}" rx="3"{st}/>')
    if name == "book":
        return (f'<path d="M {cx} {cy - s * 0.4:.1f} Q {cx - s * 0.5:.1f} {cy - s * 0.7:.1f} {cx - s:.1f} {cy - s * 0.5:.1f} V {cy + s * 0.5:.1f} Q {cx - s * 0.5:.1f} {cy + s * 0.3:.1f} {cx} {cy + s * 0.6:.1f} Q {cx + s * 0.5:.1f} {cy + s * 0.3:.1f} {cx + s:.1f} {cy + s * 0.5:.1f} V {cy - s * 0.5:.1f} Q {cx + s * 0.5:.1f} {cy - s * 0.7:.1f} {cx} {cy - s * 0.4:.1f} Z M {cx} {cy - s * 0.4:.1f} V {cy + s * 0.6:.1f}" fill="none" stroke="{col}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
                + "".join(f'<path d="M {cx + sg * s * 0.18:.1f} {cy - s * (0.25 - i * 0.2):.1f} l {sg * s * 0.6:.1f} {-s * 0.06:.1f}" stroke="{col}" stroke-width="{sw * 0.5:.1f}" opacity="0.7"/>' for i in range(4) for sg in (-1, 1)))
    if name == "ninestar":
        return f'<polygon points="{FP.star(cx, cy, s, s * 0.62, 9)}"{st}/>' + (f'<polygon points="{FP.star(cx, cy, s * 0.55, s * 0.34, 9)}" fill="{col2}"/>' if not line else "")
    if name == "yinyang":
        r = s
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF6EC" stroke="{col}" stroke-width="{sw:.1f}"/>'
                f'<path d="M {cx} {cy - r} A {r} {r} 0 0 1 {cx} {cy + r} A {r / 2} {r / 2} 0 0 1 {cx} {cy} A {r / 2} {r / 2} 0 0 0 {cx} {cy - r} Z" fill="{col}"/>'
                f'<circle cx="{cx}" cy="{cy - r / 2}" r="{r * 0.14:.1f}" fill="{col}"/><circle cx="{cx}" cy="{cy + r / 2}" r="{r * 0.14:.1f}" fill="#FBF6EC"/>')
    if name == "globe":
        return (f'<circle cx="{cx}" cy="{cy}" r="{s}" fill="none" stroke="{col}" stroke-width="{sw:.1f}"/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="{s * 0.45:.1f}" ry="{s}" fill="none" stroke="{col}" stroke-width="{sw * 0.7:.1f}"/>'
                f'<path d="M {cx - s} {cy} H {cx + s} M {cx - s * 0.87:.1f} {cy - s * 0.5:.1f} H {cx + s * 0.87:.1f} M {cx - s * 0.87:.1f} {cy + s * 0.5:.1f} H {cx + s * 0.87:.1f}" stroke="{col}" stroke-width="{sw * 0.7:.1f}"/>')
    if name == "sun":
        out = [f'<circle cx="{cx}" cy="{cy}" r="{s * 0.45:.1f}"{st}/>']
        for i in range(12):
            a = math.radians(i * 30)
            out.append(f'<path d="M {cx + s * 0.62 * math.cos(a):.1f} {cy + s * 0.62 * math.sin(a):.1f} L {cx + s * math.cos(a):.1f} {cy + s * math.sin(a):.1f}" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
        return "".join(out)
    if name == "sword":  # Ogum
        return (f'<path d="M {cx} {cy - s:.1f} L {cx + s * 0.1:.1f} {cy + s * 0.35:.1f} L {cx - s * 0.1:.1f} {cy + s * 0.35:.1f} Z"{st}/>'
                f'<path d="M {cx - s * 0.4:.1f} {cy + s * 0.4:.1f} H {cx + s * 0.4:.1f} M {cx} {cy + s * 0.4:.1f} V {cy + s * 0.85:.1f}" stroke="{col2}" stroke-width="{sw * 1.4:.1f}" stroke-linecap="round"/>'
                f'<circle cx="{cx}" cy="{cy + s * 0.95:.1f}" r="{s * 0.08:.1f}" fill="{col2}"/>')
    if name == "oxe":  # Xangô's double axe: two curved blades on a short handle
        blade = lambda sg: (f'<path d="M {cx} {cy - s * 0.55:.1f} C {cx + sg * s * 0.35:.1f} {cy - s * 0.75:.1f} {cx + sg * s * 0.95:.1f} {cy - s * 1.0:.1f} {cx + sg * s * 0.98:.1f} {cy - s * 0.92:.1f} '
                            f'C {cx + sg * s * 0.8:.1f} {cy - s * 0.5:.1f} {cx + sg * s * 0.8:.1f} {cy - s * 0.1:.1f} {cx + sg * s * 0.98:.1f} {cy + s * 0.12:.1f} '
                            f'C {cx + sg * s * 0.6:.1f} {cy + s * 0.05:.1f} {cx + sg * s * 0.3:.1f} {cy - s * 0.1:.1f} {cx} {cy - s * 0.2:.1f} Z"{st}/>')
        return (f'<path d="M {cx} {cy - s * 0.9:.1f} V {cy + s:.1f}" stroke="{col2}" stroke-width="{sw * 1.3:.1f}" stroke-linecap="round"/>' + blade(-1) + blade(1)
                + f'<circle cx="{cx}" cy="{cy - s * 0.95:.1f}" r="{s * 0.1:.1f}" fill="{col}"/>')
    if name == "bow":  # Oxóssi's ofá
        return (f'<path d="M {cx - s * 0.7:.1f} {cy + s * 0.7:.1f} Q {cx - s * 0.9:.1f} {cy - s * 0.6:.1f} {cx + s * 0.2:.1f} {cy - s * 0.9:.1f}" fill="none" stroke="{col}" stroke-width="{sw * 1.4:.1f}" stroke-linecap="round"/>'
                f'<path d="M {cx - s * 0.7:.1f} {cy + s * 0.7:.1f} L {cx + s * 0.2:.1f} {cy - s * 0.9:.1f}" stroke="{col}" stroke-width="{sw * 0.5:.1f}"/>'
                f'<path d="M {cx - s * 0.9:.1f} {cy + s * 0.2:.1f} L {cx + s * 0.8:.1f} {cy - s * 0.4:.1f} M {cx + s * 0.8:.1f} {cy - s * 0.4:.1f} l {-s * 0.22:.1f} {-s * 0.02:.1f} M {cx + s * 0.8:.1f} {cy - s * 0.4:.1f} l {-s * 0.12:.1f} {s * 0.18:.1f}" stroke="{col2}" stroke-width="{sw:.1f}" stroke-linecap="round"/>')
    if name == "bolt":  # Iansã
        return f'<path d="M {cx + s * 0.15:.1f} {cy - s:.1f} L {cx - s * 0.45:.1f} {cy + s * 0.1:.1f} L {cx - s * 0.02:.1f} {cy + s * 0.1:.1f} L {cx - s * 0.2:.1f} {cy + s:.1f} L {cx + s * 0.5:.1f} {cy - s * 0.2:.1f} L {cx + s * 0.06:.1f} {cy - s * 0.2:.1f} Z"{st}/>'
    if name == "mirror":  # Oxum's abebé
        return (f'<circle cx="{cx}" cy="{cy - s * 0.25:.1f}" r="{s * 0.62:.1f}" fill="none" stroke="{col}" stroke-width="{sw * 1.3:.1f}"/>'
                f'<circle cx="{cx}" cy="{cy - s * 0.25:.1f}" r="{s * 0.4:.1f}" fill="{col2}" opacity="0.6"/>'
                + "".join(f'<circle cx="{cx + s * 0.62 * math.cos(math.radians(a)):.1f}" cy="{cy - s * 0.25 + s * 0.62 * math.sin(math.radians(a)):.1f}" r="{s * 0.07:.1f}" fill="{col}"/>' for a in range(0, 360, 30))
                + f'<path d="M {cx} {cy + s * 0.37:.1f} V {cy + s:.1f}" stroke="{col}" stroke-width="{sw * 1.6:.1f}" stroke-linecap="round"/>')
    if name == "waves":  # Iemanjá
        out = [f'<polygon points="{FP.star(cx, cy - s * 0.6, s * 0.3, s * 0.13)}" fill="{col2}"/>']
        for k in range(3):
            y = cy + k * s * 0.32
            out.append(f'<path d="M {cx - s:.1f} {y:.1f} q {s * 0.25:.1f} {-s * 0.25:.1f} {s * 0.5:.1f} 0 t {s * 0.5:.1f} 0 t {s * 0.5:.1f} 0 t {s * 0.5:.1f} 0" fill="none" stroke="{col}" stroke-width="{sw * 1.2:.1f}" stroke-linecap="round"/>')
        return "".join(out)
    if name == "cowrie":  # búzios
        out = []
        for k, (dx, dy, a) in enumerate(((-0.45, 0.1, -20), (0.45, 0.1, 20), (0, -0.35, 0))):
            x, y = cx + dx * s, cy + dy * s
            out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{s * 0.3:.1f}" ry="{s * 0.42:.1f}" transform="rotate({a} {x:.1f} {y:.1f})" fill="#FFF8EC" stroke="{col}" stroke-width="{sw:.1f}"/>')
            out.append(f'<path d="M {x:.1f} {y - s * 0.3:.1f} V {y + s * 0.3:.1f}" transform="rotate({a} {x:.1f} {y:.1f})" stroke="{col}" stroke-width="{sw * 0.8:.1f}"/>')
            for j in range(-2, 3):
                out.append(f'<path d="M {x - s * 0.06:.1f} {y + j * s * 0.1:.1f} h {s * 0.12:.1f}" transform="rotate({a} {x:.1f} {y:.1f})" stroke="{col}" stroke-width="{sw * 0.5:.1f}"/>')
        return "".join(out)
    if name == "twins":
        return icon("heart", cx - s * 0.42, cy, s * 0.06 * 10, col) + icon("heart", cx + s * 0.42, cy, s * 0.06 * 10, col2)
    if name == "spiral":
        pts = [(cx + s * 0.08 * t * math.cos(t), cy + s * 0.08 * t * math.sin(t)) for t in [i * 0.3 for i in range(42)]]
        return f'<path d="{smooth_open(pts)}" fill="none" stroke="{col}" stroke-width="{sw:.1f}" stroke-linecap="round"/>'
    if name == "crossroads":
        return (f'<path d="M {cx - s} {cy - s} L {cx + s} {cy + s} M {cx + s} {cy - s} L {cx - s} {cy + s}" stroke="{col}" stroke-width="{sw * 1.6:.1f}" stroke-linecap="round"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{s * 0.22:.1f}" fill="{col2}"/>')
    if name == "pomegranate":
        return (f'<path d="{blob(cx, cy + s * 0.1, s * 0.75, s * 0.72, 3, 0.05, 16)}" fill="{col}"/>'
                f'<path d="M {cx - s * 0.22:.1f} {cy - s * 0.55:.1f} L {cx - s * 0.12:.1f} {cy - s * 0.85:.1f} L {cx:.1f} {cy - s * 0.65:.1f} L {cx + s * 0.12:.1f} {cy - s * 0.85:.1f} L {cx + s * 0.22:.1f} {cy - s * 0.55:.1f} Z" fill="{col}"/>'
                f'<ellipse cx="{cx - s * 0.25:.1f}" cy="{cy - s * 0.1:.1f}" rx="{s * 0.16:.1f}" ry="{s * 0.24:.1f}" fill="#FFFFFF" opacity="0.25"/>'
                f'<path d="M {cx + s * 0.5:.1f} {cy - s * 0.6:.1f} q {s * 0.3:.1f} {-s * 0.3:.1f} {s * 0.5:.1f} {-s * 0.1:.1f} q {-s * 0.3:.1f} {s * 0.2:.1f} {-s * 0.5:.1f} {s * 0.1:.1f} Z" fill="{col2}"/>')
    if name == "feather":  # peacock feather
        out = [f'<path d="M {cx - s * 0.3:.1f} {cy + s:.1f} Q {cx - s * 0.1:.1f} {cy:.1f} {cx + s * 0.15:.1f} {cy - s * 0.85:.1f}" fill="none" stroke="{col}" stroke-width="{sw * 0.7:.1f}"/>']
        for i in range(14):
            t = i / 13
            x, y = cx - s * 0.3 + t * s * 0.45, cy + s - t * s * 1.85
            out.append(f'<path d="M {x:.1f} {y:.1f} l {-s * 0.3:.1f} {-s * 0.08:.1f} M {x:.1f} {y:.1f} l {s * 0.3:.1f} {-s * 0.12:.1f}" stroke="{col}" stroke-width="{sw * 0.4:.1f}" opacity="0.7"/>')
        out.append(f'<ellipse cx="{cx + s * 0.12:.1f}" cy="{cy - s * 0.65:.1f}" rx="{s * 0.3:.1f}" ry="{s * 0.38:.1f}" fill="{col2}" opacity="0.9"/>')
        out.append(f'<ellipse cx="{cx + s * 0.12:.1f}" cy="{cy - s * 0.62:.1f}" rx="{s * 0.15:.1f}" ry="{s * 0.2:.1f}" fill="#2A5AB0"/>')
        return "".join(out)
    if name == "glyph":  # handled by the caller
        return ""
    if name == "fu":
        return ""
    return icon("heart", cx, cy, s / 14, col)


def glyph(text, font, D, cx, cy, size, col, gilt=False):
    """A script glyph (ॐ, ੴ, 道 ...) centred on (cx, cy)."""
    if gilt:
        return gilded(D, cx, cy + size * 0.35, text, font, size, max_w=999)
    return TP.path(text, cx, cy + size * 0.35, font, size, col)


def emblem(th, D, cx, cy, s, col, col2=None, line=False, name=None):
    name = name or th["motif"]
    if name.startswith("glyph:"):
        _, font, ch = name.split(":", 2)
        return glyph(ch, font, D, cx, cy, s * 1.6, col, gilt=not line and col == "gilt")
    return motif(name, D, cx, cy, s, col, col2, line)


# ================================================================ text helpers
def wrap2(t, font, size, w, floor=0.8):
    """Keep a small line readable: if it would shrink below 80 % of its size, break it into two lines."""
    if fit(t, font, size, w) >= size * floor or " " not in t:
        return [t]
    ws = t.split(" ")
    best = min(range(1, len(ws)), key=lambda i: abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:]))))
    return [" ".join(ws[:best]), " ".join(ws[best:])]

def block(p, th, L, top, bottom, main_font="playfair", main_size=80, main_col=None, sub_font="cormorant", sub_size=48, sub_col=None,
          ref_font="cinzel", ref_size=23, ref_col=None, max_w=470, script=True, script_size=64, script_col=None, gilt_script=None, D=None,
          main_wght=700, lead=1.04, shadow=None, upper=False, ls_main=0):
    rows, sub, ref = p[L]
    main_col = main_col or th["ink"]
    main_size = p.get("main_size", main_size)
    script_size = p.get("script_size", script_size)
    fs = one([r.upper() if upper else r for r in rows], main_font, main_size, max_w, main_wght if main_font in ("playfair", "cinzel", "josefin", "jost") else None)
    items = []
    if script and p.get("script"):
        sc = p["script"]
        sfont = th.get("sfont", "hebrew")
        kw = {"max_w": max_w, "lead": 1.25 if sfont != "arabic" else 1.5, "base": 0.78 if sfont != "arabic" else 0.66}
        if gilt_script and D is not None:
            kw.update({"gilt": D, "dop": 0.45})
        items.append((sc, sfont, script_size, script_col or th["acc"], kw))
    for r in rows:
        kw = {"wght": main_wght if main_font in ("playfair", "cinzel", "josefin", "jost") else None, "lead": lead, "ls": ls_main}
        if shadow:
            kw["shadow"] = shadow
        items.append((r.upper() if upper else r, main_font, fs, main_col, kw))
    if sub:
        for part in wrap2(sub, sub_font, sub_size, max_w - 20):
            items.append((part, sub_font, sub_size, sub_col or th["acc"], {"max_w": max_w - 20, "lead": 1.2}))
    if ref:
        items.append((ref, ref_font, ref_size, ref_col or th["ink"], {"ls": 4, "wght": 600 if ref_font in ("cinzel", "jost", "josefin") else None, "max_w": 420, "lead": 1.7, "base": 0.72}))
    return stack(items, 300, top, bottom)


# ================================================================ styles
def s_plaque(D, p, th, L, slug, col):
    rows, sub, ref = p[L]
    lines = [(rows[0], "playfair", 78, "ink", 700)] + [(r, "cinzel", 62, "ink", 700) for r in rows[1:]]
    script = (p["script"], th.get("sfont", "hebrew"), 72 if th.get("sfont") == "arabic" else 92) if p.get("script") else None
    em = (lambda pal, uid, cx, cy, f=1: emblem(th, D, cx, cy, 30 * f, pal[4], pal[3])) if not script else None
    FP.plaque(slug, "christ", None, lines, ref, em, script=script, sub=sub, emblem_y=86 if em else None,
              script_h=1.5 if th.get("sfont") == "arabic" else 1.15, script_base=0.68 if th.get("sfont") == "arabic" else 0.82,
              dest=col, pal=th["plaque"])
    return None


def s_wreath(D, p, th, L, slug, col):
    out = [paper(D.nid(), th["paper"], "#9A8A70", 51, 1.0)]
    out.append(blooms(52, th["blooms"], 7, (40, 40, 560, 560), r=(60, 140), op=(0.15, 0.3)))
    fl = [(a, 30 if k % 2 == 0 else 22, th["flowers"][k % len(th["flowers"])]) for k, a in enumerate((130, 185, 240, 295, 350, 410))]
    out.append(wreath(D, 300, 296, 232, 53, fl, th.get("leaves", SAGE), arc=(112, 428), small=th.get("small", ("#FFFFFF", "#F6D86A", "#C8B8E8")), ribbon=th.get("ribbon", ("#E8A8A0", "#D88A86"))))
    out.append(block(p, th, L, 150, 440, main_size=96, max_w=340, sub_size=50, script_size=56, shadow=th.get("glow", "#FFFFFF")))
    return finish(D, out, 56, INK, 0.6)


def s_glass(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#D8C6A4", "#6A5434", 31, 1.4)]
    for r in range(13):
        off = 0 if r % 2 else 60
        for c in range(-1, 6):
            out.append(f'<path d="{hg.org_rect(c * 120 + off + 2, r * 48 + 2, 116, 44, 31 + r * 7 + c, 0.8, 8, 2)}" fill="{random.Random(r * 9 + c).choice(["#D2BE98", "#CDB892", "#D8C6A2", "#C8B28A"])}" stroke="#A89270" stroke-width="1.5"/>')
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF4D8", 0.4), (1, "#3A2810", 0.45)], cx=0.5, cy=0.4, r=0.8)}"/>')
    cx, top, bot, half, sp = 300, 40, 404, 178, 196
    out.append('<g transform="translate(300 30) scale(0.8) translate(-300 -40)">')
    pts = [(cx + half * math.cos(math.pi + math.pi * i / 24), sp + (sp - top) * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
    if th.get("arch") == "pointed":
        pts = []
        for i in range(25):
            t = i / 24
            if t <= 0.5:
                a = math.pi / 2 * (t / 0.5)
                pts.append((cx - half + half * (1 - math.cos(a)) * 0.98, sp - (sp - top) * math.sin(a)))
            else:
                a = math.pi / 2 * ((1 - t) / 0.5)
                pts.append((cx + half - half * (1 - math.cos(a)) * 0.98, sp - (sp - top) * math.sin(a)))
    win = [(cx - half, bot)] + pts + [(cx + half, bot)]
    outer = [(cx + (x - cx) * 1.09, (sp + (y - sp) * 1.09) if y < bot else bot) for x, y in win]
    out.append(f'<path d="{pd(outer)}" fill="#B8A07A" stroke="#7A6440" stroke-width="3"/>')
    cid = D.clip(f'<path d="{pd(win)}"/>')
    art = ['<rect width="600" height="600" fill="#1A1A2A"/>']
    ox, oy = cx, 220
    rays = 12
    gc = th["glass"]
    rings = ((0, 80, ["gold", "white"]), (80, 150, [gc[0], "gold"]), (150, 230, [gc[1], gc[2]]), (230, 420, [gc[2], gc[0], gc[1]]))
    for ring, (r0, r1, cols) in enumerate(rings):
        for i in range(rays):
            a0 = math.tau * (i + (0.5 if ring % 2 else 0)) / rays
            a1 = math.tau * (i + 1 + (0.5 if ring % 2 else 0)) / rays
            q = [(ox + r0 * math.cos(a0), oy + r0 * math.sin(a0)), (ox + r1 * math.cos(a0), oy + r1 * math.sin(a0)),
                 (ox + r1 * math.cos(a1), oy + r1 * math.sin(a1)), (ox + r0 * math.cos(a1), oy + r0 * math.sin(a1))]
            art.append(pane(D, q, cols[i % len(cols)], 40 + ring * 20 + i))
    lead = [f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="#1E1A18" stroke-width="5"/>' for _, r, _ in rings[:3]]
    for i in range(rays * 2):
        a = math.tau * i / (rays * 2)
        r0 = 80
        lead.append(f'<path d="M {ox + r0 * math.cos(a):.1f} {oy + r0 * math.sin(a):.1f} L {ox + 420 * math.cos(a):.1f} {oy + 420 * math.sin(a):.1f}" stroke="#1E1A18" stroke-width="4.5"/>')
    art.append("".join(lead))
    art.append(f'<circle cx="{ox}" cy="{oy}" r="78" fill="{D.rad([(0, "#FFFFFF"), (1, "#FFF0C0")])}"/>')
    art.append(emblem(th, D, ox, oy, 56, th["glass_motif"], "#E8B440"))
    art.append(f'<rect width="600" height="600" fill="{D.lin([(0, "#FFFFFF", 0.25), (0.5, "#FFFFFF", 0), (1, "#000000", 0.15)], 0, 0, 1, 1)}"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<path d="{pd(win)}" fill="none" stroke="#1E1A18" stroke-width="6"/>')
    out.append(f'<path d="{hg.org_rect(cx - half - 30, bot + 2, (half + 30) * 2, 22, 3, 0.6, 10, 2)}" fill="#C8B28A" stroke="#7A6440" stroke-width="2.5"/>')
    out.append('</g>')
    rows, sub, ref = p[L]
    out.append(block(p, th, L, 352, 590, main_font="cinzel", main_size=60, main_col="#3A2410", max_w=520, sub_size=40, sub_col="#5A3A1A",
                     ref_size=23, ref_col="#4A3418", script=False, shadow="#FFF4DA"))
    return finish(D, out, 32)


def s_line(D, p, th, L, slug, col):
    deep = th["deep"]
    out = [f'<rect width="600" height="600" fill="{deep}"/>', paper(D.nid(), deep, "#000000", 91, 1.0)]
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, hg.lt(deep, 0.12), 0.9), (1, hg.dk(deep, 0.4), 0.9)], cx=0.5, cy=0.62, r=0.7)}"/>')
    g = gilt_fill(D, 300, 520)
    out.append(f'<rect x="30" y="30" width="540" height="540" rx="6" fill="none" stroke="{g}" stroke-width="2"/><rect x="40" y="40" width="520" height="520" rx="4" fill="none" stroke="{g}" stroke-width="0.8"/>')
    out.append(soft_glow(D, 300, 470, 110, "#F6C86A", 0.25))
    out.append(emblem(th, D, 300, 478, 58, "#E8C46A", "#F6C86A", line=True, name=p.get("motif") or th["line_motif"]))
    out.append(block(p, th, L, 52, 400, main_size=76, main_col="#F6E8C8", sub_col="#E8C878", ref_col="#C8A860", script_col="#E8C46A",
                     gilt_script=True, D=D, max_w=480))
    return finish(D, out, 92, "#000000", 0.5)


LAND = {
    "mountains": ([("#B8C4D6", 0.7), ("#8EA0B8", 0.75), ("#6A7E98", 0.8)], ("#E6ECF2", "#F6F2EA"), "#34445E"),
    "dunes": ([("#F2D2A4", 0.75), ("#E2B27A", 0.8), ("#C88E56", 0.85)], ("#F8D8B8", "#FBEEDC"), "#5A3218"),
    "sea": ([("#A8CCE0", 0.7), ("#6EA4C8", 0.8), ("#3E78A8", 0.85)], ("#DCECF6", "#F4F8FA"), "#1E3E66"),
    "hills": ([("#C8D6A8", 0.7), ("#9EB878", 0.78), ("#6E9050", 0.85)], ("#F2EAD0", "#FAF6EA"), "#3A4A22"),
    "dawn": ([("#E8C8C8", 0.7), ("#C8A0B0", 0.78), ("#8A6A8A", 0.85)], ("#F8D8C8", "#FCF0E6"), "#4A2A44"),
}


def s_land(D, p, th, L, slug, col):
    kind = p.get("land") or th.get("land", "mountains")
    layers, skyc, txt = LAND[kind]
    out = [paper(D.nid(), skyc[1], "#8A8A90", 101, 0.9)]
    out.append(f'<rect width="600" height="600" fill="{D.lin([(0, skyc[0], 0.95), (0.55, skyc[1], 0), (1, skyc[1], 0)])}"/>')
    out.append(blooms(102, [skyc[0], "#FFFFFF"], 5, (0, 0, 600, 330), r=(80, 160), op=(0.2, 0.35)))
    if kind in ("dunes", "dawn", "hills"):
        out.append(soft_glow(D, 440, 330, 120, "#FFE6B0", 0.7))
        out.append(f'<circle cx="440" cy="330" r="30" fill="#FFF2D0" opacity="0.9"/>')
    shapes = {"mountains": [[(-20, 360), (80, 300), (150, 322), (240, 262), (330, 318), (420, 280), (520, 312), (620, 290)],
                            [(-20, 380), (60, 340), (170, 356), (260, 318), (360, 350), (470, 324), (620, 352)],
                            [(-20, 396), (120, 370), (250, 388), (380, 364), (520, 384), (620, 372)]],
              "dunes": [[(-20, 370), (120, 330), (260, 352), (420, 320), (620, 350)],
                        [(-20, 420), (160, 380), (330, 408), (480, 372), (620, 400)],
                        [(-20, 480), (140, 440), (300, 470), (460, 430), (620, 460)]],
              "sea": [[(-20, 380), (620, 380)], [(-20, 430), (150, 424), (300, 432), (450, 424), (620, 432)], [(-20, 500), (150, 492), (300, 504), (450, 492), (620, 502)]],
              "hills": [[(-20, 370), (120, 340), (260, 360), (400, 330), (620, 356)], [(-20, 420), (160, 390), (330, 412), (480, 384), (620, 404)], [(-20, 480), (140, 450), (300, 474), (460, 444), (620, 466)]],
              "dawn": [[(-20, 370), (120, 340), (260, 360), (400, 330), (620, 356)], [(-20, 410), (160, 390), (330, 402), (480, 384), (620, 400)], [(-20, 460), (140, 444), (300, 456), (460, 440), (620, 452)]]}[kind]
    for k, ((c, op), pts) in enumerate(zip(layers, shapes)):
        out.append(wash(smooth_open(pts) + " L 620 620 L -20 620 Z", c, 103 + k, 3, 1.6, op))
    if kind == "sea":
        for k in range(10):
            y = 400 + k * 18
            out.append(f'<path d="M {60 + (k * 53) % 200} {y} q 20 -6 40 0 t 40 0" fill="none" stroke="#FFFFFF" stroke-width="2" opacity="0.7"/>')
        out.append(f'<circle cx="460" cy="170" r="26" fill="#FFFDF4" opacity="0.9"/>')
    if kind == "mountains":
        out.append(f'<rect x="0" y="398" width="600" height="202" fill="{D.lin([(0, "#C8D4E2"), (1, "#EEF0F2")])}"/>')
    if p.get("land_motif"):
        out.append(emblem(th, D, 300, 520, 34, txt, th["acc"], name=p["land_motif"]))
    out.append(block(p, th, L, 36, {"mountains": 258, "dunes": 316, "sea": 360, "hills": 330, "dawn": 330}[kind], main_size=88, main_col=txt, sub_col=hg.lt(txt, 0.25), ref_col=hg.lt(txt, 0.3),
                     script_col=txt, max_w=480))
    return finish(D, out, 107, "#2A3448", 0.4)


def s_script(D, p, th, L, slug, col):
    """The original words, big and gilded, on a coloured ground with a patterned border."""
    deep = th["deep2"]
    out = [f'<rect width="600" height="600" fill="{deep}"/>', paper(D.nid(), deep, "#000000", 201, 0.8)]
    pat = th.get("pattern", "dots")
    rnd = random.Random(202)
    for i in range(0, 600, 40):
        for j in (0, 560):
            out.append(f'<rect x="{i + 6}" y="{j + 6}" width="28" height="28" rx="4" fill="none" stroke="#E8C46A" stroke-width="1.4" opacity="0.6"/>')
            out.append(f'<rect x="{j + 6}" y="{i + 6}" width="28" height="28" rx="4" fill="none" stroke="#E8C46A" stroke-width="1.4" opacity="0.6"/>')
            if pat == "dots":
                out.append(f'<circle cx="{i + 20}" cy="{j + 20}" r="4" fill="#E8C46A" opacity="0.7"/><circle cx="{j + 20}" cy="{i + 20}" r="4" fill="#E8C46A" opacity="0.7"/>')
            else:
                out.append(f'<polygon points="{FP.star(i + 20, j + 20, 9, 4, 8)}" fill="#E8C46A" opacity="0.7"/><polygon points="{FP.star(j + 20, i + 20, 9, 4, 8)}" fill="#E8C46A" opacity="0.7"/>')
    out.append(f'<rect x="48" y="48" width="504" height="504" rx="10" fill="{D.rad([(0, hg.lt(deep, 0.12)), (1, hg.dk(deep, 0.2))])}" stroke="#E8C46A" stroke-width="2"/>')
    big = p.get("big") or p.get("script")
    bfont = th.get("sfont", "hebrew") if not p.get("big_font") else p["big_font"]
    size = TP.fit(big, bfont, p.get("big_size", 170), 440)
    by = 250 if bfont != "arabic" else 230
    out.append(soft_glow(D, 300, by - size * 0.3, 200, "#F6D88A", 0.18))
    out.append(gilded(D, 300, by, big, bfont, size, max_w=440, deboss="#000000", dop=0.5))
    q = dict(p)
    q["script"] = None
    out.append(block(q, th, L, by + 30, 530, main_size=64, main_col="#FBF0D8", sub_col="#E8C878", ref_col="#E8C46A", max_w=450, sub_size=42))
    return finish(D, out, 203, "#000000", 0.4)


def s_night(D, p, th, L, slug, col):
    out = [f'<rect width="600" height="600" fill="{D.lin([(0, "#0E1838"), (0.7, "#24345E"), (1, "#3E4A74")])}"/>']
    out.append(stars_field(301, (0, 0, 600, 600), 90, cols=("#FFF6D8", "#DCE6FF", "#FFFFFF"), r=(0.6, 2.0)))
    out.append(soft_glow(D, 506, 86, 90, "#FFF0C0", 0.28))
    out.append(motif("crescent", D, 506, 86, 30, "#FFF0C0", "#FFF0C0") if th.get("moon", True) else "")
    out.append(f'<path d="M 0 540 Q 150 506 300 530 T 600 516 L 600 600 L 0 600 Z" fill="#0A1028" opacity="0.9"/>')
    if p.get("night_motif") or th.get("night_motif"):
        out.append(emblem(th, D, 300, 556, 26, "#F6C86A", "#F6C86A", name=p.get("night_motif") or th.get("night_motif")))
    out.append(block(p, th, L, 120, 510, main_size=84, main_col="#FBF0D8", sub_col="#E8C878", ref_col="#C8B080", script_col="#E8C46A",
                     gilt_script=True, D=D, max_w=470))
    return finish(D, out, 302, "#000000", 0.4)


def s_sunburst(D, p, th, L, slug, col):
    c = th.get("sun", ("#FBEFD8", "#F2B84A", "#EDA03C", "#E0823A", "#5A2E16", "#C2602A"))
    out = [f'<rect width="600" height="600" fill="{c[0]}"/>', paper(D.nid(), c[0], "#B08A50", 121, 0.8)]
    for i in range(18):
        a0, a1 = math.radians(180 + i * 10), math.radians(185 + i * 10)
        out.append(f'<path d="M 300 600 L {300 + 520 * math.cos(a0):.1f} {600 + 520 * math.sin(a0):.1f} L {300 + 520 * math.cos(a1):.1f} {600 + 520 * math.sin(a1):.1f} Z" fill="{c[1]}" opacity="0.3"/>')
    for r, cc in ((190, c[1]), (150, c[2]), (110, c[3])):
        out.append(f'<circle cx="300" cy="600" r="{r}" fill="{cc}"/>')
    for k in range(4):
        out.append(f'<path d="M 0 {560 + k * 10} L 600 {560 + k * 10}" stroke="{c[0]}" stroke-width="{4 - k * 0.6:.1f}"/>')
    out.append(block(p, th, L, 50, 400, main_font="dmserif", main_size=84, main_col=c[4], main_wght=None, sub_font="dancing", sub_size=58, sub_col=c[5],
                     ref_font="jost", ref_col=hg.dk(c[5], 0.2), script_col=c[5], max_w=480))
    return finish(D, out, 122, INK, 0.4)


def s_heart(D, p, th, L, slug, col):
    hc = th.get("heart", ("#FCF6F2", "#F2B8B4", "#E08A88", "#8A2E36"))
    out = [paper(D.nid(), hc[0], "#A08A80", 161, 0.8)]
    k, cx, cy = 12.5, 300, 300
    hd = (f"M {cx} {cy + 18 * k} C {cx - 30 * k} {cy - 2 * k} {cx - 24 * k} {cy - 24 * k} {cx - 8 * k} {cy - 20 * k} "
          f"Q {cx - 2 * k} {cy - 18 * k} {cx} {cy - 12 * k} Q {cx + 2 * k} {cy - 18 * k} {cx + 8 * k} {cy - 20 * k} "
          f"C {cx + 24 * k} {cy - 24 * k} {cx + 30 * k} {cy - 2 * k} {cx} {cy + 18 * k} Z")
    out.append(wash(hd, hc[1], 162, 4, 2.2, 0.55, edge=hc[2]))
    out.append(block(p, th, L, 120, 450, main_font="dancing", main_size=92, main_col=hc[3], main_wght=None, sub_size=44, sub_col=hg.dk(hc[3], 0.1),
                     ref_font="jost", ref_col=hc[3], script_col=hc[3], max_w=380, script_size=54))
    return finish(D, out, 165, INK, 0.3)


def s_cute(D, p, th, L, slug, col):
    c = th.get("cute", ("#F8E4DC", "#FDF4EE", "#6A2E3A", "#C8545A"))
    out = [f'<rect width="600" height="600" fill="{c[0]}"/>', paper(D.nid(), c[0], "#B08A80", 171, 0.6)]
    out.append(f'<circle cx="300" cy="300" r="236" fill="{c[1]}"/>')
    cols = th.get("cute_dots", ["#E07A6A", "#F2A65A", "#F2CF6A", "#9AC08A", "#7AAAD0", "#A88AC8"])
    for i in range(24):
        a = math.radians(-180 + i * 7.5 + 3.75)
        out.append(icon("heart", 300 + 204 * math.cos(a), 330 + 204 * math.sin(a), 0.75, cols[i % len(cols)]))
    out.append(block(p, th, L, 160, 470, main_font="dancing", main_size=104, main_col=c[2], main_wght=None, sub_size=44, sub_col=c[3],
                     ref_font="josefin", ref_col=c[3], script_col=c[3], max_w=380, script_size=52, lead=1.0))
    return finish(D, out, 172, INK, 0.25)


def s_rainbow(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#FBF3E6", "#B09070", 81, 0.8)]
    cols = p.get("rainbow") or th.get("rainbow", ["#C8643A", "#E2A15A", "#E9C98A", "#9AAE8A"])
    n = len(cols)
    w = 104 / n
    for i, c in enumerate(cols):
        r = 150 - i * w * 1.2
        out.append(f'<path d="M {300 - r:.1f} 260 A {r:.1f} {r:.1f} 0 0 1 {300 + r:.1f} 260" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    for x in (150, 450):
        out.append(f'<path d="M {x - 40} 266 a 18 18 0 0 1 22 -22 a 22 22 0 0 1 40 4 a 16 16 0 0 1 18 18 Z" fill="#FFFFFF" stroke="#E0D2BE" stroke-width="2"/>')
    rows, sub, ref = p[L]
    items = [(rows[0].upper(), "josefin", 70, "#5A3422", {"wght": 700, "ls": 4, "max_w": 500, "lead": 1.1})]
    for r in rows[1:]:
        items.append((r, "dancing", 80, cols[0], {"max_w": 480, "lead": 1.12}))
    if sub:
        for part in wrap2(sub, "cormorant", 44, 460):
            items.append((part, "cormorant", 44, "#6A4A32", {"max_w": 460, "lead": 1.18}))
    if ref:
        items.append((ref, "jost", 23, "#8A6A4A", {"ls": 6, "wght": 600, "lead": 1.6, "base": 0.7}))
    out.append(stack(items, 300, 290, 575))
    return finish(D, out, 82, INK, 0.4)


def s_house(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#F7F2E8", "#8A8070", 111, 0.8)]
    c = th.get("house_ink", "#2B2B2B")
    out.append(f'<rect x="28" y="28" width="544" height="544" rx="4" fill="none" stroke="{c}" stroke-width="2.4"/>')
    hx, hy = 300, 150
    out.append(f'<path d="M {hx - 62} {hy} L {hx} {hy - 52} L {hx + 62} {hy} M {hx - 50} {hy - 9} L {hx - 50} {hy + 58} L {hx + 50} {hy + 58} L {hx + 50} {hy - 9}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(f'<path d="M {hx - 11} {hy + 58} L {hx - 11} {hy + 22} Q {hx} {hy + 13} {hx + 11} {hy + 22} L {hx + 11} {hy + 58}" fill="none" stroke="{c}" stroke-width="3.4"/>')
    out.append(emblem(th, D, hx, hy - 12, 10, th["acc"], th["acc"], name=p.get("house_motif") or th.get("house_motif", "heart")))
    for wx in (-33, 33):
        out.append(f'<rect x="{hx + wx - 10}" y="{hy + 16}" width="20" height="20" fill="none" stroke="{c}" stroke-width="3"/><path d="M {hx + wx} {hy + 16} v 20 M {hx + wx - 10} {hy + 26} h 20" stroke="{c}" stroke-width="2"/>')
    out.append(laurel_arc(D, hx, hy + 6, 94, 160, 250, -1, 113, th.get("laurel", "#5E6E4A")))
    out.append(laurel_arc(D, hx, hy + 6, 94, 20, -70, 1, 114, th.get("laurel", "#5E6E4A")))
    rows, sub, ref = p[L]
    out.append(block(p, th, L, 238, 556, main_size=66, main_col=c, sub_font="cinzel", sub_size=30, sub_col=c, ref_font="jost", ref_col="#6A6A6A",
                     script_col=th["acc"], script_size=50, max_w=470))
    return finish(D, out, 115, INK, 0.35)


def plant(name, D, x, y, ang, L, seed, th):
    if name == "olive":
        return olive_sprig(D, x, y, ang, L, seed)
    if name == "lavender":
        return olive_sprig(D, x, y, ang, L, seed) + "".join(lavender(x + math.cos(math.radians(ang)) * L * t, y + math.sin(math.radians(ang)) * L * t, ang - 50, seed + i) for i, t in enumerate((0.4, 0.7, 0.95)))
    if name in ("palm", "bamboo", "fern", "marigold", "blossom", "pomegranate", "leaves"):
        a = math.radians(ang)
        pts = [(x + math.cos(a) * L * t, y + math.sin(a) * L * t) for t in [i / 8 for i in range(9)]]
        rnd = random.Random(seed)
        out = [pline(pts, "#7A6A4A" if name != "bamboo" else "#6E8A4A", 2.0 if name != "bamboo" else 5, seed, 0.9, 1)]
        if name == "bamboo":
            for (px, py) in pts[1::2]:
                out.append(f'<path d="M {px - 4:.1f} {py:.1f} h 8" stroke="#4E6A30" stroke-width="2"/>')
        for i, (px, py) in enumerate(pts[1:]):
            if name == "marigold":
                if i % 2 == 0:
                    for k in range(10):
                        aa = math.tau * k / 10
                        out.append(f'<circle cx="{px + 9 * math.cos(aa):.1f}" cy="{py + 9 * math.sin(aa):.1f}" r="5.5" fill="{["#F2A21E", "#E8801A", "#F6C23A"][k % 3]}"/>')
                    out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#D86A10"/>')
                else:
                    out.append(leaf_simple(D, px, py, 22, 7, ang + rnd.choice((-50, 50)), SAGE[i % 3], seed + i, inkw=0.6))
                continue
            if name == "blossom" and i % 2 == 0:
                for k in range(5):
                    aa = math.tau * k / 5
                    out.append(f'<ellipse cx="{px + 6 * math.cos(aa):.1f}" cy="{py + 6 * math.sin(aa):.1f}" rx="6" ry="4" fill="#F6C8D0" stroke="#D88A9A" stroke-width="0.6" transform="rotate({math.degrees(aa):.0f} {px + 6 * math.cos(aa):.1f} {py + 6 * math.sin(aa):.1f})"/>')
                out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.5" fill="#E8A040"/>')
                continue
            if name == "pomegranate" and i in (3, 7):
                out.append(motif("pomegranate", D, px, py + 14, 18, "#B8323A", "#6E8A4A"))
                continue
            Lf, Wf = {"palm": (40, 6), "bamboo": (34, 6), "fern": (20, 5), "blossom": (22, 7), "pomegranate": (24, 7), "leaves": (26, 9)}[name]
            for s_ in (-1, 1):
                out.append(leaf_simple(D, px, py, rnd.uniform(Lf * 0.8, Lf), Wf, ang + s_ * rnd.uniform(40, 65), th.get("leaves", SAGE)[i % 3], seed + i * 2 + s_, inkw=0.6))
        return "".join(out)
    return olive_sprig(D, x, y, ang, L, seed)


def s_corners(D, p, th, L, slug, col):
    out = [paper(D.nid(), th["paper"], "#8A846A", 71, 1.0)]
    out.append(blooms(72, th["blooms"], 6, (30, 30, 570, 570), r=(70, 150), op=(0.15, 0.28)))
    pl = p.get("plant") or th.get("plant", "olive")
    out.append(plant(pl, D, 48, 70, 4, 250, 73, th))
    out.append(plant(pl, D, 552, 530, 184, 250, 74, th))
    out.append(plant(pl, D, 40, 84, 82, 110, 75, th))
    out.append(plant(pl, D, 560, 516, 262, 110, 76, th))
    out.append(block(p, th, L, 110, 490, main_size=90, max_w=460, sub_size=52))
    return finish(D, out, 77, INK, 0.6)


def s_symbols(D, p, th, L, slug, col):
    out = [paper(D.nid(), th["paper"], "#8A8070", 131, 0.8)]
    rows, sub, ref = p[L]
    cols = th.get("trio_cols", ["#5E6E4A", "#3E5A7A", "#B0464A"])
    kinds = p.get("icons", ["heart", "heart", "heart"])
    fs = one(rows, "dancing", 80, 330)
    y = 140
    for i, r in enumerate(rows):
        out.append(emblem(th, D, 118, y - fs * 0.28, 26, cols[i % 3], cols[i % 3], name=kinds[i]))
        out.append(TP.path(r, 168, y, "dancing", fs, cols[i % 3], anchor="start"))
        if i < len(rows) - 1:
            out.append(f'<path d="M 110 {y + 30} L 490 {y + 30}" stroke="#C8B89A" stroke-width="1.4" stroke-dasharray="2 6" stroke-linecap="round"/>')
        y += 112
    if sub:
        for i, part in enumerate(wrap2(sub, "cormorant", 40, 470)):
            out.append(words(300, 496 - (len(wrap2(sub, "cormorant", 40, 470)) - 1) * 22 + i * 42, part, "cormorant", 40, "#5A4A3A", max_w=470))
    if ref:
        out.append(words(300, 540, ref, "jost", 22, "#8A7A6A", ls=5, wght=500, max_w=440))
    return finish(D, out, 132, INK, 0.35)


def s_tile(D, p, th, L, slug, col):
    kind = th.get("tile", "zellige")
    out = ['<rect width="600" height="600" fill="#F4EEE0"/>']
    c1, c2, c3 = th.get("tile_cols", ("#2E6E64", "#D9A945", "#1E4A46"))
    s = 60
    for r in range(11):
        for c in range(11):
            if kind == "zellige":
                out.append(zellige_tile(c * s, r * s, s, c1, c2 if (r + c) % 2 else "#C8643A", c3))
            elif kind == "mandala":
                cx, cy = c * s + 30, r * s + 30
                out.append(f'<rect x="{c * s}" y="{r * s}" width="{s}" height="{s}" fill="{c3}"/>')
                out.append(f'<circle cx="{cx}" cy="{cy}" r="24" fill="{c1}"/>')
                for k in range(8):
                    a = math.tau * k / 8
                    out.append(f'<ellipse cx="{cx + 14 * math.cos(a):.1f}" cy="{cy + 14 * math.sin(a):.1f}" rx="9" ry="4.5" fill="{c2}" transform="rotate({math.degrees(a):.0f} {cx + 14 * math.cos(a):.1f} {cy + 14 * math.sin(a):.1f})"/>')
                out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#FBF0D8"/>')
            else:  # lattice (Chinese window)
                x0, y0 = c * s, r * s
                out.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="{c3}"/>')
                out.append(f'<path d="M {x0 + 6} {y0 + 6} h 48 v 48 h -48 Z M {x0 + 18} {y0 + 6} v 20 h 24 v -20 M {x0 + 18} {y0 + 54} v -20 h 24 v 20 M {x0 + 6} {y0 + 30} h 12 M {x0 + 42} {y0 + 30} h 12" fill="none" stroke="{c2}" stroke-width="3"/>')
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF6E0", 0.2), (1, "#0A1A18", 0.4)], cx=0.5, cy=0.5, r=0.75)}"/>')
    out.append(f'<path d="{hg.org_rect(64, 64, 472, 472, 3, 0.4, 12, 40)}" fill="#FAF4E4" stroke="{c2}" stroke-width="4"/>')
    out.append(f'<path d="{hg.org_rect(78, 78, 444, 444, 4, 0.3, 12, 32)}" fill="none" stroke="{c1}" stroke-width="1.6"/>')
    out.append(block(p, th, L, 96, 504, main_size=80, max_w=410, sub_size=46, script_size=60, gilt_script=True, D=D, main_col=th["ink"]))
    return finish(D, out, 74, INK, 0.5)


def s_illum(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#F2E4C4", "#7A5A34", 41, 1.6)]
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF8E4", 0.5), (0.7, "#C8A870", 0.15), (1, "#7A5428", 0.45)], cx=0.5, cy=0.5, r=0.75)}"/>')
    blue, red = th.get("illum", ("#2A5AB0", "#B0262A"))
    for (x0, y0, w, h) in ((34, 34, 532, 12), (34, 554, 532, 12), (34, 34, 12, 532), (554, 34, 12, 532)):
        out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{gilt_fill(D, y0, y0 + h)}" stroke="#7A5418" stroke-width="1"/>')
    out.append(f'<rect x="52" y="52" width="496" height="496" fill="none" stroke="{blue}" stroke-width="2.4"/><rect x="58" y="58" width="484" height="484" fill="none" stroke="{red}" stroke-width="1.2"/>')
    for (cx, cy) in ((90, 90), (510, 90), (90, 510), (510, 510)):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{gilt_fill(D, cy - 16, cy + 16)}" stroke="#7A5418" stroke-width="1"/>')
        out.append(f'<polygon points="{FP.star(cx, cy, 11, 5, 8)}" fill="{blue}"/>')
    out.append(f'<path d="M 120 90 H 480 M 120 510 H 480 M 90 120 V 480 M 510 120 V 480" stroke="{red}" stroke-width="1.4" stroke-dasharray="1 7" stroke-linecap="round"/>')
    out.append(block(p, th, L, 112, 492, main_size=82, main_col="#2A1A10", sub_col=red, ref_col=blue, script_col=blue, gilt_script=True, D=D, max_w=440, sub_size=46))
    return finish(D, out, 47)


def s_leaf(D, p, th, L, slug, col):
    out = [paper(D.nid(), th["paper"], "#8A846A", 401, 1.0)]
    lc = th.get("leaf", ("#C8DAB0", "#8EB07A", "#4E6E3E"))
    cx, cy, s = 300, 300, 250
    leaf_d = (f"M {cx} {cy + s * 0.95:.1f} C {cx - s * 0.25:.1f} {cy + s * 0.6:.1f} {cx - s * 0.98:.1f} {cy + s * 0.35:.1f} {cx - s * 0.88:.1f} {cy - s * 0.25:.1f} "
              f"C {cx - s * 0.78:.1f} {cy - s * 0.78:.1f} {cx - s * 0.2:.1f} {cy - s * 0.78:.1f} {cx:.1f} {cy - s * 1.12:.1f} "
              f"C {cx + s * 0.2:.1f} {cy - s * 0.78:.1f} {cx + s * 0.78:.1f} {cy - s * 0.78:.1f} {cx + s * 0.88:.1f} {cy - s * 0.25:.1f} "
              f"C {cx + s * 0.98:.1f} {cy + s * 0.35:.1f} {cx + s * 0.25:.1f} {cy + s * 0.6:.1f} {cx} {cy + s * 0.95:.1f} Z")
    out.append(wash(leaf_d, lc[0], 402, 4, 2.2, 0.55, edge=lc[1]))
    out.append(f'<path d="M 300 {cy + s * 1.15:.1f} V {cy - s * 1.0:.1f}" stroke="{lc[1]}" stroke-width="3" opacity="0.45"/>')
    for i in range(4):
        for sg in (-1, 1):
            y0 = cy + s * (0.55 - i * 0.35)
            out.append(f'<path d="M 300 {y0:.1f} q {sg * s * 0.35:.1f} {-s * 0.1:.1f} {sg * s * 0.7:.1f} {-s * 0.42:.1f}" fill="none" stroke="{lc[1]}" stroke-width="2" opacity="0.35"/>')
    out.append(block(p, th, L, 150, 470, main_size=92, main_col=th["ink"], max_w=380, sub_size=46, script_size=56))
    return finish(D, out, 403, INK, 0.4)


def s_scroll(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#E8DCC4", "#8A6A4A", 3, 1.2)]
    X0, X1, TOP, BOT = 80, 520, 34, 568
    mount = hg.org_rect(X0, TOP, X1 - X0, BOT - TOP, 2, 0.5, 14, 1)
    out.append(f'<path d="{mount}" fill="{th.get("brocade", "#6A7A5A")}"/>')
    silk = hg.org_rect(X0 + 16, TOP + 30, X1 - X0 - 32, BOT - TOP - 60, 3, 0.4, 12, 0.6)
    out.append(f'<path d="{silk}" fill="#F6EEDA"/>')
    out.append(f'<path d="{hg.org_rect(X0 - 4, TOP - 8, X1 - X0 + 8, 12, 7, 0.3, 8, 2)}" fill="#3A2418"/>')
    out.append(f'<path d="{hg.org_rect(X0 - 8, BOT - 8, X1 - X0 + 16, 16, 8, 0.3, 8, 4)}" fill="#2A1A10"/>')
    out.append(f'<path d="M 270 {TOP - 6} L 300 8 L 330 {TOP - 6}" stroke="#4A3018" stroke-width="2" fill="none"/>')
    # a few ink-wash peaks at the foot of the silk
    for k, (x, b, w, h) in enumerate(((190, 530, 110, 60), (320, 534, 150, 80), (420, 530, 100, 56))):
        out.append(karst(D, x, b, w, h, 410 + k, ("#C8C8C0", "#8A8A84", "#4A4A46"), haze=0.2, lean=0.04 * (1 if k % 2 else -1)))
    out.append(mist_band(D, 300, 520, 200, 26, 0.95, "#F6EEDA"))
    out.append(f'<rect x="446" y="470" width="36" height="36" rx="3" fill="#B8281E" opacity="0.92"/><rect x="452" y="476" width="24" height="24" rx="2" fill="none" stroke="#F6E8D8" stroke-width="2"/>')
    out.append(block(p, th, L, 76, 440, main_size=80, main_col="#1E1E1E", sub_col="#5A4A3A", ref_col="#7A2A1A", script_col="#1E1E1E", max_w=380, sub_size=44, script_size=110))
    return finish(D, out, 404, "#1E1E1E", 0.4)


def s_harvest(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#F8F0E0", "#9A7A50", 141, 1.0)]
    out.append(blooms(142, ["#F2DCB0", "#E8D2B0"], 6, (30, 30, 570, 570), r=(70, 150), op=(0.2, 0.32)))
    for k in range(7):
        out.append(wheat(D, 300 + (k - 3) * 6, 560, -90 + (k - 3) * 12, 150 + (3 - abs(k - 3)) * 14, 143 + k))
    out.append(f'<path d="M 270 520 Q 300 532 330 520 L 334 536 Q 300 548 266 536 Z" fill="{th["acc"]}"/>')
    out.append(block(p, th, L, 40, 340, main_size=78, main_col="#5A3A1E", sub_col="#9A5A2A", ref_col="#7A5A3A", max_w=480, script_size=56))
    return finish(D, out, 144, INK, 0.5)


# ================================================================ painted scenes (one per faith)
def s_shabbat(D, p, th, L, slug, col):
    out = [f'<rect width="600" height="600" fill="{D.lin([(0, "#1C2A48"), (1, "#2E3E62")])}"/>']
    out.append(stars_field(61, (0, 0, 600, 200), 50, cols=("#FFF6D8", "#DCE6FF"), r=(0.6, 1.6)))
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#F6C86A", 0.55), (0.5, "#C8784A", 0.2), (1, "#1C2A48", 0)], cx=0.5, cy=0.7, r=0.6)}"/>')
    from summer_gouache import rect_pts
    from storybook_classics_painted import candle, CREAM
    out.append(painted(D, rect_pts(-10, 470, 610, 610, 30, 62, 0.6), ("#FFFFFF", "#ECE8E0", "#B8B2A6"), 62, sdir=(0, 1), sk=0.1, angle=0, n=30, inkw=0, hi=0.3))
    out.append('<rect x="0" y="490" width="600" height="7" fill="#3A5A9A" opacity="0.85"/>')
    for k, x in enumerate((170, 430)):
        out.append(candle(D, x, 484, 84, 63 + k, w=18, wax=CREAM, holder=("#FFFFFF", "#C8CED8", "#6A7484"), glow_r=120))
    out.append(challah(D, 300, 556, 190, 66))
    out.append(block(p, th, L, 40, 380, main_size=70, main_col="#FFF4DA", sub_col="#E8C878", ref_col="#E8C878", gilt_script=True, D=D, script_size=96, max_w=480))
    return finish(D, out, 67, "#000000", 0.5)


def s_arch(D, p, th, L, slug, col):
    out = ['<rect width="600" height="600" fill="#F4EEE0"/>']
    for r in range(11):
        for c in range(11):
            out.append(zellige_tile(c * 60, r * 60, 60, "#2E6E64", "#C8643A" if (r + c) % 2 else "#D9A945", "#1E4A46"))
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF6E0", 0.25), (1, "#0A1A18", 0.45)], cx=0.5, cy=0.45, r=0.75)}"/>')
    cx, cy, R = 300, 190, 120
    arch = [(cx + R * math.cos(math.radians(130 + i * 7)), cy + R * math.sin(math.radians(130 + i * 7))) for i in range(41)]
    arch = [(arch[0][0], 360)] + arch + [(arch[-1][0], 360)]
    out.append(f'<path d="{pd([(cx + (x - cx) * 1.13, (cy + (y - cy) * 1.12) if y < 360 else 372) for x, y in arch])}" fill="#F2E6CC" stroke="#8A6A3A" stroke-width="2"/>')
    cid = D.clip(f'<path d="{pd(arch)}"/>')
    art = [f'<rect width="600" height="600" fill="{D.lin([(0, "#0E1A3A"), (0.6, "#24386A"), (1, "#5A5A8A")])}"/>', stars_field(71, (160, 60, 440, 360), 40)]
    art.append('<circle cx="336" cy="130" r="24" fill="#FFF0C0"/><circle cx="346" cy="123" r="21" fill="#14244A"/>')
    art.append('<path d="M 180 360 L 180 300 L 200 300 Q 220 262 240 300 L 262 300 L 262 270 L 266 236 L 270 270 L 270 300 L 290 300 Q 290 268 320 262 Q 350 268 350 300 L 380 300 Q 396 280 412 300 L 420 300 L 420 360 Z" fill="#0A1228"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<path d="{pd(arch)}" fill="none" stroke="#8A6A3A" stroke-width="3"/>')
    out.append(f'<path d="{hg.org_rect(50, 340, 500, 236, 72, 0.5, 10, 8)}" fill="#F8F2E2" stroke="#8A6A3A" stroke-width="2.4"/>')
    out.append(block(p, th, L, 350, 570, main_size=58, main_col="#1E4A46", sub_col="#8A5A2A", ref_col="#1E4A46", gilt_script=True, D=D, script_size=62, max_w=450, sub_size=38))
    return finish(D, out, 74, INK, 0.6)


def s_pond(D, p, th, L, slug, col):
    from fall_gouache_a import sky, hill
    out = [sky(D, [(0, "#F6C8A8"), (0.45, "#FBE2C2"), (0.62, "#FFF0D8")], 81, h=600)]
    out.append(soft_glow(D, 300, 360, 200, "#FFE2A0", 0.7))
    out.append(hill(D, [(-20, 380), (120, 368), (260, 376), (420, 364), (620, 374)], 400, ("#E8C8B8", "#D0A8A0", "#A88080"), 82, inkop=0.2))
    out.append(f'<rect x="0" y="392" width="600" height="208" fill="{D.lin([(0, "#F4D8C0"), (0.3, "#C8B8B8"), (1, "#5E7A86")])}"/>')
    for i, (x, y, r) in enumerate(((90, 500, 56), (510, 486, 50), (200, 570, 70), (420, 572, 66))):
        out.append(lily_pad(D, x, y, r, 83 + i))
    out.append(lotus_flower(D, 300, 520, 1.1, 90))
    out.append(lotus_flower(D, 112, 486, 0.6, 91, ("#FFFFFF", "#F6D6DE", "#C8869A")))
    out.append(lotus_flower(D, 500, 474, 0.65, 92))
    out.append(block(p, th, L, 36, 380, main_size=76, main_col=th.get("pond_ink", "#7A2E18"), sub_col="#8A4A2A", ref_col="#8A4A2A", gilt_script=True, D=D, script_size=110, max_w=480))
    return finish(D, out, 95, INK, 0.6)


def s_sumi(D, p, th, L, slug, col):
    out = [paper(D.nid(), "#F3ECDD", "#6A5A44", 101, 1.3)]
    out.append(f'<circle cx="460" cy="330" r="30" fill="#D8503A" opacity="0.75"/>')
    ranges = ((400, ("#DCD8CE", "#C2BEB4", "#9A968C"), [(-40, 120, 200), (110, 170, 180), (280, 130, 150), (430, 160, 210), (620, 120, 160)], 0.5),
              (480, ("#B4B0A6", "#7E7A72", "#3E3C38"), [(-30, 160, 160), (150, 200, 190), (360, 150, 150), (560, 200, 200)], 0.2),
              (560, ("#8A8880", "#4A4844", "#141412"), [(-20, 200, 170), (200, 160, 120), (450, 180, 150), (640, 220, 170)], 0.0))
    for k, (base, pal, peaks, haze) in enumerate(ranges):
        for j, (x, w, h) in enumerate(peaks):
            out.append(karst(D, x, base, w, h * 0.6, 110 + k * 10 + j, pal, haze=haze, lean=0.04 * (1 if j % 2 else -1), texture=True))
        out.append(mist_band(D, 300, base - 4, 380, 40, 0.96, "#F3ECDD"))
    out.append(f'<rect x="500" y="530" width="44" height="44" rx="4" fill="#B8281E" opacity="0.92"/>')
    out.append(block(p, th, L, 36, 350, main_size=80, main_col="#1E1E1E", sub_col="#5A4A3A", ref_col="#3A3A36", script_col="#1E1E1E", max_w=480, script_size=100))
    return finish(D, out, 104, "#1E1E1E", 0.5)


STYLES = {"plaque": s_plaque, "wreath": s_wreath, "glass": s_glass, "line": s_line, "land": s_land, "script": s_script, "night": s_night,
          "sunburst": s_sunburst, "heart": s_heart, "cute": s_cute, "rainbow": s_rainbow, "house": s_house, "corners": s_corners,
          "symbols": s_symbols, "tile": s_tile, "illum": s_illum, "leaf": s_leaf, "scroll": s_scroll, "harvest": s_harvest,
          "shabbat": s_shabbat, "arch": s_arch, "pond": s_pond, "sumi": s_sumi}

"""Faith: verses and blessings from several faiths, as warm vintage keepsake plaques (Nov 2026).

Asked by a customer from church (Camila) who wanted Bible-verse magnets in English and Portuguese; Thiago wanted the
section to welcome other faiths too. Every design is lettering on aged paper with a small hand-drawn emblem, in the
shop's soft palette, one accent colour per faith. All text is drawn as paths (tools/designs/textpath.py), so the
Hebrew, Arabic and Devanagari print exactly as designed.

Scripture text is from public-domain translations: King James Version (English) and Almeida Revista e Corrigida,
1898 (Portuguese); the Dhammapada lines are from Max Müller's 1881 translation."""
import math
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import save  # noqa: E402
import textpath as T  # noqa: E402

COL = "faith"
INK = "#2B2118"

PALETTES = {
    #          paper-light  paper     paper-edge  ink        accent     soft
    "christ": ("#FBF1DC", "#F1DFBC", "#D9BE8E", "#3B2A1C", "#A8772E", "#C9A46A"),
    "jewish": ("#F8F1E2", "#ECDFC6", "#CDB890", "#22385A", "#B08A3E", "#8FA3BF"),
    "islam":  ("#F6F2E3", "#E7E0C6", "#C6BB92", "#2F5148", "#B08A3E", "#8FAE9F"),
    "hindu":  ("#FBF0DD", "#F2DDBA", "#DDB585", "#6E2F1C", "#C7772E", "#E3A869"),
    "buddha": ("#F8F0E0", "#EEDFC4", "#D2B98E", "#5E2C24", "#C98A2E", "#D9A86A"),
}


def f1(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------- paper and frame ----------
def paper(pal, uid):
    light, mid, edge, ink, acc, soft = pal
    return f"""<defs>
<radialGradient id="{uid}-p" cx="0.5" cy="0.45" r="0.72"><stop offset="0" stop-color="{light}"/><stop offset="0.7" stop-color="{mid}"/><stop offset="1" stop-color="{edge}"/></radialGradient>
<filter id="{uid}-n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.15  0 0 0 0.10 0"/></filter>
<filter id="{uid}-m" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.32  0 0 0 0 0.18  0 0 0 0.16 0"/></filter>
</defs>
<rect width="600" height="600" fill="url(#{uid}-p)"/>
<rect width="600" height="600" filter="url(#{uid}-m)"/>
<rect width="600" height="600" filter="url(#{uid}-n)"/>"""


def curl(x, y, s, sx=1, sy=1, color=INK, w=2.2):
    """A small calligraphic scroll: a sweep that ends in a spiral. Drawn to the right and up from (x, y)."""
    def P(px, py):
        return f"{f1(x + px * s * sx)} {f1(y + py * s * sy)}"
    d = (f"M {P(0, 0)} C {P(18, -2)} {P(34, -10)} {P(42, -22)} C {P(48, -32)} {P(42, -42)} {P(33, -40)} "
         f"C {P(25, -38)} {P(25, -28)} {P(32, -27)} C {P(37, -26)} {P(39, -31)} {P(36, -34)}")
    d2 = (f"M {P(8, 1)} C {P(22, 4)} {P(40, 6)} {P(54, 0)} C {P(62, -4)} {P(66, -12)} {P(61, -16)} "
          f"C {P(57, -19)} {P(52, -15)} {P(55, -11)}")
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="{d2}" fill="none" stroke="{color}" stroke-width="{w * 0.8:.2f}" stroke-linecap="round"/>'
            f'<circle cx="{f1(x + 36 * s * sx)}" cy="{f1(y - 34 * s * sy)}" r="{f1(1.9 * s)}" fill="{color}"/>')


def corners(pal, inset=44):
    ink, acc = pal[3], pal[4]
    out = []
    for (x, y, sx, sy) in [(inset, inset, 1, -1), (600 - inset, inset, -1, -1), (inset, 600 - inset, 1, 1), (600 - inset, 600 - inset, -1, 1)]:
        out.append(curl(x + 10 * sx, y - 12 * sy, 0.9, sx, sy, acc, 2))
        out.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{acc}"/>')
    return "".join(out)


def border(pal):
    ink, acc = pal[3], pal[4]
    return (f'<rect x="26" y="26" width="548" height="548" rx="10" fill="none" stroke="{ink}" stroke-opacity="0.75" stroke-width="2.4"/>'
            f'<rect x="36" y="36" width="528" height="528" rx="6" fill="none" stroke="{acc}" stroke-width="1.3"/>'
            + corners(pal))


def divider(cx, y, half, pal, gem=True):
    ink, acc = pal[3], pal[4]
    out = [f'<path d="M {cx - half} {y} L {cx - 18} {y} M {cx + 18} {y} L {cx + half} {y}" stroke="{acc}" stroke-width="1.6" stroke-linecap="round"/>']
    out.append(curl(cx - 14, y + 0.5, 0.42, -1, -1, acc, 1.6))
    out.append(curl(cx + 14, y + 0.5, 0.42, 1, -1, acc, 1.6))
    if gem:
        out.append(f'<path d="M {cx} {y - 7} L {cx + 6} {y} L {cx} {y + 7} L {cx - 6} {y} Z" fill="{acc}"/>')
    out.append(f'<circle cx="{cx - half}" cy="{y}" r="2.4" fill="{acc}"/><circle cx="{cx + half}" cy="{y}" r="2.4" fill="{acc}"/>')
    return "".join(out)


def sprig(x, y, s, sx, col, leaf):
    """An olive / laurel sprig growing to the right (sx=1) or left (sx=-1) from (x, y)."""
    out = [f'<path d="M {x} {y} q {f1(60 * s * sx)} {f1(-8 * s)} {f1(110 * s * sx)} {f1(-34 * s)}" fill="none" stroke="{col}" stroke-width="{f1(2.4 * s)}" stroke-linecap="round"/>']
    for i in range(6):
        t = (i + 0.6) / 6.4
        px = x + 110 * s * sx * t
        py = y - 34 * s * t * t - 8 * s * t * (1 - t) * 2
        for side in (-1, 1):
            ang = (-40 if side < 0 else 25) * sx + (0 if sx > 0 else 180)
            out.append(f'<ellipse cx="{f1(px)}" cy="{f1(py)}" rx="{f1(13 * s)}" ry="{f1(4.6 * s)}" '
                       f'transform="rotate({f1(ang)} {f1(px)} {f1(py)}) translate({f1(9 * s * (1 if sx > 0 else -1))} 0)" fill="{leaf}"/>')
    return "".join(out)


# ---------- emblems (small, centred on cx, cy) ----------
def emblem_dove(cx, cy, s, pal):
    ink, acc, soft = pal[3], pal[4], pal[5]
    k = s / 60
    def P(x, y):
        return f"{f1(cx + x * k)} {f1(cy + y * k)}"
    body = (f"M {P(-52, 6)} C {P(-40, -6)} {P(-22, -10)} {P(-6, -8)} C {P(2, -24)} {P(16, -30)} {P(28, -24)} "
            f"C {P(36, -20)} {P(40, -14)} {P(50, -14)} L {P(40, -8)} C {P(36, 6)} {P(22, 20)} {P(0, 22)} "
            f"C {P(-18, 24)} {P(-36, 18)} {P(-52, 6)} Z")
    wing = (f"M {P(-14, -4)} C {P(-26, -40)} {P(-6, -62)} {P(22, -58)} C {P(10, -48)} {P(4, -34)} {P(4, -20)} "
            f"C {P(0, -8)} {P(-6, -2)} {P(-14, -4)} Z")
    tail = f"M {P(-50, 6)} L {P(-70, -2)} L {P(-66, 10)} L {P(-72, 18)} L {P(-48, 14)} Z"
    branch = f"M {P(46, -10)} q {f1(10 * k)} {f1(6 * k)} {f1(22 * k)} {f1(4 * k)}"
    out = [f'<path d="{tail}" fill="#FFFDF6" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>',
           f'<path d="{body}" fill="#FFFDF6" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>',
           f'<path d="{wing}" fill="#FFFDF6" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>',
           f'<path d="M {P(-4, -40)} q {f1(8 * k)} {f1(4 * k)} {f1(14 * k)} {f1(-4 * k)} M {P(-8, -28)} q {f1(8 * k)} {f1(4 * k)} {f1(13 * k)} {f1(-3 * k)}" fill="none" stroke="{soft}" stroke-width="1.6" stroke-linecap="round"/>',
           f'<circle cx="{f1(cx + 30 * k)}" cy="{f1(cy - 20 * k)}" r="{f1(2.4 * k)}" fill="{ink}"/>',
           f'<path d="{branch}" fill="none" stroke="#6E7B4E" stroke-width="2" stroke-linecap="round"/>',
           f'<ellipse cx="{f1(cx + 60 * k)}" cy="{f1(cy - 9 * k)}" rx="{f1(7 * k)}" ry="{f1(2.6 * k)}" transform="rotate(-30 {f1(cx + 60 * k)} {f1(cy - 9 * k)})" fill="#8A9A62"/>',
           f'<ellipse cx="{f1(cx + 56 * k)}" cy="{f1(cy - 2 * k)}" rx="{f1(7 * k)}" ry="{f1(2.6 * k)}" transform="rotate(25 {f1(cx + 56 * k)} {f1(cy - 2 * k)})" fill="#8A9A62"/>']
    return "".join(out)


def emblem_cross(cx, cy, s, pal):
    ink, acc = pal[3], pal[4]
    w = s * 0.16
    out = [f'<circle cx="{cx}" cy="{f1(cy - s * 0.18)}" r="{f1(s * 0.42)}" fill="none" stroke="{acc}" stroke-width="1.4" stroke-dasharray="2 5" stroke-linecap="round"/>',
           f'<rect x="{f1(cx - w / 2)}" y="{f1(cy - s * 0.78)}" width="{f1(w)}" height="{f1(s * 1.2)}" rx="{f1(w * 0.25)}" fill="{ink}"/>',
           f'<rect x="{f1(cx - s * 0.36)}" y="{f1(cy - s * 0.46)}" width="{f1(s * 0.72)}" height="{f1(w)}" rx="{f1(w * 0.25)}" fill="{ink}"/>']
    return "".join(out)


def emblem_star_of_david(cx, cy, r, pal):
    ink, acc = pal[3], pal[4]
    def tri(rot):
        pts = []
        for i in range(3):
            a = math.radians(rot + i * 120)
            pts.append(f"{f1(cx + r * math.cos(a))},{f1(cy + r * math.sin(a))}")
        return " ".join(pts)
    return (f'<polygon points="{tri(-90)}" fill="none" stroke="{ink}" stroke-width="{f1(r * 0.13)}" stroke-linejoin="round"/>'
            f'<polygon points="{tri(90)}" fill="none" stroke="{acc}" stroke-width="{f1(r * 0.13)}" stroke-linejoin="round"/>')


def emblem_candles(cx, cy, s, pal):
    ink, acc = pal[3], pal[4]
    out = []
    for dx in (-0.32, 0.32):
        x = cx + dx * s
        out.append(f'<ellipse cx="{f1(x)}" cy="{f1(cy - s * 0.5)}" rx="{f1(s * 0.16)}" ry="{f1(s * 0.24)}" fill="#F7C55A" opacity="0.35"/>')
        out.append(f'<path d="M {f1(x)} {f1(cy - s * 0.68)} C {f1(x + s * 0.07)} {f1(cy - s * 0.56)} {f1(x + s * 0.06)} {f1(cy - s * 0.44)} {f1(x)} {f1(cy - s * 0.42)} C {f1(x - s * 0.06)} {f1(cy - s * 0.44)} {f1(x - s * 0.07)} {f1(cy - s * 0.56)} {f1(x)} {f1(cy - s * 0.68)} Z" fill="#E9A23B"/>')
        out.append(f'<rect x="{f1(x - s * 0.07)}" y="{f1(cy - s * 0.4)}" width="{f1(s * 0.14)}" height="{f1(s * 0.62)}" rx="2" fill="#FFFBF0" stroke="{ink}" stroke-width="1.8"/>')
        out.append(f'<path d="M {f1(x - s * 0.16)} {f1(cy + s * 0.22)} L {f1(x + s * 0.16)} {f1(cy + s * 0.22)} L {f1(x + s * 0.1)} {f1(cy + s * 0.32)} L {f1(x - s * 0.1)} {f1(cy + s * 0.32)} Z" fill="{acc}"/>')
    return "".join(out)


def emblem_crescent(cx, cy, r, pal, uid):
    ink, acc = pal[3], pal[4]
    return (f'<defs><mask id="{uid}-cm"><rect width="600" height="600" fill="#fff"/><circle cx="{f1(cx + r * 0.42)}" cy="{f1(cy - r * 0.16)}" r="{f1(r * 0.84)}" fill="#000"/></mask></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{acc}" mask="url(#{uid}-cm)"/>'
            f'<polygon points="{star(cx + r * 0.62, cy - r * 0.2, r * 0.26, r * 0.11)}" fill="{acc}"/>')


def star(cx, cy, ro, ri, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{f1(cx + r * math.cos(a))},{f1(cy + r * math.sin(a))}")
    return " ".join(pts)


def emblem_lantern(cx, cy, s, pal):
    ink, acc, soft = pal[3], pal[4], pal[5]
    k = s / 60
    def P(x, y):
        return f"{f1(cx + x * k)} {f1(cy + y * k)}"
    glass = f"M {P(-20, -30)} L {P(20, -30)} L {P(26, 10)} L {P(14, 30)} L {P(-14, 30)} L {P(-26, 10)} Z"
    return (f'<path d="M {P(0, -66)} L {P(0, -52)}" stroke="{ink}" stroke-width="2"/>'
            f'<circle cx="{f1(cx)}" cy="{f1(cy - 70 * k)}" r="{f1(5 * k)}" fill="none" stroke="{ink}" stroke-width="2"/>'
            f'<path d="M {P(-14, -40)} Q {P(0, -56)} {P(14, -40)} Z" fill="{acc}" stroke="{ink}" stroke-width="2"/>'
            f'<rect x="{f1(cx - 24 * k)}" y="{f1(cy - 41 * k)}" width="{f1(48 * k)}" height="{f1(10 * k)}" rx="3" fill="{acc}" stroke="{ink}" stroke-width="2"/>'
            f'<ellipse cx="{f1(cx)}" cy="{f1(cy)}" rx="{f1(30 * k)}" ry="{f1(36 * k)}" fill="#F7C55A" opacity="0.30"/>'
            f'<path d="{glass}" fill="#F9DE9C" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M {P(-8, -30)} L {P(-10, 30)} M {P(8, -30)} L {P(10, 30)} M {P(-26, 10)} L {P(26, 10)}" stroke="{ink}" stroke-width="1.4" opacity="0.6"/>'
            f'<path d="M {P(0, -4)} C {P(6, 4)} {P(5, 14)} {P(0, 16)} C {P(-5, 14)} {P(-6, 4)} {P(0, -4)} Z" fill="#E08A2E"/>'
            f'<rect x="{f1(cx - 16 * k)}" y="{f1(cy + 30 * k)}" width="{f1(32 * k)}" height="{f1(9 * k)}" rx="3" fill="{acc}" stroke="{ink}" stroke-width="2"/>')


def emblem_lotus(cx, cy, s, pal, fill=None, line=None):
    ink, acc, soft = pal[3], pal[4], pal[5]
    fill = fill or soft
    line = line or ink
    k = s / 60
    out = []
    petals = [(-62, 0.72, -2), (62, 0.72, -2), (-34, 0.9, 0), (34, 0.9, 0), (0, 1.0, 0)]
    for ang, ln, dy in petals:
        L = 58 * ln * k
        W = 19 * k
        d = (f"M {f1(cx)} {f1(cy + dy)} C {f1(cx - W)} {f1(cy - L * 0.35)} {f1(cx - W * 0.6)} {f1(cy - L * 0.8)} {f1(cx)} {f1(cy - L)} "
             f"C {f1(cx + W * 0.6)} {f1(cy - L * 0.8)} {f1(cx + W)} {f1(cy - L * 0.35)} {f1(cx)} {f1(cy + dy)} Z")
        out.append(f'<path d="{d}" transform="rotate({ang} {f1(cx)} {f1(cy)})" fill="{fill}" stroke="{line}" stroke-width="2" stroke-linejoin="round"/>')
    out.append(f'<path d="M {f1(cx - 62 * k)} {f1(cy + 6 * k)} Q {f1(cx)} {f1(cy + 20 * k)} {f1(cx + 62 * k)} {f1(cy + 6 * k)}" fill="none" stroke="{acc}" stroke-width="2.2" stroke-linecap="round"/>')
    return "".join(out)


def emblem_wheel(cx, cy, r, pal):
    ink, acc = pal[3], pal[4]
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{acc}" stroke-width="{f1(r * 0.12)}"/>',
           f'<circle cx="{cx}" cy="{cy}" r="{f1(r * 0.22)}" fill="none" stroke="{acc}" stroke-width="{f1(r * 0.1)}"/>']
    for i in range(8):
        a = math.radians(i * 45)
        x1, y1 = cx + r * 0.3 * math.cos(a), cy + r * 0.3 * math.sin(a)
        x2, y2 = cx + r * 0.94 * math.cos(a), cy + r * 0.94 * math.sin(a)
        x3, y3 = cx + r * 1.22 * math.cos(a), cy + r * 1.22 * math.sin(a)
        out.append(f'<line x1="{f1(x1)}" y1="{f1(y1)}" x2="{f1(x2)}" y2="{f1(y2)}" stroke="{acc}" stroke-width="{f1(r * 0.08)}" stroke-linecap="round"/>')
        out.append(f'<circle cx="{f1(x3)}" cy="{f1(y3)}" r="{f1(r * 0.1)}" fill="{acc}"/>')
    return "".join(out)


def emblem_diya(cx, cy, s, pal):
    ink, acc = pal[3], pal[4]
    k = s / 60
    def P(x, y):
        return f"{f1(cx + x * k)} {f1(cy + y * k)}"
    return (f'<ellipse cx="{f1(cx + 26 * k)}" cy="{f1(cy - 24 * k)}" rx="{f1(16 * k)}" ry="{f1(24 * k)}" fill="#F7C55A" opacity="0.3"/>'
            f'<path d="M {P(-44, 0)} Q {P(-10, 4)} {P(30, -6)} L {P(44, -10)} Q {P(36, 30)} {P(0, 30)} Q {P(-40, 30)} {P(-44, 0)} Z" fill="{acc}" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<path d="M {P(-30, 12)} Q {P(0, 20)} {P(28, 8)}" fill="none" stroke="#FBE3B0" stroke-width="2" stroke-dasharray="3 5" stroke-linecap="round"/>'
            f'<path d="M {P(30, -10)} C {P(42, -24)} {P(36, -40)} {P(28, -48)} C {P(28, -34)} {P(18, -26)} {P(30, -10)} Z" fill="#E9A23B"/>'
            f'<path d="M {P(30, -14)} C {P(35, -22)} {P(33, -30)} {P(29, -34)} C {P(29, -26)} {P(25, -22)} {P(30, -14)} Z" fill="#FBE08C"/>')


# ---------- layout ----------
def plaque(slug, faith, top, lines, ref, emblem, script=None, sub=None, emblem_y=None, script_h=1.05, script_base=0.8, dest=None, pal=None):
    """top: small caps line above (or None). lines: [(text, font, size, colour-key, wght)]. ref: small caps line at the
    bottom. script: (text, font, size) drawn big above the words (Hebrew/Arabic/Devanagari). emblem(pal, uid) -> svg."""
    pal = pal or PALETTES[faith]
    uid = f"fa-{slug[:10]}"
    ink, acc = pal[3], pal[4]
    out = [paper(pal, uid), border(pal)]
    def build(f):
        items = []
        if emblem:
            items.append(("emblem", (emblem_y or 92) * f))
        if top:
            items.append(("top", 34 * f))
        if script:
            items.append(("script", script[2] * script_h * f))
        for t in lines:
            items.append(("line", t[2] * 1.04 * f))
        if sub:
            items.append(("sub", 38 * f))
        items.append(("div", 40 * f))
        if ref:
            items.append(("ref", 30 * f))
        return items
    f = 1.0
    for _ in range(30):
        if sum(h for _, h in build(f + 0.02)) > 440 or f >= 1.7:
            break
        f += 0.02
    items = build(f)
    total = sum(h for _, h in items)
    y = 302 - total / 2
    li = 0
    MAXW = 476
    for kind, h in items:
        if kind == "emblem":
            out.append(emblem(pal, uid, 300, y + h * 0.58, f))
        elif kind == "top":
            s = T.fit(top, "cinzel", 23 * f, MAXW - 40, ls=4, wght=600)
            out.append(T.path(top, 300, y + h * 0.74, "cinzel", s, acc, ls=4, wght=600))
        elif kind == "script":
            txt, font, size = script
            s = T.fit(txt, font, size * f, MAXW)
            out.append(T.path(txt, 300, y + h * script_base, font, s, ink))
        elif kind == "line":
            txt, font, size, key, wght = lines[li]
            li += 1
            col = {"ink": ink, "acc": acc}[key]
            s = T.fit(txt, font, size * f, MAXW, wght=wght)
            out.append(T.path(txt, 300, y + h * 0.80, font, s, col, wght=wght))
        elif kind == "sub":
            s = T.fit(sub, "cormorant", 29 * f, MAXW - 40)
            out.append(T.path(sub, 300, y + h * 0.72, "cormorant", s, ink))
        elif kind == "div":
            out.append(divider(300, y + h * 0.5, 130, pal))
        elif kind == "ref":
            s = T.fit(ref, "cinzel", 20 * f, 330, ls=3, wght=600)
            out.append(T.path(ref, 300, y + h * 0.80, "cinzel", s, ink, ls=3, wght=600))
        y += h
    save(dest or COL, slug, "\n".join(out))


def E_dove(pal, uid, cx, cy, f=1):
    return emblem_dove(cx, cy, 44 * f, pal)


def E_cross(pal, uid, cx, cy, f=1):
    return emblem_cross(cx, cy + 8 * f, 50 * f, pal)


def E_sprigs(pal, uid, cx, cy, f=1):
    return sprig(cx - 6, cy + 14 * f, 0.5 * f, -1, pal[4], "#8A9A62") + sprig(cx + 6, cy + 14 * f, 0.5 * f, 1, pal[4], "#8A9A62") + \
        f'<circle cx="{cx}" cy="{f1(cy + 10 * f)}" r="{f1(5 * f)}" fill="{pal[4]}"/>'


def E_star(pal, uid, cx, cy, f=1):
    return emblem_star_of_david(cx, cy, 34 * f, pal)


def E_candles(pal, uid, cx, cy, f=1):
    return emblem_candles(cx, cy + 8 * f, 70 * f, pal)


def E_crescent(pal, uid, cx, cy, f=1):
    return emblem_crescent(cx - 6 * f, cy, 30 * f, pal, uid)


def E_lantern(pal, uid, cx, cy, f=1):
    return emblem_lantern(cx, cy + 6 * f, 44 * f, pal)


def E_lotus(pal, uid, cx, cy, f=1):
    return emblem_lotus(cx, cy + 22 * f, 44 * f, pal)


def E_wheel(pal, uid, cx, cy, f=1):
    return emblem_wheel(cx, cy, 30 * f, pal)


def E_diya(pal, uid, cx, cy, f=1):
    return emblem_diya(cx, cy + 10 * f, 44 * f, pal)


def samples():
    # Jewish
    plaque("shalom", "jewish", None, [("Shalom", "playfair", 72, "ink", 700)], "PEACE BE UPON THIS HOME", E_star,
           script=("שָׁלוֹם", "hebrew", 104), emblem_y=84)
    # Muslim (no figures: lettering, lantern, crescent)
    plaque("bismillah", "islam", None, [("Bismillah", "playfair", 62, "ink", 700)], "IN THE NAME OF GOD", E_crescent,
           script=("بِسْمِ ٱللَّٰهِ", "arabic", 96), emblem_y=78, script_h=1.75, script_base=0.66)
    # Hindu
    plaque("om-shanti", "hindu", None, [("Om Shanti", "playfair", 62, "ink", 700)], "PEACE, PEACE, PEACE", E_lotus,
           script=("ॐ", "deva", 120), sub="shanti shanti shanti", emblem_y=70, script_h=1.2, script_base=0.86)
    # Buddhist (Pali metta blessing)
    plaque("may-all-beings-be-happy", "buddha", "MAY ALL BEINGS",
           [("be happy", "playfair", 82, "ink", 700)], "SABBE SATTĀ SUKHĪ HONTU", E_wheel, sub="a blessing of loving-kindness", emblem_y=100)


if __name__ == "__main__":
    samples()

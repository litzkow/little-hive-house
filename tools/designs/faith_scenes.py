"""Faith, painted edition (Nov 2026): every magnet in its own style, so the collection never looks like one template.

Styles: a pastoral gouache landscape, a candlelit still life, a stained-glass window, an illuminated manuscript page,
a watercolour botanical wreath, a Shabbat table, Moroccan zellige tiles, a lotus pond at dawn and a sumi-e ink-wash
mountain. Christian verses come in English (King James Version) and Portuguese (Almeida Revista e Corrigida, 1898),
same painting, words swapped. The Dhammapada line is Max Müller's 1881 translation. All lettering is drawn as paths
(textpath.py) and laid over the painting, so it stays crisp and prints exactly as designed.

Run from tools/designs:  python3 faith_scenes.py [slug ...]
"""
import math
import random
import sys

from common import save
from fall_gouache_a import blooms, cast, catmull, finish, grass, hill, painted, pline, sky, soft_glow, specks, taper
from gouache import blob, blob_pts, ink, paper, smooth_closed, smooth_open, strokes, wash
from summer_gouache import rect_pts, poly_pts
from storybook_classics_painted import Doc2, ell_pts, pd, candle, flourish, leaf_simple, rose_bloom, stars_field, gilt_fill
from wise_words_painted import karst, mist_band
import holidays_gouache as hg
import textpath as TP

COL = "faith"
INK = "#3A2418"
FLECK = "#8A6A4A"
lt, dk = hg.lt, hg.dk

GOLD = ("#FBE7A4", "#D9A945", "#8A6020")
BRASS = ("#F6DC8A", "#C89A3A", "#7A5418")
CREAM = ("#FFFDF4", "#F2E8D2", "#C4B190")
WOOL = ("#FFFFFF", "#EFE6D4", "#B8A68A")
WOOD = ("#C8925E", "#8E5A30", "#4E2E14")
DARKWOOD = ("#7A4E30", "#4A2C18", "#22120A")

DESIGNS = {}


def design(*slugs):
    def deco(fn):
        for s in slugs:
            DESIGNS[s] = fn
        return fn
    return deco


# ================================================================ lettering (paths)
def words(x, y, s, font, size, fill, max_w=470, ls=0, wght=None, op=None, anchor="middle"):
    fs = TP.fit(s, font, size, max_w, ls, wght)
    o = f' opacity="{op}"' if op is not None else ""
    return TP.path(s, x, y, font, fs, fill, anchor=anchor, ls=ls, wght=wght, extra=o)


def shared(rows, font, size, max_w, ls=0, wght=None):
    """One size for several rows: the largest that fits them all."""
    return min(TP.fit(r, font, size, max_w, ls, wght) for r in rows)


def gilded(D, x, y, s, font, size, max_w=470, ls=0, wght=None, deboss="#1A0C04", dop=0.55, pal="gold", glow=None):
    fs = TP.fit(s, font, size, max_w, ls, wght)
    g = gilt_fill(D, y - fs * 0.8, y + fs * 0.08, pal)
    out = []
    if glow:
        out.append(TP.path(s, x, y, font, fs, glow, ls=ls, wght=wght, extra=f' opacity="0.35" transform="translate(0 0)" stroke="{glow}" stroke-width="{fs * 0.12:.1f}" stroke-linejoin="round"'))
    out.append(TP.path(s, x + fs * 0.022, y + fs * 0.035, font, fs, deboss, ls=ls, wght=wght, extra=f' opacity="{dop}"'))
    out.append(TP.path(s, x - fs * 0.01, y - fs * 0.015, font, fs, "#FFF8E0", ls=ls, wght=wght, extra=' opacity="0.5"'))
    out.append(TP.path(s, x, y, font, fs, g, ls=ls, wght=wght))
    return "".join(out)


def shadowed(x, y, s, font, size, fill, shadow, max_w=470, ls=0, wght=None, off=(0.02, 0.03), sop=0.5):
    fs = TP.fit(s, font, size, max_w, ls, wght)
    return (TP.path(s, x + fs * off[0], y + fs * off[1], font, fs, shadow, ls=ls, wght=wght, extra=f' opacity="{sop}"')
            + TP.path(s, x, y, font, fs, fill, ls=ls, wght=wght))


VERSES = {
    "shepherd": {"en": (["The Lord is", "my shepherd"], "I shall not want", "PSALM 23:1"),
                 "pt": (["O Senhor é", "o meu pastor"], "nada me faltará", "SALMOS 23:1")},
    "lamp": {"en": (["Thy word is a lamp", "unto my feet"], "and a light unto my path", "PSALM 119:105"),
             "pt": (["Lâmpada para os meus pés", "é tua palavra"], "e luz para o meu caminho", "SALMOS 119:105")},
    "so-loved": {"en": (["For God so loved", "the world"], None, "JOHN 3:16"),
                 "pt": (["Porque Deus amou", "o mundo"], None, "JOÃO 3:16")},
    "beginning": {"en": ("In the beginning was the Word", ["n the beginning", "was the Word"], "JOHN 1:1"),
                  "pt": ("No princípio era o Verbo", ["o princípio", "era o Verbo"], "JOÃO 1:1")},
    "rejoice": {"en": (["Rejoice", "in the Lord always"], None, "PHILIPPIANS 4:4"),
                "pt": (["Regozijai-vos", "sempre no Senhor"], None, "FILIPENSES 4:4")},
}

SLUGS = {
    "shepherd": ("the-lord-is-my-shepherd-pastoral", "o-senhor-e-o-meu-pastor-campo"),
    "lamp": ("a-lamp-unto-my-feet", "lampada-para-os-meus-pes"),
    "so-loved": ("for-god-so-loved-the-world", "porque-deus-amou-o-mundo"),
    "beginning": ("in-the-beginning-was-the-word", "no-principio-era-o-verbo"),
    "rejoice": ("rejoice-in-the-lord", "regozijai-vos-no-senhor"),
}


def lang_of(slug):
    for key, (en, pt) in SLUGS.items():
        if slug == en:
            return key, "en"
        if slug == pt:
            return key, "pt"
    raise KeyError(slug)


# ================================================================ 1. pastoral gouache — The Lord is my shepherd
def sheep(D, x, y, s, seed, flip=False, graze=False):
    rnd = random.Random(seed)
    k = -1 if flip else 1
    out = [cast(D, x, y + 2 * s, 30 * s, 5 * s, strength=0.3, seed=seed)]
    for dx in (-14, -6, 8, 15):
        lx = x + dx * s * k
        out.append(f'<path d="M {lx:.1f} {y - 8 * s:.1f} L {lx + rnd.uniform(-1, 1) * s:.1f} {y:.1f}" stroke="#2E2420" stroke-width="{3.2 * s:.1f}" stroke-linecap="round"/>')
    body = blob_pts(x, y - 18 * s, 25 * s, 15 * s, seed, 0.14, 22)
    out.append(painted(D, body, WOOL, seed, sdir=(0.5, 0.9), sk=0.2, angle=-20, n=26, slen=(4 * s, 9 * s), sw=(1.5, 3), inkw=1.3, hi=0.5))
    for i in range(10):
        a = rnd.uniform(0, math.tau)
        cx, cy = x + math.cos(a) * 17 * s, y - 18 * s + math.sin(a) * 9 * s
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rnd.uniform(3, 5) * s:.1f}" fill="#FFFFFF" opacity="0.55"/>')
    hx, hy = x + 26 * s * k, y - (12 if graze else 24) * s
    head = ell_pts(hx, hy, 8 * s, 11 * s, 0, 360, 16)
    out.append(f'<path d="{smooth_closed(head)}" fill="#3A302A" transform="rotate({(-40 if graze else -15) * k} {hx:.1f} {hy:.1f})"/>')
    out.append(f'<ellipse cx="{hx - 7 * s * k:.1f}" cy="{hy - 7 * s:.1f}" rx="{6 * s:.1f}" ry="{2.6 * s:.1f}" fill="#4A3E36" transform="rotate({20 * k} {hx:.1f} {hy:.1f})"/>')
    out.append(f'<circle cx="{hx - 3 * s * k:.1f}" cy="{hy - 14 * s:.1f}" r="{6 * s:.1f}" fill="#F6F0E4"/>')
    return "".join(out)


def shepherd(slug):
    key, L = lang_of(slug)
    rows, sub, ref = VERSES[key][L]
    D = Doc2("fa-sh" + L)
    out = [sky(D, [(0, "#F2D9B0"), (0.35, "#F8E8C8"), (0.62, "#FCE7C0")], 11, h=600)]
    out.append(soft_glow(D, 430, 300, 190, "#FFE7A8", 0.75))
    out.append(f'<circle cx="430" cy="300" r="34" fill="#FFF2CC" opacity="0.9"/>')
    out.append(blooms(12, ["#E8C890", "#F6D8A8"], 5, (0, 0, 600, 300)))
    # far blue hills, then layered greens
    out.append(hill(D, [(-20, 312), (90, 290), (210, 302), (330, 284), (470, 300), (620, 288)], 600, ("#C8D2C4", "#AAB8AE", "#7E8E86"), 13, inkop=0.25))
    out.append(hill(D, [(-20, 340), (120, 322), (250, 338), (380, 318), (520, 332), (620, 324)], 600, ("#C8D69A", "#9EB070", "#5E7040"), 14, inkop=0.35))
    out.append(hill(D, [(-20, 392), (90, 372), (230, 384), (360, 366), (500, 380), (620, 370)], 600, ("#B8CE7E", "#86A456", "#4A6430"), 15, inkop=0.4))
    # a lone olive tree on the far hill
    out.append(taper([(500, 330), (502, 316), (498, 304)], 4, 2, "#5A4632"))
    out.append(f'<path d="{blob(500, 298, 20, 12, 3, 0.18, 14)}" fill="#7E8A58"/><path d="{blob(494, 294, 12, 8, 4, 0.2, 12)}" fill="#9AA672"/>')
    # winding path
    path = [(250, 600), (276, 540), (250, 486), (300, 440), (330, 404), (360, 382)]
    out.append(taper(catmull(path, 6), 70, 6, "#E8D6A4", 0.95))
    out.append(taper(catmull(path, 6), 40, 3, "#F4E6BE", 0.7))
    out.append(hill(D, [(-20, 470), (100, 452), (180, 466), (220, 480), (220, 640), (-20, 640)], 640, ("#A8C470", "#76984A", "#3E5A28"), 16, inkop=0.4))
    out.append(hill(D, [(330, 486), (420, 460), (520, 470), (620, 456), (620, 640), (330, 640)], 640, ("#A8C470", "#76984A", "#3E5A28"), 17, inkop=0.4))
    out.append(grass(18, (0, 470, 600, 600), ["#4E6E30", "#6E8E40", "#8EAA56"], n=160, h=(8, 18)))
    # the flock grazing on the hillside
    for i, (x, y, s, f, g) in enumerate(((396, 368, 0.62, False, True), (448, 374, 0.58, True, False), (346, 392, 0.7, False, False),
                                         (470, 420, 0.86, True, True), (120, 432, 0.9, False, True), (190, 456, 1.0, True, False),
                                         (430, 470, 1.1, False, False), (86, 520, 1.25, False, False), (520, 540, 1.3, True, True))):
        out.append(sheep(D, x, y, s, 30 + i, f, g))
    # a shepherd's crook leaning in the foreground
    out.append(taper(catmull([(560, 600), (556, 520), (552, 468), (552, 448)], 5), 7, 5, "#6A4A2A"))
    out.append(pline([(552, 450), (552, 432), (566, 420), (580, 428), (580, 444), (572, 450)], "#6A4A2A", 5, 9, 0.95, 1))
    # wildflowers
    rnd = random.Random(19)
    for _ in range(40):
        x, y = rnd.uniform(10, 590), rnd.uniform(500, 590)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(2, 3.6):.1f}" fill="{rnd.choice(["#FFFFFF", "#F6D86A", "#E8A0A8"])}" opacity="0.9"/>')
    # words over the sky
    fs = shared(rows, "playfair", 70, 470, wght=700)
    out.append(shadowed(300, 104, rows[0], "playfair", fs, "#3A2A1A", "#FFF4DA", wght=700, off=(-0.015, -0.02), sop=0.8))
    out.append(shadowed(300, 104 + fs * 0.98, rows[1], "playfair", fs, "#3A2A1A", "#FFF4DA", wght=700, off=(-0.015, -0.02), sop=0.8))
    y = 104 + fs * 0.98 + 46
    if sub:
        out.append(words(300, y, sub, "cormorant", 32, "#7A4E24"))
        y += 34
    out.append(words(300, y, ref, "cinzel", 18, "#5A4028", ls=4, wght=600))
    return finish(D, out, 20)


# ================================================================ 2. candlelit still life — a lamp unto my feet
def open_book(D, cx, cy, w, h, seed):
    """An old Bible lying open, seen from slightly above."""
    out = [cast(D, cx + 10, cy + h * 0.55, w * 0.62, 18, strength=0.6, seed=seed)]
    # leather cover peeking out
    cov = [(cx - w / 2 - 10, cy - h / 2 + 6), (cx, cy - h / 2 + 14), (cx + w / 2 + 10, cy - h / 2 + 6), (cx + w / 2 + 14, cy + h / 2 + 12), (cx, cy + h / 2 + 22), (cx - w / 2 - 14, cy + h / 2 + 12)]
    out.append(painted(D, cov, ("#8A3A2A", "#5A1E16", "#2A0C08"), seed, sdir=(0.4, 1), sk=0.2, angle=-10, n=18, inkw=1.4, hi=0.2))
    for side in (-1, 1):
        x0 = cx
        x1 = cx + side * w / 2
        pts = [(x0, cy - h / 2 + 10), (x0 + side * w * 0.2, cy - h / 2 - 4), (x1, cy - h / 2 + 2), (x1 + side * 2, cy + h / 2), (x0 + side * w * 0.22, cy + h / 2 - 8), (x0, cy + h / 2 + 8)]
        out.append(painted(D, pts, ("#FFF8E4", "#F0E2C0", "#C8B088"), seed + side, sdir=(-side, 0.4), sk=0.25, angle=0, n=14, inkw=1.2, hi=0.5))
        # columns of tiny lines (text)
        rnd = random.Random(seed + 5 + side)
        for col in range(2):
            xa = x0 + side * (16 + col * (w / 4 - 4))
            xb = xa + side * (w / 4 - 20)
            for r in range(13):
                yy = cy - h / 2 + 22 + r * (h - 40) / 13 + (abs(xa - x0) * 0.02)
                if col == 0 and r == 0:
                    out.append(f'<rect x="{min(xa, xb) - 1:.1f}" y="{yy - 6:.1f}" width="9" height="9" fill="#A8302A" opacity="0.8"/>')
                    continue
                L = rnd.uniform(0.6, 1.0)
                out.append(f'<path d="M {xa:.1f} {yy:.1f} L {xa + (xb - xa) * L:.1f} {yy + 0.5:.1f}" stroke="#6A5A4A" stroke-width="1.6" opacity="0.45" stroke-linecap="round"/>')
    out.append(f'<path d="M {cx:.1f} {cy - h / 2 + 10:.1f} L {cx:.1f} {cy + h / 2 + 8:.1f}" stroke="#A8906A" stroke-width="2"/>')
    out.append(f'<path d="{smooth_closed(ell_pts(cx, cy, 14, h / 2, 0, 360, 20))}" fill="{D.lin([(0, "#5A3A20", 0), (0.5, "#5A3A20", 0.35), (1, "#5A3A20", 0)], 0, 0, 1, 0)}"/>')
    # ribbon marker
    out.append(taper([(cx + 2, cy + h / 2 + 4), (cx + 10, cy + h / 2 + 30), (cx + 4, cy + h / 2 + 52)], 6, 5, "#B0262A"))
    return "".join(out)


def lamp(slug):
    key, L = lang_of(slug)
    rows, sub, ref = VERSES[key][L]
    D = Doc2("fa-lp" + L)
    out = [f'<rect width="600" height="600" fill="#1E140E"/>']
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#6A4424", 0.9), (0.55, "#3A2414", 0.6), (1, "#120A06", 0)], cx=0.62, cy=0.62, r=0.7)}"/>')
    out.append(strokes(D.nid(), "M 0 0 H 600 V 420 H 0 Z", (0, 0, 600, 420), ["#3A2616", "#2A1A0E", "#4A301C"], 21, n=60, angle=-80, length=(40, 120), width=(4, 12), opacity=(0.1, 0.3)))
    # table top
    out.append(f'<path d="M 0 430 L 600 414 L 600 600 L 0 600 Z" fill="{D.lin([(0, "#6A4226"), (1, "#2E1A0E")])}"/>')
    out.append(strokes(D.nid(), "M 0 430 L 600 414 L 600 600 L 0 600 Z", (0, 410, 600, 600), ["#7A4E2C", "#4A2C18", "#8A5A34"], 22, n=70, angle=-2, length=(60, 200), width=(1, 4), opacity=(0.15, 0.4)))
    out.append(soft_glow(D, 440, 400, 280, "#FFB04A", 0.42))
    out.append(open_book(D, 250, 486, 300, 112, 23))
    out.append(candle(D, 470, 486, 120, 24, w=26, wax=CREAM, holder=BRASS, glow_r=230))
    out.append(soft_glow(D, 470, 330, 90, "#FFE6A0", 0.4))
    # words in gold
    fs = shared(rows, "playfair", 58, 480, wght=700)
    out.append(gilded(D, 300, 98, rows[0], "playfair", fs, max_w=480, wght=700))
    out.append(gilded(D, 300, 98 + fs * 1.02, rows[1], "playfair", fs, max_w=480, wght=700))
    y = 98 + fs * 1.02 + 44
    if sub:
        out.append(words(300, y, sub, "cormorant", 30, "#E8CFA0"))
        y += 36
    out.append(words(300, y, ref, "cinzel", 17, "#C8A060", ls=4, wght=600))
    return finish(D, out, 25, "#000000", 0.6)


# ================================================================ 3. stained glass — For God so loved the world
GLASS = {"gold": ("#FFE9A0", "#E8B440", "#9A6A10"), "ruby": ("#F07A7A", "#B0262A", "#5A0A10"),
         "blue": ("#7AA8E8", "#2A5AB0", "#0E2A6A"), "green": ("#A8D890", "#4E8E3E", "#1E4A1E"),
         "violet": ("#B89AD8", "#6A4AA0", "#2E1A5A"), "sky": ("#CDE6F6", "#8EC0E4", "#4A80B0"), "white": ("#FFFFFF", "#F4F0E6", "#C8C0B0")}


def pane(D, pts, col, seed):
    l, b, d = GLASS[col]
    path = pd(pts)
    g = D.rad([(0, l), (0.55, b), (1, d)], cx=0.4, cy=0.35, r=0.8)
    rnd = random.Random(seed)
    out = [f'<path d="{path}" fill="{g}"/>']
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    out.append(f'<ellipse cx="{cx + rnd.uniform(-6, 6):.1f}" cy="{cy + rnd.uniform(-6, 6):.1f}" rx="{rnd.uniform(6, 14):.1f}" ry="{rnd.uniform(4, 9):.1f}" fill="#FFFFFF" opacity="{rnd.uniform(0.08, 0.2):.2f}"/>')
    return "".join(out)


def so_loved(slug):
    key, L = lang_of(slug)
    rows, sub, ref = VERSES[key][L]
    D = Doc2("fa-sg" + L)
    # carved sandstone wall
    out = [paper(D.nid(), "#D8C6A4", "#6A5434", 31, 1.4)]
    for r in range(13):
        y0 = r * 48
        off = 0 if r % 2 else 60
        for c in range(-1, 6):
            x0 = c * 120 + off
            out.append(f'<path d="{hg.org_rect(x0 + 2, y0 + 2, 116, 44, 31 + r * 7 + c, 0.8, 8, 2)}" fill="{random.Random(r * 9 + c).choice(["#D2BE98", "#CDB892", "#D8C6A2", "#C8B28A"])}" stroke="#A89270" stroke-width="1.5"/>')
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF4D8", 0.4), (1, "#3A2810", 0.45)], cx=0.5, cy=0.4, r=0.8)}"/>')
    # the window: pointed arch
    cx, top, bot, half = 300, 40, 404, 178
    sp = 196

    def arch_pts(h, inset=0):
        pts = []
        for i in range(19):
            a = math.pi * i / 18
            # gothic: two arcs meeting at the top
            if i <= 9:
                t = i / 9
                x = cx - (half - inset) + (half - inset) * (1 - math.cos(t * math.pi / 2)) * 1.0
                y = sp - (sp - top - inset) * math.sin(t * math.pi / 2)
            else:
                t = (18 - i) / 9
                x = cx + (half - inset) - (half - inset) * (1 - math.cos(t * math.pi / 2)) * 1.0
                y = sp - (sp - top - inset) * math.sin(t * math.pi / 2)
            pts.append((x, y))
        return [(cx - half + inset, bot - inset)] + pts + [(cx + half - inset, bot - inset)]
    outer = arch_pts(0, -16)
    out.append(f'<path d="{pd(outer)}" fill="#B8A07A" stroke="#7A6440" stroke-width="3"/>')
    out.append(f'<path d="{pd(arch_pts(0, -6))}" fill="#8A7454"/>')
    win = arch_pts(0, 0)
    cid = D.clip(f'<path d="{pd(win)}"/>')
    art = [f'<rect x="0" y="0" width="600" height="600" fill="#1A1A2A"/>']
    # radiating panes from a sun-burst behind a dove
    ox, oy = cx, 210
    rays = 12
    for ring, (r0, r1, cols) in enumerate(((0, 60, ["gold", "white"]), (60, 130, ["gold", "sky"]), (130, 210, ["blue", "violet"]), (210, 420, ["ruby", "blue", "green"]))):
        for i in range(rays):
            a0 = math.tau * (i + (0.5 if ring % 2 else 0)) / rays
            a1 = math.tau * (i + 1 + (0.5 if ring % 2 else 0)) / rays
            pts = [(ox + r0 * math.cos(a0), oy + r0 * math.sin(a0)), (ox + r1 * math.cos(a0), oy + r1 * math.sin(a0)),
                   (ox + r1 * math.cos(a1), oy + r1 * math.sin(a1)), (ox + r0 * math.cos(a1), oy + r0 * math.sin(a1))]
            art.append(pane(D, pts, cols[i % len(cols)], 40 + ring * 20 + i))
    lead = []
    for ring_r in (60, 130, 210):
        lead.append(f'<circle cx="{ox}" cy="{oy}" r="{ring_r}" fill="none" stroke="#1E1A18" stroke-width="5"/>')
    for i in range(rays * 2):
        a = math.tau * i / (rays * 2)
        r0 = 0 if i % 2 == 0 else 60
        lead.append(f'<path d="M {ox + r0 * math.cos(a):.1f} {oy + r0 * math.sin(a):.1f} L {ox + 420 * math.cos(a):.1f} {oy + 420 * math.sin(a):.1f}" stroke="#1E1A18" stroke-width="4.5"/>')
    art.append(f'<g>{"".join(lead)}</g>')
    # the globe (the world) beneath the dove
    art.append(f'<circle cx="{ox}" cy="{oy + 116}" r="46" fill="{D.rad([(0, "#9AD0E8"), (0.6, "#3A7AB8"), (1, "#123E6A")], cx=0.38, cy=0.35)}"/>')
    for k, (dx, dy, rx, ry, rot) in enumerate(((-18, -14, 22, 30, -20), (24, 10, 18, 26, 15), (-6, 34, 14, 10, 0))):
        art.append(f'<path d="{blob(ox + dx * 0.75, oy + 116 + dy * 0.75, rx * 0.75, ry * 0.75, 50 + k, 0.25, 12, rot)}" fill="#6EA858"/>')
    # dove
    def P(x, y, s=2.0):
        return f"{ox + x * s:.1f} {oy - 10 + y * s:.1f}"
    dove = (f"M {P(-52, 6)} C {P(-40, -6)} {P(-22, -10)} {P(-6, -8)} C {P(2, -24)} {P(16, -30)} {P(28, -24)} "
            f"C {P(36, -20)} {P(40, -14)} {P(50, -14)} L {P(40, -8)} C {P(36, 6)} {P(22, 20)} {P(0, 22)} C {P(-18, 24)} {P(-36, 18)} {P(-52, 6)} Z")
    wing_l = f"M {P(-10, -6)} C {P(-40, -40)} {P(-60, -66)} {P(-70, -84)} C {P(-40, -76)} {P(-14, -60)} {P(4, -18)} Z"
    wing_r = f"M {P(-4, -6)} C {P(6, -46)} {P(26, -74)} {P(48, -88)} C {P(44, -60)} {P(30, -30)} {P(10, -6)} Z"
    tail = f"M {P(-50, 6)} L {P(-74, -2)} L {P(-70, 12)} L {P(-76, 22)} L {P(-48, 14)} Z"
    art.append(f'<circle cx="{ox}" cy="{oy + 116}" r="46" fill="none" stroke="#1E1A18" stroke-width="5"/>')
    for d in (tail, wing_l, wing_r, dove):
        art.append(f'<path d="{d}" fill="{D.rad([(0, "#FFFFFF"), (1, "#DCE2EA")], cx=0.4, cy=0.3)}"/>')
    for d in (tail, wing_l, wing_r, dove):
        art.append(f'<path d="{d}" fill="none" stroke="#1E1A18" stroke-width="4" stroke-linejoin="round"/>')
    art.append(f'<circle cx="{ox + 28 * 2.0:.1f}" cy="{oy - 20 - 21 * 2.0:.1f}" r="4" fill="#1E1A18"/>')
    # light streaming through
    art.append(f'<rect width="600" height="600" fill="{D.lin([(0, "#FFFFFF", 0.25), (0.5, "#FFFFFF", 0), (1, "#000000", 0.15)], 0, 0, 1, 1)}"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<path d="{pd(win)}" fill="none" stroke="#1E1A18" stroke-width="6"/>')
    out.append(f'<path d="M {cx - half} {sp + 4} L {cx + half} {sp + 4}" stroke="#1E1A18" stroke-width="0"/>')
    # sill
    out.append(f'<path d="{hg.org_rect(cx - half - 30, bot + 2, (half + 30) * 2, 22, 3, 0.6, 10, 2)}" fill="#C8B28A" stroke="#7A6440" stroke-width="2.5"/>')
    out.append(f'<rect x="{cx - half - 30}" y="{bot + 18}" width="{(half + 30) * 2}" height="6" fill="#6A5434" opacity="0.4"/>')
    # carved words below
    fs = shared(rows, "cinzel", 46, 500, ls=2, wght=700)
    y = bot + 70
    for i, r in enumerate(rows):
        out.append(TP.path(r, 300 + 1.4, y + i * fs * 1.08 + 1.8, "cinzel", fs, "#FFF4DA", ls=2, wght=700, extra=' opacity="0.6"'))
        out.append(TP.path(r, 300, y + i * fs * 1.08, "cinzel", fs, "#3A2410", ls=2, wght=700))
    out.append(words(300, 584, ref, "cinzel", 16, "#5A4224", ls=5, wght=600))
    return finish(D, out, 32)


# ================================================================ 4. illuminated manuscript — In the beginning was the Word
def vine(D, pts, seed, col="#2A5AB0", leaf=("#E07060", "#3E7E4E", "#D9A945")):
    rnd = random.Random(seed)
    out = [pline(catmull(pts, 6), col, 2.4, seed, 0.95, 1)]
    c = catmull(pts, 6)
    for i in range(2, len(c) - 1, 3):
        x, y = c[i]
        side = 1 if i % 2 else -1
        col_ = rnd.choice(leaf)
        a = rnd.uniform(0, 360)
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="3.2" fill="{col_}" transform="rotate({a:.0f} {x:.1f} {y:.1f}) translate({6 * side} 0)"/>')
        if rnd.random() < 0.5:
            out.append(f'<circle cx="{x + rnd.uniform(-10, 10):.1f}" cy="{y + rnd.uniform(-10, 10):.1f}" r="3" fill="{GOLD[1]}" stroke="#7A5418" stroke-width="0.8"/>')
    return "".join(out)


def beginning(slug):
    key, L = lang_of(slug)
    full, rows, ref = VERSES[key][L]
    D = Doc2("fa-il" + L)
    out = [paper(D.nid(), "#F2E4C4", "#7A5A34", 41, 1.6)]
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF8E4", 0.5), (0.7, "#C8A870", 0.15), (1, "#7A5428", 0.45)], cx=0.5, cy=0.5, r=0.75)}"/>')
    out.append(blooms(42, ["#C8A06A", "#B89060"], 6))
    # gold and blue border bars
    for (x0, y0, w, h) in ((34, 34, 532, 10), (34, 556, 532, 10), (34, 34, 10, 532), (556, 34, 10, 532)):
        out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{gilt_fill(D, y0, y0 + h)}" stroke="#7A5418" stroke-width="1"/>')
    out.append(f'<rect x="50" y="50" width="500" height="500" fill="none" stroke="#2A5AB0" stroke-width="2"/>')
    out.append(f'<rect x="56" y="56" width="488" height="488" fill="none" stroke="#B0262A" stroke-width="1"/>')
    # vines in the margins
    out.append(vine(D, [(70, 520), (90, 470), (72, 420), (92, 370), (74, 320)], 43))
    out.append(vine(D, [(530, 520), (510, 470), (528, 420), (508, 370), (526, 320)], 44, col="#B0262A"))
    out.append(vine(D, [(80, 530), (160, 512), (240, 530), (320, 512), (400, 530), (480, 512), (520, 530)], 45))
    # the great initial: gold square, blue letter, red filigree
    x0, y0, s = 82, 78, 150
    out.append(f'<rect x="{x0 + 4}" y="{y0 + 5}" width="{s}" height="{s}" fill="#5A3A1A" opacity="0.35"/>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="{gilt_fill(D, y0, y0 + s)}" stroke="#7A5418" stroke-width="2"/>')
    out.append(f'<rect x="{x0 + 10}" y="{y0 + 10}" width="{s - 20}" height="{s - 20}" fill="#B0262A"/>')
    pat = "".join(f'<circle cx="{x0 + 18 + (i % 7) * 19:.1f}" cy="{y0 + 18 + (i // 7) * 19:.1f}" r="2.4" fill="#F6D88A" opacity="0.8"/>' for i in range(49))
    out.append(pat)
    for k, (a, b) in enumerate(((x0 + 30, y0 + 120), (x0 + 120, y0 + 40))):
        out.append(f'<path d="M {a} {b} q 20 -30 40 -10 q 10 14 -6 18" fill="none" stroke="#F6D88A" stroke-width="2.4"/>')
    letter = full[0]
    out.append(TP.path(letter, x0 + s / 2 + 3, y0 + s * 0.84 + 3, "dmserif", 140, "#2A1206", extra=' opacity="0.5"'))
    out.append(TP.path(letter, x0 + s / 2, y0 + s * 0.84, "dmserif", 140, "#2A5AB0"))
    out.append(TP.path(letter, x0 + s / 2, y0 + s * 0.84, "dmserif", 140, "none", extra=' stroke="#FFFFFF" stroke-width="2" stroke-opacity="0.7"'))
    # the words: first line beside the initial, then full width
    fs = shared(rows, "playfair", 50, 300, wght=700)
    out.append(words(x0 + s + 14, y0 + 62, rows[0], "playfair", fs, "#2A1A10", max_w=310, wght=700, anchor="start"))
    out.append(words(x0 + s + 14, y0 + 62 + fs * 1.1, rows[1], "playfair", fs, "#2A1A10", max_w=310, wght=700, anchor="start"))
    # a little scene panel: light breaking over the waters (Genesis echo), framed in gold
    px0, py0, px1, py1 = 120, 268, 480, 462
    cid = D.clip(f'<rect x="{px0}" y="{py0}" width="{px1 - px0}" height="{py1 - py0}" rx="4"/>')
    art = [f'<rect x="{px0}" y="{py0}" width="{px1 - px0}" height="{py1 - py0}" fill="{D.lin([(0, "#1E2E6A"), (0.55, "#6A7AB8"), (1, "#F6D8A0")])}"/>']
    art.append(stars_field(46, (px0, py0, px1, py0 + 80), 30))
    for i in range(14):
        a = math.radians(200 + i * 10)
        art.append(f'<path d="M 300 400 L {300 + 360 * math.cos(a):.1f} {400 + 360 * math.sin(a):.1f} L {300 + 360 * math.cos(a + 0.06):.1f} {400 + 360 * math.sin(a + 0.06):.1f} Z" fill="#FFF0B8" opacity="0.18"/>')
    art.append(soft_glow(D, 300, 400, 140, "#FFE9A0", 0.9))
    art.append(f'<circle cx="300" cy="404" r="30" fill="#FFF6D0"/>')
    art.append(f'<rect x="{px0}" y="404" width="{px1 - px0}" height="60" fill="{D.lin([(0, "#3A5A8A"), (1, "#1A2A4A")])}"/>')
    for k in range(9):
        yy = 412 + k * 6
        art.append(f'<path d="M {px0} {yy} q 30 -4 60 0 t 60 0 t 60 0 t 60 0 t 60 0 t 60 0" fill="none" stroke="#FFE8A8" stroke-width="1.4" opacity="{0.6 - k * 0.05:.2f}"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<rect x="{px0 - 6}" y="{py0 - 6}" width="{px1 - px0 + 12}" height="{py1 - py0 + 12}" rx="6" fill="none" stroke="{gilt_fill(D, py0, py1)}" stroke-width="7"/>')
    out.append(f'<rect x="{px0 - 11}" y="{py0 - 11}" width="{px1 - px0 + 22}" height="{py1 - py0 + 22}" rx="8" fill="none" stroke="#2A5AB0" stroke-width="1.6"/>')
    out.append(words(300, 500, ref, "cinzel", 20, "#B0262A", ls=5, wght=700))
    return finish(D, out, 47)


# ================================================================ 5. watercolour botanical wreath — Rejoice in the Lord
def rejoice(slug):
    key, L = lang_of(slug)
    rows, sub, ref = VERSES[key][L]
    D = Doc2("fa-rj" + L)
    out = [paper(D.nid(), "#FBF6EC", "#9A8A70", 51, 1.0)]
    out.append(blooms(52, ["#F2D8D0", "#E4EAD8", "#F6E8C8"], 7, (40, 40, 560, 560), r=(60, 140), op=(0.15, 0.3)))
    rnd = random.Random(53)
    R = 212
    # leafy wreath, open at the bottom-right
    for i in range(110):
        a = math.radians(-60 + i * 2.7)
        x, y = 300 + R * math.cos(a), 300 + R * math.sin(a)
        ang = math.degrees(a) + 90 + rnd.uniform(-30, 30)
        pal = rnd.choice([("#C8DAB0", "#7EA070", "#3E5A3A"), ("#D8E2C0", "#9AB08A", "#56704E"), ("#B8CCA8", "#6A8E6A", "#2E4A32")])
        out.append(leaf_simple(D, x + rnd.uniform(-10, 10), y + rnd.uniform(-10, 10), rnd.uniform(26, 40), rnd.uniform(9, 14), ang, pal, 60 + i, inkw=0.8))
    out.append(ink(smooth_open([(300 + R * math.cos(math.radians(a)), 300 + R * math.sin(math.radians(a))) for a in range(-60, 236, 8)]), "#6A7A4A", 1.6, 54, 1, 0.7))
    # roses, buds and small flowers along the wreath
    for k, a in enumerate((-40, 20, 70, 120, 170, 215)):
        x, y = 300 + R * math.cos(math.radians(a)), 300 + R * math.sin(math.radians(a))
        pal = [("#FAD4D0", "#E88A88", "#A8404A"), ("#FDF2E4", "#F2D2B0", "#C88E60"), ("#FCE2C8", "#F0A878", "#B85A3A")][k % 3]
        out.append(rose_bloom(D, x, y, 30 if k % 2 == 0 else 22, 70 + k, pal=pal, rot_=rnd.uniform(0, 90)))
    for k in range(18):
        a = math.radians(rnd.uniform(-60, 230))
        x, y = 300 + (R + rnd.uniform(-26, 26)) * math.cos(a), 300 + (R + rnd.uniform(-26, 26)) * math.sin(a)
        col = rnd.choice(["#FFFFFF", "#F6D86A", "#C8B8E8"])
        for p in range(5):
            pa = math.tau * p / 5
            out.append(f'<ellipse cx="{x + 5 * math.cos(pa):.1f}" cy="{y + 5 * math.sin(pa):.1f}" rx="4.2" ry="2.6" fill="{col}" stroke="#8A7A6A" stroke-width="0.5" transform="rotate({math.degrees(pa):.0f} {x + 5 * math.cos(pa):.1f} {y + 5 * math.sin(pa):.1f})"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#E8A040"/>')
    # a ribbon tail
    out.append(taper(catmull([(468, 430), (500, 470), (488, 520), (520, 548)], 6), 10, 4, "#E8A8A0", 0.9))
    out.append(taper(catmull([(468, 430), (450, 480), (470, 530)], 6), 9, 3, "#D88A86", 0.9))
    # words
    big = TP.fit(rows[0], "playfair", 92, 330, wght=700)
    out.append(shadowed(300, 270, rows[0], "playfair", big, "#7A3A3A", "#F2D8D0", wght=700, off=(0.02, 0.03), sop=0.9))
    out.append(words(300, 320, rows[1], "cormorant", 44, "#4E5E36", max_w=330))
    out.append(flourish(300, 350, 110, "#B08A5A", 1.6, True, 55))
    out.append(words(300, 386, ref, "cinzel", 17, "#6A5A3A", max_w=260, ls=4, wght=600))
    return finish(D, out, 56, INK, 0.7)


# ================================================================ 6. Shabbat table — Shabbat Shalom
def challah(D, cx, cy, w, seed):
    out = [cast(D, cx + 6, cy + 18, w * 0.55, 12, strength=0.5, seed=seed)]
    n = 6
    for i in range(n):
        t = (i - (n - 1) / 2) / n
        x = cx + t * w * 0.95
        r = w * 0.13 * (1 - abs(t) * 0.7)
        for side in (-1, 1):
            bx, by = x + side * r * 0.3, cy + side * r * 0.25
            pts = ell_pts(bx, by, r * 1.05, r * 0.82, 0, 360, 18)
            out.append(painted(D, pts, ("#F6C27A", "#C8782E", "#6A3010"), seed + i * 3 + side, sdir=(0.5, 1), sk=0.25, angle=30 * side, n=8, inkw=1.0, hi=0.55, hik=0.15))
    rnd = random.Random(seed)
    for _ in range(46):
        x, y = cx + rnd.uniform(-w * 0.45, w * 0.45), cy + rnd.uniform(-w * 0.12, w * 0.06)
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.6" ry="0.9" fill="#FFF8E8" transform="rotate({rnd.uniform(0, 180):.0f} {x:.1f} {y:.1f})"/>')
    return "".join(out)


@design("shabbat-shalom")
def shabbat(slug):
    D = Doc2("fa-sb")
    out = [f'<rect width="600" height="600" fill="{D.lin([(0, "#1C2A48"), (1, "#2E3E62")])}"/>']
    out.append(stars_field(61, (0, 0, 600, 200), 50, cols=("#FFF6D8", "#DCE6FF"), r=(0.6, 1.6)))
    # window with the evening sky
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#F6C86A", 0.55), (0.5, "#C8784A", 0.2), (1, "#1C2A48", 0)], cx=0.5, cy=0.62, r=0.6)}"/>')
    # white tablecloth with blue stripe
    cloth = [(0, 430), (600, 430), (600, 600), (0, 600)]
    out.append(painted(D, rect_pts(-10, 426, 610, 610, 30, 62, 0.6), ("#FFFFFF", "#ECE8E0", "#B8B2A6"), 62, sdir=(0, 1), sk=0.1, angle=0, n=30, inkw=0, hi=0.3))
    out.append(f'<rect x="0" y="452" width="600" height="8" fill="#3A5A9A" opacity="0.85"/><rect x="0" y="464" width="600" height="3" fill="#3A5A9A" opacity="0.7"/>')
    out.append(soft_glow(D, 300, 380, 280, "#FFC060", 0.32))
    # candlesticks (silver) and candles
    for k, x in enumerate((206, 394)):
        out.append(candle(D, x, 446, 110, 63 + k, w=22, wax=CREAM, holder=("#FFFFFF", "#C8CED8", "#6A7484"), glow_r=160))
        # tall stem of the candlestick
        stem = [(x - 7, 442), (x - 5, 400), (x - 10, 392), (x + 10, 392), (x + 5, 400), (x + 7, 442)]
    out.append(challah(D, 300, 528, 230, 66))
    # the cover cloth under the challah
    out.append(f'<path d="M 170 548 Q 300 572 430 548 L 440 566 Q 300 596 160 566 Z" fill="#3A5A9A" opacity="0.9"/>')
    # Hebrew and English
    out.append(gilded(D, 300, 120, "שַׁבָּת שָׁלוֹם", "hebrew", 92, max_w=440, deboss="#0A1020", dop=0.7))
    out.append(words(300, 196, "Shabbat Shalom", "playfair", 52, "#FFF4DA", wght=700))
    out.append(words(300, 240, "A PEACEFUL SABBATH", "cinzel", 24, "#E8C878", ls=5, wght=600))
    return finish(D, out, 67, "#000000", 0.5)


# ================================================================ 7. zellige tiles and an arch — Bismillah
def zellige_tile(cx, cy, s, c1, c2, c3):
    """An eight-pointed star tile with its cross-shaped neighbours (classic Moroccan zellige)."""
    def star8(r1, r2):
        pts = []
        for i in range(16):
            r = r1 if i % 2 == 0 else r2
            a = math.radians(22.5 * i)
            pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
        return " ".join(pts)
    return (f'<rect x="{cx - s / 2:.1f}" y="{cy - s / 2:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{c3}"/>'
            f'<polygon points="{star8(s * 0.5, s * 0.36)}" fill="{c1}" stroke="#F6F0E2" stroke-width="2"/>'
            f'<polygon points="{star8(s * 0.26, s * 0.18)}" fill="{c2}" stroke="#F6F0E2" stroke-width="1.5"/>')


@design("bismillah-arch")
def bismillah_arch(slug):
    D = Doc2("fa-bz")
    out = [f'<rect width="600" height="600" fill="#F4EEE0"/>']
    s = 60
    for r in range(11):
        for c in range(11):
            out.append(zellige_tile(c * s, r * s, s, "#2E6E64", "#C8643A" if (r + c) % 2 else "#D9A945", "#1E4A46"))
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF6E0", 0.25), (1, "#0A1A18", 0.45)], cx=0.5, cy=0.45, r=0.75)}"/>')
    # horseshoe arch opening onto the night
    cx, cy, R = 300, 236, 158
    arch = []
    for i in range(41):
        a = math.radians(130 + i * 7)
        arch.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    arch = [(arch[0][0], 560)] + arch + [(arch[-1][0], 560)]
    frame_out = [(cx + (x - cx) * 1.13, (cy + (y - cy) * 1.12) if y < 560 else 572) for x, y in arch]
    out.append(f'<path d="{pd(frame_out)}" fill="#F2E6CC" stroke="#8A6A3A" stroke-width="2"/>')
    # carved band of the frame: small dots
    for i in range(0, len(arch), 2):
        x, y = arch[i]
        x2, y2 = cx + (x - cx) * 1.065, (cy + (y - cy) * 1.06) if y < 560 else y
        out.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="3" fill="#C8A05A"/>')
    cid = D.clip(f'<path d="{pd(arch)}"/>')
    art = [f'<rect width="600" height="600" fill="{D.lin([(0, "#0E1A3A"), (0.6, "#24386A"), (1, "#5A5A8A")])}"/>']
    art.append(stars_field(71, (120, 60, 480, 400), 60))
    # crescent moon
    art.append(f'<circle cx="352" cy="150" r="34" fill="#FFF0C0"/><circle cx="366" cy="140" r="30" fill="#14244A"/>')
    art.append(soft_glow(D, 352, 150, 80, "#FFF0C0", 0.25))
    # city of domes and minaret silhouettes
    sil = "M 140 560 L 140 430 L 170 430 L 170 400 Q 200 350 230 400 L 230 430 L 262 430 L 262 380 L 268 330 L 274 380 L 274 430 L 300 430 Q 300 380 340 372 Q 380 380 380 430 L 410 430 L 410 410 Q 430 384 450 410 L 450 430 L 470 430 L 470 560 Z"
    art.append(f'<path d="{sil}" fill="#0A1228"/>')
    for (x, y) in ((190, 446), (214, 446), (318, 450), (360, 450), (426, 446), (154, 470), (444, 474)):
        art.append(f'<rect x="{x}" y="{y}" width="6" height="10" rx="3" fill="#F6C86A" opacity="0.85"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<path d="{pd(arch)}" fill="none" stroke="#8A6A3A" stroke-width="3"/>')
    # hanging lanterns
    for k, (x, top, h) in enumerate(((228, 74, 120), (372, 74, 150))):
        out.append(f'<path d="M {x} {top} L {x} {top + h}" stroke="#5A4020" stroke-width="1.6"/>')
        y = top + h
        out.append(soft_glow(D, x, y + 24, 60, "#FFC060", 0.55))
        body = [(x - 14, y + 8), (x + 14, y + 8), (x + 20, y + 30), (x + 10, y + 48), (x - 10, y + 48), (x - 20, y + 30)]
        out.append(f'<path d="{pd(body)}" fill="#F9D27A" stroke="#6A4A1A" stroke-width="2"/>')
        out.append(f'<path d="M {x - 10} {y + 8} L {x - 10} {y + 48} M {x + 10} {y + 8} L {x + 10} {y + 48} M {x - 20} {y + 30} L {x + 20} {y + 30}" stroke="#6A4A1A" stroke-width="1.2" opacity="0.7"/>')
        out.append(f'<path d="M {x - 12} {y + 8} Q {x} {y - 10} {x + 12} {y + 8} Z" fill="#C89A3A" stroke="#6A4A1A" stroke-width="1.5"/>')
        out.append(f'<path d="M {x - 8} {y + 48} L {x + 8} {y + 48} L {x} {y + 60} Z" fill="#C89A3A" stroke="#6A4A1A" stroke-width="1.5"/>')
    # cream plaque with the words
    out.append(f'<path d="{hg.org_rect(56, 404, 488, 172, 72, 0.5, 10, 8)}" fill="#F8F2E2" stroke="#8A6A3A" stroke-width="2.4"/>')
    out.append(f'<path d="{hg.org_rect(64, 412, 472, 156, 73, 0.4, 10, 6)}" fill="none" stroke="#C8A05A" stroke-width="1.2"/>')
    out.append(gilded(D, 300, 482, "بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ", "arabic", 84, max_w=450, deboss="#3A2A10", dop=0.4))
    out.append(words(300, 558, "IN THE NAME OF GOD", "cinzel", 26, "#1E4A46", max_w=420, ls=4, wght=700))
    return finish(D, out, 74, INK, 0.6)


# ================================================================ 8. lotus pond at dawn — Om
def lotus_flower(D, cx, cy, s, seed, pal=("#FFE6EC", "#F2A0B4", "#B8506A")):
    rnd = random.Random(seed)
    out = []
    for ang, ln, w in ((-70, 0.75, 0.5), (70, 0.75, 0.5), (-45, 0.95, 0.6), (45, 0.95, 0.6), (-20, 1.05, 0.62), (20, 1.05, 0.62), (0, 1.1, 0.6)):
        L = 60 * ln * s
        W = 24 * w * s
        pts = [(cx, cy)] + [(cx + W * math.sin(math.pi * t) * (1 - t * 0.3) * (-1 if k == 0 else 1), cy - L * t) for k in (0,) for t in [i / 8 for i in range(1, 8)]] + [(cx, cy - L)] + \
              [(cx + W * math.sin(math.pi * t) * (1 - t * 0.3), cy - L * t) for t in [i / 8 for i in range(7, 0, -1)]]
        pts = [(cx + (x - cx) * math.cos(math.radians(ang)) - (y - cy) * math.sin(math.radians(ang)),
                cy + (x - cx) * math.sin(math.radians(ang)) + (y - cy) * math.cos(math.radians(ang))) for x, y in pts]
        out.append(painted(D, pts, pal, seed + int(ang), sdir=(0, 1), sk=0.25, angle=-90 + ang, n=10, slen=(6 * s, 14 * s), inkw=1.1, hi=0.55, hik=0.12))
    out.append(f'<ellipse cx="{cx:.1f}" cy="{cy - 6 * s:.1f}" rx="{10 * s:.1f}" ry="{5 * s:.1f}" fill="#F2C84A"/>')
    return "".join(out)


def lily_pad(D, cx, cy, rx, seed):
    pts = ell_pts(cx, cy, rx, rx * 0.32, 0, 330, 22) + [(cx, cy)]
    return painted(D, pts, ("#A8C88A", "#5E8A5A", "#2E4E32"), seed, sdir=(0, 1), sk=0.2, angle=0, n=14, inkw=1.0, hi=0.4)


@design("om-lotus-pond")
def om_pond(slug):
    D = Doc2("fa-om")
    out = [sky(D, [(0, "#F6C8A8"), (0.45, "#FBE2C2"), (0.62, "#FFF0D8")], 81, h=600)]
    out.append(soft_glow(D, 300, 330, 240, "#FFE2A0", 0.8))
    out.append(f'<circle cx="300" cy="330" r="62" fill="#FFF0C8" opacity="0.85"/>')
    out.append(hill(D, [(-20, 340), (120, 326), (260, 336), (420, 322), (620, 334)], 360, ("#E8C8B8", "#D0A8A0", "#A88080"), 82, inkop=0.2))
    # water
    out.append(f'<rect x="0" y="352" width="600" height="248" fill="{D.lin([(0, "#F4D8C0"), (0.3, "#C8B8B8"), (1, "#5E7A86")])}"/>')
    out.append(f'<ellipse cx="300" cy="372" rx="70" ry="10" fill="#FFF4D8" opacity="0.7"/>')
    for k in range(12):
        y = 362 + k * 18
        out.append(f'<path d="M {40 + (k * 37) % 120} {y} l {120 + k * 6} 0" stroke="#FFF4E0" stroke-width="1.6" opacity="{0.55 - k * 0.035:.2f}" stroke-linecap="round"/>')
    for i, (x, y, r) in enumerate(((90, 470, 62), (500, 452, 54), (190, 560, 80), (430, 556, 74), (300, 482, 40), (40, 560, 40))):
        out.append(lily_pad(D, x, y, r, 83 + i))
    out.append(lotus_flower(D, 300, 470, 1.25, 90))
    out.append(lotus_flower(D, 112, 456, 0.7, 91, ("#FFFFFF", "#F6D6DE", "#C8869A")))
    out.append(lotus_flower(D, 486, 440, 0.75, 92))
    out.append(lotus_flower(D, 448, 546, 0.6, 93, ("#FFFFFF", "#F6D6DE", "#C8869A")))
    # Om in gold over the sun
    out.append(gilded(D, 300, 300, "ॐ", "deva", 165, deboss="#6A2A10", dop=0.45))
    out.append(words(300, 78, "Om Shanti", "playfair", 64, "#7A2E18", wght=700))
    out.append(words(300, 124, "PEACE, PEACE, PEACE", "cinzel", 24, "#8A4A2A", ls=5, wght=600))
    return finish(D, out, 95, INK, 0.6)


# ================================================================ 9. sumi-e ink wash — hatred ceases by love
@design("hatred-ceases-by-love")
def ink_wash(slug):
    D = Doc2("fa-sm")
    out = [paper(D.nid(), "#F3ECDD", "#6A5A44", 101, 1.3)]
    out.append(blooms(102, ["#D8D0C0", "#C8C0B0"], 5, (0, 120, 600, 520), r=(80, 160), op=(0.08, 0.18)))
    # a pale sun
    out.append(f'<circle cx="438" cy="250" r="34" fill="#D8503A" opacity="0.75"/>')
    # three ranges of rounded peaks, far to near, each fading into mist at its foot
    ranges = (
        (330, ("#DCD8CE", "#C2BEB4", "#9A968C"), [(-40, 120, 300), (90, 170, 260), (230, 120, 200), (360, 150, 290), (520, 190, 250), (640, 120, 220)], 0.5),
        (420, ("#B4B0A6", "#7E7A72", "#3E3C38"), [(-30, 160, 220), (110, 220, 300), (300, 150, 200), (460, 230, 280), (640, 160, 200)], 0.2),
        (520, ("#8A8880", "#4A4844", "#141412"), [(-20, 200, 240), (150, 170, 180), (430, 180, 200), (620, 240, 250)], 0.0))
    for k, (base, pal, peaks, haze) in enumerate(ranges):
        for j, (x, w, h) in enumerate(peaks):
            out.append(karst(D, x, base, w, h * 0.62, 110 + k * 10 + j, pal, haze=haze, lean=0.04 * (1 if j % 2 else -1), texture=True))
        out.append(mist_band(D, 300, base - 6, 380, 46, 0.96, "#F3ECDD"))
    out.append(f'<rect x="0" y="540" width="600" height="60" fill="{D.lin([(0, "#F3ECDD", 0), (0.5, "#F3ECDD", 0.9), (1, "#F3ECDD", 1)])}"/>')
    # a small boat on the misty water
    out.append(f'<path d="M 214 470 Q 240 480 270 470 L 262 476 Q 240 482 220 476 Z" fill="#1E1E1E"/>')
    out.append(f'<path d="M 236 470 L 238 448" stroke="#1E1E1E" stroke-width="1.4"/><path d="M 228 470 q 6 -12 14 -14" stroke="#1E1E1E" stroke-width="1" fill="none"/>')
    out.append(f'<path d="M 200 484 l 90 0 M 226 490 l 40 0" stroke="#8A8880" stroke-width="1" opacity="0.6"/>')
    # a pine branch reaching in from the right, sumi strokes
    br = [(610, 214), (560, 226), (506, 220), (462, 236)]
    out.append(taper(catmull(br, 6), 10, 2, "#1E1E1E", 0.9))
    rnd = random.Random(103)
    for (x, y) in catmull(br, 3)[1:]:
        for _ in range(11):
            a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
            L = rnd.uniform(12, 18)
            out.append(f'<path d="M {x:.1f} {y:.1f} l {L * math.cos(a):.1f} {L * math.sin(a):.1f}" stroke="#2E3A2A" stroke-width="1.7" opacity="0.85" stroke-linecap="round"/>')
    # red seal with the dharma wheel
    out.append(f'<rect x="494" y="500" width="50" height="50" rx="5" fill="#B8281E" opacity="0.92"/>')
    out.append(f'<circle cx="519" cy="525" r="14" fill="none" stroke="#F6E8D8" stroke-width="2.4"/>')
    for i in range(8):
        a = math.radians(i * 45)
        out.append(f'<path d="M {519 + 4 * math.cos(a):.1f} {525 + 4 * math.sin(a):.1f} L {519 + 18 * math.cos(a):.1f} {525 + 18 * math.sin(a):.1f}" stroke="#F6E8D8" stroke-width="2"/>')
    out.append(words(300, 92, "Hatred ceases", "playfair", 76, "#1E1E1E", wght=700))
    out.append(words(300, 170, "by love", "playfair", 76, "#1E1E1E", wght=700))
    out.append(words(300, 214, "this is an old rule", "cormorant", 44, "#5A4A3A"))
    out.append(words(250, 534, "THE DHAMMAPADA", "cinzel", 24, "#2A2A26", ls=5, wght=700))
    return finish(D, out, 104, "#1E1E1E", 0.5)


def build(slugs=None):
    for s in (slugs or list(DESIGNS)):
        save(COL, s, DESIGNS[s](s))
        print("made", s)


if __name__ == "__main__":
    build(sys.argv[1:] or None)

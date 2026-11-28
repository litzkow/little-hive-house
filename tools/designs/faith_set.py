"""Faith: Bible verses in English, Portuguese and Spanish (Nov 2026), each verse in its own style.

Every verse has one painting and three lettering versions (en / pt / es), so a church friend can give the same magnet
in her own language. Styles were chosen with Thiago: the watercolour wreath and the stained-glass window were his
favourites; the rest add simpler, sweeter, "standard" looks (boho rainbow, line-art lamp, soft watercolour
mountains, farmhouse laurel, retro sunburst, classic symbols, wheat, sunflowers, a watercolour heart, an aged-paper
plaque and an illuminated page). No sheep or cartoon Bibles (he found them childish).

Wording: short, well-known lines. English mostly King James, Portuguese Almeida, Spanish Reina-Valera, using the
familiar modern phrasing people say in church where the old one sounds stiff (all short phrases).

Run from tools/designs:  python3 faith_set.py [slug ...]
"""
import math
import random
import sys

from common import save
from fall_gouache_a import blooms, cast, catmull, finish, hill, painted, pline, sky, soft_glow, taper
from gouache import blob, blob_pts, ink, paper, smooth_closed, smooth_open, strokes, wash
from storybook_classics_painted import Doc2, ell_pts, pd, flourish, leaf_simple, rose_bloom, stars_field, gilt_fill
from faith_scenes import GLASS, pane, vine, words, shared, gilded, shadowed
import faith_painted as FP
import holidays_gouache as hg
import textpath as TP

COL = "faith-christian"
INK = "#3A2418"
lt, dk = hg.lt, hg.dk

# key: style, {lang: (rows, small line or None, reference)}; rows are the big words.
VERSES = {
    "the-lord-is-my-shepherd": ("olive", {
        "en": (["The Lord", "is my shepherd"], "I shall not want", "PSALM 23:1"),
        "pt": (["O Senhor", "é o meu pastor"], "nada me faltará", "SALMOS 23:1"),
        "es": (["El Señor", "es mi pastor"], "nada me faltará", "SALMOS 23:1")}),
    "a-lamp-unto-my-feet": ("lamp", {
        "en": (["Thy word", "is a lamp", "unto my feet"], "and a light unto my path", "PSALM 119:105"),
        "pt": (["Lâmpada para", "os meus pés", "é a tua palavra"], "e luz para o meu caminho", "SALMOS 119:105"),
        "es": (["Lámpara es", "a mis pies", "tu palabra"], "y lumbrera a mi camino", "SALMOS 119:105")}),
    "be-strong-and-courageous": ("rainbow", {
        "en": (["Be strong", "& courageous"], None, "JOSHUA 1:9"),
        "pt": (["Seja forte", "e corajoso"], None, "JOSUÉ 1:9"),
        "es": (["Esfuérzate", "y sé valiente"], None, "JOSUÉ 1:9")}),
    "for-god-so-loved-the-world": ("glass-dove", {
        "en": (["For God so loved", "the world"], None, "JOHN 3:16"),
        "pt": (["Porque Deus amou", "o mundo"], None, "JOÃO 3:16"),
        "es": (["Porque de tal manera", "amó Dios al mundo"], None, "JUAN 3:16")}),
    "rejoice-in-the-lord": ("wreath-rose", {
        "en": (["Rejoice", "in the Lord always"], None, "PHILIPPIANS 4:4"),
        "pt": (["Alegrai-vos", "sempre no Senhor"], None, "FILIPENSES 4:4"),
        "es": (["Regocijaos", "en el Señor siempre"], None, "FILIPENSES 4:4")}),
    "i-can-do-all-things": ("plaque", {
        "en": (["I can do", "all things"], "through Christ who strengthens me", "PHILIPPIANS 4:13"),
        "pt": (["Tudo posso"], "naquele que me fortalece", "FILIPENSES 4:13"),
        "es": (["Todo lo puedo"], "en Cristo que me fortalece", "FILIPENSES 4:13")}),
    "be-still-and-know": ("mountains", {
        "en": (["Be still"], "and know that I am God", "PSALM 46:10"),
        "pt": (["Aquietai-vos"], "e sabei que eu sou Deus", "SALMOS 46:10"),
        "es": (["Estad quietos"], "y conoced que yo soy Dios", "SALMOS 46:10")}),
    "as-for-me-and-my-house": ("house", {
        "en": (["As for me", "and my house"], "we will serve the Lord", "JOSHUA 24:15"),
        "pt": (["Eu e a", "minha casa"], "serviremos ao Senhor", "JOSUÉ 24:15"),
        "es": (["Yo y mi casa"], "serviremos al Señor", "JOSUÉ 24:15")}),
    "this-is-the-day": ("sunburst", {
        "en": (["This is the day"], "the Lord has made", "PSALM 118:24"),
        "pt": (["Este é o dia"], "que o Senhor fez", "SALMOS 118:24"),
        "es": (["Este es el día"], "que hizo el Señor", "SALMOS 118:24")}),
    "love-never-fails": ("heart", {
        "en": (["Love", "never fails"], None, "1 CORINTHIANS 13:8"),
        "pt": (["O amor", "nunca falha"], None, "1 CORÍNTIOS 13:8"),
        "es": (["El amor", "nunca deja de ser"], None, "1 CORINTIOS 13:8")}),
    "faith-hope-love": ("symbols", {
        "en": (["faith", "hope", "love"], "the greatest of these is love", "1 CORINTHIANS 13:13"),
        "pt": (["fé", "esperança", "amor"], "o maior destes é o amor", "1 CORÍNTIOS 13:13"),
        "es": (["fe", "esperanza", "amor"], "el mayor de ellos es el amor", "1 CORINTIOS 13:13")}),
    "give-thanks": ("wheat", {
        "en": (["Give thanks", "to the Lord"], "for He is good", "PSALM 136:1"),
        "pt": (["Louvai", "ao Senhor"], "porque ele é bom", "SALMOS 136:1"),
        "es": (["Alabad", "al Señor"], "porque él es bueno", "SALMOS 136:1")}),
    "in-the-beginning-was-the-word": ("illuminated", {
        "en": ("In the beginning was the Word", ["n the beginning", "was the Word"], "JOHN 1:1"),
        "pt": ("No princípio era o Verbo", ["o princípio", "era o Verbo"], "JOÃO 1:1"),
        "es": ("En el principio era el Verbo", ["n el principio", "era el Verbo"], "JUAN 1:1")}),
    "the-joy-of-the-lord": ("sunflowers", {
        "en": (["The joy", "of the Lord"], "is your strength", "NEHEMIAH 8:10"),
        "pt": (["A alegria", "do Senhor"], "é a vossa força", "NEEMIAS 8:10"),
        "es": (["El gozo", "del Señor"], "es vuestra fuerza", "NEHEMÍAS 8:10")}),
    "god-is-love": ("cute", {
        "en": (["God", "is love"], None, "1 JOHN 4:8"),
        "pt": (["Deus", "é amor"], None, "1 JOÃO 4:8"),
        "es": (["Dios", "es amor"], None, "1 JUAN 4:8")}),
    "trust-in-the-lord": ("glass-cross", {
        "en": (["Trust in the Lord", "with all thine heart"], None, "PROVERBS 3:5"),
        "pt": (["Confia no Senhor", "de todo o teu coração"], None, "PROVÉRBIOS 3:5"),
        "es": (["Fíate del Señor", "de todo tu corazón"], None, "PROVERBIOS 3:5")}),
    # the first, aged-paper plaques (Nov 2026): back by Thiago's request, next to the painted versions
    "the-lord-is-my-shepherd-vintage": ("plaque-dove", {
        "en": (["The Lord", "is my shepherd"], "I shall not want", "PSALM 23:1"),
        "pt": (["O Senhor", "é o meu pastor"], "nada me faltará", "SALMOS 23:1"),
        "es": (["El Señor", "es mi pastor"], "nada me faltará", "SALMOS 23:1")}),
    "be-still-vintage": ("plaque-sprigs", {
        "en": (["Be still"], "and know that I am God", "PSALM 46:10"),
        "pt": (["Aquietai-vos"], "e sabei que eu sou Deus", "SALMOS 46:10"),
        "es": (["Estad quietos"], "y conoced que yo soy Dios", "SALMOS 46:10")}),
    "the-lord-bless-thee": ("wreath-lavender", {
        "en": (["The Lord", "bless thee"], "and keep thee", "NUMBERS 6:24"),
        "pt": (["O Senhor", "te abençoe"], "e te guarde", "NÚMEROS 6:24"),
        "es": (["El Señor", "te bendiga"], "y te guarde", "NÚMEROS 6:24")}),
}
from faith_i18n import SUFFIX, ACTIVE as LANG_LIST, text as _text, parse as _parse  # noqa: E402


def slugs():
    return [k + SUFFIX[L] for k in VERSES for L in LANG_LIST]


def parse(slug):
    return _parse(slug, lambda k: k in VERSES)


# ================================================================ shared lettering block
def stack(items, cx, top, bottom):
    """Centre a column of lines between top and bottom. item = (text, font, size, fill, kw) with kw: wght, ls, lead,
    max_w, gilt (D), shadow (colour)."""
    fitted = []
    for t, font, size, fill, kw in items:
        if t is None:
            continue
        if TP.resolve(t, font) == "arabic" and not kw.get("arabic_ok"):
            # Arabic sits lower and reaches higher than Latin, and its small sizes read smaller: more room, a bit bigger
            kw = dict(kw, lead=max(kw.get("lead", 1.12), 1.42), base=min(kw.get("base", 0.8), 0.7), arabic_ok=1)
            if size < 50:
                size *= 1.22
        fs = TP.fit(t, font, size, kw.get("max_w", 460), kw.get("ls", 0), kw.get("wght"))
        fitted.append((t, font, fs, fill, kw))
    heights = [fs * kw.get("lead", 1.12) for _, _, fs, _, kw in fitted]
    if any(kw.get("arabic_ok") for *_, kw in fitted) and sum(heights) > bottom - top:
        k = (bottom - top) / sum(heights)   # the taller Arabic lines must still fit the space they were given
        fitted = [(t, f, fs * k, c, kw) for t, f, fs, c, kw in fitted]
        heights = [h * k for h in heights]
    y = (top + bottom) / 2 - sum(heights) / 2
    out = []
    for (t, font, fs, fill, kw), h in zip(fitted, heights):
        base = y + h * kw.get("base", 0.8)
        if t is not None:
            if kw.get("gilt") is not None:
                out.append(gilded(kw["gilt"], cx, base, t, font, fs, max_w=9999, ls=kw.get("ls", 0), wght=kw.get("wght"), deboss=kw.get("deboss", "#1A0C04"), dop=kw.get("dop", 0.5)))
            elif kw.get("shadow"):
                out.append(shadowed(cx, base, t, font, fs, fill, kw["shadow"], max_w=9999, ls=kw.get("ls", 0), wght=kw.get("wght"), off=kw.get("off", (0.02, 0.03)), sop=kw.get("sop", 0.6)))
            else:
                out.append(TP.path(t, cx, base, font, fs, fill, ls=kw.get("ls", 0), wght=kw.get("wght")))
        if kw.get("after"):
            out.append(kw["after"](cx, y + h))
        y += h
    return "".join(out)


def one_size(rows, font, size, max_w, wght=None):
    return min(TP.fit(r, font, size, max_w, 0, wght) for r in rows)


# ================================================================ styles
def wreath(D, cx, cy, R, seed, flowers, leaves, arc=(-60, 236), small=("#FFFFFF", "#F6D86A", "#C8B8E8"), ribbon=("#E8A8A0", "#D88A86"), sprig=None):
    rnd = random.Random(seed)
    out = []
    a0, a1 = arc
    n = int((a1 - a0) / 2.7)
    for i in range(n):
        a = math.radians(a0 + i * (a1 - a0) / n)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        ang = math.degrees(a) + 90 + rnd.uniform(-30, 30)
        pal = rnd.choice(leaves)
        out.append(leaf_simple(D, x + rnd.uniform(-10, 10), y + rnd.uniform(-10, 10), rnd.uniform(24, 38), rnd.uniform(8, 13), ang, pal, seed + i, inkw=0.8))
    out.append(ink(smooth_open([(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in range(int(a0), int(a1), 8)]), "#6A7A4A", 1.5, seed, 1, 0.6))
    if sprig:
        for k in range(26):
            a = math.radians(rnd.uniform(a0, a1))
            x, y = cx + (R + rnd.uniform(-18, 18)) * math.cos(a), cy + (R + rnd.uniform(-18, 18)) * math.sin(a)
            out.append(sprig(x, y, math.degrees(a) + 90 + rnd.uniform(-40, 40), seed + 300 + k))
    for k, (a, r, pal) in enumerate(flowers):
        x, y = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
        out.append(rose_bloom(D, x, y, r, seed + 100 + k, pal=pal, rot_=rnd.uniform(0, 90)))
    for k in range(16 if small else 0):
        a = math.radians(rnd.uniform(a0, a1))
        x, y = cx + (R + rnd.uniform(-24, 24)) * math.cos(a), cy + (R + rnd.uniform(-24, 24)) * math.sin(a)
        col = rnd.choice(small)
        for p in range(5):
            pa = math.tau * p / 5
            out.append(f'<ellipse cx="{x + 5 * math.cos(pa):.1f}" cy="{y + 5 * math.sin(pa):.1f}" rx="4.2" ry="2.6" fill="{col}" stroke="#8A7A6A" stroke-width="0.5" transform="rotate({math.degrees(pa):.0f} {x + 5 * math.cos(pa):.1f} {y + 5 * math.sin(pa):.1f})"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#E8A040"/>')
    if ribbon and a1 - a0 < 340:
        ex, ey = cx, cy + R + 4
        out.append(f'<path d="M {ex - 30} {ey - 10} q -24 -22 -4 -28 q 20 4 34 28 q 14 -24 34 -28 q 20 6 -4 28 Z" fill="{ribbon[0]}" stroke="{ribbon[1]}" stroke-width="1.5"/>')
        ex -= 4
        out.append(taper(catmull([(ex, ey), (ex + 32, ey + 40), (ex + 20, ey + 90), (ex + 52, ey + 118)], 6), 10, 4, ribbon[0], 0.9))
        out.append(taper(catmull([(ex, ey), (ex - 18, ey + 50), (ex + 2, ey + 100)], 6), 9, 3, ribbon[1], 0.9))
    return "".join(out)


ROSES = [("#FAD4D0", "#E88A88", "#A8404A"), ("#FDF2E4", "#F2D2B0", "#C88E60"), ("#FCE2C8", "#F0A878", "#B85A3A")]
SAGE = [("#C8DAB0", "#7EA070", "#3E5A3A"), ("#D8E2C0", "#9AB08A", "#56704E"), ("#B8CCA8", "#6A8E6A", "#2E4A32")]
OLIVE_L = [("#D4DCC4", "#9AA88A", "#5A6A4E"), ("#C8D0B8", "#8A9A7A", "#4E5E44"), ("#DDE2D0", "#A8B49A", "#66765A")]


def st_wreath_rose(D, rows, sub, ref, L):
    out = [paper(D.nid(), "#FBF6EC", "#9A8A70", 51, 1.0)]
    out.append(blooms(52, ["#F2D8D0", "#E4EAD8", "#F6E8C8"], 7, (40, 40, 560, 560), r=(60, 140), op=(0.15, 0.3)))
    fl = [(a, 30 if k % 2 == 0 else 22, ROSES[k % 3]) for k, a in enumerate((130, 185, 240, 295, 350, 410))]
    out.append(wreath(D, 300, 296, 232, 53, fl, SAGE, arc=(112, 428)))
    big = TP.fit(rows[0], "playfair", 100, 330, wght=700)
    ar = TP.resolve(rows[0], "playfair") == "arabic"   # Arabic reaches lower: the second line steps down
    out.append(shadowed(300, 258 if ar else 280, rows[0], "playfair", big, "#7A3A3A", "#F2D8D0", wght=700, sop=0.9))
    out.append(words(300, 330 if ar else 330, rows[1], "cormorant", 60 if ar else 54, "#4E5E36", max_w=350))
    out.append(flourish(300, 372 if ar else 360, 110, "#B08A5A", 1.6, True, 55))
    out.append(words(300, 408 if ar else 396, ref, "cinzel", 28 if ar else 23, "#6A5A3A", max_w=260, ls=4, wght=600))
    return finish(D, out, 56, INK, 0.7)


def lavender(x, y, ang, seed):
    a = math.radians(ang)
    out = []
    for i in range(6):
        px, py = x + math.cos(a) * i * 4.2, y + math.sin(a) * i * 4.2
        for s_ in (-1, 1):
            out.append(f'<ellipse cx="{px + s_ * 2.4 * math.sin(a):.1f}" cy="{py - s_ * 2.4 * math.cos(a):.1f}" rx="2.6" ry="1.8" fill="{["#9A86C8", "#B8A6DC", "#7E6AB0"][(i + seed) % 3]}"/>')
    return "".join(out)


def st_wreath_lavender(D, rows, sub, ref, L):
    out = [paper(D.nid(), "#F8F6F2", "#8A8A9A", 61, 1.0)]
    out.append(blooms(62, ["#E4DEF0", "#E8EEE0"], 6, (40, 40, 560, 560), r=(60, 140), op=(0.15, 0.3)))
    fl = [(a, 24, ("#FFFFFF", "#F2ECF6", "#B8A8C8")) for a in (-20, 110, 200)]
    out.append(wreath(D, 300, 300, 234, 63, fl, OLIVE_L, arc=(-200, 140), ribbon=None, small=None, sprig=lavender))
    out.append(stack([(rows[0], "cormorant", 60, "#5E4E82", {"max_w": 340}),
                      (rows[1], "playfair", 88, "#3E3458", {"max_w": 370, "wght": 700}),
                      (sub, "cormorant", 54, "#5E4E82", {"max_w": 330}),
                      (ref, "cinzel", 23, "#6A6A5A", {"ls": 4, "wght": 600, "max_w": 260, "lead": 1.9, "base": 0.75})], 300, 170, 430))
    return finish(D, out, 64, INK, 0.6)


def olive_sprig(D, x, y, ang, L, seed, pal=OLIVE_L):
    a = math.radians(ang)
    rnd = random.Random(seed)
    pts = [(x + math.cos(a) * L * t + math.sin(a) * 6 * math.sin(t * 3), y + math.sin(a) * L * t - math.cos(a) * 6 * math.sin(t * 3)) for t in [i / 8 for i in range(9)]]
    out = [pline(pts, "#7A6A4A", 1.8, seed, 0.85, 1)]
    for i, (px, py) in enumerate(pts[1:]):
        for s_ in (-1, 1):
            out.append(leaf_simple(D, px, py, rnd.uniform(22, 30), rnd.uniform(5, 7), ang + s_ * rnd.uniform(35, 55), rnd.choice(pal), seed + i * 2 + s_, inkw=0.6))
        if i % 3 == 1:
            out.append(f'<ellipse cx="{px + 6:.1f}" cy="{py + 6:.1f}" rx="5" ry="6.5" fill="#4E5A3A" transform="rotate({ang:.0f} {px:.1f} {py:.1f})"/><ellipse cx="{px + 4.5:.1f}" cy="{py + 4:.1f}" rx="1.6" ry="2.2" fill="#FFFFFF" opacity="0.35"/>')
    return "".join(out)


def st_olive(D, rows, sub, ref, L):
    out = [paper(D.nid(), "#F6F2E8", "#8A846A", 71, 1.0)]
    out.append(blooms(72, ["#E6E8D8", "#F2E8D2"], 6, (30, 30, 570, 570), r=(70, 150), op=(0.15, 0.28)))
    out.append(olive_sprig(D, 48, 70, 4, 250, 73))
    out.append(olive_sprig(D, 552, 530, 184, 250, 74))
    out.append(olive_sprig(D, 40, 84, 82, 110, 75))
    out.append(olive_sprig(D, 560, 516, 262, 110, 76))
    fs = one_size(rows, "playfair", 90, 470, 700)
    out.append(stack([(rows[0], "playfair", fs, "#3E4A2E", {"wght": 700, "lead": 1.0}),
                      (rows[1], "playfair", fs, "#3E4A2E", {"wght": 700, "lead": 1.05}),
                      (sub, "cormorant", 54, "#7A6A3A", {"max_w": 420, "lead": 1.3}),
                      (ref, "cinzel", 23, "#6A6A4A", {"ls": 5, "wght": 600, "lead": 1.8, "base": 0.7})], 300, 120, 480))
    return finish(D, out, 77, INK, 0.6)


def st_glass(D, rows, sub, ref, L, motif):
    out = [paper(D.nid(), "#D8C6A4", "#6A5434", 31, 1.4)]
    for r in range(13):
        y0 = r * 48
        off = 0 if r % 2 else 60
        for c in range(-1, 6):
            x0 = c * 120 + off
            out.append(f'<path d="{hg.org_rect(x0 + 2, y0 + 2, 116, 44, 31 + r * 7 + c, 0.8, 8, 2)}" fill="{random.Random(r * 9 + c).choice(["#D2BE98", "#CDB892", "#D8C6A2", "#C8B28A"])}" stroke="#A89270" stroke-width="1.5"/>')
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF4D8", 0.4), (1, "#3A2810", 0.45)], cx=0.5, cy=0.4, r=0.8)}"/>')
    cx, top, bot, half, sp = 300, 40, 404, 178, 196
    out.append('<g transform="translate(300 30) scale(0.8) translate(-300 -40)">')
    pts = []
    for i in range(25):
        a = math.pi + math.pi * i / 24
        pts.append((cx + half * math.cos(a), sp + (sp - top) * math.sin(a)))
    win = [(cx - half, bot)] + pts + [(cx + half, bot)]
    outer = [(cx + (x - cx) * 1.09, (sp + (y - sp) * 1.09) if y < bot else bot) for x, y in win]
    out.append(f'<path d="{pd(outer)}" fill="#B8A07A" stroke="#7A6440" stroke-width="3"/>')
    cid = D.clip(f'<path d="{pd(win)}"/>')
    art = [f'<rect width="600" height="600" fill="#1A1A2A"/>']
    ox, oy = cx, (210 if motif == "dove" else 230)
    rays = 12
    rings = ((0, 60, ["gold", "white"]), (60, 130, ["gold", "sky"]), (130, 210, ["blue", "violet"]), (210, 420, ["ruby", "blue", "green"])) if motif == "dove" else \
        ((0, 70, ["gold", "white"]), (70, 150, ["sky", "gold"]), (150, 230, ["ruby", "violet"]), (230, 420, ["blue", "green", "violet"]))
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
        r0 = 0 if i % 2 == 0 else rings[0][1]
        lead.append(f'<path d="M {ox + r0 * math.cos(a):.1f} {oy + r0 * math.sin(a):.1f} L {ox + 420 * math.cos(a):.1f} {oy + 420 * math.sin(a):.1f}" stroke="#1E1A18" stroke-width="4.5"/>')
    art.append("".join(lead))
    if motif == "dove":
        art.append(f'<circle cx="{ox}" cy="{oy + 116}" r="46" fill="{D.rad([(0, "#9AD0E8"), (0.6, "#3A7AB8"), (1, "#123E6A")], cx=0.38, cy=0.35)}"/>')
        for k, (dx, dy, rx, ry, rot) in enumerate(((-18, -14, 22, 30, -20), (24, 10, 18, 26, 15), (-6, 34, 14, 10, 0))):
            art.append(f'<path d="{blob(ox + dx * 0.75, oy + 116 + dy * 0.75, rx * 0.75, ry * 0.75, 50 + k, 0.25, 12, rot)}" fill="#6EA858"/>')
        art.append(f'<circle cx="{ox}" cy="{oy + 116}" r="46" fill="none" stroke="#1E1A18" stroke-width="5"/>')

        def P(x, y, s=2.0):
            return f"{ox + x * s:.1f} {oy - 10 + y * s:.1f}"
        body = (f"M {P(-52, 6)} C {P(-40, -6)} {P(-22, -10)} {P(-6, -8)} C {P(2, -24)} {P(16, -30)} {P(28, -24)} "
                f"C {P(36, -20)} {P(40, -14)} {P(50, -14)} L {P(40, -8)} C {P(36, 6)} {P(22, 20)} {P(0, 22)} C {P(-18, 24)} {P(-36, 18)} {P(-52, 6)} Z")
        parts = [f"M {P(-50, 6)} L {P(-74, -2)} L {P(-70, 12)} L {P(-76, 22)} L {P(-48, 14)} Z",
                 f"M {P(-10, -6)} C {P(-40, -40)} {P(-60, -66)} {P(-70, -84)} C {P(-40, -76)} {P(-14, -60)} {P(4, -18)} Z",
                 f"M {P(-4, -6)} C {P(6, -46)} {P(26, -74)} {P(48, -88)} C {P(44, -60)} {P(30, -30)} {P(10, -6)} Z", body]
        for d in parts:
            art.append(f'<path d="{d}" fill="{D.rad([(0, "#FFFFFF"), (1, "#DCE2EA")], cx=0.4, cy=0.3)}"/>')
        for d in parts:
            art.append(f'<path d="{d}" fill="none" stroke="#1E1A18" stroke-width="4" stroke-linejoin="round"/>')
        art.append(f'<circle cx="{ox + 56:.1f}" cy="{oy - 52:.1f}" r="4" fill="#1E1A18"/>')
    else:  # a gold cross with a white glory
        art.append(f'<circle cx="{ox}" cy="{oy}" r="70" fill="{D.rad([(0, "#FFFFFF"), (1, "#FFF2C0")])}"/>')
        cr = f"M {ox - 14} {oy - 118} L {ox + 14} {oy - 118} L {ox + 14} {oy - 44} L {ox + 60} {oy - 44} L {ox + 60} {oy - 16} L {ox + 14} {oy - 16} L {ox + 14} {oy + 130} L {ox - 14} {oy + 130} L {ox - 14} {oy - 16} L {ox - 60} {oy - 16} L {ox - 60} {oy - 44} L {ox - 14} {oy - 44} Z"
        art.append(f'<path d="{cr}" fill="{D.lin([(0, "#FFF0B0"), (0.5, "#E8B440"), (1, "#B88420")], 0, 0, 1, 1)}" stroke="#1E1A18" stroke-width="5" stroke-linejoin="round"/>')
        art.append(f'<path d="M {ox} {oy - 110} L {ox} {oy + 122} M {ox - 52} {oy - 30} L {ox + 52} {oy - 30}" stroke="#FFF8D8" stroke-width="2.4" opacity="0.7"/>')
        # green hill panes at the foot
        art.append(f'<path d="M 100 404 Q 200 330 300 360 Q 400 330 500 404 Z" fill="{D.lin([(0, "#8ACB70"), (1, "#2E6A30")])}" stroke="#1E1A18" stroke-width="5"/>')
        art.append(f'<path d="M 200 404 L 230 352 M 380 404 L 360 350" stroke="#1E1A18" stroke-width="4"/>')
    art.append(f'<rect width="600" height="600" fill="{D.lin([(0, "#FFFFFF", 0.25), (0.5, "#FFFFFF", 0), (1, "#000000", 0.15)], 0, 0, 1, 1)}"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<path d="{pd(win)}" fill="none" stroke="#1E1A18" stroke-width="6"/>')
    out.append(f'<path d="{hg.org_rect(cx - half - 30, bot + 2, (half + 30) * 2, 22, 3, 0.6, 10, 2)}" fill="#C8B28A" stroke="#7A6440" stroke-width="2.5"/>')
    out.append('</g>')
    fs = one_size(rows, "cinzel", 60, 520, 700)
    for i, r in enumerate(rows):
        y = 408 + i * fs * 1.1
        out.append(TP.path(r, 301.4, y + 1.8, "cinzel", fs, "#FFF4DA", wght=700, extra=' opacity="0.6"'))
        out.append(TP.path(r, 300, y, "cinzel", fs, "#3A2410", wght=700))
    out.append(words(300, 408 + len(rows) * fs * 1.1 + 18, ref, "cinzel", 24, "#4A3418", ls=5, wght=700))
    return finish(D, out, 32)


def st_illuminated(D, full, rows, ref, L):
    out = [paper(D.nid(), "#F2E4C4", "#7A5A34", 41, 1.6)]
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#FFF8E4", 0.5), (0.7, "#C8A870", 0.15), (1, "#7A5428", 0.45)], cx=0.5, cy=0.5, r=0.75)}"/>')
    out.append(blooms(42, ["#C8A06A", "#B89060"], 6))
    for (x0, y0, w, h) in ((34, 34, 532, 10), (34, 556, 532, 10), (34, 34, 10, 532), (556, 34, 10, 532)):
        out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{gilt_fill(D, y0, y0 + h)}" stroke="#7A5418" stroke-width="1"/>')
    out.append(f'<rect x="50" y="50" width="500" height="500" fill="none" stroke="#2A5AB0" stroke-width="2"/><rect x="56" y="56" width="488" height="488" fill="none" stroke="#B0262A" stroke-width="1"/>')
    out.append(vine(D, [(70, 520), (90, 470), (72, 420), (92, 370), (74, 320)], 43))
    out.append(vine(D, [(530, 520), (510, 470), (528, 420), (508, 370), (526, 320)], 44, col="#B0262A"))
    out.append(vine(D, [(80, 536), (160, 526), (240, 536), (320, 526), (400, 536), (480, 526), (520, 536)], 45))
    x0, y0, s = 82, 78, 150
    out.append(f'<rect x="{x0 + 4}" y="{y0 + 5}" width="{s}" height="{s}" fill="#5A3A1A" opacity="0.35"/>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="{gilt_fill(D, y0, y0 + s)}" stroke="#7A5418" stroke-width="2"/>')
    out.append(f'<rect x="{x0 + 10}" y="{y0 + 10}" width="{s - 20}" height="{s - 20}" fill="#B0262A"/>')
    out.append("".join(f'<circle cx="{x0 + 18 + (i % 7) * 19:.1f}" cy="{y0 + 18 + (i // 7) * 19:.1f}" r="2.4" fill="#F6D88A" opacity="0.8"/>' for i in range(49)))
    letter = full[0]
    out.append(TP.path(letter, x0 + s / 2 + 3, y0 + s * 0.84 + 3, "dmserif", 140, "#2A1206", extra=' opacity="0.5"'))
    out.append(TP.path(letter, x0 + s / 2, y0 + s * 0.84, "dmserif", 140, "#2A5AB0"))
    out.append(TP.path(letter, x0 + s / 2, y0 + s * 0.84, "dmserif", 140, "none", extra=' stroke="#FFFFFF" stroke-width="2" stroke-opacity="0.7"'))
    first = TP.fit(rows[0], "playfair", 64, 300, 0, 700)
    out.append(words(x0 + s + 12, y0 + 92, rows[0], "playfair", first, "#2A1A10", max_w=310, wght=700, anchor="start"))
    out.append(words(300, y0 + s + 74, rows[1], "playfair", 82, "#2A1A10", max_w=470, wght=700))
    px0, py0, px1, py1 = 150, 346, 450, 472
    cid = D.clip(f'<rect x="{px0}" y="{py0}" width="{px1 - px0}" height="{py1 - py0}" rx="4"/>')
    hz = 430
    art = [f'<rect x="{px0}" y="{py0}" width="{px1 - px0}" height="{py1 - py0}" fill="{D.lin([(0, "#1E2E6A"), (0.55, "#6A7AB8"), (1, "#F6D8A0")])}"/>']
    art.append(stars_field(46, (px0, py0, px1, py0 + 40), 20))
    for i in range(14):
        a = math.radians(200 + i * 10)
        art.append(f'<path d="M 300 {hz} L {300 + 300 * math.cos(a):.1f} {hz + 300 * math.sin(a):.1f} L {300 + 300 * math.cos(a + 0.06):.1f} {hz + 300 * math.sin(a + 0.06):.1f} Z" fill="#FFF0B8" opacity="0.18"/>')
    art.append(soft_glow(D, 300, hz, 110, "#FFE9A0", 0.9))
    art.append(f'<circle cx="300" cy="{hz + 4}" r="24" fill="#FFF6D0"/>')
    art.append(f'<rect x="{px0}" y="{hz + 2}" width="{px1 - px0}" height="50" fill="{D.lin([(0, "#3A5A8A"), (1, "#1A2A4A")])}"/>')
    for k in range(7):
        art.append(f'<path d="M {px0} {hz + 8 + k * 6} q 30 -4 60 0 t 60 0 t 60 0 t 60 0 t 60 0" fill="none" stroke="#FFE8A8" stroke-width="1.4" opacity="{0.6 - k * 0.06:.2f}"/>')
    out.append(f'<g {cid}>{"".join(art)}</g>')
    out.append(f'<rect x="{px0 - 6}" y="{py0 - 6}" width="{px1 - px0 + 12}" height="{py1 - py0 + 12}" rx="6" fill="none" stroke="{gilt_fill(D, py0, py1)}" stroke-width="7"/>')
    out.append(words(300, 516, ref, "cinzel", 26, "#B0262A", ls=5, wght=700))
    return finish(D, out, 47)


def st_rainbow(D, rows, sub, ref, L):
    """Boho rainbow: soft nested arches, a little sun, clean lettering. Sweet and simple."""
    out = [paper(D.nid(), "#FBF3E6", "#B09070", 81, 0.8)]
    cx, base = 300, 290
    cols = ["#C8643A", "#E2A15A", "#E9C98A", "#9AAE8A"]
    for i, c in enumerate(cols):
        r = 150 - i * 32
        out.append(f'<path d="M {cx - r} {base} A {r} {r} 0 0 1 {cx + r} {base}" fill="none" stroke="{c}" stroke-width="26" stroke-linecap="round"/>')
    out.append(f'<path d="M {cx - 150} {base} A 150 150 0 0 1 {cx + 150} {base}" fill="none" stroke="#FFFFFF" stroke-width="2" opacity="0.4" transform="translate(0 -10)"/>')
    # sun peeking out at top right
    out.append(f'<circle cx="452" cy="104" r="26" fill="#F2B84A"/>')
    for i in range(10):
        a = math.radians(i * 36)
        out.append(f'<path d="M {452 + 34 * math.cos(a):.1f} {104 + 34 * math.sin(a):.1f} L {452 + 46 * math.cos(a):.1f} {104 + 46 * math.sin(a):.1f}" stroke="#F2B84A" stroke-width="4" stroke-linecap="round"/>')
    # little clouds at the rainbow feet
    for x in (150, 450):
        out.append(f'<path d="M {x - 40} {base + 6} a 18 18 0 0 1 22 -22 a 22 22 0 0 1 40 4 a 16 16 0 0 1 18 18 Z" fill="#FFFFFF" stroke="#E0D2BE" stroke-width="2"/>')
    out.append(stack([(rows[0].upper(), "josefin", 70, "#5A3422", {"wght": 700, "ls": 4, "max_w": 500, "lead": 1.1}),
                      (rows[1], "dancing", 84, "#C8643A", {"max_w": 460, "lead": 1.15}),
                      (ref, "jost", 23, "#8A6A4A", {"ls": 6, "wght": 600, "lead": 1.7, "base": 0.7})], 300, 330, 560))
    return finish(D, out, 82, INK, 0.4)


def st_lamp(D, rows, sub, ref, L):
    """A fine gold line drawing of an old oil lamp on deep green, elegant and simple."""
    out = [f'<rect width="600" height="600" fill="#1F3A33"/>', paper(D.nid(), "#1F3A33", "#0A1A16", 91, 1.0)]
    out.append(f'<rect width="600" height="600" fill="{D.rad([(0, "#2E5048", 0.9), (1, "#0E1E1A", 0.9)], cx=0.5, cy=0.62, r=0.7)}"/>')
    g = gilt_fill(D, 300, 520)
    out.append(f'<rect x="30" y="30" width="540" height="540" rx="6" fill="none" stroke="{g}" stroke-width="2"/>')
    out.append(f'<rect x="40" y="40" width="520" height="520" rx="4" fill="none" stroke="{g}" stroke-width="0.8"/>')
    cx, cy = 300, 500
    out.append(soft_glow(D, cx + 74, cy - 70, 90, "#F6C86A", 0.35))
    lampd = (f"M {cx - 90} {cy - 6} C {cx - 96} {cy - 40} {cx - 50} {cy - 58} {cx} {cy - 54} C {cx + 34} {cy - 52} {cx + 62} {cy - 44} {cx + 82} {cy - 34} "
             f"L {cx + 96} {cy - 30} C {cx + 104} {cy - 26} {cx + 102} {cy - 14} {cx + 92} {cy - 14} L {cx + 70} {cy - 14} "
             f"C {cx + 50} {cy + 10} {cx - 50} {cy + 14} {cx - 90} {cy - 6} Z")
    out.append(f'<path d="{lampd}" fill="none" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>')
    out.append(f'<ellipse cx="{cx - 10}" cy="{cy - 52}" rx="20" ry="5" fill="none" stroke="{g}" stroke-width="2.4"/>')
    out.append(f'<path d="M {cx - 90} {cy - 14} C {cx - 130} {cy - 20} {cx - 132} {cy - 54} {cx - 104} {cy - 54} C {cx - 92} {cy - 54} {cx - 88} {cy - 42} {cx - 88} {cy - 32}" fill="none" stroke="{g}" stroke-width="3"/>')
    out.append(f'<path d="M {cx - 40} {cy + 6} L {cx - 50} {cy + 22} L {cx + 50} {cy + 22} L {cx + 40} {cy + 6}" fill="none" stroke="{g}" stroke-width="2.6" stroke-linejoin="round"/>')
    for k in range(3):
        out.append(f'<path d="M {cx - 60 + k * 30} {cy - 30} q 15 -8 30 0" fill="none" stroke="{g}" stroke-width="1.4" opacity="0.7"/>')
    fx, fy = cx + 98, cy - 32
    out.append(f'<path d="M {fx} {fy - 44} C {fx + 14} {fy - 22} {fx + 12} {fy - 4} {fx} {fy} C {fx - 12} {fy - 4} {fx - 14} {fy - 22} {fx} {fy - 44} Z" fill="#F6C86A"/>')
    out.append(f'<path d="M {fx} {fy - 26} C {fx + 6} {fy - 14} {fx + 6} {fy - 4} {fx} {fy - 2} C {fx - 6} {fy - 4} {fx - 6} {fy - 14} {fx} {fy - 26} Z" fill="#FFF4C8"/>')
    for i in range(7):
        a = math.radians(-160 + i * 23)
        out.append(f'<path d="M {fx + 34 * math.cos(a):.1f} {fy - 22 + 34 * math.sin(a):.1f} L {fx + 48 * math.cos(a):.1f} {fy - 22 + 48 * math.sin(a):.1f}" stroke="{g}" stroke-width="1.8" stroke-linecap="round" opacity="0.8"/>')
    fs = one_size(rows, "playfair", 76, 470, 700)
    out.append(stack([(r, "playfair", fs, "#F6E8C8", {"wght": 700, "lead": 1.02}) for r in rows] + [
                      (sub, "cormorant", 44, "#E8C878", {"max_w": 440, "lead": 1.3}),
                      (ref, "cinzel", 23, "#C8A860", {"ls": 5, "wght": 600, "lead": 1.7, "base": 0.7})], 300, 50, 420))
    return finish(D, out, 92, "#000000", 0.5)


def st_mountains(D, rows, sub, ref, L):
    """Soft watercolour mountains and a still lake, lots of quiet space."""
    out = [paper(D.nid(), "#F6F2EA", "#8A8A90", 101, 0.9)]
    out.append(f'<rect width="600" height="600" fill="{D.lin([(0, "#E6ECF2", 0.9), (0.5, "#F6F2EA", 0), (1, "#F6F2EA", 0)])}"/>')
    out.append(blooms(102, ["#DCE4EE", "#F2E4D8"], 5, (0, 0, 600, 330), r=(80, 160), op=(0.2, 0.35)))
    for k, (pts, col, op) in enumerate((
            ([(-20, 360), (80, 300), (150, 322), (240, 262), (330, 318), (420, 280), (520, 312), (620, 290)], "#B8C4D6", 0.7),
            ([(-20, 380), (60, 340), (170, 356), (260, 318), (360, 350), (470, 324), (620, 352)], "#8EA0B8", 0.75),
            ([(-20, 396), (120, 370), (250, 388), (380, 364), (520, 384), (620, 372)], "#6A7E98", 0.8))):
        d = smooth_open(pts) + " L 620 400 L -20 400 Z"
        out.append(wash(d, col, 103 + k, 3, 1.6, op))
    # still water with the reflection
    out.append(f'<rect x="0" y="398" width="600" height="202" fill="{D.lin([(0, "#C8D4E2"), (1, "#EEF0F2")])}"/>')
    out.append(f'<g transform="translate(0 796) scale(1 -1)" opacity="0.28">{wash(smooth_open([(-20, 396), (120, 370), (250, 388), (380, 364), (520, 384), (620, 372)]) + " L 620 400 L -20 400 Z", "#6A7E98", 106, 2, 1.4, 0.8)}</g>')
    for k in range(6):
        y = 420 + k * 22
        out.append(f'<path d="M {80 + k * 30} {y} l {120 - k * 8} 0 M {360 - k * 10} {y + 8} l {90} 0" stroke="#FFFFFF" stroke-width="2" opacity="0.6" stroke-linecap="round"/>')
    # two birds
    for (x, y, s) in ((440, 262, 1.0), (468, 276, 0.75)):
        out.append(f'<path d="M {x - 10 * s} {y} q {5 * s} {-6 * s} {10 * s} 0 q {5 * s} {-6 * s} {10 * s} 0" fill="none" stroke="#4A5A70" stroke-width="1.8"/>')
    out.append(stack([(rows[0], "playfair", 96, "#34445E", {"wght": 700, "max_w": 470, "lead": 1.05}),
                      (sub, "cormorant", 46, "#5A6A84", {"max_w": 420, "lead": 1.2}),
                      (ref, "cinzel", 23, "#6A7A90", {"ls": 5, "wght": 600, "lead": 1.7, "base": 0.7})], 300, 44, 262))
    return finish(D, out, 107, "#2A3448", 0.4)


def laurel_arc(D, cx, cy, R, a0, a1, side, seed, col="#2B2B2B"):
    rnd = random.Random(seed)
    pts = [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))) for a in range(a0, a1, 4 if a1 > a0 else -4)]
    out = [pline(pts, col, 2.2, seed, 0.95, 1)]
    for i, (x, y) in enumerate(pts[1::2]):
        a = math.degrees(math.atan2(y - cy, x - cx))
        for s_ in (-1, 1):
            ang = a + 90 * side + s_ * 40
            L = 16
            ex, ey = x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang))
            out.append(f'<path d="M {x:.1f} {y:.1f} Q {(x + ex) / 2 + 4 * s_:.1f} {(y + ey) / 2 - 4:.1f} {ex:.1f} {ey:.1f} Q {(x + ex) / 2 - 4 * s_:.1f} {(y + ey) / 2 + 4:.1f} {x:.1f} {y:.1f} Z" fill="{col}"/>')
    return "".join(out)


def st_house(D, rows, sub, ref, L):
    """Farmhouse classic: cream, black line house with a laurel, clean serif lettering."""
    out = [paper(D.nid(), "#F7F2E8", "#8A8070", 111, 0.8)]
    c = "#2B2B2B"
    out.append(f'<rect x="28" y="28" width="544" height="544" rx="4" fill="none" stroke="{c}" stroke-width="2.4"/>')
    hx, hy = 300, 186
    out.append(f'<path d="M {hx - 70} {hy} L {hx} {hy - 58} L {hx + 70} {hy} M {hx - 56} {hy - 10} L {hx - 56} {hy + 66} L {hx + 56} {hy + 66} L {hx + 56} {hy - 10}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    out.append(f'<path d="M {hx + 28} {hy - 34} L {hx + 28} {hy - 56} L {hx + 42} {hy - 56} L {hx + 42} {hy - 22}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
    out.append(f'<path d="M {hx - 12} {hy + 66} L {hx - 12} {hy + 26} Q {hx} {hy + 16} {hx + 12} {hy + 26} L {hx + 12} {hy + 66}" fill="none" stroke="{c}" stroke-width="3.4"/>')
    out.append(f'<path d="M {hx - 12} {hy - 2} q 12 -14 24 0 q -12 14 -24 0" fill="#C2343A" transform="translate(0 2)"/>')
    for wx in (-38, 38):
        out.append(f'<rect x="{hx + wx - 11}" y="{hy + 18}" width="22" height="22" fill="none" stroke="{c}" stroke-width="3"/><path d="M {hx + wx} {hy + 18} v 22 M {hx + wx - 11} {hy + 29} h 22" stroke="{c}" stroke-width="2"/>')
    out.append(laurel_arc(D, hx, hy + 6, 104, 160, 250, -1, 113, "#5E6E4A"))
    out.append(laurel_arc(D, hx, hy + 6, 104, 20, -70, 1, 114, "#5E6E4A"))
    out.append(stack([(rows[0], "playfair", 60, c, {"wght": 700, "lead": 1.02}),
                      (rows[1] if len(rows) > 1 else None, "playfair", 60, c, {"wght": 700, "lead": 1.04}),
                      (sub.upper(), "cinzel", 30, c, {"wght": 700, "ls": 3, "max_w": 440, "lead": 1.4}),
                      (ref, "jost", 23, "#6A6A6A", {"ls": 6, "wght": 500, "lead": 1.6, "base": 0.7})], 300, 300, 548))
    return finish(D, out, 115, INK, 0.35)


def st_sunburst(D, rows, sub, ref, L):
    """Retro sunrise: a mustard half-sun with long rays rising from the bottom."""
    out = [f'<rect width="600" height="600" fill="#FBEFD8"/>', paper(D.nid(), "#FBEFD8", "#B08A50", 121, 0.8)]
    cx, cy = 300, 600
    for i in range(18):
        a0 = math.radians(180 + i * 10)
        a1 = math.radians(180 + i * 10 + 5)
        out.append(f'<path d="M {cx} {cy} L {cx + 520 * math.cos(a0):.1f} {cy + 520 * math.sin(a0):.1f} L {cx + 520 * math.cos(a1):.1f} {cy + 520 * math.sin(a1):.1f} Z" fill="#F2C46A" opacity="0.35"/>')
    for i, (r, c) in enumerate(((200, "#F2B84A"), (160, "#EDA03C"), (120, "#E0823A"))):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>')
    out.append(f'<rect x="0" y="560" width="600" height="40" fill="#9A6A3A" opacity="0.0"/>')
    for k in range(4):
        out.append(f'<path d="M 0 {560 + k * 10} L 600 {560 + k * 10}" stroke="#FBEFD8" stroke-width="{4 - k * 0.6:.1f}"/>')
    out.append(stack([(rows[0], "dmserif", 76, "#5A2E16", {"max_w": 470, "lead": 1.05}),
                      (sub, "dancing", 60, "#C2602A", {"max_w": 440, "lead": 1.2}),
                      (ref, "jost", 23, "#8A5A30", {"ls": 6, "wght": 600, "lead": 1.6, "base": 0.7})], 300, 80, 360))
    return finish(D, out, 122, INK, 0.4)


def icon(kind, cx, cy, s, col):
    if kind == "cross":
        return f'<path d="M {cx - 3 * s} {cy - 14 * s} h {6 * s} v {8 * s} h {7 * s} v {6 * s} h {-7 * s} v {16 * s} h {-6 * s} v {-16 * s} h {-7 * s} v {-6 * s} h {7 * s} Z" fill="{col}"/>'
    if kind == "anchor":
        return (f'<circle cx="{cx}" cy="{cy - 12 * s}" r="{3.6 * s}" fill="none" stroke="{col}" stroke-width="{2.4 * s}"/>'
                f'<path d="M {cx} {cy - 8 * s} V {cy + 14 * s} M {cx - 8 * s} {cy - 3 * s} H {cx + 8 * s} M {cx - 13 * s} {cy + 4 * s} Q {cx - 12 * s} {cy + 15 * s} {cx} {cy + 15 * s} Q {cx + 12 * s} {cy + 15 * s} {cx + 13 * s} {cy + 4 * s}" fill="none" stroke="{col}" stroke-width="{2.4 * s}" stroke-linecap="round"/>')
    k = s * 0.9
    return f'<path d="M {cx} {cy + 13 * k} C {cx - 22 * k} {cy - 2 * k} {cx - 16 * k} {cy - 18 * k} {cx - 6 * k} {cy - 15 * k} Q {cx - 1 * k} {cy - 13 * k} {cx} {cy - 8 * k} Q {cx + 1 * k} {cy - 13 * k} {cx + 6 * k} {cy - 15 * k} C {cx + 16 * k} {cy - 18 * k} {cx + 22 * k} {cy - 2 * k} {cx} {cy + 13 * k} Z" fill="{col}"/>'


def st_symbols(D, rows, sub, ref, L):
    """Faith, hope, love: three words, each with its classic symbol (cross, anchor, heart)."""
    out = [paper(D.nid(), "#F4EFE6", "#8A8070", 131, 0.8)]
    out.append(f'<rect x="30" y="30" width="540" height="540" rx="270" fill="none" stroke="#C8B89A" stroke-width="0"/>')
    cols = ["#5E6E4A", "#3E5A7A", "#B0464A"]
    kinds = ["cross", "anchor", "heart"]
    fs = one_size(rows, "dancing", 86, 300)
    y = 140
    for i, (r, c, k) in enumerate(zip(rows, cols, kinds)):
        out.append(icon(k, 122, y - fs * 0.28, 2.2, c))
        out.append(TP.path(r, 168, y, "dancing", fs, c, anchor="start"))
        if i < 2:
            out.append(f'<path d="M 120 {y + 28} L 480 {y + 28}" stroke="#C8B89A" stroke-width="1.4" stroke-dasharray="2 6" stroke-linecap="round"/>')
        y += 118
    out.append(words(300, 500, sub, "cormorant", 46, "#5A4A3A", max_w=440))
    out.append(words(300, 540, ref, "jost", 23, "#8A7A6A", ls=6, wght=500))
    return finish(D, out, 132, INK, 0.35)


def wheat(D, x, y, ang, L, seed, col=("#F6DCA0", "#D8A24A", "#8A5A1E")):
    a = math.radians(ang)
    rnd = random.Random(seed)
    tip = (x + L * math.cos(a), y + L * math.sin(a))
    out = [pline([(x, y), tip], "#B8863A", 2.2, seed, 0.95, 1)]
    for i in range(9):
        t = 0.45 + i * 0.06
        px, py = x + L * t * math.cos(a), y + L * t * math.sin(a)
        for s_ in (-1, 1):
            ga = a + s_ * 0.45
            gx, gy = px + 10 * math.cos(ga), py + 10 * math.sin(ga)
            out.append(f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="8" ry="4" fill="{col[1]}" stroke="{col[2]}" stroke-width="0.8" transform="rotate({math.degrees(ga):.0f} {gx:.1f} {gy:.1f})"/>')
            out.append(f'<path d="M {gx + 7 * math.cos(ga):.1f} {gy + 7 * math.sin(ga):.1f} l {16 * math.cos(ga - s_ * 0.2):.1f} {16 * math.sin(ga - s_ * 0.2):.1f}" stroke="{col[2]}" stroke-width="0.8" opacity="0.7"/>')
    return "".join(out)


def st_wheat(D, rows, sub, ref, L):
    out = [paper(D.nid(), "#F8F0E0", "#9A7A50", 141, 1.0)]
    out.append(blooms(142, ["#F2DCB0", "#E8D2B0"], 6, (30, 30, 570, 570), r=(70, 150), op=(0.2, 0.32)))
    for k in range(7):
        out.append(wheat(D, 300 + (k - 3) * 6, 540, -90 + (k - 3) * 12, 170 + (3 - abs(k - 3)) * 16, 143 + k))
    out.append(f'<path d="M 270 500 Q 300 512 330 500 L 334 516 Q 300 528 266 516 Z" fill="#B0464A"/>')
    out.append(taper(catmull([(286, 512), (270, 540), (280, 570)], 5), 8, 3, "#B0464A"))
    out.append(taper(catmull([(314, 512), (334, 542), (322, 572)], 5), 8, 3, "#943A3E"))
    fs = one_size(rows, "playfair", 70, 470, 700)
    out.append(stack([(rows[0], "playfair", fs, "#5A3A1E", {"wght": 700, "lead": 1.0}),
                      (rows[1], "playfair", fs, "#5A3A1E", {"wght": 700, "lead": 1.05}),
                      (sub, "cormorant", 46, "#9A5A2A", {"max_w": 400, "lead": 1.25}),
                      (ref, "cinzel", 23, "#7A5A3A", {"ls": 5, "wght": 600, "lead": 1.7, "base": 0.7})], 300, 50, 300))
    return finish(D, out, 144, INK, 0.5)


def sunflower(D, cx, cy, r, seed):
    rnd = random.Random(seed)
    out = []
    for layer, (n, rr, pal) in enumerate(((16, 1.0, ("#FBD860", "#F0B428", "#B07810")), (14, 0.82, ("#FFE680", "#F6C238", "#C08A18")))):
        for i in range(n):
            a = math.tau * (i + layer * 0.5) / n + rnd.uniform(-0.05, 0.05)
            px, py = cx + r * rr * 0.72 * math.cos(a), cy + r * rr * 0.72 * math.sin(a)
            pts = ell_pts(px, py, r * 0.42 * rr, r * 0.15, 0, 360, 12)
            pts = [(px + (x - px) * math.cos(a) - (y - py) * math.sin(a), py + (x - px) * math.sin(a) + (y - py) * math.cos(a)) for x, y in pts]
            out.append(painted(D, pts, pal, seed + i + layer * 30, sdir=(0, 1), sk=0.2, angle=math.degrees(a), n=4, inkw=0.8, hi=0.4))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.4:.1f}" fill="{D.rad([(0, "#8A5A24"), (0.7, "#5A3414"), (1, "#3A200A")])}"/>')
    for i in range(40):
        a = i * 2.4
        rr = r * 0.36 * math.sqrt(i / 40)
        out.append(f'<circle cx="{cx + rr * math.cos(a):.1f}" cy="{cy + rr * math.sin(a):.1f}" r="1.6" fill="#C89A4A" opacity="0.7"/>')
    return "".join(out)


def st_sunflowers(D, rows, sub, ref, L):
    out = [paper(D.nid(), "#FAF4E4", "#9A8A60", 151, 1.0)]
    out.append(blooms(152, ["#F6E2A8", "#E8ECD0"], 6, (30, 30, 570, 570), r=(70, 150), op=(0.2, 0.32)))
    for k, (x, y, r, ang) in enumerate(((96, 520, 74, 0), (210, 566, 52, 0), (512, 506, 80, 0), (410, 574, 48, 0))):
        out.append(taper([(x, y + r * 0.4), (x + 4, 640)], 8, 6, "#5E7A3A"))
        out.append(leaf_simple(D, x + 4, y + r + 20, 50, 18, -30 if k % 2 else 210, SAGE[k % 3], 160 + k, inkw=0.8))
        out.append(sunflower(D, x, y, r, 153 + k * 10))
    fs = one_size(rows, "playfair", 72, 470, 700)
    out.append(stack([(rows[0], "playfair", fs, "#5A3A14", {"wght": 700, "lead": 1.0}),
                      (rows[1], "playfair", fs, "#5A3A14", {"wght": 700, "lead": 1.05}),
                      (sub, "dancing", 60, "#C88A1A", {"max_w": 420, "lead": 1.2}),
                      (ref, "cinzel", 23, "#7A5A2A", {"ls": 5, "wght": 600, "lead": 1.7, "base": 0.7})], 300, 56, 380))
    return finish(D, out, 154, INK, 0.5)


def st_heart(D, rows, sub, ref, L):
    """A big blush watercolour heart with lettering inside, a few tiny hearts around."""
    out = [paper(D.nid(), "#FCF6F2", "#A08A80", 161, 0.8)]
    k = 11.5
    cx, cy = 300, 300
    hd = (f"M {cx} {cy + 18 * k} C {cx - 30 * k} {cy - 2 * k} {cx - 24 * k} {cy - 24 * k} {cx - 8 * k} {cy - 20 * k} "
          f"Q {cx - 2 * k} {cy - 18 * k} {cx} {cy - 12 * k} Q {cx + 2 * k} {cy - 18 * k} {cx + 8 * k} {cy - 20 * k} "
          f"C {cx + 24 * k} {cy - 24 * k} {cx + 30 * k} {cy - 2 * k} {cx} {cy + 18 * k} Z")
    out.append(wash(hd, "#F2B8B4", 162, 4, 2.2, 0.55, edge="#E08A88"))
    rnd = random.Random(164)
    for _ in range(9):
        x, y = rnd.choice([(rnd.uniform(40, 120), rnd.uniform(60, 540)), (rnd.uniform(480, 560), rnd.uniform(60, 540))])
        out.append(icon("heart", x, y, rnd.uniform(0.5, 0.9), rnd.choice(["#E08A88", "#C8646A", "#F2B8B4"])))
    out.append(stack([(rows[0], "dancing", 92, "#8A2E36", {"max_w": 360, "lead": 1.0}),
                      (rows[1], "dancing", 72, "#8A2E36", {"max_w": 340, "lead": 1.1}),
                      (ref, "jost", 23, "#8A4A50", {"ls": 6, "wght": 600, "lead": 1.8, "base": 0.7})], 300, 150, 420))
    return finish(D, out, 165, INK, 0.3)


def st_cute(D, rows, sub, ref, L):
    """Simple and sweet: blush background, a rainbow of tiny hearts, round friendly lettering."""
    out = [f'<rect width="600" height="600" fill="#F8E4DC"/>', paper(D.nid(), "#F8E4DC", "#B08A80", 171, 0.6)]
    out.append(f'<circle cx="300" cy="300" r="230" fill="#FDF4EE"/>')
    cols = ["#E07A6A", "#F2A65A", "#F2CF6A", "#9AC08A", "#7AAAD0", "#A88AC8"]
    for i in range(24):
        a = math.radians(-180 + i * 7.5 + 3.75)
        out.append(icon("heart", 300 + 196 * math.cos(a), 330 + 196 * math.sin(a), 0.75, cols[i % 6]))
    out.append(stack([(rows[0], "dancing", 110, "#6A2E3A", {"max_w": 380, "lead": 0.95}),
                      (rows[1], "dancing", 96, "#C8545A", {"max_w": 380, "lead": 1.1}),
                      (ref, "josefin", 23, "#8A5A60", {"ls": 6, "wght": 700, "lead": 1.7, "base": 0.7})], 300, 190, 460))
    return finish(D, out, 172, INK, 0.25)


STYLES = {"wreath-rose": st_wreath_rose, "wreath-lavender": st_wreath_lavender, "olive": st_olive, "rainbow": st_rainbow,
          "lamp": st_lamp, "mountains": st_mountains, "house": st_house, "sunburst": st_sunburst, "symbols": st_symbols,
          "wheat": st_wheat, "sunflowers": st_sunflowers, "heart": st_heart, "cute": st_cute}


def make(slug):
    key, L = parse(slug)
    style, langs = VERSES[key]
    v, over = _text("christian", key, L, langs)
    style = over.get("style", style)
    uid = "fs-" + "".join(w[0] for w in key.split("-"))[:5] + L
    if style.startswith("plaque"):
        rows, sub, ref = v
        lines = [(rows[0], "playfair", 76, "ink", 700)] + ([(rows[1], "cinzel", 66, "ink", 700)] if len(rows) > 1 else [])
        em = {"plaque": FP.E_cross, "plaque-dove": FP.E_dove, "plaque-sprigs": FP.E_sprigs}[style]
        FP.plaque(slug, "christ", None, lines, ref, em, sub=sub, emblem_y={"plaque-sprigs": 70}.get(style, 96), dest=COL)
        return None
    if style.startswith("glass"):
        rows, sub, ref = v
        return st_glass(Doc2(uid), rows, sub, ref, L, style.split("-")[1])
    if style == "illuminated":
        full, rows, ref = v
        return st_illuminated(Doc2(uid), full, rows, ref, L)
    rows, sub, ref = v
    return STYLES[style](Doc2(uid), rows, sub, ref, L)


def build(only=None):
    for s in (only or slugs()):
        body = make(s)
        if body is not None:
            save(COL, s, body)
        print("made", s)


if __name__ == "__main__":
    build(sys.argv[1:] or None)

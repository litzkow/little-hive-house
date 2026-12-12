"""The painted designs for businesses and Personalize (12 Dec 2026): from ChatGPT-IdiomasB's delivery (one folder per
theme: <CODE>.png 1254 px, the twin without the logo space <CODE>-SL.png, and <THEME>.csv with the spaces) to
  - assets/occasions/painted/<code>.webp   1200 px, the picture the studio draws on and prints from (R2)
  - assets/occasions/<slug>.webp           the gallery picture is drawn later by tools/biz_designs.py (same code as the site)
  - tools/painted_biz.json                 each painting's spaces on the 600 px magnet, read by tools/biz_designs.py

    python3 tools/painted_biz.py <folder with the delivery> [more folders...]

The CSV columns (Portuguese, as ChatGPT wrote them): codigo, tema, descricao, texto_x/_y/_largura/_altura, cor_texto,
cor_fundo, logo_x/_y/_largura/_altura, logo_formato (redondo/quadrado) and, on the photo theme, foto_x/_y/_largura/_altura.
"""
import csv
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "occasions" / "painted"
SRC = 1254
K = 600 / SRC

# the letters a painting starts with, from its style (the customer can change them)
STYLE_FONT = [("quadro", "hand"), ("lousa", "hand"), ("giz", "hand"), ("retr", "bold"), ("neon", "modern"), ("cores planas", "modern"),
              ("gráfic", "modern"), ("aquarela", "italic"), ("bordad", "script"), ("vitral", "roman"), ("gravura", "roman")]


def font_for(desc):
    d = desc.lower()
    for k, f in STYLE_FONT:
        if k in d:
            return f
    return "serif"


def box(r, pre, n=4):
    try:
        v = [float(r[f"{pre}_{k}"]) for k in ("x", "y", "largura", "altura")[:n]]
    except (KeyError, ValueError, TypeError):
        return None
    return [round(x * K, 1) for x in v]


def plaque(im, b, bg):
    """ChatGPT's text box is often only the top of the painted plaque: the words go in the middle of the plaque, a little
    taller where it has room (at most 1.5 times the box), so they read well at 2 inches."""
    import numpy as np
    a = np.asarray(im).astype(np.int16)
    x, y, w, h = [int(round(v)) for v in b]
    band = a[:, x + 12:x + w - 12]
    want = np.median(band[y + 4:y + h - 4].reshape(-1, 3), 0).astype(np.int16)   # the plaque's own color
    ok = (np.abs(band - want).sum(2) < 70).mean(1) > .85
    c = y + h // 2
    if not ok[c]:
        return b
    top, bot = c, c
    while top > 0 and ok[top - 1]:
        top -= 1
    while bot < len(ok) - 1 and ok[bot + 1]:
        bot += 1
    room = bot - top - 24
    nh = max(h, min(room, int(h * 1.5)))
    ny = (top + bot) / 2 - nh / 2
    return [x, ny, w, nh]


def main(folders):
    OUT.mkdir(parents=True, exist_ok=True)
    rows, pngs = {}, {}
    for f in folders:
        for c in pathlib.Path(f).rglob("*.csv"):
            for r in csv.DictReader(open(c, encoding="utf-8-sig")):
                rows[r["codigo"].strip()] = r
        for p in pathlib.Path(f).rglob("*.png"):
            pngs[p.stem] = p          # a later folder (the fixes) wins
    out, made = [], []
    for code in sorted(rows):
        if code.endswith("-SL"):
            continue
        r = rows[code]
        if code not in pngs:
            print("sem imagem:", code)
            continue
        theme = code.split("-")[1]
        bg = (r.get("cor_fundo") or "#FBF4E6").upper()
        tb = plaque(Image.open(pngs[code]).convert("RGB"), [v / K for v in box(r, "texto")], bg)
        a = {"code": code, "theme": theme, "desc": r.get("descricao", ""), "font": font_for(r.get("descricao", "")),
             "box": [round(v * K, 1) for v in tb], "ink": (r.get("cor_texto") or "#201D1A").upper(), "bg": bg}
        lb = box(r, "logo")
        if lb:
            a["lbox"] = lb + ["quadrado" if (r.get("logo_formato") or "").startswith("quad") else "redondo"]
            if code + "-SL" in pngs:
                a["sl"] = code + "-SL"
        pb = box(r, "foto")
        if pb:
            a["pbox"] = pb
        out.append(a)
        for c in [code] + ([a["sl"]] if a.get("sl") else []):
            dst = OUT / f"{c.lower()}.webp"
            im = Image.open(pngs[c]).convert("RGB")
            assert im.size == (SRC, SRC), (c, im.size)
            im.resize((1200, 1200), Image.LANCZOS).save(dst, "WEBP", quality=88, method=6)
            made.append(str(dst.relative_to(ROOT)))
    (ROOT / "tools" / "painted_biz.json").write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    pathlib.Path("/tmp/painted_files.json").write_text(json.dumps(made) + "\n")   
    print(len(out), "designs,", len(made), "pictures")


if __name__ == "__main__":
    main(sys.argv[1:])

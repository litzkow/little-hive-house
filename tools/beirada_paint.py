"""Painted designs drawn 6% further in from the edge (20 Dec 2026, Thiago; see tools/beirada.py).

ChatGPT painted each listed picture further out on every side (the original in the middle, about 80% of the width).
This tool finds exactly where the original sits in that wider painting, puts the original back over it (so nothing in
the middle changes), and crops so the original fills 94% of the picture: the words and the main subject land about
3% further in from the edge, and the painting carries on to the edge around them.
Every language version of a painting uses the English painting's wider scene around its own original.

    python3 tools/beirada_paint.py WIDE.jpg collection/slug [collection/slug-pt ...]

writes assets/print/<collection>/<slug>.jpg (1200 px) and assets/art/<collection>/<slug>.webp (600 px) for each.
The originals are read from assets/print (or assets/art when there is no print file)."""
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCALE = 0.94
FEATHER = 0.006            # the seam between the original and the wider painting, softened over 0.6% of the width


import os
ORIG_PRINT = pathlib.Path(os.environ.get("LHH_ORIG_PRINT", ROOT / "assets" / "print"))   # a copy taken before any change
ORIG_ART = pathlib.Path(os.environ.get("LHH_ORIG_ART", ROOT / "assets" / "art"))


def original(key):
    p = ORIG_PRINT / f"{key}.jpg"
    if not p.exists():
        p = ORIG_ART / f"{key}.webp"
    return np.asarray(Image.open(p).convert("RGB").resize((1200, 1200), Image.LANCZOS))


def locate(wide, orig):
    """(x, y, size) of the original inside the wider painting, in the wide picture's pixels."""
    W = wide.shape[0]
    g = cv2.cvtColor(wide, cv2.COLOR_RGB2GRAY)
    o = cv2.cvtColor(orig, cv2.COLOR_RGB2GRAY)
    k = 512 / W                                                # coarse pass on a small copy
    gs = cv2.resize(g, (512, 512), interpolation=cv2.INTER_AREA)
    best = None
    for frac in np.arange(0.66, 0.97, 0.01):
        s = int(round(512 * frac))
        r = cv2.matchTemplate(gs, cv2.resize(o, (s, s), interpolation=cv2.INTER_AREA), cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]:
            best = (mv, s / k, ml[0] / k, ml[1] / k)
    _, s0, x0, y0 = best
    best = None                                                # fine pass at full size around the coarse answer
    for s in range(int(s0) - 8, int(s0) + 9, 2):
        t = cv2.resize(o, (s, s), interpolation=cv2.INTER_AREA)
        xa, ya = max(0, int(x0) - 12), max(0, int(y0) - 12)
        sub = g[ya:min(W, ya + s + 24), xa:min(W, xa + s + 24)]
        if sub.shape[0] < s or sub.shape[1] < s:
            continue
        r = cv2.matchTemplate(sub, t, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]:
            best = (mv, s, xa + ml[0], ya + ml[1])
    return best   # (score, size, x, y)


def _mirror_ring(orig, s, W):
    """The original (s x s) inside a W x W canvas, the rest a softened mirror of its own edge (as tools/beirada.py)."""
    p0 = (W - s) // 2
    base = cv2.copyMakeBorder(cv2.resize(orig, (s, s), interpolation=cv2.INTER_AREA), p0, W - s - p0, p0, W - s - p0,
                              cv2.BORDER_REFLECT_101).astype(np.float32)
    return cv2.GaussianBlur(base, (0, 0), W / 150), p0


def build(wide, orig, where, english=None):
    """The finished 1200 px picture: the original pasted back where it was, cropped so it fills 94%.
    For a language version (english = the English original), the wider painting was made around the English picture:
    where the version differs from the English one near the edge (its own words), the ring takes a softened mirror of
    the version's own edge instead, so no English letter carries on into it."""
    _, s, x, y = where
    W = wide.shape[0]
    big = cv2.resize(orig, (s, s), interpolation=cv2.INTER_AREA if s < 1200 else cv2.INTER_CUBIC).astype(np.float32)
    mask = np.zeros((s, s), np.float32)
    f = max(2, int(s * FEATHER))
    mask[f:-f, f:-f] = 1
    mask = cv2.GaussianBlur(mask, (0, 0), f / 2)[:, :, None]
    out = wide.astype(np.float32).copy()
    if english is not None:
        d = np.abs(cv2.GaussianBlur(orig.astype(np.float32), (0, 0), 3) - cv2.GaussianBlur(english.astype(np.float32), (0, 0), 3)).sum(2)
        diff = (d > 45).astype(np.uint8)
        band = int(orig.shape[0] * 0.12)
        diff[band:-band, band:-band] = 0
        diff = cv2.dilate(diff, np.ones((41, 41), np.uint8))
        if diff.any():
            dm = cv2.resize(diff.astype(np.float32), (s, s), interpolation=cv2.INTER_NEAREST)
            dm = cv2.copyMakeBorder(dm, y, W - s - y, x, W - s - x, cv2.BORDER_REPLICATE)
            dm = cv2.GaussianBlur(dm, (0, 0), s * 0.01)[:, :, None]
            mir = np.zeros_like(out)
            ring, p0 = _mirror_ring(orig, s, W)
            # move the mirrored canvas so its original sits where the original sits in the wider painting
            M = np.float32([[1, 0, x - p0], [0, 1, y - p0]])
            mir = cv2.warpAffine(ring, M, (W, W), borderMode=cv2.BORDER_REFLECT_101)
            out = out * (1 - dm) + mir * dm
    out[y:y + s, x:x + s] = big * mask + out[y:y + s, x:x + s] * (1 - mask)
    side = s / SCALE
    cx, cy = x + s / 2, y + s / 2
    x0, y0 = int(round(cx - side / 2)), int(round(cy - side / 2))
    x1, y1 = int(round(cx + side / 2)), int(round(cy + side / 2))
    if x0 < 0 or y0 < 0 or x1 > W or y1 > W:
        raise ValueError("the wider painting does not reach far enough around the original")
    crop = out[y0:y1, x0:x1]
    return cv2.resize(np.clip(crop, 0, 255).astype(np.uint8), (1200, 1200), interpolation=cv2.INTER_AREA)


def save(key, img):
    p = ROOT / "assets" / "print" / f"{key}.jpg"
    p.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(p, "JPEG", quality=92, optimize=True, progressive=True)
    a = ROOT / "assets" / "art" / f"{key}.webp"
    a.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).resize((600, 600), Image.LANCZOS).save(a, "WEBP", quality=86, method=6)


def run(wide_path, keys, min_score=0.9):
    wide = np.asarray(Image.open(wide_path).convert("RGB"))
    base = original(keys[0])
    where = locate(wide, base)
    if where[0] < min_score:
        raise ValueError(f"{keys[0]}: the original was not found in the wider painting (match {where[0]:.3f})")
    done = []
    for k in keys:   # the language versions sit where the English one sits
        img = build(wide, original(k), where, None if k == keys[0] else base)
        done.append((k, img))
    for k, img in done:
        save(k, img)
    return where


if __name__ == "__main__":
    print(run(sys.argv[1], sys.argv[2:]))

"""Designs whose picture goes 6% further in from the edge (20 Dec 2026, Thiago).

The press rolls about 1.3 mm of each side of the printed picture over the rounded edge of the magnet. On designs
whose words or main subject sit right at the edge, that part disappeared in the fold (first case: the Dosa magnet).
Fix, approved after a pressed test: the whole design is drawn at 94% in the middle, and the picture carries on to the
edge around it, so what matters lands about 3% further in and the border stays exactly as it was.

- SVG designs (listed in tools/beirada.json by base name; every language version of a base goes with it): rendered
  twice, normally and with a viewBox 6% wider. Whatever the SVG draws past its own canvas fills the new ring; where
  it draws nothing, the ring is a softened mirror of the design's own edge. raster.py (site WebP) and print_art.py
  (1200 px print JPG) both use compose().
- Painted designs (rasters, no SVG): ChatGPT painted the scene further out on every side; tools/beirada_paint.py
  puts the original back in the middle at 94% (assets/art and assets/print). Those are listed in
  tools/beirada_painted.json.
Only designs where the edge mattered are listed; the rest stay as they were."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCALE = 0.94
LANG_RE = re.compile(r"-(pt|es|fr|fil|vi|zh|ko|ru|ar)$")


def _bases():
    try:
        return set(json.loads((ROOT / "tools" / "beirada.json").read_text()))
    except FileNotFoundError:
        return set()


BASES = _bases()


def base_of(col, slug):
    return f"{col}/{LANG_RE.sub('', slug)}"


def wanted(svg_path):
    """True when this design SVG (designs/<col>/<slug>.svg) is drawn 6% further in."""
    p = pathlib.Path(svg_path)
    return base_of(p.parent.name, p.stem) in BASES


def zoom_svg(text):
    """The SVG with a viewBox 6% wider on every side (the 600 x 600 canvas drawn at 94% in the middle)."""
    pad = 600 * (1 / SCALE - 1) / 2
    out, n = re.subn(r'viewBox="0 0 600 600"', f'viewBox="{-pad:.3f} {-pad:.3f} {600 + 2 * pad:.3f} {600 + 2 * pad:.3f}"',
                     text, count=1)
    if not n:
        raise ValueError("design SVG without the usual 600 x 600 viewBox")
    return out


def compose(normal_rgba, zoom_rgba):
    """RGB uint8 array: the design at 94% in the middle (from the wide-viewBox render); the ring around it is whatever
    the SVG drew there, and where it drew nothing, a softened mirror of the design's own edge."""
    import cv2
    import numpy as np
    n = normal_rgba.shape[0]
    inner = round(n * SCALE)
    p0 = (n - inner) // 2
    p1 = n - inner - p0
    small = cv2.resize(np.ascontiguousarray(normal_rgba[:, :, :3]), (inner, inner), interpolation=cv2.INTER_AREA)
    base = cv2.copyMakeBorder(small, p0, p1, p0, p1, cv2.BORDER_REFLECT_101)
    blur = cv2.GaussianBlur(base, (0, 0), n / 150)
    ring = np.ones((n, n), np.float32)
    ring[p0:p0 + inner, p0:p0 + inner] = 0
    ring = cv2.GaussianBlur(ring, (0, 0), n / 300)[:, :, None]
    base = base * (1 - ring) + blur * ring
    a = zoom_rgba[:, :, 3:4].astype(np.float32) / 255
    out = zoom_rgba[:, :, :3] * a + base * (1 - a)
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def render(svgs, tmp, rasterize):
    """PNG paths for these SVGs (same order), with the listed designs already composed 6% further in.
    `rasterize(svg_paths, tmp) -> png_paths` is the caller's Chromium renderer (any scale)."""
    import numpy as np
    from PIL import Image
    tmp = pathlib.Path(tmp)
    extra = []
    for i, s in enumerate(svgs):
        if wanted(s):
            z = tmp / f"zoom-{i}.svg"
            z.write_text(zoom_svg(pathlib.Path(s).read_text()))
            extra.append((i, z))
    pngs = rasterize(list(svgs) + [z for _, z in extra], str(tmp))
    out = pngs[:len(svgs)]
    for (i, _), zpng in zip(extra, pngs[len(svgs):]):
        with Image.open(out[i]) as a, Image.open(zpng) as b:
            img = compose(np.asarray(a.convert("RGBA")), np.asarray(b.convert("RGBA")))
        dst = tmp / f"inset-{i}.png"
        Image.fromarray(img).save(dst)
        out[i] = str(dst)
    return out


"""Series-specific stamp templates: 9 themes x 8 sizes with per-series template effects.

Run:
    python tools/content-pipeline/series_templates.py
    python tools/content-pipeline/series_templates.py --only stellar,gems

Outputs:
    assets/art/aseprite/stamp-templates/series/<slug>/<a>x<b>_<W>x<H>.aseprite
        + _mask.png + _sample.png + preview.png
    assets/art/aseprite/stamp-templates/series/overview.png
    assets/art/aseprite/stamp-templates/series/series_templates.json

The .aseprite layer stack matches stamps128-v3 (Example / Art / FX / ID / Cost /
Attack / HP / Cutout / Corner guides) so StampExport.lua and the existing build
scripts keep working with every series template.
"""
from pathlib import Path
import argparse
import json
import math
import random
import struct
import zlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'assets/art/aseprite/stamp-templates/series'
SIZES = [(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (2, 2), (3, 2), (2, 3)]


def pack(fmt, *vals):
    return struct.pack('<' + fmt, *vals)


def chunk(tag, body):
    return pack('IH', 6 + len(body), tag) + body


def ase(file, layers):
    """Write an Aseprite (.aseprite) file, same layout as stamps128.py."""
    w, h = layers[0][1].size
    data = b''
    for i, (name, img, visible) in enumerate(layers):
        s = name.encode()
        data += chunk(0x2004, pack('6HB3xH', int(visible), 0, 0, 0, 0, 0, 255, len(s)) + s)
        data += chunk(0x2005, pack('HhhBHh5xHH', i, 0, 0, 255, 2, 0, w, h) + zlib.compress(img.tobytes()))
    frame = pack('IHHH2xI', 16 + len(data), 0xf1fa, len(layers) * 2, 100, len(layers) * 2) + data
    file.write_bytes(pack('I5HIH8xB3xHBBhhHH84x', 128 + len(frame), 0xa5e0, 1, w, h, 32, 1, 100, 0, 0,
                          1, 1, 0, 0, 128, 128) + frame)


def rgba(hexstr, a=255):
    return (int(hexstr[1:3], 16), int(hexstr[3:5], 16), int(hexstr[5:7], 16), a)


def blank(w, h):
    return Image.new('RGBA', (w, h))


# ----------------------------------------------------------------------------
# 5x7 pixel glyphs (same bit convention as stamps128.py / base_stamps.py)
# ----------------------------------------------------------------------------
DIGITS = {
    '0': '0e11131519110e', '1': '040c040404040e', '2': '0e11010204081f', '3': '1e01010e01011e',
    '4': '02060a121f0202', '5': '1f10101e01011e', '6': '0e10101e11110e', '7': '1f010204080808',
    '8': '0e11110e11110e', '9': '0e11110f01010e', 'I': '0e04040404040e', '-': '0000001f000000',
    'V': '11111111110a0404', 'X': '1111110a040a1111',
}


def glyph(img, x, y, rows, color):
    for j, r in enumerate(bytes.fromhex(rows)):
        for i in range(7):
            if r >> i & 1:
                img.putpixel((x + 4 - i, y + j), color)


def draw_text(img, x, y, s, color, advance=6):
    for i, ch in enumerate(s):
        glyph(img, x + i * advance, y, DIGITS[ch], color)


def ui_layer(title, val, W, H, accent):
    """Draw one corner overlay at 64-unit resolution, then nearest-scale x2."""
    gw, gh = W // 2, H // 2
    m = Image.new('RGBA', (gw, gh))
    s = str(val)
    y = 6 if title in ('ID', 'Cost') else gh - 13
    if title == 'ID':
        n = 0
        while n < len(s) and s[n] in 'IVX':
            n += 1
        cx = 6
        for ch in s[:n]:
            glyph(m, cx, y, DIGITS[ch], rgba(accent))
            cx += 4
        for ch in s[n:]:
            glyph(m, cx, y, DIGITS[ch], rgba(accent))
            cx += 6
    elif title == 'Cost':
        cx = gw - 5 - len(s) * 6
        draw_text(m, cx, y, s, rgba('#fff6db'))
    elif title == 'Attack':
        glyph(m, 8, y, '0103070e541820', rgba('#76e2ff'))
        draw_text(m, 15, y, s, rgba('#fff6db'))
    else:
        cx = gw - 5 - len(s) * 6
        glyph(m, cx - 8, y, '367f7f3e1c0800', rgba('#ff6683'))
        draw_text(m, cx, y, s, rgba('#fff6db'))
    sh = Image.new('RGBA', m.size, '#050716')
    sh.putalpha(m.getchannel('A').filter(ImageFilter.MaxFilter(3)).point(lambda v: int(.9 * v)))
    return Image.alpha_composite(sh, m).resize((W, H), 0)


# ----------------------------------------------------------------------------
# Mask builders (each style owns the perforation / edge silhouette)
# ----------------------------------------------------------------------------
def _round_holes(d, w, h, period=16, rx=4, ry=4):
    for i in range(0, w + 1, period):
        for j in (0, h - 1):
            d.ellipse((i - rx, j - ry, i + rx - 1, j + ry), 0)
    for j in range(0, h + 1, period):
        for i in (0, w - 1):
            d.ellipse((i - rx, j - ry, i + rx, j + ry - 1), 0)


def _square_holes(d, w, h, period=16, r=4):
    for i in range(0, w + 1, period):
        for j in (0, h - 1):
            d.rectangle((i - r, j - r, i + r, j + r), 0)
    for j in range(0, h + 1, period):
        for i in (0, w - 1):
            d.rectangle((i - r, j - r, i + r, j + r), 0)


def _diamond_holes(d, w, h, period=16, r=5):
    def dia(cx, cy):
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=0)
    for i in range(0, w + 1, period):
        for j in (0, h - 1):
            dia(i, j)
    for j in range(0, h + 1, period):
        for i in (0, w - 1):
            dia(i, j)


def _scallop_holes(d, w, h, period=16, r=10, off=6):
    for i in range(0, w + 1, period):
        d.ellipse((i - r, -off - r, i + r, -off + r), 0)
        d.ellipse((i - r, h - 1 + off - r, i + r, h - 1 + off + r), 0)
    for j in range(0, h + 1, period):
        d.ellipse((-off - r, j - r, -off + r, j + r), 0)
        d.ellipse((w - 1 + off - r, j - r, w - 1 + off + r, j + r), 0)


def _round_corners(d, w, h, r):
    d.ellipse((-r, -r, r, r), 0)
    d.ellipse((w - 1 - r, -r, w - 1 + r, r), 0)
    d.ellipse((-r, h - 1 - r, r, h - 1 + r), 0)
    d.ellipse((w - 1 - r, h - 1 - r, w - 1 + r, h - 1 + r), 0)


def _fine_holes(d, w, h, cells, r):
    p = 128.0 / cells
    nx = int(round(w / p))
    ny = int(round(h / p))
    for k in range(nx):
        cx = (k + 0.5) * p
        d.ellipse((cx - r, -r, cx + r, r), 0)
        d.ellipse((cx - r, h - 1 - r, cx + r, h - 1 + r), 0)
    for k in range(ny):
        cy = (k + 0.5) * p
        d.ellipse((-r, cy - r, r, cy + r), 0)
        d.ellipse((w - 1 - r, cy - r, w - 1 + r, cy + r), 0)


def build_mask(w, h, style):
    mask = Image.new('L', (w, h), 255)
    d = ImageDraw.Draw(mask)
    if style == 'round16':
        _round_holes(d, w, h, 16, 4, 4)
    elif style == 'pin16':
        _round_holes(d, w, h, 16, 3, 3)
    elif style == 'square16':
        _square_holes(d, w, h, 16, 4)
    elif style == 'diamond16':
        _diamond_holes(d, w, h, 16, 5)
    elif style == 'scallop16':
        _scallop_holes(d, w, h, 16, 10, 6)
    elif style == 'cloud16':
        _round_holes(d, w, h, 16, 4, 4)
        _round_corners(d, w, h, 7)
    elif style == 'fine24':
        _fine_holes(d, w, h, 24, 1.9)
    elif style == 'ring12':
        _fine_holes(d, w, h, 12, 2.8)
    else:
        raise ValueError('unknown mask style ' + style)
    return mask


# ----------------------------------------------------------------------------
# FX ornaments (series template effect layer, drawn above Art in the template)
# ----------------------------------------------------------------------------
def _glint(d, x, y, color):
    d.line((x - 1, y, x + 1, y), fill=color)
    d.line((x, y - 2, x, y + 2), fill=color)


def fx_stellar(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, h - 6), outline=rgba('#7fd6ff', 105), width=1)
    ic = rgba('#d9f1ff', 215)
    for gx, gy in [(w // 2, 16), (w // 2, h - 17), (16, h // 2), (w - 17, h // 2)]:
        _glint(d, gx, gy, ic)
    rng = random.Random(31)
    for _ in range(max(5, (w * h) // 3200)):
        x = rng.randrange(14, w - 14)
        y = rng.randrange(28, h - 28)
        im.putpixel((x, y), rgba('#c6e9ff', 130))
    return im


def fx_basic(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, h - 6), outline=rgba('#fff2cb', 95), width=1)
    c = rgba('#fff2cb', 150)
    for gx, gy in [(w // 2, 12), (w // 2, h - 13), (12, h // 2), (w - 13, h // 2)]:
        d.rectangle((gx - 1, gy - 1, gx + 1, gy + 1), fill=c)
    return im


def fx_chess(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((4, 4, w - 5, h - 5), outline=rgba('#ffd166', 120), width=1)
    for cx, cy in [(36, 36), (w - 37, 36), (36, h - 37), (w - 37, h - 37)]:
        x0, y0 = cx - 6, cy - 6
        for j in range(3):
            for i in range(3):
                col = '#f2e8cf' if (i + j) % 2 == 0 else '#1a1c2a'
                d.rectangle((x0 + i * 4, y0 + j * 4, x0 + i * 4 + 3, y0 + j * 4 + 3), fill=rgba(col, 175))
    return im


def fx_gems(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((4, 4, w - 5, h - 5), outline=rgba('#8ff5ff', 120), width=1)
    d.rectangle((7, 7, w - 8, h - 8), outline=rgba('#ff9ae0', 70), width=1)
    for cx, cy, sx, sy in [(7, 7, 1, 1), (w - 8, 7, -1, 1), (7, h - 8, 1, -1), (w - 8, h - 8, -1, -1)]:
        d.polygon([(cx, cy), (cx + sx * 13, cy), (cx, cy + sy * 13)], fill=rgba('#ffffff', 34))
    gc = rgba('#ffffff', 220)
    for gx, gy in [(w // 2, 16), (16, h // 2), (w - 17, h // 2), (w // 2, h - 17)]:
        _glint(d, gx, gy, gc)
    return im


def fx_landmarks(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((4, 4, w - 5, h - 5), outline=rgba('#f4e4bd', 85), width=1)
    c = rgba('#f4e4bd', 140)
    s = 16
    for x, y, sx, sy in [(30, 30, 1, 1), (w - 31, 30, -1, 1), (30, h - 31, 1, -1), (w - 31, h - 31, -1, -1)]:
        d.polygon([(x, y), (x + sx * s, y), (x, y + sy * s)], fill=c)
    for i in range(22):
        d.line((6, h - 7 - i, w - 7, h - 7 - i), fill=(8, 14, 18, int(42 * (1 - i / 22))))
    return im


def fx_myths(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((4, 4, w - 5, h - 5), outline=rgba('#e8b55a', 130), width=1)
    d.rectangle((7, 7, w - 8, h - 8), outline=rgba('#c2452f', 110), width=1)
    gc = rgba('#e8b55a', 190)
    for cx in (18, w - 19):
        cy = h // 2
        d.arc((cx - 6, cy - 10, cx + 6, cy + 2), 180, 360, fill=gc, width=1)
        d.arc((cx - 3, cy - 2, cx + 9, cy + 10), 0, 180, fill=gc, width=1)
    sx, sy = w // 2 - 6, h - 22
    d.rectangle((sx, sy, sx + 11, sy + 11), fill=rgba('#c2452f', 210))
    d.rectangle((sx + 2, sy + 2, sx + 9, sy + 9), outline=rgba('#f5e8cf', 220), width=1)
    d.rectangle((sx + 4, sy + 4, sx + 7, sy + 7), fill=rgba('#f5e8cf', 220))
    return im


def fx_solar_terms(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rectangle((5, 5, w - 6, h - 6), outline=rgba('#f6f0df', 70), width=1)
    gc = rgba('#9fe08a', 230)
    cx, cy = w // 2, 16
    d.line((cx, cy + 4, cx, cy - 3), fill=gc)
    d.ellipse((cx - 5, cy - 6, cx - 1, cy - 1), fill=gc)
    d.ellipse((cx + 1, cy - 6, cx + 5, cy - 1), fill=gc)
    sc = rgba('#ffb454', 230)
    cx, cy = w - 16, h // 2
    d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=sc)
    for i in range(8):
        a = i * math.pi / 4
        d.line((cx + round(4.5 * math.cos(a)), cy + round(4.5 * math.sin(a)),
                cx + round(6.5 * math.cos(a)), cy + round(6.5 * math.sin(a))), fill=sc)
    lc = rgba('#f0b44a', 230)
    cx, cy = w // 2, h - 16
    d.polygon([(cx - 5, cy), (cx, cy - 4), (cx + 5, cy), (cx, cy + 4)], fill=lc)
    d.line((cx - 4, cy, cx + 4, cy), fill=rgba('#7a3a1a', 200))
    nc = rgba('#9fd8ff', 230)
    cx, cy = 16, h // 2
    for i in range(3):
        a = i * math.pi / 3
        dx, dy = round(5 * math.cos(a)), round(5 * math.sin(a))
        d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=nc)
    return im


def fx_zodiac(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    r = min(w, h) // 2 - 12
    cx, cy = w // 2, h // 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=rgba('#d3452f', 140), width=2)
    d.ellipse((cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4), outline=rgba('#f2c14e', 110), width=1)
    for x in (10, w - 13):
        d.rectangle((x, h // 2 - 6, x + 3, h // 2 + 6), outline=rgba('#f2c14e', 150), width=1)
    return im


def fx_constellations(w, h):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    pts = [(w // 2, 16), (w - 17, h // 2), (w // 2, h - 17), (16, h // 2)]
    line = rgba('#9fb4ff', 110)
    for i in range(4):
        d.line((pts[i], pts[(i + 1) % 4]), fill=line)
    star = rgba('#e6eeff', 225)
    for x, y in pts:
        _glint(d, x, y, star)
    for x, y in [(w // 2 - 16, h // 2 - 6), (w // 2 + 14, h // 2 + 8)]:
        d.point((x, y), fill=star)
        d.point((x - 1, y), fill=rgba('#c8d4ff', 160))
        d.point((x + 1, y), fill=rgba('#c8d4ff', 160))
    return im

# ----------------------------------------------------------------------------
# Procedural sample art for each template's Example layer (theme swatches)
# ----------------------------------------------------------------------------
def _ramp(t, stops):
    t = np.clip(t, 0.0, 1.0)
    st = np.array(stops, dtype='float32')
    idx = t * (len(st) - 1)
    i0 = np.floor(idx).astype('int32')
    i1 = np.minimum(i0 + 1, len(st) - 1)
    f = (idx - i0)[..., None]
    return st[i0] * (1 - f) + st[i1] * f


def _to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype('uint8')).convert('RGBA')


def sample_stellar(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    cx, cy = w * 0.58, h * 0.46
    s = min(w, h) * 0.5
    x = (X - cx) / s
    y = (Y - cy) / s
    ang = np.arctan2(y, x)
    rr = np.hypot(x * 0.86 + y * 0.3, y * 0.9 - x * 0.28)
    swirl = 0.07 * np.sin(5 * ang + 5 * rr) + 0.04 * np.sin(9 * ang - 3 * rr)
    t = 1.0 - np.clip(rr + swirl, 0, 1) * 0.95
    arr = _ramp(t, [(8, 9, 28), (35, 18, 66), (120, 36, 84), (214, 84, 50), (255, 186, 92), (255, 245, 208)])
    rng = np.random.default_rng(31)
    for _ in range(max(40, w * h // 190)):
        px, py = int(rng.integers(0, w)), int(rng.integers(0, h))
        arr[py, px] = (245, 248, 255) if rng.random() < 0.45 else (170, 205, 255)
    return _to_img(arr)


def sample_basic(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    y = Y / (h - 1)
    arr = _ramp(y, [(26, 38, 72), (110, 90, 110), (232, 150, 96), (255, 220, 160)])
    cx, cy = w * 0.68, h * 0.56
    arr[np.hypot(X - cx, Y - cy) < min(w, h) * 0.13] = (255, 236, 190)
    for depth, col in [(0.56, (44, 52, 76)), (0.68, (24, 28, 46))]:
        ridge = h * depth + np.sin(X / w * 9.0 + depth * 20) * h * 0.05 + np.sin(X / w * 3.1) * h * 0.045
        arr[Y > ridge] = col
    arr[Y > h * 0.86] = (16, 19, 30)
    im = _to_img(arr)
    ov = blank(w, h)
    ImageDraw.Draw(ov).line((int(w * 0.12), int(h * 0.86), int(w * 0.88), int(h * 0.86)),
                            fill=(255, 214, 150, 180), width=1)
    return Image.alpha_composite(im, ov)


def sample_chess(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    cell = max(8, min(w, h) // 8)
    checker = (((X // cell).astype(int) + (Y // cell).astype(int)) % 2 == 0)
    arr = np.zeros((h, w, 3), 'float32')
    arr[checker] = (232, 223, 200)
    arr[~checker] = (27, 34, 56)
    v = 1.0 - 0.35 * (np.hypot((X - w / 2) / (w / 2), (Y - h / 2) / (h / 2)) ** 2)
    arr *= np.clip(v, 0.55, 1)[..., None]
    im = _to_img(arr)
    d = ImageDraw.Draw(im)
    mx, my, r = w / 2, h / 2, min(w, h)
    gold = (255, 209, 102, 255)
    dk = (18, 20, 32, 255)
    d.polygon([(mx - r * .20, my + r * .16), (mx - r * .23, my - r * .10), (mx - r * .10, my - r * .01),
               (mx, my - r * .19), (mx + r * .10, my - r * .01), (mx + r * .23, my - r * .10),
               (mx + r * .20, my + r * .16)], fill=dk)
    d.polygon([(mx - r * .17, my + r * .13), (mx - r * .19, my - r * .05), (mx - r * .09, my + r * .02),
               (mx, my - r * .14), (mx + r * .09, my + r * .02), (mx + r * .19, my - r * .05),
               (mx + r * .17, my + r * .13)], fill=gold)
    d.rectangle((mx - r * .21, my + r * .16, mx + r * .21, my + r * .23), fill=dk)
    d.rectangle((mx - r * .19, my + r * .18, mx + r * .19, my + r * .21), fill=gold)
    for gx in (-0.20, 0.0, 0.20):
        d.ellipse((mx + r * gx - r * .028, my - r * .22 - r * .028, mx + r * gx + r * .028, my - r * .22 + r * .028), fill=gold)
    return im


def sample_gems(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    s = min(w, h)
    cx, cy = w / 2, h / 2
    rr = np.hypot((X - cx) / (s * 0.62), (Y - cy) / (s * 0.62))
    arr = _ramp(1 - np.clip(rr, 0, 1), [(16, 12, 32), (44, 24, 64), (22, 16, 44)])
    im = _to_img(arr)
    d = ImageDraw.Draw(im)
    P = lambda u, v: (cx + u * s, cy + v * s)
    outer = [P(-.22, -.24), P(.22, -.24), P(.36, -.06), P(.24, .26), P(-.24, .26), P(-.36, -.06)]
    table = [P(-.16, -.12), P(.16, -.12), P(.25, -.02), P(.17, .16), P(-.17, .16), P(-.25, -.02)]
    cols = [(143, 245, 255), (109, 185, 255), (195, 139, 255), (255, 111, 174), (111, 240, 209)]
    for i in range(6):
        a, b = outer[i], outer[(i + 1) % 6]
        c, e = table[i], table[(i + 1) % 6]
        d.polygon([a, b, e, c], fill=(20, 16, 40, 255))
        d.polygon([a, b, e], fill=cols[i % 5] + (255,))
        d.polygon([a, e, c], fill=cols[(i + 2) % 5] + (255,))
    d.polygon(table, fill=(30, 26, 62, 255))
    d.polygon([table[0], table[1], table[2], table[5]], fill=(214, 236, 255, 255))
    d.polygon([table[2], table[3], table[4], table[5]], fill=(126, 168, 236, 255))
    ring = [outer[0], outer[1], outer[2], outer[3], outer[4], outer[5], outer[0]]
    d.line(ring, fill=(240, 250, 255, 255), width=1)
    ov = blank(w, h)
    od = ImageDraw.Draw(ov)
    for gx, gy in [P(-.15, -.17), P(.20, .09)]:
        od.line((gx - 3, gy, gx + 3, gy), fill=(255, 255, 255, 235))
        od.line((gx, gy - 3, gx, gy + 3), fill=(255, 255, 255, 235))
    return Image.alpha_composite(im, ov)


def sample_landmarks(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    y = Y / (h - 1)
    arr = _ramp(y, [(240, 236, 214), (186, 214, 200), (110, 164, 158), (48, 96, 104)])
    cx, cy = w * 0.66, h * 0.34
    arr[np.hypot(X - cx, Y - cy) < min(w, h) * 0.105] = (255, 224, 160)
    for k, (base, amp, col) in enumerate([(0.56, 0.10, (60, 106, 104)), (0.66, 0.12, (36, 74, 80)), (0.78, 0.10, (20, 44, 52))]):
        f = base * h + np.sin(X / w * (5 + k * 2.5) + k * 1.7) * h * amp * 0.38 + np.cos(X / w * (2.2 + k)) * h * amp * 0.35
        arr[Y > f] = col
    for yy, hh in [(0.60, 0.018), (0.72, 0.014)]:
        mist = np.abs(Y - h * yy) < h * hh
        arr[mist] = arr[mist] * 0.72 + np.array([232, 238, 226]) * 0.28
    im = _to_img(arr)
    ov = blank(w, h)
    d = ImageDraw.Draw(ov)
    for x0, y0, x1, y1 in [(.22, .36, .26, .33), (.26, .33, .30, .36), (.33, .41, .36, .39), (.36, .39, .39, .41)]:
        d.line((w * x0, h * y0, w * x1, h * y1), fill=(40, 60, 66, 210))
    return Image.alpha_composite(im, ov)


def sample_myths(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    y = Y / (h - 1)
    arr = _ramp(y, [(26, 18, 28), (72, 28, 34), (154, 52, 38), (224, 116, 60)])
    cx, cy = w * 0.5, h * 0.38
    rr = np.hypot(X - cx, Y - cy) / (min(w, h) * 0.24)
    arr[rr < 1.0] = (235, 74, 48)
    halo = (rr >= 1.0) & (rr < 1.16)
    arr[halo] = arr[halo] * 0.45 + np.array([255, 196, 92]) * 0.55
    for base, amp, col in [(0.72, 0.09, (58, 32, 42)), (0.82, 0.08, (28, 18, 28))]:
        f = base * h + np.sin(X / w * 4.4 + 1) * h * amp + np.cos(X / w * 8.3) * h * amp * 0.4
        arr[Y > f] = col
    im = _to_img(arr)
    ov = blank(w, h)
    d = ImageDraw.Draw(ov)
    gold = (232, 181, 90, 235)
    for ux, uy, sc in [(.22, .52, 1.0), (.78, .44, 0.85), (.32, .62, 0.7)]:
        cxp, cyp, rp = w * ux, h * uy, min(w, h) * 0.055 * sc
        d.ellipse((cxp - rp, cyp - rp * .6, cxp + rp, cyp + rp * .6), outline=gold, width=1)
        d.ellipse((cxp, cyp - rp * .9, cxp + rp * 1.5, cyp + rp * .6), outline=gold, width=1)
        d.line((cxp - rp * 1.9, cyp + rp * .55, cxp, cyp + rp * .55), fill=gold)
    return Image.alpha_composite(im, ov)


def sample_solar_terms(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    q = (X >= w / 2).astype(int) + 2 * (Y >= h / 2).astype(int)
    arr = np.zeros((h, w, 3), 'float32')
    yy = (Y % (h / 2)) / (h / 2)
    arr[q == 0] = _ramp(yy, [(126, 196, 122), (226, 242, 200)])[q == 0]
    arr[q == 1] = _ramp(yy, [(255, 210, 122), (255, 150, 74)])[q == 1]
    arr[q == 2] = _ramp(yy, [(232, 180, 90), (168, 84, 46)])[q == 2]
    arr[q == 3] = _ramp(yy, [(214, 236, 250), (62, 112, 178)])[q == 3]
    im = _to_img(arr)
    ov = blank(w, h)
    d = ImageDraw.Draw(ov)
    s = min(w, h) * 0.5
    d.line((w * .25, h * .25 + s * .2, w * .25, h * .25 - s * .12), fill=(58, 128, 70, 255), width=2)
    d.ellipse((w * .25 - s * .20, h * .25 - s * .22, w * .25 - s * .01, h * .25 - s * .02), fill=(86, 168, 88, 255))
    d.ellipse((w * .25 + s * .01, h * .25 - s * .24, w * .25 + s * .20, h * .25 - s * .04), fill=(116, 190, 98, 255))
    scx, scy, sr = w * .75, h * .25, s * .14
    d.ellipse((scx - sr, scy - sr, scx + sr, scy + sr), fill=(255, 245, 200, 255))
    for i in range(8):
        a = i * math.pi / 4
        d.line((scx + math.cos(a) * sr * 1.5, scy + math.sin(a) * sr * 1.5,
                scx + math.cos(a) * sr * 2.2, scy + math.sin(a) * sr * 2.2), fill=(255, 236, 170, 255), width=2)
    d.polygon([(w * .25 - s * .22, h * .75 - s * .06), (w * .25, h * .75 - s * .2),
               (w * .25 + s * .22, h * .75 + s * .04), (w * .25, h * .75 + s * .2)], fill=(200, 76, 44, 255))
    d.line((w * .25 - s * .2, h * .75 - s * .05, w * .25 + s * .2, h * .75 + s * .05), fill=(255, 206, 120, 255), width=1)
    ncx, ncy = w * .75, h * .75
    for i in range(3):
        a = i * math.pi / 3
        dx, dy = math.cos(a) * s * .22, math.sin(a) * s * .22
        d.line((ncx - dx, ncy - dy, ncx + dx, ncy + dy), fill=(255, 255, 255, 245), width=2)
    d.ellipse((ncx - s * .05, ncy - s * .05, ncx + s * .05, ncy + s * .05), fill=(255, 255, 255, 245))
    d.line((w / 2, 0, w / 2, h), fill=(246, 240, 223, 120), width=1)
    d.line((0, h / 2, w, h / 2), fill=(246, 240, 223, 120), width=1)
    return Image.alpha_composite(im, ov)


def sample_zodiac(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    rng = np.random.default_rng(12)
    noise = rng.normal(0, 6, (h, w))
    arr = np.dstack([np.full((h, w), 242.0) + noise, np.full((h, w), 230.0) + noise, np.full((h, w), 200.0) + noise])
    edge = np.minimum(np.minimum(X, w - 1 - X), np.minimum(Y, h - 1 - Y))
    arr *= np.clip(0.86 + edge / (min(w, h) * 0.22) * 0.14, 0, 1)[..., None]
    im = _to_img(arr)
    d = ImageDraw.Draw(im)
    red = (196, 58, 42, 255)
    dkred = (140, 36, 28, 255)
    gold = (232, 181, 80, 255)
    cx, cy, r = w / 2, h / 2, min(w, h) * 0.30
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=red, width=3)
    d.ellipse((cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7), outline=gold, width=1)
    for i in range(12):
        a = i * math.pi / 6 - math.pi / 2
        px, py = cx + math.cos(a) * (r - 4), cy + math.sin(a) * (r - 4)
        d.ellipse((px - 2, py - 2, px + 2, py + 2), fill=(gold if i == 0 else dkred))
    d.ellipse((cx - r * .40, cy - r * .02, cx + r * .30, cy + r * .52), fill=red)
    d.ellipse((cx + r * .10, cy - r * .32, cx + r * .62, cy + r * .16), fill=red)
    d.ellipse((cx + r * .16, cy - r * .52, cx + r * .38, cy - r * .26), fill=red)
    d.ellipse((cx + r * .44, cy - r * .48, cx + r * .66, cy - r * .22), fill=red)
    d.ellipse((cx + r * .44, cy - r * .16, cx + r * .53, cy - r * .08), fill=(242, 230, 200, 255))
    d.ellipse((cx + r * .60, cy - r * .04, cx + r * .68, cy + r * .04), fill=(242, 230, 200, 255))
    d.arc((cx - r * .95, cy + r * .10, cx + r * .02, cy + r * .72), 90, 260, fill=red, width=4)
    return im


def sample_constellations(w, h):
    Y, X = np.mgrid[0:h, 0:w].astype('float32')
    cx, cy = w * 0.5, h * 0.5
    rr = np.hypot((X - cx) / (w * 0.62), (Y - cy) / (h * 0.62))
    arr = _ramp(1 - np.clip(rr, 0, 1), [(8, 12, 34), (20, 26, 62), (36, 36, 88)])
    rng = np.random.default_rng(77)
    for _ in range(max(70, w * h // 160)):
        px, py = int(rng.integers(0, w)), int(rng.integers(0, h))
        arr[py, px] = (225, 233, 255) if rng.random() < 0.5 else (150, 170, 255)
    im = _to_img(arr)
    ov = blank(w, h)
    d = ImageDraw.Draw(ov)
    pts = [(.16, .36), (.30, .26), (.44, .32), (.52, .48), (.64, .54), (.78, .46), (.86, .34)]
    P = [(int(w * u), int(h * v)) for u, v in pts]
    line = (168, 190, 255, 200)
    for i in range(6):
        d.line((P[i], P[i + 1]), fill=line)
    d.line((P[0], P[3]), fill=line)
    for i, (x, y) in enumerate(P):
        rr2 = 3 if i in (0, 2, 4) else 2
        d.ellipse((x - rr2, y - rr2, x + rr2, y + rr2), fill=(240, 246, 255, 255))
        d.line((x - rr2 - 2, y, x + rr2 + 2, y), fill=(210, 226, 255, 200))
        d.line((x, y - rr2 - 2, x, y + rr2 + 2), fill=(210, 226, 255, 200))
    return Image.alpha_composite(im, ov)


# ----------------------------------------------------------------------------
# Series definitions (mirrors design/assets/series.json)
# ----------------------------------------------------------------------------
SERIES = [
    dict(slug='stellar', code='I', name='星空', name_en='Stellar', effect='星辉齿',
         accent='#b9cef8', mask='round16', fx=fx_stellar, sample=sample_stellar,
         stats=('I-02', '60', '6', '8')),
    dict(slug='basic', code='II', name='基础卡牌', name_en='Basic', effect='素边经典',
         accent='#fff2cb', mask='round16', fx=fx_basic, sample=sample_basic,
         stats=('II-01', '20', '4', '5')),
    dict(slug='chess', code='III', name='国际象棋', name_en='Chess', effect='棋盘金边',
         accent='#ffd166', mask='round16', fx=fx_chess, sample=sample_chess,
         stats=('III-01', '60', '4', '6')),
    dict(slug='gems', code='IV', name='宝石', name_en='Gems', effect='切面棱齿',
         accent='#f3c9ff', mask='diamond16', fx=fx_gems, sample=sample_gems,
         stats=('IV-01', '40', '3', '6')),
    dict(slug='landmarks', code='V', name='风景名胜', name_en='Landmarks', effect='花边影角',
         accent='#bfe8c8', mask='scallop16', fx=fx_landmarks, sample=sample_landmarks,
         stats=('V-01', '30', '2', '8')),
    dict(slug='myths', code='VI', name='神话传说', name_en='Myths', effect='云纹朱印',
         accent='#ffd37a', mask='cloud16', fx=fx_myths, sample=sample_myths,
         stats=('VI-01', '50', '5', '6')),
    dict(slug='solar_terms', code='VII', name='二十四节气', name_en='Solar Terms', effect='二十四齿·四时纹',
         accent='#cfe8b8', mask='fine24', fx=fx_solar_terms, sample=sample_solar_terms,
         stats=('VII-01', '20', '2', '4')),
    dict(slug='zodiac', code='VIII', name='十二生肖', name_en='Zodiac', effect='十二齿圆章',
         accent='#ffd7a0', mask='ring12', fx=fx_zodiac, sample=sample_zodiac,
         stats=('VIII-01', '30', '3', '5')),
    dict(slug='constellations', code='IX', name='十二星座', name_en='Constellations', effect='星图连线',
         accent='#cfd8ff', mask='pin16', fx=fx_constellations, sample=sample_constellations,
         stats=('IX-01', '40', '3', '4')),
]


# ----------------------------------------------------------------------------
# Build one size and one series
# ----------------------------------------------------------------------------
def make_size(spec, a, b):
    W, H = a * 128, b * 128
    name = '%dx%d_%dx%d' % (a, b, W, H)
    mask = build_mask(W, H, spec['mask'])
    cut = blank(W, H)
    cut.paste('#364156', (0, 0, W, H), mask.point(lambda p: 255 - p))
    example = spec['sample'](W, H)
    fx = spec['fx'](W, H)
    art = blank(W, H)
    code, cost, atk, hp = spec['stats']
    ui = {k: ui_layer(k, v, W, H, spec['accent']) for k, v in
          [('ID', code), ('Cost', cost), ('Attack', atk), ('HP', hp)]}
    guide = blank(W, H)
    gd = ImageDraw.Draw(guide)
    for img in ui.values():
        gd.rectangle(img.getbbox(), outline='#76ffbb')
    layers = [
        ('Example - hide for new art', example, 1),
        ('Art', art, 1),
        ('FX', fx, 1),
        ('ID', ui['ID'], 1),
        ('Cost', ui['Cost'], 1),
        ('Attack', ui['Attack'], 1),
        ('HP', ui['HP'], 1),
        ('Cutout', cut, 1),
        ('Corner guides', guide, 0),
    ]
    card = example.copy()
    card.alpha_composite(fx)
    for k in ('ID', 'Cost', 'Attack', 'HP'):
        card.alpha_composite(ui[k])
    card.putalpha(mask)
    assert card.getchannel('A').tobytes() == mask.tobytes()
    return name, layers, mask, card


def _label_font(size=15):
    for f in (r'C:\Windows\Fonts\msyh.ttc', r'C:\Windows\Fonts\msyhbd.ttc', r'C:\Windows\Fonts\simhei.ttf'):
        if Path(f).exists():
            try:
                return ImageFont.truetype(f, size)
            except Exception:
                pass
    return ImageFont.load_default()


def build_series(spec):
    slug = spec['slug']
    outdir = OUT / slug
    outdir.mkdir(parents=True, exist_ok=True)
    small = wide = None
    for a, b in SIZES:
        name, layers, mask, card = make_size(spec, a, b)
        ase(outdir / (name + '.aseprite'), layers)
        mask.save(outdir / (name + '_mask.png'))
        card.save(outdir / (name + '_sample.png'))
        if (a, b) == (1, 1):
            small = card
        if (a, b) == (2, 1):
            wide = card
    preview = Image.new('RGBA', (416, 152), '#30394b')
    preview.alpha_composite(small, (12, 12))
    preview.alpha_composite(wide, (148, 12))
    preview.save(outdir / 'preview.png')
    print('  [%s] %s / %s / %s : 8 sizes' % (slug, spec['code'], spec['name'], spec['effect']))
    return small


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', default='')
    args = ap.parse_args()
    only = [s.strip() for s in args.only.split(',') if s.strip()]
    OUT.mkdir(parents=True, exist_ok=True)
    thumbs = {}
    for spec in SERIES:
        if only and spec['slug'] not in only:
            continue
        thumbs[spec['slug']] = build_series(spec)
    if not only:
        # 3x3 overview contact sheet with Chinese labels
        font = _label_font(14)
        cols, cell_w, cell_h, margin, gap = 3, 148, 172, 16, 8
        sheet = Image.new('RGBA', (margin * 2 + cols * cell_w + (cols - 1) * gap,
                                  margin * 2 + 3 * cell_h + 2 * gap), '#1a2230')
        d = ImageDraw.Draw(sheet)
        for i, spec in enumerate(SERIES):
            r, c = divmod(i, cols)
            x = margin + c * (cell_w + gap)
            y = margin + r * (cell_h + gap)
            sheet.alpha_composite(thumbs[spec['slug']], (x + 10, y + 8))
            label = '%s %s · %s' % (spec['code'], spec['name'], spec['effect'])
            d.text((x + 10, y + 140), label, font=font, fill=(236, 236, 224, 255))
        sheet.save(OUT / 'overview.png')
        # metadata
        meta = {'sizes': ['%dx%d_%dx%d' % (a, b, a * 128, b * 128) for a, b in SIZES],
                'series': [dict(slug=s['slug'], code=s['code'], name=s['name'], name_en=s['name_en'],
                                effect=s['effect'], accent=s['accent'], mask=s['mask'],
                                preview='res://assets/art/aseprite/stamp-templates/series/%s/preview.png' % s['slug'])
                           for s in SERIES]}
        (OUT / 'series_templates.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
        print('overview + series_templates.json written')


if __name__ == '__main__':
    main()


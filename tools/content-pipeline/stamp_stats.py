"""Reusable runtime stats, rendered from the same glyphs as the V3 stamp master."""
import json
from pathlib import Path
from PIL import Image, ImageFilter
from functools import lru_cache

ROOT = Path(__file__).resolve().parents[2]
UI = ROOT / 'assets/art/ui'
# 5x7 numerals and 7x7 pictograms. Each bit represents two source pixels.
DIGITS = ('0e11131519110e 040c040404040e 0e11010204081f 1e01010e01011e '
          '02060a121f0202 1f10101e01011e 0e10101e11110e 1f010204080808 '
          '0e11110e11110e 0e11110f01010e').split()


def glyph(bits, width, color):
    mask = Image.new('L', (width+2, 9))
    for y, row in enumerate(bytes.fromhex(bits)):
        for bit in range(width):
            if row & (1 << bit):
                mask.putpixel((width-bit, y+1), 255)
    layer = Image.new('RGBA', mask.size, '#050716')
    layer.putalpha(mask.filter(ImageFilter.MaxFilter(3)).point(lambda n: int(0.9*n)))
    layer.paste(color, (0, 0, *mask.size), mask)
    return layer.resize((2*width+4, 18), Image.Resampling.NEAREST)


SWORD = glyph('0103070e541820', 7, '#76e2ff')
HEART = glyph('367f7f3e1c0800', 7, '#ff6683')
NUMBERS = [glyph(bits, 5, '#fff6db') for bits in DIGITS]


def export():
    UI.mkdir(parents=True, exist_ok=True)
    SWORD.save(UI / 'ui_stamp_attack.png')
    HEART.save(UI / 'ui_stamp_hp.png')
    atlas = Image.new('RGBA', (140, 18))
    for i, digit in enumerate(NUMBERS):
        atlas.alpha_composite(digit, (i*14, 0))
    atlas.save(UI / 'ui_stamp_digits.png')


@lru_cache(maxsize=128)
def stat_group(attack, value):
    digits = str(max(0, value))
    # 12 px advance, 2 px of shared outline between adjacent numeral cells.
    start = 18 if attack else 20
    layer = Image.new('RGBA', (start+2+12*len(digits), 18))
    layer.alpha_composite(SWORD if attack else HEART)
    for i, ch in enumerate(digits):
        layer.alpha_composite(NUMBERS[int(ch)], (start+12*i, 0))
    return layer


def draw_stats(canvas, x, y, atk, hp, diagonal=False):
    left = stat_group(True, atk)
    right = stat_group(False, hp)
    canvas.alpha_composite(left, (x+8 if diagonal else x+10, y+102 if diagonal else y+100))
    canvas.alpha_composite(right, (x+118-right.width, y+100))


def verify():
    count = 0
    for series in ('basic', 'chess_diagonal'):
        data = json.loads((ROOT / f'design/assets/{series}.json').read_text(encoding='utf-8'))
        for card in data['cards']:
            if card['attack'] is None or card['health'] is None:
                continue
            art = Image.open(ROOT / card['art'][6:]).convert('RGBA')
            master = Image.open(ROOT / card['preview'][6:]).convert('RGBA')
            draw_stats(art, 0, 0, card['attack'], card['health'], series=='chess_diagonal')
            area = (0, 96, 128, 128)
            delta = [abs(i-j) for i,j in zip(art.crop(area).tobytes(),master.crop(area).tobytes())]
            # Aseprite and Pillow can round a shadow channel differently.
            if max(delta)>1:
                raise AssertionError((card['name'],max(delta),sum(v>1 for v in delta)))
            count += 1
    print('Matched stats:',count)


if __name__ == '__main__':
    export()
    verify()


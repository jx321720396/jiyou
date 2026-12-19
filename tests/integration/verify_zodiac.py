"""Read-only validation of the zodiac layered source / exported art contract."""
from pathlib import Path
import json
import math
import struct
import zlib

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'assets/art/aseprite/zodiac'
OUTPUT = ROOT / 'assets/art/sprites/zodiac'
TEMPLATE = SOURCE.parent / 'stamp-templates/stamps128-v3/1x1_128x128'


def read_layers(path, side):
    data = path.read_bytes()
    assert struct.unpack_from('<I5H', data) == (len(data), 0xA5E0, 1, side, side, 32)
    length, magic, n = struct.unpack_from('<IHH', data, 128)
    assert magic == 0xF1FA and length == len(data)-128
    assert struct.unpack_from('<I', data, 140)[0] == n
    pos = 144
    layers, visible = {}, set()
    for _ in range(n):
        chunk_size, kind = struct.unpack_from('<IH', data, pos)
        body = data[pos+6:pos+chunk_size]
        if kind == 0x2004:
            name = body[18:].decode('utf8')
            assert int.from_bytes(body[16:18], 'little') == len(body[18:])
            assert name not in layers and body[12] == 255
            if body[0] & 1:
                visible.add(name)
        else:
            assert kind == 0x2005
            assert struct.unpack_from('<HhhBH', body) == (len(layers), 0, 0, 255, 2)
            assert struct.unpack_from('<HH', body, 16) == (side, side)
            raw = zlib.decompress(body[20:])
            layers[name] = np.frombuffer(raw, np.uint8).reshape((side, side, 4))
        pos += chunk_size
    assert n == 2*len(layers) and pos == len(data)
    return layers, visible


def png(name, side, mask=None, gray=False):
    with Image.open(OUTPUT / (name+'.png')) as im:
        assert im.size == (side, side) and im.mode == 'RGBA'
        data = np.asarray(im)
    if mask is not None:
        assert np.array_equal(data[:,:,3], mask), name
    if gray:
        assert np.all(data[:,:,:3] == data[:,:,0:1]), name
    return data


def check():
    manifest = json.loads((ROOT / 'design/assets/zodiac.json').read_text(encoding='utf8'))
    assert len(manifest['cards']) == 13
    ref, _ = read_layers(TEMPLATE.with_suffix('.aseprite'), 128)
    mask = np.asarray(Image.open(str(TEMPLATE)+'_mask.png'))
    widths = {}
    stone = np.asarray(Image.open(SOURCE / 'source/dial.png').convert('RGBA'))
    for i, item in enumerate(manifest['cards']):
        name = Path(item['preview']).stem
        for key in ('art', 'preview', 'inactive', 'inactive_art'):
            if key in item:
                assert (ROOT / item[key].removeprefix('res://')).is_file()
        layers, visible = read_layers(SOURCE / (name+'.aseprite'), 128)
        assert {'ID','Stone','Art','FX','Engraving','Cutout'} <= visible
        assert 'Corner guides' in layers and 'Corner guides' not in visible
        assert np.array_equal(layers['Cutout'], ref['Cutout'])
        full, clean = png(name,128,mask), png(name+'_art',128,mask)
        art = layers['Art'][:,:,3] > 22
        corner = layers['ID'][:,:,3] > 0
        combat = {'Cost','Attack','HP'}
        if i == 12:
            assert item['id'] == 'III-EX' and not combat.intersection(layers)
        else:
            assert item['id'] == f'III-{i+1:02d}'
            # Compare landmarks on the plate to the exact stamp-sized sector crop.
            x = round(622 - 384 * math.sin(i*math.pi/6))
            y = round(610 - 384 * math.cos(i*math.pi/6))
            patch = stone[y-64:y+64, x-64:x+64, :3]
            delta = np.abs(patch.astype(int)-layers['Stone'][:,:,:3])
            assert delta.mean() < 6, (name,delta.mean())
            assert (item['cost'],item['attack'],item['health']) == (100,6,8)
            assert combat <= visible and 'Inactive' not in visible
            for k in combat:
                # Fully transparent template pixels may carry invisible RGB.
                # Premultiplied canvas colors round by one in the shadow.
                assert np.array_equal(layers[k][:,:,3],ref[k][:,:,3])
                solid = ref[k][:,:,3] == 255
                assert np.array_equal(layers[k][solid],ref[k][solid])
                diff = np.abs(layers[k].astype(int)-ref[k])
                assert diff[ref[k][:,:,3]>0].max() <= 1
                corner |= layers[k][:,:,3] > 0
            png(name+'_gray',128,mask,True)
            disabled = png(name+'_gray_art',128,mask,True)
            assert np.array_equal(disabled[mask>0],layers['Inactive'][mask>0])
            y,x = np.where(art)
            widths[item['name']] = int(x.max()-x.min()+1)
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    assert not np.any(corner[y+dy,x+dx]), name
        assert not np.any(art & (mask == 0))
        assert np.array_equal(full[~corner],clean[~corner])
        assert np.any(full != clean)
    assert widths['寅虎'] >= 95 and widths['寅虎'] == max(widths.values())
    name = 'stamp_zodiac_sundial'
    layers,visible = read_layers(SOURCE / (name+'.aseprite'),1280)
    assert {'Gnomon','Rim'} <= visible and 'Inactive' not in visible
    assert not {'Dusk','Aura','Zodiac light','Sun fire'}.intersection(visible)
    assert {'Dusk','Aura','Zodiac light','Sun fire'} <= layers.keys()
    mask = 255-layers['Cutout'][:,:,3]
    png(name,1280,mask)
    png(name+'_512',512)
    png(name+'_awakened',1280,mask)
    png(name+'_gray',1280,mask,True)
    for i,item in enumerate(manifest['cards'][:12]):
        key = Path(item['preview']).stem.removeprefix('stamp_zodiac_')
        assert key in visible
        y,x = np.where(layers[key][:,:,3]>40)
        radius = np.hypot(y-640,x-640)
        assert radius.min()>282 and radius.max()<486, key
        angle = np.arctan2(640-x,640-y) - i*math.pi/6
        assert np.cos(angle).min() > math.cos(math.pi/12), key
    print('Verified 14 Aseprite sources, 54 exports, all 12 angles and corner clearances.')
    print(widths)


if __name__ == '__main__':
    check()


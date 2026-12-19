"""Build the 13 zodiac stamps and composite sundial. See assets/art/aseprite/zodiac/README.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
import subprocess
from PIL import Image
from ase_layers import ase

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'assets/art/aseprite/zodiac'
SPRITES = ROOT / 'assets/art/sprites/zodiac'
DIAL = 'stamp_zodiac_sundial'


def build(work):
    subprocess.run(['node', str(Path(__file__).with_suffix('.cjs')), str(work)], check=True)
    data = json.loads((work / 'jobs.json').read_text(encoding='utf8'))
    assert len(data['jobs']) == 14
    for job in data['jobs']:
        name = job['name']
        layers = []
        for i, (key, visible) in enumerate(job['layers']):
            with Image.open(work / name / f'{i}.png') as layer:
                assert layer.mode == 'RGBA'
                layers.append((key, layer.copy(), visible))
        ase(work / f'{name}.aseprite', layers)
        layers.clear()
    manifest = dict(series='III', title='十二辰晷', provisional_stats=True, cards=data['cards'])
    for item in manifest['cards']:
        stem = item.pop('stem')
        for key, suffix in [('preview',''), ('art','_art'), ('inactive','_gray'), ('inactive_art','_gray_art')]:
            if item['id'] != 'III-EX' or not suffix.startswith('_gray'):
                item[key] = f'res://assets/art/sprites/zodiac/{stem}{suffix}.png'
    manifest['collection'] = {k:f'res://assets/art/sprites/zodiac/{DIAL}{suffix}.png'
                              for k, suffix in [('active',''), ('inactive','_gray'), ('small','_512'), ('awakened','_awakened')]}
    SPRITES.mkdir(exist_ok=True, parents=True)
    for file in work.glob('*.aseprite'):
        shutil.copyfile(file, SOURCE / file.name)
    for file in work.glob('*.png'):
        folder = SOURCE if file.stem.startswith('preview') else SPRITES
        shutil.copyfile(file, folder / file.name)
    (ROOT / 'design/assets/zodiac.json').write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf8')
    print('Wrote 14 layered sources and', len(list(work.glob('*.png'))), 'PNG files')


if __name__ == '__main__':
    with TemporaryDirectory(prefix='zodiac-') as tmp:
        build(Path(tmp))


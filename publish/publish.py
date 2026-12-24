"""Run from a checkout of main: python publish.py <dir with shots-raw>.
Builds the Streak Deck and Ludo 10X covers, turns the uploaded zip into normal files and removes the zip workaround."""
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

raw = Path(sys.argv[1])
out = Path('src/assets/shots')
out.mkdir(parents=True, exist_ok=True)


def cover(name, files):
    width, gap = 360, 32
    canvas = Image.new('RGB', (1600, 1000), (169, 78, 50))
    left = (1600 - len(files) * width - (len(files) - 1) * gap) // 2
    for i, f in enumerate(files):
        im = Image.open(raw / f).convert('RGB')
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        canvas.paste(im, (left + i * (width + gap), (1000 - im.height) // 2))
    canvas.save(out / f'{name}-cover.webp', 'WEBP', quality=82, method=6)


cover('streak-deck', ['streak/01-counters.png', 'streak/02-detail.png', 'streak/03-calendar.png', 'streak/04-settings.png'])
cover('ludo-10x', ['ludo/01-start.png', 'ludomid/turn-a.png', 'ludoroulette/01-board.png'])


def edit(path, old, new):
    p = Path(path)
    text = p.read_text()
    if old not in text:
        raise SystemExit(f'{path}: expected text not found: {old[:60]!r}')
    p.write_text(text.replace(old, new, 1))


edit('src/content/projects/streak-deck.mdx', 'mock: cards', 'cover: ../../assets/shots/streak-deck-cover.webp')
edit('src/content/projects/ludo-10x.mdx', 'mock: grid', 'cover: ../../assets/shots/ludo-10x-cover.webp')

# the uploaded zip becomes normal files, then the workaround goes away
with zipfile.ZipFile('my-portfolio-upload.zip') as z:
    for name in z.namelist():
        if name.startswith('src/assets/shots/') and not name.endswith('/') and '..' not in name:
            Path(name).write_bytes(z.read(name))
for f in ['my-portfolio-upload.zip', 'scripts/unpack-shots.mjs', 'Docs/WATCHLIST-SHOTS.md']:
    Path(f).unlink()
pkg = json.loads(Path('package.json').read_text())
for hook in ('prebuild', 'predev'):
    pkg['scripts'].pop(hook, None)
Path('package.json').write_text(json.dumps(pkg, indent=2) + '\n')
edit('vercel.json', '  "buildCommand": "npm run build",\n', '')

state = Path('STATE.md').read_text()
state = re.sub(r'- Watchlist Companion has the full case study.*\n',
               '- Watchlist Companion has the full case study, a cover and seven screenshots. Streak Deck and Ludo 10X have covers made from real screenshots of the live apps (sample data). All images are normal files in `src/assets/shots/`; the earlier zip and unpack script are gone.\n'
               '- New screenshots: edit `shots/steps.json` on the `screenshots` branch; its workflow opens the live apps and commits PNGs to `shots-raw/` there. Clicking by label works after a `semantics` step.\n', state)
state = re.sub(r'- Streak Deck and Ludo 10X have no real screenshots yet\..*\n', '', state)
state = re.sub(r'2\. Screenshots for Streak Deck and Ludo 10X.*\n', '2. Streak Deck cards show "0 years" for short streaks; if that is fixed in the app, retake the screenshots.\n', state)
state = state.replace('The connector cannot upload images.', 'The connector cannot upload images; a GitHub Actions workflow can commit them.')
Path('STATE.md').write_text(state)

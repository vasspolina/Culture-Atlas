"""Adds logos to the sheet tools/pack_funder_logos.mjs made, without drawing the sheet again.

    python3 tools/append_funder_logos.py <jobs.json> <assets folder>

jobs.json is a list of { key, name, paths }: the office key of assets/hq.json, and the cached files to try in order
(the small logo first, then the full one). Each file is turned into a one-colour mask the way the packer does it (white
at the opacity of how far each pixel is from white, trimmed to its ink, 48 px high and at most 168 px wide), and the
first file that leaves a mark is set in a new row under the rows the sheet has. The cells already in the sheet keep
their places, so a page that still holds the old index draws the old logos as before.

Written on 17 Dec 2026, when 215 logos were added: the packer needs Chromium (Playwright), which was not at hand, and
drawing the whole sheet again would have meant fetching the first 116 files again. Needs Pillow and numpy.
"""
import json, os, sys
import numpy as np
from PIL import Image

H, MAXW, PAD, SHEET_W = 48, 168, 2, 1024


def mask(path):
    """The file as a mask cell (an 'L' image of opacities), or None: no mark, or a solid block."""
    try:
        im = Image.open(path); im.load()
    except Exception:
        return None
    im = im.convert('RGBA')
    k = 400 / max(im.size)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    px = np.asarray(im).astype(np.float32) / 255
    a = px[..., 3]
    ink = a * (1 - px[..., :3].min(axis=2))
    # A white logo on nothing: its own opacity is the mark.
    use_alpha = ink.max() < 0.25 or ink.mean() < 0.004
    raw = a if use_alpha else ink / max(float(ink.max()), 0.01)
    v = np.clip((raw - 0.08) / 0.5, 0, 1)
    on = v * 255 > 24
    if not on.any(): return None
    ys, xs = np.where(on)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cut = v[y0:y1 + 1, x0:x1 + 1]
    # A white mark on a filled block becomes a solid block as a mask, the mark lost: it is left out.
    if cut.mean() > 0.8: return None
    th, tw = cut.shape
    s = min(H / th, MAXW / tw)
    cell = Image.fromarray((cut * 255).round().astype(np.uint8))
    return cell.resize((max(1, round(tw * s)), max(1, round(th * s))), Image.LANCZOS)


def main():
    jobs_path, out = sys.argv[1:3]
    jobs = json.load(open(jobs_path, encoding='utf-8'))
    png, idx_path = os.path.join(out, 'funder-logos.png'), os.path.join(out, 'funder-logos.json')
    sheet = Image.open(png).convert('RGBA')
    index = json.load(open(idx_path, encoding='utf-8'))
    # One file can serve several keys (the same body under two keys): it is drawn once.
    cells, by_file, left_out = [], {}, []
    for j in jobs:
        if j['key'] in index: continue
        f = tuple(j['paths'])
        if f not in by_file:
            cell = next((c for c in (mask(p) for p in j['paths'] if os.path.exists(p)) if c), None)
            by_file[f] = len(cells) if cell else None
            if cell: cells.append({'cell': cell, 'keys': []})
            else: left_out.append(j['name'])
        if by_file[f] is not None: cells[by_file[f]]['keys'].append(j['key'])
    x, y = PAD, sheet.height
    for c in cells:
        if x + c['cell'].width + PAD > SHEET_W: x, y = PAD, y + H + PAD
        c['rect'] = [x, y, c['cell'].width, c['cell'].height]; x += c['cell'].width + PAD
    if cells:
        grown = Image.new('RGBA', (SHEET_W, y + H + PAD), (0, 0, 0, 0))
        grown.paste(sheet, (0, 0))
        for c in cells:
            white = Image.new('RGBA', c['cell'].size, (255, 255, 255, 0)); white.putalpha(c['cell'])
            grown.paste(white, tuple(c['rect'][:2]))
            for k in c['keys']: index[k] = c['rect']
        # White at each pixel's opacity is all the sheet holds, so it is saved as grey and alpha: a fifth smaller.
        Image.merge('LA', (Image.new('L', grown.size, 255), grown.getchannel('A'))).save(png, optimize=True)
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(dict(sorted(index.items())), separators=(',', ':')) + '\n')
    print(f"added {len(cells)} logos for {sum(len(c['keys']) for c in cells)} keys; the sheet holds {len(index)} keys"
          + (f"; left out (no mark, or a solid block): {', '.join(left_out)}" if left_out else ''))


if __name__ == '__main__':
    main()

import json
from pathlib import Path
def draw(h):
    d = json.load(open(Path(__file__).resolve().parent.parent.parent / 'assets' / 'buildings' / 'pyongyang-circus.json'))
    return {'o': d['o'], 'p': d['p'], 'v': 0}

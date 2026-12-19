"""National Portrait Gallery (Smithsonian), Washington: it shares the Old
Patent Office Building with the Smithsonian American Art Museum, so this
reuses that drawing (two different drawings of one building would double
its walls on the map)."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('smithsonian-american-art-museum.py')))['draw'](h)

"""Museo Nacional del Ecuador (MuNa), Quito: inside the mirror-glass ring of the Casa de la Cultura Ecuatoriana.
Same building, so this record reuses that drawing."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('casa-de-la-cultura-ecuatoriana-quito.py')))['draw'](h)

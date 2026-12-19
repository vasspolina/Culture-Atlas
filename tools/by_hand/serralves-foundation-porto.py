"""Serralves Foundation, Porto: the record shares its pin with the Serralves Museum of Contemporary Art (Alvaro Siza,
1999), the foundation's main building in the park. Same building, so this record reuses that drawing rather than
drawing the walls twice. (The 1930s Casa de Serralves villa stands about 260 m east.)"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('serralves-museum-of-contemporary-art.py')))['draw'](h)

"""Barbican Art Gallery & The Curve, London: both sit inside the Barbican
Centre, so this reuses the Barbican Centre's drawing (two different
drawings of one building would double its walls on the map)."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('barbican-centre-london.py')))['draw'](h)

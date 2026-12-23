"""BAMPFA, Berkeley: the University of California printing plant (1939) at 2155 Center Street, converted and extended
by Diller Scofidio + Renfro with the stainless-steel curved volume (opened 2016).

The same museum and building is drawn by hand in berkeley-art-museum-and-pacific-film-archive-bampfa.py. Every
space's building stands on the map once it is close, and a building two spaces share is drawn once only when both
carry the same drawing; a second drawing would double its walls. So this space reuses that drawing.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name(
        'berkeley-art-museum-and-pacific-film-archive-bampfa.py')))['draw'](h)

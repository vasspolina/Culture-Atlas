"""Musée des Arts Décoratifs, Paris: the Marsan and Rohan wings and the Pavillon de Marsan, at the west end of the Louvre
palace on the rue de Rivoli.

The museum is part of the Louvre's own building, which is drawn by hand in louvre-paris.py (the Pavillon de Marsan is
among its pavilions). Every space's building stands on the map once it is close, and a building two spaces share is drawn
once only when both carry the same drawing; a separate drawing of the west wings would stand inside the Louvre's and
double its walls. So this space reuses the Louvre's drawing.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('louvre-paris.py')))['draw'](h)

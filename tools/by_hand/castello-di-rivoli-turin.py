"""Castello di Rivoli, Rivoli (Turin): Filippo Juvarra's unfinished Savoy castle (from 1716) and the Manica Lunga, the
17th-century gallery wing by the Castellamonte, restored by Andrea Bruno for the Museo d'Arte Contemporanea.

This record and castello-di-rivoli-museo-d-arte-contemporanea stand for the same building, which is drawn by hand in
castello-di-rivoli-museo-d-arte-contemporanea.py (castle, cross range, atrium arcades, viewpoint and Manica Lunga).
Every space's building stands on the map once it is close, and a building two spaces share is drawn once only when
both carry the same drawing; a separate drawing here would double its walls. So this space reuses that drawing.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('castello-di-rivoli-museo-d-arte-contemporanea.py')))['draw'](h)

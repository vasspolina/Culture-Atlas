"""Migros Museum fuer Gegenwartskunst, Zurich: it shares the Loewenbraeukunst art building at Limmatstrasse 270 with
Kunsthalle Zuerich, and its pin falls inside the same brick block. Same building, so this record reuses that drawing
rather than drawing the walls twice."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('kunsthalle-z-rich.py')))['draw'](h)

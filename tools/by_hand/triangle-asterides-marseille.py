"""Triangle-Asterides, Marseille: the contemporary art centre is a tenant of La Friche la Belle de Mai and has its
galleries in Les Magasins, the building its pin falls inside. Same building, so this record reuses that drawing
rather than drawing the walls twice."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('la-friche-la-belle-de-mai.py')))['draw'](h)

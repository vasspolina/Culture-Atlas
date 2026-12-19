"""Museum fuer Deutsche Geschichte, Berlin: the GDR's history museum (1952 to 1990) in the Zeughaus on Unter den
Linden, the building the Deutsches Historisches Museum took over in 1990. Same building, so this record reuses that
drawing rather than drawing the walls twice."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('deutsches-historisches-museum-berlin.py')))['draw'](h)

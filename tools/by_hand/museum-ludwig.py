"""Museum Ludwig, Cologne: the museum and the Koelner Philharmonie beneath it are one building (Busmann + Haberer,
1986) under one field of saw-tooth roofs. Same building, so this record reuses that drawing rather than drawing the
walls twice. Its pin stands on the Heinrich-Boell-Platz, about 18 m north of the drawing."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('kolner-philharmonie.py')))['draw'](h)

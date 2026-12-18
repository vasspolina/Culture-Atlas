"""Mansudae Art Troupe, Pyongyang: the company resident in the Mansudae Art Theatre (1976).

Its pin (39.024, 125.748) stands inside the theatre's main block, about 20 m south-west of the theatre's own pin, so
this is the same drawing: `mansudae-art-theatre.py`, which sets its frame at the theatre's coordinates and not at the
pin, and says there what the sources were, which figures are mapped and which are estimated, and what `along` and
`out` mean.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('mansudae-art-theatre.py')))['draw'](h)

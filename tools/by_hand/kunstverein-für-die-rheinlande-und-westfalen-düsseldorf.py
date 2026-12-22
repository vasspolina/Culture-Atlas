"""Kunstverein fur die Rheinlande und Westfalen, Dusseldorf: the eastern half of the Kunsthalle building at Grabbeplatz 4
(Konrad Beckmann and Christoph Brockes, opened 1967).

The Kunstverein shares one house with the Kunsthalle Dusseldorf (its name stands on the left of the front to the
Grabbeplatz, the Kunsthalle's on the right), and that house is drawn by hand in kunsthalle-dusseldorf.py, including the
shorter group of roof lights over the Kunstverein's halls. Every space's building stands on the map once it is close,
and a building two spaces share is drawn once only when both carry the same drawing; a separate drawing of the eastern
half would stand inside the Kunsthalle's and double its walls. So this space reuses the Kunsthalle's drawing. The two
records carry the same pin.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('kunsthalle-dusseldorf.py')))['draw'](h)

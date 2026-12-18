"""Sydney Symphony Orchestra: the orchestra resident in the Concert Hall of the Sydney Opera House (Jørn Utzon, 1957-73).

The record's address gives its concerts in the Concert Hall, Sydney Opera House (its office, in Pitt Street, is not a
building of its own), and its pin (-33.8572, 151.21512) is the Opera House record's pin to the last digit, on the
Concert Hall's southern shell. So this is the same drawing: `sydney-opera-house.py`, which sets its frames at fixed
coordinates and says there what the sources were, which figures are published (the highest shell, the Concert Hall's,
67 m above the sea; the podium about 185 by 120 m) and which are estimated, and what `along` and `out` mean.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('sydney-opera-house.py')))['draw'](h)

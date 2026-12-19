"""Opera Australia: the company resident in the Joan Sutherland Theatre of the Sydney Opera House (Jørn Utzon, 1957-73).
Its pin is the Opera House record's pin to the last digit, so this is the same drawing, `sydney-opera-house.py`
(two different drawings of one building would double its walls on the map)."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('sydney-opera-house.py')))['draw'](h)

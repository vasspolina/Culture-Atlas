"""The Metropolitan Opera: the Metropolitan Opera House, Lincoln Center, New York. The building is part
of the Lincoln Center campus, so this reuses lincoln-center-for-the-performing-arts.py
(two different drawings of one building would double its walls on the map)."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('lincoln-center-for-the-performing-arts.py')))['draw'](h)

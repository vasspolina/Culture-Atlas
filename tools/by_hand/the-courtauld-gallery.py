"""The Courtauld Gallery, London: it occupies the Strand block of Somerset House, and its pin falls inside that block in
the Somerset House drawing. Same building, so this record reuses that drawing."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('somerset-house-london.py')))['draw'](h)

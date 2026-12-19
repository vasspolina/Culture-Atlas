"""Dia Beacon: the former Nabisco box-printing plant on the Hudson that the Dia Art Foundation record already draws.
Same building, so this record reuses that drawing."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('dia-art-foundation-beacon.py')))['draw'](h)

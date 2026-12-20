"""Anadolu Kultur (Depo and Diyarbakir Arts Center): the organisation's Istanbul building is DEPO, the former tobacco
warehouse at Luleci Hendek Caddesi 12, Tophane, Beyoglu. The Diyarbakir Arts Center is in another city and is not drawn.

DEPO is already drawn by hand in depo-istanbul.py (its own record). Every space's building stands on the map once it
is close, and a building two spaces share is drawn once only when both carry the same drawing; a second drawing would
double its walls. So this space reuses DEPO's drawing, which is placed by its own coordinates, not by the pin.
The record's pin (41.026, 28.977) is rounded and lies about 155 m south-west of the warehouse (41.02700, 28.97830).
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('depo-istanbul.py')))['draw'](h)

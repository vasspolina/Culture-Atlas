"""Museo d'Arte Orientale, Venice: on the top floor of Ca' Pesaro, the palace on the Grand Canal it shares with the city's gallery of modern art.

The whole palace is drawn by hand in ca-pesaro-venice.py. A second drawing would stand inside the first and double its walls, so this space reuses it.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('ca-pesaro-venice.py')))['draw'](h)

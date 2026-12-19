"""HMKV is in the Dortmunder U, the same building as Museum Ostwall: reuse that drawing."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('museum-ostwall.py')))['draw'](h)

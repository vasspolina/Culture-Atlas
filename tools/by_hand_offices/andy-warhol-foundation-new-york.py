"""The same address as the-andy-warhol-foundation-for-the-visual-arts-new-york: one drawing for both."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('the-andy-warhol-foundation-for-the-visual-arts-new-york.py')))['draw'](h)

"""Musée des Plans-Reliefs, Paris: on the fourth floor of the Hôtel des Invalides, in the ranges round the Cour d'Honneur.

The museum has no building of its own. The Invalides is one connected building and is drawn by hand in
musee-de-l-armee-invalides.py. Every space's building stands on the map once it is close, and a building two spaces share
is drawn once only when both carry the same drawing, so this space reuses that one.
"""
import runpy
from pathlib import Path


def draw(h):
    h.pin = (48.85694444, 2.31277778)  # the pin the Invalides drawing is measured from
    return runpy.run_path(str(Path(__file__).with_name('musee-de-l-armee-invalides.py')))['draw'](h)

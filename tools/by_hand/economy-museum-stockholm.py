"""Ekonomiska museet, the Economy Museum with the Royal Coin Cabinet, Narvavagen, Stockholm.

The museum moved into the Swedish History Museum's building in 2019 or 2020 and is entered by the same door, Narvavagen
17 (ekonomiskamuseet.se, pages "Find us" and "History of the museum"; its travel page says the two share the building).
That building is drawn by hand in swedish-history-museum-stockholm.py, and a building two spaces share is drawn once
only when both carry the same drawing. So this space reuses the History Museum's drawing.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('swedish-history-museum-stockholm.py')))['draw'](h)

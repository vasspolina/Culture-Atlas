"""Centre d'Art Contemporain Genève, in the Bâtiment d'art contemporain (BAC), Rue des Vieux-Grenadiers 10, Geneva:
the former factory of the Société genevoise d'instruments de physique (SIP), which it shares with MAMCO and the Centre
de la photographie.

The building is drawn by hand in mamco-geneve.py. Every space's building stands on the map once it is close, and a
building two spaces share is drawn once only when both carry the same drawing; a second drawing would double its
walls. So this space reuses MAMCO's drawing. Its pin lies about 0.3 m from MAMCO's, and that drawing is laid out from
the pin, so the frame is set at MAMCO's pin here to make the two drawings coincide exactly.
"""
import runpy
from pathlib import Path

MAMCO_PIN = (46.19892, 6.13755)


def draw(h):
    h.pin = MAMCO_PIN
    return runpy.run_path(str(Path(__file__).with_name('mamco-geneve.py')))['draw'](h)

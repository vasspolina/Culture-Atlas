"""Museo de Arte Contemporaneo (MAC), Santiago: the rear (west) block of the Palacio de Bellas Artes in the Parque
Forestal (Emile Jequier, opened 1910), facing the park, behind the Museo Nacional de Bellas Artes.

The record is a museum organisation; by the organisation rule it is drawn as the building it occupies, its Parque
Forestal home. Its second site, the MAC Quinta Normal, is a branch and is not drawn here.

The MAC is part of the palace's own building, which is drawn by hand in national-museum-of-fine-arts-of-chile-mnba.py
(the rear block, 44 by 52 m round a roofed court, with the squared dome over its west entrance). Every space's building
stands on the map once it is close, and a building two spaces share is drawn once only when both carry the same
drawing; a separate drawing of the rear block would stand inside the palace's and double its walls. So this space
reuses that drawing, run from the MNBA's pin. The MAC's own pin (-33.435113, -70.644484) sits on the palace outline at
the MAC block's west front.
"""
import json
import runpy
from pathlib import Path

PALACE = 'national-museum-of-fine-arts-of-chile-mnba'


def draw(h):
    here = Path(__file__)
    recs = json.load(open(here.parents[2] / 'institutions.json', encoding='utf-8'))
    rec = next(r for r in recs if r.get('id') == PALACE)
    pin = h.pin
    h.pin = (rec['lat'], rec['lon'])
    try:
        return runpy.run_path(str(here.with_name(PALACE + '.py')))['draw'](h)
    finally:
        h.pin = pin

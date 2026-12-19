"""REDCAT (Roy and Edna Disney/CalArts Theater), Los Angeles: the theatre and gallery in the Walt Disney Concert Hall
complex, at the corner of 2nd and Hope Streets, in the limestone wing under the hall's garden (Frank Gehry, opened 2003).

REDCAT is part of the hall's own building, which is drawn by hand in los-angeles-philharmonic.py (its limestone wing
along 2nd Street holds the theatre). Every space's building stands on the map once it is close, and a building two
spaces share is drawn once only when both carry the same drawing; a separate drawing of the corner wing would stand
inside the hall's and double its walls. So this space reuses that drawing. The hall's drawing is laid out in metres
from the Philharmonic's pin, so it is run from that pin here, and both records give the same coordinates. REDCAT's own
pin (34.055159, -118.250627) sits on the hall's mapped outline at its west corner, 2nd and Hope.
"""
import json
import runpy
from pathlib import Path

HALL = 'los-angeles-philharmonic'


def draw(h):
    here = Path(__file__)
    recs = json.load(open(here.parents[2] / 'institutions.json', encoding='utf-8'))
    rec = next(r for r in recs if r.get('id') == HALL)
    pin = h.pin
    h.pin = (rec['lat'], rec['lon'])
    try:
        return runpy.run_path(str(here.with_name(HALL + '.py')))['draw'](h)
    finally:
        h.pin = pin

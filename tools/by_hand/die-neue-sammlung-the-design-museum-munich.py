"""Die Neue Sammlung - The Design Museum, Munich: the state design museum, in the lower (basement) floor of the
Pinakothek der Moderne at Barer Strasse 40 (Stephan Braunfels, opened 2002).

The museum is one of four that share the Pinakothek der Moderne (with the Sammlung Moderne Kunst, the Architekturmuseum
der TU Muenchen and the Staatliche Graphische Sammlung); it has no building of its own. The whole building is drawn by
hand in pinakothek-der-moderne.py. Every space's building stands on the map once it is close, and a building two spaces
share is drawn once only when both carry the same drawing; a separate drawing would stand inside that one and double its
walls. So this space reuses that drawing. The drawing is laid out in metres from the Pinakothek der Moderne's pin, so it
is run from that pin here and both records give the same coordinates. This record's own pin (48.147, 11.572) is rounded
and sits inside the building's outline, about 20 m west of the other pin.
"""
import json
import runpy
from pathlib import Path

HOUSE = 'pinakothek-der-moderne'


def draw(h):
    here = Path(__file__)
    recs = json.load(open(here.parents[2] / 'institutions.json', encoding='utf-8'))
    rec = next(r for r in recs if r.get('id') == HOUSE)
    pin = h.pin
    h.pin = (rec['lat'], rec['lon'])
    try:
        return runpy.run_path(str(here.with_name(HOUSE + '.py')))['draw'](h)
    finally:
        h.pin = pin

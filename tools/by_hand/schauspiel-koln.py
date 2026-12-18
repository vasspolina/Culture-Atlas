"""Schauspielhaus Koeln, Offenbachplatz (Wilhelm Riphahn, 1962; renovated 2012 to 2026, reopened 24 September 2026).

OpenStreetMap outlines the house well (way 23566808, "Schauspielhaus Koeln", Bruederstrasse 4, about 77 m
east to west and 40 m north to south) but gives it no height. Here that outline is kept and stands as one brick body
to its flat parapet; on it the stage house, clad in pale ribbed metal, over the west end; in front of the foyer the
entrance canopy that OpenStreetMap maps as a roof (way 1580673102).
Sources: Wikimedia Commons photographs of the east front on the Kleiner Offenbachplatz (2010s and after the 2026
renovation), of the south-west corner from Krebsgasse and Bruederstrasse (December 2025), and of the forecourt with the
opera behind; German Wikipedia (architect, 1962, 830 seats). No heights are published: the body's 11.5 m is scaled
from the east front (about 31 m wide, its doors about 2.4 m high); the stage house's 24 m and its plan (about 22 m by
26 m, set back from the west and south walls) are estimated from the south-west corner view, where it rises to about
twice the body. The 4.6 m canopy is estimated.
`along` runs north (bearing 5) with the east front; `out` runs east, toward the Kleiner Offenbachplatz and the opera's
forecourt. The east front stands at out = 38, the west wall on Krebsgasse at out = -38.
"""


def draw(h):
    s = h.site(5.0, 50.93743, 6.9508)
    part = h.part
    # The mapped outline of the house (OpenStreetMap way 23566808), as along/out from the pin.
    body = s.ring([(17.1, -38.0), (-22.7, -39.1), (-20.5, 12.3), (-19.6, 37.9), (-4.2, 37.9), (11.3, 38.0),
                   (11.3, 36.1), (11.8, 31.0), (14.3, -4.4), (16.6, -32.6), (16.7, -35.5)])
    p = [part(body, 0, 11.5)]
    # The stage house over the west end: a plain box, set back from the west and south walls.
    p.append(part(s.box(-15, 11, -33, -11), 11.5, 24.0))
    # The entrance canopy along the east front (mapped as building=roof), over the glazed ground floor.
    p.append(part(s.box(-21.4, 13.8, 37.9, 42.7), 4.0, 4.6))
    # Its mark: the brick front with its tall foyer windows and canopy, the stage house behind.
    mark = ['...#####...',
            '...#...#...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.........#']
    # Seen from the Kleiner Offenbachplatz, looking west at the foyer front.
    return {'o': [body], 'p': p, 'v': 275, 'g': mark}

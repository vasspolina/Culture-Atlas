"""Benin City National Museum, King's Square (Oba Ovonramwen Square), Benin City. Opened in 1973, says the atlas record.

From three photographs (momaa.org, the entrance front; Flickr, Alan Denney, 1982; Flickr, "Museum, Benin", February 1976)
and a satellite picture of May 2025 (Esri): a great windowless drum with a roof open in the middle, its upper part standing
out over a lower storey with a ring of glass between them; a lower curved wing behind; a flat canopy over the entrance and
a slim round tower at the canopy's other end. OpenStreetMap does not map it.

Measured on the satellite picture: the drum's width (21.4 m), the opening's, the curved wing's. The roofs lean about 3 m
from their feet in that picture, so the plan was put back by that much. Estimated from the photographs: all heights (the
drum 11 m, the wing 7.5 m, the tower 8.8 m, the canopy 5 m). `along` runs north and `out` east, from the point below.
"""
import math


def draw(h):
    s = h.site(0, 6.3328, 5.6222)
    part = h.part
    dn, de = 12.0, 1.3                 # the drum's middle
    wn, we = 3.0, -6.6                 # the curved wing's middle
    p = [
        part(s.circle(dn, de, 9.9), 0, 3.4),
        part(s.circle(dn, de, 9.5), 3.4, 4.1),                 # the ring of glass
        part(s.arc(dn, de, 4.3, 10.7, 0, 180), 4.1, 11.0),     # the drum, open in the middle
        part(s.arc(dn, de, 4.3, 10.7, 180, 360), 4.1, 11.0),
        part(s.circle(dn, de, 4.3), 4.1, 9.0),                 # the lower roof seen down the opening
    ]
    # The wing's roof curves round the south from the tower to the drum; 0 is north and 90 east.
    p.append(part(s.arc(wn, we, 3.4, 10.2, 95, 262), 0, 7.5))
    # The entrance's glazed hall and its flat canopy, between the drum and the tower, facing north-west.
    f = h.site(45, 6.3328, 5.6222)     # along the front, north-east; out is south-east
    a = lambda n, e: f.of(s.at(n, e))
    a1, o1 = a(2.5, -14.5)
    p.append(part(f.box(a1, a1 + 13, o1 + 1.5, o1 + 9), 0, 4.0))
    p.append(part(f.box(a1 - 1, a1 + 14, o1 - 2.2, o1 + 9), 4.0, 5.1))
    p.append(part(f.box(a1 + 4.2, a1 + 4.6, o1 - 1.8, o1 - 1.4), 0, 4.0))
    p.append(part(f.box(a1 + 8.2, a1 + 8.6, o1 - 1.8, o1 - 1.4), 0, 4.0))
    p.append(part(s.circle(-0.2, -14.6, 2.5, 24), 0, 8.8))     # the round tower
    ring = [(dn + 10.7 * math.cos(math.radians(d)), de + 10.7 * math.sin(math.radians(d))) for d in range(-60, 141, 10)]
    ring += [(wn + 10.2 * math.cos(math.radians(d)), we + 10.2 * math.sin(math.radians(d))) for d in range(120, 261, 10)]
    ring += [(0.5, -17.3), (4.0, -17.5)]
    mark = ['######.....',
            '######.....',
            '#.##.#..###',
            '#.##.#..###',
            '#.##.######',
            '#.##.######',
            '###########',
            '...........',
            '######.#.##',
            '######.#.##']
    return {'o': [s.ring(ring)], 'p': p, 'v': 140, 'g': mark}

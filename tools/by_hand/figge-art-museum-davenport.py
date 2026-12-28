"""Figge Art Museum, 225 West 2nd Street, Davenport, Iowa, by David Chipperfield Architects.

A long glass box on the Mississippi front with one square glass tower. On the River Drive side the lower wall runs off at an
angle behind the face, so that a wedge-shaped terrace opens under the glass, reached by broad stairs.

Measured, from the USGS laser scan of 2019 (IA_Eastern_1_2019), in metres above the pavement of River Drive at the south-east
corner: every wall line, the box 20.5, the tower 37.6, the screen of the machines on it 40. The square on the north, at the
entrance, lies 4.7 m higher than River Drive: seen from there the box is 15.8 m and the tower 32.9 m high.
Solved from an aerial photograph with seven measured corners (they fit within 3 pixels) and checked on the architects' own
straight-on photograph: the wedge, 12 m deep at its west end, its ceiling 9.4, the terrace and its wall 4.8, the two flights
of stairs with a landing at 3.5.
OpenStreetMap (way 1511986086) has the same size but lies about 1.5 m too far north-east; the scan was followed.
Left out: windows, skylights, the entrance door, the garage opening on the east.
Seen: all four sides.

`along` runs east with River Drive (bearing 90), `out` runs south to it.
"""


def draw(h):
    s = h.site(90, 41.520525, -90.576293)
    part, box, ring = h.part, s.box, s.ring
    w, e, n, f = -50.2, 47.2, -19.5, 21.7
    a0, d = -26, 12.2          # the wedge: where it begins, and how deep it is there

    def wall(a):               # the slanting wall: its `out` at a point along
        return f - d * (e - a) / (e - a0)

    p = [
        part(ring([(w, n), (e, n), (e, f), (a0, f - d), (a0, f), (w, f)]), 0, 9.4),
        part(box(w, e, n, f), 9.4, 20.5),
        part(box(-25.5, -2.3, n, f), 20.5, 37.6),
        part(box(-11.8, -6, -15.5, 8.5), 37.6, 40),
        part(ring([(a0, f), (a0, f - d), (-15, wall(-15)), (-15, f)]), 0, 4.8),
    ]
    # The stairs along the front: two flights and a landing between them.
    edges = [(-15, -13.4, 4.4), (-13.4, -11.8, 3.95), (-11.8, -4, 3.5), (-4, -2, 2.9), (-2, 0, 2.3), (0, 2.5, 1.7),
             (2.5, 6, 1.2), (6, 9.5, .7), (9.5, 13, .3)]
    for a, b, z in edges:
        p.append(part(ring([(a, f), (a, wall(a)), (b, wall(b)), (b, f)]), 0, z))
    # From River Drive: the tower on the long box, the wedge under it.
    mark = ['..####.....',
            '..####.....',
            '..####.....',
            '..####.....',
            '###########',
            '###########',
            '###########',
            '###......##',
            '###########']
    return {'o': [box(w, e, n, f)], 'p': p, 'v': 330, 'g': mark}

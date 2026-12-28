"""Museo Boncompagni Ludovisi, Via Boncompagni 18, Rome: the villino built in 1901 for Prince Luigi Boncompagni Ludovisi by Giovanni Battista Giovenale.
A three-storey block with its narrow side to the street, a carriage gate and covered passage beside it, and its long front on the garden: a half that stands
forward with steps to the door, and a half set back with a low bay at the corner.

Measured: the outline of the block and the 15.07 m from ground to eaves, the City of Rome's building volumes (2020); the passage, OpenStreetMap way 317087903,
which the volumes leave out; roof forms, the Lazio region's aerials of 2017 and 2020.
Worked out from photographs with those as the scale: bay 5 m wide and 7.6 high, gate 8 m with its arch at 9.2, steps 1.6 m high.
Estimated: the slope of the tiled roof, the height of the raised part in its middle (about 1.5 m over the tiles), the depth of the bay.
Left out: urns, railings, balcony, the garden wall.

Frame: h.site(70, 41.908608, 12.495161): `along` runs east-north-east with the street, `out` runs south, away from it; the garden front faces -along.
"""
from math import atan2, degrees


def draw(h):
    B = 70
    s = h.site(B, 41.908608, 12.495161)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = h.part(s.ring([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + degrees(atan2(ny, nx))) % 360
        return q

    E, R = 15.07, 16.6
    eaves = lambda e: [(-8.5 + e, -13 + e), (8.5 - e, -12.9 + e), (8.6 - e, 12.3 - e), (-7.5 + e, 12.1 - e), (-7.4 + e, 1.9 - e), (-8.5 + e, 1.9 - e)]
    p = [r(eaves(.7), 0, 14.4), r(eaves(.6), 8.3, 8.8), r(eaves(0), 14.4, E)]
    # low tiled roof on three sides of a raised flat middle
    p += [face((-8.4, -13, E), (-7.6, 12.1, E), (2, 5.6, R), (2, -6, R)),
          face((-8.4, -13, E), (8.5, -12.9, E), (8.5, -6, R), (2, -6, R)),
          face((-7.6, 12.1, E), (8.6, 12.3, E), (8.6, 5.6, R), (2, 5.6, R)),
          b(2, 7.9, -6, 5.6, E, 18)]
    # the gate and the covered passage behind it
    p += [b(7.8, 9.3, -12.2, 5.8, 0, 7), b(12.6, 13.9, -12.2, 5.8, 0, 7), b(7.8, 13.9, -12.2, 5.8, 5.4, 7),
          b(8, 9.3, -12.9, -12.2, 0, 8), b(12.6, 14, -12.9, -12.2, 0, 8), b(9.3, 12.6, -12.9, -12.2, 5.4, 8),
          b(8.6, 13.3, -12.9, -12.2, 8, 8.7),
          b(9.6, 12.3, -12.9, -12.2, 8.7, 9.2)]
    # corner bay on the garden side
    bay = lambda e: [(-6.8, 6.4 - e), (-8.2 - e, 6.4 - e), (-9.7 - e, 7.8), (-9.7 - e, 10), (-8.2 - e, 11.4 + e), (-6.8, 11.4 + e)]
    p += [r(bay(0), 0, 7), r(bay(.35), 7, 7.6)]
    # steps to the garden door
    p += [b(-8.4 - .45 * (6 - i), -7.8, -8.2 - .3 * (6 - i), -2.8 + .3 * (6 - i), .27 * i, .27 * (i + 1)) for i in range(6)]
    return {
        'o': [s.ring([(-7.8, -12.3), (14, -12.9), (13.9, 5.8), (7.9, 5.8), (7.9, 11.6), (-6.9, 11.4), (-8.2, 11.4), (-9.7, 10), (-9.7, 7.8), (-8.2, 6.4), (-6.8, 6.4),
                      (-6.7, 1.2), (-7.8, 1.2)])],
        'p': p,
        'v': 78,
        'g': ['######.....',
              '###########',
              '#.###.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#####',
              '######.#.##',
              '#.#.#.##.##',
              '#.#.#.##.##',
              '#####.#####',
              '.###.......'],
    }

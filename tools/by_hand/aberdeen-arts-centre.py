"""Aberdeen Arts Centre, King Street: the North Church of 1829-30 by John Smith (dates and architect from Canmore), a theatre since 1963.

A plain granite box with a parapet, a portico of four Ionic columns towards the north, a square clock tower over the entrance and a
round columned stage with a low dome on top.
Plan: OpenStreetMap's outline, about right in width: worked out from it, the tower top and the columns come to the published
150 and 32 feet (Ordnance Survey Name Book, as quoted by a search result; the page itself was not opened). Its position may be 2 or 3 m too far east by the Esri aerials.
Measured (four photographs solved together, about 0.7 m either way, above the pavement at the north-east corner): parapet 15.2 m;
tower base 19.0; its square stage 28.6; ring 31.7; round stage 40.8; dome 42.2; the finial above it, left out, ends near 45.5.
Columns 9.8 m on a platform of 1.6. Tower, portico and round stage in plan come from the same photographs.
A guess: the roof behind the parapet (low, flat along the middle, never seen from the street) and the height of the rear strip.
Left out: clocks, windows, pilasters, balusters, the ornaments round the dome.

`along` runs east along the front (83 degrees), `out` south, away from it, in metres.
"""
from math import cos, radians, sin


def draw(h):
    b = 83
    s = h.site(b, 57.14945, -2.094)
    part = h.part
    m, f = 1.85, -11.3                        # the middle of the front; the line of its wall

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    def mid(w, o0, o1, base, top):            # centred on the front, `w` half wide, `o` counted from the front wall
        return box(m - w, m + w, f + o0, f + o1, base, top)

    t = 2.9                                   # the tower's centre behind the front wall
    p = [
        # The church: front bay, hall, rear bay; parapet and the low roof inside it.
        box(-8.3, 12.0, f, -6.0, 0, 15.2),
        box(-9.1, 12.6, -6.0, 19.5, 0, 13.9),
        box(-9.1, -8.4, -6.0, 19.5, 13.9, 14.9), box(11.9, 12.6, -6.0, 19.5, 13.9, 14.9),
        box(-8.4, 11.9, -6.0, 19.5, 13.9, 15.3, 1.4, 'hipped'),
        box(-8.6, 11.8, 19.5, 25.0, 0, 14.9),
        # The portico: steps, platform, what the columns carry, the balustrade.
        mid(6.4, -6.1, 0, 0, .5), mid(6.4, -5.3, 0, .5, 1.1), mid(6.4, -4.5, 0, 1.1, 1.6),
        mid(6.0, -3.7, 0, 11.4, 13.1), mid(6.3, -4.0, 0, 13.1, 13.4), mid(5.9, -3.0, 0, 13.4, 15.2),
        # The tower.
        mid(3.15, t - 3.15, t + 3.15, 15.2, 19.0), mid(2.95, t - 2.95, t + 2.95, 19.0, 28.0),
        mid(3.2, t - 3.2, t + 3.2, 28.0, 28.6),
    ]
    p += [part(s.circle(m + a, f - 3.0, .6, 18), 1.6, 11.4) for a in (-5.2, -1.75, 1.75, 5.2)]
    for r, z0, z1 in ((2.85, 28.6, 31.3), (3.0, 31.3, 31.7), (2.4, 31.7, 39.0), (2.95, 39.0, 40.8)):
        p.append(part(s.circle(m, f + t, r, 32), z0, z1))
    p += [part(s.circle(m + 2.35 * cos(radians(k)), f + t + 2.35 * sin(radians(k)), .3, 10), 31.7, 39.0) for k in range(15, 375, 30)]
    p.append(part(s.circle(m, f + t, 2.7, 32), 40.8, 42.2, 1.4, 'dome'))
    outline = [(-8.3, f), (m - 6.4, f), (m - 6.4, f - 6.1), (m + 6.4, f - 6.1), (m + 6.4, f), (12.0, f), (12.0, -6.0), (12.6, -6.0),
               (12.6, 19.5), (11.8, 19.5), (11.8, 25.0), (-8.6, 25.0), (-8.6, 19.5), (-9.1, 19.5), (-9.1, -6.0), (-8.3, -6.0)]
    mark = ['....###....',
            '....#.#....',
            '....#.#....',
            '...#####...',
            '...#.#.#...',
            '...#...#...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 208, 'g': mark}

"""Crescent Arts Centre, 2-4 University Road, Belfast: a banded stone school house on the corner of Lower Crescent, with a hipped
roof, a bay in the middle of its west front, a lower wing with a cut corner to the north and a rendered extension behind.

Outline: OpenStreetMap way 426131703 gives the place and the west front's line, but it is longer and wider than the roofs in four
dated aerials (35 m against 30 m, 13 m against 11.3 m); the aerials were followed. No open laser survey was found.
Heights are solved from three photographs together (west front, south-west corner, north-west corner), to
about 1 m: eaves 12.7 m and ridge 17.2 m over the street, wing 12 and 15.4 m, roof block behind the ridge 17.1 m,
extension 13.2 m, its tower 15.8 m, small north block 5.3 m at the eaves. A plaque and passers-by in the photographs fit
this scale. Estimated: the back of the extension and the joins of its flat roofs, seen only from above. Possible dormers
on the north slope, in shadow in every aerial, are left out, as are chimneys.
`along` runs east with Lower Crescent (bearing 77), `out` runs south towards it.
"""
import math


def draw(h):
    s, p = h.site(77, 54.5878, -5.9352), h.part

    def facet(a, b, top, low, high):      # a three-cornered roof slope: level edge a-b, rising to the point `top`
        q = s.slope([a, b], [top, (top[0] + b[0] - a[0], top[1] + b[1] - a[1])], low, high)
        q[0] = [s.ring([a, b, top])]
        return q

    bay = [(-5.8 - 1.6 * math.cos(math.pi * i / 8), -0.35 + 2.3 * math.sin(math.pi * i / 8)) for i in range(-4, 5)]
    wing = [(-0.6, -6), (-0.6, -15.9), (1.1, -17.7), (6.8, -17.7), (6.8, -6)]
    parts = [
        p(s.box(-5.8, 24.2, -6, 5.3), 0, 17.2, 4.5, 'hipped'),                 # main range
        p(s.box(5.1, 9.5, -4, 5.3), 12.7, 17.1, 4.4, 'hipped'),                # steep roof over its middle
        *[p(s.box(a - 1.1, a + 1.1, 1, 5.1), 12.7, 16.1, 1.5, 'gabled') for a in (11.2, 15, 19)],      # dormers
        p(s.ring(bay), 0, 8), p(s.ring(bay), 8, 8.9, 0.9, 'cone'),
        p(s.ring(wing), 0, 12),
        s.slope([(-0.6, -6), (-0.6, -15.9)], [(4, -2.6), (4, -14.5)], 12, 15.4),
        facet((-0.6, -15.9), (1.1, -17.7), (4, -14.5), 12, 15.4),
        facet((1.1, -17.7), (6.8, -17.7), (4, -14.5), 12, 15.4),
        facet((6.8, -17.7), (6.8, -14.5), (4, -14.5), 12, 15.4),
        p(s.box(4, 7, -14.5, -3), 12, 15.4),
        p(s.box(7, 12.2, -13.6, -2), 0, 17.1),
        p(s.ring([(10.5, -20.3), (24.2, -20.3), (24.2, -6), (12.2, -6), (12.2, -13.6), (10.5, -13.6)]), 0, 13.2),       # extension
        p(s.box(24.2, 28.5, -20.3, -14.5), 0, 15.8),
        p(s.box(1.4, 10.5, -20.8, -17.7), 0, 6.9, 1.6, 'hipped'),              # small north block
        p(s.box(6.8, 10.5, -17.7, -13.6), 0, 5.3),
        p(s.box(-5, -0.6, -8.9, -6), 0, 4.9, 1.3, 'hipped'),                   # entrance porch
    ]
    return {'o': [s.ring([(24.2, 5.3), (-5.8, 5.3), (-5.8, 1.95), *reversed(bay[1:-1]), (-5.8, -2.65), (-5.8, -6), (-5, -6), (-5, -8.9), (-0.6, -8.9), (-0.6, -15.9), (1.1, -17.7),
                          (1.4, -17.7), (1.4, -20.8), (10.5, -20.8), (10.5, -20.3), (28.5, -20.3), (28.5, -14.5), (24.2, -14.5)])],
            'p': parts, 'v': 62,
            'g': ['......#....',
                  '.....###...',
                  '.#######...',
                  '###########',
                  '#.##.#.#.##',
                  '####.#.#.##',
                  '#.##.###.##',
                  '####.#.#.##',
                  '######.####',
                  '#.#..#.#.##',
                  '###..#.#.##']}

"""Museo Artequin, Vina del Mar: a concrete oval with a timber-clad prow, in the Quinta Vergara park.

Opened in September 2008; no source read names its architect. The outline is OpenStreetMap's, the inner roof lines are Esri's
aerial picture moved about 3 m south-west and 6 m north-west to fit it (the two disagree by that much here, so the
place on the map may be off by as much). The prow, the oval behind it and the low cafe wing come from four photographs.
No height is published: 6.4 m for the timber, 7.2 m for the oval and about 4 m for the low wings are scaled from people
beside them, good to about 1 m. The back, among trees, is an estimate.

`along` runs north-east to the prow, `out` south-east to the terrace.
"""
import math


def draw(h):
    s = h.site(35, -33.030361, -71.550069)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    # The prow: a concrete foot, then timber standing a little proud of it.
    prow = [(17.3, 0.0), (15.0, -2.1), (10.6, -4.6), (7.8, -6.1), (5.0, -3.0), (10.2, 3.0), (12.8, 3.6)]
    flat(s.ring([(16.9, 0.0), (14.8, -1.8), (10.5, -4.3), (7.8, -5.8), (5.0, -3.0), (10.2, 2.8), (12.7, 3.3)]), 1.3)
    flat(s.ring(prow), 6.4, 1.3)
    # The oval: concrete wall, roof sunk inside it.
    def oval(ra, ro, n=32):
        return s.ring([(1.6 + ra * math.cos(2 * math.pi * i / n), 0.4 + ro * math.sin(2 * math.pi * i / n)) for i in range(n)])
    flat(oval(9.3, 6.0), 6.7)
    p.append([[oval(9.3, 6.0), oval(8.8, 5.5)[::-1]], 6.7, 7.2, 0, '', None, 0])
    # The glazed hall between, with its canopy to the terrace.
    flat(s.ring([(-13.3, -5.0), (-4.8, -5.4), (-4.5, 5.2), (-12.5, 4.6)]), 4.2)
    flat(s.ring([(-9.5, 4.0), (-4.0, 4.8), (-3.4, 7.6), (-9.0, 6.6)]), 3.6, 3.3)
    # The raised room, its concrete end wall, and the low wing that curves away past it.
    flat(s.ring([(-22.7, -4.6), (-18.5, -6.2), (-13.3, -5.7), (-12.8, 1.8), (-19.5, 3.4)]), 5.6)
    flat(s.box(-13.5, -13.0, -6.2, 4.2), 6.1)
    flat(s.ring([(-29.9, 4.8), (-29.5, 2.5), (-27.3, 0.4), (-22.0, -3.2), (-13.0, 0.5), (-12.5, 4.8), (-18.3, 5.5), (-19.8, 6.9)]), 4.0)
    outline = [(0.8, -6.6), (4.0, -6.5), (7.8, -6.1), (10.6, -4.6), (15.0, -2.1), (17.3, 0.1), (12.8, 3.6), (10.8, 2.0), (7.6, 4.1),
               (6.2, 6.0), (1.8, 7.0), (-2.5, 6.9), (-6.6, 6.2), (-12.5, 4.8), (-18.3, 5.5), (-19.8, 6.9), (-29.9, 4.8), (-29.5, 2.5),
               (-27.3, 0.4), (-23.2, -2.5), (-24.6, -4.7), (-18.5, -6.3), (-13.3, -5.7), (-8.6, -5.4), (-4.8, -6.6)]
    mark = ['...#####...',
            '.#########.',
            '###########',
            '###########',
            '#..#.######',
            '#..#.#....#',
            '####.######',
            '###########',
            '.#########.']
    # Seen from the park, on the prow.
    return {'o': [s.ring(outline)], 'p': p, 'v': 222, 'g': mark}

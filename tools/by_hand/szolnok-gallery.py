"""Szolnok Gallery, Templom ut 2, Szolnok: a former synagogue between the main street and the Tisza footbridge.

Sources: the OpenStreetMap outline (it agrees with the aerial within a metre), the Esri aerial, photographs of the
entrance front (szallas.hu), the river side and the rounded east end (gotravel.hu, bagyinszki.eu) and open 360-degree
street photographs of August 2025 (Panoramax). No open height survey covers Hungary, so every height was solved from three
photographs and one street panorama together, on the mapped plan: main eaves 12.6 m, gables about 16.5 m, corner turret
walls 9.3 m and roof tips 12.5 m, drum cornice 20.9 m, foot of the lantern 26.3 m. They should be right to about a metre.
Estimated: the low main roofs (2 m), the links to the turrets, and the north side, which stands behind trees and is drawn
as the south side mirrored. Pinnacles, the small gables round the drum, the finial, chimney and windows are left out.
Heights count from the ground at the entrance; the car street on the east lies about a metre lower.

`along` runs from the entrance front to the rounded east end (bearing 97.4), `out` towards the river side in the south.
"""
import math


def draw(h):
    s = h.site(97.4, 47.171747, 20.192528)
    C = 0.95          # the axis of the building

    def m(o):         # the same distance on the north side
        return 2 * C - o

    def octa(a, o, apothem):
        r = apothem / math.cos(math.pi / 8)
        return s.ring([(a + r * math.cos(math.pi / 8 + k * math.pi / 4), o + r * math.sin(math.pi / 8 + k * math.pi / 4)) for k in range(8)])

    p = []
    # the hall
    p.append(h.part(s.box(-14.7, 9.7, m(10.6), 10.6), 0, 14.6, 2.0, 'hipped'))
    # the east end: five faces, as high as the hall
    east = [(9.7, 7.4), (13.8, 5.7), (17.6, 3.1), (17.6, m(3.1)), (13.8, m(5.7)), (9.7, m(7.4))]
    p.append(h.part(s.ring([(0, 7.4)] + east + [(0, m(7.4))]), 0, 14.4, 1.8, 'hipped'))
    # the gabled middles of the entrance front and of the two long sides, between buttresses
    p.append(h.part(s.box(-15.4, -12.2, m(6.0), 6.0), 0, 16.7, 4.1, 'gabled'))
    p[-1][6] = 1          # the gable faces the street
    for side in (1, -1):
        def o(v):
            return v if side == 1 else m(v)
        p.append(h.part(s.box(-4.6, 4.0, *sorted((o(5.0), o(11.2)))), 0, 16.4, 3.8, 'gabled'))
        p[-1][6] = 1
        for a in (-5.2, 4.2):
            p.append(h.part(s.box(a - .9, a + .9, *sorted((o(9.5), o(11.5)))), 0, 13.0))
        p.append(h.part(s.box(-16.0, -14.2, *sorted((o(5.2), o(7.0)))), 0, 13.0))
        # the stair turret at the east corner and the low link behind it
        p.append(h.part(s.ring([(9.5, o(6.5)), (13.6, o(5.6)), (13.6, o(10.4)), (9.5, o(10.4))]), 0, 9.0))
        p.append(h.part(octa(13.8, o(9.7), 2.15), 0, 9.3))
        p.append(h.part(octa(13.8, o(9.7), 1.85), 9.3, 12.5, 3.2, 'pyramidal'))
    # the eight-sided drum and dome with its lantern
    p.append(h.part(octa(-.2, C, 4.9), 12.6, 20.9))
    p.append(h.part(octa(-.2, C, 4.35), 20.9, 26.3, 4.6, 'dome'))
    p.append(h.part(octa(-.2, C, .85), 25.6, 28.0, 1.1, 'pyramidal'))

    outline = [(-14.7, m(10.6)), (11.6, m(10.6)), (12.9, m(11.8)), (14.7, m(11.8)), (15.9, m(10.6)), (15.9, m(8.8)), (13.8, m(7.6)),
               (13.8, m(5.7)), (17.6, m(3.1)), (17.6, 3.1), (13.8, 5.7), (13.8, 7.6), (15.9, 8.8), (15.9, 10.6), (14.7, 11.8),
               (12.9, 11.8), (11.6, 10.6), (-14.7, 10.6)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 25,
        'g': ['.....#.....',
              '....###....',
              '...#####...',
              '...#.#.#...',
              '...#####...',
              '#...###...#',
              '####.#.####',
              '###.....###',
              '#.##.#.##.#',
              '####...####',
              '####.#.####'],
    }

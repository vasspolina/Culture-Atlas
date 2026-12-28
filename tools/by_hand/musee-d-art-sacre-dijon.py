"""Musee d'Art sacre, 15 rue Sainte-Anne, Dijon: the church of Sainte-Anne, once the Bernardine convent's chapel; plans by
Louis Trestournel of the Oratory, begun 1699, blessed 1710; the museum since 1979 or 1980 (sources differ).

A round church in a square shell: a drum with paired windows under a green copper dome that sweeps up into a thin spire;
a stone front with canted corners, a balustrade, and a pedimented porch of columns; a small belfry at the back.

Sources: photographs from the garden across the street (trek.zone, whichmuseum.com) and from the convent garden behind
(artsupp.com); OpenStreetMap; IGN aerial and LiDAR HD. Measured: outline; dome 19 m across, its spire about 40 m (the gilt
ball and cross above it, to 42.4 m, are left out); drum to 24 m; front 14 m, its balustrade 15; belfry 19.8; roofs. The map's circle for the
dome is about 5 m off, so the dome is placed from the lidar. Estimated: the porch, from the photographs.
Left out: the urns, and the barracks, houses and museum of Burgundian life beside it.

Frame: h.site(216.3) at 47.31775, 5.03807: `along` runs south-west with the front, `out` north-west to the street, in metres.
"""


def draw(h):
    s = h.site(216.3, 47.31775, 5.03807)
    P, x, r = h.part, s.box, s.ring

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (216.3 + way) % 360
        return q
    front = [(-12.5, 8.6), (6.2, 8.6), (6.4, 16.6), (3.7, 18.9), (2.1, 17.2), (1.3, 18), (-7, 18), (-8.5, 17), (-9.9, 18.9), (-12.5, 16.4)]
    ped = P(x(-7.6, 1.8, 17.6, 19), 10.3, 12, 1.7, 'gabled')
    ped[6] = 1
    c, o = -2.1, .1
    p = [
        P(x(-16.9, 12.6, -7, 8.6), 0, 15, 2.6, 'hipped'),
        P(r(front), 0, 14),
        P(r([(-12.5, 15.4), (-9.9, 17.9), (-8.5, 16), (2.1, 16), (3.7, 17.9), (6.3, 15.6), (6.4, 16.6), (3.7, 18.9), (2.1, 17.2), (1.3, 18), (-7, 18), (-8.5, 17), (-9.9, 18.9), (-12.5, 16.4)]), 14, 15),
        # the porch
        P(x(-7.6, 1.8, 17.6, 19), 9.4, 10.3),
        ped,
        *[P(s.circle(a, 18.5, .4, 12), 0, 9.4) for a in (-6.9, -5.4, -.4, 1.1)],
        P(x(-7.6, 1.8, 18, 19.6), 0, .5),
        # choir, belfry and low side building behind
        P(r([(-9, -17), (6.4, -16.6), (6.3, -12.2), (10.2, -7), (-9, -7)]), 0, 13),
        P(x(-9, 6.3, -16.8, -7), 13, 15, 2, 'hipped'),
        P(x(-3.3, .6, -19, -15), 0, 19.8, 2, 'pyramidal'),
        lean(x(-17, -9, -17.2, -9.6), 0, 7.8, 3, 90),
        # wing towards the barracks
        P(x(12.6, 24.2, -5, 7.4), 0, 13, 4.6, 'gabled'),
        # drum, dome, spire
        P(s.circle(c, o, 9.6), 14, 24),
        P(s.circle(c, o, 9.9), 23.3, 24),
        P(s.circle(c, o, 9.4), 24, 32.2, 8.2, 'dome'),
        P(s.circle(c, o, 2.7, 24), 31, 33),
        P(s.circle(c, o, 1.8, 24), 33, 34.6),
        P(s.circle(c, o, 1.2, 20), 34.6, 36.4),
        P(s.circle(c, o, .8, 16), 36.4, 40, 3.6, 'cone'),
    ]
    return {'o': [r([(-17, -17.2), (-3.3, -17), (-3.3, -19), (.6, -19), (.6, -16.7), (6.4, -16.6), (6.3, -12.2), (10.2, -7), (12.6, -7), (12.6, -5), (24.2, -5), (24.2, 7.4),
                    (12.6, 7.4), (12.6, 8.6), (6.2, 8.6), (6.4, 16.6), (3.7, 18.9), (1.8, 19.6), (-7.6, 19.6), (-9.9, 18.9), (-12.5, 16.4), (-12.5, 8.6), (-16.9, 8.6)])],
            'p': p, 'v': 126, 'g': [
        '.....#.....',
        '.....#.....',
        '....###....',
        '..#######..',
        '.#########.',
        '..#.#.#.#..',
        '###########',
        '.#########.',
        '.##.#.#.##.',
        '.##.#.#.##.',
        '.##.#.#.##.']}

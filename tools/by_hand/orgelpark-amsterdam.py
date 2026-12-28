"""Orgelpark, Gerard Brandtstraat 26, Amsterdam: the former Parkkerk, beside an entrance to the Vondelpark.

A brick church by E.A.C. Roest, taken into use on Christmas Day 1918; church use ended in 1994, Stadsherstel took it over
in 1995 and the Orgelpark Foundation was founded in 2003 (orgelpark.nl, "About the building"). A tall slate pyramid
carries an eight-sided lantern and a thin spire; a gabled arm stands in the middle of the street front and of both sides,
with lower square blocks in the corners. The house at the north end of the front is part of the same building.

Measured: the outline (BAG building 0363100012082170) and all heights, from the 3DBAG roof faces (2023) and the 0.5 m
AHN surface model: ridges of the arms 18.6 m, foot of the lantern about 24 m, its top 32.7 m, highest point of the spire
45.7 m. Heights are above the street in front (NAP +0.3 m); the ground behind lies about 1 m lower.
Estimated: the radius of the spire's foot, and the lantern drawn as one plain eight-sided drum.
Seen: street photographs of the front from north, north-east and east (Panoramax, 2023), the museum's own pictures of the
front and of the church under construction, the 2024-26 aerial (PDOK). The outside steps are left out, and
the roof is drawn across two small notches in the back wall.

Frame: h.site(158.3, 52.35981, 4.86836): `along` runs south-south-east along the street front, `out` away from the
street. The front wall is at out -5.
"""

LAT, LON, B = 52.35981, 4.86836, 158.3
MAIN = [(-18.1, -5.0), (8.1, -4.4), (8.0, 1.4), (8.6, 1.4), (8.4, 16.2), (8.2, 20.2), (1.6, 20.2), (1.6, 18.1), (-2.1, 18.1),
        (-2.1, 20.1), (-9.4, 20.1), (-9.4, 18.1), (-13.1, 18.0), (-13.1, 20.1), (-19.3, 20.0), (-19.4, 15.5), (-19.2, 1.2),
        (-18.1, 1.1)]
OUTLINE = [(-18.1, -5.0), (-12.8, -4.9), (-12.8, -5.4), (2.3, -5.1), (2.3, -4.5), (8.1, -4.4), (8.0, 1.4), (8.6, 1.4),
           (8.4, 16.2), (11.7, 16.2), (11.7, 20.2), (1.6, 20.2), (1.6, 18.1), (-2.1, 18.1), (-2.1, 20.1), (-9.4, 20.1),
           (-9.4, 18.1), (-13.1, 18.0), (-13.1, 20.1), (-24.5, 20.0), (-24.4, 15.3), (-19.4, 15.5), (-19.2, 1.2), (-24.2, 1.0),
           (-24.0, -6.1), (-18.1, -6.0)]


def draw(h):
    s = h.site(B, LAT, LON)

    def P(ring, base, top, roof=0, shape='', fall=None):
        return [[s.ring(ring)], base, top, roof, shape, None if fall is None else round((B + fall) % 360), 0]

    def box(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    return {
        'o': [s.ring(OUTLINE)],
        'p': [
            P(MAIN, 0, 10.9),                                                  # walls
            P(box(-19.3, 8.3, -4.0, 20.1), 10.9, 27.6, 16.7, 'pyramidal'),     # the great roof, up to the lantern
            P(box(-12.8, 2.3, -5.3, 6.0), 0, 18.6, 4.4, 'gabled', 0),          # street arm (falls to both sides)
            P(box(-19.3, -6.0, 1.3, 15.4), 0, 18.6, 4.1, 'gabled', 90),        # north arm
            P(box(-5.0, 8.6, 1.4, 16.2), 0, 18.6, 4.1, 'gabled', 90),          # south arm, to the park
            P(s8(-5.5, 8.6, 2.6), 22.5, 32.7),                                 # lantern
            P(s8(-5.5, 8.6, 1.9), 32.7, 45.7, 13.0, 'cone'),                   # spire
            P(box(-24.2, -18.1, -6.0, 1.0), 0, 13.9, 3.8, 'gabled', 90),       # house at the north end
            P(box(-22.0, -18.2, -6.1, -2.4), 0, 13.6, 1.8, 'gabled', 0),       # its street gable
            P(box(-24.4, -19.3, 15.4, 20.0), 0, 6.9),                          # low corner room, north
            P(box(8.3, 11.7, 16.2, 20.2), 0, 6.2, 3.0, 'skillion', 0),         # low corner room, south
        ],
        'v': 248,
        'g': [
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '.####.####.',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '#####.#####',
        ],
    }


def s8(a, o, r):
    from math import cos, sin, pi
    return [(a + r * cos(pi / 8 + pi * i / 4), o + r * sin(pi / 8 + pi * i / 4)) for i in range(8)]

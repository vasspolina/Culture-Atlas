"""M HKA, Museum van Hedendaagse Kunst Antwerpen, Leuvenstraat 32, Antwerp.

A grain silo and warehouse of 1926 (old name Pakhuis La Nationale, listed heritage, OnroerendErfgoed 6354),
bought by the Flemish Community in 1985 and opened as the museum on 20 June 1987, later extended to the south
with a white block and the plastered drum on the corner that carries the giant letters of the museum's name.

Sources: the OpenStreetMap outline (way 47359481, tagged with the museum's name and address), Esri aerial
imagery of the block, and Wikimedia Commons photographs of the Leuvenstraat side from the south-east (the drum,
the white block, the three-bay silo front with its tall arches and curved attic, the lower wings to the north)
and a close view of the silo front. No published heights were found: every height is estimated from the
photographs by counting storeys (silo front six storeys, about 22 m; drum about 14 m; white block about 16 m;
the grey silo core behind the front rising about 4 m above it; the north wings three storeys, 11 to 14 m;
the south-west wing about 12 m). The plan is the mapped outline, which matches the aerial view.

Frame: origin at the outline's corner where the drum meets the Leuvenstraat front; `along` runs north-north-west
up Leuvenstraat (bearing 355.5), `out` runs east, toward the street, so the building lies at negative `out`.
"""
import math


def draw(h):
    s = h.site(355.5, 51.2110939, 4.3900778)
    P = h.part

    def ring(pts):
        return s.ring(pts)

    parts = []
    # the drum on the corner
    parts.append(P(s.circle(-8.4, -7.9, 8.0), 0, 14))
    # white block between the drum and the silo front, reaching back to the south-west street
    arc = [(-8.4 + 8.0 * math.cos(math.radians(d)), -7.9 + 8.0 * math.sin(math.radians(d)))
           for d in range(4, -53, -8)]
    parts.append(P(ring([(0, 0), (16, 0.3), (16, -24), (4.2, -32.3), (2.0, -29.7), (1.3, -30.4),
                         (-8.6, -19.6)] + list(reversed(arc))), 0, 16))
    # the 1926 silo front on Leuvenstraat, with its curved attic in the middle
    parts.append(P(ring([(16, 0.3), (37.6, 0.7), (37.6, -4), (16, -4)]), 0, 22))
    parts.append(P(ring([(23, 0.5), (30.6, 0.6), (30.6, -2.5), (23, -2.5)]), 22, 23.5, 1.5, 'round'))
    # the taller silo core behind it, with plant on the roof
    parts.append(P(ring([(16, -4), (40, -4), (40, -24), (16, -24)]), 0, 26))
    parts.append(P(ring([(22, -8), (31, -8), (31, -16), (22, -16)]), 26, 29))
    # the south-west wing toward the back street
    parts.append(P(ring([(16, -24), (40, -24), (40.1, -27), (52.3, -41.7), (42.7, -49.4), (37, -42.1),
                         (33.1, -37.2), (19.2, -49.9), (3.5, -32.9), (4.2, -32.3)]), 0, 12))
    # the wings north of the silo front, stepping down to the end of the block
    parts.append(P(ring([(37.6, 0.7), (57.6, 1.0), (57.7, -0.4), (60, -0.4), (60, -17.1), (40.1, -27),
                         (40, -24), (40, -4), (37.6, -4)]), 0, 14))
    parts.append(P(ring([(60, -0.4), (60.5, -0.4), (60.5, 1.0), (75.5, 1.2), (75.5, -22.4), (70.6, -26.5),
                         (61.9, -16.2), (60, -17.1)]), 0, 13))
    parts.append(P(ring([(75.5, 1.2), (75.6, -0.3), (95.2, 0), (96.4, -3.1), (82.2, -16.8),
                         (75.5, -22.4)]), 0, 11))

    outline = ring([(61.9, -16.2), (70.6, -26.5), (82.2, -16.8), (96.4, -3.1), (95.2, 0), (75.6, -0.3),
                    (75.5, 1.2), (60.5, 1.0), (60.5, -0.4), (57.7, -0.4), (57.6, 1.0), (37.6, 0.7), (0, 0),
                    (0.1, -7.3)] + [(-8.4 + 8.0 * math.cos(math.radians(d)), -7.9 + 8.0 * math.sin(math.radians(d)))
                                    for d in range(4, 309, 12)] + [(-3.6, -14.0)] +
                   [(-8.6, -19.6), (1.3, -30.4), (2.0, -29.7), (4.2, -32.3), (3.5, -32.9), (19.2, -49.9),
                    (33.1, -37.2), (37.0, -42.1), (42.7, -49.4), (52.3, -41.7), (40.1, -27.0)])

    return {
        'o': [outline],
        'p': parts,
        'v': 300,
        'g': [
            '.......####',
            '......#####',
            '......#####',
            '.###..#.#.#',
            '#####.#.#.#',
            '###########',
            '###########',
            '#####.##.##',
            '###########',
            '#####.##.##',
            '#####.##.##',
        ],
    }

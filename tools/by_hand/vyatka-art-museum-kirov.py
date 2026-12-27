"""Vyatka Art Museum (named after the Vasnetsov brothers), Kirov: the main building at the corner of ulitsa Vladimirskaya
(formerly Karl Marx Street) and Spasskaya ulitsa.

A stone-clad block, built for the museum and opened at the start of the 1990s (sources give 1991 and 1992). Two blind
wings, their upper walls hanging out over the ground floor, meet at an open corner; in the corner stands a quarter-round
porch on four tall columns, and over it the high hall shows a slanting front with a half-round window. Rows of
round-topped skylights cover the roof.

Measured: the plan, from OpenStreetMap (way 149093005); the high hall, its cut corner and each skylight, from the
satellite picture. Estimated: the heights, from the one photograph of the corner, scaled by the doors and by the mapped
size of the porch: wings 14 m, porch 15 m, hall 17.8 m; the lower roof at the back, 13 m, is a guess.
Seen: the entrance corner, from the south-west, and from above. The north and east sides are not seen. The museum's older
house, the Repin mansion, and its exhibition hall are separate buildings and are not drawn.

`along` runs east, `out` runs south, to Spasskaya ulitsa.
"""

import math


def draw(h):
    s = h.site(90, 58.60223, 49.66965)
    part, box, ring = h.part, s.box, s.ring
    ca, co = -48.5, 6.0             # the middle of the quarter-round porch
    west = [(-68.3, -23.4), (-58, -23.6), (-58, 6.6), (-67.6, 6.8)]
    south = [(-48.3, 9.5), (-18.4, 9.5), (-17.9, 23.5), (-48.3, 24.3)]
    p = [
        # The wings: the ground floor, set back under the upper walls, and the upper walls.
        part(ring([(-67.2, -23.4), (-58, -23.6), (-58, 5.6), (-66.6, 5.8)]), 0, 4.7),
        part(ring(west), 4.7, 14),
        part(ring([(-47.3, 9.5), (-19.2, 9.5), (-18.8, 22.5), (-47.3, 23.2)]), 0, 4.7),
        part(ring(south), 4.7, 14),
        # The rest of the block, behind the wings.
        part(ring([(-58, -23.6), (-19.8, -24.7), (-18.4, 9.5), (-48.3, 9.5), (-58, 4)]), 0, 13),
        # The ledge under the wings' parapets.
        part(ring([(-68.6, -23.4), (-58, -23.6), (-58, 6.9), (-67.9, 7.1)]), 11.2, 11.6),
        part(ring([(-48.6, 9.5), (-18.2, 9.5), (-17.6, 23.8), (-48.6, 24.6)]), 11.2, 11.6),
        # The high hall, with its cut corner over the porch, and the raised middle of that front.
        part(ring([(-57.1, -7.8), (-37.6, -7.8), (-37.6, 10.7), (-51.1, 10.7), (-57.1, 5.2)]), 0, 16.6),
        part(ring([(-56.3, 6.3), (-52.2, 10), (-50.6, 8.2), (-54.7, 4.5)]), 0, 17.8),
        # The porch: its deep curved band, and the steps.
        part(s.ring([(ca, co)] + [s.of(q) for q in s.arc(ca, co, 0, 10.4, 90, 180, 14)[:15]]), 12, 15),
    ]
    for r, z in ((14.6, .4), (14, .8), (13.4, 1.2)):
        p.append(part(s.ring([(ca, co)] + [s.of(q) for q in s.arc(ca, co, 0, r, 90, 180, 14)[:15]]), 0, z))
    for d in (99, 123, 147, 171):
        t = math.radians(d)
        p.append(part(s.circle(ca + 9.6 * math.cos(t), co + 9.6 * math.sin(t), .6, 14), 1.2, 12))
    # The skylights with round tops: (along from, to, out from, to, foot).
    for a0, a1, o0, o1, z in (
            (-67.1, -63.6, -22.6, -6.8, 14), (-67.1, -63.6, -6, 5.2, 14),
            (-61.2, -58.1, -22.6, -6.8, 14), (-61.2, -58.1, -6, 5.2, 14),
            (-47.8, -37.4, 12.2, 16.2, 14), (-36.6, -20, 12.2, 16.2, 14),
            (-47.8, -37.4, 17.7, 22, 14), (-36.6, -20, 17.7, 22, 14),
            (-25.6, -21.9, -23.6, -7.3, 13), (-25.6, -21.9, -6.3, 5.2, 13),
            (-55.6, -51.6, -12.3, -8.3, 13), (-49.6, -45.6, -12.3, -8.3, 13), (-43.9, -39.1, -12.3, -8.3, 13),
            (-37.4, -33.4, -11.8, -7.5, 13), (-37.4, -33.4, -6.3, -1.8, 13), (-37.4, -33.4, -1.1, 3.7, 13),
            (-37.4, -33.4, 4.2, 9.4, 13), (-32.1, -28.6, -5.8, 7.2, 13), (-49.4, -46.1, -3.3, 3.7, 16.6)):
        p.append(part(box(a0, a1, o0, o1), z, z + 1.3, 1, 'round'))
    outline = ring([(-68.3, -23.4), (-19.8, -24.7), (-17.9, 23.5), (-48.3, 24.3), (-48.6, 16.4), (-53.1, 15.4),
                    (-56, 13.4), (-58.1, 10.5), (-58.2, 6.6), (-67.6, 6.8)])
    # The entrance corner: the half-round window over the curved band, the four columns, the wings on either side.
    mark = ['....###....',
            '...##.##...',
            '...#...#...',
            '###########',
            '#.#######.#',
            '#.........#',
            '#..#.#.#.##',
            '##.#.#.#.##',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [outline], 'p': p, 'v': 45, 'g': mark}

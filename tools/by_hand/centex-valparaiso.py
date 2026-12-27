"""Centex, Valparaiso: the culture ministry's building on Plaza Sotomayor, the old post office, white with bands of windows and a stair tower.

Sources disagree on its date (1936 or 1942), so none is given as sure. Centex has the ground floor and the floor under it; the
whole building belongs to the ministry that runs it, so the whole is drawn. The front line and outer corners are
OpenStreetMap's (its two ways round here overlap at the back); the light court and the slot in the west side are read off
Esri's aerial picture, corrected for its lean, good to about 2 m. The two street fronts come from two photographs and a drone picture of the plaza.
No height is published: 19.5 m for the wings, 25 m for the stair tower and 23 m for the blank block beside it are scaled
from the photographs, good to about 2 m. The back, seen only from above, is an estimate.

`along` runs north-east on the plaza front, `out` south-east into the block.
"""
import math


def draw(h):
    s = h.site(52, -33.039181, -71.628891)
    p = []

    def flat(ring, top, base=0):
        p.append(h.part(ring, base, top))

    def bend(d):
        # The round west corner, d metres outside the wall: from the west side to the plaza front.
        cx, cy, r = 0.6, -12.3, 5.0 + d
        a0, a1 = math.radians(194), math.radians(270)
        return [(cx + r * math.cos(a0 + (a1 - a0) * i / 7), cy + r * math.sin(a0 + (a1 - a0) * i / 7)) for i in range(8)]

    west = lambda o: -4.4 - (o + 13.5) * 0.25     # the west side leans off square
    ground = [(west(4), 4)] + bend(-0.4) + [(25.6, -16.9), (26.4, 15.4), (-5.8, 27.2), (-8.7, 14), (-2.5, 13), (-2.5, 4)]
    body = [(west(4), 4)] + bend(0) + [(25.6, -17.3), (26.6, 15.4), (-5.8, 27.5), (-8.9, 14), (-2.5, 13), (-2.5, 4)]
    flat(s.ring(ground), 4.5)
    court = s.box(4.5, 14, -9.5, -0.5)
    p.append([[s.ring(body), court[::-1]], 4.5, 19.5, 0, '', None, 0])
    # The white bands between the four rows of windows, on the plaza and round the corner.
    for z0, z1 in ((4.3, 6.3), (8.2, 10.0), (11.8, 13.6), (15.4, 17.0), (18.7, 19.9)):
        flat(s.ring([(west(3) - 0.4, 3)] + bend(0.4) + [(19, -17.7), (19, -17.2)] + bend(-0.1)[::-1] + [(west(3) + 0.1, 3)]), z1, z0)
    # The stair tower, its tall window between two piers, and the blank block with portholes beside it.
    flat(s.box(19, 23.2, -17.6, -12.5), 25.0)
    flat(s.box(19, 19.9, -18.4, -17.6), 25.0, 4.5)
    flat(s.box(22.3, 23.2, -18.4, -17.6), 25.0, 4.5)
    flat(s.box(19, 23.2, -18.4, -17.6), 25.0, 23.8)
    flat(s.box(19, 23.2, -18.4, -17.6), 6.8, 4.5)
    flat(s.box(23.2, 27.2, -17.5, -10.0), 23.0)
    # The hut on the roof over the north-east side.
    flat(s.box(21.5, 25.5, 6, 9.5), 21.3, 19.5)
    mark = ['.##........',
            '.##........',
            '###........',
            '#.#########',
            '#.#........',
            '#.#########',
            '#.#........',
            '#.#########',
            '#.#........',
            '###########',
            '#.##.##.##.']
    # Seen from the north, across the corner of the plaza.
    return {'o': [s.ring(body)], 'p': p, 'v': 175, 'g': mark}

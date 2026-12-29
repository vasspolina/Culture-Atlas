"""Palazzo Silva, Piazza Chiossi 12, Domodossola: a three-storey Renaissance palace, an L with one long front on the square, a many-sided stair tower
in the inner corner of its court and a steep roof of stone slabs.

Plan: the region's building volumes (from the land register), set against its aerials of 2018 and 2024; OpenStreetMap's outline is about 1.5 m too far
south-east. Eaves, 12.8 m above the square: from two photographs, each through a camera fitted to that plan (they give 12.5 and 13.1). The region's
lidar mean of 8 m for this volume cannot be right: the three storeys in the photographs do not fit in it.
Ridge about 18.3 m: from one photograph, good to about 1 m. Ridge lines and hips read off the aerials, stair tower's height from photographs of the court.
Not drawn: the open loggia under the eaves on the court, chimneys, the tiled house joined to the back, which is another building.

`along` runs north-east with the front, `out` south-east from the square to the court.
"""
import math


def draw(h):
    s = h.site(40, 46.11618, 8.29062)
    part = h.part

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, round(low + rise, 2), rise, 'skillion')
        q[5] = round((40 + math.degrees(math.atan2(o, a))) % 360, 1)
        return q
    E = 12.8
    walls = [(-13.2, -9), (7.1, -10.2), (7.7, 1), (.6, 1.9), (-5.1, 2.7), (-5.1, 5.7), (-13.2, 5.7)]
    A, B, C, D = (-14.3, -10), (8.1, -11.3), (8.8, 2), (-4.1, 3.4)          # edge of the eaves
    r1, r2 = (-7.6, -4.3), (2, -4.8)                                       # main ridge
    p = [part(s.ring(walls), 0, E),
         plane([A, B, r2, r1], E, 5.5, -.054, -1),
         plane([B, C, r2], E, 5.5, 1, -.05),
         plane([C, D, r1, r2], E, 5.5, .08, 1),
         plane([A, r1, (-9.2, -2.5), (-9.2, 5.7), (-14.3, 5.7)], E, 5.5, -1, 0),
         plane([D, (-4.1, 5.7), (-9.2, 5.7), (-9.2, -2.5), r1], E, 4.2, 1, 0)]
    p[4][2], p[4][3] = 18.3, 5.5
    p.append(part(s.ring([(.6, -1), (.6, 1.9), (-.9, 3.4), (-3, 3.6), (-4.4, 2.2), (-4.4, -1)]), 0, 16.2, 1.2, 'pyramidal'))
    return {'o': [s.ring([(-13.2, -9), (7.1, -10.2), (7.7, 1), (.6, 1.9), (-.9, 3.4), (-3, 3.6), (-5.1, 2.7), (-5.1, 5.7), (-13.2, 5.7)])],
            'p': p, 'v': 155,
            'g': ['...#####...',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '.#########.',
                  '.#.##.##.#.',
                  '.#########.',
                  '.#.##.##.#.',
                  '.#########.',
                  '.#.##.##.#.',
                  '.#########.']}

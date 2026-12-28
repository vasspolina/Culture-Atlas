"""Keramik-Museum Berlin, Schustehrusstrasse 13, Charlottenburg: a one-storey town house of 1712 (district walk no. 86, berlin.de) between tall tenements, with
a small pedimented bay over its door, and behind it the wings round a first court and the long single-storey hall on the second.

Measured: plan, Berlin's LoD2 ground plan, which agrees with the city's 2024 true orthophoto; heights, Berlin's laser surface model (DOM1), above a pavement
of about 35.9 m above the sea: front eaves 4.3 m, ridge 7.0, the east wing 5.5 rising to 9.2 at the neighbour's wall, west wing 6.8, cross wing 7.4,
rear hall 3.7 to 5.3. The LoD2 model puts the front ridge at 8.1 m; the laser points do not bear that out.
From photographs (Bing image search thumbnails): the front seen straight on and at an angle, the second court with the hall.
Worked out from the frontal photographs and the laser points: the bay, 3 m wide, cornice 5.9, top 7.4 m.
Estimated: the two eyebrow windows in the roof. The trees on the street hide part of the front in the aerial and the laser model.
Left out: the fence, the small dormer over the first court, chimneys.

Frame: h.site(85, 52.5172, 13.304): `along` runs east with the street, `out` south into the block; the front is on the `-out` side.
"""


def draw(h):
    B = 85
    s = h.site(B, 52.5172, 13.304)
    b = s.box

    def slope(ring, lo, hi, falls):
        """A roof that falls towards the bearing given."""
        q = h.part(ring, lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = falls
        return q

    def across(q):
        q[6] = 1
        return q

    NORTH, SOUTH, EAST, WEST = 355, 175, 85, 265
    P = [
        # house on the street
        h.part(b(-11.2, 7.7, -1.7, 6), 0, 4.3),
        slope(b(-11.2, 7.7, -1.7, 2), 4.3, 7, NORTH),
        slope(b(-11.2, 2.5, 2, 6), 4.3, 7, SOUTH),
        # bay over the door
        h.part(b(-.1, 2.9, -2.1, -1.6), 0, 5.9),
        slope(b(1.4, 3, -2.2, 1.6), 5.9, 7.4, EAST),
        slope(b(-.2, 1.4, -2.2, 1.6), 5.9, 7.4, WEST),
        h.part(b(-.1, 2.9, -1.7, .6), 4.3, 5.9),
        # eyebrow windows
        h.part(b(-3.6, -.9, -1, .4), 4.6, 5.9, .9, 'round'),
        h.part(b(3.7, 6.4, -1, .4), 4.6, 5.9, .9, 'round'),
        # east wing, its roof rising to the neighbour's wall
        h.part(b(2.45, 7.7, 2, 14.9), 0, 5.5),
        slope(b(2.45, 7.7, 2, 14.9), 5.5, 9.2, WEST),
        # west wing and cross wing
        h.part(b(-11.3, -6.7, 8.2, 14.8), 0, 6.8),
        h.part(b(-11.4, 7.6, 14.8, 18.4), 0, 7.4),
        h.part(b(-8.6, -3.1, 18.4, 20.1), 0, 7.1),
        # hall on the second court
        slope(b(1.9, 6.9, 18.4, 34.2), 3.7, 5.3, WEST),
        h.part(b(1.9, 6.9, 18.4, 34.2), 0, 3.7),
    ]
    for q in P[7:9]:
        across(q)
    o = s.ring([(-11.2, -1.7), (7.7, -1.7), (7.6, 18.4), (6.9, 18.4), (6.9, 34.2), (1.9, 34.2), (1.9, 18.4), (-3.1, 18.4), (-3.1, 20.1), (-8.6, 20.1),
                (-8.6, 18.4), (-11.4, 18.4), (-11.3, 8.2), (-6.7, 8.2), (-6.7, 14.8), (2.45, 14.8), (2.45, 6), (-11.2, 6)])
    return {
        'o': [o],
        'p': P,
        'v': 190,
        'g': ['...#.......',
              '..###......',
              '.##.#######',
              '###########',
              '###########',
              '#.###.#.#.#',
              '#.#.#.#.#.#',
              '###.#######'],
    }

"""Concordia, Langestraat 56, Enschede: a two-storey plastered street front of five bays with a hipped roof, a plain taller block behind it, and at the
back the white pointed wing over a glass ground floor, by DAFarchitecten (the architects' site credits it to them).

Plan: the Dutch building register (BAG, pand 0153100000274937). Heights: the national lidar (AHN) and the 3DBAG roof faces made from it, above the
street: front cornice 9.9 m, block behind 13.5, white wing 9.2 with its point at 11.9, low rear rooms 3.8, glass roof between them up to 5.6. A square-on
photograph of the front, scaled on its measured width, gives the cornice at 9.9 as well.
The low rooms' winding garden edge is simplified; trees hide its far end from the lidar.
Not drawn: Concordia's cinema and theatre at Oude Markt 15, a separate building.

`along` runs south-south-east (bearing 162) with the street front, `out` towards the street.
"""
import math

B = 162


def draw(h):
    s = h.site(B, 52.22015, 6.89585)
    p = []

    def wall(ring, top, base=0):
        p.append(h.part(s.ring(ring), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    # street front and its hipped roof, against the block behind
    wall([(-2.8, -.5), (11.4, -.5), (11.7, 3.4), (-2.8, 3.4)], 9.9)
    plane([(-2.8, 3.4), (1.3, -.5), (7.4, -.5), (11.7, 3.4)], 9.9, 13.4, 0, 1)
    plane([(-2.8, 3.4), (-2.8, -.5), (1.3, -.5)], 9.9, 13.4, -1, 0)
    plane([(11.7, 3.4), (7.4, -.5), (11.4, -.5)], 9.9, 13.4, 1, 0)
    wall([(-2.9, -13.4), (11, -13.4), (11.35, -.5), (-2.7, -.5)], 13.5)
    # white wing and its point
    wall([(-2.9, -13.4), (-3, -17.8), (-14.7, -26.4), (-15.2, -27.3), (-14.6, -28.1), (-5.1, -33.9), (1.3, -27.1), (5.1, -27.9), (5.5, -13.4)], 9.2)
    wall([(-11.1, -23.8), (-14.7, -26.4), (-15.2, -27.3), (-14.6, -28.1), (-12.6, -29.3), (-9.2, -26.2)], 11.9, 9.2)
    # low rear rooms and the glass roof
    low = [(-3.3, -31.7), (-1.9, -32.8), (-1.2, -31.3), (0, -31.1), (1.1, -31.9), (1.1, -33.8), (2.2, -35.6), (5, -35.6), (6.8, -37.1), (10.7, -36.9), (11, -13.4), (5.5, -13.4), (5.1, -27.9), (1.3, -27.1)]
    wall(low, 3.8)
    p.append(h.part(s.ring([(5.4, -18.7), (10.9, -18.7), (11, -13.4), (5.5, -13.4)]), 3.8, 5.6, 1.8, 'pyramidal'))
    o = [(-2.8, 3.4), (-3, -17.8), (-14.7, -26.4), (-15.2, -27.3), (-14.6, -28.1), (-5.1, -33.9)] + low[:10] + [(11, -13.4), (11.7, 3.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 92,
            'g': ['...#######.',
                  '..#########',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}

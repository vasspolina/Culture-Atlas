"""Lalique Museum, Gasthuisstraat 1, Doesburg: two houses side by side behind one white front, the right-hand one a storey taller, each with a tiled
roof running back from the street and hipped at the front.

Plan: the Dutch building register (BAG, pand 0221100000311851). Heights and roof slopes: the national lidar (AHN) and the 3DBAG roof faces made from
it, above the street at the front: tall house eaves 10 m, ridge 13.4; low house eaves 7.7, ridge 12.2; lean-to behind 6.4 falling to 3.8. Photographs
of the front agree on the two cornices and the hipped roofs.
Only this house is drawn. The museum also uses Gasthuisstraat 8 and De Commanderij across the street, which the register shows with flats in them,
and the entrance building of 2026 between them, of which only renderings were found.

`along` runs east-north-east (bearing 65) with the street front, `out` towards the street.
"""
import math

B = 65


def draw(h):
    s = h.site(B, 52.015228, 6.134651)
    p = []

    def wall(ring, top):
        p.append(h.part(s.ring(ring), 0, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    # tall house
    wall([(-2.6, -13.3), (5, -14.1), (7.1, 9), (-.4, 9.1), (-1.4, -2.5), (-1.9, -8.1)], 10)
    r0, r1 = (1.7, -10), (3, 6)
    plane([(-2.6, -13.3), r0, r1, (-.4, 9.1)], 10, 13.4, -1, .09)
    plane([(5, -14.1), (7.1, 9), r1, r0], 10, 13.4, 1, -.09)
    plane([(-2.6, -13.3), (5, -14.1), r0], 10, 13.4, -.1, -1)
    plane([(-.4, 9.1), r1, (7.1, 9)], 10, 13.4, 0, 1)
    # low house
    wall([(-9, -2.4), (-1.4, -2.5), (-.4, 9.1), (-8.4, 9.3)], 7.7)
    r0, r1 = (-4.8, -2.45), (-4.4, 6)
    plane([(-9, -2.4), r0, r1, (-8.4, 9.3)], 7.7, 12.2, -1, .05)
    plane([(-1.4, -2.5), (-.4, 9.1), r1, r0], 7.7, 12.2, 1, -.07)
    plane([(-8.4, 9.3), r1, (-.4, 9.1)], 7.7, 12.2, 0, 1)
    # lean-to behind
    L = [(-5.8, -12.4), (-2.5, -12.8), (-1.9, -8.1), (-5.5, -7.8)]
    wall(L, 3.8)
    plane(L, 3.8, 6.3, -1, .1)
    o = [(-2.6, -13.3), (5, -14.1), (7.1, 9), (-.4, 9.1), (-8.4, 9.3), (-9, -2.4), (-1.4, -2.5), (-1.9, -8.1), (-5.5, -7.8), (-5.8, -12.4), (-2.5, -12.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 350,
            'g': ['......###..',
                  '.....#####.',
                  '..#..######',
                  '.###.#.#.#.',
                  '###########',
                  '#.#.#######',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}

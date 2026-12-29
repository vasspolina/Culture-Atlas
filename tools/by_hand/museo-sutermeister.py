"""Museo Civico Guido Sutermeister, Legnano: a small L-shaped museum in its own garden, one wing standing on an open arcade under a glazed loggia, the
other a painted two-storey block; a slightly taller block with its own roof fills the corner.

Plan: Lombardy's town map, which agrees with the aerials of 2015, 2018 and 2021 (each leans its own way).
Measured (town map, eaves): painted wing 7.8 m, corner block 10.0. The map gives only the arcade's height, 3 m, for the loggia wing; its eaves run on
level with the painted wing in every photograph, and a camera fitted to one of them gives 7.5, so 7.8 is used for both.
Read off the aerials: ridges and hips. Estimated: the slope of the roofs (ridges about 9.4 and 11.3 m), the width of piers and columns.
Not drawn: the gatehouse on the street, garden walls, the chimney.

`along` runs east-north-east with the painted wing, `out` south-south-east from it to the arcade's end.
"""
import math

B = 66.5


def draw(h):
    s = h.site(B, 45.601035, 8.913048)
    b, part = s.box, h.part
    p = []

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, round(low + rise, 2), rise, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)
    E, R = 7.8, 1.6
    # painted wing
    p.append(part(s.ring([(2, -11.4), (15, -11.3), (14.7, -3.5), (2, -3.7)]), 0, E))
    e = [(2, -12.4), (16, -12.3), (15.7, -2.6), (1.6, -2.7)]
    r0, r1 = (2, -7.5), (11.2, -7.4)
    plane([e[0], e[1], r1, r0], E, R + .2, 0, -1)
    plane([e[1], e[2], r1], E, R + .2, 1, 0)
    plane([e[2], e[3], r0, r1], E, R + .2, 0, 1)
    # corner block
    p.append(part(b(-4.4, 2, -11.4, -3.2), 0, 10))
    p.append(part(b(-5.2, 2.8, -12.2, -2.4), 10, 11.3, 1.3, 'hipped'))
    # loggia over the arcade
    p.append(part(b(-4.5, .7, -3.2, 10.4), 3.3, E))
    p.append(part(b(-4.5, -4, -3.2, 10.4), 0, 3.3))
    p += [part(b(-4.5, -3.4, 9.7, 10.4), 0, 3.3), part(b(-1, .7, 9.4, 10.4), 0, 3.3)]
    p += [part(b(.3, .7, o - .2, o + .2), 0, 3.3) for o in (-.8, 1.6, 4, 6.6)]
    plane([(-5.5, -3.2), (-1.9, -3.2), (-1.9, 7.6), (-5.5, 11.4)], E, R, -1, 0)
    plane([(1.7, -3.2), (-1.9, -3.2), (-1.9, 7.6), (1.7, 11.4)], E, R, 1, 0)
    plane([(-5.5, 11.4), (1.7, 11.4), (-1.9, 7.6)], E, R, 0, 1)
    o = [(-4.4, -11.4), (15, -11.3), (14.7, -3.5), (.7, -3.7), (.7, 10.4), (-4.5, 10.4)]
    return {'o': [s.ring(o)], 'p': p, 'v': 315,
            'g': ['....###....',
                  '###########',
                  '###########',
                  '#.#.#######',
                  '#.#.###.#.#',
                  '#######.#.#',
                  '###########',
                  '#.#.#.#####',
                  '#.#.#.##.##',
                  '#.#.#.#####']}

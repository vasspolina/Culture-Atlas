"""Salo Art Museum in the Veturitalli, Mariankatu 14, Salo: a brick locomotive roundhouse of more than one phase, with an eight-sided clock tower
(once the engines' water tower, by its form), curving round the old turntable; a later white wing goes on along the same curve, joined by a glazed entrance.

Plan and heights are measured: the roof planes of the National Land Survey's open building model of 2022 (kartat.kapsi.fi), checked against its laser scan
of 2019 (they agree within 0.3 m) and with six photographs. Heights are above the lawn on the park side. Brick halls: eaves 3.6 m in the west and 5.0 in
the north, ridge 8.3; the low range on the turntable side 2.7 to 4.7; white wing 3.8 to 6.4; tower eaves 11.7, apex 13.1. The tower is drawn as a
regular octagon; which way its faces turn is estimated. Left out: the canopy at the door, the vents, the turntable, its engine, and the sculptures.

`along` runs east, `out` south, from the point given, between the two halls.
"""
import math

# roof planes: corners (along, out), lowest and highest level, degrees from `along` the plane falls towards (90 = out)
ROOFS = [
    # brick, west: the low outer slope, the steeper one over it, the inner side
    ([(-28.2, -21.2), (-28.9, -22.6), (-38.2, -18.2), (-47.2, -11.4), (-39.2, -3.6), (-31.7, -10.1), (-24.7, -12.4), (-24.9, -15.3)], 3.6, 5.9, 238),
    ([(-39.2, -3.6), (-34.3, 1.2), (-28.7, -3.6), (-33, -9.1)], 5.6, 8.5, 232),
    ([(-24.7, -12.4), (-31.7, -10.1), (-33, -9.1), (-28.7, -3.6), (-23, -6.2)], 5.6, 8.3, 245),
    ([(-30, 5.4), (-24.6, 1.6), (-27.8, -4.1), (-34.3, 1.2)], 5.6, 8.3, 52),
    ([(-20.6, -6.9), (-27.8, -4.1), (-24.6, 1.6), (-18.6, -.6)], 5.7, 8.3, 70),
    # brick, north
    ([(-24.1, -21.1), (-23.5, -15.4), (-24.9, -15.3), (-23, -6.2), (-8.9, -7.9), (-6.5, -25.1), (-17.8, -25.4), (-27.5, -23.4)], 5.0, 8.4, 268),
    ([(-20.6, -6.9), (-18.6, -.6), (-10.2, -1.2), (-8.9, -7.9)], 5.7, 8.3, 86),
    # the low range on the turntable side
    ([(-30, 5.4), (-27, 8.5), (-23, 5.2), (-25.3, 2.2)], 2.7, 4.7, 51),
    ([(-25.3, 2.2), (-23, 5.2), (-19.5, 3.7), (-20.9, .2)], 2.7, 4.6, 65),
    ([(-15.7, 2.8), (-16, -.8), (-20.9, .2), (-19.5, 3.7)], 2.7, 4.7, 79),
    ([(-15.7, 2.8), (-10.6, 3.2), (-10.5, -1.2), (-16, -.8)], 2.6, 4.7, 90),
    # the glazed entrance
    ([(-.9, -6.8), (-4, -8.2), (-9.1, -9.6), (-10.2, -1.2), (-4.4, .8)], 3.1, 4.7, 290),
    ([(-6.9, 4.5), (-5, .6), (-10.5, -1.2), (-10.6, 3.2)], 2.7, 4.7, 109),
    # the white wing: outer slope in three, inner in five
    ([(16.7, 4.8), (12.1, -2.4), (4.7, -7.7), (.1, -8.8), (-4.4, .8), (.1, 5.1), (4.1, 10.4)], 3.8, 6.4, 316),
    ([(18.7, 23.3), (19.9, 22.8), (19.8, 15.4), (18.1, 8.2), (16.7, 4.8), (4.1, 10.4), (5.7, 16), (6.1, 21.5)], 3.8, 6.4, 350),
    ([(18.7, 23.3), (6.1, 21.5), (4.2, 27.8), (1.4, 33), (7.2, 38), (9.9, 34.2), (15, 37.3), (16.8, 34), (19.2, 26.5)], 3.8, 6.4, 22),
    ([(-4.2, 9.5), (.1, 5.1), (-4.6, .7), (-8.1, 6.8)], 3.5, 6.6, 127),
    ([(-1.5, 13.4), (4, 10.2), (.1, 5.1), (-4.2, 9.5)], 3.5, 6.4, 144),
    ([(-.4, 16.9), (5.7, 16), (4, 10.2), (-1.5, 13.4)], 3.6, 6.4, 162),
    ([(-.4, 16.9), (-.2, 21.1), (6.1, 22), (5.7, 16)], 3.6, 6.4, 178),
    ([(2.2, 21.3), (.9, 26.3), (4.2, 27.8), (6.1, 22)], 4.7, 6.4, 195),
    ([(.9, 26.3), (-1.7, 30.4), (1.4, 33), (4.2, 27.8)], 4.7, 6.5, 213),
]


def draw(h):
    s = h.site(90, 60.388, 23.1175)
    p = []
    for ring, low, high, turn in ROOFS:
        q = h.part(s.ring(ring), 0, high, round(high - low, 2), 'skillion')
        q[5] = (90 + turn) % 360
        p.append(q)

    def octagon(r):
        r /= math.cos(math.pi / 8)
        return s.ring([(-27 + r * math.cos(math.radians(22.5 + 45 * i)), -18.5 + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
    p.append(h.part(octagon(3.15), 0, 11.4))
    p.append(h.part(octagon(3.5), 11.4, 13.1, 1.4, 'pyramidal'))
    o = s.ring([(-47.2, -11.4), (-38.2, -18.2), (-28.9, -22.6), (-17.8, -25.4), (-6.5, -25.1), (-8.9, -9.6), (-4, -8.2), (-.9, -6.8), (.1, -8.8),
                (4.7, -7.7), (12.1, -2.4), (16.7, 4.8), (19.8, 15.4), (19.9, 22.8), (19.2, 26.5), (15, 37.3), (9.9, 34.2), (7.2, 38), (-1.7, 30.4),
                (.9, 26.3), (2.2, 21.3), (-.2, 21.1), (-.4, 16.9), (-1.5, 13.4), (-4.2, 9.5), (-8.1, 6.8), (-6.9, 4.5), (-10.6, 3.2), (-15.7, 2.8),
                (-19.5, 3.7), (-23, 5.2), (-27, 8.5)])
    g = ['.......###.',
         '......#####',
         '.......#.#.',
         '.......###.',
         '.#####.#.#.',
         '##########.',
         '###########',
         '#.##.##.#.#',
         '#.##.##.###']
    return {'o': [o], 'p': p, 'v': 190, 'g': g}

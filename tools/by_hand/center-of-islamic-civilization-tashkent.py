"""Center of Islamic Civilization in Uzbekistan, Tashkent, beside the Hazrati Imam ensemble (founded 2018, opened 17 March
2026).

A great rectangular block with a tower on each corner, a tall portal with a deep arched niche in the middle of each side,
two smaller arched bays on each long side, and a ribbed turquoise dome on a drum over the middle.

Published: about 161 by 118 m, portals 34 m, dome 65 m (president.uz and the Uzbek press).
Measured: the plan, from OpenStreetMap (way 835335605 and its parts), checked against Esri's aerial view. Its heights
(28 m for the roof, 45 m for the dome) do not fit the photographs and are not used.
Estimated, from two corner photographs against the 34 m portals: walls 21.5 m, corner towers 26 m, arched bays 23.5 m, the
dome's drum and spring. The 65 m is taken as the crown of the dome, which fits the photographs better than the tip of
the finial. The sloping ribbed base of the dome is seen only from above; its height is a guess.

`along` runs with the long sides (bearing 73.5), `out` runs south-south-east.
"""
import math


def draw(h):
    s = h.site(73.5, 41.33525, 69.2404)
    part, box = h.part, s.box
    p = []

    def portal(a0, a1, o0, o1, side):
        """A 34 m slab with a niche open towards `side` ('n', 's', 'e', 'w')."""
        across = side in 'ns'
        lo, hi = (a0, a1) if across else (o0, o1)
        w = (hi - lo) * .27
        front = {'n': (o0, o0 + 4), 's': (o1 - 4, o1), 'w': (a0, a0 + 4), 'e': (a1 - 4, a1)}[side]
        back = {'n': (o0 + 4, o1), 's': (o0, o1 - 4), 'w': (a0 + 4, a1), 'e': (a0, a1 - 4)}[side]

        def bit(t, d, z0, z1):
            p.append(part(box(*t, *d) if across else box(*d, *t), z0, z1))
        bit((lo, hi), back, 0, 34)
        bit((lo, lo + w), front, 0, 34)
        bit((hi - w, hi), front, 0, 34)
        # The pointed arch, closed in steps.
        mid, half = (lo + hi) / 2, (hi - lo) / 2 - w
        for f, z in ((1, 18), (.72, 21.5), (.4, 24.5)):
            for d in (-1, 1):
                t = sorted((mid + d * half * f, mid + d * half * (f - .33 if f > .4 else 0)))
                if z < 24:
                    bit(t, front, z, 24.5)
        bit((lo + w, hi - w), front, 24.5, 34)

    # The block, its parapet line, the corner towers and the smaller arched bays of the long sides.
    p.append(part(box(-73, 72.3, -52.5, 54.5), 0, 20.3))
    for q in ((-73, 72.3, -52.5, -51), (-73, 72.3, 53, 54.5), (-73, -71.5, -51, 53), (70.8, 72.3, -51, 53)):
        p.append(part(box(*q), 20.3, 21.5))
    for a0, a1, o0, o1 in ((-76.1, -68.9, -54.1, -46.7), (-75.8, -68.8, 47.3, 57.5), (66.6, 74.6, 46.4, 55.6), (64.7, 74.3, -55, -47.9)):
        p.append(part(box(a0, a1, o0, o1), 0, 24.6))
        p.append(part(box(a0 - .4, a1 + .4, o0 - .4, o1 + .4), 24.6, 26))
    for a0, a1 in ((-51, -37), (34.4, 47.4)):
        p.append(part(box(a0, a1, 50, 56.6), 0, 23.5))
    for a0, a1 in ((-50.7, -36.6), (33, 48.8)):
        p.append(part(box(a0, a1, -54.6, -48.5), 0, 23.5))
    # The four portals; the western one stands before a wider, lower block.
    portal(-15, 10.7, 51.5, 60.7, 's')
    portal(-17, 12.7, -58.9, -49.7, 'n')
    portal(68, 76.8, -18.1, 17.6, 'e')
    portal(-83.9, -76, -14.1, 15.4, 'w')
    p.append(part(box(-79.7, -72, -16.9, 19.5), 0, 30))
    # Roof lights and light wells.
    for a, o in ((-47, -8), (38, -10)):
        p.append(part(box(a - 7, a + 7, o - 5, o + 5), 20.3, 22))
    for a, o in ((-46, 40), (40, 36)):
        p.append(part(box(a - 8, a + 8, o - 6, o + 6), 20.3, 21.8))
    # The dome: ribbed octagonal base, drum, dome, finial.
    c, d = 1.5, 5.4
    for r, z0, z1 in ((28.5, 20.3, 24), (25.5, 24, 28), (21.5, 28, 32), (17.5, 32, 36)):
        p.append(part(s.ring([(c + r * math.cos(math.radians(22.5 + 45 * i)), d + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]), z0, z1))
    p.append(part(s.circle(c, d, 13.4, 32), 36, 45))
    p.append([[s.circle(c, d, 14.3, 36)], 45, 65, 18.5, 'dome', None, 0])
    p.append(part(s.circle(c, d, 1, 8), 64.5, 67))
    p.append(part(s.circle(c, d, .4, 8), 67, 72))

    outline = s.ring([(-76.1, -54.1), (-76.1, -46.7), (-73.2, -46.7), (-73.2, -16.9), (-79.7, -16.9), (-79.7, -14.1), (-83.9, -14.1),
                      (-83.9, 15.4), (-79.5, 15.4), (-79.5, 19.5), (-73, 19.5), (-73, 47.3), (-75.8, 47.3), (-75.8, 57.5), (-68.8, 57.5),
                      (-68.8, 55), (-51, 55), (-51, 57), (-37, 57), (-37, 54.7), (-15, 54.7), (-15, 60.7), (10.7, 60.7), (10.7, 54.2),
                      (34.4, 54.2), (34.4, 56), (47.4, 56), (47.4, 53.9), (66.6, 53.9), (66.6, 55.6), (74.6, 55.6), (74.6, 46.4),
                      (72.4, 46.4), (72.4, 17.6), (76.8, 17.6), (76.8, -18.1), (72.2, -18.1), (72.2, -47.9), (74.3, -47.9), (74.3, -55),
                      (64.7, -55), (64.7, -53), (48.8, -53), (48.8, -54.9), (33, -54.9), (33, -52.7), (12.7, -52.7), (12.7, -58.9),
                      (-17, -58.9), (-17, -52.6), (-36.6, -52.6), (-36.6, -54.1), (-50.7, -54.1), (-50.7, -52.5), (-68.9, -52.5),
                      (-68.9, -54.1)])
    # The dome over the great portal, a tower at either end.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '...#####...',
            '...#####...',
            '#..#...#..#',
            '####...####',
            '#.##...##.#',
            '#.##...##.#']
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}

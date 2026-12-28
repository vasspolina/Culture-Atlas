"""K. H. Zambaccian Museum, Strada Muzeul Zambaccian 21A, Bucharest: the collector's own house on a street corner.

A white house of stepped blocks under low roofs with deep eaves: a three-storey block at the back, an octagonal stair tower on the street
side, a two-storey wing whose upper floor stands out over the lower one, and a small eight-sided lantern on the roof.

Plan: read from dated Esri aerials of 2023 and 2026 that look almost straight down and agree with the street lines; OpenStreetMap's outline
(way 163740944) is a rough one, about 2 m off, and is not used.
Heights: solved from three photographs together (calatoriprinromania.ro, infopensiuni.ro, destepti.ro), with the photographer's eye taken
at 1.6 m, good to about 0.5 m: eaves of the wing 6.6, of the tall block 8.8, of the piece between tower and wing 7.6, of the tower 9.3;
underside of the projecting floor about 3.0; eaves of the lantern 9.4, main ridge about 9.8.
Estimated: the eastern part, which no photograph shows, and the tops of the tower (10.4) and of the wing's east end.
Left out: the garden wall, the garage to the north, chimneys, grilles, the arched porch cut into the corner.

`along` runs east, `out` runs south; 0, 0 is 44.46085, 26.091.
"""
import math


def draw(h):
    s = h.site(90, 44.46085, 26.091)
    P = h.part

    def slope(pts, low, high, facing, shape='skillion'):
        q = P(s.ring(pts), low, high, round(high - low, 2), shape)
        q[5] = facing
        return q

    def box(a, b, c, d):
        return [(a, c), (b, c), (b, d), (a, d)]

    def eight(a, o, r):
        t = [math.pi / 8 + math.pi / 4 * i for i in range(8)]
        return s.ring([(a + r * math.cos(x), o + r * math.sin(x)) for x in t])
    W, T = 6.6, 9.8
    p = [
        # The tall block and the lower slope east of it.
        P(s.box(-3.8, 3.5, -15.6, -2.6), 0, 8.8), slope(box(-4.5, 4.1, -16.2, -2.0), 8.75, T, 90, 'hipped'),
        P(s.box(3.5, 7.6, -15.6, -3.0), 0, W), slope(box(4.1, 8.2, -16.2, -2.8), W, 8.7, 90),
        # The stair tower, the two low roofs of the stair at its foot, and the piece between tower and wing.
        P(eight(-4.6, -7.8, 2.3), 0, 9.4), P(eight(-4.6, -7.8, 3.2), 9.25, 10.4, 1.0, 'pyramidal'),
        P(s.box(-6.5, -5.4, -12.3, -9.8), 0, 2.4), slope(box(-6.5, -5.4, -12.3, -9.8), 2.4, 3.2, 0),
        P(s.box(-5.4, -3.8, -11.6, -9.6), 0, 3.8), slope(box(-5.4, -3.8, -11.6, -9.6), 3.8, 4.7, 0),
        P(s.box(-6.4, -2.0, -8.6, -4.4), 0, 7.6), P(s.box(-6.4, -2.0, -4.4, -1.6), 6.0, 7.6),
        slope(box(-7.1, -2.0, -6.4, -1.1), 7.55, 8.7, 270),
        # The wing: lower floor, projecting upper floor, roof in three slopes.
        P(s.ring([(-6.7, -4.6), (-4.9, 1.7), (4.9, 2.9), (4.9, -2.6), (-3.8, -2.6)]), 0, 3.0),
        P(s.ring([(-7.4, -4.8), (-5.5, 2.3), (4.9, 3.4), (4.9, -2.6), (-3.8, -2.6)]), 3.0, W),
        slope([(-8.3, -5.5), (-6.2, 3.0), (0, -2.4)], W, 9.7, 256), slope([(-6.2, 3.0), (4.2, 4.1), (0, -2.4)], W, 9.7, 186),
        slope([(0, -2.4), (3.4, 1.0), (8.2, -2.8)], W, 9.7, 90),
        # The south-east end, projecting in the same way, and the lantern.
        P(s.box(5.4, 10.0, -3.0, 3.1), 0, 3.2), P(s.box(4.9, 10.5, -3.0, 3.6), 3.2, W),
        slope(box(2.6, 11.2, -3.6, 4.4), W, 8.3, 0, 'hipped'),
        P(eight(6.7, -1.5, 1.25), W, 9.5), P(eight(6.7, -1.5, 1.8), 9.4, 10.1, 0.6, 'pyramidal')]
    o = s.ring([(-3.8, -15.6), (7.6, -15.6), (7.6, -3.0), (10.5, -3.0), (10.5, 3.6), (4.9, 3.4), (-5.5, 2.3), (-7.4, -4.8), (-6.8, -8.0),
                (-6.5, -12.3), (-3.8, -12.3)])
    return {'o': [o], 'p': p, 'v': 40,
            'g': ['.###.......',
                  '#####......',
                  '.###.###...',
                  '.#########.',
                  '.#.########',
                  '.###.###.#.',
                  '.#.#.###.#.',
                  '..########.',
                  '..#.##.###.',
                  '..####.###.']}

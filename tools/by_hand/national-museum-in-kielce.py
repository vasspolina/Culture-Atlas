"""National Museum in Kielce, in the Palace of the Cracow Bishops, Plac Zamkowy 1: a square block with steep roofs between four six-sided
towers, and two long arcaded wings that close the forecourt.

The palace dates from 1637-1641, the south wing from about 1724-1727 and the north wing from about 1745; except for its granary the whole
complex has been the museum's since 1971 (zabytek.pl).
Measured: every wall, eaves and ridge height and the outline of the towers' tops, from the state's lidar surface (Geoportal, 0.5 m), counted
from the forecourt at the front: palace eaves 13.6 m and ridges 22.3, middle roof 20.1, towers' walls 18.0 and tops 31.5, wings' eaves 8.4 and
ridges 12.9, stable 5.3 and 7.7. The garden behind lies about 2.4 m lower.
Plan: OpenStreetMap's outlines (ways 201180429, 201180435, 201185012), checked against the lidar: the north wing's front was moved out 2 m and
the south wing's 2 m, to where the lidar and the state's aerial show them.
Estimated: where the curved tower roofs change to lanterns and caps, from photographs with the lidar's widths.
Left out: spires and weather vanes, dormers, chimneys, the openings of arcades and lanterns, the garden stairs, buildings beside the wings.

`along` runs north (4 degrees) along the forecourt, `out` east from the palace into it; 0, 0 is 50.8692, 20.6278.
"""
from math import atan2, cos, degrees, hypot, radians, sin

B = 4


def draw(h):
    s = h.site(B, 50.8692, 20.6278)
    P = h.part
    p = []

    def plane(pts, a, b, z, slope):
        """A roof slope over pts: height z on the line a-b, falling by `slope` a metre away from it (rising, if below 0)."""
        d = hypot(b[0] - a[0], b[1] - a[1])
        n = (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)
        t = [(x - a[0]) * n[0] + (y - a[1]) * n[1] for x, y in pts]
        if (sum(t) < 0) == (slope > 0):     # n points down the slope
            n, t = (-n[0], -n[1]), [-x for x in t]
        slope = abs(slope)
        hi, lo = z - slope * min(t), z - slope * max(t)
        q = P(s.ring(pts), 0, round(hi, 2), round(hi - lo, 2), 'skillion')
        q[5] = round((B + degrees(atan2(n[1], n[0]))) % 360, 1)
        p.append(q)

    def roof(f, x0, x1, y0, y1, e, r, h0=0, h1=0):
        """A block in the frame f with its ridge along x: eaves e, ridge r, hipped over h0 and h1 metres at its ends (0: a gable)."""
        m = (y0 + y1) / 2
        k = (r - e) / (y1 - m)
        a, b = f(x0 + h0, m), f(x1 - h1, m)
        plane([f(x0, y0), f(x1, y0), b, a], a, b, r, k)
        plane([f(x0, y1), f(x1, y1), b, a], a, b, r, k)
        if h0:
            plane([f(x0, y0), a, f(x0, y1)], f(x0, y0), f(x0, y1), e, -(r - e) / h0)
        if h1:
            plane([f(x1, y0), b, f(x1, y1)], f(x1, y0), f(x1, y1), e, -(r - e) / h1)

    # the palace, turned 5.2 degrees; x along its front, y 0 at the front
    c, d = cos(radians(5.2)), sin(radians(5.2))

    def pal(x, y):
        return (-18.1 + x * c - y * d, -8.5 + x * d + y * c)
    W = 16.9
    roof(pal, -W, W, -17.2, 0, 13.6, 22.3, 6.4, 6.4)
    roof(pal, -W, W, -31.7, -14.5, 13.6, 22.3, 6.4, 6.4)
    for x in (-W, W):
        plane([pal(x, -8.6), pal(0, -8.6), pal(0, -23.1), pal(x, -23.1)], pal(0, -8.6), pal(0, -23.1), 20.1, 6.1 / W)
    roof(pal, -25.6, -10, -31.7, -22.5, 13.6, 18.3, 5, 0)
    roof(pal, 10, 24.4, -31.7, -23.1, 13.6, 18.3, 0, 3.5)
    p.append(P(s.ring([pal(W, -23.1), pal(23.4, -23.1), pal(23.4, -18.4), pal(W, -18.4)]), 0, 11.5))
    # the walls that tie the front towers to it
    p.append(P(s.ring([pal(-W, -3.4), pal(-23.5, -3.4), pal(-23.5, 0), pal(-W, 0)]), 0, 10.0))
    p.append(P(s.ring([pal(W, -3.8), pal(23.5, -3.8), pal(23.5, 0), pal(W, 0)]), 0, 10.0))

    # the four towers: shaft, curved roof in steps, lantern, cap
    def hexa(a, o, r, t):
        return s.ring([(a + r * cos(radians(t + 60 * i)), o + r * sin(radians(t + 60 * i))) for i in range(6)])
    for a, o, t in ((-43.7, -10.5, -10), (7.1, -6.0, 20), (9.6, -38.6, -8), (-41.1, -43.3, 20)):
        z = 18.0
        p.append(P(hexa(a, o, 4.0, t), 0, z))
        for r, top in ((4.3, 18.4), (3.7, 19.0), (3.2, 19.7), (2.9, 20.4), (2.6, 21.2), (2.2, 22.2), (1.95, 23.2)):
            p.append(P(hexa(a, o, r, t), z, top))
            z = top
        p.append(P(hexa(a, o, 1.4, t), z, 27.4))
        p.append(P(hexa(a, o, 1.8, t), 27.4, 27.9))
        p.append(P(hexa(a, o, 1.55, t), 27.9, 30.2, 2.3, 'dome'))
        p.append(P(hexa(a, o, .5, t), 30.0, 31.5, 1.3, 'pyramidal'))

    # the north wing, its arm to the tower and the short wing at its back
    def turned(x, y):
        return (y, x)
    roof(turned, -14, 47.5, 24.8, 36.6, 8.4, 12.9, 3.5, 0)
    roof(lambda x, y: (x, y), 9, 28, -14.0, -6.2, 8.4, 10.8)
    roof(lambda x, y: (x, y), 31, 40.6, 11.1, 25.3, 8.4, 11.9, 0, 3.6)

    # the south wing, the stable built on to it, and the gallery to the tower
    def south(x, y):
        return (-67.55 - .092 * (x - 3) + y, x + .092 * y)
    roof(south, -14.8, 40.3, -4.7, 4.7, 8.4, 12.9, 4.5, 3.5)
    roof(south, -48.0, -14.0, -4.4, 5.6, 5.3, 7.7, 4, 0)
    roof(lambda x, y: (x, y), -63, -47, -14.4, -11.3, 8.8, 9.9)

    o1 = [pal(-W, 0), (-40, -8.5), (-43.7, -6.4), (-47.6, -8.3), (-47.6, -11.3), (-62.5, -11.3), south(40.3, 4.7), south(40.3, -4.7), south(-14.0, -4.7),
          south(-48, -4.4), south(-48, 5.6), south(-15.5, 5.6), (-47.6, -14.4), pal(-W, -3.4), pal(-W, -22.5), pal(-25.6, -22.5), (-45.0, -41.5),
          (-45.0, -45), (-41.1, -47.3), (-37.4, -45), pal(-20, -31.7), pal(24, -31.7), (9.6, -42.6), (13.5, -38.6), (11.6, -35), pal(24.4, -23.1),
          pal(23.4, -18.4), pal(W, -18.4), pal(W, -3.8), (9.5, -9.5), (9.5, -14), (36.6, -14), (36.6, 11.1), (40.6, 11.1), (40.6, 25.3), (36.6, 25.3),
          (36.6, 47.5), (24.8, 47.5), (24.8, -6.2), (11, -6.2), (7.1, -2), (3.2, -5), pal(W, 0)]
    return {'o': [s.ring(o1)], 'p': p, 'v': 288,
            'g': ['.#.......#.',
                  '.#.......#.',
                  '###.....###',
                  '###.###.###',
                  '#.#######.#',
                  '###########',
                  '#.##.#.##.#',
                  '###########',
                  '#.#######.#',
                  '####.#.####']}

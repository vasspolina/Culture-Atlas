"""Centre of Polish Sculpture, Oronsko: the palace of the painter Jozef Brandt, a low white house with an arched portico and two small
towers, and the Orangery gallery in the park beside it, two glasshouses with a tall pavilion between.

They stand about 215 to 285 m west of the record's pin. The Museum of Contemporary Sculpture, west of the palace, is being rebuilt (a
photograph at naszszydlowiec.pl shows it partly pulled down), so it is left out; so are the chapel, coach house and guest houses.
Plan: OpenStreetMap's outlines (ways 254854198, 254854202), which agree with Esri's aerial.
Heights: the state's building survey, by way of EUBUCCO, gives one figure a block (palace 7.6 m, orangery's west part 5.7, middle 9.3, east
part 4.4), which falls between eaves and ridge; the eaves and ridges themselves are scaled from two straight views of the palace's north
front, one of its south front and two of the orangery, by the mapped widths, and their middles agree with those figures.
Good to about 0.5 m: palace eaves 5.8, ridge 8.0, portico 9.2, orangery eaves 6.9, glasshouses 3.2 and 5.4. To about 1 m: the two towers
(10.6 and 9.3) and the top of the orangery's roof (10.6).
Estimated: where exactly the small west tower stands, the depth of the orangery's end wall, the steps.
Left out: small corner gables, statues, balcony, chimneys, glazing bars.

`along` runs east-south-east with the palace's fronts, `out` south; 0, 0 is 51.311957, 20.980369.
"""
from math import atan2, cos, degrees, hypot, radians, sin

B = 109.5


def draw(h):
    s = h.site(B, 51.311957, 20.980369)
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

    # the palace: main block under a hipped roof
    p.append(P(s.box(-14.9, 15.1, -6.8, 8.0), 0, 8.0, 2.2, 'hipped'))
    # the north portico, an arched niche under a gable
    p.append(P(s.box(-3, 3, -5.8, 0), 0, 7.2))
    for a in (-3, 1.7):
        p.append(P(s.box(a, a + 1.3, -7.5, -5.8), 0, 7.2))
    plane([(-3, -7.7), (0, -7.7), (0, 1), (-3, 1)], (0, -7.7), (0, 1), 9.2, .6)
    plane([(3, -7.7), (0, -7.7), (0, 1), (3, 1)], (0, -7.7), (0, 1), 9.2, .6)
    for q in p[-2:]:
        q[1] = 7.2
    for k in range(3):
        p.append(P(s.box(-3, 3, -7.5 - .5 * (k + 1), -5.8 if k == 0 else -7.5 - .5 * k), 0, .9 - .3 * k))
    # the garden room, its gable to the south
    plane([(1.5, 12.2), (6.05, 12.2), (6.05, 1), (1.5, 1)], (6.05, 12.2), (6.05, 1), 7.5, .37)
    plane([(10.6, 12.2), (6.05, 12.2), (6.05, 1), (10.6, 1)], (6.05, 12.2), (6.05, 1), 7.5, .37)
    # the east tower over its porch, and the porch steps
    p.append(P(s.box(10.6, 16.0, 3.0, 9.0), 0, 6.1))
    p.append(P(s.box(10.7, 15.0, 3.3, 8.8), 6.1, 10.6))
    for k in range(3):
        p.append(P(s.box(16.0 + 1.1 * k, 17.1 + 1.1 * k, 3.6, 8.4), 0, 1.2 - .4 * k))
    # the west room with cut corners, and the small tower beside it
    bay = [(-21.2, 2.1), (-14.4, 2.1), (-14.4, 9.8), (-15.9, 11.2), (-21.4, 11.1), (-22.6, 9.7), (-22.5, 3.5)]
    p.append(P(s.ring(bay), 0, 6.6, 1.1, 'pyramidal'))
    p.append(P(s.box(-17.6, -14.9, -1.2, 2.1), 0, 5.6))
    p.append(P(s.box(-17.4, -13.6, -1.0, 2.8), 5.0, 9.3, .9, 'pyramidal'))

    # the orangery: end wall with a gable, glasshouse, middle pavilion, glasshouse, half-round end
    def gable(a0, a1, o0, o1, e, r):
        q = P(s.box(a0, a1, o0, o1), 0, r, r - e, 'gabled')
        q[5] = (B + 90) % 360
        p.append(q)
    gable(60.7, 61.9, 2.5, 9.3, 4.5, 6.7)
    gable(61.9, 74.2, 2.6, 9.2, 3.2, 5.4)
    gable(80.7, 93.6, 2.5, 9.1, 3.2, 5.4)
    mid = [(75.1, 1.4), (79.8, 1.3), (81.0, 2.5), (81.0, 9.1), (80.0, 10.4), (75.0, 10.5), (74.0, 9.2), (74.0, 2.5)]
    p.append(P(s.ring(mid), 0, 10.6, 3.7, 'pyramidal'))
    p.append(P(s.ring([(93.4 + 3.6 * cos(radians(t)), 5.75 + 3.4 * sin(radians(t))) for t in range(-90, 91, 15)]), 0, 5.6))

    pal = [(-14.9, -6.8), (-3, -6.8), (-3, -7.5), (3, -7.5), (3, -6.8), (15.1, -6.8), (15.1, 3), (16, 3), (16, 9), (10.6, 9), (10.6, 12.2),
           (1.5, 12.2), (1.5, 8), (-14.4, 8)] + bay[2:] + [(-21.2, 2.1), (-17.6, 2.1), (-17.6, -1.2), (-14.9, -1.2)]
    ora = [(60.7, 2.5), (74, 2.5)] + mid[:3] + [(93.4, 2.4)] + [(93.4 + 3.6 * cos(radians(t)), 5.75 + 3.4 * sin(radians(t))) for t in range(-60, 91, 30)] + \
          mid[3:7] + [(60.7, 9.3)]
    return {'o': [s.ring(pal), s.ring(ora)], 'p': p, 'v': 215,
            'g': ['.....#.....',
                  '##..###..#.',
                  '##.##.##.#.',
                  '###########',
                  '####...####',
                  '#.##.#.##.#',
                  '#.##.#.##.#',
                  '###########']}

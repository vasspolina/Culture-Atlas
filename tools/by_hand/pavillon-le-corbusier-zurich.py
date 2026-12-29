"""Pavillon Le Corbusier (formerly Centre Le Corbusier), Hoeschgasse 8, Zurich: Le Corbusier's last building, the glass and
enamel house for Heidi Weber under a free-standing steel roof.

Two square umbrellas of folded grey steel, each about 12 m square, stand side by side on pillars; the western one lifts
its east and west edges and drops the other two, the eastern one does the reverse. Under them, not touching, are two
two-storey boxes of glass and coloured panels with a roof terrace, and a concrete ramp comes out to the north.

Measured: the roof's plan and every height of its folds (7.0 to 9.4 m), the pillars that stand outside it and the ramp's
top (3.9 to 5.4 m), from swisstopo's lidar surface less its terrain (2024, 0.5 m) and aerial photograph.
From OpenStreetMap (way 101932547): the outline of the two boxes, moved 0.8 m along and drawn in a little so that they
stand inside the roof edge, as in every photograph.
Estimated from photographs: the height of the boxes (4.9 m), the slim posts, the stair head on the terrace.
Seen: the pool side (south), the south-east corner, the ramp from north and north-west, the 1967 plans and model.

`along` runs east-south-east with the long side (bearing 103.4), `out` runs to the pool, south-south-west.
"""
import math


def draw(h):
    b = 103.4
    s = h.site(b, 47.35608, 8.55093)
    part, box = h.part, s.box
    p = []

    # The two boxes, and the red stair head on the terrace.
    west = [(-11.6, -5.3), (-2.1, -5.3), (-2.1, -4.2), (2.6, -4.2), (2.6, -2.4), (4.9, -2.4), (4.9, 2), (-11.6, 2)]
    east = [(4.9, -2.4), (7.2, -2.4), (7.2, -4.3), (9.8, -4.3), (9.8, -2.4), (12.4, -2.4), (12.4, 5.2), (4.9, 5.2)]
    p.append(part(s.ring(west), 0, 4.9))
    p.append(part(s.ring(east), 0, 4.9))
    p.append(part(box(-6, -4, -1.2, 1), 4.9, 6.6))

    # The ramp: its walls climb to the house, with a higher end.
    p.append([[box(-.3, 2.1, -12.6, -4.2)], 0, 5.4, 1.5, 'skillion', (b + 90 + 180) % 360, 0])
    p.append(part(box(-.3, 2.1, -13.6, -12.6), 0, 4.3))

    # The folded roof: each quarter of an umbrella is a tilted plane, laid as strips across its slope so that the
    # sheet stays thin. The quarter falls from the raised edge's middle to the lowered edge's middle.
    n, t = 5, .45

    def quarter(ca, co, da, do, up, down, mid, lift_out):
        # u, w: 0..1 from the centre towards the raised and the lowered edge
        def at(u, w):
            return (ca + da * 5.85 * w, co + do * 6 * u) if lift_out else (ca + da * 5.85 * u, co + do * 6 * w)
        e = (at(0, 1)[0] - at(1, 0)[0], at(0, 1)[1] - at(1, 0)[1])
        to = (b + math.degrees(math.atan2(e[1], e[0]))) % 360
        z = lambda k: up + (down - up) * k / n
        for k in range(n):
            # the strip where (1 - u + w) / 2 runs from k/n to (k + 1)/n
            ring = [(0, 0), (1, 0), (1, 1), (0, 1)]
            for lim, sign in ((k / n, 1), ((k + 1) / n, -1)):
                f = lambda q: sign * ((1 - q[0] + q[1]) / 2 - lim)
                cut = []
                for i, q in enumerate(ring):
                    r = ring[(i + 1) % len(ring)]
                    if f(q) >= -1e-9:
                        cut.append(q)
                    if f(q) * f(r) < -1e-12:
                        m = f(q) / (f(q) - f(r))
                        cut.append((q[0] + (r[0] - q[0]) * m, q[1] + (r[1] - q[1]) * m))
                ring = cut
            top, low = round(z(k), 2), round(z(k + 1), 2)
            p.append([[s.ring([at(*q) for q in ring])], round(low - t, 2), top, round(top - low, 2), 'skillion', round(to, 1), 0])

    for da in (-1, 1):
        for do in (-1, 1):
            quarter(-6.25, 0, da, do, 9.3, 7.3, 8.3, False)
            quarter(8.05, 0, da, do, 9.35, 7.0, 8.2, True)
    p.append(part(box(-.4, 2.2, -5.9, 6), 7.9, 8.35))

    # The pillars: broad steel plates in the middle and at the lowered edges, slim posts at the raised ones.
    p.append(part(box(-.3, 2.1, 5.8, 6.4), 0, 8.4))
    p.append(part(box(-.3, 2.1, -5.7, -5.2), 0, 7.9))
    for o0, o1 in ((5.7, 7.9), (-7.7, -5.6)):
        p.append(part(box(-6.6, -6, o0, o1), 0, 8.55))
    p.append(part(box(13.2, 15.2, -.2, .5), 0, 8.2))
    for a, o, top in ((8.05, 5.7, 9.1), (8.05, -5.7, 9.1), (-11.9, 0, 9)):
        p.append(part(s.circle(a, o, .16, 8), 0, top))

    outline = s.ring([(-11.6, -5.3), (-2.1, -5.3), (-.3, -5.3), (-.3, -13.6), (2.1, -13.6), (2.1, -4.2), (2.6, -4.2), (2.6, -2.4),
                      (7.2, -2.4), (7.2, -4.3), (9.8, -4.3), (9.8, -2.4), (12.4, -2.4), (12.4, 5.2), (4.9, 5.2), (4.9, 2), (-11.6, 2)])
    # From the pool: one umbrella with its edges up, one with its middle up, the two boxes under them.
    mark = ['........#..',
            '#...#.#####',
            '###########',
            '.###.#...#.',
            '..#..#...#.',
            '.....#.####',
            '######.#..#',
            '#.#..#.####',
            '######.#..#',
            '#.#..#.####']
    return {'o': [outline], 'p': p, 'v': 13.4, 'g': mark}

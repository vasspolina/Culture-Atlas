"""National Academy for the Performing Arts (NAPA), Port of Spain: metal shells opening from an oval well like the petals of a flower.

Opened 2009; the shape is taken from the chaconia, the national flower (Global Voices quoting the government). Everything in plan
is traced from the Esri satellite view; OpenStreetMap's outline follows the terrace and cuts the south petals short. Photographs: the
glass front from the east, the side from Frederick Street, and a high view across the Savannah from the north that shows the
whole profile. The only height found is a travel page's 100 ft: the great shell is set at 30 m, and the front vault (24 m) and
the petals (about 20 m) are scaled from it in the Savannah view. `along` runs from the well out to the front, `out` to its right.
"""
import math


def draw(h):
    s = h.site(80.5, 10.6633, -61.5113)
    # A point of the 1000-pixel satellite picture, 0.24 m to the pixel, in this frame.
    def m(x, y):
        e, n = (x - 500) * 0.24, (500 - y) * 0.24
        return (e * s.u[0] + n * s.u[1], e * s.v[0] + n * s.v[1])
    px = lambda *q: s.ring([m(*c) for c in q])
    p = []

    def shell(a, b, w0, w1, h0, h1, n, bow=0.6):
        """A vault that widens and rises from a to b (pixels): n lengths of barrel. w: half-widths in metres."""
        (ax, ay), (bx, by) = m(*a), m(*b)
        L = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / L, (by - ay) / L
        face = (80.5 + math.degrees(math.atan2(uy, ux)) + 90) % 360
        for i in range(n):
            f = ((i + 0.5) / n) ** bow
            w, z = w0 + (w1 - w0) * f, h0 + (h1 - h0) * f
            t0, t1 = L * i / n, L * (i + 1) / n
            ring = s.ring([(ax + ux * t + -uy * o, ay + uy * t + ux * o) for t, o in ((t0, -w), (t1, -w), (t1, w), (t0, w))])
            p.append([[ring], 0, round(z, 1), round(z, 1), 'round', round(face, 1), 0])

    # The terrace the front stands on.
    p.append(h.part(px((500, 330), (640, 285), (760, 272), (850, 290), (910, 335), (938, 395), (925, 455), (870, 510), (780, 550), (640, 575), (530, 577)), 0, 1.4))
    # Four petals and the small one at the back.
    shell((318, 462), (392, 312), 8, 26, 12, 20, 5)
    shell((250, 466), (190, 326), 8, 27, 12, 20, 5)
    shell((216, 505), (96, 528), 6, 15, 11, 14, 4)
    shell((262, 540), (238, 702), 8, 27, 12, 20, 5)
    shell((326, 534), (446, 634), 8, 25, 12, 20, 5)
    # The great shell, then the lower vault that comes out from under it.
    shell((358, 480), (672, 427), 6, 31, 12, 30, 9, 0.55)
    shell((672, 427), (756, 412), 26.5, 26, 23.4, 23.4, 1)
    # The glazed end: ribs with sky between them, and the bulging glass wall set back inside.
    shell((756, 412), (780, 408), 24, 23, 20.5, 19.5, 2)
    a1, o1 = m(778, 408)
    p.append([[s.ring([(a1 - 6 + 15 * math.cos(math.radians(t)), o1 + 21 * math.sin(math.radians(t))) for t in range(-90, 91, 12)])], 0, 17, 16, 'dome', None, 0])
    # Two tubular arches in front, the outer one leaning forward.
    for a, r, z, lean in ((m(800, 404)[0], 25, 23.4, 1.5), (m(822, 401)[0], 26, 24.6, 4.5)):
        n = 14
        for i in range(n):
            t0, t1 = math.pi * i / n, math.pi * (i + 1) / n
            y0, y1 = r * math.cos(t0), r * math.cos(t1)
            z0, z1 = z * math.sin(t0), z * math.sin(t1)
            q = lean * (z0 + z1) / 2 / z
            p.append(h.part(s.box(a + q, a + q + 1.5, o1 + min(y0, y1), o1 + max(y0, y1)), round(max(0, min(z0, z1) - 1.0), 1), round(max(z0, z1), 1)))
    outline = [px((500, 330), (640, 285), (760, 272), (850, 290), (910, 335), (938, 395), (925, 455), (870, 510), (780, 550), (640, 575), (530, 577),
                  (450, 640), (365, 688), (240, 705), (165, 675), (140, 630), (152, 590), (100, 560), (92, 520), (105, 478), (130, 455), (92, 385),
                  (180, 322), (285, 296), (400, 308))]
    # Its mark: the front, one great ring with a smaller one inside it and the glass below.
    mark = ['...#####...',
            '..#.....#..',
            '.#..###..#.',
            '.#.#...#.#.',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#']
    # From the corner of the Savannah: the glass front on the left, the petals behind.
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}

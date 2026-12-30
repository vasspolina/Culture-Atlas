"""Beethovenstraat 200, Amsterdam, the office of the Dutch charity lotteries (Benthem Crouwel, 2018, on a building of the
1970s): one roof, held up by steel trees, over four ranges round a covered court and over the square in front.

Measured from the architects' drawings, each with a scale bar (ground floor, roof plan, long section, south and east elevations,
axonometric; worldarchitecture.org, article epfhe): plan 80 by 49 m, roof 2 m wider on every side, walls to 12.4 m, floors at
1.5, 4.9 and 8.2 m, roof from 15.7 to 17.3 m. The Dutch survey 3D BAG (pand 0363100012092384) has the roof at 17.3 m and the
glass over the court half a metre higher. Photographs: Jannes Linders, zuidas.nl.
Estimated: the roof boxes on the north side, read off the axonometric. Not drawn: the square's floor, 1.6 m below the street,
and the third small tree, whose place no drawing shows.
`along` runs east with the north wall from the northwest corner, `out` runs south.
"""


def draw(h):
    s = h.site(86.47, 52.341613, 4.87508)
    part, box = h.part, s.box
    W, D, roof = 79.7, 48.5, 15.7
    p = []
    # Three ranges in one, open to the court, and the low range between court and square.
    walls = s.ring([(0, 0), (W, 0), (W, 14.8), (16, 14.8), (16, 33.7), (59.1, 33.7), (59.1, D), (0, D)])
    for a, b in ((0, 1.5), (1.5, 4.9), (4.9, 8.2), (8.2, 12.4)):
        p.append(part(walls, a, b))
    for a, b in ((0, 4.9), (4.9, 9.0)):
        p.append(part(box(43.3, 59.1, 14.8, 33.7), a, b))
    # The top storey: closed boxes, and glass set back behind the roof gardens.
    for x0, x1, y0, y1 in ((0.7, 9.8, 36.5, 47.8), (33, 56.9, 36.5, 47.8), (0.7, 10, 1.5, 14.0), (16, 34, 0.3, 14.6),
                           (40.6, 52.4, 1.5, 11), (57, 78.7, 0.7, 13.5), (9.8, 33, 34.5, 42.5), (43.3, 53, 14.8, 33.7)):
        p.append(part(box(x0, x1, y0, y1), 12.4 if x0 != 43.3 else 9.0, roof))
    # The orange room over the entrance, with its window.
    p.append(part(box(44.5, 63.3, 18.2, 30.3), 7.5, roof))
    p.append(part(box(63.3, 63.45, 22.4, 30.3), 9.0, 12.2))
    # The closed panels between the windows, in pairs, 6.47 m from pair to pair.
    def panels(length, wall):
        for i in range(int(length // 6.47)):
            for a in (3.0, 5.6):
                if i * 6.47 + a + 1.3 < length:
                    p.append(part(wall(i * 6.47 + a, i * 6.47 + a + 1.3), 1.5, 12.4))
    panels(59.1, lambda a, b: box(a, b, D, D + 0.2))
    panels(D, lambda a, b: box(-0.2, 0, a, b))
    panels(W, lambda a, b: box(a, b, -0.2, 0))
    panels(14.8, lambda a, b: box(W, W + 0.2, a, b))
    panels(14.8, lambda a, b: box(59.1, 59.3, 33.7 + a, 33.7 + b))
    # The steel trees: a trunk, four boughs in steps, each ending in a fork under the roof.
    def tree(x, y, foot, crotch, reach, r):
        p.append(part(s.circle(x, y, r, 10), foot, crotch))
        n = 5
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for i in range(n):
                a, b = reach * i / n, reach * (i + 1) / n
                w = r * 0.55
                q = (min(dx * a, dx * b), max(dx * a, dx * b), -w, w) if dx else (-w, w, min(dy * a, dy * b), max(dy * a, dy * b))
                z0, z1 = crotch + (roof - crotch) * i / n, crotch + (roof - crotch) * (i + 1) / n
                p.append(part(box(x + q[0], x + q[1], y + q[2], y + q[3]), round(max(foot, z0 - 0.4), 1), round(z1, 1)))
    tree(70.8, 40.8, 0, 8.8, 7.4, 0.5)
    tree(74.0, 21.2, 0, 10.4, 5.0, 0.4)
    tree(14.8, 45.0, 12.4, 14.0, 2.2, 0.3)
    tree(27.4, 45.0, 12.4, 14.0, 2.2, 0.3)
    # The roof: a slab, eight strips rising to the north, and the glass over the court in raised panes.
    p.append(part(box(-2, W + 2, -2, D + 2), roof, 16.7))
    glass = [(14.6 + 6.43 * i, y) for y in (14.6, 21.1, 27.7) for i in range(4)] + [(8.2, 21.1)] + [(14.6 + 6.43 * i, y) for y in (34.2, 40.7) for i in range(2)]
    edges = [-1.4, 1.5, 8.0, 14.6, 21.1, 27.7, 34.2, 40.7, 47.2, D + 1.4]
    for y0, y1 in zip(edges, edges[1:]):
        xs = [x for x, y in glass if y == y0]
        for x0, x1 in ([(-1.4, min(xs)), (max(xs) + 6.43, W + 1.4)] if xs else [(-1.4, W + 1.4)]):
            q = part(box(x0, x1, y0, y1), 16.7, 17.3, 0.5, 'skillion')
            q[5] = 176.5
            p.append(q)
    for x, y in glass:
        p.append(part(box(x + 0.2, x + 6.2, y + 0.2, y + 6.3), 16.7, 17.8))
    mark = ['###########',
            '###########',
            '.#.#.#.#.#.',
            '..###...#..',
            '######..#..',
            '#.#.##..#..',
            '######..#..',
            '#.#.##..#..',
            '######..#..']
    return {'o': h.mapped['o'], 'p': p, 'v': 294, 'g': mark}

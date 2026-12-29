"""Skovgaard Museet, Viborg: the old town hall beside the cathedral, built by Claus Stallknecht in 1728-30 in yellow brick (Viborg
city's folder, slks.dk). One tall storey over a high basement under a black tiled roof broken in two, with a three-storey middle
bay under a pediment and a small open bell turret on the ridge behind it. A flight of steps climbs to the door.

Seen in photographs: the front straight on, both front corners, the street side, and a drone picture of the front from above.
Measured: the plan, 12.4 by 22.6 m (OpenStreetMap), checked on Esri's aerial. Estimated: all heights, scaled on the front by its
mapped length: eaves 7 m, the break in the roof 10, ridge 14, pediment 13.4, turret 19.6; the depth of the steps.
Left out: chimneys, the spire and vane on the turret, the carved door head.

`along` runs north to the square (bearing 7), `out` runs east towards the cathedral.
"""


def draw(h):
    s = h.site(7, 56.4504, 9.4116)
    b, part = s.box, h.part
    a0, a1, o0, o1, m, c = -5.7, 6.7, -10.1, 12.5, 0.5, 1.2
    EAVE, BREAK, TOP, i, r = 7.0, 10.0, 14.0, 1.6, 7.0

    def slope(pts, base, top, fall):
        q = part(s.ring(pts), base, top, top - base, 'skillion')
        q[5] = fall
        return q

    A0, A1, O0, O1 = a0 + i, a1 - i, o0 + i, o1 - i
    p = [part(b(a0, a1, o0, o1), 0, EAVE), part(b(A0, A1, O0, O1), EAVE, BREAK),
         # the lower, steep part of the roof
         slope([(a1, o0), (a1, o1), (A1, O1), (A1, O0)], EAVE, BREAK, 7),
         slope([(a0, o0), (a0, o1), (A0, O1), (A0, O0)], EAVE, BREAK, 187),
         slope([(a0, o1), (a1, o1), (A1, O1), (A0, O1)], EAVE, BREAK, 97),
         slope([(a0, o0), (a1, o0), (A1, O0), (A0, O0)], EAVE, BREAK, 277),
         # the upper part, up to the ridge
         slope([(A1, O0), (A1, O1), (m, c + r), (m, c - r)], BREAK, TOP, 7),
         slope([(A0, O0), (A0, O1), (m, c + r), (m, c - r)], BREAK, TOP, 187),
         slope([(A0, O1), (A1, O1), (m, c + r)], BREAK, TOP, 97),
         slope([(A0, O0), (A1, O0), (m, c - r)], BREAK, TOP, 277)]
    # The middle bay, a little forward of the front, its gabled roof running back into the main one.
    p.append(part(b(m, a1 + .3, c - 4.2, c + 4.2), 0, 10.1))
    p.append(slope([(m, c - 4.5), (a1 + .5, c - 4.5), (a1 + .5, c), (m, c)], 10.1, 13.4, 277))
    p.append(slope([(m, c + 4.5), (a1 + .5, c + 4.5), (a1 + .5, c), (m, c)], 10.1, 13.4, 97))
    # The bell turret: a square foot, the open stage on four posts, its cap.
    p.append(part(b(m - 1, m + 1, c - 1, c + 1), 13, 15.6))
    p += [part(b(x, x + .4, y, y + .4), 15.6, 17.6) for x in (m - .95, m + .55) for y in (c - .95, c + .55)]
    p.append(part(s.circle(m, c, 1.35, 8), 17.6, 18.0))
    p.append(part(s.circle(m, c, 1.2, 8), 18.0, 19.6, 1.6, 'dome'))
    # The steps to the door.
    n = 6
    p += [part(b(a1, a1 + 1.2 + .5 * (n - k), c - 1.6 - .2 * (n - k), c + 1.6 + .2 * (n - k)), 0, 2.4 * (k + 1) / n) for k in range(n)]
    # Its mark: the turret over the pediment, the broken roof, the door.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '.....#.....',
            '..#.###.#..',
            '.#.#####.#.',
            '###.#.#.###',
            '...#####...',
            '##.##.##.##',
            '##.##.##.##',
            '#####.#####']
    # From the square, a little from the left: the front with its steps and one end.
    return {'o': [b(a0, a1, o0, o1)], 'p': p, 'v': 212, 'g': mark}

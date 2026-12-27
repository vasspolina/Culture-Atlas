"""Napier Museum, Thiruvananthapuram (present building 1880): a banded brick hall under stacked tiled roofs in the Kerala
manner, four slim towers at its corners, a lower wing at each end with a great hipped roof, and low links between them.

The outline is OpenStreetMap's (63 x 27 m with the porches). The ridges, the towers' spacing (about 15 m each way) and the
roofs' layout are read on Esri's satellite picture, moved to that outline, because the picture leans. No height is
published: they are scaled on a photograph of the front from the towers' spacing (wall top 8.7 m, lower roof to 13, upper
ridge 18.6, towers 17.6); the wings (ridge 13.5) and links (9.5) are estimates by comparison. The oriel windows are seen on
the long side of a wing and drawn on both sides of both wings, taking the building as symmetrical.
`along` runs 52.4 degrees, from the south-west wing to the north-east one; `out` runs 142.4 degrees, to the drive.
"""


def draw(h):
    s = h.site(52.4, 8.5089, 76.9551)
    C = 6.3
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    def box(a0, a1, o0, o1):
        return s.box(C + a0, C + a1, o0, o1)

    # The hall: walls, a tiled ledge over the ground floor at each end, the timber storey under the eaves.
    W, D = 6.9, 13.3
    add(box(-W, W, -D, D), 0, 8.7)
    for q in (-1, 1):
        add(box(-W - .9, W + .9, *sorted((q * 8.9, q * (D + 1)))), 3.4, 4)
    add(box(-W + .5, W - .5, -D + .5, D - .5), 8.7, 9.6)
    # The lower roof rises in steps to the upper storey; a gable breaks out of it at each end.
    n = 5
    for i in range(n):
        k = i / n
        add(box(-8.1 + 3.9 * k, 8.1 - 3.9 * k, -14.5 + 5 * k, 14.5 - 5 * k), round(9.6 + 3.2 * i / n, 2), round(9.6 + 3.2 * (i + 1) / n, 2))
    for q in (-1, 1):
        add(box(-3.1, 3.1, *sorted((q * 7.4, q * 14.3))), 9.6, 13.1, 3.3, 'gabled')
    add(box(-4, 4, -9.2, 9.2), 12.8, 14.2)
    # The upper roof: hipped below, a gable on top, with cross gables half way.
    add(box(-5, 5, -10.4, 10.4), 14.2, 17.4, 3.2, 'hipped')
    add(box(-2.4, 2.4, -8.2, 8.2), 15.8, 18.6, 2.6, 'gabled')
    add(box(-4.4, 4.4, -1.7, 1.7), 14.4, 17.6, 2.2, 'gabled')
    # The towers.
    for a in (-7.5, 7.5):
        for o in (-7.3, 7.3):
            add(box(a - 1.6, a + 1.6, o - 1.6, o + 1.6), 0, 15.7)
            add(box(a - 2.6, a + 2.6, o - 2.6, o + 2.6), 15.6, 17.2, 1.5, 'pyramidal')
            add(box(a - 1, a + 1, o - 1.9, o + 1.9), 16, 17.7, 1.5, 'gabled')
    for q in (-1, 1):
        # A link: a lean-to along each side, a gabled roof and a small dormer.
        x0, x1 = sorted((q * W, q * 18.6))
        add(box(x0, x1, -7, 7), 0, 3.4)
        add(box(x0, x1, -5.2, 5.2), 3.4, 9.5, 3.9, 'gabled')
        add(box(q * 11.8 - 1.1, q * 11.8 + 1.1, -3.6, 3.6), 7, 9.2, 1.6, 'gabled')
        # A wing: masonry, a set-back timber storey, the hipped roof with a gable at each end of its ridge.
        c = q * 24.1
        add(box(c - 7.2, c + 7.2, -10.4, 10.4), 0, 6.2)
        add(box(c - 6.8, c + 6.8, -10, 10), 6.2, 8.4)
        add(box(c - 8.3, c + 8.3, -11.6, 11.6), 8.3, 12.9, 4.6, 'hipped')
        add(box(c - 3.2, c + 3.2, -7, 7), 10.4, 13.6, 3, 'gabled')
        e0, e1 = sorted((c, c + q * 6.2))
        add(box(e0, e1, -1.9, 1.9), 9.4, 12.6, 2.4, 'gabled')
        for o in (-10.6, 10.6):
            add(s.circle(C + c, o, 1.9, 8), 5.2, 8.6)
            add(s.circle(C + c, o, 1, 8), 3.6, 5.2)
            add(s.circle(C + c, o, 2.9, 12), 8.4, 11.2, 2.8, 'cone')
    # The porches at the two ends: a deep one on columns to the north-east, a small one to the south-west.
    add(s.box(38, 43.6, -5.6, 4), 4, 5.8, 1.7, 'hipped')
    for o in (-4.6, 3):
        for a in (38.6, 42.4):
            add(s.box(a - .4, a + .4, o - .4, o + .4), 0, 4.1)
    add(s.box(-28.2, -24.6, -2.7, 6.4), 3.4, 3.8)
    for o in (-2.3, 6):
        add(s.box(-28, -27.5, o - .25, o + .25), 0, 3.4)
    outline = [(-24.9, -10.3), (-1.9, -10.3), (-1.9, -13.6), (12.4, -13.6), (12.4, -10.1), (37.9, -10.1), (37.9, -4.9), (42.7, -4.9), (42.7, 3.2),
               (37.9, 3.2), (37.9, 10.3), (13.9, 10.3), (13.9, 13.2), (-1.3, 13.2), (-1.3, 10.5), (-24.9, 10.5), (-24.9, 6.4), (-28, 6.4), (-28, -2.7),
               (-24.9, -2.7)]
    # Two towers, the gable between them over the row of windows.
    mark = ['.#...#...#.',
            '###.###.###',
            '.#.#####.#.',
            '.#...#...#.',
            '.#..###..#.',
            '.#.#####.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.####.####.']
    return {'o': [s.ring(outline)], 'p': p, 'v': 298, 'g': mark}

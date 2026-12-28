"""Falmouth Art Gallery: the Municipal Buildings on The Moor (Passmore Edwards Free Library, council chamber and
science and art school), W. H. Tresidder, 1896; the gallery is upstairs, the library below.

Two gabled cross wings with stepped gables on the square, a lower front between them with an open porch of columns and a
balcony on it, and an open eight-sided lantern on the ridge; lower ranges behind, against the hill.

Measured: every roof from the Environment Agency's 1 m lidar surface, above the pavement of The Moor (8.4 m above sea);
the plan from the same lidar, set on OpenStreetMap's outline (way 656710852), whose front and north corner it fits. The
outline also takes in the houses to the south and the small buildings at the north end; those are left out.
Estimated, scaled from straight-on photographs of the front (27.5 m wide): the steps of the gables, the porch and its
columns, the lantern. The architect and date are from the listing (britishlistedbuildings.co.uk/101269979).
Seen: front, both ends of the front, the south side; the back only from the air.

`along` runs north-north-east with the front (bearing 22), `out` towards the square; the front is at out = 6.
"""


def draw(h):
    s = h.site(22, 50.1557, -5.0724)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, across=0):
        p.append([[ring], base, top, rise, shape, None, across])

    # The two cross wings, each ending on the square in a stepped gable.
    roof(box(-16.6, -8, -10.5, 5.6), 0, 14.8, 3.6, 'gabled')
    roof(box(2.3, 10.9, -7.2, 5.6), 0, 14.8, 3.6, 'gabled')
    for m in (-12.3, 6.6):
        p.append(part(box(m - 4.4, m + 4.4, 5.2, 6), 0, 11.7))
        p.append(part(box(m - 2.9, m + 2.9, 5.2, 6), 11.7, 13.3))
        roof(box(m - 2.9, m + 2.9, 5.2, 6), 13.3, 15.8, 2.5, 'gabled', 1)
    # The front between them: upper floor set back behind the balcony, its roof running into the wings.
    p.append(part(box(-8, 2.3, -7.2, 3), 0, 10.6))
    roof(box(-12.3, 6.6, -7.2, 3), 10.6, 14.6, 4, 'gabled')
    # The open porch: two columns on high plinths, a low wall either side of the steps, and the balcony's parapet over it.
    p.append(part(box(-8, 2.3, 2.8, 5), 0, .7))
    p.append(part(box(-8, 2.3, 2.8, 5.5), 5, 6.6))
    for a0, a1, m in ((-8, -4.3, -4.9), (-1.5, 2.3, -.9)):
        p.append(part(box(a0, a1, 4.4, 5.3), 0, 1.6))
        p.append(part(s.circle(m, 4.85, .36, 10), 1.6, 5))
    for a in (-7.8, 2.1):
        p.append(part(box(a - .2, a + .2, 4.4, 5.3), 1.6, 5))
    # The lantern on the ridge.
    m, o = -2.9, -2.1
    p.append(part(s.circle(m, o, 1.3, 8), 13.2, 15.1))
    for i in range(8):
        q = s.circle(m, o, 1.05, 8)[i]
        a, b = s.of(q)
        p.append(part(s.circle(a, b, .16, 6), 15.1, 16.5))
    p.append([[s.circle(m, o, 1.35, 16)], 16.5, 17.9, 1.2, 'dome', None, 0])
    # Behind: the south wing carried on lower, the range along the hill, and the low roofs between them.
    roof(box(-16.6, -9.3, -15.6, -10.5), 0, 12, 1.4, 'gabled', 1)
    p.append(part(box(-9.3, 2.3, -17.5, -7.2), 0, 7.8))
    roof(box(1.6, 14.5, -18.6, -11.2), 0, 13.3, 2.4, 'hipped')
    p.append(part(box(2.3, 13.8, -11.2, -7.2), 0, 10.8))
    roof(box(13, 20.3, -15.3, -10.2), 0, 11.1, 1, 'hipped')

    outline = s.ring([(-16.7, 6), (-7.9, 6), (-7.9, 5.5), (2.2, 5.5), (2.2, 6), (11, 6), (11, -7.2), (13.8, -7.2),
                      (13.8, -10.2), (20.3, -10.2), (20.3, -15.3), (14.5, -15.3), (14.5, -18.6), (1.6, -18.6),
                      (1.6, -17.5), (-9.3, -17.5), (-9.3, -15.6), (-16.7, -15.6)])
    # The front: a stepped gable at each end, the lantern and the columned porch between them.
    mark = ['.....#.....',
            '.#..###..#.',
            '###..#..###',
            '###.###.###',
            '###########',
            '#.#######.#',
            '#.##.#.##.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 292, 'g': mark}

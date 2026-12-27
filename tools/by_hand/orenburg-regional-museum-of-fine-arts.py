"""Orenburg Regional Museum of Fine Arts, pereulok Kashirina 29: the former city council house (1814, rebuilt later), a long
two-storey block with a portico of six columns under a pediment in the middle of its east front.

Sources: OpenStreetMap way 43837923 (outline, 50.6 x 14 m, checked on Esri World Imagery); Esri for the hipped roof and the
portico (13.3 m wide, in the middle); photographs on pastvu.com of the front from the south-east (about 1970, with the
museum's name on it), from the north-east (postcard of before 1917) and from the north (1913).

Measured: the plan. Estimated from the photographs, by the people and the portico's width: 10 m to the eaves, 12.8 m to the
ridge and the pediment's tip, columns to 8.4 m, the porch 0.9 m high. The west side is seen only from above and is plain.

`along` runs 340 degrees, along the front from south to north; `out` runs 70 degrees, to the garden. Origin: the front's
south corner.
"""


def draw(h):
    s = h.site(339.9, 51.760103, 55.101613)
    part, box = h.part, s.box
    L, D, E, R = 50.6, -14.0, 10.0, 12.8
    m, w, f = 25.2, 6.65, 1.7
    p = []

    def lean(pts, base, top, rise, way):
        q = part(s.ring(pts), base, top, rise, 'skillion')
        q[5] = way % 360
        p.append(q)
    p.append(part(box(-.12, L + .12, D - .12, .12), 0, .9))
    p.append(part(box(0, L, D, 0), .9, E))
    p.append(part(box(-.4, L + .4, D - .4, .4), E - .5, E))
    # hipped roof
    c, x0, x1, y0, y1 = D / 2, -.4, L + .4, D - .4, .4
    r0, r1 = x0 + 7.4, x1 - 7.4
    lean([(x0, y1), (x1, y1), (r1, c), (r0, c)], E, R, R - E, 69.9)
    lean([(x0, y0), (x1, y0), (r1, c), (r0, c)], E, R, R - E, 249.9)
    lean([(x0, y0), (x0, y1), (r0, c)], E, R, R - E, 159.9)
    lean([(x1, y0), (x1, y1), (r1, c)], E, R, R - E, 339.9)
    # the portico: porch, columns, beam, pediment; steps
    p.append(part(box(m - w, m + w, 0, f + .2), 0, .9))
    for x in (-6.0, -4.6, -1.7, 1.7, 4.6, 6.0):
        p.append(part(s.circle(m + x, f - .55, .48, 12), .9, 8.4))
    p.append(part(box(m - w, m + w, 0, f), 8.4, E))
    p.append(part(box(m - w - .3, m + w + .3, 0, f + .3), E - .35, E))
    lean([(m, c), (m, f + .3), (m - w - .3, f + .3), (m - w - .3, c)], E, R, R - E, 159.9)
    lean([(m, c), (m, f + .3), (m + w + .3, f + .3), (m + w + .3, c)], E, R, R - E, 339.9)
    for i in range(3):
        p.append(part(box(m - 3.6, m + 3.6, f + .2 + .45 * i, f + .65 + .45 * i), 0, .68 - .22 * i))
    # the flat pilasters of the two wings
    for k in range(6):
        for x in (.45 + 3.45 * k, L - .45 - 3.5 * k):
            p.append(part(box(x - .4, x + .4, 0, .22), .9, E - .5))
    for a, b in ((8, -7), (14, -6), (36, -6), (42, -7)):
        p.append(part(box(a - .4, a + .4, b - .3, b + .3), R - .8, R + .7))
    return {
        'o': [s.ring([(0, D), (L, D), (L, 0), (m + w, 0), (m + w, f), (m - w, f), (m - w, 0), (0, 0)])],
        'p': p,
        'v': 275,
        'g': ['.....#.....',
              '...#####...',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###.#.#.###',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }

"""National Museum of Yemen, Sana'a: the palace in the court off Tahrir Square, banded stone below and brick above, with a
gate tower standing out of its east front over two arches; the half north of the tower is a storey higher.

Sources: Esri World Imagery, nine dates between 2020 and 2026, looked at from different angles (the plan); photographs of
the east front from the south-east (Asharq Al-Awsat, August 2025) and through the court's gate (Yemen Times, 2006).

Measured: the plan, 28.3 x 14.8 m, with the tower 7.5 m wide and 5.5 m deep, within about 1.5 m: the pictures lean, so
the foot of the walls was found from two of them. Scaled from the photographs: 17 m to the parapet of the south half and
the tower, 20.8 m for the north half. Estimated: the arches (5 m high), the lower roof on the west side, and the west
and north sides, seen only from above. The free-standing gate east of the court is not drawn.

`along` runs 336 degrees, along the east front from south to north; `out` runs 66 degrees, into the court. Origin: the
south-east corner.
"""


def draw(h):
    s = h.site(336.2, 15.355798, 44.206024)
    part, box = h.part, s.box
    L, D, T = 28.3, -14.8, 5.5
    a, b = 9.6, 17.1                    # the tower's two sides
    low, high = 16.0, 19.8              # roofs; the parapets stand a metre higher
    p = [
        part(box(0, a, D + 4.2, 0), 0, low),
        part(box(0, 3, D, D + 4.2), 0, low),
        part(box(3, a + 3, D, D + 4.2), 0, 13.0),
        part(box(a, L, D + 4.2, 0), 0, high),
        part(box(a + 3, L, D, D + 4.2), 0, high),
    ]
    # the gate tower: four piers, the arches closing in steps between them, the rooms above
    w = 1.5
    for x0, x1 in ((a, a + w), (b - w, b)):
        for y0, y1 in ((0, 1.0), (T - w, T)):
            p.append(part(box(x0, x1, y0, y1), 0, 5.0))
    for i, k in enumerate((.35, 1.1)):
        z0, z1 = 3.6 + .7 * i, 4.3 + .7 * i
        p += [part(box(a + w, a + w + k, T - w, T), z0, z1), part(box(b - w - k, b - w, T - w, T), z0, z1)]
        for x0, x1 in ((a, a + w), (b - w, b)):
            p += [part(box(x0, x1, 1.0, 1.0 + k * .6), z0, z1), part(box(x0, x1, T - w - k * .6, T - w), z0, z1)]
    p.append(part(box(a, b, 0, T), 5.0, low))

    def rail(x0, x1, y0, y1, z, sides='nsew'):
        t = .35
        for c, q in (('s', (x0, x0 + t, y0, y1)), ('n', (x1 - t, x1, y0, y1)), ('w', (x0, x1, y0, y0 + t)), ('e', (x0, x1, y1 - t, y1))):
            if c in sides:
                p.append(part(box(*q), z, z + 1.0))
    rail(0, a, D, 0, low, 'se')
    rail(a, b, 0, T, low, 'sne')
    rail(a, L, D, 0, high)
    # the white bands under the brick storeys
    for x0, x1, y0, y1, z in ((-.15, a, D, .15, 12.0), (a - .15, b + .15, 0, T + .15, 12.0), (b, L + .15, D, .15, 12.0),
                              (a - .1, L + .15, D, .15, 15.8)):
        p.append(part(box(x0, x1, y0, y1), z, z + .6))
    # the small cones on the corners of the high part
    for x, y in ((a + .3, -.3), (L - .3, -.3)):
        p.append(part(s.circle(x, y, .4, 10), high + 1, high + 2.2, 1.2, 'cone'))
    return {
        'o': [s.ring([(0, D), (L, D), (L, 0), (b, 0), (b, T), (a, T), (a, 0), (0, 0)])],
        'p': p,
        'v': 280,
        'g': ['....#.#.#.#',
              '....#######',
              '#.#.#######',
              '#####.#.#.#',
              '#.#.#######',
              '#####.#.#.#',
              '#.#.#######',
              '###########',
              '#####...###',
              '#####...###',
              '#####...###'],
    }

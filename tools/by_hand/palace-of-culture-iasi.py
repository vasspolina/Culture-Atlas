"""Palace of Culture, Iași (Ion D. Berindei, 1906 to 1925), built as the Palace of Justice and Administration; it holds the
Moldova National Museum Complex.

Position and plan: OpenStreetMap relation 399268 with its two courts, and way 1126933586, the clock tower, 55 m high there.
The satellite view (Esri World Imagery) agrees with both and shows the roofs. Photographs seen (Wikimedia Commons, from the
air, both from the north): "Palatul Culturii Aerial.jpg" and "Palatul Culturii Iasi - Aerial.jpg".

Measured on the map: the plan, the courts, the tower and the two gate towers at the front corners. Mapped: the tower's 55 m.
Estimated against the tower in the photographs: eaves at 18 m, ridges at 25 m, the two gabled pavilions of the front to 29 m,
the corner towers' steep roofs to 32 and 33 m, the middle of the back to 34 m, the clock tower's parapet at 33 m.

`along` runs east-north-east (bearing 68.5) along the front; `out` runs south-south-east, so the front, on the square, is at
negative out.
"""


def draw(h):
    s = h.site(68.5)
    part, box = h.part, s.box
    p = []
    # The wings round the two courts.
    p.append(part(box(-70.9, 65.9, -21.0, -3.1), 0, 24.5, 6.5, 'hipped'))
    p.append(part(box(-70.4, -44, -20, 43.5), 0, 25.0, 7.0, 'hipped'))
    p.append(part(box(36.7, 66.1, -20, 43.5), 0, 25.0, 7.0, 'hipped'))
    p.append(part(box(-70.4, 66.1, 31, 43.5), 0, 24.0, 6.0, 'hipped'))
    # Between the courts: the great hall under its pointed roofs, and the high pavilion at the back.
    p.append(part(box(-17.4, 10.4, -4, 20), 0, 27.0, 9.0, 'pyramidal'))
    p.append(part(box(-17.4, 10.4, 16, 44.5), 0, 20.0))
    p.append(part(box(-17.4, -3.6, 18, 44.5), 20.0, 33.5, 13.0, 'hipped'))
    p.append(part(box(-3.6, 10.4, 18, 44.5), 20.0, 33.5, 13.0, 'hipped'))
    # The front: end pavilions a little forward, each with a gabled middle under a tall roof.
    for c in (-51.6, 46.8):
        p.append(part(box(c - 11, c + 11, -22.2, -6), 0, 28.5, 10.0, 'mansard'))
        p.append(part(box(c - 5.5, c + 5.5, -23.2, -14), 0, 22.0))
        for k in range(4):
            w = 4.6 - 1.25 * k
            p.append(part(box(c - w, c + w, -23.2, -21.6), 22.0 + 1.8 * k, 23.8 + 1.8 * k))
    for c in (-67.5, 62.5):
        p.append(part(box(c - 3.4, c + 3.4, -22.2, -14), 0, 28.0, 9.5, 'pyramidal'))
    # The gate towers at the front corners.
    p.append(part(box(-83.2, -70.6, -13.9, 1.8), 0, 19.5))
    p.append(part(box(-82.4, -71.4, -12.8, 0.7), 19.5, 33.0, 13.0, 'hipped'))
    p.append(part(box(66, 79.1, -12.5, -1.6), 0, 19.5))
    p.append(part(box(66.8, 78.3, -12.2, -1.9), 19.5, 33.0, 13.0, 'hipped'))
    # The towers at the back corners.
    for a0, a1 in ((-71.4, -60.4), (56, 67)):
        p.append(part(box(a0, a1, 33.5, 44.5), 0, 19.5))
        p.append(part(box(a0 + .6, a1 - .6, 34.1, 43.9), 19.5, 32.0, 12.5, 'hipped'))
    # The clock tower: shaft, parapet with four pinnacles, steep roof cut off at a small platform, and its spike.
    a0, a1, o0, o1 = -9.5, 2.4, -32.5, -20.6
    p.append(part(box(a0 + .5, a1 - .5, o0 + .5, o1 - .5), 0, 30.0))
    p.append(part(box(a0 - .4, a1 + .4, o0 - .4, o1 + .4), 30.0, 33.0))
    for x in (a0 + .8, a1 - .8):
        for y in (o0 + .8, o1 - .8):
            p.append(part(s.circle(x, y, 1.2, 8), 28.0, 40.0, 5.0, 'cone'))
    mx, my = (a0 + a1) / 2, (o0 + o1) / 2
    for i in range(6):
        w = 4.7 - 0.62 * i
        p.append(part(box(mx - w, mx + w, my - w, my + w), 33.0 + 2.9 * i, 35.9 + 2.9 * i))
    p.append(part(box(mx - .5, mx + .5, my - .5, my + .5), 50.4, 55.0))
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '#...#.#...#',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#']
    o = [s.ring([(-70.9, -22.2), (-70.9, -13.9), (-83.2, -13.9), (-83.2, 1.8), (-70.4, 1.8), (-70.4, 43.5), (66.1, 43.5), (66.1, -1.6),
                 (79.1, -1.6), (79.1, -12.5), (65.9, -12.5), (65.9, -22.2), (2.4, -22.2), (2.4, -32.5), (-9.5, -32.5), (-9.5, -22.2)])]
    # Seen from the square, looking south-south-east at the front.
    return {'o': o, 'p': p, 'v': 158, 'g': mark}

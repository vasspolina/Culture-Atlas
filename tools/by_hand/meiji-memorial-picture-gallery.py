"""Meiji Memorial Picture Gallery (1926): a long symmetrical stone building with a domed tower over the entrance hall.

Plan and heights are measured from the city's 3D model (Project PLATEAU, roofs in detail), checked against the aerial picture of
Japan's mapping agency and OpenStreetMap's outline, which gives 31.7 m to the top of the dome. Wings 14.5 m, end pavilions 16.3 m,
centre 16.7 and 18.5 m, tower 27.2 m, stairs 3.7 m. The model differs by up to 1 m between the two wings; they are drawn alike, as
the photographs show them. The three tall openings of the front are measured on a square-on photograph; their depth is estimated.
Closed for building works until 2027; it is drawn as it stood before them. The pond and forecourt are left out.
`along` runs east-north-east (68.2 degrees) with the front, `out` south-south-east from it to the ginkgo avenue.
"""

def draw(h):
    s = h.site(68.2, 35.678775, 139.717646)
    FRONT, BACK = 158.2, 338.2

    def fall(ring, base, top, way):
        q = h.part(ring, base, top, round(top - base, 2), 'skillion')
        q[5] = way
        return q

    p = [
        # The centre: a broad body, a higher block through it, and the tower with its dome.
        h.part(s.ring([(-14.5, -16.8), (12.2, -16.8), (12.2, 13.6), (11.1, 13.6), (11.1, 14), (-13.7, 14), (-13.7, 13.6), (-14.5, 13.6)]), 0, 16.7),
        h.part(s.box(-9.9, 7.5, -17.7, 14), 0, 18.5),
        h.part(s.box(-13.7, -6.3, 14, 17.4), 0, 16.7),
        h.part(s.box(3.9, 11.1, 14, 17.4), 0, 16.7),
        h.part(s.box(-9.9, -6.3, 14, 18.3), 0, 18.5),
        h.part(s.box(3.9, 7.5, 14, 18.3), 0, 18.5),
        h.part(s.box(-6.3, 3.9, 14, 18.3), 13.2, 18.5),          # over the three openings
        h.part(s.box(-3.7, -2.5, 16.3, 17.9), 3.7, 13.2),        # the piers between them
        h.part(s.box(0.1, 1.3, 16.3, 17.9), 3.7, 13.2),
        h.part(s.ring([(-9.9, -7.6), (-7.6, -9.9), (4.9, -9.9), (7.2, -7.6), (7.2, 4.8), (4.9, 7.1), (-7.6, 7.1), (-9.9, 4.8)]), 18.5, 27.2),
        h.part(s.circle(-1.3, -1.3, 7.6, 40), 27.2, 31.7, 4.2, 'dome'),
        # The front stairs between their stone blocks.
        h.part(s.box(-10.1, 7.5, 14, 22), 0, 3.7),
        fall(s.box(-10.3, 7.7, 22, 29.1), 0, 3.7, FRONT),
        h.part(s.box(-13.7, -10.1, 17.4, 22), 0, 4.9),
        h.part(s.box(7.5, 11.1, 17.4, 22), 0, 4.9),
        h.part(s.box(-13.2, -10.3, 22, 28.2), 0, 3.8),
        h.part(s.box(7.7, 10.6, 22, 28.2), 0, 3.8),
    ]
    c = -1.15                                      # the middle of the front; each side is the other's mirror
    for g in (-1, 1):
        def box(x0, x1, o0, o1):
            return s.box(*sorted((c + g * x0, c + g * x1)), o0, o1)
        p += [
            h.part(box(13.3, 40.1, -8.1, 5.6), 0, 14.5),         # the wing
            h.part(box(13.3, 40.1, -4.8, 2.8), 14.5, 16.6, 2.1, 'gabled'),  # its long skylight roof
            h.part(box(40.1, 52.5, -15.1, 12.2), 0, 16.3),       # the end pavilion
            h.part(box(42.8, 49.8, -14, 11.1), 16.3, 17.2, 0.9, 'gabled'),
            h.part(box(52.5, 56.4, -7.7, 4.6), 0, 12.8),         # its porch, with a landing and two flights of stairs
            h.part(box(56.4, 61, -4, 1), 0, 4.1),
            h.part(box(61, 62, -4.3, 1.2), 0, 5.3),
            fall(box(56.4, 61, 1, 6), 0, 4.1, FRONT),
            fall(box(56.4, 61, -9.2, -4), 0, 4.1, BACK),
        ]
    half = [(62, -4.3), (61, -4.3), (61, -9.2), (56.4, -9.2), (56.4, -7.7), (52.5, -7.7), (52.5, -15.1), (40.1, -15.1), (40.1, -8.1), (13.3, -8.1), (13.3, -16.8)]
    front = [(13.3, 13.6), (12.3, 13.6), (12.3, 28.2), (9, 28.2), (9, 29.1)]
    east = half[::-1] + [(62, 1.2), (61, 1.2), (61, 6), (56.4, 6), (56.4, 4.6), (52.5, 4.6), (52.5, 12.2), (40.1, 12.2), (40.1, 5.6), (13.3, 5.6)] + front
    o = [(c + x, y) for x, y in east] + [(c - x, y) for x, y in east[::-1]]
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '##.#####.##',
            '###########',
            '####.#.####',
            '####.#.####',
            '####.#.####']
    return {'o': [s.ring(o)], 'p': p, 'v': 338, 'g': mark}

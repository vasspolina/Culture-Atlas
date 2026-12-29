"""Palladio Museum, Vicenza: Palazzo Barbaran da Porto, designed by Andrea Palladio in 1569 and built 1570-1575.

A front of nine bays on Contra' Porti: Ionic half columns below, Corinthian above, a heavy cornice over each, and a plain
attic on top. The two orders turn the corner for two bays on Contra' Riale. Behind it the wings close round a courtyard.

Measured: the outline and the court from OpenStreetMap; the roofs (hipped front and north wing, the south wing sloping down
to the court from its high south wall) from Esri's aerial picture. Seen in photographs: both fronts from the street, and the
court with a loggia of two orders in an old photograph (Flickr).
Estimated: every height, from a bay of about 3.4 m and people standing by the columns: 8.4 m to the first cornice, 14.9 m
to the second, 16.6 m with the attic; which stretch of the court's south side the loggia takes; the wall closing the west.

`along` runs south with Contra' Porti from the corner; `out` runs west, away from that street.
"""


def draw(h):
    s = h.site(160, 45.548611, 11.545556)
    part = h.part
    c1, c2, top = 8.4, 14.9, 16.6
    f = lambda a: 2.7 - 0.5 * a / 32            # the line of the street front
    main = [(0.5, 2.7), (32.4, 2.2), (32.9, 19.4), (-1.6, 19.4), (-1.1, 12.6), (-0.3, 12.6)]
    north = [(-1.7, 19), (7.2, 19), (5.3, 41.5), (-3.8, 41)]
    south = [(25.6, 19.4), (32.9, 19.4), (33.2, 16.6), (39.6, 16.1), (40.2, 25.7), (36.4, 26.1), (37.6, 35.3), (28.9, 37.2), (25.4, 38.1)]
    p = [part(s.ring(main), 0, c2),
         part(s.ring([(1.0, 3.3), (32.2, 2.8), (32.9, 19.4), (-1.0, 19.4)]), c2, top),
         part(s.box(0.6, 32.6, 2.8, 19.6), top, top + 3.0, 3.0, 'hipped'),
         part(s.ring(north), 0, top - 0.6),
         part(s.ring([(-1.7, 12), (7.2, 12), (5.3, 41.5), (-3.8, 41)]), top - 0.6, top + 1.6, 2.2, 'hipped'),
         part(s.ring(south), 0, 14.0),
         [[s.ring([(22.4, 19.4)] + south[1:-1] + [(28.9, 37.2), (22.2, 38.7)])], 14.0, 17.0, 3.0, 'skillion', 340, 0]]
    # The two cornices, along the street and round the corner.
    for z, t, d in ((c1, 1.3, 0.8), (c2, 1.1, 0.9)):
        p.append(part(s.ring([(-d + 0.4, f(0) - d), (32.4, f(32.4) - d), (32.4, 3.4), (1.2, 3.4), (0.6, 10.6), (-d + 0.1, 10.6)]), z - t, z))
    # The half columns: ten to a storey on the street, two more round the corner.
    for i in range(10):
        a = 0.8 + i * 31.0 / 9
        for w, z0, z1 in ((0.42, 0, c1 - 1.3), (0.34, c1, c2 - 1.1)):
            p.append(part(s.circle(a, f(a) - 0.3, w, 10), z0, z1))
    for o in (6.4, 10.0):
        for w, z0, z1 in ((0.42, 0, c1 - 1.3), (0.34, c1, c2 - 1.1)):
            p.append(part(s.circle(0.0, o, w, 10), z0, z1))
    # The loggia on the court: a floor, a beam under the roof, and two storeys of columns.
    p.append(part(s.ring([(22.5, 19.4), (25.6, 19.4), (25.4, 38.1), (22.2, 38.7)]), 6.6, 7.6))
    p.append(part(s.ring([(22.5, 19.4), (25.6, 19.4), (25.4, 38.1), (22.2, 38.7)]), 13.0, 14.0))
    for i in range(6):
        for z0, z1 in ((0, 6.6), (7.6, 13.0)):
            p.append(part(s.circle(23.0, 20.6 + i * 3.4, 0.35, 10), z0, z1))
    # The wall that closes the court on the west.
    p.append(part(s.ring([(5.4, 40.2), (22.2, 38.1), (22.2, 38.7), (5.3, 40.9)]), 0, 5.0))
    # The tall brick chimney over the corner.
    p.append(part(s.box(3.4, 4.6, 8.0, 9.4), top, top + 3.2))
    ring = s.ring([(0.5, 2.6), (32.4, 2.2), (32.7, 8.2)] + south[2:-1] + [(22.2, 38.7), (5.3, 41.5), (-3.8, 41), (-1.3, 12.6), (-0.3, 12.6)])
    # Its mark: the attic, two storeys of columns, a cornice over each.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The street front and the corner, from the north-east.
    return {'o': [ring], 'p': p, 'v': 222, 'g': mark}

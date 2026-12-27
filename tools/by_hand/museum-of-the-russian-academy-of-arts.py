"""Research Museum of the Russian Academy of Arts, Universitetskaya naberezhnaya 17, Saint Petersburg: the Academy's own
building, which the museum shares with the Academy and its institute. Architects by OpenStreetMap: Jean-Baptiste Vallin de
la Mothe and Alexander Kokorinov, 1764-1788. A rectangle round a great circular court, with four small courts in the
corners, a domed pavilion with a seated Minerva in the middle of the river front and the church dome behind.

The plan is OpenStreetMap's (138 x 119 m, the round court 54 m across). No height was found published. The heights are
worked out from love-gorod.ru's photograph of the river front taken across the Neva, with the mapped length of the
front as the scale: cornice 21.4 m, attic 23 m, roof ridge about 25 m, dome 30.6 m, top of the Minerva about 36 m. The
garden side was seen in two photographs from the ground; its dome (about 32 m, the cross 36 m) is less certain. The roofs
round the courts are placed from Esri's satellite picture and kept at one height, an estimate.
`along` runs up the river front from south-west to north-east (59.7 degrees); `out` runs south-east, to the river.
"""


def draw(h):
    s = h.site(59.7, 59.937451, 30.290244)
    part, box = h.part, s.box
    m = 3.0                                           # the middle of the front
    a0, a1, b0, b1 = -66, 71.9, -103.7, 15.6

    def ground(d=0, portico=20.2):
        """The mapped outline, moved out by d metres (in, if d is below nought)."""
        f, r = 11.9 + d, -92.3 - d
        half = [(9.6 + d, portico + d), (9.6 + d, 17.7), (10.6 + d, 17.3 + d), (11.6 + d, 16.3 + d), (12 + d, 14.4 + d)]
        front = [(m + x - 3, y) for x, y in reversed(half)]
        left = [(2 * m - x, y) for x, y in reversed(front)]
        return ([(a0 - d, b0 - d), (a0 - d, b1 + d), (-50.1 + d, b1 + d), (-50.1 + d, f), (left[0][0], f)] + left + front
                + [(front[-1][0], f), (56.1 - d, f), (56.1 - d, b1 + d), (a1 + d, b1 + d), (a1 + d, b0 - d),
                   (56.1 - d, b0 - d), (56.1 - d, r), (14.4 + d, r), (14.4 + d, -98.6 - d), (-8.3 - d, -98.6 - d),
                   (-8.3 - d, r), (-50.1 + d, r), (-50.1 + d, b0 - d)])

    def courts(d=0):
        """The round court and the four small ones, each d metres wider."""
        out = [s.circle(4.2, -45.2, 27.2 + d, 48)]
        for x0, x1 in ((-51, -31.7), (40, 59.2)):
            c = (x0 + x1) / 2
            for y0, y1, y2 in ((-10.6, -32, -36.7), (-75.8, -54.2, -49.6)):
                k = 1 if y0 > y1 else -1
                out.append(s.ring([(x0 - d, y0 + k * d), (x1 + d, y0 + k * d), (x1 + d, y1 + 3 * k), (x1 - 3, y1 - k * d),
                                   (c + 5.4 + d, y1 - k * d), (c + 5.4 + d, y2 - k * d), (c - 5.4 - d, y2 - k * d),
                                   (c - 5.4 - d, y1 - k * d), (x0 + 3, y1 - k * d), (x0 - d, y1 + 3 * k)]))
        return out

    def ringed(pts, d, base, top):
        q = part(s.ring(pts), base, top)
        q[0] += courts(d)
        return q

    c = 21.4
    p = [
        ringed(ground(0.25), 0, 0, 8.2),                       # the rusticated ground floor
        ringed(ground(0, 18.2), 0, 8.2, 18.9),                 # two floors with the giant order; the portico stands open
        ringed(ground(0.1), 0, 18.9, 20.7),
        ringed(ground(1.0), 0, 20.7, c),                       # cornice
        ringed(ground(-1.0, 14), 0.8, c, 23),                  # attic
        ringed([(a0 + 5, b0 + 5), (a0 + 5, 9), (a1 - 5, 9), (a1 - 5, b0 + 5)], 2.6, 23, 24.1),   # low metal roofs, in two steps
        ringed([(a0 + 6.6, -98), (a0 + 6.6, 5), (a1 - 6.6, 5), (a1 - 6.6, -98)], 4.4, 24.1, 25),
    ]
    # Columns: the river portico, the corner pavilions of the river front, the garden portico.
    for x in (-2.6, 1.1, 4.9, 8.6):
        p.append(part(s.circle(x, 19.4, 0.7, 12), 8.2, 18.9))
    for x0 in (-65, 57.2):
        for i in range(4):
            p.append(part(s.circle(x0 + i * 4.55, 15.7, 0.65, 10), 8.2, 18.9))
    for x in (-5.4, 0.2, 5.9, 11.5):
        p.append(part(s.circle(x, -99, 0.7, 12), 8.2, 18.9))
    # The pavilion on the river: pediment, a stepped attic with hollowed corners, a skirt roof, the dome and the Minerva.
    q = part(box(m - 7.4, m + 7.4, 13, 21.2), c, 24.4, 3.0, 'gabled')
    q[6] = 1
    p.append(q)

    def hollow(w, y0, y1, k):
        y = (y0 + y1) / 2
        d = (y1 - y0) / 2
        one = [(w - k, d), (w - k * 0.85, d - k * 0.6), (w - k * 0.5, d - k * 0.9), (w, d - k)]
        pts = one + [(x, -z) for x, z in reversed(one)]
        pts += [(-x, -z) for x, z in one] + [(-x, z) for x, z in reversed(one)]
        return s.ring([(m + x, y + z) for x, z in pts])

    p += [
        part(hollow(10.2, -4, 17.2, 4), c, 23.8),
        part(hollow(8.4, -1.6, 15.2, 3.2), 23.8, 26.2),
        part(hollow(8.9, -2.1, 15.7, 3.2), 26.2, 26.6),
        part(hollow(8.1, -1.3, 14.9, 2.8), 26.6, 27.4),
        part(hollow(7.4, -0.6, 14.2, 2.4), 27.4, 28.2),
        part(s.circle(m, 6.8, 6.7), 28.2, 30.6, 2.4, 'dome'),
        part(s.circle(m, 6.8, 1.7, 20), 29.6, 31.5),
        part(s.circle(m, 6.8, 1.5, 10), 31.5, 33.6, 1.2, 'cone'),       # Minerva, seated, with a child at her knee
        part(s.circle(m, 6.8, 0.75, 10), 32.6, 34.9),
        part(s.circle(m, 6.8, 0.4, 8), 34.9, 36, 0.6, 'dome'),
        part(box(m - 1.8, m - 0.9, 6.3, 7.3), 31.5, 33.4),
    ]
    # The garden side: pediment, attic in two steps, the church dome with its cross.
    q = part(box(m - 10, m + 10, -99.8, -92), c, 25, 3.6, 'gabled')
    q[6] = 1
    p.append(q)
    p += [
        part(box(m - 11, m + 11, -96, -79.5), c, 24.2),
        part(s.ring([(m + x, -88 + y) for x, y in ((-9.4, -5), (-6, -8), (6, -8), (9.4, -5), (9.4, 5), (6, 8), (-6, 8), (-9.4, 5))]), 24.2, 26.6),
        part(s.circle(m, -88.3, 7.1, 8), 26.6, 32.2, 5.4, 'dome'),
        part(s.circle(m, -88.3, 0.7, 10), 31.8, 33),
        part(box(m - 0.12, m + 0.12, -88.4, -88.2), 33, 36),
        part(box(m - 0.8, m + 0.8, -88.4, -88.2), 34.6, 34.9),
    ]
    # The two long studio skylights on the river wing.
    for x0, x1 in ((20.5, 37), (-31, -14.5)):
        p.append(part(box(x0, x1, -9.5, -4), 24.1, 26.5, 1.3, 'gabled'))
    # The river front: the long row of columns with the dome and the Minerva in the middle.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(ground())] + courts(), 'p': p, 'v': 330, 'g': mark}

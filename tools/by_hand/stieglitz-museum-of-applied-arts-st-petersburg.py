"""Stieglitz Museum of Applied Arts, Solyanoy pereulok 15, Saint Petersburg: the museum built beside Baron Stieglitz's
drawing school in 1885-1896, architect Maximilian Messmacher (dates and name by Russian Wikipedia and city guides).

The plan is OpenStreetMap's: the front on the lane, 64 m long, two small courts behind it and the great exhibition hall
under its glass roof at the back. Published: the hall is 34 x 17 m and 22 m high inside (Russian Wikipedia).
The front's heights are worked out from a head-on photograph (moyway.ru) with the mapped width of the middle projection,
15.4 m, as the scale: cornice 17.4 m, pediment 21.9 m, the winged figure on it 23.2 m. The green roof's top (26.5 m) and
the glass roof's (break about 25 m, ridge 27.5 m) are reckoned from oblique photographs by love-gorod.ru and from Esri's
satellite picture, and are less sure. The back parts, round the hall's north end and to the south-west, are known only
from the satellite picture; their heights are guesses.
`along` runs up the lane a little west of north (356.5 degrees); `out` runs east, towards the lane.
"""


def draw(h):
    s = h.site(356.5, 59.943, 30.341)
    part, box = h.part, s.box
    m = -0.6                                                  # the middle of the front
    courts = [s.box(5.9, 16.5, -14.5, -4), s.box(-18.3, -8.1, -14.5, -4)]

    def front(d=0):
        """The street wing with the blocks round the two courts, moved out by d metres on the street side."""
        return [(-28.9, -19.1), (-28.9, 0.6), (-33.2 - d, 0.6), (-33.2 - d, 12.3 + d), (-27 + d, 12.3 + d), (-27 + d, 11.2 + d), (-12.1 - d, 11.2 + d), (-12.1 - d, 12.7 + d),
                (-8.3 - d, 12.7 + d), (-8.3 - d, 14 + d), (7.1 + d, 14 + d), (7.1 + d, 12.8 + d), (10.6 + d, 12.8 + d), (10.6 + d, 11.4 + d),
                (25.4 - d, 11.4 + d), (25.4 - d, 12.3 + d), (30.9 + d, 12.3 + d), (30.9, -19.1)]

    def ringed(pts, base, top):
        q = part(s.ring(pts), base, top)
        q[0] += courts
        return q

    p = [
        ringed(front(0.25), 0, 1.9),                          # granite base
        ringed(front(), 1.9, 8.2),
        ringed(front(0.3), 8.2, 8.7),                         # string course
        ringed(front(-0.2), 8.7, 14.8),
        ringed(front(0), 14.8, 16.2),                         # frieze with the artists' names
        ringed(front(0.7), 16.2, 16.9),                       # cornice
        # The great hall and the lower parts at the back.
        part(box(-28.9, 14.5, -47.4, -19.1), 0, 19),
        part(box(14.5, 30.9, -47.4, -19.1), 0, 15),
        part(box(-33.2, -28.9, -47, -19.1), 0, 12),
        part(box(-46.4, -33.2, -52, -47), 0, 9),
        part(box(-46.4, -37, -47, -33.5), 0, 9),
    ]
    # The glass roof: curved sides, then a low hipped top.
    a0, a1, b0, b1 = -27, 14, -46.6, -20
    for i, (d, z) in enumerate(((0, 20.6), (0.6, 22.2), (1.6, 23.6), (3.2, 25))):
        p.append(part(box(a0 + d, a1 - d, b0 + d, b1 - d), (19, 20.6, 22.2, 23.6)[i], z))
    p.append(part(box(a0 + 3.2, a1 - 3.2, b0 + 3.2, b1 - 3.2), 25, 27.5, 2.5, 'hipped'))
    # Pitched roofs of the blocks between and beside the courts; low roofs behind the balustrade.
    for x0, x1 in ((-28.3, -18.6), (-7.8, 5.6), (17, 30)):
        p.append(part(box(x0, x1, -18.6, -3.4), 16.9, 19.4, 2.5, 'gabled'))
    for x0, x1 in ((-28.3, -12.4), (10.9, 30)):
        p.append(part(box(x0, x1, -3.4, 9.4), 16.9, 18.6, 1.7, 'hipped'))
    # Balustrades between the middle and the end bays, and the end bays' round-headed pediments.
    for x0, x1 in ((-26.6, -12.8), (11.3, 25)):
        p.append(part(box(x0, x1, 11, 11.4), 16.9, 17.9))
    for x0, x1 in ((-33.6, -26.8), (25.2, 31.4)):
        c = (x0 + x1) / 2
        p.append(part(box(x0, x1, 7.5, 12.4), 16.9, 17.9))
        for k, z in ((1, 18.4), (0.85, 18.9), (0.6, 19.3)):
            w = (x1 - x0) / 2 * k
            p.append(part(box(c - w, c + w, 11, 12.9), 16.9, z))
    # The middle: four columns, frieze, pediment and winged figure.
    for x in (-7.3, -2.9, 1.7, 6.1):
        p.append(part(s.circle(x, 14.2, 0.45, 10), 9, 15))
    p.append(part(box(-8.4, 7.2, 8, 14.2), 16.2, 17.2))
    q = part(box(-9.1, 7.9, 8.5, 15), 17.2, 21.9, 4.5, 'gabled')
    q[6] = 1
    p.append(q)
    p.append(part(s.circle(m, 14.2, 0.55, 10), 21.6, 22.6))
    p.append(part(box(m - 1.0, m + 1.0, 14, 14.4), 22.4, 23.2))
    # The green domed roof over the middle, square in plan, on its own attic, with an iron cresting.
    p.append(part(box(-12.3, 10.8, -1, 12), 16.9, 19.6))
    p.append(part(box(-12.7, 11.2, -1.4, 12.4), 19.6, 20.1))
    z = 20.1
    for d, t in ((0.3, 21.9), (0.9, 23.4), (1.9, 24.7), (3.2, 25.7)):
        p.append(part(box(-12.1 + d, 10.6 - d, -0.8 + d, 11.8 - d), z, t))
        z = t
    p.append(part(box(-9, 7.5, 2.2, 8.8), 25.7, 26.5))
    for y in (2.5, 8.4):
        p.append(part(box(-6.5, 5, y, y + 0.1), 26.5, 27.3))
    p.append(part(box(-1.8, 0.6, 13.8, 14.8), 0, 7.4))        # the doorway
    outline = front()[:-1] + [(30.9, -47.4), (-25.3, -47.4), (-25.3, -52), (-46.4, -52), (-46.4, -33.5), (-37, -33.5),
                              (-37, -47), (-33.2, -47)]
    # The pediment with its winged figure before the domed roof, arched windows below.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..##.#.##..',
            '.##.....##.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(outline)] + courts, 'p': p, 'v': 267, 'g': mark}

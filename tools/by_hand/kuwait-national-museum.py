"""Kuwait National Museum, Gulf Road, Kuwait City (Michel Ecochard; begun 1977, in this building since 1983).

Long halls roofed in rows of concrete vaults stand like a pinwheel round a garden, and a flat open steel frame hung with
sheet-metal shades covers the garden above their roofs. A planetarium dome stands apart towards the Gulf Road, and a row
of low barrel-vaulted offices closes the south-west side.

The plan is read from Esri's satellite pictures turned square to the building, with OpenStreetMap's outlines for the
place on the ground: vaults about 7.2 m apart, frame about 76 x 66 m, dome 26 m across. OpenStreetMap gives the halls
15 m and the frame 18 to 20 m; the shadows on the satellite picture agree with about 15 m for the halls and make the
dome a little higher (16.5 m). Photographs seen: the court with one of the frame's four-legged concrete supports, the
north-east entrance, the halls and the dome from the Gulf Road at night. Estimated: the low links (8.5 m), the offices
(7.5 m), and where the four supports stand (one was seen). The shades are drawn as strips and
only every second beam is drawn. The tents,
the parking and the plain blocks to the south-east are left out.
`along` runs north-east (48.6 degrees), `out` south-east, away from the Gulf Road.
"""


def draw(h):
    s = h.site(48.6, 29.373056, 47.966667)
    part, box = h.part, s.box
    p = []

    def hall(a0, a1, o0, o1, n, across, wall=12.6, top=15.0):
        """A hall under n vaults side by side; across: the vaults run along `out`."""
        p.append(part(box(a0, a1, o0, o1), 0, wall))
        lo, hi = (a0, a1) if across else (o0, o1)
        w = (hi - lo) / n
        for i in range(n):
            u, v = lo + i * w + 0.35, lo + (i + 1) * w - 0.35
            b = box(u, v, o0 - 0.6, o1 + 0.6) if across else box(a0 - 0.6, a1 + 0.6, u, v)
            p.append(part(b, wall, top, top - wall - 0.6, 'round'))

    hall(21, 95, -74.5, -43, 10, True)            # north-west hall, along the Gulf Road
    hall(64.5, 95, -7, 55.5, 9, False)            # north-east hall
    hall(-37, -5, -58, -6.5, 7, False)            # south-west hall
    hall(-36.5, 0, 26, 56.5, 5, True)             # south-east hall, west part
    hall(20.5, 43, 20, 49, 3, True)               # and its east part
    p.append(part(box(0, 20.5, 29.5, 48.5), 0, 10.5))
    # The low links between the halls: barrel vaults side by side, with free ends of different lengths.
    for i, end in enumerate((-13, -15.5, -17, -18)):
        p.append(part(box(71 + 7.2 * i, 77.6 + 7.2 * i, -43, end), 0, 8.5, 2.6, 'round'))
    for i, end in enumerate((25, 18, 17.5, 19)):
        p.append(part(box(-38.5 + 7 * i, -32.1 + 7 * i, -6.5, end), 0, 8.5, 2.6, 'round'))
    p.append(part(box(99, 105.5, -33, -18), 0, 4.2, 1.8, 'round'))       # the entrance
    # The planetarium.
    p.append(part(s.circle(-23.7, -75.0, 13.0), 0, 16.5, 13.5, 'dome'))
    p.append(part(box(-25.2, -22.2, -62.5, -58), 0, 4.0))
    # The offices.
    for a0, a1, o0, o1 in ((-70, -62.6, -58, -4), (-62.4, -55, -58, -4), (-65, -57.4, -4, 24), (-52.5, -45, -4, 24),
                           (-70, -62.6, 26, 56), (-62.4, -55, 26, 56)):
        p.append(part(box(a0, a1, o0, o1), 0, 7.5, 2.4, 'round'))
    p.append(part(box(-57.4, -52.5, -3, 23), 0, 4.0))
    # The steel frame: beams both ways and the strips of shades between them.
    a0, a1, o0, o1, z = -14.0, 62.0, -44.5, 21.5, 18.4
    for i in range(8):
        a = a0 + i * (a1 - a0 - 0.4) / 7
        p.append(part(box(a, a + 0.4, o0, o1), z, z + 0.5))
    for i in range(12):
        o = o0 + 0.6 + i * (o1 - o0 - 3.0) / 11
        p.append(part(box(a0, a1, o, o + 1.9), z + 0.5, z + 1.5))
    # Its concrete supports: four legs, a waist, a spreading head.
    for a in (5.0, 43.0):
        for o in (-28.0, 5.0):
            for x in (-1, 1):
                for y in (-1, 1):
                    for r, b, t in ((4.0, 0, 4.2), (2.4, 4.2, 8.4)):
                        p.append(part(box(a + x * r - 0.8, a + x * r + 0.8, o + y * r - 0.8, o + y * r + 0.8), b, t))
            p.append(part(box(a - 2.0, a + 2.0, o - 2.0, o + 2.0), 8.4, 14.2))
            p.append(part(box(a - 3.0, a + 3.0, o - 3.0, o + 3.0), 14.2, z))
    # Its mark: the frame over the row of vaults, with the dome beside them.
    mark = ['....#######',
            '....#.#.#.#',
            '...........',
            '.##........',
            '####.#.#.#.',
            '####.######',
            '####.######',
            '####.#.#.#.',
            '####.######']
    outline = [s.ring([(-70, -58), (-37, -58), (-37, -75), (-23.7, -88), (-10.7, -75), (-10.7, -58), (21, -58), (21, -74.5),
                       (95, -74.5), (95, -33), (105.5, -33), (105.5, -18), (95, -18), (95, 55.5), (64.5, 55.5), (64.5, 21.5),
                       (43, 21.5), (43, 49), (0, 49), (0, 56.5), (-70, 56.5)])]
    return {'o': outline, 'p': p, 'v': 150, 'g': mark}

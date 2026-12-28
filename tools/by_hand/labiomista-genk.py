"""LABIOMISTA, Marcel Habetslaan 50-60, Genk: the park's three main buildings.

The Battery (Mario Botta, for the artist Koen Vanmechelen): a long black-brick hall between a glass aviary with a sawtooth
roof at its west end and an open steel eagle cage standing on the roof. The Ark (Botta), the entrance: a low black-brick
wedge that rises to one sharp corner. Villa OpUnDi: the brick villa of the 1920s between them.
Sources: plans from OpenStreetMap (the Flemish base map); the newest Flemish aerial; an oblique aerial on
koenvanmechelen.be; photographs on iconeye.com, wallpaper.com, archdaily.com and labiomista.be.
Measured: the villa's heights, from the Flemish 1 m surface model (flown before the Battery was built).
Worked out from one photograph with a camera fitted to the plan: aviary eaves 11.6 m, ridges 14.7 m, hall 10 m, cage about 20 m.
Estimated: the Ark's heights (3.2 m rising to 10.5 m), from its shadow against the hall's; the stair drum's 7 m.
Left out: LabOvo, 300 m off in the park, the shelters and the art works; the cage's diagonal bracing; the Ark's doorway.
`along` runs east-south-east down the hall (bearing 107), `out` runs to the avenue, from the address point.
"""


def draw(h):
    s = h.site(107, 51.012585, 5.494097)
    P = h.part
    p = []
    # The brick hall, with its two small light courts; the concrete stair drum on the avenue side
    hall = [(-24, 7.4), (-23.9, -8.6), (29.5, -7), (74.8, -5.9), (74.4, 10.2), (36.9, 9.1)]
    q = P(s.ring(hall), 0, 10)
    q[0] += [s.box(-15.6, -12.4, -3.5, 1.6), s.box(15.2, 18.4, -3, 2)]
    p += [q, P(s.circle(55.6, 12.4, 3, 20), 0, 7)]
    # The glass aviary: two gables and a half one at each end, ridges across the building
    a0, a1, w = -39.8, -26.6, (-9, 7)
    step = (a1 - a0) / 4
    p.append(P(s.box(a0, a1, *w), 0, 11.6))
    n = 5
    for i in range(n):
        f = step * (1 - (i + .5) / n)
        z0, z1 = 11.6 + 3.1 * i / n, 11.6 + 3.1 * (i + 1) / n
        for lo, hi in ((a0, a0 + f), (a0 + 2 * step - f, a0 + 2 * step + f), (a1 - f, a1)):
            p.append(P(s.box(lo, hi, *w), z0, z1))
    # The eagle cage: open steel frame on the roof
    c0, c1, d0, d1, t = 28, 40.8, -7, 8.8, .2
    A = [c0 + (c1 - c0) * i / 4 for i in range(5)]
    O = [d0 + (d1 - d0) * i / 4 for i in range(5)]
    for a in A:
        for o in O:
            if a in (A[0], A[-1]) or o in (O[0], O[-1]):
                p.append(P(s.box(a - t, a + t, o - t, o + t), 10, 20))
    for z in (13.3, 16.6, 20):
        q = P(s.box(c0 - t, c1 + t, d0 - t, d1 + t), z - .4, z)
        q[0].append(s.box(c0 + t, c1 - t, d0 + t, d1 - t))
        p.append(q)
    p += [P(s.box(a - .15, a + .15, d0, d1), 19.6, 20) for a in A[1:-1]]
    p += [P(s.box(c0, c1, o - .15, o + .15), 19.6, 20) for o in O[1:-1]]
    # The villa: two hipped wings and the range between them
    villa = [(-84.1, 17.5), (-83.9, 1), (-70, 1.3), (-70.1, 2.7), (-66.8, 2.8), (-66.8, 5.8), (-64.3, 5.9), (-64.6, 17.6), (-71.3, 17.5), (-71.3, 16.5), (-77, 16.4), (-77, 17.6)]
    p += [P(s.ring(villa), 0, 9.4),
          P(s.box(-84, -76, 2, 17.5), 9.4, 14, 4.6, 'hipped'),
          P(s.box(-71.3, -64.5, 5.9, 17.5), 9.4, 13, 3.6, 'hipped'),
          P(s.box(-82, -66, 6, 16.5), 9.4, 14, 4.6, 'hipped')]
    # The Ark: a flat roof folding up to the corner by the roundabout
    ark = [(-117.6, 25.6), (-106.6, 25.9), (-106.9, 34.1), (-103, 38.2), (-94.8, 38.5), (-95.1, 49.5), (-110, 49.3), (-117.2, 51.8), (-118.3, 43)]
    p.append(P(s.ring(ark), 0, 3.2))
    tip, fold = (-117.2, 51.8), [(-118.3, 42), (-113.5, 42.3), (-110, 46), (-109.5, 49.3), (-117.2, 51.8)]
    n = 8
    for i in range(n):
        f = 1 - (i + .5) / n
        p.append(P(s.ring([(tip[0] + (a - tip[0]) * f, tip[1] + (o - tip[1]) * f) for a, o in fold]), 3.2 + 7.3 * i / n, 3.2 + 7.3 * (i + 1) / n))
    # The sawtooth glass house, the hall behind it, the cage on the roof.
    mark = ['...###.....',
            '...#.#.....',
            '...###..#.#',
            '...#.#.####',
            '######.####',
            '######.#.##',
            '######.####',
            '######.#.##',
            '######.####']
    whole = [(-39.8, -9), (-24, -8.6)] + hall[2:5] + [(58, 9.7), (58.6, 12.5), (55.6, 15.4), (52.7, 12.5), (53.5, 9.6), (-39.8, 7)]
    return {'o': [s.ring(whole), s.ring(villa), s.ring(ark)], 'p': p, 'v': 146, 'g': mark}

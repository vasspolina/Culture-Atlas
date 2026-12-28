"""Te Unua Museum of Southland, Queens Park, Gala Street, Invercargill, New Zealand. The new building on the site of the
old pyramid museum: physical construction was declared complete and handed over on 17 December 2026 (teunua.nz); the
exhibitions go in during 2027. Two white boxes in a row, both hung with folded, partly perforated metal: a long low one on
the west with the galleries, standing on a thin brick foot, and a square one on the east, lifted over a brick and glass
ground floor, with an open terrace cut into its north-east corner and a brick stair climbing to it from the south-east
corner. Between them stands the glazed entrance hall under two canopies shaped like the hulls of a double waka.

Sources: the museum's own drone photographs of 5 November 2026 (from the south-east, north-east and south-west) and a
ground photograph of the north-east corner; the Otago Daily Times photograph of September 2026; Sentinel-2 images of
October to December 2026 (10 m pixels), which place both roofs. OpenStreetMap still maps only the building site, and the
aerial pictures still show the old museum. Published: 3348 square metres in all.

Measured by fitting the cameras of two drone photographs to 27 corners at once (left over: 0 to 6 pixels of 1211), the
scale held by the Sentinel-2 images: west box 60.4 x 30.0 m, east box 29.5 x 29.8 m, 13.6 m between them, 8.2 m high,
the east skin starting 2.7 m up, the openings, the roof's slanting edge and the foot of the stair. The scale and the
position can be off by 2 to 3 m. Estimates: the depth of the glazed hall, the canopies' thickness, the stair's pitch.

`along` runs east and `out` runs south, from the point -46.4052, 168.353.
"""

EA0, EA1, EO0, EO1 = 38.2, 67.7, -1.7, 28.1     # the east box
WA0, WA1, WO0, WO1 = -35.8, 24.6, -1.8, 28.2    # the west box
T = 0.4                                         # thickness given to the hung metal
SK, TOP = 2.7, 8.2                              # east skin: foot and top


def draw(h):
    s = h.site(90, -46.4052, 168.353)
    part = h.part
    p = []
    # West: brick foot, the box, its parapet.
    p.append(part(s.box(WA0 + .5, WA1 - .5, WO0 + .5, WO1 - .5), 0, 0.7))
    p.append(part(s.box(WA0 + T, WA1 - T, WO0 + T, WO1 - T), 0.7, 7.6))
    for b in ((WA0, WA1, WO0, WO0 + T), (WA0, WA1, WO1 - T, WO1), (WA0, WA0 + T, WO0 + T, WO1 - T), (WA1 - T, WA1, WO0 + T, WO1 - T)):
        p.append(part(s.box(*b), 0.7, TOP))
    # The entrance hall and the two canopies that run through it from south to north.
    p.append(part(s.box(WA1, EA0 + 4.3, 5.0, 22.5), 0, 5.4))
    for a0, a1 in ((WA1 + .1, 31.0), (31.8, EA0 - .1)):
        p.append(part(s.box(a0, a1, EO0, EO1), 5.4, 6.3))
    # East, ground floor: brick and glass, open at the south-west corner and round the stair.
    p.append(part(s.ring([(42.5, -1.3), (67.2, -1.3), (67.2, 23.0), (61.0, 14.4), (57.5, 17.0), (62.6, 25.6), (62.0, 26.6),
                          (45.7, 26.8), (45.7, 22.5), (42.5, 22.5)]), 0, SK))
    # The terrace floor and, west of it, the glazed upper rooms under the slanting roof.
    p.append(part(s.ring([(46.0, -1.3), (67.3, -1.3), (67.3, 23.0), (61.0, 14.4), (57.5, 17.0)]), SK, 3.5))
    p.append(part(s.ring([(EA0 + T, EO0 + T), (46.0, EO0 + T), (57.0, 17.0), (60.0, EO1 - T), (EA0 + T, EO1 - T)]), SK, 7.0))
    p.append(part(s.ring([(EA0 + T, EO0 + T), (50.0, EO0 + T), (64.0, 22.0), (64.8, EO1 - T), (EA0 + T, EO1 - T)]), 7.0, 7.5))
    # The stair, rising north-westwards from the corner.
    d, L = (-.515, -.857), 12.0
    for i in range(7):
        t = i * L / 7
        a = [(63.7 + d[0] * t, 27.3 + d[1] * t), (67.2 + d[0] * t, 24.7 + d[1] * t)]
        t += L / 7
        b = [(67.2 + d[0] * t, 24.7 + d[1] * t), (63.7 + d[0] * t, 27.3 + d[1] * t)]
        p.append(part(s.ring(a + b), 0, .5 * (i + 1)))
    # East, the hung metal, with the terrace's opening on the north and the stair's at the south-east corner.
    p.append(part(s.box(EA0, EA0 + T, EO0 + T, EO1 - T), SK, TOP))
    for a0, a1, lo, hi in ((EA0, 50.2, SK, TOP), (50.2, 63.3, SK, 3.7), (50.2, 63.3, 6.5, TOP), (63.3, EA1, SK, TOP)):
        p.append(part(s.box(a0, a1, EO0, EO0 + T), lo, hi))
    for a0, a1, lo, hi in ((EA0, 64.8, SK, TOP), (64.8, EA1, SK, 3.8), (64.8, EA1, 6.4, TOP)):
        p.append(part(s.box(a0, a1, EO1 - T, EO1), lo, hi))
    for o0, o1, lo, hi in ((EO0 + T, 20.2, SK, TOP), (20.2, EO1 - T, SK, 3.8), (20.2, EO1 - T, 6.4, TOP)):
        p.append(part(s.box(EA1 - T, EA1, o0, o1), lo, hi))
    # Columns under the lifted corners.
    for a, o, z in ((EA1 - .2, EO1 - .2, 6.4), (67.2, 17.6, SK), (40.3, 27.6, SK)):
        p.append(part(s.circle(a, o, .2, 10), 0, z))
    return {
        'o': [s.ring([(WA0, WO0), (WA1, WO0), (WA1, 5.0), (EA0, 5.0), (EA0, EO0), (EA1, EO0), (EA1, EO1), (EA0, EO1),
                      (EA0, 22.5), (WA1, 22.5), (WA1, WO1), (WA0, WO1)])],
        'p': p,
        'v': 318,   # looking north-west at the corner with the stair, the entrance and the long west box beyond
        'g': [
            '......#####',
            '####..#####',
            '#######...#',
            '#######...#',
            '#######...#',
            '#######...#',
            '####..#####',
            '####..#####',
            '####...###.',
            '####...#.#.',
        ],
    }

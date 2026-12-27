"""Lok Virsa Museum (Heritage Museum), Shakarparian, Islamabad.

A long, low museum that has grown in blocks along a terrace: at the east end the entrance, a flat-roofed hall with a deep
concrete fascia and three stepped open canopies on piers; at the far end of the terrace a red brick front like that of an
old mansion; behind and to the west more flat-roofed galleries with raised middles. Sources: photographs on Wikimedia
Commons (the entrance canopies, the south-east corner, the terrace front, the mansion front), Esri World Imagery from
above, OpenStreetMap's outline.

Measured from the aerial view: all plan positions, the raised roofs, the canopies. Heights are estimates: the entrance
hall 5.4 m and the canopies 6 m by the people beside them, the mansion front 6 to 7.5 m likewise; the western galleries
were seen from above only and are given 5 to 7.5 m. Left out: the open-air theatre, the gateway on the road, the two brick
towers whose place could not be fixed, and the painted building of the institute 60 m to the south.
`along` runs with the terrace front to the east-south-east; `out` runs from it to the south.
"""

def draw(h):
    s = h.site(105, 33.68895, 73.07255)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The entrance hall: walls, the fascia that overhangs them, the raised middle of the roof, the terrace steps.
    box(49.5, 98.7, -34, 1.2, 0, 4.4)
    box(48.7, 99.6, -35, 2.2, 4.4, 5.4)
    box(66, 87, -27, -6, 5.4, 6.4)
    for i in range(3):
        box(97, 112 - i * 0.8, -26 + i * 0.4, -3 - i * 0.8, i * 0.3, (i + 1) * 0.3)
    # The three open canopies, the middle one farthest out, on brick piers.
    for a0, a1, o0, o1, top in ((99.6, 105.8, -13.5, -5.5, 5.6), (99.6, 105.8, -26, -18, 5.6), (103.8, 112.5, -20.5, -11.5, 6.1)):
        box(a0, a1, o0, o1, top - 1.1, top)
        for a in (a0 + 0.8, a1 - 0.8):
            for o in (o0 + 0.8, o1 - 0.8):
                box(a - 0.35, a + 0.35, o - 0.35, o + 0.35, 0.9, top - 1.1)
    # The mansion front that closes the terrace: a porch block with a higher middle, facing east.
    box(37, 46.5, 2.2, 14, 0, 6)
    box(45.5, 47.2, 5.2, 11, 0, 7.4)
    # The galleries west of it, and their raised roofs.
    box(14.5, 48.7, -36, 2, 0, 5.4)
    box(22, 41, -27, -8, 5.4, 7.2)
    box(7, 34, 2, 15, 0, 5)
    box(1, 14.5, -21, 2, 0, 4.6)
    box(-13, 10, -40, -22, 0, 6.5)
    box(-32, 1, -25, 4, 0, 5.4)
    box(-25, -2, -15, 4.5, 5.4, 6.6)
    box(-18, -10, -10, -2, 6.6, 7.4)
    box(-34, 6, 4, 14, 0, 4.6)
    box(-54, -34, 1, 11, 0, 4.4)
    box(-50, -32, -19, 1, 0, 5)
    p.append(h.part(s.circle(-44, -12, 3.4, 16), 5, 7, 2, 'dome'))
    # The western galleries, with a light canopy along their south side.
    box(-85, -51, -23, -9, 0, 6)
    box(-91, -55, -9, 36, 0, 5.4)
    box(-82, -63, 8, 28, 5.4, 7.2)
    box(-90, -57, 37, 47, 3.4, 3.8)
    for a in (-89.5, -74, -58):
        box(a, a + 0.5, 46.2, 46.7, 0, 3.4)
    # Two small blocks across the lane on the south.
    box(-17, 9, 17, 33, 0, 4.6)
    box(20, 34, 17, 32, 0, 4.6)
    main = s.ring([(-91, -9), (-85, -9), (-85, -23), (-51, -23), (-51, -19), (-32, -19), (-32, -25), (-13, -25), (-13, -40), (10, -40), (10, -36),
                   (99.6, -36), (99.6, -26), (112.5, -26), (112.5, -5), (99.6, -5), (99.6, 2.2), (46.5, 2.2), (46.5, 14), (37, 14), (37, 15),
                   (7, 15), (7, 14), (-34, 14), (-34, 11), (-55, 11), (-55, 47), (-91, 47)])
    mark = ['.......####',
            '.......####',
            '###########',
            '###########',
            '#.###.#.#.#',
            '#.###.#.#.#',
            '#.###.#.#.#',
            '......#####']
    return {'o': [main, s.box(-17, 9, 17, 33), s.box(20, 34, 17, 32)], 'p': p, 'v': 325, 'g': mark}

"""Al Ain Museum: the mud-brick Sultan bin Zayed Fort (1910) with its round corner towers, the long low museum block of the
1960s beside it, and the stone-clad extension by Dabbagh Architects (opened 2025), a cluster of closed boxes, two of them
with a rounded corner, about small courts.

The fort and the old block are OpenStreetMap's outlines, which agree with Esri's satellite picture. OpenStreetMap does not
have the extension: its blocks are measured on that picture and compared with the architects' site plan. No height is
published. The towers (about 13.5, 12.5 and 11 m), the fort's walls (6 m) and the two tall new blocks (8 m) are scaled from
photographs against the towers' mapped width; the other blocks are estimates by comparison. The sunken entrance court is not
drawn, only the lattice shades that hang over it.
`along` runs 90 degrees, to the east; `out` runs south.
"""

FORT = [(22.9, 57.6), (9.1, 58.4), (13.2, 89.7), (15.7, 93.5), (20.1, 92.4), (40.8, 90.4), (45.1, 89.3), (45.2, 61.2), (44, 56.5),
        (39.5, 56.6), (28.4, 57.2), (28.3, 55.8), (22.8, 56.1)]
OLD = [(-18.8, 97.4), (2, 94.8), (-.1, 77.6), (1.3, 77.4), (.4, 69.8), (-1.1, 70), (-6.1, 28.8), (-26.9, 31.3)]
# The extension: ring, height.
NEW = (
    ([(38.6, 33.4), (36.9, 31.5), (35.6, 28), (34.6, 23), (33.9, 16), (33.2, 2), (50, 2), (48.6, 33.4)], 8),       # east, north half
    ([(35.4, 2), (35, -30), (51, -30), (50.6, 2)], 8.3),                                                        # east, south half
    ([(-1.2, 9.5), (0, 23), (.8, 26), (2.6, 27.8), (5, 28.4), (18.6, 28), (17.6, 9)], 8),                       # the north gallery
    ([(17.6, 18.5), (26.6, 18.5), (26.6, 7.5), (17.6, 7.5)], 5.8),                                              # the entrance
    ([(-1.4, 8.5), (-3.2, -13), (9.8, -15.6), (11.4, 5.6)], 7),
    ([(11.4, 7.5), (22.2, 7), (22.2, -16), (10.6, -15.6)], 5.2),
    ([(-29.6, 13.5), (-30.6, -3.6), (-14, -4.5), (-12.6, 14)], 6.6),
    ([(-28.8, 31), (-29.6, 13.5), (-12.6, 14), (-10.6, 29)], 4.8),
    ([(-41, -13), (-42.6, -38), (-11.8, -40.2), (-10.2, -16)], 7.6),
    ([(-10.4, -21), (-11.4, -40.5), (18.6, -43.5), (20, -22.4)], 7.2),
    ([(-20, -4.5), (-20, -15.5), (35, -20), (35, -31), (20, -31), (20, -22.4), (-10.4, -17.5), (-20, -15.6), (-20, -5)], 4.8),
    ([(-20, -5), (-9.6, -6), (-9.4, -17.5), (-20, -15.5)], 5.6),
    ([(19.6, -31), (51, -31), (50.4, -54), (36, -54), (34.6, -50), (19.8, -50)], 5),
    ([(34.8, -54), (50.4, -54), (50, -84.6), (39.6, -84.6), (34.6, -74)], 5.6),
    ([(43.6, -86), (49.8, -86), (49.6, -100), (43.6, -100)], 4),
)


def draw(h):
    s = h.site(90, 24.2157, 55.7739)
    ring = lambda pts: s.ring([(e, -n) for e, n in pts])
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    # The fort: four thick walls, a parapet a little higher on the outside, the gate block on the south.
    o, c = [(9.1, 58.4), (13.2, 89.7), (45.1, 90), (45.2, 57)], [(12.9, 62.7), (16.5, 89), (41.8, 86.6), (41.5, 60.7)]
    for i in range(4):
        j = (i + 1) % 4
        add(ring([o[i], o[j], c[j], c[i]]), 0, 4.8)
        lip = lambda a, b: (a[0] + (b[0] - a[0]) * .18, a[1] + (b[1] - a[1]) * .18)
        add(ring([o[i], o[j], lip(o[j], c[j]), lip(o[i], c[i])]), 4.8, 6)
    add(ring([(22.8, 56.1), (28.3, 55.8), (28.6, 60.6), (23, 61)]), 0, 6.8)
    # The round towers taper upwards and end in a parapet.
    for e, n, H in ((43.9, 56.8, 13.5), (45.2, 89.3, 12.5), (15.7, 93.4, 11)):
        for i, r in enumerate((4.6, 4.2, 3.9, 3.65)):
            add(s.circle(e, -n, r, 28), round(H * .92 * i / 4, 2), round(H * .92 * (i + 1) / 4, 2))
        add(s.circle(e, -n, 3.8, 28), round(H * .92, 2), H)
    # The museum of the 1960s: long, flat and low, with a raised edge along the forecourt.
    add(ring(OLD), 0, 4.8)
    add(ring([(2, 94.8), (-6.1, 28.8), (-7, 28.9), (1.1, 94.9)]), 4.8, 5.3)
    # The extension.
    for q, t in NEW:
        add(ring(q), 0, t)
    # The lattice shades over the entrance court and the inner court.
    add(ring([(18.6, 27), (34.6, 26), (34, 19), (18.6, 19)]), 5.9, 6.1)
    add(ring([(23, 3), (33.2, 2), (35, -14), (23, -14)]), 4.9, 5.1)
    mark = ['.......#.#.',
            '.......###.',
            '.......###.',
            '.......###.',
            '######.###.',
            '#.#.##.###.',
            '##.#.#.####',
            '#.##.######',
            '###########']
    whole = [[(-18.8, 97.4), (2, 94.8), (-6.1, 28.8), (5, 28.4), (38.6, 33.4), (48.6, 33.4), (51, -54), (49.6, -100), (43.6, -100), (34.6, -74),
              (18.6, -43.5), (-42.6, -38), (-41, -13), (-30.6, -3.6), (-28.8, 31)], FORT]
    return {'o': [ring(q) for q in whole], 'p': p, 'v': 262, 'g': mark}

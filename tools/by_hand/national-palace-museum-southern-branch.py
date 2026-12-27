"""National Palace Museum Southern Branch, Taibao, Chiayi (KRIS YAO | ARTECH, 2015): two curved strokes that cross at both
ends round a courtyard. The dark solid one, to the west, holds the galleries under a sloping wall of cast aluminium discs;
the glazed one, to the east, holds the lobby, library and offices behind a row of leaning frames, stands on the ground to
the north and is lifted off it to the south, where its end flies out over the dark wall. The mouth of the dark stroke is
the entrance at the south end of the footbridge.

Plan: OpenStreetMap's outlines of the two strokes, the courtyard deck and the entrance mouth, checked against the Esri
picture of 15 November 2025 (roofs there lean about 8 m west). The slope of the dark wall, 14 m at the west and nothing at
the north, is measured on that picture and on the architects' photograph from the lake. Three storeys; no height is
published: 24 m at the west falling to 18 m, the glazed stroke at 20.5 m and the entrance at 19.5 m are scaled on the same
photograph against the plan's length, good to about 2 m. The slope is drawn in steps. The bridge, the bus road's canopy and
the second building going up to the south-west are left out.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 23.47367, 120.2923)
    p = []

    def ring(en):
        return s.ring([(e, -n) for e, n in en])

    def add(en, base, top):
        p.append(h.part(ring(en), base, top))

    # The dark stroke: foot and roof edge of its outer wall, corner by corner from the south end round to the north end.
    foot = [(24.4, -84), (5.4, -73), (-9.7, -67), (-35, -59.6), (-54.4, -50.2), (-65.8, -40), (-73.1, -26.7), (-75, -12.2),
            (-73.7, .6), (-64.5, 14), (-40, 31.5), (-15, 49), (11, 70), (17.5, 75.5)]
    roof = [(25, -81), (9, -69), (-4, -62), (-24, -54), (-39, -47), (-51, -37), (-59, -23), (-61.5, -9),
            (-60, 3), (-54, 15), (-37, 32), (-14, 49), (11, 70), (17.5, 75.5)]
    inner = [(20, 62), (0, 46.5), (-11.6, 34), (-18.4, 20), (-19.6, 1.5), (-14, -16.5), (-2.8, -30), (8.6, -40), (24.4, -51.5), (37.8, -61.8)]
    n = 6
    for i in range(n):
        f = i / n
        add([(a + (c - a) * f, b + (d - b) * f) for (a, b), (c, d) in zip(foot, roof)] + inner, 3 * i, 3 * i + 3)
    # Its roof climbs to the west, in steps, from both ends.
    add(roof[2:11] + inner[3:8], 18, 20)
    add(roof[3:10] + inner[3:7], 20, 22)
    add(roof[4:9] + [(-36, 4), (-32, -14), (-27, -28)], 22, 24)
    # The entrance, the open mouth of the dark stroke.
    add([(24.4, -84), (37.8, -61.8), (45.5, -77), (52, -94.5), (39.5, -105), (32, -92)], 0, 19.5)
    # The courtyard deck between the two.
    add([(-11.6, 33), (-1, 45), (1.5, 24), (7.8, 2), (19, 5), (23, -2), (13.8, -5), (29, -21.5), (40, -19.5), (46, -36),
         (38.5, -61), (24, -37), (9.6, -26), (-4, -12), (-10.5, 5), (-10, 20)], 0, 5)
    # The glazed stroke: on the ground to the north, lifted to the south over a set-back foot.
    west = [(-1, 46.5), (.8, 35.5), (3.5, 26.5), (9, 15), (18, 5), (29, -5), (39.5, -17.5), (44.5, -28), (46, -37.5), (44.5, -48.5), (38.5, -61)]
    east = [(71.5, -52), (77.5, -41), (79, -27), (77.5, -14), (70, 0), (60, 7), (46, 15.5), (36, 21), (27, 30), (19, 42), (13.5, 58)]
    add(west[:7] + [(77.5, -14)] + east[4:], 0, 20.5)
    add(west[6:] + [(45.5, -77)] + east[:4], 8, 20.5)
    add([(39.5, -17.5), (44.5, -28), (46, -37.5), (62, -40), (68, -27), (66, -16)], 0, 8)
    # Its two ends: the south one flies out over the dark wall, the north one stands beyond the crossing.
    add([(38.5, -61), (15.5, -97.5), (31, -94), (45.5, -77)], 10.5, 20.5)
    add([(-3, 58), (-3, 83.5), (9.5, 86), (11, 70)], 0, 20.5)
    mark = ['....##.....',
            '..####.....',
            '.###.###...',
            '###...###..',
            '###....###.',
            '###.....##.',
            '.###....##.',
            '..####.##..',
            '....####...',
            '....###....',
            '...##.##...']
    o = foot + [(9.5, 86), (13.5, 58)] + east[::-1][1:] + [(45.5, -77), (52, -94.5), (39.5, -105), (32, -92)]
    return {'o': [ring(o)], 'p': p, 'v': 330, 'g': mark}

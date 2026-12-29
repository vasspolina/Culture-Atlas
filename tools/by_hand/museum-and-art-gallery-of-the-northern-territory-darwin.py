"""Museum and Art Gallery of the Northern Territory, Bullocky Point, Darwin (opened 1981; maritime hall 1992).

A low, spreading group of flat-roofed brick blocks set at angles round a planted court: a long front to the north with a row
of piers and a wide porch, higher blank blocks to the west and south, and at the south-west end the later maritime hall under
a tall lopsided roof. From an aerial view of 1982 from the north-east and a view from the beach (Northern Territory
Library, PH0056/0005 and PH0056/0004), a present-day photograph of the hall's gable (ala.org.au) and Esri's satellite picture.
The plan is OpenStreetMap's outline, divided along the roof edges in the satellite picture. No height is published:
9 to 10.5 m for the blocks is judged from the cars in the aerial view, and 12 m for the hall's ridge from its photograph.
The round stair at the north-east corner in 1982 is not on the present outline and is left out.
`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, -12.4375, 130.833611)
    p = []

    def ring(pts):      # corners given as metres east and north
        return s.ring([(e, -n) for e, n in pts])

    def add(pts, base, top, roof=0, down=None):
        q = h.part(ring(pts), base, top, roof, 'skillion' if roof else '')
        q[5] = down
        p.append(q)

    # The long north front: its upper wall over a recessed ground floor, with piers; the porch west of it.
    add([(-10.9, 38.5), (-9, 30), (28.6, 38.6), (26.8, 46.8)], 0, 9.0)
    add([(-10.9, 41.5), (-10.2, 38.4), (27, 46.6), (26.2, 49.8)], 4.0, 9.0)
    for i in range(9):
        e, n = -10.4 + 4.5 * i, 41.4 + 1.01 * i
        add([(e - 0.25, n - 2.8), (e + 0.35, n - 2.7), (e + 0.35, n + 0.1), (e - 0.25, n)], 0, 4.0)
    add([(-31.2, 33.5), (-10.4, 38.2), (-7.4, 27.3), (-24.5, 23.5), (-29.5, 21.5)], 0, 7.6)
    add([(-31.7, 36.8), (-10.9, 41.5), (-10.2, 38.4), (-31, 33.6)], 4.0, 7.6)
    # The east blocks.
    add([(-9, 32), (28.6, 40.6), (29.7, 42.1), (33.6, 25), (-5, 16.6)], 0, 9.0)
    add([(-5, 16.6), (33.6, 25), (35.2, 18), (37, 15.7), (39.4, 5.2), (13, -0.7), (7.8, -1.9), (5.2, 12), (-3.5, 10.2)], 0, 9.4)
    # The south block, higher, over the court.
    add([(-25.8, 5.4), (-3.5, 10.2), (5.2, 12), (7.8, -1.9), (9, -7.5), (4.3, -8.6), (4.7, -10.2), (-20.9, -15.9), (-23.3, -6.4),
         (-30.1, -2), (-27.6, 1.9)], 0, 10.4)
    # The angular block beside the porch, the low wing west of it, and the galleries to the south.
    add([(-45.3, 28.6), (-47.8, 39.8), (-34.6, 42.8), (-32.7, 34.3), (-29.5, 21.5), (-34, 22)], 0, 10.4)
    add([(-58.9, 14), (-68.1, 21), (-70.1, 30.5), (-57.2, 50.5), (-54.5, 38.6), (-49.6, 32), (-34, 22), (-35, 19.2)], 0, 7.0)
    add([(-58.9, 14), (-35, 19.2), (-18.1, 20), (-16.6, 18.8), (-25.8, 5.4), (-30.9, 4), (-37.6, -6.1), (-71, 0.3), (-58.2, 3.1)], 0, 10.0)
    add([(-71, 0.3), (-37.6, -6.1), (-36.5, -11.3), (-41.7, -19.1), (-38.8, -32.3), (-50.5, -34.9), (-50.1, -37.1), (-64.7, -40.3),
         (-67.4, -28.3)], 0, 8.6)
    # The link to the maritime hall and the room south of it.
    add([(-110, -17.5), (-103.4, 0.1), (-97.5, -2.6), (-95.4, 1.6), (-85.5, -3), (-71, 0.3), (-68.8, -9), (-82.8, -11), (-91.5, -24.5)], 0, 7.0)
    add([(-82.8, -11), (-68.8, -8.5), (-67.4, -28.3), (-78.6, -30.9)], 0, 7.6)
    # The maritime hall: a long slope to the sea and a short one inland.
    add([(-95, -25.1), (-119.5, -76.8), (-144.1, -65.5), (-136.5, -49.2), (-130.1, -52.2), (-124.4, -39.8), (-130.7, -36.9),
         (-119.9, -13.6)], 0, 12.0, 6.4, 295)
    add([(-95, -25.1), (-84.2, -30), (-108.3, -82), (-119.5, -76.8)], 0, 12.0, 4.6, 115)
    # The canopy on the car-park side.
    for e, n in ((-11.4, -20), (3.2, -16.4)):
        add([(e - 0.2, n - 0.2), (e + 0.2, n - 0.2), (e + 0.2, n + 0.2), (e - 0.2, n + 0.2)], 0, 3.4)
    add([(-13.6, -14.3), (4.6, -10.4), (3.6, -16.8), (-12, -20.6)], 3.4, 4.0)
    o = ring([(-58.2, 3.1), (-58.9, 14), (-68.1, 21), (-70.1, 30.5), (-57.2, 50.5), (-54.5, 38.6), (-49.6, 32), (-45.3, 28.6), (-47.8, 39.8),
              (-34.6, 42.8), (-32.7, 34.3), (-31.7, 36.8), (26.2, 49.8), (29.7, 42.1), (39.4, 5.2), (7.8, -1.9), (9, -7.5), (4.7, -10.2),
              (-20.9, -15.9), (-23.3, -6.4), (-30.9, 4), (-37.6, -6.1), (-36.5, -11.3), (-41.7, -19.1), (-38.8, -32.3), (-64.7, -40.3),
              (-67.4, -28.3), (-78.6, -30.9), (-83.1, -10.9), (-91.5, -24.5), (-84.2, -30), (-108.3, -82), (-144.1, -65.5), (-136.5, -49.2),
              (-130.1, -52.2), (-124.4, -39.8), (-130.7, -36.9), (-119.9, -13.6), (-111.5, -17.5), (-103.4, 0.1), (-85.5, -3), (-71, 0.3)])
    mark = ['.........#.',
            '........###',
            '.......####',
            '.......####',
            '###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    # Seen from the north-east, as in the aerial view: the piers and the porch.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}

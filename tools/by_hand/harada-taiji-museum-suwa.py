"""Suwa City Harada Taiji Museum, on the shore of Lake Suwa: two plain wings and a stair tower between them, each under a
barrel roof that ends in a half circle, with a glass tea room held out over the lawn on the lake side.

Measured: the plan (Japan's PLATEAU city model of Suwa, 2023, which fits the mapping agency's aerial picture; the outline on
OpenStreetMap lies about 3 m to the north-east and misses the south end), and the tallest point, 17.1 m above
the model's base at 761.5 m, which is 16.7 m above the lawn and the car park (761.6 to 762.2 m, 1 m laser heights).
Read from a square-on photograph of the lake front (suwa-tabi.jp), scaled by the measured widths and the measured top: the
main wing's walls 11.1 m and its barrel to 14.3, the west wing's walls 9.7 m and its barrel to 12.3, the tower's walls 15.5 m,
the tea room from 3.6 to 8.5 m. The porch (3.7 m) is scaled from a photograph of the entrance. The roofs in plan are from
the aerial picture. The sheds and meters behind the main wing are left out.
`along` runs south-south-west (203.4 degrees), away from the lake; `out` runs west-north-west to the car park.
"""


def draw(h):
    s = h.site(203.4, 36.038889, 138.098361)
    main = [(-23.7, -14), (11.2, -14), (11.2, -1.7), (-4.8, -1.7), (-4.8, .2), (-10.3, .2), (-10.3, -1.7), (-23.7, -1.7)]
    p = [
        # The main wing and its barrel roof.
        h.part(s.ring(main), 0, 11.1),
        h.part(s.box(-23.7, 11.2, -12.2, -4.2), 11.1, 14.3, 3.2, 'round'),
        # The stair tower.
        h.part(s.box(-21.5, -15.6, -1.7, 2.4), 0, 15.5),
        h.part(s.box(-21.5, -15.6, -1, 1.7), 15.5, 16.7, 1.2, 'round'),
        # The west wing, its barrel roof, and the glass tea room.
        h.part(s.ring([(-22.4, 2.4), (-15.6, 2.4), (-15.6, -1.7), (-10.3, -1.7), (-10.3, 13.4), (-22.4, 13.4)]), 0, 9.7),
        h.part(s.box(-22.4, -10.3, 4.3, 11), 9.7, 12.3, 2.6, 'round'),
        h.part(s.ring([(-22.4, 2.6), (-23.1, 2.8), (-23.8, 3.6), (-23.8, 12.3), (-23.1, 13.2), (-22.4, 13.4)]), 3.6, 8.5),
        # The porch.
        h.part(s.box(-10.3, -3.6, 3, 7.8), 3, 3.7),
        h.part(s.box(-10.3, -3.6, 3, 3.5), 0, 3),
        h.part(s.box(-10.3, -3.6, 7.3, 7.8), 0, 3),
    ]
    outer = main[:5] + [(-10.3, .2), (-10.3, 3), (-3.6, 3), (-3.6, 7.8), (-10.3, 7.8), (-10.3, 13.4), (-22.4, 13.4), (-22.4, 2.4), (-21.5, 2.4), (-21.5, -1.7), (-23.7, -1.7)]
    mark = ['.....#.....',
            '....###....',
            '.##.###....',
            '####.##.##.',
            '#######.###',
            '###########',
            '#######...#',
            '#######...#',
            '###########']
    return {'o': [s.ring(outer)], 'p': p, 'v': 185, 'g': mark}

"""Cheongju National Museum: a village of low halls under long gabled roofs on a wooded slope, tied together by flat
entrance halls, with one square chimney tower.

Designed by Kim Swoo-geun (Segye Ilbo, Seoul Shinmun). The plan is OpenStreetMap's and matches the aerial picture
within a metre; the ridges, many of them off centre, are read from that picture. The heights are estimates from
photographs, by counting storeys: single-storey halls 6 to 7 m to the ridge, two-storey ones 9.5 to 11 m, the tower
16 m. Every hall stands on one level here; the slope of the site is not drawn. The heavy ribs on the roofs are left out.
`along` runs east-south-east (112 degrees), down the slope; `out` runs south-south-west.
"""


def draw(h):
    s = h.site(112, 36.6493, 127.5122)
    p = []

    def hall(a0, a1, o0, o1, ridge, top, west, east):
        """One gabled roof with its ridge along `out`; west and east are the heights of its two eaves."""
        low = min(west, east) - .4
        p.append(h.part(s.box(a0 + .9, a1 - .9, o0 + .9, o1 - .9), 0, round(low, 2)))
        for x0, x1, eave, falls in ((a0, ridge, west, 292), (ridge, a1, east, 112)):
            p.append([[s.box(x0, x1, o0, o1)], round(low, 2), top, round(top - eave, 2), 'skillion', falls, 0])

    # The exhibition halls
    hall(-66.3, -36.7, -66, -35, -55.5, 10.5, 7.7, 5.8)
    hall(-66.4, -49.5, -77.5, -66, -58.2, 8.8, 6.3, 6)
    hall(-65.4, -49.3, -28.6, 7, -57.8, 8, 5.6, 5.4)
    hall(-35.7, -22.5, -29.3, .7, -30.2, 7.8, 5.9, 5.1)
    hall(-59.1, -46.5, 13.3, 37.9, -52.9, 6.6, 4.4, 4.4)
    # The offices
    hall(-32.5, -14.7, -68.5, -42.2, -24.6, 9.6, 6.9, 6.3)
    hall(-30.5, -13.3, -89.2, -68.5, -22.2, 6.4, 3.8, 3.8)
    # The hall by the drive
    hall(.3, 16.7, -65, -32.2, 7.7, 7, 4.5, 4)
    hall(-6.2, 8.7, -20.8, -4.8, .6, 6, 3.7, 3.4)
    # Musimgwan
    hall(-12.8, 1.7, 19.7, 54.4, -5.5, 6.4, 3.8, 3.8)
    # Cheongmyeonggwan, with the children's museum
    hall(-63.4, -45, 61.3, 109.4, -51.6, 11, 7.6, 9)
    hall(-38.4, -20.6, 76.5, 116.3, -31, 9.5, 7, 6.2)
    hall(-38.2, -24, 52.7, 76.5, -31, 7.6, 5.2, 5.2)
    # The flat roofs between them
    entry = [(-49.3, -8.8), (-35.6, -8.9), (-35.7, .7), (-29.5, .8), (-46.6, 17.6), (-59, 13.2), (-55.6, 7), (-49.3, 7)]
    link = [(-36.6, -39.4), (-32.7, -39.3), (-32.3, -29.3), (-26.9, -29.3), (-26.8, -31.5), (-11, -32), (-10.8, -34.8), (-3.9, -35.1), (-4, -42.2),
            (-31.9, -41.9), (-32, -45.4), (-36.6, -45.3)]
    p += [h.part(s.ring(entry), 0, 4.2), h.part(s.ring(link), 0, 4),
          h.part(s.box(-58.7, -52, -35, -28.6), 0, 4.5), h.part(s.box(-63.2, -50.8, -87.5, -77.5), 0, 5),
          h.part(s.ring([(-4, -44.8), (.3, -44.8), (.3, -32.2), (9.9, -32.2), (9.9, -20.8), (-3.8, -20.8)]), 0, 4),
          h.part(s.box(-8.9, .4, 54.4, 57.8), 0, 3.4),
          h.part(s.box(-45, -38.3, 61.3, 102.6), 0, 5.2),
          h.part(s.box(-34, -31.7, -74, -71.7), 0, 16)]                     # the chimney tower
    mark = ['.....##....',
            '.....##....',
            '..#..##....',
            '.###.##.#..',
            '#####.#####',
            '.###..####.',
            '.#########.',
            '.#########.']
    o = [s.ring([(-59.1, 13.2), (-59, 37.9), (-46.4, 37.8), (-46.6, 17.6), (-29.5, .8), (-22.4, .7), (-22.6, -29.4), (-26.9, -29.3), (-26.8, -31.5),
                 (-11, -32), (-10.8, -34.8), (-3.9, -35.1), (-3.8, -21.5), (-6.3, -21.5), (-6.2, -4.8), (8.7, -4.9), (8.6, -20.5), (10, -20.5),
                 (9.9, -32.1), (16.8, -32.2), (16.6, -65.1), (.2, -65), (.4, -44.8), (-4, -44.8), (-4, -40.8), (-14.7, -42.2), (-13.3, -89.3),
                 (-30.7, -89.1), (-30.3, -71.3), (-34, -74), (-32, -45.4), (-36.6, -45.3), (-36.8, -66), (-49.4, -65.9), (-49.5, -78.1), (-50.8, -87.6),
                 (-63.2, -87.5), (-63.1, -77.5), (-66.4, -77.5), (-66.1, -34.9), (-58.7, -35), (-65.5, -28.7), (-65.3, 7), (-55.6, 7.2)]),
         s.box(-12.8, 1.7, 19.7, 57.8),
         s.ring([(-38.2, 61.2), (-63.8, 61.4), (-62.3, 109.9), (-44.8, 108.8), (-45, 102.7), (-38.4, 102.5), (-38, 116.5), (-20, 116.1), (-21, 76.9),
                 (-23.8, 76.9), (-24.2, 52.5), (-38.2, 52.9)])]
    return {'o': o, 'p': p, 'v': 255, 'g': mark}

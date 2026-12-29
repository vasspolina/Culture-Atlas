"""Boca Raton Museum of Art, 501 Plaza Real, Mizner Park, Boca Raton: closed, flat-topped blocks round a small entrance court that opens to
the lawn, with a tall fin of wall on each side of it and a turned block at the north end.

Plan and heights: measured on the open laser survey of Palm Beach County (2019, USGS), which follows OpenStreetMap's outline (way 334268576)
within 1 to 4 m and is followed. Metres above the pavement in front: main blocks 13.2, north block 14.6, the screen round the roof machinery and
the two fins 15.7, the low tower on the court 11.1.
The survey still shows the arcade and balcony that stood along the front. The museum's later photographs (palmbeachculture.com,
glavovicstudio.com) show them gone, so they are left out, and the ground floor cut back under the corner by the court is scaled from those
photographs: 4.2 high, its depth a guess.
Left out: the row of red posts, sculpture, the walls and shed of the sculpture garden, windows, cornices and wall bands, small roof machinery.

`along` runs north-north-east, `out` east-south-east to the lawn; 0, 0 is 26.35648, -80.08577.
"""


def draw(h):
    s = h.site(21.9, 26.35648, -80.08577)
    P = lambda pts, b, t: h.part(s.ring(pts), b, t)
    B = lambda a0, a1, o0, o1, b, t: h.part(s.box(a0, a1, o0, o1), b, t)
    south = [(-30.2, -13.2), (-22.1, -13.2), (-22.1, -5.4), (1.1, -5.4), (1.1, -13.2), (6, -13.2), (6, 6.3), (-8.2, 6.3)]
    front = [(-35.6, 31.9), (-41.3, 17.8), (-30.2, 13.2)]
    north = [(6, -13.2), (39.9, -13.2), (39.9, -3.4), (44.6, -5.2), (50.8, 10.2), (17, 10.2), (9.5, 13.1), (6.5, 6.3), (6, 6.3)]
    turned = [(44.2, -5.2), (59.4, -11.2), (66.4, 6.5), (51.6, 12.5)]
    tower = [(0.1, 6.3), (6.5, 6.3), (8.5, 10.8), (1, 13.8), (-0.6, 10)]
    p = [P(south + [(-11.8, 6.3), (-8.4, 20.1)] + front, 0, 4.2), P(south + [(-8.2, 20.2)] + front, 4.2, 13.2),
         P(north, 0, 13.2), P(turned, 0, 14.6), P(tower, 0, 11.1),
         # The fins either side of the court.
         B(-9.2, -7.3, 14.9, 15.9, 0, 15.7), P([(-0.7, 10), (-0.1, 10), (1.3, 13.7), (0.7, 13.9)], 0, 15.7),
         # The yard for machinery on the roof, inside its screen, and the thick wall along it.
         B(-22.1, 1.1, -13.7, -5.4, 0, 11.7), B(-22.1, 1.1, -13.7, -13.2, 11.7, 15.7), B(-22.1, -21.6, -13.2, -5.4, 11.7, 15.7),
         B(0.6, 1.1, -13.2, -5.4, 11.7, 15.7), B(-22.1, 7.6, -5.4, -2.8, 13.2, 15.7),
         B(40.3, 49.2, 5.4, 8.3, 13.2, 14.8)]
    o = [(-30.2, -13.2), (-22.1, -13.7), (1.1, -13.7), (39.9, -13.2), (39.9, -3.4), (44.2, -5.2), (59.4, -11.2), (66.4, 6.5), (51.6, 12.5),
         (50.6, 10.2), (17, 10.2), (9.5, 13.1), (8.5, 10.8), (1, 13.8), (-0.6, 10), (0.1, 6.3), (-8.2, 6.3), (-8.2, 20.2)] + front
    return {'o': [s.ring(o)], 'p': p, 'v': 292,
            'g': ['....#.#....',
                  '....#.#....',
                  '#####.#####',
                  '#...#.#...#',
                  '#...#.#...#',
                  '#...#.#...#',
                  '#####.#####',
                  '#.#.#.#####',
                  '#.#.#.#####']}

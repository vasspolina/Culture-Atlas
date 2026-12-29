"""Fotografiska Berlin, Oranienburger Strasse 54: the former Kunsthaus Tacheles, finished in 1908 as a department store by Franz
Ahrend; renovated with a new pyramid roof by Herzog & de Meuron, 2023 (Architectural Record).

Measured: eaves, roofs and pyramid from Berlin's open 1 m surface model (DOM1), counted from the pavement in front (34.4 m
above sea); plan from the OpenStreetMap outlines (ways 940754304 and 419283679), which agree with the city's true orthophoto.
Seen in photographs: the street front with the tall gateway, its pyramid, and the court side with the stair tower.
From a photograph: the passage, 8.6 m wide and 10.5 m to the top of its arch (scaled from the measured gateway).
Estimated: the glass storey set in under the pyramid, the eaves of the stair tower.
Left out: the big arched window recess, rooflights, balustrades and sculpture. The new buildings round it are not the museum's.
`along` runs at 112.5 degrees (down the street, east-south-east), `out` at 202.5 (away from the street, into the court).
"""


def draw(h):
    s = h.site(112.5, 52.52575, 13.388833)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)
    # a sloping roof: low and high edge, and the way it falls
    S = lambda a0, a1, o0, o1, low, high, falls, b: [[s.box(a0, a1, o0, o1)], b, high, round(high - low, 2), 'skillion', falls, 0]
    STREET, COURT, EAST = 22.5, 202.5, 112.5
    p = [
        # the long wing on the street: tiled slope in front, flat roof behind
        B(-24.1, 22.9, -8.1, 7.6, 0, 20.8),
        B(-24.1, 22.9, -4, 4.7, 20.8, 24.9),
        S(-24.1, 22.9, -8.1, -4, 20.9, 24.8, STREET, 20.8),
        # court side, from the west: tiled slope over a low flat part, the flat-topped block, the tiled roofs, the stair tower
        S(-24.1, -15, 4.7, 7.6, 22, 24.8, COURT, 20.8),
        B(-24.1, -15, 7.6, 14.2, 0, 17.7),
        B(-15, -7.8, 4.7, 12.7, 0, 26.6),
        B(-7.8, -2.9, 7.6, 12.7, 0, 19),
        B(-2.9, 9.8, 7.6, 9.2, 0, 19),
        S(-7.8, -2.9, 4.7, 12.7, 19, 25, EAST, 18.9),
        S(-7.8, 6.4, 4.7, 9.2, 19, 24.8, COURT, 18.9),
        B(6.4, 9.8, 5.4, 9.2, 0, 26.7, 2.3, 'pyramidal'),
        S(9.8, 13.8, 4.7, 7.6, 21.6, 24.8, COURT, 20.8),
        B(13.8, 22.9, 4.7, 7.6, 20.8, 24.1),
        # the gateway: two piers, open between them
        B(22.9, 27, -8.1, 7.6, 0, 25.5),
        B(35.6, 39.7, -8.1, 7.6, 0, 25.5),
        B(27, 35.6, -8.1, 7.6, 10.5, 25.5),
        # the narrow bay east of it, with its new roof
        B(39.7, 45.7, -8.1, 7.6, 0, 20.6),
        S(39.7, 45.7, -8.1, -5.5, 20.7, 24.2, STREET, 20.6),
        B(39.7, 45.7, -5.5, 7.6, 20.6, 24.3),
        S(35.6, 45.7, -2.8, -0.4, 28, 31, STREET, 24.3),
        S(35.6, 45.7, -0.4, 4.7, 27.4, 31, COURT, 24.3),
        # the glass storey and the pyramid
        B(25.8, 36.9, -5.4, 4.6, 25.5, 27.5),
        B(24.6, 38, -6.4, 5.7, 27.5, 35.7, 8, 'pyramidal'),
    ]
    # the arch of the passage, in eight upright slices
    n = 8
    for i in range(n):
        a0, a1 = 27 + 8.6 * i / n, 27 + 8.6 * (i + 1) / n
        x = ((a0 + a1) / 2 - 31.3) / 4.3
        p.append(B(a0, a1, -8.1, 7.6, round(7 + 3.5 * (1 - x * x) ** 0.5, 2), 10.5))
    o = [(-24.1, -8.1), (45.7, -8.1), (45.7, 7.6), (9.8, 7.6), (9.8, 9.2), (-2.9, 9.2), (-2.9, 12.7), (-15, 12.7), (-15, 14.2), (-24.1, 14.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 215,
            'g': ['....#......',
                  '...###.....',
                  '.#######...',
                  '.#.....#...',
                  '.#..#..####',
                  '.#.###.#.#.',
                  '.#######.##',
                  '.##...##.#.',
                  '.#.....####',
                  '.#.....#.#.',
                  '.#.....#.#.']}

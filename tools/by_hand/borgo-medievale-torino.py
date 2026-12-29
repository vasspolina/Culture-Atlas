"""Borgo Medievale, Viale Virgilio 107, Turin: the castle (Rocca) and village street in the style of 15th-century Piedmont, built on the bank of the
Po in the Parco del Valentino.

Measured, from the City of Turin's survey of building volumes (open, 1:1,000): every wall line and the level of every eaves or wall top. Heights are
counted from 217 m above sea, the level of the river front of the village; there the ground is level to about 1 m. The Rocca stands
on a mound 5.6 m higher: its walls are drawn down to the level of the village, so that all the tops stand right to one another. Its own walls are
13.4 m high.
For the towers the survey gives the very top: a photograph across the river, its camera placed by the plan, puts the round tower's finial at 31.4 m, the
survey's 31.6. From that photograph and one from the air the towers' eaves were worked out, good to about 1.5 m: square tower 28 m, round
tower 26 m, eight-sided tower 16.6 m, white tower 16.1 m. For the gate tower and the wall's round tower the survey's level is taken as the roof's point.
From photographs across the river and two from the air: hipped, cone and gabled roofs, the wider heads of the towers, the two stepped roofs of the
timber houses by the landing stage, the open porch of the inn.
Estimated: the rise of the roofs, the depth of the tower heads, the porch (4.5 m to the eaves). The Rocca's own roofs lie behind its
parapet and are drawn flat. Left out: the battlements, balconies, chimneys, garden walls, sheds, the kiosk along the river. Works were under way in 2024.

`along` runs north-north-east (bearing 27) downstream, `out` east-south-east to the river.
"""


def draw(h):
    s = h.site(27, 45.04904, 7.68511)
    r, c, part = s.ring, s.circle, h.part
    ps = []

    def house(pts, eaves, rise=0, shape='gabled'):
        ps.append(part(r(pts), 0, eaves))
        if rise:
            ps.append(part(r(pts), eaves, round(eaves + rise, 2), rise, shape))

    # The Rocca: walls round a court, the walk behind the parapet, two towers
    wall = [(-68, -5.5), (-59.9, -7), (-52.6, -8), (-51.9, -13), (-45.1, -11.5), (-41.9, -25.5), (-49.7, -32.5), (-67.9, -30.3), (-76.4, -27.2)]
    inner = [(-66.8, -7), (-60, -8.2), (-53.6, -9.2), (-52.8, -14.3), (-46, -12.8), (-43.1, -25.3), (-50, -31.2), (-67.7, -29.1), (-74.8, -26.5)]
    court = r([(-64.4, -23.2), (-51.9, -25.1), (-53.6, -15.3), (-61.5, -14.6)])
    ps.append([[r(wall), court], 0, 17.4, 0, '', None, 0])
    ps.append([[r(wall), r(inner)], 17.4, 19, 0, '', None, 0])
    ps += [
        part(r([(-50.3, -26.8), (-39.6, -25.1), (-38.6, -33.5), (-49.3, -35.1)]), 0, 24.6),
        part(r([(-51, -26.3), (-39.1, -24.4), (-37.9, -34), (-49.8, -35.8)]), 24.6, 31.4, 3.4, 'pyramidal'),
        part(c(-67.5, -4, 3), 0, 22.6), part(c(-67.5, -4, 3.7), 22.6, 29, 3, 'cone'),
    ]
    # The inn: a house, a yard and the porch along the river
    house([(-57.4, 40.3), (-48.1, 40), (-48.7, 28.2), (-45, 27.6), (-45.4, 23.5), (-58.2, 24.5)], 9.7)
    ps.append(part(r([(-57.4, 40.3), (-48.1, 40), (-48.7, 24), (-58.2, 24.5)]), 9.7, 11.7, 2, 'hipped'))
    ps.append(part(r([(-48.3, 34.8), (-30.4, 31.4), (-32, 21.6), (-45.4, 23.6), (-44.9, 27.6), (-48.7, 28.2)]), 0, 4.5))
    ps.append(part(r([(-48.1, 40), (-30.1, 37), (-31, 31.6), (-48.4, 34.6)]), 4.5, 6.8, 2.3, 'gabled'))
    for a, o in ((-47.6, 39.6), (-42, 38.7), (-36.4, 37.7), (-30.8, 36.8)):
        ps.append(part(s.box(a, a + .5, o - .5, o), 0, 4.5))
    house([(-31.1, 26.2), (-24.9, 25), (-27.1, 20.6), (-31.8, 21.4)], 5)
    # The river side of the street, upstream to downstream
    house([(-23.7, 27.4), (-9.9, 20), (-15.2, 14.1), (-27.1, 20.6)], 13.8, .9)
    house([(-14.6, 13.7), (-12.2, 16.9), (-5.7, 11.9), (-8.2, 8.7)], 15.6, 1.5)
    house([(-12.2, 16.9), (-9.6, 14.9), (-5.5, 20.6), (-8.5, 21.7)], 15.6)
    house([(-13.4, 21.9), (-11.1, 26.9), (-8.2, 25.5), (-9.9, 20)], 4.2)
    ps += [part(c(-7, 23, 3.1, 8), 0, 11.6), part(c(-7, 23, 2.2, 8), 11.6, 14), part(c(-7, 23, 2.5, 8), 14, 18.4, 1.8, 'pyramidal')]
    house([(-4.5, 21.2), (.5, 17.2), (2.6, 19.6), (-2.8, 23.3)], 11.6)
    lean = part(r([(-2.8, 23.3), (2.6, 19.6), (4.3, 22.6), (-2.6, 27.1)]), 0, 10.4, 1.8, 'skillion')
    lean[5] = 83
    ps.append(lean)
    house([(2.6, 1.9), (17.7, 4.3), (16.4, 14.2), (1.9, 11.8)], 11.6, 2)
    house([(-.4, 15.8), (1.5, 11.8), (12.5, 13.4), (12.2, 17.6), (4.3, 22.6)], 11.6)
    ps.append(part(r([(.5, 17), (12.4, 12), (12.2, 17.6), (4.3, 22.6)]), 11.6, 13, 1.4, 'gabled'))
    house([(2.6, 1.9), (.8, 1.7), (-8.2, 8.7), (-6.6, 10.8), (3, 6.6)], 11.6)
    house([(19.5, 4.3), (38, .8), (39.8, 9.1), (21.6, 12.8)], 8.1, 1.7)
    house([(38, .8), (48.2, 1.5), (50.4, 7), (39.8, 9.1)], 9.5, 1.5)
    ps += [part(c(50.7, 9.3, 2.4), 0, 11.2), part(c(50.7, 9.3, 2.9), 11.2, 14.3, 2, 'cone')]
    # The park side of the street, with the white tower and the gate tower
    house([(-13.3, 6.8), (-6.9, .8), (-12.8, -5.5), (-19.8, -.4)], 11.8, 2)
    house([(-22.4, -3.5), (-19.8, -.4), (-16, -3.1), (-18.7, -6.3)], 5)
    house([(-13.8, -6.6), (-9.1, -1.6), (-5.8, -3.9), (-9.2, -8.3)], 8.8)
    house([(-9.2, -8.3), (-5.6, -3.6), (1, -8.5), (-1.9, -13.9)], 8.5, 1.8)
    house([(-2, -16.6), (2.8, -16.9), (2.4, -6.8), (1, -8.5), (-1.9, -13.9)], 7)
    house([(2.7, -16), (12.5, -15.6), (12.3, -9), (2.5, -9)], 7.8)
    house([(2.4, -9), (12.3, -9.2), (11.3, -.5), (2, -2.3)], 13.6)
    ps += [part(r([(11.3, -6), (17, -6.2), (17.6, -.5), (11.3, -.5)]), 0, 13),
           part(r([(10.6, -6.7), (17.7, -6.9), (18.3, .2), (10.6, .2)]), 13, 18.6, 2.5, 'pyramidal')]
    house([(15, -10.8), (31.5, -15), (31.5, -11.3), (21.9, -6.5), (15.2, -6.2)], 8)
    house([(16.9, -8), (24.4, -10.4), (27, -1.7), (18.5, -.4)], 7.7, 1.2)
    house([(25.3, -8.5), (30.9, -11), (33.7, -4.4), (28, -1.8)], 8.8, 1.4)
    ps += [part(r([(42.8, -7.9), (48.4, -8.8), (49.3, -4.1), (43.5, -3)]), 0, 13.4),
           part(r([(42.2, -8.4), (48.8, -9.5), (49.9, -3.6), (43, -2.3)]), 13.4, 17, 2.2, 'pyramidal')]
    o = [r(wall), r([(-39.6, -25.1), (-38.6, -33.5), (-49.3, -35.1), (-50.3, -26.8)]),
         r([(-57.4, 40.3), (-48.1, 40), (-30.1, 37), (-31.1, 26.2), (-24.9, 25), (-23.7, 27.4), (-13.4, 21.9), (-11.1, 26.9), (-8, 25.9), (-2.6, 27.1), (4.3, 22.6),
            (12.2, 17.6), (12.5, 13.4), (16.4, 14.2), (17.7, 4.3), (.8, 1.7), (-8.2, 8.7), (-15.2, 14.1), (-31.8, 21.4), (-58.2, 24.5)]),
         r([(19.5, 4.3), (38, .8), (48.2, 1.5), (53.2, 9.1), (50.7, 11.7), (39.8, 9.1), (21.6, 12.8)]),
         r([(-13.3, 6.8), (-6.9, .8), (-5.8, -3.9), (1, -8.5), (2, -2.3), (17.6, -.5), (27, -1.7), (33.7, -4.4), (31.5, -15), (12.5, -15.6), (-2, -16.6), (-13.8, -6.6), (-22.4, -3.5)]),
         r([(42.8, -7.9), (48.4, -8.8), (49.3, -4.1), (43.5, -3)])]
    mark = ['.....###...',
            '.#...###...',
            '###..###...',
            '###..###...',
            '.#.#.###...',
            '.#######.#.',
            '.#######.#.',
            '.######.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': o, 'p': ps, 'v': 305, 'g': mark}

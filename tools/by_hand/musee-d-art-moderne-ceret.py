"""Musee d'art moderne de Ceret, 8 boulevard Marechal Joffre: rooms of a 17th-century Carmelite convent, a museum since
1950, rebuilt around courts in 1993, with the stone wing by Pierre-Louis Faloci opened on 5 March 2022 (museum press kit).

The entrance block stands on the boulevard; behind it low tiled ranges close two courts; the new wing on the east side has
a long glazed gallery, a tower-like end, halls under tiled roof lights and a second arm running out to the next street.

Sources: the press kit's aerial photographs and its view of the terrace; a photograph of the boulevard front
(tourisme-pyreneesorientales.com); IGN aerial. Measured: outlines from OpenStreetMap and the aerial; heights from IGN's
open lidar survey (LiDAR HD): entrance block 17.3 m, gallery 13.5, its end 15.7, halls 12 to 13.5, old ranges 8 to 12.
Estimated: the size of the entrance openings, and the shape of the rounded room behind the entrance block.
Left out: the tiled houses against the new wing, which the map holds apart from the museum; banners and plants.

Frame: h.site(107.4) at 42.4863, 2.7487: `along` runs east-south-east with the boulevard, `out` towards it.
"""


def draw(h):
    b = 107.4
    s = h.site(b, 42.4863, 2.7487)
    P, r, x = h.part, s.ring, s.box

    def lean(ring, base, top, roof, way):       # a roof falling towards `way`, degrees from `along` towards `out`
        q = P(ring, base, top, roof, 'skillion')
        q[5] = (b + way) % 360
        return q
    p = [
        # entrance block on the boulevard: upper floors, then the ground floor's piers between the openings
        P(x(-12.6, 6.0, 27.5, 52.4), 4.2, 17.3, 2.6, 'gabled'),
        P(x(-12.6, 6.0, 27.5, 49.6), 0, 4.2),
        P(x(-6.2, .4, 37, 43.2), 15.5, 17.8),
    ]
    for a0, a1 in ((-12.6, -10), (-7.8, -6.4), (-4.2, -2.8), (-.6, .8), (3, 6)):
        p.append(P(x(a0, a1, 49.6, 52.4), 0, 4.2))
    p += [
        # rounded room and the terrace behind the entrance
        P(x(-9, 6.2, 23.4, 27.5), 0, 9.9),
        P(s.arc(-1.4, 24, 0, 7.6, 180, 360, 16), 0, 10.2),
        P(x(-12, 9.8, 18.2, 23.4), 0, 7.3),
        P(x(-11.6, -1, 9, 18.2), 0, 4.6),
        # old ranges round the court
        P(x(-15.6, 15.5, -16.1, -12.4), 0, 12, 1.9, 'gabled'),
        lean(x(-15.6, 15.5, -12.4, -8.5), 0, 10, 1.4, 90),
        lean(x(9.9, 15.7, -8.5, 22.6), 0, 9.5, 1.5, 180),
        P(x(-12.4, 9.9, 3, 9.1), 0, 9, 1.0, 'gabled'),
        P(x(-7.8, 0, -8.5, 3), 0, 6.3),
        P(x(-5.4, -2.6, -8.5, 3), 6.3, 7, .7, 'round'),
        # the wing of 2022: end block, glazed gallery, halls, terrace
        P(r([(15.9, -18.6), (21, -17.8), (20.2, -11), (15.9, -11)]), 0, 15.7),
        P(r([(15.9, -11), (22, -11), (20.4, 9.6), (15.9, 9.6)]), 0, 13.6),
        P(r([(21, -17.8), (33.4, -15.8), (30.2, 9.6), (20.4, 9.6)]), 0, 11.2),
        P(r([(16.2, 9.6), (30.2, 9.6), (29.4, 15.7), (15.8, 14.2)]), 0, 9.9),
        P(r([(29.4, 9.6), (30.2, 9.6), (29.4, 15.7), (28.6, 15.7)]), 9.9, 12.2),
        P(r([(16, 13.7), (28.6, 15.2), (28.6, 15.7), (15.8, 14.2)]), 9.9, 11.3),
        lean(r([(23.4, -16.6), (32, -15.2), (31.5, -11.4), (22.9, -12)]), 11.2, 12.9, 1.4, 90),
        lean(r([(22.9, -11.6), (31.4, -11), (30.9, -7), (22.6, -7.4)]), 11.2, 12.9, 1.4, 90),
        lean(r([(22.6, -7), (30.8, -6.6), (30.3, -2.6), (22.2, -3)]), 11.2, 12.9, 1.4, 90),
        P(r([(22, -2.2), (30, -1.6), (29, 6.9), (21.2, 6.3)]), 11.2, 13.8, .9, 'hipped'),
        # its arm to the east
        P(r([(29.9, 11.9), (31.8, 1.4), (37.6, 3), (52.6, 9), (49.4, 17), (39.6, 13.4)]), 0, 10.8),
    ]
    for k in range(4):
        a, o = 33 + 4.4 * k, 2.9 + 1.72 * k
        p.append(lean(r([(a, o), (a + 3.9, o + 1.5), (a + 1.5, o + 7.4 - .3 * k), (a - 2.2, o + 6.2 - .3 * k)]), 10.8, 12.1, 1.1, 20))
    o = r([(-15.6, -16.1), (15.9, -16.1), (15.9, -18.6), (33.4, -15.8), (31.2, 1.3), (37.6, 3), (52.6, 9), (49.4, 17),
           (39.6, 13.4), (29.9, 12.2), (29.4, 15.7), (15.7, 14.2), (15.7, 22.6), (9.8, 23.4), (6.1, 23.4), (6, 52.4),
           (-12.6, 52.4), (-12.6, 27.5), (-9, 27.5), (-12, 23.4), (-11.6, 9.1), (-12.4, 3), (-7.8, 3), (-7.8, -8.5), (-15.6, -8.5)])
    # the boulevard front: upper windows over the row of openings
    return {'o': [o], 'p': p, 'v': 40, 'g': [
        '.....#.....',
        '..#######..',
        '###########',
        '##.##.##.##',
        '##.##.##.##',
        '###########',
        '###########',
        '#..#...#..#',
        '#..#...#..#',
        '#..#...#..#']}

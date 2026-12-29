"""Haugesund Billedgalleri, Erling Skjalgssons gate 4, Haugesund: a white timber house joined by a low glazed passage to the
gallery building of 1978 by the architect David Sandved (date and architect: the Fjord Norway tourist page and an encyclopedia).

The 1978 building has a two-storey block facing the garden, with a recessed glass ground floor, a concrete band and a sloping
tiled skirt round its flat roof; behind it a long low gallery under nine rows of roof lights, and a tall closed hall at the south end.

Sources: two garden photographs (Fjord Norway; Haugalandmuseet), the national 1 m lidar and OpenStreetMap's outline. Measured,
above the ground in front of the entrance (22 m above the sea): house ridge 10.0 m, eaves 6.4; garden block 7.0; hall 7.8; gallery
about 5.0 to 6.0; passage 3.3. Estimated: the storey bands of the garden block, the exact section of the roof lights.
Left out: chimneys, balcony rail and the garden's sculptures.

Frame: h.site(90) at 59.418758, 5.263586: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 59.41875833, 5.26358611)
    P, x, r = h.part, s.box, s.ring
    house = [(17.1, 11.4), (32.7, 13.4), (33.9, 4.3), (18.3, 2.2)]
    p = [
        P(r(house), 0, 10, 3.6, 'hipped'),
        P(r([(22.6, 2.9), (30, 3.9), (30.2, 2.5), (22.8, 1.5)]), 0, 3.4),
        # the glazed passage
        P(r([(6.8, 7.6), (13.4, 5.5), (17.8, 6), (17.3, 9), (14, 8.7), (8.4, 12)]), 0, 2.5),
        P(r([(6.8, 7), (13.4, 5), (17.8, 5.5), (17.3, 9.5), (14, 9.2), (8, 12.8)]), 2.5, 3.3),
        # the garden block
        P(r([(-6.5, 4.9), (6.1, 4.5), (8.3, 14.6), (0.2, 19.3), (-5.2, 18)]), 0, 2.9),
        P(r([(-6.5, 4.9), (6.1, 4.5), (9.2, 15.5), (0.4, 20.7), (-5.2, 18.6)]), 2.9, 4.2),
        P(r([(-6.5, 4.9), (5.6, 5), (8.2, 15.1), (0.2, 19.8), (-5.2, 18.4)]), 4.2, 5.6),
        P(r([(-6.5, 4.9), (5.9, 4.7), (8.8, 15.4), (0.4, 20.3), (-5.2, 18.5)]), 5.6, 6.3),
        P(r([(-6.3, 5.4), (5.4, 5.2), (8.1, 15.1), (0.3, 19.7), (-5.2, 18)]), 6.3, 7),
        # the long gallery, the lower strip on its garden side and the hall
        P(r([(-15.2, 2), (-7.4, 1.7), (-6.5, 4.9), (-5.6, 11.4), (-15.6, 11.4)]), 0, 4.2),
        P(r([(-15.6, 11.4), (-5.6, 11.4), (-5.2, 33.4), (-16.4, 33.4)]), 0, 5),
        P(r([(-5.3, 18.6), (0.2, 20.7), (-0.7, 29.1), (-2.4, 29.1), (-5, 40.8), (-5.2, 33.4)]), 0, 3.5),
        P(r([(-16.4, 33), (-5.2, 33.4), (-5, 40.8), (-18.9, 40), (-20.8, 34)]), 0, 3.9),
        P(r([(-22.4, 40.8), (-18.9, 39.8), (-2.1, 40.9), (0.1, 47.3), (-10.7, 51), (-19.2, 50.6)]), 0, 7.8),
    ]
    for i in range(9):
        o = 11.45 + i * 2.44
        p.append(P(x(-15.4, -5.6, o, o + 2.44), 5, 6, 1, 'gabled'))
    o = [(-15.2, 2), (-7.4, 1.7), (-6.5, 4.9), (6.1, 4.5), (6.8, 7), (13.4, 5), (17.8, 5.5), (18.3, 2.2), (22.6, 2.8), (22.8, 1.5),
         (30.2, 2.5), (30, 3.7), (33.9, 4.3), (32.7, 13.4), (17.1, 11.4), (17.3, 9.5), (14, 9.2), (8.4, 12.6), (9.2, 15.5), (0.4, 20.7),
         (-0.7, 29.1), (-2.4, 29.1), (-5, 40.8), (-2.1, 40.9), (0.1, 47.3), (-10.7, 51), (-19.2, 50.6), (-22.4, 40.8), (-18.9, 39.7),
         (-20.8, 34), (-16.4, 32.8)]
    return {'o': [r(o)], 'p': p, 'v': 5, 'g': [
        '.......##..',
        '......####.',
        '####.######',
        '####.######',
        '#..#.#.#.##',
        '####.######',
        '####.######',
        '.#..###.#.#',
        '.#..#.#.#.#',
        '.#..#.#####']}

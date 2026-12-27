"""Instituto de Artes Gráficas de Oaxaca (IAGO), Macedonio Alcalá 507, Oaxaca: an old one-storey house with a red front,
flat roofs, a small planted patio with columns and a second, larger court under a vine.

From photographs of the street door, the patio and the court (Flickr) and Esri World Imagery from above. The place is
OpenStreetMap's outline (relation 5283357); the patio, the sloping roofs of its walks and the court are measured on the aerial
view, which lies about 7 m further north. No height is published: the front (5.3 m) is scaled from the door and a cyclist
before it, the other roofs are estimated.
`along` runs south down the street front from its north corner; `out` runs west, into the plot.
"""


def draw(h):
    s = h.site(192.7, 17.066512, -96.723658)        # the north-east corner
    part = h.part
    L, D, ROOF, WALK, EAVE = 30.0, 28.2, 4.8, 4.6, 3.7
    p = [part(s.ring([(0, 0.6), (9.4, 0.6), (9.4, 17.8), (12, 17.8), (12, D), (1, D)]), 0, ROOF),     # the north range
         part(s.box(9.4, 24.7, 0.6, 4.9), 0, ROOF),                                                 # the street range
         part(s.ring([(24.7, 0.6), (L, 0.6), (L, D), (25.8, D), (25.8, 17.5), (24.7, 17.5)]), 0, ROOF),     # the south range
         part(s.box(9.4, 24.7, 12.4, 17.6), 0, ROOF),                                               # between patio and court
         part(s.box(12, 25.8, 27.6, D), 0, 4.3)]                                                    # the court's back wall
    # The walks round the patio (7 by 3.4 m), their roofs falling towards it.
    a0, a1, o0, o1 = 9.4, 24.7, 4.9, 12.4
    b0, b1, q0, q1 = 14.1, 21.1, 7.0, 10.4
    for pts, falls in (([(a0, o0), (a0, o1), (b0, q1), (b0, q0)], 193), ([(a1, o0), (a1, o1), (b1, q1), (b1, q0)], 13),
                       ([(a0, o0), (a1, o0), (b1, q0), (b0, q0)], 283), ([(a0, o1), (a1, o1), (b1, q1), (b0, q1)], 103)):
        p.append([[s.ring(pts)], EAVE - 0.3, WALK, round(WALK - EAVE, 2), 'skillion', falls, 0])
    # The columns of the patio.
    for a in (14.3, 17.6, 20.9):
        for q in (6.8, 10.6):
            p.append(part(s.box(a - 0.25, a + 0.25, q - 0.25, q + 0.25), 0, EAVE - 0.3))
    # The street wall with its stone coping, the door's frame and its steps; the parapet on the north side.
    p += [part(s.box(0, L, 0, 0.6), 0, 5.1), part(s.box(0, L, -0.12, 0.7), 5.1, 5.3), part(s.ring([(0, 0.7), (0.5, 0.7), (1.5, D), (1, D)]), ROOF, 5.1)]
    d = 17.6
    p += [part(s.box(d - 1.35, d - 0.9, -0.15, 0), 0, 2.5), part(s.box(d + 0.9, d + 1.35, -0.15, 0), 0, 2.5),
          part(s.box(d - 1.7, d + 1.7, -0.2, 0), 3.9, 4.15), part(s.box(d - 1.6, d + 1.6, -0.7, 0), 0, 0.2),
          part(s.box(d - 1.3, d + 1.3, -0.4, 0), 0.2, 0.4)]
    o = [s.ring([(0, 0), (L, 0), (L, D), (1, D)]), s.box(b0, b1, q0, q1), s.box(12, 25.8, 17.6, 27.6)]
    # Its mark: the long low front under its coping, the door with its stone jambs and lintel shelf, the steps.
    mark = ['###########',
            '...........',
            '###########',
            '###.....###',
            '###########',
            '####...####',
            '####...####',
            '####...####',
            '..#######..']
    # The front faces east on the pedestrian street: the camera looks west, a little south.
    return {'o': o, 'p': p, 'v': 262, 'g': mark}

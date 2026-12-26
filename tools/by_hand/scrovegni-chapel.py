"""Cappella degli Scrovegni (Arena Chapel), Padua (consecrated 1305; frescoed inside by Giotto).

Plan: OpenStreetMap's outline (nave about 21.5 by 10 m outside, the narrower polygonal choir, the block on its north side)
and its outline of the glass visitors' entrance to the north. Published: the nave's inside, 20.88 by 8.41 m and 12.65 m
high. The outside heights are estimated from photographs on Wikimedia Commons, scaled by the front's width: the west
front ("La Cappella degli Scrovegni.JPG": eaves about 12.7 m, ridge about 15.7 m), the south side ("... Südseite.jpg":
the many-sided tower over the choir stands a little above the ridge), the choir from the north-east ("... Choir
exterior.JPG": the north block nearly as high as the nave). The glass entrance is seen only in the straight-down aerial
(Esri World Imagery); its 3.5 m is a guess. The Roman arena's wall beside it is left out. `along` runs from the west
front to the choir, bearing 62; `out` runs to the south side.
"""


def draw(h):
    s = h.site(62, 45.411818, 11.879536)
    part = h.part
    p = []
    # The nave: one brick hall under one gabled roof, and the small pinnacle on the front's gable.
    p.append(part(s.ring([(-16.4, -0.2), (-15.9, -10.4), (6.3, -9.3), (6.0, 1.0)]), 0, 15.7, 3.0, 'gabled'))
    p.append(part(s.box(-16.6, -15.9, -5.7, -5.0), 15.6, 17.4, 0.9, 'pyramidal'))
    # The choir, narrower, and the many-sided tower that stands on its end.
    p.append(part(s.ring([(6.0, -0.9), (6.2, -6.9), (10.0, -6.8), (9.8, -0.8)]), 0, 14.6, 1.9, 'gabled'))
    choir = [(8.6, -5.0), (10.0, -6.7), (13.2, -6.5), (15.1, -5.1), (14.8, -2.4), (12.8, -0.7), (9.7, -0.9), (8.5, -2.6)]
    p.append(part(s.ring(choir), 0, 15.6))
    eaves = [(11.8 + (a - 11.8) * 1.12, -3.8 + (o + 3.8) * 1.12) for a, o in choir]
    p.append(part(s.ring(eaves), 15.6, 17.2, 1.4, 'pyramidal'))
    # The block on the north side of the choir.
    p.append(part(s.ring([(6.2, -6.8), (6.4, -12.9), (12.0, -12.6), (11.6, -6.6)]), 0, 13.2, 1.2, 'hipped'))
    # The glass entrance where visitors wait, and its short passage.
    p.append(part(s.ring([(4.8, -13.9), (4.5, -9.6), (6.2, -9.4), (6.5, -13.6)]), 0, 3.2))
    p.append(part(s.ring([(6.4, -21.4), (9.0, -20.9), (13.1, -20.1), (11.6, -13.2), (4.8, -13.9)]), 0, 3.5))
    o = [s.ring([(-16.4, -0.4), (-15.9, -10.4), (4.5, -9.4), (4.8, -13.9), (6.4, -21.4), (13.1, -20.1), (11.6, -13.2),
                 (12.0, -12.6), (11.6, -6.6), (13.2, -6.5), (15.1, -5.1), (14.8, -2.4), (12.8, -0.7), (6.7, -1.1), (6.6, 1.0)])]
    # Its mark: the plain gabled front with its three-light window and its door.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '####.#.####',
            '####.#.####',
            '###########',
            '###########',
            '####...####',
            '####...####']
    # Seen from the south-west: the front and the long south side.
    return {'o': o, 'p': p, 'v': 35, 'g': mark}

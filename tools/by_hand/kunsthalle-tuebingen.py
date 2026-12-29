"""Kunsthalle Tuebingen: opened in 1971 (e-flux directory), closed for repairs and an added exhibition room until spring
2017, set into the slope above the town.

A flat-roofed foyer with a glazed entrance porch leads to white exhibition halls that climb the hill in steps, each a little
higher and set a little back from the last, with one large hall under seven rows of glass saw-tooth roof. Below them, joined
by a glazed walk, stands the low white front building turned to the street, with a taller flat block at its back.

Measured: outlines (OpenStreetMap) and all roof heights (Baden-Wuerttemberg's open 1 m lidar). The ground climbs about 6 m across
the site and the drawing has one level, so heights are counted from halfway between the street and the entrance: front
building 5.0 m, block behind it 5.9, foyer 6.8, halls 8.3 to 12.0, glass roof 8.9 to 11.3. Seen in photographs: the street side,
the entrance and the roofs from above. The uphill sides are known from the aerial only.
Left out: steps, railings, the flush skylights on the halls and the balcony windows.

`along` runs east-north-east, up the slope (bearing 65), `out` runs south-south-east.
"""


def draw(h):
    B = 65
    s = h.site(B, 48.5419, 9.04778)
    b, r, part = s.box, s.ring, h.part
    p = [part(b(-28.6, -17.7, 0.7, 8.7), 0, 1.8),                                              # the low forecourt building
         part(r([(-17.7, -0.7), (-12, -0.7), (-11.7, -17.5), (-0.6, -17.6), (-0.6, -0.2), (-4.5, -0.2), (-4.5, 8.7), (-17.7, 8.7)]), 0, 5.3),
         part(r([(-12, -0.7), (-11.7, -17.5), (-0.6, -17.6), (-0.6, -0.7)]), 5.3, 6.8),        # the foyer
         part(b(-19.4, -11.9, -6.1, -0.7), 0, 4.9, 1.2, 'gabled'),                             # the glazed entrance porch
         part(b(-9.4, -2.7, -20.6, -17.5), 0, 6.9),
         part(b(-9.4, -2.7, -20.6, -8.4), 6.9, 9.6, 2.7, 'skillion'),                          # the tilted roof on the foyer
         part(b(-0.6, 12.8, -25.6, -0.2), 0, 8.9),                                             # the large hall
         part(b(-4.5, 2.7, -0.2, 10.8), 0, 8.3),                                               # the halls, climbing
         part(b(2.7, 9.7, -2.6, 8.8), 0, 9.4),
         part(b(9.7, 16.8, -3.8, 6.9), 0, 10.8),
         part(b(12.8, 17.7, -22.3, -19.9), 0, 7.6),
         part(r([(12.8, -19.9), (19.7, -19.9), (19.7, -11.7), (21.8, -11.7), (21.8, -3.9), (23.7, -3.9), (23.7, 4.8), (16.8, 4.8),
                 (16.8, -3.8), (12.8, -3.8)]), 0, 11.8),
         part(r([(23.8, -16.2), (31.1, -16.2), (31.2, 2.5), (23.7, 2.5), (23.7, -3.9), (21.8, -3.9), (21.8, -11.7), (23.8, -11.7)]), 0, 12.0),
         # the front building, with the diagonal walk that leads on to the entrance
         part(r([(-30.0, -32.1), (-28.7, -31.1), (-30.8, -29.0), (-30.0, -28.3), (-35.1, -23.1), (-28.0, -16.2), (-21.0, -23.3), (-19.1, -21.4),
                 (-19.1, -31.9)]), 0, 5.0),
         part(b(-24.5, -10.1, -46.7, -31.9), 0, 5.9),
         part(r([(-21.0, -23.3), (-22.5, -21.7), (-13.9, -13.0), (-13.9, -6.1), (-11.9, -6.1), (-11.8, -15.2), (-13.0, -15.3), (-19.1, -21.4)]), 4.3, 4.7)]
    p[5][5] = B - 90 + 360                                                                     # it falls downhill, to the north
    p[-2][0].append(b(-17.3, -12.0, -35.4, -33.2))                                             # its small light court
    for k in range(7):
        c = -24.9 + 2.71 * k
        p.append(part(b(0.6, 11.8, c, c + 2.71), 8.9, 11.3, 2.4, 'gabled'))                    # the rows of the glass roof
    o = [r([(-28.6, 0.7), (-17.7, 0.7), (-17.7, -0.7), (-19.4, -0.7), (-19.4, -6.1), (-11.9, -6.1), (-11.7, -17.5), (-9.4, -17.5), (-9.4, -20.6),
            (-2.7, -20.6), (-2.7, -17.6), (-0.6, -17.6), (-0.6, -25.6), (12.8, -25.6), (12.8, -22.3), (17.7, -22.3), (17.7, -19.9), (19.7, -19.9),
            (19.7, -11.7), (23.8, -11.7), (23.8, -16.2), (31.1, -16.2), (31.2, 2.5), (23.7, 2.5), (23.7, 4.8), (16.8, 4.8), (16.8, 6.9), (9.7, 6.9),
            (9.7, 8.8), (2.7, 8.8), (2.7, 10.8), (-4.5, 10.8), (-4.5, 8.7), (-28.6, 8.7)]),
         r([(-30.0, -32.1), (-28.7, -31.1), (-30.8, -29.0), (-30.0, -28.3), (-35.1, -23.1), (-28.0, -16.2), (-21.0, -23.3), (-19.1, -21.4),
            (-19.1, -31.9), (-10.1, -31.9), (-10.1, -46.7), (-24.5, -46.7), (-24.5, -31.9)])]
    # Its mark: the glass saw-tooth roof above the stepped white blocks.
    mark = ['.#..#..#...',
            '#########..',
            '#########..',
            '###########',
            '###########',
            '......#####',
            '####..#.###',
            '####..#.###',
            '####..#.###']
    # From the street corner below, over the front building to the halls behind.
    return {'o': o, 'p': p, 'v': 112, 'g': mark}

"""Museu Can Framis, Barcelona (Jordi Badia, BAAS; completed 2008, as Arquitectura COAM no. 357 prints).

Two old factory sheds kept with their gabled roofs, joined at the west end by a new concrete bar that makes a court
between them. The bar runs on past the south shed as an overhanging box, with a taller stair block at the corner; a
low concrete canopy closes the court's east side.
Published: the section and plan in Arquitectura COAM no. 357, with a scale bar: bar 8.8 m, stair block 12.7 m, north
shed 8.1 m to the eaves and 10.5 m to the top of its ridge vent. Measured: the walls, from the Spanish cadastre and
OpenStreetMap, which agree, over the state aerial photograph. Estimated: the south shed (eaves 11.7 m, ridge vent
14.2 m) from the state lidar and photographs; the depth of the glass box at its corner; the canopy's line and height
(3.3 m) from the plan and a photograph with a person. Heights are above the court; the park around lies higher and
lower. Left out: the old factory chimney behind the bar, and the neighbouring university building.

`along` runs east-south-east (bearing 120) with the north shed; `out` runs south-south-west.
"""


def draw(h):
    s = h.site(120, 41.40315, 2.195)
    part = h.part

    def shed(c, eave, ridge, vent):
        # c: the four corners, west north, east north, east south, west south
        out = [[[s.ring(c)], 0, ridge, round(ridge - eave, 2), 'gabled', None, 0]]
        w = [((c[0][i] + c[3][i]) / 2) for i in (0, 1)]
        e = [((c[1][i] + c[2][i]) / 2) for i in (0, 1)]
        dx, dy = e[0] - w[0], e[1] - w[1]
        a = [w[0] + dx * 0.04, w[1] + dy * 0.04]
        b = [w[0] + dx * 0.96, w[1] + dy * 0.96]
        out.append(part(s.ring([(a[0], a[1] - 0.7), (b[0], b[1] - 0.7), (b[0], b[1] + 0.7), (a[0], a[1] + 0.7)]), ridge - 0.6, vent))
        return out

    p = shed([(-44.0, -27.1), (23.8, -25.7), (25.3, -17.1), (-44.1, -18.3)], 8.1, 10.0, 10.5)
    p += shed([(-12.4, 11.6), (29.6, 19.8), (31.2, 30.8), (-13.6, 22.1)], 11.7, 13.7, 14.2)
    p += [
        part(s.ring([(29.6, 19.8), (32.4, 20.3), (34.4, 31.4), (31.2, 30.8)]), 0, 13.2),        # its concrete east end
        part(s.ring([(-12.4, 11.3), (-6.1, 12.5), (-6.9, 16.6), (-13.2, 15.4)]), 0, 14.2),      # and glass corner
        # The new bar, its south end hanging over the slope.
        part(s.ring([(-21.5, -18.3), (-12.5, -18.3), (-15.7, 11.0), (-17.2, 20.6), (-25.7, 19.6)]), 0, 8.8),
        part(s.ring([(-25.7, 19.6), (-17.2, 20.6), (-18.2, 29.4), (-26.9, 28.1)]), 2.8, 8.8),
        part(s.ring([(-21.3, 11.2), (-15.6, 11.8), (-16.8, 20.4), (-22.5, 19.7)]), 0, 12.7),    # the stair block
        part(s.ring([(-15.6, 12.4), (-12.6, 12.7), (-13.6, 20.6), (-16.8, 20.2)]), 0, 11.5),    # the glazed link
        # The canopy between the sheds' east ends.
        part(s.ring([(20.6, -17.2), (24.8, -17.2), (32.0, 20.2), (27.8, 19.4)]), 2.8, 3.3),
    ]
    for o in (-9.5, -0.5, 9.0):                                                                 # on concrete fins
        a = 20.9 + (o + 17.2) * 0.194
        p.append(part(s.box(a, a + 3.6, o, o + 0.6), 0, 2.8))
    outline = [s.ring([(-44, -27.1), (23.8, -25.7), (25.3, -17.1), (-12.5, -18), (-15.7, 11), (-12.4, 11.6), (29.6, 19.8),
                       (32.4, 20.3), (34.4, 31.4), (-13.6, 22.1), (-17.2, 20.6), (-18.2, 29.4), (-26.9, 28.1),
                       (-21.5, -18.2), (-44.1, -18.3)])]
    # The court between its two old sheds, with the concrete bar across the end.
    mark = ['.#.........',
            '###.....#..',
            '####...###.',
            '####...####',
            '#.#########',
            '#.#########',
            '###.....#.#',
            '#.#.....#.#',
            '###########']
    # Into the court, from the south-east.
    return {'o': outline, 'p': p, 'v': 318, 'g': mark}

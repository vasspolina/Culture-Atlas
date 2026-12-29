"""Museo de Arte Colonial de San Francisco, Santiago: the friary beside the church of San Francisco on the Alameda, three
tiled two-storey wings round a garden court with arcades below and a timber gallery above.

The outline and the court are OpenStreetMap's (its "Convento San Francisco"); the ridges, the low roofs at the
south-west corner and the off-centre ridge of the east wing are from an aerial photograph (Esri World Imagery). The
white entrance block beside the church door, the round arches on heavy columns and the gallery over them are from
photographs on Flickr. No height is published: the eaves, 7.6 m, are scaled from a person at the entrance, the ridges
are estimated. The church with its clock tower, which closes the north side of the court, is a building of its own and
is not drawn. The street side of the east wing was not seen in a photograph.
Points are (east, north) in metres from -33.443839, -70.647564.
"""


def draw(h):
    s = h.site(0, -33.44383889, -70.64756389)
    part = h.part

    def way(*pts):
        r = [s.at(n, e) for e, n in pts]
        return r + [r[0]]

    outline = way((-38.4, 32.7), (-30.8, 33.9), (-29.7, 24.6), (-22.7, 20.1), (-17.4, -23.6), (23.2, -18.9), (20.5, 25.4),
                  (30.1, 35.3), (35.4, 31.8), (37.3, -34.4), (32, -35.1), (-6.5, -39.6), (-4.9, -55.8), (-27, -58.4),
                  (-28.4, -47.4), (-31.8, -9.8), (-33.7, -10))
    p = [
        # The entrance block beside the church.
        part(way((-38.4, 32.7), (-30.8, 33.9), (-29.7, 24.6), (-37.4, 23.6)), 0, 7.4),
        part(way((-39, 33.3), (-30.3, 34.5), (-29.2, 24.2), (-37.9, 23)), 7.4, 10, 2.4, 'hipped'),
        part(way((-38.5, 33), (-30.8, 34.1), (-30.8, 33.9), (-38.4, 32.7)), 4.3, 4.7),
        part(way((-36.1, 33.4), (-33.4, 33.8), (-33.4, 33.5), (-36.1, 33.1)), 0, 3.1),
        # The west wing, its rooms set back behind the arcade.
        part(way((-37.3, 23.6), (-26.3, 22), (-20.6, -23.8), (-19.4, -36), (-29.6, -37), (-31.8, -9.8), (-33.7, -10)), 0, 7.4),
        part(way((-37.9, 23.4), (-22.5, 20.6), (-15.9, -32.2), (-30.2, -34)), 7.4, 11.4, 3.8, 'gabled'),
        # The south wing.
        part(way((-20.6, -26.9), (27, -21.6), (32, -35.1), (-19.5, -41)), 0, 7.4),
        part(way((-19, -23.4), (30, -17.7), (32.4, -35.5), (-17, -41.2)), 7.4, 11.2, 3.6, 'gabled'),
        # The east wing, its ridge nearer the street.
        part(way((23.8, 28.8), (30.1, 35.3), (35.4, 31.8), (37.3, -34.4), (27, -35.7), (26.5, -20)), 0, 7.4),
        [[way((20.1, 25.2), (31, 34.7), (32.5, -35.2), (23.8, -36.2))], 7.4, 11.0, 3.4, 'skillion', 266, 0],
        [[way((31, 34.7), (35.9, 31.5), (37.8, -34.6), (32.5, -35.2))], 7.4, 11.0, 3.4, 'skillion', 88, 0],
        # The low roofs at the south-west corner.
        part(way((-29.3, -38), (-19.6, -41), (-6.5, -39.6), (-4.9, -55.8), (-27, -58.4), (-28.4, -47.4)), 0, 4.6),
    ]
    # The three arcades: round columns, the wall over the arches, the timber posts of the gallery above.
    for (e0, n0), (e1, n1), (x, y) in (((-22.7, 20.1), (-17.4, -23.6), (-3.4, -0.4)),
                                       ((-17.4, -23.6), (23.2, -18.9), (0.4, -3.2)),
                                       ((23.2, -18.9), (20.5, 25.4), (3.3, 0.2))):
        p.append(part(way((e0, n0), (e1, n1), (e1 + x, n1 + y), (e0 + x, n0 + y)), 3.5, 4.8))
        for i in range(10):
            f = (i + 0.5) / 10
            e, n = e0 + (e1 - e0) * f + x * 0.12, n0 + (n1 - n0) * f + y * 0.12
            p.append(part(s.circle(n, e, 0.5, 10), 0, 3.5))
            p.append(part(s.box(n - 0.15, n + 0.15, e - 0.15, e + 0.15), 4.8, 7.4))
    # The white entrance block: tiled roof, the saint's niche, the door between two lanterns.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '.#...#...#.',
            '.#..#.#..#.',
            '.#..###..#.',
            '.#########.',
            '.#..###..#.',
            '.#.#####.#.',
            '.#..###..#.',
            '.#..###..#.']
    return {'o': [outline], 'p': p, 'v': 150, 'g': mark}

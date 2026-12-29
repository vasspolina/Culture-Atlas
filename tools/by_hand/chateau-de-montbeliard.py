"""Chateau de Montbeliard (chateau des ducs de Wurtemberg), Montbeliard, on a rock over the lower town.

A long four-storey range with a hipped roof stands lengthwise on the rock. At its east end two round towers with bell-shaped slate roofs
and lanterns stand either side of a gabled house, each with a slender stair turret; a wing and a tall pointed tower stand out to the
north. The rock is held by terrace walls 13 to 21 m high.

Sources: photographs from the east, south-east and north-east and in the court (montagnes-du-jura.fr, parismatch.be, Panoramax street
views); OpenStreetMap; IGN's aerial photographs and LiDAR HD. All heights are above the street at the foot of the rock. Measured, to about
half a metre: terraces, eaves and ridges of the range, wing and pointed tower, white tower up to its lantern. Estimated from
photographs: the roof and lantern of the brown south-east tower (the laser missed most of it), about 46 m, and the tops of the two turrets.
In the west the hill itself rises to the level of the court; the drawing ends it with a straight wall.

Frame: h.site(61.2, 47.509372, 6.801005): `along` runs east-north-east with the long range, `out` runs south-south-east, in metres.
"""


def draw(h):
    s = h.site(61.2, 47.509372, 6.801005)
    P, r = h.part, s.ring
    west, east, north, south = 241.2, 61.2, 331.2, 151.2

    def lean(pts, low, high, falls, base=0):
        return [[r(pts)], base, high, round(high - low, 1), 'skillion', falls, 0]

    def tower(a, o, radius, eave, neck, lantern, top):
        """Round tower: conical roof cut off by the lantern, small dome on top."""
        rise = neck - eave
        return [
            P(s.circle(a, o, radius, 32), 0, eave),
            P(s.circle(a, o, radius, 32), eave, round(eave + rise * 1.35, 1), round(rise * 1.35, 1), 'cone'),
            P(s.circle(a, o, 2.0, 16), eave, lantern),
            P(s.circle(a, o, 2.3, 16), lantern, top, round(top - lantern, 1), 'dome'),
        ]

    pediment = P(s.box(-12.5, 0.4, 3.0, 11.2), 0, 33.5, 3.2, 'gabled')
    pediment[6] = 1       # its gable faces the front

    p = [
        # terraces on the rock
        P(r([(-38.5, -22.3), (-4.8, -19.2), (-4.8, -7.3), (-38.5, -7.3)]), 0, 15.2),
        P(r([(-32.6, 10.0), (15.5, 10.0), (14.6, 18.5), (-1.0, 19.0), (-1.0, 20.3), (-14.5, 20.3), (-14.5, 18.6), (-32.6, 17.3)]), 0, 13.0),
        P(r([(9.3, -12.0), (15.5, -14.3), (28.5, -15.5), (29.6, -12.0), (29.6, -3.0), (9.3, -1.0)]), 0, 16.2),
        P(r([(21.0, -4.0), (30.0, -4.0), (30.9, 1.5), (26.0, 5.4), (21.0, 6.0)]), 0, 21.2),
        # long range: four planes of its roof, and the pediment
        lean([(-26.0, 1.4), (13.4, 1.4), (13.4, 10.0), (-31.5, 10.0)], 30.3, 38.2, south),
        lean([(-31.5, -7.3), (9.4, -7.3), (9.4, 1.4), (-26.0, 1.4)], 29.5, 38.2, north),
        lean([(9.4, -1.2), (13.4, -1.2), (13.4, 1.4), (9.4, 1.4)], 35.5, 38.2, north),
        lean([(-31.5, -7.3), (-26.0, 1.4), (-31.5, 10.0)], 30.0, 38.2, west),
        pediment,
        # north wing
        lean([(-4.8, -19.0), (0.6, -19.0), (0.6, -3.0), (-4.8, -3.0)], 28.0, 33.2, west),
        lean([(0.6, -19.0), (4.3, -18.0), (4.3, -3.0), (0.6, -3.0)], 30.2, 33.2, east),
        # pointed tower
        lean([(4.3, -20.7), (8.5, -20.7), (8.5, -14.6), (4.3, -10.8)], 28.7, 33.0, west),
        lean([(8.5, -20.7), (12.9, -20.7), (12.9, -10.8), (8.5, -14.6)], 28.7, 33.0, east),
        lean([(4.3, -10.8), (8.5, -14.6), (12.9, -10.8)], 28.0, 33.0, south),
        lean([(4.3, -20.7), (8.5, -24.8), (12.9, -20.7)], 28.7, 32.6, north),
        # gabled house between the towers: ridge along the range, gable to the east
        lean([(13.4, 3.2), (22.4, 3.2), (22.4, 9.0), (13.4, 9.0)], 29.8, 33.2, south),
        lean([(13.4, -2.6), (22.4, -2.6), (22.4, 3.2), (13.4, 3.2)], 29.8, 33.2, north),
    ]
    p += tower(21.3, -7.8, 5.7, 33.6, 38.8, 41.8, 43.9)
    p += tower(20.3, 12.0, 5.1, 34.2, 41.0, 43.8, 46.0)
    # stair turrets
    for a, o, eave, top in ((17.2, -1.4, 35.6, 38.8), (24.8, 8.8, 37.0, 40.4)):
        p.append(P(s.circle(a, o, 1.7, 16), 0, eave))
        p.append(P(s.circle(a, o, 1.9, 16), eave, top, round(top - eave, 1), 'cone'))
    return {
        'o': [r([(-38.5, -22.3), (-4.8, -19.2), (4.3, -18.0), (4.3, -20.7), (8.5, -24.8), (12.9, -20.7), (12.9, -13.4), (28.5, -15.5), (29.6, -12.0),
                 (30.9, 1.5), (26.4, 6.0), (25.4, 12.0), (20.3, 17.1), (14.6, 18.5), (-1.0, 20.3), (-14.5, 20.3), (-32.6, 17.3), (-32.6, -7.3),
                 (-38.5, -7.3)])],
        'p': p,
        'v': 270,
        'g': [
            '........#..',
            '.#......#..',
            '.#.....###.',
            '###....###.',
            '###.##.###.',
            '###.######.',
            '##########.',
            '###########',
            '###########',
            '###########',
        ],
    }

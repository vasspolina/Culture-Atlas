"""Museo de Bellas Artes de Badajoz (MUBA), Calle Duque de San German 3: a red-fronted town house of three floors, and
two new buildings by Estudio Arquitectura Hago (Antonio Alvarez-Cienfuegos Rubio and Emilio Delgado Martos, 2014) of
three and four floors, clad in pierced white concrete, round a court in the middle of the block.

The first new building stands beside the house on Duque de San German and ends at the court in a deep white hood over
a glass wall. The second runs from the court to Calle Melendez Valdes, narrow in the middle, with a hood at each end.

Sources: the plans, section and photographs on ArchDaily (569225, photographs by Fernando Alda): the street front, the
court fronts of both new buildings, the ground, third and roof plans; the Spanish Catastro's building parts (parcels
6056202, 6056203 and 6056211), which lie on the IGN's aerial photograph (PNOA) to about a metre. Measured: the plan
(Catastro); the house, 13.3 m, from the IGN's lidar surface model, flown before the new buildings stood. Estimated:
the new buildings' heights, 14.5 m (level with the house in the published section) and 16 m (four floors, against its
neighbour in the photographs), and the depth and slope of the hoods.

Frame: h.site(131) at the pin: `along` runs south-east down Calle Duque de San German, `out` runs south-west into the
block, in metres.
"""

# The second new building, from the court (north-west) to Calle Melendez Valdes (Catastro parcel 6056211).
OUT2 = [(1.5, 55.7), (0.9, 47.1), (11.3, 46.1), (11.9, 50.5), (23.6, 49.1), (22.9, 45.0), (36.2, 44.2), (38.1, 53.8)]


def second(P, r):
    return [
        P(r([(4.6, 55.5), (4.0, 46.8), (11.3, 46.1), (11.9, 50.5), (23.6, 49.1), (22.9, 45.0), (33.4, 44.4), (35.0, 54.0)]), 0, 16),
        # hood over the court: soffit rising outward, on the wall along the south-west side
        P(r([(3.0, 47.0), (4.0, 46.8), (4.6, 55.5), (3.6, 55.6)]), 11, 16),
        P(r([(1.9, 47.0), (3.0, 47.0), (3.6, 55.6), (2.5, 55.7)]), 12, 16),
        P(r([(0.9, 47.1), (1.9, 47.0), (2.5, 55.7), (1.5, 55.7)]), 13, 16),
        P(r([(1.4, 54.0), (4.5, 53.8), (4.6, 55.5), (1.5, 55.7)]), 0, 16),
        # hood over the street
        P(r([(33.4, 44.4), (36.2, 44.2), (38.1, 53.8), (35.0, 54.0)]), 12, 16),
        P(r([(34.7, 52.0), (37.7, 51.8), (38.1, 53.8), (35.0, 54.0)]), 0, 16),
    ]


def draw(h):
    s = h.site(131)
    P = h.part
    r = s.ring
    wall = [(-14.9, 19.5), (-13.5, 9.0), (-12.8, 3.8), (-11.9, -2.4), (-9.6, -2.4), (-10.6, 3.8), (-11.3, 9.0), (-12.6, 19.5), (-13.3, 27), (-15.9, 27)]
    p = [
        # the town house
        P(r([(-2.0, -2.6), (7.3, -2.8), (7.7, 2.4), (8.5, 14.6), (-2.3, 14.6)]), 0, 13.6, 1.6, 'hipped'),
        P(r([(-2.3, 14.6), (4.1, 14.6), (4.4, 21.4), (-2.4, 21.4)]), 0, 12.8),
        P(r([(4.1, 14.6), (8.5, 14.6), (8.9, 21.2), (4.4, 21.4)]), 0, 4),
        P(r([(-2.4, 21.4), (8.9, 21.2), (9.2, 27.4), (-2.5, 27.4)]), 0, 13.2, 1.2, 'hipped'),
        P(r([(6.2, 27.4), (11.2, 27.4), (11.6, 33.7), (6.5, 34.2)]), 0, 12.2),
        # the first new building: body, raised band along the party wall, hood over the court
        P(r([(-9.6, -2.4), (-2.0, -2.6), (-2.4, 21.4), (-2.6, 27), (-13.3, 27), (-12.6, 19.5), (-11.3, 9.0), (-10.6, 3.8)]), 0, 13.5),
        P(r(wall), 0, 14.5),
        P(r([(-15.9, 27), (-13.4, 27), (-14.4, 33.5), (-16.9, 33.5)]), 0, 14.5),
        P(r([(-13.4, 27), (-3.9, 27), (-3.9, 29.2), (-13.7, 29.2)]), 9, 14.5),
        P(r([(-13.7, 29.2), (-3.9, 29.2), (-3.9, 31.4), (-14.0, 31.4)]), 10.3, 14.5),
        P(r([(-14.0, 31.4), (-3.9, 31.4), (-3.8, 33.5), (-14.4, 33.5)]), 11.6, 14.5),
    ]
    p += second(P, r)
    return {
        'o': [r([(-16.9, 33.5), (-14.9, 19.5), (-11.9, -2.4), (-2.0, -2.6), (7.3, -2.8), (7.7, 2.4), (8.5, 14.6), (9.2, 27.4),
                 (11.2, 27.4), (11.6, 33.7), (6.5, 34.2), (6.2, 27.4), (-3.9, 27), (-3.8, 33.5)]), r(OUT2)],
        'p': p,
        'v': 221,
        'g': [
            '......#####',
            '#####.#####',
            '#####.#...#',
            '#.#.#.#...#',
            '#####.#####',
            '#.#.#.#...#',
            '#####.#...#',
            '#.#.#.#####',
            '#.#.#.#...#',
            '#.#.#.#...#',
        ],
    }

"""The Acorn, Parade Street, Penzance: a granite chapel dated 1889 on its front, now a theatre, with a steep gable in the middle
of the front and a stair up to the doors from either side.

OpenStreetMap has only a point with its name and an unnamed outline (way 1187572504) that takes in the front yard; the
walls are from the lidar. Measured: Environment Agency 1 m lidar, placed with the OSTN15 grid, above the pavement of Parade
Street (26.5 m above sea level): ridge 14.1 m, eaves 10.6 m, both roof ends hipped, gable as high as the ridge.
The ground behind stands 4 m higher than the street and a narrow area in front lies 1 m lower; the drawing stands on
the street level. From photographs: the gable's width and foot, the landing and its two stairs. Estimated: the landing
(1.5 m, where the lidar gives 1.3 to 1.5 m and a passer-by in a photograph a little more) and the steps. Left out: balustrade, urns and the twin door surround.
`along` runs south-south-east towards the street (bearing 149), `out` runs west-south-west along it.
"""


def draw(h):
    s, p = h.site(149, 50.117864, -5.537458), h.part
    steps = []
    for i in range(5):
        z = round(1.5 - 0.25 * (i + 1), 2)
        steps += [p(s.box(10.2, 12.8, 3.5 + 0.4 * i, 3.9 + 0.4 * i), 0, z), p(s.box(10.2, 12.8, -2.3 - 0.4 * i, -1.9 - 0.4 * i), 0, z)]
    parts = [
        p(s.box(-11.9, 8.3, -5.1, 6.9), 0, 14.1, 3.5, 'hipped'),
        p(s.box(1, 8.6, -1.4, 3.2), 0, 14.1, 3, 'gabled'),
        p(s.box(8.6, 10.2, -1, 2.8), 0, 1.5), p(s.box(10.2, 12.8, -1.9, 3.5), 0, 1.5),       # landing at the doors
        *steps,
    ]
    return {'o': [s.ring([(-11.9, -5.1), (8.3, -5.1), (8.3, -1.4), (10.2, -1.4), (10.2, -3.9), (12.8, -3.9), (12.8, 5.5), (10.2, 5.5), (10.2, 3.2), (8.3, 3.2), (8.3, 6.9), (-11.9, 6.9)])],
            'p': parts, 'v': 345,
            'g': ['.....#.....',
                  '....###....',
                  '...#####...',
                  '###########',
                  '#.##.#.##.#',
                  '#.##.#.##.#',
                  '###########',
                  '#.##.#.##.#',
                  '#.##.#.##.#',
                  '..#######..',
                  '.#########.']}

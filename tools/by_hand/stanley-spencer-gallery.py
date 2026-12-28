"""Stanley Spencer Gallery, Cookham: the village's Wesleyan chapel of 1846 (the gallery's own account), a gallery since 1962.

A small white chapel on the corner of the High Street under one steep tiled roof. The gable with its raised coping looks
east over the junction, with a hooded door in the middle of it; the visitors' porch, a little gabled house of banded stone,
stands on the long north side.

Measured: the outline (OpenStreetMap way 88310581) and the ridge and slope of the roof (Environment Agency 1 m lidar),
above the pavement. Estimated from photographs of the corner and the north side: the coping, the door hood and the two
heights of the porch. The narrow link at the west end is known only from above. The houses joined to it on the west and
south are not drawn.

`along` runs with the High Street front to the east (bearing 90), `out` to the south, away from the street.
"""


def draw(h):
    s = h.site(90, 51.559781, -0.707336)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        p.append([[s.box(a0, a1, o0, o1)], base, top, roof, shape, None, across])

    # The chapel under its roof, and the low link to the house next door.
    box(-6.8, 8, -2.2, 2.7, 0, 7.4, 2.4, 'gabled')
    box(-8.5, -6.8, -2.1, 2.7, 0, 5.4)
    # The east gable: its coping stands above the tiles.
    box(7.8, 8.3, -2.2, 2.7, 0, 4.8)
    box(7.75, 8.35, -2.45, 2.95, 4.8, 7.95, 2.8, 'gabled', 1)
    # The door in the gable, under a stone hood.
    box(8.3, 8.75, -.6, 1.1, 0, 2.7)
    p.append([[s.box(8.3, 8.95, -.85, 1.35)], 2.7, 3.7, .8, 'skillion', 90, 0])
    # The visitors' porch on the street.
    box(-.1, 2.7, -4.2, -2.2, 0, 4.2, 1.6, 'gabled', 1)

    outline = s.ring([(-8.5, -2.2), (-.1, -2.2), (-.1, -4.2), (2.7, -4.2), (2.7, -2.2), (8.3, -2.2), (8.3, 2.7), (-8.5, 2.7)])
    # The east gable: the tall middle window over the door, a lancet each side.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..##.#.##..',
            '.###.#.###.',
            '####.#.####',
            '##.#####.##',
            '##.#...#.##',
            '##.#...#.##',
            '####...####',
            '####...####']
    # From the junction, with the gable and the street side both in view.
    return {'o': [outline], 'p': p, 'v': 235, 'g': mark}

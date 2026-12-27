"""Musée du Luxembourg, Paris: the low gallery at the corner of the Luxembourg garden, with its pediment on the rue de
Vaugirard.

A pedimented entrance pavilion faces the street up a flight of steps; behind it a long low hall under a shallow roof, with a
narrower side hall along its west flank, runs back to the orangery. The Senate had it built for the museum in 1884-1886. The orangery itself (the Senate's) and the Petit Luxembourg next door are left out.

Measured: the outline from OpenStreetMap (French cadastre); every height from IGN's open lidar surface model (LiDAR HD, height
above ground, half-metre cells). Seen in photographs: the street front (Wikipedia, 2025) and the whole from above on IGN's
aerial photograph. The dates are the museum's own.
Estimated: the steps and the finial over the pediment.

`along` runs north, towards the street; `out` runs east, towards the Petit Luxembourg.
"""


def draw(h):
    s = h.site(2.2, 48.848611, 2.334028)
    part = h.part
    p = [
        # The entrance pavilion under its pediment, and the finial at the point of it.
        part(s.box(12.6, 20.4, -5.7, 9.2), 0, 12.3, 2.7, 'gabled'),
        part(s.box(19.4, 20.1, 1.4, 2.1), 12.0, 13.6, 0.8, 'pyramidal'),
        # The steps to the door.
        part(s.box(20.4, 21.7, -1.2, 4.7), 0, 1.5),
        part(s.box(21.7, 23.0, -1.2, 4.7), 0, 0.8),
        # The hall and the side hall.
        part(s.box(-22.8, 12.6, -5.4, 9.2), 0, 9.3, 2.5, 'gabled'),
        part(s.box(-22.8, 12.6, -12.2, -5.4), 0, 8.1, 1.2, 'gabled'),
        part(s.box(12.6, 20.1, -12.2, -5.7), 0, 9.2, 0.8, 'gabled'),
        part(s.box(1.8, 8.2, -7.6, -3.4), 6.5, 9.2),
    ]
    for q in (p[4], p[5]):
        q[5] = 92.2     # the roofs fall east and west, off a ridge that runs back from the street
    p[0][5] = p[6][5] = 92.2
    # Its mark: the pediment over the great door.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '.#########.',
            '.##.###.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '...#####...',
            '..#######..']
    # From the street, up the steps.
    return {'o': [s.box(-22.8, 20.4, -12.2, 9.2)], 'p': p, 'v': 190, 'g': mark}

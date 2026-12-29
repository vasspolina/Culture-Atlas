"""Musée de la Vie romantique, Paris: the painter Ary Scheffer's house at the end of a cobbled alley off the rue Chaptal.

A small two-storey house of five bays under a hipped slate roof faces the courtyard, its door up a flight of steps. His two
studios stand either side of the alley where it opens into the court, with their backs to the street; a narrow range runs
from the western one along the court, and a greenhouse, now the tearoom, stands in the garden beside the house.

Measured: the outline from OpenStreetMap (French cadastre), which marks the whole plot as the museum; every height from
IGN's open lidar surface model (LiDAR HD, height above ground). Seen in photographs: the court front and the view up the
alley (Wikimedia Commons; City of Paris), and the roofs from above on IGN's aerial photographs. The two studios are
described by the City of Paris.
Estimated: the eaves of the house, the steps, the roof of the greenhouse.

`along` runs up the alley to the house, to the north-north-east; `out` runs to the right of it, to the east-south-east.
"""


def draw(h):
    s = h.site(18, 48.881119, 2.33352)
    part = h.part
    p = [
        # The house, its roof overhanging a little, and the steps to its door.
        part(s.box(29.9, 39.8, -12.7, -2.3), 0, 8.4),
        part(s.box(29.5, 39.9, -13.1, -1.9), 8.4, 10.9, 2.2, 'hipped'),
        part(s.box(28.2, 29.9, -6.8, -4.2), 0, 1.6),
        part(s.box(28.2, 29.9, -8.2, -6.8), 0, 0.8),
        # The western studio, its glass sloping down to the court, and the lean-to on the alley.
        part(s.box(7.5, 14.6, -22.4, -12.0), 0, 7.2, 0.7, 'gabled'),
        part(s.box(14.6, 16.1, -17.6, -12.0), 0, 5.2),
        part(s.box(14.6, 16.1, -22.4, -17.6), 0, 6.8),
        part(s.box(7.5, 16.1, -12.0, -9.8), 0, 5.1),
        # The range along the court, high and then low.
        part(s.box(16.1, 26.4, -21.5, -17.7), 0, 6.8),
        part(s.box(26.4, 39.9, -21.4, -17.7), 0, 3.5),
        # The eastern studio and its lean-to.
        part(s.box(7.6, 16.2, -3.8, 6.9), 0, 8.0, 0.8, 'gabled'),
        part(s.box(7.6, 16.2, -5.8, -3.8), 0, 5.9),
        # The greenhouse.
        part(s.box(35.1, 39.7, -1.9, 7.3), 0, 4.1, 1.4, 'gabled'),
    ]
    west = s.ring([(7.4, -9.8), (7.5, -22.5), (23.6, -22.4), (23.6, -21.4), (40.0, -21.4), (39.9, -17.7), (16.1, -17.6), (16.1, -9.7)])
    east = s.ring([(7.6, -5.8), (16.1, -5.7), (16.3, 7.0), (7.6, 6.8)])
    house = s.ring([(29.8, -2.2), (30.0, -12.8), (39.9, -12.7), (39.7, 7.3), (35.1, 7.3), (35.1, -2.2)])
    # Its mark: five windows over five arches, the steps to the door.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#####..####',
            '####...####']
    # Up the alley, towards the house.
    return {'o': [house, west, east], 'p': p, 'v': 18, 'g': mark}

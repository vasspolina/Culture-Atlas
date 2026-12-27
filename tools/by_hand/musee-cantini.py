"""Musée Cantini, Marseille: a town house of 1694 behind its forecourt on the rue Grignan.

The three-storey middle carries a pediment; a two-storey pavilion with a rooftop dormer steps forward on either side, and a
low wing runs from each down to the street, round an open court. A long low gallery runs back beside the garden.

Measured: the outline from OpenStreetMap (French cadastre); every height from IGN's open lidar surface model (LiDAR HD,
height above ground, half-metre cells). Seen in photographs: the court front, in the Marseille tourist office's picture and
an old one on Wikimedia Commons, and the whole from above on IGN's aerial photograph. The date is the tourist office's.
Estimated: the size of the dormers. That the garden gallery belongs to the museum is read from the plan, not stated.

`along` runs up the rue Grignan to the east-north-east; `out` runs away from the street, to the south-south-east.
"""


def draw(h):
    s = h.site(73.03, 43.292226, 5.378198)
    part = h.part
    p = [
        # The middle, its ridge running back from the pediment.
        part(s.box(-4.7, 4.7, -4.1, 11.6), 0, 14.9, 1.0, 'gabled'),
        # The two sides: the full height set back, the lower pavilion with its cornice in front, a lean-to behind.
        part(s.box(-9.8, -4.7, -2.4, 9.5), 0, 15.5),
        part(s.box(4.7, 10.2, -2.4, 9.5), 0, 15.9),
        part(s.box(-9.8, -4.3, -5.9, -2.4), 0, 10.6),
        part(s.box(4.7, 10.2, -5.9, -2.4), 0, 10.6),
        part(s.box(-9.8, -4.7, 9.5, 11.6), 0, 10.1),
        part(s.box(4.7, 10.2, 9.5, 11.6), 0, 10.1),
        part(s.box(-7.6, -5.4, -5.0, -2.4), 10.6, 13.4),
        part(s.box(5.8, 8.0, -5.0, -2.4), 10.6, 13.4),
        # The wings of the forecourt.
        part(s.ring([(-9.8, -18.2), (-5.2, -18.2), (-5.3, -8.3), (-6.2, -8.3), (-6.2, -5.8), (-9.8, -5.8)]), 0, 5.3),
        part(s.box(5.9, 10.3, -18.3, -8.4), 0, 4.7),
        # The gallery beside the garden.
        part(s.box(4.1, 10.2, 11.6, 36.4), 0, 9.4, 0.6, 'gabled'),
    ]
    house = s.ring([(-9.8, -18.2), (-5.2, -18.2), (-5.3, -8.3), (-6.2, -8.3), (-6.2, -5.8), (-4.3, -5.8), (-4.3, -4.1), (4.7, -4.1),
                    (4.7, -5.9), (10.2, -5.9), (10.2, 36.4), (4.1, 36.4), (4.1, 11.6), (-9.8, 11.6)])
    east = s.box(5.9, 10.3, -18.3, -8.4)
    # Its mark: the pediment over the door, the lower pavilions either side.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#']
    # From the street, into the court.
    return {'o': [house, east], 'p': p, 'v': 163, 'g': mark}

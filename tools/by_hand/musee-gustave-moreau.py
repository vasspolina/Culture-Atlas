"""Musée Gustave Moreau, Paris: the painter's town house, made over as a museum in his lifetime.

A narrow four-storey front of stone and brick on the rue Catherine-de-La-Rochefoucauld, with a deep cornice, a low attic set
back above it and a roof that climbs towards the garden, over the two floors of tall studios. Albert Lafon was asked to turn
the family house into a museum in 1895; it opened in 1903 (both from the museum's site).

Measured: the outline from OpenStreetMap (French cadastre); every height from IGN's open lidar surface model (LiDAR HD, height
above ground, half-metre cells). Seen in photographs: the street front (Flickr, with the house number 14 on it) and the whole
from above on IGN's aerial photograph. No photograph of the garden side was found: its shape is the lidar's.
Estimated: the depth of the cornice and of the attic's setback, and the chimney.

`along` runs up the street, north by east; `out` runs from the street towards the garden, east by south.
"""


def draw(h):
    s = h.site(9.5, 48.878, 2.33436)
    part = h.part
    p = [
        # The front up to its cornice, and the cornice.
        part(s.box(-15.1, -4.2, 4.7, 5.8), 0, 17.0),
        part(s.box(-15.3, -3.9, 4.1, 5.8), 17.0, 17.9),
        # The house behind, the attic above the cornice, the roof rising to the garden side.
        [[s.ring([(-15.1, 5.8), (-4.1, 5.8), (-4.0, 25.1), (-14.9, 25.3)])], 0, 23.4, 2.9, 'skillion', 279.5, 0],
        # The chimney at the north end of the attic.
        part(s.box(-5.0, -4.2, 8.4, 10.8), 17, 22.8),
        # The narrow bay on the north side.
        part(s.box(-4.1, -1.8, 12.7, 14.0), 0, 15.6),
        part(s.box(-4.1, -1.8, 14.0, 18.1), 0, 19.5),
    ]
    ring = s.ring([(-15.1, 4.7), (-4.2, 4.7), (-4.0, 12.6), (-1.8, 12.7), (-1.8, 18.1), (-4.0, 18.2), (-4.0, 25.1), (-14.9, 25.4)])
    # Its mark: the front, two arches below, the wide studio windows, the cornice and the attic.
    mark = ['.#########.',
            '.#..###..#.',
            '###########',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.#########.',
            '.#...#...#.',
            '.#...#...#.',
            '.#########.',
            '.#..###..#.',
            '.#..###..#.']
    # From across the street.
    return {'o': [ring], 'p': p, 'v': 85, 'g': mark}

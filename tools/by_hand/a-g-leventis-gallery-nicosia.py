"""A. G. Leventis Gallery, 5 Anastasios G. Leventis Street, Nicosia (Feilden Clegg Bradley Studios with J+A Philippou;
opened 2014).

A three-storey gallery of blank limestone walls, bent round a court open to the street, and a tower of apartments of the
same stone at its south-east corner, its top cut at a slope, with deep balconies stacked at one corner. One building by
one architect, so the tower is drawn with the gallery.

Measured: the plan and every height, from the architects' floor plans, roof plan and elevations (published by ArchDaily,
with scale bars): gallery 13.9 m, its raised roof 15.9 m, tower 56.7 to 60.7 m, eleven balconies 3.34 m apart. Seen: the
street side, the north side from above (photographs by Hufton + Crow) and the satellite view. Placed by fitting the plan's
corners to OpenStreetMap's outline (way 20493985), which is drawn a little crooked: right to about 2 m. The open terrace
at the tower's top is drawn solid.

`along` runs with the north side of the plan (bearing 356), `out` runs east to the street, from the south-west corner.
"""


def draw(h):
    s = h.site(356, 35.1690971, 33.3583369)
    part, ring, box = h.part, s.ring, s.box
    p = [
        # The west wing with the block that stands out from it above the ground floor.
        part(ring([(0, 0), (48.7, -13.3), (48.7, -5), (3.3, 7.2)]), 0, 13.9),
        part(ring([(29.5, -9.3), (35.2, -10.9), (35.7, -9), (30, -7.5)]), 3.4, 13.9),
        # The street wing, its slanted front hung out over the pavement.
        part(ring([(34.7, 1), (48.7, 1.8), (48.7, 22.2), (34.7, 22.2)]), 0, 13.9),
        part(ring([(39.3, 22.2), (48.7, 22.2), (48.7, 24.7)]), 3.4, 13.9),
        # Between them: the small high court, one storey up, and the glass foyer.
        part(ring([(34.7, -2), (48.7, -6), (48.7, 2), (34.7, 2)]), 0, 4.6),
        part(ring([(34.7, -2), (40.7, -3.6), (41.8, 2), (34.7, 2)]), 4.6, 13.9),
        part(ring([(22.5, 1), (35.2, -2.5), (35.2, 7.7), (22.5, 7.7)]), 0, 12.2),
        # The raised roof that runs over both wings, and the skylights.
        part(ring([(10.2, -2.5), (39.2, -8.4), (44.3, 10.3), (37.8, 10.3), (35.4, .8), (12.3, 5)]), 13.9, 15.9),
        part(ring([(23.9, -1.4), (31.6, -3.2), (32.1, -1.2), (24.4, .7)]), 15.9, 16.5),
        part(box(40.8, 42.8, 13, 19.6), 13.9, 14.7),
        # The tower: full below, one corner cut back behind the balconies, full again under the sloping top.
        part(ring([(2.1, 4.5), (23.1, 4.5), (23.1, 27), (13.1, 29.7)]), 0, 18.6),
        part(ring([(2.1, 4.5), (23.1, 4.5), (23.1, 17.7), (21.2, 17.9), (21.2, 27.5), (13.1, 29.7)]), 18.6, 54.4),
        [[ring([(2.1, 4.5), (23.1, 4.5), (23.1, 27), (13.1, 29.7)])], 54.4, 60.7, 4.0, 'skillion', 176, 0],
    ]
    # The balconies: a slab and its parapet at each floor.
    for k in range(11):
        z = 18.6 + 3.34 * k
        p.append(part(ring([(21.2, 17.7), (23.1, 17.7), (26.8, 25.8), (21.2, 27.5)]), round(z, 2), round(z + 2.1, 2)))
    outline = ring([(0, 0), (48.7, -13.3), (48.7, 24.7), (39.3, 22.2), (34.7, 22.2), (34.7, 7.7), (23.1, 7.7), (23.1, 27), (13.1, 29.7)])
    # Its mark: the slope-topped tower with its balconies, the low gallery beside it.
    mark = ['....#......',
            '..###......',
            '.####......',
            '.##.##.....',
            '.####......',
            '.##.##.....',
            '.####......',
            '.##.##.....',
            '.####.#####',
            '.####.#####',
            '.####.##..#']
    # From the street, north-east of it, looking south-west: the tower behind the gallery's front.
    return {'o': [outline], 'p': p, 'v': 248, 'g': mark}

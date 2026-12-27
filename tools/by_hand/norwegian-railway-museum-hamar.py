"""The Norwegian Railway Museum, Hamar: the main building, opened in 2003 (exhibition hall, offices and workshop).

The record's pin stands at the old open-air part of the museum. The building visitors enter lies about 520 m further
north-west along the track, and is the one drawn here: a long white hall under a low gabled roof with a glazed door for
trains in its south end, a concrete lean-to along its west side, a flat-roofed range at right angles to it on the north,
and the workshop at the east end. The old sheds and stations in the park, and the locomotive hall, are not drawn.

Measured: the outline from OpenStreetMap; every height and the steps between the roofs from the Norwegian mapping
authority's open 1 m surface model (hoydedata.no). Seen in photographs: the south end from two sides (Wikimedia Commons,
Flickr) and the whole from above. Estimated: the slope of the lean-to and the columns' thickness.

`along` runs with the south gable from west to east; `out` runs from there to the south, away from the building.
"""


def draw(h):
    s = h.site(71.7, 60.80045, 11.0276)
    part = h.part
    west = 251.7
    p = [
        # The long hall, and the concrete lean-to on its west side, which stands a little in front of the gable.
        part(s.box(-19.6, -5.4, -28.8, 42.2), 0, 9.9, 1.6, 'gabled'),
        [[s.ring([(-22.5, 2.0), (-18.4, 2.0), (-17.0, 44.0), (-23.9, 43.8)])], 0, 6.7, 2.3, 'skillion', west, 0],
        # The low strip on the hall's east side and the light shelter beside it.
        part(s.box(-5.4, -1.5, -7.9, 26.8), 0, 4.7),
        part(s.box(-0.9, 9.2, -7.6, 20.6), 0, 5.6, 1.7, 'gabled'),
        # The entrance front on the west: two storeys, and the low edge before it.
        part(s.box(-26.8, -19.6, -28.2, -8.4), 0, 7.9),
        part(s.ring([(-29.9, -30.6), (-24.5, -31.2), (-24.4, -28.1), (-26.8, -28.1), (-26.8, -6.5), (-27.6, -6.4)]), 0, 4.8),
        part(s.box(-26.8, -22.6, -8.4, -6.6), 0, 4.8),
        # The range across the north, its middle standing higher.
        part(s.box(-5.4, 16.4, -29.2, -8.0), 0, 9.0),
        part(s.box(-10.4, 16.4, -25.4, -13.2), 9.0, 10.0),
        part(s.ring([(16.4, -27.3), (28.0, -27.6), (26.4, -9.2), (16.4, -8.9)]), 0, 8.6),
        # The workshop, with four rows of rooflights, and the lower strip on its east side.
        part(s.ring([(29.0, -30.3), (38.6, -28.6), (36.0, -9.6), (25.8, -10.2), (28.0, -27.6)]), 0, 9.6),
        part(s.ring([(25.7, -10.2), (36.0, -9.6), (34.6, 1.7), (28.9, 0.6), (24.3, -0.2)]), 0, 9.0),
        part(s.ring([(38.6, -28.6), (45.2, -27.5), (40.9, 0.7), (39.6, 0.6), (39.3, 3.4), (34.6, 1.7)]), 0, 6.5),
    ]
    for o in (-26.6, -22.6, -18.6, -14.6):
        a = 28.2 - (o + 26.6) * 0.12
        p.append(part(s.ring([(a, o), (a + 9.4, o + 1.4), (a + 9.2, o + 3.2), (a - 0.2, o + 1.8)]), 9.6, 10.2))
    # The row of columns before the entrance.
    for o in (-3.0, 2.0, 7.0, 12.0, 17.0):
        p.append(part(s.circle(-30.0, o, 0.35, 10), 0, 6.0))
        p.append(part(s.circle(-30.0, o, 0.8, 10), 6.0, 6.5))
    outline = s.ring([(-24.4, -28.1), (-24.5, -31.2), (-29.9, -30.6), (-27.6, -6.4), (-22.7, -6.9), (-22.5, -8.4), (-19.9, -8.4),
                      (-19.8, 2.0), (-22.5, 2.0), (-23.9, 43.8), (-17.0, 44.0), (-17.1, 42.4), (-5.3, 42.2), (-5.4, 26.8), (-1.4, 26.8),
                      (-1.4, -7.9), (16.7, -8.2), (16.7, -9.0), (25.6, -9.2), (24.3, -0.2), (33.6, 1.4), (39.3, 3.4), (39.6, 0.6),
                      (40.9, 0.7), (45.2, -27.5), (29.0, -30.3), (28.6, -27.7), (16.4, -27.3), (16.3, -29.6), (-20.2, -28.8), (-20.1, -28.2)])
    # Its mark: the gable with the train door, and the concrete lean-to on the left.
    mark = ['......#....',
            '....#####..',
            '...#######.',
            '...###.####',
            '...#.....##',
            '.##########',
            '.####....##',
            '#####....##',
            '#####....##',
            '#####....##']
    # From the car park south-west of it, looking north-east.
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}

"""Saint Louis Art Museum, Forest Park, St. Louis (Cass Gilbert, 1904, the Palace of Fine Arts of the Louisiana Purchase
Exposition; East Building David Chipperfield with HOK, 2013).

There is no mapped file for this record. OpenStreetMap (fetched for this file) outlines the 1904 building (relation
20743888, historic, 1904), the addition behind it to the south-west (relation 20743890) and the East Building
(way 483555579, with its entrance canopy, way 1588999298), all without heights. Those outlines agree with Esri aerial
imagery and are kept here as the footprint. The museum node (Q1760539) and the record's pin both sit on the north-east
front of the 1904 building, behind the portico.

The massing follows a frontal photograph of the north-east facade from Art Hill (Wikimedia Commons,
StLouisArtMuseum.jpg), a photograph of the East Building's entrance (Commons) and the aerial view. The facade's width,
106 m, comes from the mapped outline; heights are scaled from the photograph against it, adding about 1 m of plinth hidden
behind the crest of the hill, so every height is an estimate: wings 12.5 m to their parapet with glazed skylight roofs to
15 m, the end pavilions with hipped roofs to 16.5 m, the central pavilion with its six-column portico to 16.5 m, and above
it the Sculpture Hall, whose gable with the great thermal window faces the hill, eaves 22.5 m and ridge 27 m; the aerial
view shows the hall's roof running from the front to the back of the building, about 21 m wide. The addition behind and
the East Building are drawn flat at estimated heights (10 to 12 m, and 9 m with its canopy).

`along` runs with the main facade from north-west to south-east (bearing 127.4); `out` runs square to it, from the
facade (out = -3.2, the portico at -6.6) back into the building towards the south-west. The pin is the origin.
"""


def draw(h):
    s = h.site(127.4)
    part = h.part
    main = s.ring([(-54.9, 5.6), (-54.9, -3.2), (-48.5, -3.2), (-48.5, -4.4), (-39.4, -4.5), (-39.4, -3.2),
                   (-17.2, -3.2), (-17.2, -6.6), (13.7, -6.6), (13.7, -3.2), (35.2, -3.2), (35.2, -4.2),
                   (43.7, -4.2), (43.7, -3.2), (50.7, -3.2), (50.6, 13.9), (51.9, 13.9), (51.9, 28.1),
                   (51.0, 28.1), (51.0, 47.7), (14.0, 47.7), (14.0, 51.2), (8.6, 51.2), (8.6, 53.7),
                   (-15.3, 53.7), (-15.4, 50.5), (-18.7, 50.5), (-18.8, 47.5), (-54.5, 48.1), (-55.0, 29.5),
                   (-56.3, 29.5), (-56.3, 15.4), (-54.9, 15.4)])
    west = s.ring([(-59.4, 71.8), (-59.4, 70.7), (-54.2, 70.5), (-54.5, 48.1), (-18.8, 47.5), (-18.7, 50.5),
                   (-15.4, 50.5), (-15.3, 53.7), (-15.1, 63.2), (-10.9, 63.1), (-9.9, 124.5), (-52.0, 125.1),
                   (-52.0, 120.3), (-61.0, 120.4), (-60.8, 127.8), (-66.1, 127.9), (-66.7, 92.5), (-57.3, 92.4),
                   (-57.6, 77.4), (-59.3, 77.4)])
    east = s.ring([(68.9, 9.1), (100.3, 8.4), (100.7, 38.4), (115.2, 38.3), (115.3, 59.7), (79.7, 59.8),
                   (79.8, 85.3), (57.4, 85.4), (57.4, 73.2), (24.1, 73.3), (24.0, 52.9), (37.4, 52.8),
                   (37.4, 47.8), (44.0, 47.8), (44.0, 52.5), (57.1, 52.5), (57.0, 26.3), (51.9, 26.3),
                   (51.9, 15.7), (69.0, 15.7)])
    p = []
    # The 1904 building to the wings' parapet.
    p.append(part(main, 0, 12.5))
    # The wings' glazed skylight roofs, set back behind the parapet, between the end pavilions and the centre.
    for a0, a1 in ((-38.5, -18.5), (15.0, 34.5)):
        p.append(part(s.box(a0, a1, 2.0, 44.0), 12.5, 15.0, 2.5, 'hipped'))
    # The two end pavilions on the facade, under hipped roofs.
    for a0, a1 in ((-54.9, -39.4), (35.2, 50.7)):
        p.append(part(s.box(a0, a1, -4.2, 11.0), 12.5, 16.5, 2.5, 'hipped'))
    # The central pavilion with the portico and its attic.
    p.append(part(s.box(-17.2, 13.7, -6.6, 8.0), 12.5, 16.5))
    # The Sculpture Hall above it, its gable to the hill, running back through the building.
    p.append(part(s.box(-12.3, 8.8, -2.0, 44.0), 12.5, 27.0, 4.5, 'gabled'))
    # The addition behind: a low roof terrace next to the old building, the rest flat.
    p.append(part(s.ring([(-54.5, 48.1), (-18.8, 47.5), (-15.3, 53.7), (-15.1, 63.2), (-54.3, 63.6)]), 0, 6.0))
    p.append(part(s.ring([(-54.3, 63.6), (-15.1, 63.2), (-10.9, 63.1), (-9.9, 124.5), (-52.0, 125.1),
                          (-52.0, 120.3), (-61.0, 120.4), (-60.8, 127.8), (-66.1, 127.9), (-66.7, 92.5),
                          (-57.3, 92.4), (-57.6, 77.4), (-59.3, 77.4), (-59.4, 70.7), (-54.2, 70.5)]), 0, 11.0))
    # The East Building and its entrance canopy.
    p.append(part(east, 0, 9.0))
    p.append(part(s.box(68.8, 99.0, 5.5, 9.1), 8.0, 9.0))
    # Its mark: the facade from Art Hill, the Sculpture Hall's gable and thermal window over the portico.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '.#.#####.#.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Art Hill, looking south-west at the facade.
    return {'o': [main, west, east], 'p': p, 'v': 217, 'g': mark}

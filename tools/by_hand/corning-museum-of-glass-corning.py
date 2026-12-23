"""Corning Museum of Glass, 1 Museum Way, Corning NY: a connected complex of four builds.

Harrison & Abramovitz's buildings of 1951 (the museum) and the 1950s ventilator building of the Steuben factory;
Gunnar Birkerts's gallery of 1980, raised on piers after the 1972 flood, with a lobed plan; Smith-Miller + Hawkinson's
glass admissions wedge of 2001; Thomas Phifer's Contemporary Art + Design Wing of 2015, a white glass box holding a
one-storey, 26,000 sq ft gallery over offices, with a serrated skylit roof. Phifer also reworked the black-clad
ventilator building, with its peaked roof, into the 500-seat Amphitheater Hot Shop.

Sources: OpenStreetMap's multipolygon for the museum (relation 9535785: the Birkerts lobes and the main block, taken
as the outline as it is); Esri World Imagery at zoom 19, which shows the roofs: Phifer's skylit square to the north,
the dark roofs of the ventilator building to its west, the white roofs of the 2001 wedge and the east range, the dark
1951 roofs to the south; Wikimedia Commons photographs of 2022 (from Centerway, from Museum Way, from the west car
park) and of the 2001 lobby; Architectural Record and Metropolis on the 2015 wing (20 ft gallery walls, 4 ft deep
roof joists, offices on the ground floor below the gallery). All heights are estimates from the photographs: the
Phifer box about 15 m, the 2001 glass box about 16 m, the Birkerts gallery about 13.5 m with its underside at 4.5 m,
the ventilator building about 11 m with a ridge to 15 m. The Rakow Library and the Studio stand apart to the west and
are not drawn.

`along` runs east (bearing 85, with the building's grid), `out` runs south, in metres from the pin, which stands in
the 2001 wedge.
"""


def draw(h):
    s = h.site(85)
    part = h.part
    p = []
    # The Birkerts gallery, OpenStreetMap's lobed ring: a core below at a smaller scale, the band of windows, the body.
    birkerts = [(-65.5, -21.7), (-63.4, -21.4), (-61.8, -20.5), (-60.7, -18.8), (-60.2, -16.3), (-60.2, -13.6), (-59.6, -11.9),
                (-58.1, -10.0), (-56.0, -8.9), (-53.1, -8.1), (-53.0, -9.8), (-52.3, -11.5), (-50.7, -13.0), (-48.7, -13.6),
                (-46.8, -13.7), (-44.6, -13.8), (-42.6, -14.7), (-40.6, -16.4), (-39.4, -18.2), (-39.4, -20.4), (-38.5, -22.4),
                (-37.2, -24.0), (-35.3, -24.7), (-33.1, -24.3), (-31.5, -27.8), (-32.0, -34.6), (-33.0, -37.1), (-34.9, -38.8),
                (-37.8, -40.1), (-40.2, -40.5), (-41.9, -42.0), (-42.9, -43.8), (-42.7, -46.3), (-41.5, -48.0), (-40.3, -49.0),
                (-38.4, -49.6), (-36.5, -49.2), (-35.0, -48.0), (-33.7, -46.3), (-33.7, -42.0), (-31.5, -42.2), (-29.7, -42.6),
                (-28.2, -43.5), (-26.5, -45.1), (-25.2, -46.7), (-24.1, -48.5), (-20.6, -48.3), (-20.4, -46.3), (-19.8, -44.2),
                (-18.7, -42.9), (-17.2, -42.2), (-18.1, -36.7), (-14.6, -36.7), (-14.0, -41.3), (-12.1, -41.2), (-10.4, -41.7),
                (-8.5, -42.8), (-7.1, -44.6), (-6.2, -48.0), (-5.6, -49.8), (-4.3, -51.6), (-2.0, -52.7), (0.7, -52.6),
                (0.6, -55.7), (-0.4, -58.3), (-2.6, -60.2), (-4.6, -61.3), (-4.3, -67.7), (-4.5, -69.7), (-5.6, -71.4),
                (-7.3, -73.3), (-9.8, -74.5), (-12.0, -74.7), (-12.2, -72.5), (-13.4, -70.5), (-14.9, -69.6), (-17.3, -69.2),
                (-17.4, -71.0), (-18.2, -72.8), (-19.7, -74.1), (-21.9, -75.2), (-23.7, -75.4), (-25.4, -76.0), (-27.0, -77.7),
                (-27.5, -80.0), (-27.0, -87.9), (-29.1, -88.2), (-31.7, -88.0), (-33.5, -86.7), (-34.9, -84.8), (-36.0, -82.0),
                (-36.8, -79.7), (-37.9, -78.2), (-39.3, -77.4), (-41.2, -77.1), (-42.7, -77.4), (-44.2, -78.2), (-45.3, -79.7),
                (-45.9, -81.8), (-45.9, -83.8), (-53.9, -84.4), (-56.7, -83.8), (-58.6, -82.8), (-60.1, -81.2), (-61.1, -79.1),
                (-67.1, -79.3), (-67.2, -76.2), (-66.3, -73.6), (-64.7, -71.9), (-62.1, -70.5), (-59.3, -70.0), (-57.1, -68.5),
                (-56.3, -66.4), (-61.8, -66.5), (-62.1, -64.7), (-62.7, -63.1), (-64.1, -61.8), (-65.8, -61.1), (-68.7, -61.0),
                (-68.9, -58.3), (-69.3, -50.5), (-68.2, -48.5), (-66.7, -47.0), (-65.0, -46.4), (-63.4, -46.2), (-61.7, -46.0),
                (-59.8, -44.8), (-58.9, -43.5), (-58.2, -41.5), (-58.2, -39.9), (-58.9, -38.1), (-59.8, -37.1), (-60.6, -36.1),
                (-62.2, -35.2), (-64.4, -34.8)]
    main = [(-26.4, -39.1), (-25.6, -37.4), (-18.1, -36.7), (-14.6, -36.7), (22.1, -33.3), (21.5, -23.3), (32.0, -23.4),
            (32.4, -15.4), (38.6, -15.4), (35.9, 57.4), (26.0, 58.3), (16.2, 59.3), (16.0, 33.5), (14.0, 33.2), (13.6, 38.0),
            (9.4, 86.5), (-46.8, 81.1), (-44.6, 54.2), (-78.3, 51.5), (-76.2, 25.2), (-61.6, 26.4), (-43.8, 27.8),
            (-39.7, 8.2), (-33.1, -24.3), (-31.5, -27.8), (-30.1, -39.7)]

    def en(pts):   # metres east/north of the pin to [lon, lat]
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    ce = sum(e for e, n in birkerts) / len(birkerts)
    cn = sum(n for e, n in birkerts) / len(birkerts)
    p.append(part(en([(ce + (e - ce) * 0.7, cn + (n - cn) * 0.7) for e, n in birkerts]), 0, 4.5))
    p.append(part(en([(ce + (e - ce) * 0.96, cn + (n - cn) * 0.96) for e, n in birkerts]), 4.5, 6.0))
    p.append(part(en(birkerts), 6.0, 13.5))

    # Phifer's white box to the north, its skylit roof; and the lower band that joins it to the 2001 wedge.
    p.append(part(s.box(-40, 17, -85.5, -37), 0, 15.0))
    p.append(part(s.box(-40.5, 16.5, -37, -25), 0, 11.0))
    # The ventilator building to its west: black, with a raised ridge along its length; the glazed courtyard hot shop.
    p.append(part(s.box(-73.6, -40, -58, -32), 0, 10.5))
    p.append(part(s.box(-74, -41, -54, -44), 10.5, 15.0, 3.0, 'gabled'))
    p.append(part(s.box(-73.5, -60, -32, -21), 0, 6.0))
    # The 2001 glass wedge, its west face slanting with the drive; the pin is in it.
    p.append(part(s.ring([(-40.5, -25), (16.5, -25), (15.5, 6), (-36.6, 6)]), 0, 16.0))
    # The east range along Centerway, in two blocks.
    p.append(part(s.box(16.5, 40.5, -56, -19), 0, 10.0))
    p.append(part(s.box(15.5, 38, -19, 18.5), 0, 9.0))
    # The 1951 museum to the south: a higher block and the long low range on the south edge.
    p.append(part(s.box(-35.5, -2, 6, 21), 0, 12.0))
    p.append(part(s.box(-2, 15.5, 6, 21), 0, 8.0))
    p.append(part(s.box(-33, 19.5, 21, 35.5), 0, 8.0))

    # The mark: Birkerts's lobed gallery on its piers, as seen from Museum Way.
    mark = ['...........',
            '..###..###.',
            '.#########.',
            '###########',
            '###########',
            '...........',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#']
    # Seen from Centerway: the camera looks west at the Birkerts gallery, the glass wedge and Phifer's box beyond.
    return {'o': [en(main), en(birkerts)], 'p': p, 'v': 265, 'g': mark}

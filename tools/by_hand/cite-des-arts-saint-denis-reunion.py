"""Cité des Arts, 23 rue Léopold Rambaud, Saint-Denis (L'Atelier architectes, opened 2016, on the old Jeumont
works): a small quarter of flat-roofed halls and studios on lanes. Its sign is the Fanal, the big hall wrapped in
translucent sheeting that glows at night, whose skin rises to a point at the west end; a long timber-lined canopy
on posts runs south from it to the shop; the Palaxa, a reused works hall, stands on the street.

The outlines are OpenStreetMap's, where each building carries its name (Fanal, Palaxa, Banyan, Boutik, Ateliers
Techniques, Espaces de Création, Administration). All heights are from IGN's surface model less terrain (about 1 m
rough): Fanal 12.4 m with its skin at 13 to 14 m along the edges and 16.5 m at the west end; the halls east of it
10.5, 8.6 and 8 m; the north row 8 to 8.8 m; Palaxa 8.8 m; Administration 8.5 m; the canopies about 4 m.
Photographs (image search: the architects' page latelier-archi.fr, ArchDaily, everliteconcept.com, all captioned
Cité des Arts) show the Fanal and the canopy from the west forecourt; the other buildings were seen from the air.
`along` runs east, `out` runs south, measured from the pin, which stands on the street before the Palaxa.
"""

R = {
    'admin': [(45.2, -4.0), (61.8, -3.6), (62.0, -15.1), (45.5, -15.5)],
    'boutik': [(-31.9, -14.9), (-30.1, -15.1), (-27.4, -15.3), (-14.4, -16.8), (-14.2, -14.5), (-18.5, -13.9),
               (-17.9, -8.2), (-31.3, -9.0)],
    'fanal': [(1.4, -64.5), (-32.7, -64.3), (-30.0, -42.0), (-29.6, -38.2), (4.3, -42.2), (1.6, -62.9)],
    'palaxa': [(39.5, -24.6), (38.9, -4.6), (7.5, -5.4), (8.1, -25.4), (34.3, -24.8)],
    'east1': [(25.6, -44.9), (4.3, -42.2), (1.6, -62.9), (4.7, -62.4), (22.9, -59.7), (27.5, -59.0)],
    'palaxa_n': [(8.1, -25.4), (8.0, -28.1), (34.5, -30.8), (34.3, -24.8)],
    'studios_s': [(53.2, -33.6), (52.9, -21.4), (86.3, -19.2), (85.9, -36.1)],
    'banyan': [(10.9, -81.4), (26.4, -79.6), (28.6, -79.3), (26.9, -63.4), (8.6, -66.4), (9.0, -69.1)],
    'ateliers': [(-35.6, -84.3), (-34.0, -84.2), (-15.5, -83.6), (-13.0, -83.6), (-13.0, -81.9), (-11.5, -81.7),
                 (-1.2, -80.8), (1.6, -80.6), (1.8, -82.0), (7.6, -81.0), (5.6, -67.2), (-34.9, -69.8)],
    'creation_n': [(30.6, -79.1), (32.3, -78.8), (40.7, -77.0), (40.6, -75.4), (48.7, -74.3), (54.3, -73.6),
                   (64.1, -72.4), (67.5, -71.9), (67.8, -74.8), (80.7, -73.1), (80.8, -71.9), (81.6, -61.3),
                   (65.6, -61.6), (38.6, -62.6), (28.4, -64.0)],
    'east2': [(27.5, -59.0), (28.2, -58.8), (40.7, -57.1), (42.3, -56.9), (40.4, -42.9), (25.6, -44.9)],
    'creation_s': [(84.2, -59.6), (51.6, -55.6), (42.3, -56.9), (40.4, -42.9), (45.6, -42.5), (70.0, -45.5),
                   (85.4, -45.9)],
    'west': [(-30.0, -42.0), (-32.7, -42.1), (-41.2, -42.7), (-39.8, -64.3), (-32.7, -64.3)],
    'canopy': [(-30.0, -42.0), (-32.7, -42.1), (-31.4, -29.3), (-31.7, -29.3), (-30.1, -15.1), (-27.4, -15.3)],
    'canopy2': [(-17.9, -8.2), (-5.6, -7.5), (-6.4, -15.5), (-0.4, -16.3), (-0.3, -18.4), (-14.4, -16.8),
                (-14.2, -14.5), (-18.5, -13.9)],
    'kiosk': [(-0.4, -16.3), (-6.4, -15.5), (-5.6, -7.5), (-1.1, -7.3)],
}
TOP = {'admin': 8.5, 'boutik': 4, 'fanal': 12.4, 'palaxa': 8.8, 'east1': 10.5, 'palaxa_n': 4.3, 'studios_s': 7,
       'banyan': 8, 'ateliers': 8, 'creation_n': 8.8, 'east2': 8.6, 'creation_s': 8, 'west': 6, 'kiosk': 3.5}


def draw(h):
    s = h.site(90, -20.885389, 55.46901)
    part = h.part
    p = [part(s.ring(R[k]), 0, TOP[k]) for k in TOP]
    p += [
        # The Fanal's skin, higher than its roof: the edges, and the point at the west end.
        part(s.ring([(-32.7, -64.3), (1.4, -64.5), (1.5, -62.3), (-32.4, -62.1)]), 12.4, 14),
        part(s.ring([(-29.9, -41.2), (4.0, -44.4), (4.3, -42.2), (-29.6, -38.2)]), 12.4, 13.6),
        part(s.ring([(2.0, -62.3), (1.5, -62.3), (1.4, -64.5), (4.3, -42.2), (2.2, -42.0), (-0.2, -62.3)]), 12.4, 13.2),
        part(s.ring([(-32.7, -64.3), (-29.5, -64.3), (-26.6, -38.6), (-29.6, -38.2), (-30.0, -42.0)]), 12.4, 16.5),
        part(s.ring([(-29.5, -64.3), (-26.5, -64.3), (-23.6, -38.9), (-26.6, -38.6)]), 12.4, 14.7),
        # The canopies on posts.
        part(s.ring(R['canopy']), 3.4, 4),
        part(s.ring(R['canopy2']), 2.8, 3.3),
    ]
    mark = ['##.........',
            '####.......',
            '#######....',
            '#######....',
            '#######....',
            '###########',
            '#######.#.#',
            '#######.#.#']
    return {'o': [s.ring(R[k]) for k in R], 'p': p, 'v': 90, 'g': mark}

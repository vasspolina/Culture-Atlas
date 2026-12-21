"""Fondation Hartung-Bergman, 173 chemin du Valbosquet, Antibes: the villa and studios of Hans Hartung and Anna-Eva
Bergman (designed by Hartung, with the architects Mario Jossa and Depret; built 1967 to 1972).

Sources: the Ministry of Culture's "Architecture contemporaine remarquable" notice (villa on the north edge of the plot,
parallel to the chemin, three bodies around a patio with a pool; studios downhill to the south across the olive grove,
Hartung's nearly as large as the house, with strongly battered white walls; a small cube for Bergman); photographs on the
"mr-erno" blog (2011): a one-storey flat-roofed villa with a thin overhanging slab, a taller white studio block beside a
lower wing; Esri World Imagery at zoom 19, which shows the dark pool in the patio and white bands along the studios'
south and east sides where the walls lean in. The footprints are the cadastre outlines in OpenStreetMap (ways 68048826,
68080397, 68074387, 68066130 the villa; 68050652 and 68056123 the studios); a light-roofed bay at the studios' west end
that the imagery shows and the cadastre leaves out is added from the imagery (about 14 by 20 m).
No heights are published: the villa's 3.6 m is from the photographs (one storey, door to slab), the studios' 4.5 to 7.5 m
are estimates from the photograph of the tall block; the batter is drawn as three tiers, each set in by 0.8 m.
The OpenStreetMap features carry no name; the record's pin (43.604, 7.098) lies about 70 m north-east, across the chemin.
`along` runs east, roughly with the chemin and the villa's long side; `out` runs south, downhill towards the studios.
"""


def draw(h):
    s = h.site(90, 43.6034, 7.0972)
    part = h.part
    ring = s.ring
    p = []

    # The villa: three one-storey flat-roofed bodies round the patio and pool (cadastre outlines).
    north = [(-7.9, -33.0), (-8.0, -28.0), (12.2, -27.2), (12.2, -28.9), (13.7, -28.7), (22.1, -28.5), (22.0, -24.7),
             (24.6, -24.6), (24.3, -16.0), (30.1, -15.8), (30.4, -24.5), (26.9, -24.6), (27.0, -28.2), (24.4, -28.3),
             (24.6, -33.1), (12.4, -33.5), (12.4, -32.3)]
    west_u = [(-8.0, -28.0), (-8.4, -15.6), (-4.2, -15.4), (-3.8, -26.1), (10.2, -25.6), (9.7, -9.5), (11.7, -9.4),
              (12.0, -16.7), (13.3, -16.6), (13.7, -28.7), (12.2, -28.9), (12.2, -27.2)]
    west = [(-14.4, -20.4), (-14.8, -9.4), (-3.4, -9.0), (-3.2, -15.3), (-8.4, -15.6), (-8.3, -20.2)]
    east = [(11.7, -9.4), (18.2, -9.2), (18.3, -12.8), (24.2, -12.6), (24.3, -16.2), (13.3, -16.6), (12.0, -16.7)]
    for r in (north, west_u, west, east):
        p.append(part(ring(r), 0, 3.6))
    # Each body's overhanging roof slab.
    p.append(part(s.box(-8.6, 25.2, -33.8, -27.4), 3.6, 4.0))
    p.append(part(s.box(-15.4, -2.6, -21.0, -8.4), 3.6, 4.0))
    p.append(part(s.box(9.2, 24.9, -17.2, -8.7), 3.6, 4.0))

    # The studios across the grove: the long range (Hartung's studio, stores and archive) and the east block, their
    # walls leaning in, drawn as tiers.
    studio = [(-30.2, 37.1), (-45.4, 36.1), (-45.2, 34.0), (-46.7, 33.9), (-48.1, 55.4), (-46.6, 55.4), (-46.5, 53.2),
              (-31.2, 54.2), (-31.4, 56.5), (-30.1, 56.6), (-29.8, 51.5), (-7.4, 53.0), (-7.6, 55.3), (-6.3, 55.4),
              (-5.8, 46.7), (3.6, 47.3), (3.4, 50.0), (12.3, 50.6), (12.9, 41.2), (20.8, 41.7), (21.2, 35.1), (16.7, 34.8),
              (16.5, 37.5), (13.1, 37.3), (13.2, 34.9), (4.3, 34.3), (4.1, 37.0), (-8.7, 36.2), (-8.5, 33.1), (-9.9, 33.1),
              (-10.6, 43.3), (-29.1, 42.1), (-28.6, 35.2), (-30.1, 35.1)]
    block = [(24.9, 25.5), (23.9, 40.3), (24.8, 40.3), (24.8, 39.4), (34.0, 40.0), (33.9, 41.1), (34.9, 41.2), (35.1, 37.1),
             (46.2, 37.8), (46.1, 38.9), (46.9, 38.9), (47.6, 28.7), (46.7, 28.6), (46.6, 29.9), (35.6, 29.2), (35.8, 26.2),
             (34.8, 26.1), (34.7, 27.3), (25.8, 26.8), (25.9, 25.4)]
    bay = [(-62.0, 35.5), (-48.0, 34.6), (-48.0, 55.4), (-62.0, 55.4)]
    p.append(part(ring(studio), 0, 2.4))
    p.append(part(ring(block), 0, 2.4))
    p.append(part(ring(bay), 0, 4.6))

    def battered(a0, a1, o0, o1, top):
        p.append(part(s.box(a0 + 0.8, a1 - 0.8, o0 + 0.8, o1 - 0.8), 2.4, 2.4 + (top - 2.4) / 2))
        p.append(part(s.box(a0 + 1.6, a1 - 1.6, o0 + 1.6, o1 - 1.6), 2.4 + (top - 2.4) / 2, top))

    battered(-48.0, -30.0, 34.5, 55.0, 7.5)     # the tall west studio
    battered(-30.0, -8.5, 42.5, 52.5, 5.0)      # the narrow link
    battered(-9.5, 12.5, 34.0, 50.0, 7.0)       # the middle studio
    battered(12.5, 21.0, 35.0, 41.5, 4.5)       # the low east end
    battered(24.5, 47.0, 26.5, 39.5, 6.0)       # the east block

    o = [ring(r) for r in (north, west_u, west, east, studio, block, bay)]
    mark = ['...........',
            '...........',
            '.#####.....',
            '.#####.....',
            '#######....',
            '#######.###',
            '###########',
            '...........',
            '###########',
            '#....#....#',
            '###########']
    # From the chemin, looking south over the villa to the studios below.
    return {'o': o, 'p': p, 'v': 180, 'g': mark}

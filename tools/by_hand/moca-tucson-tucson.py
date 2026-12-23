"""MOCA Tucson, 265 S Church Avenue: the former Central Fire Station (Fire Station No. 1) by William Wilde, 1973,
a neo-brutalist concrete building; the museum moved in in 2010 and uses the whole building.

Sources: OpenStreetMap way 34815604 ("Museum of Contemporary Art", 265 South Church Avenue) for the footprint; Esri
World Imagery at zoom 19 for the plan (a flat-roofed west block, a deeper east block, and a small square tower top
between them whose shadow falls north across the east roof); the Wikimedia Commons photograph "Tucson May 2019 20
(Museum of Contemporary Art).jpg", taken across Church Avenue, for the heights: the former apparatus bay (the
6000 sq ft column-free Great Hall, published) with tall glazed garage doors under a band of vertical concrete fins,
the fluted concrete hose tower rising behind it, and lower two-storey blocks beyond. All heights are estimates scaled
from that photograph against the doors (about 4.3 m): the hall about 9.5 m, the east block 8.5 m, the tower 18 m.
The tower's plan (about 5.5 by 8 m) is read from the aerial view. The Great Hall's area from the footprint (about
26 by 22 m) agrees with the published 6000 sq ft.

Positions are in metres east (x) and north (y) of the footprint's first OpenStreetMap corner (the north-east block's
north-west corner); Church Avenue runs north-south about 15 m west of the hall, McCormick Street east-west to the north.
"""


def draw(h):
    s = h.site(0, 32.21819, -110.9717345)      # along = north, out = east

    def ring(pts):
        return s.ring([(y, x) for x, y in pts])

    part = h.part
    hall = [(-33.1, -13.3), (-6.5, -8.4), (-6.7, -33.3), (-31.3, -33.3), (-31.8, -27.5), (-32.2, -23.5)]
    east = [(-6.5, -8.4), (-6.5, -5.8), (-3.3, -5.6), (-3.5, -3.0), (0.1, -2.8), (0.0, 0.0), (11.6, 1.0),
            (15.0, -37.0), (10.4, -37.0), (10.1, -34.6), (-3.9, -35.7), (-4.2, -33.2), (-6.7, -33.3)]
    p = [
        # The Great Hall, the former apparatus bay, with its garage doors to the west and north and the fin band above.
        part(ring(hall), 0, 9.5),
        # A low entry porch on the Church Avenue side.
        part(ring([(-36.2, -28.7), (-33.4, -28.7), (-33.6, -22.2), (-36.5, -23.1)]), 0, 3.5),
        # The east block: offices and quarters, two storeys.
        part(ring(east), 0, 8.5),
        # The fluted hose tower between hall and east block.
        part(ring([(-6.2, -25.6), (-0.8, -25.6), (-0.8, -17.6), (-6.2, -17.6)]), 0, 18.0),
    ]
    outline = [(0.0, 0.0), (11.6, 1.0), (15.0, -37.0), (10.4, -37.2), (10.1, -34.6), (-3.9, -35.7), (-4.2, -33.2),
               (-31.3, -33.3), (-31.7, -29.0), (-31.8, -27.5), (-33.4, -27.6), (-33.4, -28.9), (-36.2, -28.7),
               (-36.5, -23.1), (-33.7, -22.2), (-33.6, -23.6), (-32.2, -23.5), (-33.1, -13.3), (-6.3, -8.3),
               (-6.5, -5.8), (-3.3, -5.6), (-3.5, -3.0), (0.1, -2.8)]
    # Its mark: the hall's front, fins over the garage doors, the tower behind at its right.
    mark = ['........###',
            '........###',
            '#######.###',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '#######.###',
            '#.....#.###',
            '#.#.#.#.###',
            '#.#.#.#.###']
    # Seen as in the photograph, from across Church Avenue to the south-west: the camera looks north-east.
    return {'o': [ring(outline)], 'p': p, 'v': 60, 'g': mark}

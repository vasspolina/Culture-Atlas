"""Delaware Art Museum, 2301 Kentmere Parkway, Wilmington (Victorine & Samuel Homsey with G. Morris Whiteside II,
1937 to 1938; wings of 1956, 1985 and 1987; enlarged 2003 to 2005 by Ann Beha Architects).

Sources: the front from the lawn (Wikimedia Commons, "Dam front web.jpg"), the NARA slide of the front and the low
wing beside it ("Brandywine Valley Scenic Byway - Delaware Art Museum ... NARA - 7717461.jpg"), the 1940s postcard
("Wilmington Society of the Fine Arts ... (66691).jpg"), and two sets of Esri aerial imagery (summer, and a leafless
set at about 0.11 m a pixel that lines up with OpenStreetMap). OpenStreetMap's outline (way 85540782, one flat block)
matches the leafless aerial closely, so it is kept as the ground and its corners place every part.

What the aerial shows: the 1938 brick block faces south across a lawn to Kentmere Parkway, about 37 m wide at its parapets (41 m across the hipped roof), with a
gabled entrance pavilion 12 m wide running back through it, a low hipped skylight roof over the gallery range behind
the parapets, and flat roofs on its north side. West of it a link runs to three low flat-roofed wings (the studios),
the northern one set askew along the drive. East of it is the big flat-roofed block of the later wings and the 2005
enlargement, a trapezoid 60 m long set at about 60 degrees, with a raised strip along its north-west front and a
service yard notched into its north-east end. No height is published: the 1938 front (wings about 8 m, pavilion
cornice 8.6 m, pediment 12 m) is scaled from the front photograph against the 41 m width and its doors; the rest is estimated
from the photographs and shadows. The sculpture garden north of the building is not drawn.

Coordinates are metres east and north of the pin (the frame `s` has `along` running east, `out` running south).
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    p = []
    # 1938: the parapeted gallery range along the front, the hipped skylight roof behind its parapets,
    # the flat-roofed rooms on the north side, and the pedimented entrance pavilion through the middle.
    p.append(part(box(-62.6, -26.2, -33.4, -20.4), 0, 8.0))
    p.append(part(box(-64.0, -24.5, -28.0, -20.4), 0, 9.6, 1.6, 'hipped'))
    p.append(part(box(-61.6, -24.5, -20.4, -14.2), 0, 7.5))
    p.append(part(box(-50.3, -38.5, -34.8, -11.6), 0, 12.0, 3.4, 'gabled'))
    # The link west to the studio wings.
    p.append(part(box(-71.3, -61.6, -16.3, -13.0), 0, 5.0))
    # The studio wings: south, middle, and the askew one along the drive.
    p.append(part(box(-86.2, -72.2, -33.6, -16.2), 0, 7.0))
    p.append(part(box(-85.3, -71.1, -16.2, 10.5), 0, 8.0))
    p.append(part(ring([(-95.7, 34.6), (-82.3, 40.4), (-70.9, 14.1), (-71.6, 10.5), (-84.2, 8.0)]), 0, 6.0))
    # The later wings and the 2005 enlargement: one flat-roofed block east of the 1938 front,
    # with a raised strip along its north-west front.
    p.append(part(ring([(-24.5, -26.4), (-14.9, -26.5), (-13.6, -28.9), (-1.3, -41.7), (25.7, -15.8), (17.4, -1.1),
                        (22.2, 1.6), (20.1, 5.3), (33.8, 13.1), (26.5, 26.0), (-0.7, 10.6), (0.5, 8.5), (-7.0, 4.3),
                        (-8.2, 6.5), (-24.3, -2.6), (-18.9, -12.2), (-22.6, -14.2), (-24.5, -14.2)]), 0, 9.0))
    p.append(part(ring([(-0.7, 10.6), (26.5, 26.0), (28.5, 22.5), (1.3, 7.1)]), 9.0, 11.0))
    p.append(part(ring([(-24.3, -2.6), (-8.2, 6.5), (-6.3, 3.0), (-22.4, -6.1)]), 9.0, 10.5))
    # The ground, as OpenStreetMap outlines it (way 85540782).
    outline = [(-62.6, -32.9), (-50.3, -33.0), (-50.3, -34.7), (-38.5, -34.8), (-38.5, -33.4), (-26.2, -33.5),
               (-26.1, -28.6), (-24.5, -28.6), (-24.5, -26.4), (-14.9, -26.5), (-13.6, -28.9), (-1.3, -41.7),
               (25.7, -15.8), (17.4, -1.1), (22.2, 1.6), (20.1, 5.3), (33.8, 13.1), (26.5, 26.0), (-0.7, 10.6),
               (0.5, 8.5), (-7.0, 4.3), (-8.2, 6.5), (-24.3, -2.6), (-18.9, -12.2), (-22.6, -14.3), (-37.8, -14.1),
               (-37.8, -12.0), (-50.4, -11.8), (-50.4, -13.5), (-68.2, -13.2), (-71.3, -13.2), (-70.9, 14.1),
               (-82.3, 40.4), (-95.7, 34.6), (-84.2, 8.0), (-84.3, 2.2), (-85.4, 2.2), (-86.2, -33.4), (-72.4, -33.7),
               (-72.0, -16.2), (-68.3, -16.3), (-61.6, -16.4), (-61.6, -19.2), (-63.8, -19.1), (-64.0, -27.9),
               (-62.6, -27.9)]
    o = ring(outline)
    # Its mark: the 1938 front, the pediment over three arches between the lower wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the lawn on Kentmere Parkway: the camera looks north at the 1938 front.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}

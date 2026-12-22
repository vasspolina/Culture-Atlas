"""4A Centre for Contemporary Asian Art, Sydney: the Corporation Building (Municipal Building), 181-187 Hay Street,
Haymarket, at the corner of Hay Street and Parker Street (George McRae, City Architect, 1893-95; restored by the City
of Sydney, 2022).

The record is an organisation, 4A, which has filled this two-storey City-owned building since 2000; no other drawing
covers it. The record's pin (-33.87917, 151.202437) is about 330 m west, on Hay Street by Paddy's Markets and
Darling Rise; the building stands at about -33.87999, 151.20584, and is drawn there.

Sources: the OpenStreetMap outline (way 548918507, 2 levels, between Parker Lane, Hay Street and Parker Street),
taken as it is, about 25 m on Hay Street by 12.5 m deep; the NSW heritage database (2 storeys, Federation
Anglo-Dutch); the City of Sydney's 2022 photograph from the Hay and Parker corner and McRae's 1893 Parker Street
elevation (round corner tower with a conical roof, an onion dome at the far end of the Parker face, a small pointed
gable between them, parapet; the awning dates from 1935). No heights are published. Measured from the elevation
drawing, taking the ground storey as 5 m, all estimates: parapet 10.9 m; tower shaft 14.6 m, cone tip 19.3 m,
tower about 4.4 m across; onion domes 13.9 m; the metal-sheeted roof behind the parapet about 13 m at the ridge.
The Hay Street gable and domes near Parker Lane are placed from the photograph.

Frame: origin at the north-west corner, on Hay Street at Parker Lane; `along` runs east-south-east along Hay Street
(bearing 103) to the Parker Street corner; `out` runs to its right, south-south-west, into the block.
"""


def draw(h):
    s = h.site(103, -33.879906, 151.205725)
    P = h.part
    outline = s.ring([(0.0, 0.0), (25.1, 0.0), (24.9, 13.2), (12.0, 12.5), (-0.7, 11.9)])
    p = [
        # the two storeys up to the parapet, over the whole site
        P(outline, 0, 10.9),
        # the metal-sheeted hipped roof behind the parapet
        P(s.box(0.8, 23.0, 0.8, 11.8), 10.0, 13.0, 3.0, 'hipped'),
        # the round corner tower at Hay and Parker streets, and its conical roof
        P(s.circle(23.4, 1.6, 2.2, 24), 0, 14.6),
        P(s.circle(23.4, 1.6, 2.4, 24), 14.6, 19.3, 4.7, 'cone'),
        # the onion dome at the south end of the Parker Street face
        P(s.circle(23.6, 11.4, 1.5, 16), 10.9, 13.9, 2.6, 'onion'),
        # the pointed gable in the middle of the Parker Street face
        P(s.box(23.6, 25.0, 5.0, 8.2), 10.9, 13.2, 2.3, 'gabled'),
        # the Dutch gable on Hay Street and the small domes at the Parker Lane end
        P(s.box(12.0, 15.6, 0.0, 1.6), 10.9, 13.6, 2.7, 'gabled'),
        P(s.circle(2.4, 1.2, 1.1, 16), 10.9, 13.2, 2.0, 'onion'),
        P(s.circle(5.6, 1.2, 1.0, 16), 10.9, 13.0, 1.8, 'onion'),
        # the 1935 awning over the Hay Street and Parker Street footpaths
        P(s.ring([(0.0, 0.0), (25.1, 0.0), (24.9, 13.2), (27.8, 13.3), (28.0, -3.0), (0.0, -3.0)]), 3.6, 3.9),
    ]
    g = [
        ".......#...",
        "......###..",
        "......###..",
        ".....#####.",
        "......###..",
        "#.#...###..",
        "###########",
        "#.#.#.#.#.#",
        "###########",
        "###########",
        "#.#.#.#.#.#",
    ]
    return {'o': [outline], 'p': p, 'v': 230, 'g': g}

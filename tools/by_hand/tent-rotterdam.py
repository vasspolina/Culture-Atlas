"""TENT Rotterdam, Coolhaven 32, Delfshaven (built 1953 for Dr. A. Verwey's laboratory; architect not published).

TENT left Witte de Withstraat 50 (the building it shared with Kunstinstituut Melly) and moved here in 2024 (CBK Rotterdam). Coolhaven
32 is a post-war brick block on the south side of the Coolhaven: flats on the upper floors over a ground floor built
as Verwey's laboratory, with the lab spreading back into a one-storey hall in the court behind, lit by a pitched
glass roof ("lichtkap", in Schokbeton). TENT now uses the ground floor and that hall.

Sources: TENT's page on the building (history by Ferrie Weeda, a 1950s photograph of the street front with the
arched gateways and balconies above, a photograph of the skylit lab hall, a ground-floor plan with the chamfered back
corner); OpenStreetMap node 6664807771 (TENT) inside BAG pand 0599100000617834 (start date 1953); 3D BAG for that
pand, whose LoD 2.2 roof surfaces give every position and height here: ground at 1.34 m NAP, eaves 17.7 m above it
at the front and 17.8 m at the back, ridge 22.2 m at 6.1 m behind the front, a strip behind at 17.0 m, the court hall
4.6 m at its walls and 5.7 m at the ridge of its glass roof. These heights are measured (laser altimetry), not
estimated; only the simplification into boxes and gables is mine.

Frame: origin at the front west corner of the pand (51.908165, 4.459886); `along` runs east-south-east along the
Coolhaven front (bearing 111.2), `out` runs south-south-west, into the block. The street front faces the Coolhaven
to the north-north-east, so the camera looks south-south-west.
"""


def draw(h):
    s = h.site(111.2, 51.908165, 4.459886)
    P = h.part

    footprint = s.ring([(0, 0), (17.1, 0), (17.3, 13.7), (17.4, 22.1), (9.8, 22.0), (5.8, 19.8),
                        (4.0, 17.3), (4.0, 12.1), (0, 12.1)])

    parts = [
        # the street block: flats over the old laboratory floor, side-gabled, ridge along the Coolhaven
        P(s.box(0, 17.2, 0, 12.2), 0, 22.2, 4.5, 'gabled'),
        # a narrow back strip under the rear eave, a step deeper toward the east
        P(s.ring([(4.0, 12.1), (17.2, 12.1), (17.3, 13.6), (4.0, 13.2)]), 0, 17.0),
        # the laboratory hall in the court, under its pitched glass roof
        P(s.ring([(4.0, 13.2), (17.3, 13.6), (17.4, 22.1), (9.8, 22.0), (5.8, 19.8), (4.0, 17.3)]),
          0, 5.7, 1.1, 'gabled'),
    ]

    mark = [
        '...........',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#..##.##..#',
        '#..##.##..#',
    ]
    return {'o': [footprint], 'p': parts, 'v': 201.2, 'g': mark}

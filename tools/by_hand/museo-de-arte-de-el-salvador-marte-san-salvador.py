"""Museo de Arte de El Salvador (MARTE), Avenida La Revolucion, Colonia San Benito, San Salvador.

Architect Salvador Choussy, opened 22 May 2003, enlarged in 2007 (Salon Ernesto Alvarez Cordova and a new room). A
group of plain white stucco boxes with flat roofs, set behind the Monumento a la Revolucion (the mosaic wall of
1955 by Reyes and Schulze, which stands free on the plaza south-east of the museum and is not drawn here). The
entrance is reached by a flight of steps from the plaza with Zuniga's Monumento a la Constitucion, to the east.

Sources: OpenStreetMap way 298065027 (named, wikidata Q6033911; its outline sits on the pin and is kept as it is),
es.wikipedia (architect, dates, 2,968 m2 built, on a 6,520 m2 plot), and the three Commons photographs of the
outside: the monument with the museum behind it (a tall box lettered MUSEO DE ARTE, a lower box in front of it
to the right, a long wall at about the same height to the left of the monument), the lettered box from the
plaza (a lower wing on its left, a dark window band under its right side), and the entrance at the top of the steps.

Published: the plan (OSM), the built area. Estimated from the photographs: every height (lettered hall 12 m, west
galleries 10 m, east wing 7.5 m, entrance wing 6.5 m) and where the lettered hall stands within the outline.

`along` runs north-east (bearing 54) along the long walls, from the pin; `out` runs south-east, towards the
monument. The plaza front faces south-east, so the camera looks north-west.
"""


def draw(h):
    s = h.site(54)
    P = h.part
    outline = s.ring([(-35.5, -12.0), (-35.5, 5.4), (-26.3, 5.5), (-26.4, 23.5), (16.4, 23.6), (16.3, 32.1),
                      (25.3, 32.2), (25.4, 4.9), (14.3, 4.9), (14.3, -3.2), (30.3, -3.2), (30.3, -16.6),
                      (20.2, -16.6), (20.2, -15.4), (11.2, -15.4), (11.2, -13.3), (9.8, -13.3), (9.8, -18.7),
                      (4.3, -18.7), (4.3, -16.3), (-0.5, -16.3), (-0.5, -21.5), (-15.4, -21.5), (-15.4, -18.4),
                      (-33.1, -18.4), (-33.1, -12.0)])
    west = s.ring([(-35.5, -12.0), (-35.5, 5.4), (-26.3, 5.5), (-26.4, 23.5), (-0.5, 23.5), (-0.5, -21.5),
                   (-15.4, -21.5), (-15.4, -18.4), (-33.1, -18.4), (-33.1, -12.0)])
    east = s.ring([(-0.5, -16.3), (-0.5, 23.5), (16.4, 23.6), (16.3, 4.9), (14.3, 4.9), (14.3, -3.2), (30.3, -3.2),
                   (30.3, -16.6), (20.2, -16.6), (20.2, -15.4), (11.2, -15.4), (11.2, -13.3), (9.8, -13.3),
                   (9.8, -18.7), (4.3, -18.7), (4.3, -16.3)])
    parts = [
        P(west, 0, 10.0),                                  # west galleries, the long wall left of the monument
        P(east, 0, 7.5),                                   # east wing, offices and rooms behind
        P(s.box(-0.5, 16.4, 0.0, 23.5), 0, 12.0),          # the tall hall lettered MUSEO DE ARTE
        P(s.box(16.3, 25.4, 4.9, 32.2), 0, 6.5),           # lower entrance wing towards the plaza and the steps
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 324,
        'g': [
            '...........',
            '...........',
            '..######...',
            '..#....#...',
            '..#.##.#...',
            '..#....####',
            '###....#..#',
            '#.#....#..#',
            '#.#....#..#',
            '#.#....#..#',
            '###########',
        ],
    }

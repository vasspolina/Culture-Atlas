"""Musee des Beaux-Arts, 20 quai Emile Zola, Rennes: the former university palace on the Vilaine, a four-sided block round a
court. A three-storey front with two corner pavilions and a small pediment faces the river; two more pavilions stand on
the street behind, joined by a lower gallery; lower wings close the sides, and the court is roofed in glass.

Sources: photographs of the river front (rennes-congres.fr, ouest-france.fr, tourisme-rennes.com, patrimoine-histoire.fr) and
of the covered court from inside (artrabbit.com, rennes.maville.com); OpenStreetMap for the outline; IGN aerial photograph
and LiDAR HD. Measured: front 17.8 m at the eaves and 20.4 m at the ridge, front pavilions 22.5 and 21.7 m, rear pavilions
21.3 and 20.8 m, rear gallery 14.4 m, wings about 14 m, low west building 7.4 and 4.2 m, east terrace 3.2 m.
Estimated: the height of the glass roof (the laser passed through it), from the two storeys seen under it. The back and the
sides are drawn from the aerial and the laser heights only.

Frame: h.site(90) at the pin: `along` runs east with the river, `out` runs south, away from it, in metres.
"""


def draw(h):
    s = h.site(90)
    P = h.part
    b = s.box

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = bearing
        return q

    p = [
        # river front, its pediment and pavilions
        P(b(-19.6, 22.5, -39.1, -29.6), 0, 20.4, 2.6, 'gabled'),
        P(s.ring([(-3.0, -39.6), (6.3, -39.6), (6.3, -36.5), (-3.0, -36.5)]), 0, 17.8),
        P(b(-31.4, -19.6, -41.0, -29.4), 0, 22.5, 3.6, 'hipped'),
        P(b(22.5, 34.8, -41.2, -29.4), 0, 21.7, 3.7, 'hipped'),
        # rear pavilions and the gallery between them
        P(b(-31.5, -15.8, -8.3, 2.3), 0, 21.3, 2.9, 'hipped'),
        P(b(19.2, 34.7, -8.4, 1.9), 0, 20.8, 2.8, 'hipped'),
        P(b(-15.8, 19.2, -3.6, 1.5), 0, 14.4),
        lean(P(b(-15.8, 19.2, -8.8, -3.6), 0, 13.4, 4.2, 'skillion'), 0),
        # side wings, sloping to the court
        P(b(-20.3, -14.6, -29.6, -8.3), 0, 14.5),
        lean(P(b(-14.6, -10.6, -29.6, -8.6), 0, 14.0, 4.0, 'skillion'), 90),
        P(b(18.6, 26.2, -29.6, -8.4), 0, 14.0),
        lean(P(b(14.6, 18.6, -29.6, -8.6), 0, 13.6, 3.6, 'skillion'), 270),
        # glass roof of the court
        P(b(-10.6, 14.6, -29.6, -8.8), 0, 10.0),
        P(b(-7.0, 13.6, -29.0, -9.4), 10.0, 13.0, 3.0, 'hipped'),
        # low buildings on the west, terrace on the east
        P(b(-26.0, -20.3, -23.1, -8.3), 0, 7.4),
        P(b(-31.5, -26.0, -23.1, -8.2), 0, 4.2),
        P(b(26.2, 34.7, -29.4, -8.4), 0, 3.2),
    ]
    ped = P(b(-3.0, 6.3, -39.6, -35.0), 17.8, 20.2, 2.4, 'gabled')
    ped[6] = 1     # its ridge runs back from the front
    p.append(ped)
    return {
        'o': [s.ring([(-31.4, -41.0), (-19.6, -41.0), (-19.6, -39.1), (22.5, -39.1), (22.5, -41.2), (34.8, -41.2),
                      (34.7, 1.9), (19.2, 1.9), (19.2, 1.5), (-15.8, 1.5), (-15.8, 2.3), (-31.5, 2.3), (-31.5, -23.1),
                      (-20.3, -23.1), (-20.3, -29.4), (-31.4, -29.4)])],
        'p': p,
        'v': 180,
        'g': [
            '.....#.....',
            '##..###..##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }

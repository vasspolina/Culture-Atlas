"""Musee des Beaux-Arts, Tours: the former archbishop's palace beside the cathedral.

The classical palace faces the garden with a long front of three storeys and a central pediment. An older, lower wing
runs west from it to a round tower; behind its east end stands the tall roof of the old assembly hall, and a terrace
joins that hall to the garden on the Gallo-Roman rampart.

Sources: photographs of the garden front from both sides and of the west wing (musees.tours.fr, my-loire-valley.com,
printempsdudessin.com, tourainevaldeloire.com, sncf-connect.com); OpenStreetMap's outline; IGN's aerial photograph and
LiDAR HD surface. Measured, to about half a metre: the outline and the roofs. Estimated: the eaves of the west wing
and of the round tower. No photograph of the north side was found, so it follows the LiDAR alone. The entrance arch
and the lodges on the square, separate buildings, are left out.

Frame: h.site(76, 47.3952, 0.6949): `along` runs east with the garden front, `out` south, into the garden, in metres.
"""


def draw(h):
    s = h.site(76, 47.3952, 0.6949)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    pediment = P(s.box(-3.9, 9.1, 2.0, 10.2), 0, 18.6, 2.6, 'gabled')
    pediment[6] = 1
    p = [
        # palace, its pediment and the wing behind its west end
        P(s.box(-20.0, 23.6, -6.8, 9.6), 0, 20.6, 4.6, 'hipped'),
        pediment,
        P(s.box(-19.6, -11.0, -10.0, 1.6), 0, 19.6, 4.4, 'gabled'),
        P(s.box(20.0, 28.0, -6.8, -0.6), 0, 17.2, 2.4, 'gabled'),
        # assembly hall, hipped at the garden end, and its low aisle
        P(r([(29.0, -32.0), (43.6, -30.9), (40.9, -11.0), (25.9, -11.0)]), 0, 23.4, 10.4, 'gabled'),
        P(r([(26.6, -16.0), (41.6, -16.0), (39.4, 0.2), (25.0, -0.6)]), 0, 23.2, 10.2, 'hipped'),
        slope([(23.7, -29.3), (28.8, -32.0), (26.2, -11.0), (21.9, -11.2)], 0, 8.4, 3.4, 263),
        # terrace
        P(r([(23.6, -0.6), (39.4, 0.2), (38.4, 9.6), (23.6, 9.6)]), 0, 4.2),
        # west wing: steep to the court, long and low to the north
        slope([(-49.2, -0.2), (-27.4, -0.2), (-27.4, 2.9), (-49.2, 2.9)], 0, 19.6, 6.4, 166),
        slope([(-49.2, -4.0), (-27.4, -4.0), (-27.4, -0.2), (-49.2, -0.2)], 0, 19.6, 5.2, 346),
        slope([(-49.2, -10.6), (-20.0, -10.6), (-20.0, -4.0), (-49.2, -4.0)], 0, 14.4, 4.4, 346),
        # pavilion between the wing and the palace
        P(s.box(-27.6, -21.0, -3.6, 4.2), 0, 20.4, 2.0, 'hipped'),
        P(s.box(-21.0, -20.0, -3.6, 4.2), 0, 15.4),
        # west end: short range, round tower, low annexe
        P(s.box(-59.0, -49.2, -5.0, 4.8), 0, 16.6, 4.4, 'gabled'),
        P(s.circle(-60.0, 0.2, 5.0, 36), 0, 13.2),
        P(s.circle(-60.0, 0.2, 5.3, 36), 13.2, 20.6, 7.3, 'cone'),
        P(r([(-63.4, 3.6), (-57.0, 4.0), (-56.9, 10.0), (-62.7, 11.8)]), 0, 5.1),
    ]
    out = [(-62.7, 11.8), (-56.9, 10.0), (-57.0, 4.8), (-49.2, 4.8), (-49.2, 2.9), (-27.6, 2.9), (-27.6, 4.2), (-20.0, 4.2), (-20.0, 9.6),
           (-3.9, 9.6), (-3.9, 10.2), (9.1, 10.2), (9.1, 9.6), (38.4, 9.6), (40.9, -11.0), (43.6, -30.9), (29.0, -32.0), (23.7, -29.3),
           (21.9, -11.2), (22.4, -6.8), (-11.0, -6.8), (-11.0, -10.0), (-20.0, -10.6), (-49.2, -10.6), (-49.2, -5.0), (-60.0, -4.8),
           (-64.2, -2.6), (-65.0, 0.2), (-63.4, 3.8)]
    return {
        'o': [r(out)],
        'p': p,
        'v': 335,
        'g': [
            '.....#.....',
            '...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
        ],
    }

"""MARQ, Musee d'art Roger-Quilliot, Montferrand, Clermont-Ferrand: a 17th-century Ursuline convent turned into the
museum by Adrien Fainsilber and Claude Gaillard, opened in 1992.

Four uneven ranges round a glass-roofed court, the convent chapel with its steep slate roof on the south, a round
stair tower standing free of each side, and a low arcade along the entrance front.

Sources: a photograph of the entrance side (Biennale de Lyon), Panoramax street view of the chapel side; web summaries
for architects and dates; OpenStreetMap's outline (from the cadastre); IGN's aerial photograph and LiDAR HD heights.
Measured, to about a metre: the outline, the ranges (eaves 13 to 17 m, ridges 16.5 to 18.5 m), the chapel's ridge at 19.7 m, the
towers at 12.3 and 14.2 m, the arcade at 3.8 m. Estimated: the court's glass, a shaped sheet between 8 and 13 m drawn flat
at 9.5 m, and the lines between the roofs. The west range was seen from the air only. The convent's other wings, which
touch the south-east corner and are not the museum, are left out.

Frame: h.site(126.5) at the pin, just outside the entrance front: `along` runs south-east out of that front, `out`
south-west, in metres.
"""


def draw(h):
    s = h.site(126.5)
    P = h.part

    def lean(pts, top, roof, down):
        q = P(s.ring(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q

    p = [
        # north range, its corner pavilion, and the range running back to the entrance
        P(s.ring([(-41.9, -23.6), (-14.6, -37.5), (-10.4, -28.6), (-37.6, -14.8)]), 0, 18.6, 2.1, 'gabled'),
        P(s.ring([(-50.6, -22.7), (-43.5, -26.3), (-38.6, -16.8), (-45.8, -13.2)]), 0, 19.0, 1.8, 'hipped'),
        P(s.ring([(-14.6, -37.5), (-7.4, -13.3), (-16.4, -10.8), (-23.4, -33.0)]), 0, 17.9, 1.7, 'gabled'),
        # west range: one slope down to the court
        lean([(-48.8, -15.0), (-47.3, -4.0), (-39.9, -3.0), (-40.6, -15.5)], 17.0, 4.0, 118),
        lean([(-47.3, -4.0), (-52.9, 17.4), (-45.0, 16.5), (-39.9, -1.0)], 17.0, 4.6, 143),
        P(s.ring([(-61.4, 12.5), (-51.7, 10.9), (-53.6, 17.8), (-58.7, 18.8)]), 0, 5.0),
        # flat roofs and glass inside
        P(s.ring([(-41.0, -8.0), (-27.0, -4.8), (-13.0, -3.0), (-14.0, 8.0), (-29.0, 4.0), (-28.3, 2.3), (-39.9, -1.0)]), 0, 13.0),
        P(s.circle(-22.5, -1.5, 2.4, 16), 13.0, 14.2),
        P(s.ring([(-41.0, -17.0), (-22.0, -25.0), (-14.0, -11.0), (-12.5, -2.8), (-27.0, -4.8), (-41.0, -8.0)]), 0, 9.5),
        # entrance range, its arcade, and the block at the south-east corner
        P(s.ring([(-12.0, -13.6), (2.2, -12.2), (-3.7, 8.2), (-16.0, 4.8)]), 0, 16.7, 1.9, 'gabled'),
        P(s.ring([(2.2, -12.2), (3.4, -11.6), (3.9, -9.4), (-1.5, 9.0), (-3.7, 8.2)]), 0, 3.8),
        P(s.ring([(-7.0, 7.3), (2.8, 10.3), (-0.4, 20.4), (-10.0, 17.6)]), 0, 15.6, 2.0, 'gabled'),
        P(s.ring([(-10.0, 17.6), (-0.4, 20.4), (-7.4, 29.4), (-14.6, 23.6)]), 0, 15.4, 2.0, 'hipped'),
        # chapel
        P(s.ring([(-28.8, 3.2), (-6.3, 9.7), (-9.1, 19.6), (-31.4, 13.2)]), 0, 19.7, 5.5, 'gabled'),
        P(s.ring([(-29.5, 2.8), (-28.8, 3.2), (-31.4, 13.2), (-32.4, 12.9)]), 0, 14.6),
        P(s.ring([(-22.9, 15.7), (-9.4, 19.6), (-14.2, 24.0), (-18.5, 20.7), (-18.4, 19.4), (-23.5, 17.7)]), 0, 6.3),
        # stair towers
        P(s.circle(-3.9, -18.8, 2.85, 28), 0, 12.3),
        P(s.ring([(-10.0, -21.4), (-6.0, -20.4), (-5.4, -17.4), (-9.0, -16.6)]), 0, 11.6),
        P(s.circle(-54.0, 2.1, 2.9, 28), 0, 14.2),
        P(s.ring([(-51.8, 0.4), (-48.6, 1.2), (-49.6, 4.4), (-52.2, 3.8)]), 0, 13.6),
    ]
    return {
        'o': [s.ring([(-50.6, -22.7), (-43.5, -26.3), (-41.9, -23.6), (-14.6, -37.5), (-8.8, -18.4), (-6.5, -20.0), (-3.9, -21.6),
                      (-1.1, -18.8), (-3.9, -16.0), (-6.2, -17.0), (-7.4, -13.2), (2.2, -12.2), (3.9, -9.4), (-1.5, 9.0), (2.8, 10.3), (-0.4, 20.4),
                      (-7.3, 29.6), (-18.5, 20.7), (-18.4, 19.4), (-23.5, 17.7), (-22.9, 15.7), (-32.4, 12.9), (-29.5, 2.8),
                      (-28.3, 2.3), (-39.9, -1.0), (-45.0, 16.5), (-58.7, 18.8), (-61.4, 12.5), (-51.7, 10.9), (-49.8, 4.4),
                      (-54.5, 4.9), (-56.9, 2.7), (-56.0, -0.1), (-54.2, -0.8), (-52.4, -0.3), (-49.2, 2.5), (-47.3, -4.0),
                      (-48.8, -15.0), (-46.5, -15.0)])],
        'p': p,
        'v': 295,
        'g': [
            '.####......',
            '#####.#####',
            '#.#.#######',
            '#######.###',
            '#.#.#######',
            '#######.###',
            '#.#.#######',
            '#.#.#######',
        ],
    }

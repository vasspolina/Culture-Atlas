"""Musee Grobet-Labadie, 140 boulevard Longchamp, Marseille: a 19th-century town house at the top of the boulevard, beside
the Palais Longchamp. A square three-storey house of stone and brick stands free on three sides, its roof hidden from the
street by a parapet, with a one-storey bay carrying a balcony in the middle of the front and a wide stair down to the
garden at the back. On the south-west a narrower wing comes forward to the line of the row; its side wall carries a
painted portrait of the family.

Sources: photographs (aronson.com, myprovence.fr, filmfrance.net, routard.com: the front from the corner, the garden
side); OpenStreetMap, whose outline of the museum includes the wing; IGN aerial photograph and LiDAR HD. Measured: the
outlines, parapet 15 m, roof ridge 18.6 m, wing 13.7 to 15.9 m, bay 6.2 m, low annex 6.6 m. Estimated: the garden stair (trees
hide it from the air). Statues on the parapet, chimneys and railings are left out. The street climbs, so heights are
above the ground beside each part.

Frame: h.site(148) at the pin: `along` runs from the boulevard to the garden (south-east), `out` runs south-west down the
boulevard, in metres.
"""


def draw(h):
    s = h.site(148)
    P = h.part

    def across(q):
        q[6] = 1     # ridge over the short way, along the street front
        return q

    p = [
        P(s.box(2.6, 19.4, -20.1, -5.7), 0, 14.4),
        P(s.box(3.2, 19.4, -19.7, -5.7), 14.4, 18.4, 3.4, 'hipped'),
        across(P(s.box(3.2, 19.4, -13.0, -5.7), 14.4, 18.6, 3.6, 'gabled')),
        # cornice and parapet on the front and the side street
        P(s.box(2.3, 3.0, -20.4, -5.7), 14.0, 15.3),
        P(s.box(2.3, 17.5, -20.4, -19.7), 14.0, 15.3),
        # bay with its balcony
        P(s.ring([(2.7, -10.3), (2.2, -10.3), (0.3, -11.5), (0.3, -13.9), (2.2, -15.1), (2.7, -15.1)]), 0, 5.4),
        P(s.ring([(2.7, -10.0), (2.1, -10.0), (0.0, -11.3), (0.0, -14.1), (2.1, -15.4), (2.7, -15.4)]), 5.2, 5.5),
        P(s.ring([(2.7, -10.0), (2.1, -10.0), (0.0, -11.3), (0.0, -14.1), (2.1, -15.4), (2.7, -15.4), (2.7, -15.1),
                  (2.2, -15.1), (0.3, -13.9), (0.3, -11.5), (2.2, -10.3), (2.7, -10.3)]), 5.5, 6.4),
        # wing on the row, and its annex
        across(P(s.box(-3.5, 10.4, -5.7, 1.4), 0, 15.9, 2.3, 'gabled')),
        P(s.box(10.4, 14.0, -5.7, 1.4), 0, 6.6),
    ]
    # garden stair
    for i in range(5):
        p.append(P(s.box(19.4, 20.8 + 0.7 * i, -15.2 - 0.4 * i, -10.4 + 0.4 * i), 0, 1.8 - 0.36 * i))
    return {
        'o': [s.ring([(2.6, -20.1), (19.4, -20.1), (19.4, -5.7), (14.0, -5.7), (14.0, 1.4), (-3.5, 1.4), (-3.5, -5.7),
                      (2.6, -5.7)])],
        'p': p,
        'v': 170,
        'g': [
            '#######....',
            '###########',
            '#.#.#.#####',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '#.###.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }

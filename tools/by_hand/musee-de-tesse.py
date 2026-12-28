"""Musee de Tesse, 2 avenue de Paderborn, Le Mans: the former bishop's palace in the Tesse park. A two-storey main block with
a steep mansard roof stands between two tall hipped-roof ranges; the north-eastern one comes forward along the entrance court.

Sources: photographs of the court front, the south-western side and the garden side (sarthetourisme.com, codart.nl,
lejournaldesarts.fr, reddit.com, monnuage.fr); OpenStreetMap for the outline; IGN aerial photograph and LiDAR HD.
Measured, above the entrance court: eaves 11.9 m, main ridge 18.2 m, side ranges 19.0 and 18.4 m. The garden on the far side
lies about 5.5 m lower, so a further storey shows there; the map is flat and the drawing starts from the court.
Estimated: the break between the steep and the shallow slope of the main roof (from the laser rows), the central dormers.
The smaller dormers and the chimneys are left out.

Frame: h.site(59) at the pin: `along` runs with the court front to the east-north-east, `out` runs from the court to the
garden (south-south-east), in metres.
"""


def draw(h):
    s = h.site(59)
    P = h.part
    b = s.box

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = bearing
        return q

    p = [
        # main block: walls, the steep lower slopes, the shallow roof between them
        P(b(-15.4, 11.2, -5.4, 6.2), 0, 18.2, 3.0, 'gabled'),
        lean(P(b(-15.4, 11.2, -7.6, -5.4), 0, 15.2, 3.3, 'skillion'), 329),
        lean(P(b(-15.4, 11.2, 6.2, 8.5), 0, 15.2, 3.3, 'skillion'), 149),
        P(b(-7.3, 3.2, -7.9, -7.6), 0, 11.9),
        P(b(-7.4, 3.2, 8.5, 8.9), 0, 11.9),
        # side ranges
        P(b(-22.3, -15.4, -8.2, 9.4), 0, 19.0, 7.1, 'hipped'),
        P(b(11.2, 18.1, -18.8, 9.2), 0, 18.4, 6.5, 'hipped'),
    ]
    for o0, o1 in ((-7.9, -4.6), (5.4, 8.9)):      # the central dormers
        p.append(P(b(-3.6, -0.6, o0, o1), 11.9, 16.0, 0.9, 'gabled'))
    return {
        'o': [s.ring([(-22.3, -8.2), (-15.4, -8.2), (-15.4, -7.6), (-7.3, -7.6), (-7.3, -7.9), (3.2, -7.9), (3.2, -7.6),
                      (11.2, -7.6), (11.2, -18.8), (18.1, -18.8), (18.1, 9.2), (11.2, 9.2), (11.2, 8.5), (3.2, 8.5),
                      (3.2, 8.9), (-7.4, 8.9), (-7.4, 8.5), (-15.4, 8.5), (-15.4, 9.4), (-22.3, 9.4)])],
        'p': p,
        'v': 149,
        'g': [
            '.#.......#.',
            '###..#..###',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
        ],
    }

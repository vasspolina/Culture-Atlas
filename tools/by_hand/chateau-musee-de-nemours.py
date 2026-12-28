"""Chateau-Musee de Nemours, rue Gautier 1er: a medieval castle beside the Loing. A tall main block under a steep hipped roof has a
round tower with a pointed roof at each corner; a high gallery runs north from it to a square keep with a flat top, and a low
many-sided chapel stands between the two southern towers.

Sources: photographs from the river, the court, the south and the air (visitparisregion.com, triplancar.com, actu.fr,
sortiraparis.com, lemonde.fr, lasourisglobe-trotteuse.fr); OpenStreetMap for the outline; IGN aerial photograph and
LiDAR HD. Measured, above the ground around it: main block 17.8 m at the eaves and 26.2 m at the ridge, round towers 18 m
at the eaves and 23 to 24 m at the tip, gallery 18.3 m, keep 26.2 m, chapel 8.5 to 12.6 m, low range on the court side 6 to 8 m.
Estimated: the tips of the pointed roofs (a laser misses a tip, so half a metre is added) and the length of the stair's
landing. The chimneys and the other houses round the court are left out.

Frame: h.site(90) at the pin: `along` runs east to the river, `out` runs south, in metres.
"""


def draw(h):
    s = h.site(90)
    P = h.part
    b = s.box

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = bearing
        return q

    chapel = [(8.6, 11.1), (10.0, 6.5), (15.0, 6.5), (16.2, 11.2), (14.7, 13.1), (10.4, 13.1)]
    p = [
        P(b(6.9, 18.5, -11.0, 7.3), 0, 26.2, 8.4, 'hipped'),
        # gallery to the keep, and the low range along it
        P(b(19.0, 22.5, -29.6, -10.0), 0, 18.4, 1.0, 'gabled'),
        lean(P(b(15.8, 19.0, -29.2, -13.5), 0, 8.0, 2.0, 'skillion'), 270),
        P(b(17.9, 24.6, -35.7, -29.2), 0, 26.2),
        lean(P(s.ring(chapel), 0, 13.6, 5.1, 'skillion'), 180),
        # stair up from the court
        P(b(4.4, 6.9, -5.0, 3.6), 0, 4.0),
        P(b(2.4, 4.4, -2.6, 0.8), 0, 3.0),
        P(b(0.6, 2.4, -2.6, 0.8), 0, 2.0),
        P(b(-1.0, 0.6, -2.6, 0.8), 0, 1.0),
    ]
    for a, o, top in ((7.0, -10.7, 23.8), (18.5, -10.7, 24.3), (6.7, 8.1, 23.9), (18.5, 8.4, 24.5)):
        p.append(P(s.circle(a, o, 3.35, 24), 0, 18.0))
        p.append(P(s.circle(a, o, 3.6, 24), 18.0, top, top - 18.0, 'cone'))
    return {
        'o': [s.ring([(3.4, -10.7), (4.6, -8.3), (6.9, -7.5), (6.9, 4.8), (3.9, 6.2), (3.4, 8.1), (4.6, 10.9), (6.7, 11.5),
                      (8.6, 11.1), (10.4, 13.1), (14.7, 13.1), (16.2, 11.2), (18.5, 11.8), (20.6, 11.0), (21.8, 8.4),
                      (20.5, 5.9), (18.5, 5.1), (18.5, -7.3), (21.2, -8.5), (22.5, -12.0), (22.5, -29.2), (24.6, -29.2),
                      (24.6, -35.7), (17.9, -35.7), (17.9, -29.2), (15.8, -29.2), (15.8, -13.0), (15.0, -11.0),
                      (10.4, -11.0), (8.9, -13.6), (7.0, -14.1), (5.1, -13.4)])],
        'p': p,
        'v': 283,
        'g': [
            '.........##',
            '..#.#....##',
            '..####...##',
            '#.#####..##',
            '#.#####.#.#',
            '###########',
            '###########',
            '##.#.###.##',
            '###########',
            '##.#.#.#.##',
            '###########',
        ],
    }

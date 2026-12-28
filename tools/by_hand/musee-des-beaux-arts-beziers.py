"""Musee Fayet, 9 rue du Capus, Beziers: the town house of the Fayet family, one of the city's museum buildings. A long plain
three-storey range follows the street; behind it a second range runs back along a garden and ends in a balustraded
terrace, and a taller block with a hipped roof closes the garden on the other side.

Sources: photographs (audherau.fr, the garden side with the terrace; cw.daisuki-nippon.com, the street; tripadvisor.com,
the court; notesdemusees.blogspot.com); OpenStreetMap, whose outline carries the museum's name; IGN aerial photograph and LiDAR HD. Measured: the
outlines, street range 13.2 m at the eaves and 14.7 m at the ridge, garden range 12.6 m, tall block 13.2 and 16.2 m, terrace
about 8 m. Estimated: the terrace's balustrade and exact edge (trees overhang it). That the whole mapped outline, the tall block
included, is the museum is OpenStreetMap's word only. The glazed gallery in the court is left out: its place could not be fixed.

Frame: h.site(60) at the pin: `along` runs from the garden to rue du Capus (east-north-east), `out` runs down the street
(south-south-east), in metres.
"""


def draw(h):
    s = h.site(60)
    P = h.part
    r = s.ring
    tall = [(-19.7, -30.0), (-24.8, -23.0), (-24.4, -22.3), (-15.1, -5.3), (-9.3, -8.7), (-4.8, -10.4), (-2.1, -12.4),
            (-4.5, -17.6), (-6.7, -16.6), (-9.5, -23.1), (-12.8, -27.4), (-14.5, -27.9)]
    terrace = [(-31.0, -3.1), (-34.1, -1.7), (-33.1, 1.2), (-30.2, 5.0), (-28.0, 2.3)]

    def across(q):
        q[6] = 1
        return q

    p = [
        P(r(tall), 0, 13.4),
        P(r([(-19.9, -29.6), (-24.6, -22.9), (-15.1, -5.6), (-4.0, -12.0)]), 13.4, 16.2, 2.8, 'hipped'),
        # street range
        P(r([(-4.6, -10.4), (1.1, -10.0), (3.7, 10.4), (-5.4, 10.4)]), 0, 14.6, 1.5, 'gabled'),
        P(r([(-5.4, 10.4), (0.7, 10.7), (4.1, 27.3), (-2.6, 28.7)]), 0, 14.1, 1.1, 'gabled'),
        P(r([(-10.4, -2.3), (-7.7, -2.8), (-7.9, -3.8), (-3.1, -4.7), (-5.2, 5.0), (-7.0, 3.8)]), 0, 13.8),
        # garden range
        P(r([(-25.7, 6.3), (-10.2, -2.4), (-6.8, 3.7), (-22.2, 12.7)]), 0, 13.4, 0.8, 'gabled'),
        P(r([(-28.0, 2.3), (-25.7, 6.3), (-22.2, 12.7), (-24.3, 13.9), (-30.2, 5.0)]), 0, 12.6),
        across(P(r([(-18.3, 10.4), (-13.5, 7.4), (-10.6, 13.0), (-15.3, 15.6)]), 0, 11.6, 0.6, 'gabled')),
        # terrace and its balustrade
        P(r(terrace), 0, 8.0),
        P(r([(-31.0, -3.1), (-34.1, -1.7), (-33.8, -1.3), (-31.1, -2.5), (-28.4, 2.0), (-28.0, 2.3)]), 8.0, 8.9),
        P(r([(-34.1, -1.7), (-33.1, 1.2), (-30.2, 5.0), (-29.9, 4.6), (-32.7, 1.0), (-33.7, -1.6)]), 8.0, 8.9),
    ]
    return {
        'o': [r([(-19.7, -30.0), (-24.8, -23.0), (-24.4, -22.3), (-15.1, -5.3), (-9.3, -8.7), (-4.8, -10.4),
                 (-3.1, -4.7), (-7.9, -3.8), (-7.7, -2.8), (-10.4, -2.3), (-25.7, 6.3), (-31.0, -3.1), (-34.1, -1.7),
                 (-33.1, 1.2), (-24.3, 13.9), (-18.3, 10.4), (-15.3, 15.6), (-10.6, 13.0), (-13.5, 7.4), (-7.0, 3.8),
                 (-5.2, 13.7), (-2.6, 28.7), (4.1, 27.3), (0.7, 10.7), (3.8, 10.3), (1.1, -10.0), (-2.1, -12.4),
                 (-4.5, -17.6), (-6.7, -16.6), (-9.5, -23.1), (-12.8, -27.4), (-14.5, -27.9)])],
        'p': p,
        'v': 240,
        'g': [
            '.......####',
            '###########',
            '###########',
            '#.#.#.##.##',
            '#######.###',
            '#.#.#.#####',
            '#.#.#.##.##',
            '#######.###',
            '#.#.#.#####',
            '#.#.#.##.##',
            '#####.##.##',
        ],
    }

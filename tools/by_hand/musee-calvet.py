"""Musee Calvet, Avignon, 65 rue Joseph-Vernet: the Hotel de Villeneuve-Martignan, a town house of the second quarter
of the 18th century by Thomas Lainee and Jean-Baptiste and Francois Franque.

Low flat-roofed ranges behind balustrades close round a court of honour, entered from the street through a gate in a
screen wall; behind the main range lies a garden, with a long two-storey gallery on its north side, much taller than
the rest, and low galleries to the south and east.

Sources: photographs of the court (horizon-provence.com, provence-alpes-cotedazur.com) and of the gallery from the
garden (horizon-provence.com; the Ministry of Culture's Memoire base); OpenStreetMap's outline from the cadastre;
IGN's aerial photograph and LiDAR HD heights. Measured, to about half a metre: the outline and every roof (court
8 m, main range 7 m, long gallery 13 m at the garden eaves and 17 m at the ridge). Estimated: the steps in the court
and the depth of the screen wall; the street side was seen from the air only. The ranges round a small cloister at
the north-east corner are mapped apart and are not drawn.

Frame: h.site(0, 43.946944, 4.803957), in the garden: `along` is north, `out` is east, in metres; the street is west.
"""


def draw(h):
    s = h.site(0, 43.946944, 4.803957)
    P = h.part
    r = s.ring

    def slope(pts, top, roof, down):
        q = P(r(pts), 0, top, roof, 'skillion')
        q[5] = down
        return q
    main = [(-31.5, -19.6), (-23.4, -20.3), (-12.3, -20.5), (13.0, -20.5), (13.0, -12.6), (-23.2, -12.1), (-29.4, -11.0)]
    p = [
        # court of honour: south and north ranges, screen wall either side of the gate
        P(s.box(-12.7, -5.4, -45.9, -20.5), 0, 8.4),
        P(s.box(9.7, 13.2, -45.9, -20.5), 0, 8.2),
        P(s.box(13.2, 16.9, -45.9, -35.9), 0, 8.4),
        P(s.box(-5.4, 0.4, -46.2, -43.8), 0, 7.8),
        P(s.box(3.1, 9.7, -46.2, -43.8), 0, 7.8),
        slope([(13.2, -35.9), (17.0, -35.9), (17.0, -20.5), (13.2, -20.5)], 10.2, 1.3, 180),
        slope([(17.0, -35.9), (25.7, -35.9), (26.1, -20.5), (17.0, -20.5)], 10.2, 2.6, 0),
        # main range between court and garden, and its steps
        P(r(main), 0, 7.1),
        P(s.box(-1.4, 5.8, -23.0, -20.5), 0, 0.5),
        P(s.box(-0.7, 5.1, -22.0, -20.5), 0, 1.0),
        # garden wing to the south
        P(r([(-29.4, -11.0), (-23.2, -12.1), (-22.5, -1.5), (-22.9, 3.9), (-25.1, 7.7)]), 0, 7.0),
        # pavilion and the long gallery on the north side
        P(s.box(13.0, 26.4, -20.5, -12.9), 0, 13.6),
        slope([(10.6, -12.9), (20.0, -12.9), (20.0, 22.4), (11.2, 22.4)], 17.0, 4.0, 180),
        slope([(20.0, -12.9), (27.2, -12.9), (28.2, 22.4), (20.0, 22.4)], 17.0, 1.5, 0),
        slope([(11.2, 22.4), (19.9, 22.4), (19.4, 47.0), (11.4, 47.0)], 16.4, 3.2, 180),
        P(r([(11.4, 47.0), (19.4, 47.0), (19.3, 49.6), (11.4, 48.9)]), 0, 13.9),
        P(s.box(20.4, 25.0, 17.0, 22.4), 15.0, 19.0, 0.8, 'gabled'),
        slope([(28.0, 15.9), (38.1, 15.9), (38.8, 24.2), (28.2, 24.4)], 14.4, 1.8, 270),
        # low gallery on the east side of the garden
        slope([(-22.1, 32.1), (11.4, 31.9), (11.4, 40.6), (-22.3, 40.6)], 9.6, 3.0, 270),
        slope([(-22.3, 40.6), (11.4, 40.6), (11.4, 48.9), (-22.4, 45.5)], 9.0, 1.7, 90),
    ]
    out = [(-12.8, -45.9), (-12.4, -30.3), (-12.3, -20.5), (-23.4, -20.3), (-31.5, -19.6), (-25.1, 7.7), (-22.9, 3.9), (-22.5, -1.5),
           (-23.2, -12.1), (10.6, -12.6), (11.4, 31.9), (-22.1, 32.1), (-22.4, 45.5), (19.3, 49.7), (19.9, 22.5), (26.9, 22.4),
           (27.0, 24.5), (38.8, 24.1), (38.1, 15.9), (28.3, 15.8), (27.3, -13.3), (26.4, -15.7), (25.7, -35.9), (16.7, -36.2),
           (17.0, -46.2)]
    return {
        'o': [r(out), r([(-5.4, -43.8), (9.7, -43.8), (9.7, -20.5), (-5.4, -20.5)])],
        'p': p,
        'v': 78,
        'g': [
            '#.#.#.#.#.#',
            '###########',
            '##.......##',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#####.##',
            '##.......##',
            '##.......##',
            '#####.#####',
            '#####.#####',
        ],
    }

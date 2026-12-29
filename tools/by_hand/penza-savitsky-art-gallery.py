"""Savitsky Art Gallery, Penza: its two buildings on Sovetskaya. No. 3, the former Peasant Land Bank, was built in 1910-1912 to
the design of A. I. von Gauguin; no. 5, the Governor's House, about 1790 (both from the gallery's own history page).

Sources: OpenStreetMap ways 172774637 and 210625503 (the outlines); photographs of no. 3 from the east and north
(Flickr) and from above on its east side (the gallery's site); photographs of both long fronts of no. 5 (Flickr, the
gallery's site); Esri World Imagery for the roofs.

Measured: the plans. Two changes: the north wing of no. 3 is drawn 22 m deep as its roof shows, not 30 m as mapped, and
the tower 7.4 m wide inside its mapped 10.3 m porch. Estimated: every height. No. 3 is scaled from its front (tower dome
26.5 m, main eave 14.3 m, south wing 11 m); no. 5 from its window spacing, about 2.95 m (cornice 13.8 m). The wings behind
no. 3 are seen only from above and their heights are guesses.

`along` runs north with the east front (bearing 7.8) from the south-east corner of no. 3; `out` runs towards the street.
"""


def draw(h):
    s = h.site(7.8, 53.18466, 45.010213)
    part = h.part
    b = s.box
    bank = s.ring([(0, 0), (17.6, 0), (17.6, 6), (27.9, 6), (27.9, 0), (62.9, 0), (62.9, -22), (45.2, -22), (45.2, -14.8),
                   (30.6, -14.9), (30.5, -20.1), (20, -20.2), (20, -34.8), (0, -34.9)])
    house = s.ring([(-66.2, 15.9), (-21.8, 15.9), (-21.8, 20.6), (-19.3, 20.6), (-19.3, 28.5), (-21.8, 28.5), (-21.8, 33.2),
                    (-66.2, 33.2), (-66.2, 28.5), (-69.3, 28.5), (-69.3, 20.6), (-66.2, 20.6)])
    p = [
        # the main block, right of the tower
        part(b(17.6, 43.2, -14.9, 0), 0, 17.4, 3.1, 'hipped'),
        part(b(38.2, 43.4, -3, 0.9), 0, 14.3),
        part(b(38.0, 43.6, -7, 1.0), 14.3, 17.6, 3.3, 'gabled'),
        # the lower range and the north wing
        part(b(43.2, 53, -11, 0), 0, 13.4, 2.4, 'gabled'),
        part(b(52, 62.9, -22, 0), 0, 14.0, 3.0, 'hipped'),
        part(b(56.6, 62.2, -7, 0.4), 11.0, 14.6, 3.2, 'gabled'),
        part(b(45.2, 52, -22, -11), 0, 9.0),
        # the south wing
        part(b(0, 17.6, -13, 0), 0, 14.8, 3.8, 'hipped'),
        part(b(0.6, 9.6, -2, 0.6), 0, 10.6),
        part(b(8, 30.5, -20.1, -12), 0, 13.0, 2.0, 'hipped'),
        part(b(0, 9.5, -34.9, -12), 0, 10.5, 2.0, 'gabled'),
        part(b(9.5, 20, -34.8, -26.5), 0, 9.0, 1.5, 'hipped'),
    ]
    # the tower on four piers, carriages passing under it
    for a0, a1 in ((18.8, 21.1), (24.7, 27.0)):
        for o0, o1 in ((-0.2, 1.8), (4.2, 6.2)):
            p.append(part(b(a0, a1, o0, o1), 0, 5.2))
    p += [
        part(b(18.8, 27.0, -0.2, 6.2), 5.2, 6.8),
        part(b(19.2, 26.6, -1.4, 6.0), 6.8, 17.6),
        part(b(18.9, 26.9, -1.7, 6.3), 17.6, 18.2),
        part(b(19.3, 26.5, -1.3, 5.9), 18.2, 20.2),
        part(b(20.5, 25.3, -1.9, 6.5), 18.2, 21.4, 3.0, 'gabled'),
        part(b(18.7, 27.1, -0.1, 4.7), 18.2, 21.4, 3.0, 'gabled'),
        part(s.circle(22.9, 2.3, 2.85, 24), 20.0, 26.5, 5.4, 'onion'),
    ]
    # no. 5
    p += [
        part(b(-66.2, -21.8, 15.9, 33.2), 0, 16.8, 3.0, 'hipped'),
        part(b(-24, -19.3, 20.6, 28.5), 0, 15.6, 1.8, 'hipped'),
        part(b(-69.3, -64, 20.6, 28.5), 0, 15.6, 1.8, 'hipped'),
        part(b(-51.8, -36.2, 15.6, 33.5), 0, 13.8),
        part(b(-52.0, -36.0, 15.3, 33.8), 13.8, 17.0, 3.0, 'gabled'),
        part(b(-52.5, -35.5, 33.2, 34.6), 4.7, 5.1),          # the balcony on the street front
    ]
    for i in range(6):
        a = -51.3 + i * 2.92
        p.append(part(b(a - 0.45, a + 0.45, 15.3, 33.8), 5.1, 12.6))    # the pilasters of both fronts
    return {
        'o': [bank, house],
        'p': p,
        'v': 276,
        'g': [
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '....###.###',
            '###.#######',
            '#########.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
        ],
    }

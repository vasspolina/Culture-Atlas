"""Domaine de Chamarande, Essonne: the chateau of 1654, given to the architect Nicolas de L'Espine (pariszigzag.fr), of brick,
stone and slate on a platform ringed by a dry moat.

The main block has two storeys and a dormered roof between two taller pavilions that run through to the court. Lower
service ranges close a second court to the north-west on three sides. Two small pavilions with rounded slate roofs frame
the entrance from the north-east: one ends the service range, the other, standing alone, is the chapel.

Sources: photographs of the garden front, the entrance court and the whole from the air (france-voyage.com,
decathlon-outdoor.com, villagescollection.fr, stock.adobe.com, routard.com, ouest-france.fr, through image search);
OpenStreetMap's outline from the cadastre; IGN's aerial photograph and LiDAR HD heights. Measured: the outline and the roofs
above the court (pavilions 14 m at the eaves and 17 m at the top, main block 15 m, service ranges 8.5 to 9.7 m, court
gallery 5 m). Estimated from photographs: the eaves of the main block (10.6 m) and of the entrance pavilions (7.6 m).
The moat, bridges, low court walls, dormers and chimneys are left out; from the moat the walls stand about 3 m taller.

Frame: h.site(134.1, 48.51277778, 2.22083333): `along` runs south-east with the garden front, `out` runs from the entrance
to the garden (south-west), in metres. Heights are above the court.
"""


def draw(h):
    s = h.site(134.1, 48.51277778, 2.22083333)
    P = h.part

    def ridge(q, across):
        q[5] = 44.1 if not across else 134.1     # the way the roof falls: across `along`, or along it
        return q
    B = s.box
    p = [
        # main block: walls, dormered lower slope, upper roof; one-storey gallery on the court
        P(B(-8.9, 24.8, 3.4, 13.0), 0, 10.6),
        P(B(-8.9, 24.8, 4.2, 12.2), 10.6, 13.2),
        ridge(P(B(-8.9, 24.8, 4.2, 12.2), 13.2, 15.0, 1.8, 'gabled'), 0),
        P(B(-4.9, 20.5, -0.1, 3.4), 0, 5.0),
        # centre of the garden front, with its pediment
        P(B(3.0, 12.8, 12.6, 13.3), 0, 10.6),
        ridge(P(B(3.0, 12.8, 10.4, 13.3), 10.6, 13.2, 2.6, 'gabled'), 1),
    ]
    # the two tall pavilions, each a court part and a garden part
    for a0, a1, b0, b1 in ((-17.4, -4.9, -16.3, -8.9), (20.5, 33.0, 24.8, 32.2)):
        p.append(ridge(P(B(a0, a1, -4.6, 4.6), 0, 17.0, 3.0, 'hipped'), 0))
        p.append(ridge(P(B(b0, b1, 1.0, 15.4), 0, 17.0, 3.0, 'hipped'), 1))
    p += [
        # service ranges round the second court
        ridge(P(B(-57.5, -16.3, 3.5, 13.1), 0, 8.5, 4.7, 'gabled'), 0),
        ridge(P(B(-62.1, -53.8, -38.0, 10.5), 0, 8.8, 4.4, 'gabled'), 1),
        ridge(P(B(-57.5, -15.9, -40.9, -32.9), 0, 9.7, 4.7, 'gabled'), 0),
        # their outer corners
        P(B(-64.0, -55.7, -42.1, -33.7), 0, 9.5, 4.8, 'hipped'),
        P(B(-63.9, -55.4, 6.1, 14.4), 0, 9.5, 4.8, 'hipped'),
        # entrance pavilions
        P(B(-15.9, -8.7, -43.0, -32.7), 0, 13.2, 5.6, 'dome'),
        P(B(24.0, 31.4, -43.4, -33.2), 0, 13.2, 5.6, 'dome'),
    ]
    main = [(-17.4, -4.6), (-17.4, 3.5), (-53.8, 3.5), (-53.8, -32.9), (-15.9, -32.9), (-8.7, -32.7), (-8.7, -43.0), (-15.9, -43.0),
            (-15.9, -40.9), (-55.7, -40.9), (-55.7, -42.1), (-64.0, -42.1), (-64.0, -33.7), (-62.1, -33.7), (-62.1, 6.1), (-63.9, 6.1),
            (-63.9, 14.4), (-55.4, 14.4), (-55.4, 13.1), (-16.3, 13.1), (-16.3, 15.4), (-8.9, 15.4), (-8.9, 13.0), (24.8, 13.0),
            (24.8, 15.4), (32.2, 15.4), (32.2, 4.6), (33.0, 4.6), (33.0, -4.6), (20.5, -4.6), (20.5, -0.1), (-4.9, -0.1), (-4.9, -4.6)]
    return {
        'o': [s.ring(main), B(24.0, 31.4, -43.4, -33.2)],
        'p': p,
        'v': 62,
        'g': [
            '.#.......#.',
            '###.....###',
            '###########',
            '#.#######.#',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
        ],
    }

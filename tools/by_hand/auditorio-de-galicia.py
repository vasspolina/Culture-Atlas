"""Auditorio de Galicia, Avenida Burgo das Nacions, Santiago de Compostela, by Julio Cano Lasso and Diego Cano Pintos,
opened in October 1989: a long low granite building at the edge of a pond, with the hall and, over the stage, a blank
stone tower rising out of it. The gallery beside the tower hangs its two floors of white glazing over the water.

Sources: eight photographs of Santiago's tourist office (from the pond on the south-west, the south and the park); the
Spanish Catastro's building parts (parcel 7388501), which lie on the IGN's aerial photograph (PNOA) to about a metre;
the IGN's lidar surface model for heights. Measured: the plan, and the roofs above the pond: tower 27.7 m, hall
17.2 m, east wing and north range 11 m, gallery 10 m, terrace round the tower's foot 7 m, west wing 6 m. Estimated:
how far the glazing hangs out (1.2 m) and the height of its underside, and the round room's roof.

The ground is taken at the pond. The car park on the north is about 3.8 m higher, so the entrance side looks that much
taller here than it does from the street.

Frame: h.site(68) at the pin: `along` runs east-north-east with the front of the tower, `out` runs south-south-east
towards the pond, in metres.
"""


def draw(h):
    s = h.site(68)
    P = h.part
    r = s.ring
    west = [(-49.4, -6.5), (-63.9, 8.3), (-69.1, 9.1), (-79.5, 9.2), (-79.6, -7.1), (-69.4, -17.5), (-49.7, -17.5)]
    room = [(23.4, -19.2), (31.0, -19.2), (31.1, -17.1), (33.0, -15.7), (34.2, -14.0), (34.7, -11.2), (34.2, -9.2),
            (33.1, -7.5), (31.5, -6.1), (29.5, -5.5), (27.4, -5.5), (25.5, -6.3), (23.4, -8.2)]
    p = [
        P(r(west), 0, 6.2),
        # the gallery: a stone foot set back, the glazed floors hanging over the water, the roof's edge
        P(r([(-49.7, -17.5), (-29.6, -17.5), (-29.6, 11.6), (-48.8, -7.6), (-49.7, -7.6)]), 0, 10),
        P(r([(-48.8, -7.6), (-29.6, 11.6), (-30.4, 12.4), (-49.6, -6.8)]), 2.4, 9.2),
        P(r([(-48.8, -7.6), (-29.6, 11.6), (-30.8, 12.8), (-50.0, -6.4)]), 9.2, 10),
        # hall and stage tower
        P(s.box(-29.6, 0.9, -17.6, 8.6), 0, 17.2),
        P(s.box(-27.4, -1.0, 7.8, 24.6), 0, 27.7),
        # the foot of the tower, with its window bay
        P(s.box(-29.9, -27.4, 11.0, 27.4), 0, 7.7),
        P(r([(-27.4, 24.6), (-1.0, 24.6), (-1.0, 9.2), (0.9, 9.2), (9.0, 9.5), (9.0, 15.8), (4.0, 15.8), (4.0, 26.6),
             (0.4, 26.6), (0.3, 30.6), (-27.4, 30.6)]), 0, 7.1),
        P(s.box(-21.5, 0.3, 30.6, 31.6), 2.5, 5.8),
        # north range, east wing, round room, entrance, back wing
        P(s.box(-49.7, 31.0, -25.6, -17.6), 0, 11),
        P(s.box(0.9, 23.5, -17.6, 4.8), 0, 11),
        P(r([(0.9, 4.8), (23.5, 4.8), (23.5, 5.5), (19.5, 9.4), (0.9, 9.5)]), 0, 7.6),
        P(r(room), 0, 8),
        P(r([(31.0, -25.6), (59.0, -25.6), (59.8, -24.6), (58.9, -21.5), (53.4, -20.6), (53.4, -19.2), (31.0, -19.2)]), 0, 8.5),
        P(r([(-24.2, -28.2), (63.6, -28.6), (59.8, -25.6), (-24.2, -25.6)]), 0, 8.9),
        P(r([(-34.8, -58.1), (-24.2, -58.2), (-24.2, -25.6), (-34.8, -25.6)]), 0, 8.7),
    ]
    return {
        'o': [r(west + [(-49.7, -25.6), (-34.8, -25.6), (-34.8, -58.1), (-24.2, -58.2), (-24.2, -28.2), (63.6, -28.6),
                        (58.9, -21.5), (53.4, -19.2), (31.0, -19.2), (34.7, -11.2), (29.5, -5.5), (23.4, -8.2), (23.5, 5.5),
                        (19.5, 9.4), (9.0, 9.5), (9.0, 15.8), (4.0, 15.8), (4.0, 26.6), (0.3, 30.6), (-29.9, 30.6), (-29.9, 13.0)])],
        'p': p,
        'v': 15,   # from across the pond: the glazed gallery on the left, the tower on the right
        'g': [
            '.....#####.',
            '.....#...#.',
            '.....#...#.',
            '.....#...#.',
            '..####...#.',
            '..#..#...#.',
            '###########',
            '#.#.#.....#',
            '#########.#',
            '....#.....#',
            '....#######',
        ],
    }

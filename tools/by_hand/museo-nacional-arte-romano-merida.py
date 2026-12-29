"""Museo Nacional de Arte Romano, Calle Jose Ramon Melida, Merida, by Rafael Moneo (1980-1986), with his concrete
extension on the corner of the Paseo Alvarez Saenz de Buruaga and Calle del Museo, opened on 4 February 2026.

The brick hall has ten parallel roofs with a strip of glass in each, and a rank of buttresses down the street front.
A glazed bridge crosses the court to the entrance block, whose plain brick end wall rises above its roof. A wing on
Calle del Museo closes the court, and the extension fills the last corner of the block.

Sources: Manuel Ramirez Sanchez's photograph of the entrance and the axonometric drawing on ArchDaily (625552); the
architect's model photographs and views of the whole block with the extension, and its description, on Metalocus; the
Spanish Catastro's building parts (parcel 0812601QD3101S); the IGN's aerial photograph (PNOA, taken before the
extension) and lidar surface model. Measured: the plan of the 1986 building; heights within a metre or so from the
lidar (hall 17.5 to 21, wing 18, entrance block 18, bridge 8.5), the streets round the block being at different
levels. Published: the extension's plot, a trapezium of 9.4 and 19.1 m by 22.5 and 25.1 m. Estimated: the extension's
height, 20.5 m, from the model beside the wing; the slope of the roofs; no photograph of the finished extension's
outside was found, so its shape is the model's.

Frame: h.site(108.2) at the pin: `along` runs south-east with the long side of the hall, `out` runs south-west toward
Calle Jose Ramon Melida, in metres.
"""


def draw(h):
    s = h.site(108.2)
    P = h.part
    r = s.ring

    def slope(pts, base, top, roof, down):
        q = P(r(pts), base, top, roof, 'skillion')
        q[5] = down
        return q
    p = []
    # the hall: ten bays, each stepping a little further toward the street
    n, w = 10, (12.5 + 47.8) / 10
    for i in range(n):
        a, front = -47.8 + i * w, 16.6 + i * 0.57
        p.append(P(s.box(a, a + w, -17.0, front), 0, 20.8, 3.2, 'gabled'))
        for k in (a + 2.4, a + 5.4):
            p.append(P(s.box(k - 0.35, k + 0.35, front, front + 1.1), 0, 14.5))
    p += [
        slope([(-47.8, -21.0), (12.4, -20.8), (12.4, -17.0), (-47.8, -17.0)], 0, 12.5, 2.0, 18.2),
        # wing on Calle del Museo, falling toward the court
        slope([(12.4, -20.8), (42.0, -20.7), (41.8, -7.0), (12.4, -7.0)], 0, 18.6, 3.0, 198.2),
        P(r([(12.4, -7.0), (19.0, -7.0), (19.1, 6.4), (12.5, 6.4)]), 0, 14.8),
        P(r([(35.1, -7.0), (41.9, -7.0), (42.0, 2.5), (39.9, 6.6), (35.1, 6.6)]), 0, 13.2),
        # bridge over the court
        P(s.box(12.5, 29.3, 6.5, 10.4), 0, 8.8),
        # entrance block: main roof, the long slope to the plaza, the end wall
        P(r([(29.2, 6.6), (38.4, 6.6), (37.4, 33.0), (29.3, 30.7)]), 0, 18.2, 2.0, 'hipped'),
        slope([(38.4, 6.6), (50.6, 6.8), (43.9, 34.8), (37.4, 33.0)], 0, 16.2, 3.4, 121.8),
        P(r([(39.9, 6.6), (42.0, 2.5), (51.6, 2.5), (50.6, 6.8)]), 0, 13.2),
        P(r([(29.3, 30.7), (43.9, 34.8), (43.7, 35.6), (29.3, 31.5)]), 0, 17.2),
        # the 2026 extension, with the notch that parts its two fronts at the corner
        P(r([(42.0, -20.7), (56.6, -20.7), (56.9, -17.6), (59.6, -17.6), (51.6, 2.5), (42.0, 2.5)]), 0, 20.5),
    ]
    return {
        'o': [r([(-47.8, -21.0), (56.6, -20.7), (59.6, -17.6), (51.6, 2.5), (43.7, 35.6), (29.3, 31.5), (29.2, 10.4),
                 (12.5, 10.4), (12.5, 21.8), (-47.8, 16.6)])],
        'p': p,
        'v': 335,
        'g': [
            '....###....',
            '..#######..',
            '.##.....##.',
            '.#..###..#.',
            '##.##.##.##',
            '#..#...#..#',
            '#.##...##.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########',
        ],
    }

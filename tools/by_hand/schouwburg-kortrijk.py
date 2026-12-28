"""Schouwburg Kortrijk, Schouwburgplein 14, Kortrijk: the city theatre, reopened in November 2026 after WIT architecten's rebuilding.

The old front and the great hall of 1920 were kept (vrt.be). The front range on the square has a raised middle under a slate roof,
two tall stepped gables, three small ones between them and a round turret at each end; the hall's roof and the stage house stand
behind it. To the left are two lower old fronts, and behind them the new hall in ribbed metal, its top edge a hollow curve.
Measured: plan from OpenStreetMap and the Flemish orthophoto, which shows the new hall; heights of the old parts from the Flemish 1 m surface
model (2013-2015): front ridges 21.6 and 18.7 m, gables 19.6 m, turrets 21.8 m, hall ridge 21.1 m, stage house 25.4 m.
Estimated: the new hall, 22 m at its corners and 20.5 m in the hollow, from one drone photograph against the turret; the glass gable
beside it; the back part at the west end (15.4 m, as before the rebuilding).
Left out: chimneys, steps of the gables, weather vanes, dormers, the house at no. 12 and the houses on the east.
`along` runs north-east with the front (bearing 60.1), `out` runs south-east to the square, measured from the record's pin.
"""


def draw(h):
    s = h.site(60.1, 50.826136, 3.265885)
    P = h.part
    AL, OUT = 60.1, 150.1

    def g(a0, a1, o0, o1, base, top, roof, d):
        q = P(s.box(a0, a1, o0, o1), base, top, roof, 'gabled')
        q[5] = d
        return q
    # The front range: two wings and the raised middle, ridges along the square
    p = [g(-19.2, -7.5, -2.8, 6.8, 0, 18.7, 4.3, OUT), g(11.5, 21.4, -2.8, 6.8, 0, 18.7, 4.3, OUT),
         g(-7.5, 11.5, -2.8, 6.8, 0, 21.6, 6.4, OUT)]
    # Its two tall gables and the three small ones
    for a in (-8.8, 11.7):
        p.append(g(a - 2.9, a + 2.9, 2, 7.5, 0, 19.6, 4.4, AL))
    for a in (-3.2, 1.5, 6.2):
        p.append(g(a - 1.5, a + 1.5, 2.6, 7, 14, 17.8, 1.8, AL))
    # The corner turrets
    for a in (-18.5, 20.8):
        p.append(P(s.circle(a, 6.6, 1.3, 12), 0, 17))
        p.append(P(s.circle(a, 6.6, 1.5, 12), 17, 21.8, 4.8, 'cone'))
    # The great hall, the stage house and their sides
    p.append(g(-14.7, 18.2, -19, -2.8, 0, 21.1, 6.9, AL))
    p.append(g(-10.7, 13.2, -36, -19, 0, 25.4, 2.7, AL))
    p.append(P(s.box(-16.6, -10.7, -34.9, -19), 0, 14.2))
    p.append(P(s.box(13.2, 18, -36, -19), 0, 14.8))
    p.append(P(s.box(18, 30.3, -37.5, -33), 0, 7.6))
    p.append(P(s.box(-20, -14.7, -29.5, -2.8), 0, 7))
    # The two lower old fronts on the left, and the glass gable
    p.append(g(-33.5, -26.6, -2.6, 6.5, 0, 14.6, 3.8, AL))
    p.append(g(-26.6, -19.2, -2.6, 6.3, 0, 12.8, 1.9, AL))
    # The new hall: one body, its top cut to a hollow curve
    p.append(P(s.box(-33.8, -20, -28.5, -2.6), 0, 20.5))
    n, w = 8, 13.8 / 16
    for i in range(3):
        z = (22, 21.4, 20.9)[i]
        for a in (-33.8 + i * w * 1.6, -20 - (i + 1) * w * 1.6):
            p.append(P(s.box(a, a + w * 1.6, -28.5, -2.6), 20.5, z))
    # The back part at the west end
    p.append(P(s.ring([(-50.6, -27.3), (-33.8, -28.6), (-33.8, -16.4), (-48.7, -14.9)]), 0, 15.4))
    out = [(-33.5, 6.6), (-19.2, 6.4), (-11.7, 7.6), (14.6, 7.4), (22.3, 6.8), (21.4, -3), (18.2, -3), (18, -33), (30.3, -33), (30.3, -37.5),
           (-16.5, -34.9), (-16.5, -29.6), (-50.6, -27.3), (-48.7, -14.9), (-33.8, -16.4)]
    # The front: turrets at the ends, tall gables beside the raised roof.
    mark = ['#.........#',
            '#..#...#..#',
            '#.#######.#',
            '###########',
            '#####.#####',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [s.ring(out)], 'p': p, 'v': 318, 'g': mark}

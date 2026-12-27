"""The McManus, Albert Square, Dundee: Sir George Gilbert Scott's Albert Institute of 1865-7 (the tall hall to the west with the
horseshoe stair), continued by David Mackenzie, and the later Victoria Galleries to the east (Historic Environment
Scotland, LB24939; Wikipedia, "The McManus").

Measured: plan from OpenStreetMap's outline; walls, ridges, the conical roof and the galleries' roofs from the Scottish
Government's open lidar surface model (phase 4, 50 cm grid). The spirelets are thinner than the grid sees: their feet are
measured, their tips (34 m and 31 m) checked against drone photographs. Estimated: the crow-stepped gables' and turrets'
sizes and the stair's flights, from the same photographs.
`along` runs across the square to the north (bearing 345.5), `out` runs east, away from the horseshoe stair.
"""
import math


def draw(h):
    s = h.site(345.5, 56.462615, -2.970761)
    b, part = s.box, h.part
    p = [
        # Scott's hall and the projecting middle of its west front.
        part(b(-12.7, 16.5, -52.2, -38.4), 0, 22.0, 9.0, 'gabled'),
        part(b(-1.8, 5.2, -55.6, -52.0), 0, 13.0),
        # Its round tower with the conical roof, at the north entrance.
        part(s.circle(9.0, -36.0, 4.7, 16), 0, 25.0, 9.5, 'cone'),
        # The link: slate roofs either side of a flat strip.
        part(b(-12.7, -8.5, -38.4, -34.3), 0, 11.0),
        part(b(0.0, 10.7, -38.4, -21.0), 0, 11.0),
        part(b(-8.5, 0.0, -38.4, -21.0), 0, 18.0, 6.8, 'gabled'),
        part(b(-8.4, 0.0, -21.0, -1.0), 0, 16.0, 5.0, 'gabled'),
        part(b(1.8, 9.8, -31.0, -21.0), 11.0, 16.2, 4.6, 'gabled'),
        part(b(0.0, 6.7, -21.0, -1.0), 0, 12.4),
        part(b(-12.5, -8.4, -7.2, -3.0), 0, 6.6),
        # The Victoria Galleries: two parallel ranges and a third across their north end.
        part(b(-12.5, 15.5, -3.0, 8.3), 0, 18.0, 6.4, 'gabled'),
        part(b(1.0, 15.5, -12.0, -3.4), 0, 17.0, 5.0, 'gabled'),
        part(b(6.7, 15.5, -4.2, -2.0), 0, 12.0),
        part(b(14.8, 26.4, -14.3, 12.5), 0, 18.0, 6.6, 'gabled'),
        # Chimneys by the roofs' joints.
        part(b(-4.5, -2.4, -39.6, -38.4), 14, 22.2),
        part(b(-4.3, -2.6, -21.6, -20.4), 14, 22.2),
        part(b(14.4, 16.0, 3.2, 4.8), 12, 21.0),
    ]

    # Crow-stepped gable walls: stepped slabs a little above the roof behind them.
    def gable(c, half, eave, ridge, square, n=5):
        for i in range(n):
            w = half * (1 - i / n)
            z0, z1 = eave + (ridge - eave) * i / n, eave + (ridge - eave) * (i + 1) / n
            p.append(part(square(c - w, c + w), 0 if i == 0 else z0 + 0.7, z1 + 0.7))
    gable(-45.3, 6.9, 13.0, 22.0, lambda x, y: b(-13.0, -12.1, x, y))
    gable(-45.3, 6.9, 13.0, 22.0, lambda x, y: b(15.9, 16.8, x, y))
    gable(2.65, 5.6, 11.6, 18.0, lambda x, y: b(-12.8, -12.0, x, y), 4)
    gable(20.6, 5.8, 11.4, 18.0, lambda x, y: b(x, y, -14.6, -13.8), 4)
    gable(20.6, 5.8, 11.4, 18.0, lambda x, y: b(x, y, 12.0, 12.8), 4)
    # The hall's corner turrets.
    for a, o in ((-12.6, -52.0), (16.4, -52.0), (16.4, -38.8), (-12.6, -38.8)):
        p.append(part(s.circle(a, o, 1.15, 8), 0, 20.6, 3.4, 'cone'))
    # The spirelets on the ridges.
    for a, o, r, z0, z1, z2 in ((1.6, -45.3, 1.7, 19.5, 25.4, 34.4), (1.7, 2.65, 1.2, 16.0, 22.0, 31.0), (20.6, -0.6, 1.2, 16.0, 22.0, 31.0)):
        p.append(part(s.circle(a, o, r, 8), z0, z1))
        p.append(part(s.circle(a, o, r * 0.9, 8), z1, z2, round(z2 - z1, 1), 'cone'))
    # The horseshoe stair: two curved flights that climb from the lawn to the landing before the first-floor door.
    for side in (-1, 1):
        for i in range(4):
            d0, d1 = -90 + side * (10 + i * 20), -90 + side * (30 + i * 20)
            p.append(part(s.arc(1.7, -58.4, 3.4, 6.3, d0, d1, 4), 0, 1.4 + i * 1.0))
    p.append(part(b(-4.6, 8.0, -58.4, -55.6), 0, 5.0))
    horseshoe = [(1.7 + 6.3 * math.cos(math.radians(t)), -58.4 + 6.3 * math.sin(math.radians(t))) for t in range(-180, 1, 20)]
    outline = s.ring([(-12.7, -52.2), (-1.8, -52.2), (-1.8, -55.6), (-4.6, -55.6)] + horseshoe +
                     [(8.0, -55.6), (5.2, -55.6), (5.2, -52.2), (16.5, -52.2), (16.5, -38.4), (13.3, -37.7), (13.3, -34.1),
                      (10.7, -31.6), (10.7, -21.0), (6.7, -21.0), (6.7, -12.8), (14.8, -12.8), (14.8, -14.3), (26.4, -14.3), (26.4, 12.5),
                      (14.8, 12.5), (14.8, 8.3), (-12.5, 8.3), (-12.5, -7.2), (-8.4, -7.2), (-8.5, -34.3), (-12.7, -34.3)])
    # The west front: the spirelet on the steep roof, the tall windows, the horseshoe stair.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '.#########.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '####...####',
            '##.#####.##',
            '##.#...#.##']
    return {'o': [outline], 'p': p, 'v': 98, 'g': mark}

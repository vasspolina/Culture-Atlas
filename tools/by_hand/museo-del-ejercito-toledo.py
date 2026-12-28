"""Museo del Ejercito, Toledo: the Alcazar and the new museum building on its north side, which holds the entrance.

The Alcazar is a square of four ranges round an arcaded court, with a square tower under a slate roof and spire at
each corner; the south range is the tallest. The new building is a stack of stone terraces against the north front.
Measured: every wall line, from OpenStreetMap, which agrees with the Spanish cadastre and the state aerial photograph;
every roof and terrace level, from the state surface model (5 m) and lidar (2.5 m), as metres above the sea less 533:
new terraces 537.6, 544.9 and 547.6 m, court floor 548.5, arcades 569, ridges 576, south range 578. Estimated from
photographs (ejercito.defensa.gob.es, pexels.com, micamara.es), by proportion with the ranges: the towers' eaves
(584 m) and the shape of their slate roofs; the spires' top (597.5 m) follows OpenStreetMap's 60 m. The ground falls
from about 545 m on the west to 527 at the entrance on the north; the model stands level at 533, so the south front
shows about 3 m too much wall and the north front lacks its steps and lowest 6 m.

`along` runs east (bearing 91.5) with the fronts, `out` runs south, both in metres from the pin.
"""


def draw(h):
    s = h.site(91.5, 39.858056, -4.020278)
    part = h.part
    Z = 533.0
    p = []

    def box(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, round(top - Z, 1), roof, shape))

    # The new building: the main terrace, the long block in front of it, and the low terrace to the east.
    box(-65.5, 9.3, -73.0, -43.5, 547.6)
    box(-65.5, -52.7, -92.4, -73.0, 547.6)
    box(-48.2, 8.1, -43.5, -35.3, 547.6)
    box(-52.7, 19.8, -85.3, -73.0, 544.9)
    p.append(part(s.ring([(19.8, -84.5), (47.9, -84.5), (47.9, -31.7), (20.5, -31.7), (20.5, -43.5), (9.3, -43.5),
                          (9.3, -73.0), (19.8, -73.0)]), 0, 4.6))
    # The court and its arcades.
    box(-35.5, -5.0, -16.1, 23.0, 548.5)
    box(-40.5, 0.0, -21.0, -16.1, 569.0)
    box(-40.5, 0.0, 23.0, 28.0, 568.6)
    box(-40.5, -35.5, -16.1, 23.0, 568.8)
    box(-5.0, 0.0, -16.1, 23.0, 568.8)
    # The ranges: north, west and east under low tiled roofs; the south one a slope and a tall flat-topped front.
    box(-54.2, 14.0, -35.3, -21.0, 576.6, 0, 4.6, 'gabled')
    box(-54.2, -40.5, -21.0, 42.0, 576.0, 0, 3.6, 'gabled')
    box(0.0, 13.8, -21.0, 43.5, 575.5, 0, 3.3, 'gabled')
    p.append([[s.box(-40.5, 0.0, 28.0, 42.5)], 0, 41.5, 5.0, 'skillion', 1.5, 0])
    box(-45.2, 7.3, 42.5, 54.6, 577.6)
    # The round turrets on the east front.
    for o, top in ((-29.6, 559.0), (3.0, 549.0), (41.4, 559.0)):
        p.append(part(s.circle(13.7, o, 3.1, 16), 0, top - Z))
    # The corner towers: slate roof, lantern and spire.
    for a0, a1, o0, o1 in ((-59.3, -48.1, -43.5, -32.4), (8.2, 20.5, -43.5, -31.8),
                           (-58.8, -45.2, 41.8, 55.1), (7.3, 19.2, 43.6, 56.1)):
        a, o = (a0 + a1) / 2, (o0 + o1) / 2
        box(a0, a1, o0, o1, 584.0)
        r = (a1 - a0) / 2
        for k, (f, z0, z1) in enumerate(((1.0, 584.0, 585.2), (0.76, 585.2, 586.6), (0.54, 586.6, 588.2), (0.36, 588.2, 589.8))):
            box(a - r * f, a + r * f, o - r * f, o + r * f, z1, round(z0 - Z, 1))
        p.append(part(s.circle(a, o, 1.5, 8), 56.8, 60.0))
        p.append(part(s.circle(a, o, 1.5, 8), 60.0, 64.5, 4.5, 'cone'))
    outline = [s.ring([(-65.5, -92.4), (-52.7, -92.4), (-52.7, -85.3), (19.8, -85.3), (19.8, -84.5), (47.9, -84.5),
                       (47.9, -31.7), (20.5, -31.7), (14.0, -31.7), (13.8, 43.6), (19.2, 43.6), (19.2, 56.1),
                       (7.3, 56.1), (7.3, 54.6), (-45.2, 54.6), (-45.2, 55.1), (-58.8, 55.1), (-58.8, 41.8),
                       (-54.2, 41.8), (-54.2, -32.4), (-59.3, -32.4), (-59.3, -43.5), (-65.5, -43.5)])]
    # The front between its two spired towers.
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '####...####']
    # From the north-east, over the new terraces.
    return {'o': outline, 'p': p, 'v': 208, 'g': mark}

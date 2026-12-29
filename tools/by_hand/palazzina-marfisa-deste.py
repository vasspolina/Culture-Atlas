"""Palazzina di Marfisa d'Este, Corso della Giovecca 170, Ferrara: a long house of one tall storey, built in 1559 for Francesco d'Este
(finestresullarte.info), open to a garden at the back, where the Loggia degli Aranci stands; both were restored and reopened together in 2025.

Measured: plan from OpenStreetMap, which agrees with two Esri aerials (2023 and 2025). The region's building survey, read through EUBUCCO, gives one
height for each: 10 m for the house and 8 m for the loggia, close to their roofs' tops.
Scaled from the photographs square to the street front and the garden front (finestresullarte.info), by the mapped length: eaves 8.2.
From photographs of both ends (internoverde.it, viajaquepassa.com.br): at each end the roof rises to a short brick wall under a hipped top; three
open arches on the south-east end.
Estimated: ridge 10.8 (from the pitch of roofs of this kind), the size of the raised top, the loggia's eaves (6) and its number of bays.
Left out: the portal's frame, the three garden arches (closed by gates), chimneys, garden walls, the fountain.

Frame: `along` runs south-east with the street front (bearing 123.5), `out` south-west into the garden.
"""


def draw(h):
    s = h.site(123.5, 44.833203, 11.629723)
    r, b, part = s.ring, s.box, h.part
    house = [(-4.7, -8.4), (30.3, -8.4), (30.3, 9), (-6.3, 9.2), (-6.3, 3.3), (-4.7, 3.3)]
    ps = [
        part(r([(-4.7, -8.4), (27.3, -8.4), (27.3, 9), (-6.3, 9.2), (-6.3, 3.3), (-4.7, 3.3)]), 0, 3.6),
        part(b(27.3, 30.3, -8.4, -2.9), 0, 3.6), part(b(27.3, 30.3, 2.3, 9), 0, 3.6),
        part(b(29.8, 30.3, -1.3, -.9), 0, 3.6), part(b(29.8, 30.3, .4, .8), 0, 3.6),
        part(r(house), 3.6, 10.8, 2.6, 'hipped'),
        part(b(-3.2, 27.8, -3.7, 4.5), 8.2, 10.9, 1.25, 'hipped'),
    ]
    # Loggia degli Aranci: head block, then the open range
    ps += [part(b(37.9, 47.7, 14.4, 32.4), 0, 7.8, 1.6, 'hipped'),
           part(b(47.7, 81.8, 24.6, 32.2), 3.6, 7.4, 1.4, 'gabled'),
           part(b(47.7, 78, 31.7, 32.2), 0, 3.6), part(b(78, 81.8, 24.6, 32.2), 0, 3.6),
           part(b(81.8, 89.9, 27, 32.2), 0, 7, 1, 'gabled')]
    for i in range(1, 10):
        a = 47.7 + i * 3.03
        ps.append(part(b(a - .3, a + .3, 24.6, 25.2), 0, 3.6))
    o = [r(house), r([(37.9, 14.4), (47.7, 14.4), (47.7, 24.6), (81.8, 24.6), (81.8, 27), (89.9, 27), (89.9, 32.2), (37.9, 32.4)])]
    mark = ['.#########.',
            '###########',
            '...........',
            '#....#....#',
            '#...###...#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#...#.#...#']
    return {'o': o, 'p': ps, 'v': 235, 'g': mark}

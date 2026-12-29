"""Museo de Arte Contemporaneo de Buenos Aires (MACBA), Avenida San Juan 328, San Telmo (Vila Sebastian Arquitectos; opened 2012).

A concrete box between party walls whose whole street front is a curtain of glass hung over a tall open entrance, with two
concrete fins at the sides and a rail along the top. The brick arcade next door is the Museo de Arte Moderno, drawn
separately. Architects: OpenStreetMap and Wikipedia; date: Wikipedia.

Measured: the lot, 14.7 by 21.2 m, from OpenStreetMap (way 673011807).
Estimated: the heights, scaled from the lot's width and from people in front: fins and glass 18 m, underside of the glass 6.3 m,
its four rows. The roof behind (plant, the strip of rooflights at the back) is placed from Esri's aerial view, where it lies
in shade; how far it steps down at the back is a guess.
Seen: the front from the north-east (two photographs), from the north, and the aerial view.

`along` runs east with Avenida San Juan (bearing 88.4), `out` runs back from the street; the front's west corner is 0, 0.
"""


def draw(h):
    s = h.site(88.4, -34.6220095 + 10.4 / 111320, -58.370193 - 7.7 / 91615)
    part, box = h.part, s.box
    W, D = 14.75, 21.2
    p = [
        # The body: the galleries, lower at the back; the hall set back under the glass.
        part(box(0.5, W - 0.5, 2.6, 5), 0, 6.3),
        part(box(0.5, W - 0.5, 0.7, 14), 6.3, 17),
        part(box(0.5, W - 0.5, 5, 14), 0, 6.3),
        part(box(0.5, W - 0.5, 14, D), 0, 14.5),
        # The concrete fins of the front, and the party walls behind them.
        part(box(0, 0.5, 0, 14), 0, 18), part(box(W - 0.5, W, 0, 14), 0, 18),
        part(box(0, 0.5, 14, D), 0, 15.2), part(box(W - 0.5, W, 14, D), 0, 15.2),
        # The glass of the hall, low, and its bench.
        part(box(0.5, W - 0.5, 2.3, 2.6), 0, 2.9),
        part(box(3.5, 11, 0.2, 0.7), 0, 0.5),
    ]
    # The curtain of glass, in rows, with a catwalk between each.
    rows = (6.3, 9.2, 12.1, 15.0, 17.7)
    for z0, z1 in zip(rows, rows[1:]):
        p.append(part(box(0.5, W - 0.5, 0, 0.7), z0, z1 - 0.2))
        p.append(part(box(0.5, W - 0.5, -0.5, 0.7), z1 - 0.2, z1))
    # On the roof: the plant, the lift head, the rooflights at the back.
    p += [part(box(1.5, 6.5, 6, 9), 17, 18.6), part(box(8, 13, 5, 9), 17, 19.6)]
    for k in range(6):
        p.append(part(box(1.2 + k * 1.8, 2.2 + k * 1.8, 14.8, 19.5), 14.5, 15.1))
    # Its mark: the hung glass over the open hall.
    mark = ['#########',
            '#.......#',
            '#########',
            '#.......#',
            '#########',
            '#.......#',
            '#########',
            '#.......#',
            '#.#####.#',
            '#.#####.#']
    # From across the avenue, a little from the east: the camera looks south-south-west.
    return {'o': [box(0, W, 0, D)], 'p': p, 'v': 205, 'g': mark}

"""Museo Nacional de Bellas Artes, Asuncion: a villa in its garden, facing Avenida Mariscal Lopez.

One tall storey on a basement: a colonnaded porch with a balustrade above it, its middle standing forward over a curving flight
of steps, and over the hall behind an eight-sided drum with a ribbed dome and a spike.

Measured: the outline, 16.6 by 20.8 m, from OpenStreetMap (way 276233284); the drum (about 7.5 m across), the porch and the
tiled roof at the back from Esri's aerial view.
Estimated: the heights, from the porch and steps in the photographs: floor 1.7 m, top of the porch 8.2 m, foot of the dome 12 m, dome
16.4 m, spike 17.8 m. The back, seen only from the air, is drawn plain.
Seen: the front from its axis, from both sides, and from the street corner; the aerial view.

`along` runs south-east with the front (bearing 123.2), `out` runs back from it to the south-west; the front's north corner is 0, 0.
"""


def draw(h):
    s = h.site(123.2, -25.2887 + 20 / 111320, -57.6212 + 4.4 / 100650)
    part, box = h.part, s.box
    W, D, C = 16.6, 20.8, 8.3
    p = [
        # Basement, the house, its flat roof and parapet.
        part(box(0, W, 0, D), 0, 1.7),
        part(box(0.6, W - 0.6, 3.4, D), 1.7, 7.4),
        part(box(0.6, W - 0.6, 3.4, 3.8), 7.4, 8), part(box(0.6, 1, 3.4, D), 7.4, 8), part(box(W - 1, W - 0.6, 3.4, D), 7.4, 8),
        part(box(0.6, W - 0.6, D - 0.4, D), 7.4, 8),
        # The porch: its roof slab, cornice and balustrade; the middle standing forward.
        part(box(0, W, 0, 3.4), 6.5, 7.2), part(box(-0.3, W + 0.3, -0.3, 3.4), 7.0, 7.3),
        part(box(0, W, 0, 0.3), 7.3, 8.1), part(box(0, 0.3, 0, 3.4), 7.3, 8.1), part(box(W - 0.3, W, 0, 3.4), 7.3, 8.1),
        part(box(C - 3.4, C + 3.4, -2, 0), 0, 1.7),
        part(box(C - 3.4, C + 3.4, -2, 0), 6.5, 7.5), part(box(C - 3.7, C + 3.7, -2.3, 0), 7.3, 7.6),
        part(box(C - 3.4, C + 3.4, -2, -1.7), 7.6, 8.5), part(box(C - 3.4, C - 3.1, -2, 0), 7.6, 8.5), part(box(C + 3.1, C + 3.4, -2, 0), 7.6, 8.5),
        # The tiled roof at the back.
        [[box(5, W - 1, 11.4, D - 0.6)], 7.4, 9.4, 1.8, 'hipped', None, 0],
        # Drum, dome and spike.
        part(s.circle(C, 7.4, 4.1, 8), 7.4, 9),
        part(s.circle(C, 7.4, 3.7, 8), 9, 11.8),
        part(s.circle(C, 7.4, 4.1, 8), 11.8, 12.2),
        part(s.circle(C, 7.4, 3.8, 8), 12.2, 16.4, 4.2, 'dome'),
        part(s.circle(C, 7.4, 0.3, 8), 16.2, 17.8, 1.6, 'cone'),
    ]
    # Columns: four across the middle, in pairs, and the rest along the front and sides.
    for a, o in ((C - 3.1, -1.7), (C - 2.0, -1.7), (C + 2.0, -1.7), (C + 3.1, -1.7), (C - 3.1, 0.3), (C + 3.1, 0.3), (2.6, 0.3), (W - 2.6, 0.3), (0.35, 0.35), (W - 0.35, 0.35)):
        p.append(part(box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 1.7, 6.5))
    # The parapet of the porch floor, and the steps, wider at the foot.
    p += [part(box(0, C - 3.4, 0, 0.25), 1.7, 2.6), part(box(C + 3.4, W, 0, 0.25), 1.7, 2.6)]
    for k in range(5):
        w = 1.5 + 0.25 * k
        p.append(part(box(C - w, C + w, -2.7 - 0.7 * k, -2.0 - 0.7 * k), 0, 1.45 - 0.3 * k))
    outline = s.ring([(0, 0), (C - 3.4, 0), (C - 3.4, -2), (C + 3.4, -2), (C + 3.4, 0), (W, 0), (W, D), (0, D)])
    # Its mark: the dome over the porch and its steps.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#...#...',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    # From Mariscal Lopez, a little from the north: the camera looks south-south-west.
    return {'o': [outline], 'p': p, 'v': 200, 'g': mark}

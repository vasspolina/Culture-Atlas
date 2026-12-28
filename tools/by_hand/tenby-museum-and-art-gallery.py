"""Tenby Museum and Art Gallery, Castle Hill: a former National School (1832, enlarged 1842) made inside a medieval stone
building, a museum since 1878, with the former cottage beside it.

The stone hall with a flat parapet and a hipped roof faces the sea; the white cottage with its blank gable stands to the
west, a glazed entrance in front of it; two low wings run behind, against the hill.

Measured: every roof from the Welsh Government's 1 m lidar surface, above the path at the entrance (24.6 m above sea).
The ground is far from level: the hill behind is about 3 m higher, the slope under the hall 3 m lower. The plan is from
the same lidar and the aerial, which agree on its shape and lie about 2.5 m apart; the drawing stands between them.
OpenStreetMap's outline (way 908849628) has a wrong shape and is not used.
Estimated: the outline of the glazed entrance, the parapets' thickness.
History and layout: Cadw listing 26353. Seen: the west gable and entrance front, the sea side from the beach, the air.

`along` runs from the cottage to the hall, east-south-east (bearing 105); `out` runs towards the sea.
"""


def draw(h):
    s = h.site(105, 51.672291, -4.694889)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, direction=None):
        p.append([[ring], base, top, rise, shape, direction, 0])

    # The hall: parapet on three sides, hipped roof inside it, its back slope carried down to the wing behind.
    roof(box(1.7, 15.5, 1, 9.3), 0, 8.1, 2, 'hipped')
    for r in (box(1.7, 15.5, 8.8, 9.3), box(15, 15.5, 1, 8.8), box(1.7, 2.2, 5, 8.8)):
        p.append(part(r, 0, 6.7))
    roof(box(1.7, 9.2, -4.3, 1), 0, 5.8, 2.3, 'skillion', 15)
    # The cottage, with a lean-to behind it and the glazed entrance in front.
    roof(box(-9.7, 1.7, 1.8, 8.6), 0, 6.4, 1.7, 'gabled')
    roof(box(-9.7, 1.7, -3.6, 1.8), 0, 4.3, 1.4, 'skillion', 15)
    p.append(part(s.ring([(-5.5, 8.6), (1.7, 8.6), (1.7, 9.3), (3.2, 9.3), (3.2, 11.7), (-1.2, 12), (-5.5, 10.4)]), 0, 2.6))
    # The two wings behind.
    p.append(part(box(-10.3, 9.2, -10.6, -10), 0, 4.7))
    p.append(part(box(-10.3, -7.8, -10, -6.7), 0, 4.6))
    roof(box(-7.8, 9.2, -10, -4.3), 0, 5.3, 1, 'hipped')
    roof(box(9.2, 14.6, -10.6, 1), 0, 5.8, 1.7, 'gabled')

    outline = s.ring([(-10.3, -10.6), (14.6, -10.6), (14.6, 1), (15.5, 1), (15.5, 9.3), (3.2, 9.3), (3.2, 11.7), (-1.2, 12),
                      (-5.5, 10.4), (-5.5, 8.6), (-9.7, 8.6), (-9.7, -3.6), (-7.8, -3.6), (-7.8, -6.7), (-10.3, -6.7)])
    # The cottage's blank gable, the taller stone hall and the entrance beside it.
    mark = ['...#.......',
            '..###......',
            '.#####.####',
            '#######.###',
            '###########',
            '#######.#.#',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 75, 'g': mark}

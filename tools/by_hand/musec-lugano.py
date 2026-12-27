"""MUSEC, Museo delle Culture, in the Villa Malpensata on the lake road in Lugano.

A plain four-storey block, almost square, with a long balcony on the lake front; a low tiled roof, hipped to the lake and
gabled to the garden behind, with a wide raised lantern over the stairs. OpenStreetMap draws it as two halves; one roof
covers both.

Measured: plan and all roof heights from swisstopo's lidar surface and terrain models (2020 and 2022), read against the
swisstopo aerial photograph. Heights are above the lake road. The garden behind is about eleven metres higher, so the back
of the house and the small wing beside it show less wall there than this drawing gives them. Seen in photographs (Wikimedia
Commons, from when it was the city's art museum): the lake front and its south corner. The back was seen only from above.
Estimated from the front photograph: the balcony.

`along` runs north-north-east with the lake road, `out` to its right, toward the lake.
"""


def draw(h):
    s = h.site(20.9, 45.996347, 8.946616)
    part, box = h.part, s.box

    def roof(ring, base, top, rise, shape, falls=None):
        q = part(ring, base, top, rise, shape)
        q[5] = falls
        return q

    walls = [(-7.9, -12.9), (12.5, -11.7), (13.1, 11.3), (-7.4, 11.3)]
    eaves = [(-8.6, -13.4), (13.1, -12.1), (13.8, 11.9), (-8.1, 11.9)]
    p = [part(s.ring(walls), 0, 17.7), part(s.ring(eaves), 17.7, 18)]
    # The roof: a hip toward the lake, a gable to the garden.
    p.append(roof(s.ring(eaves), 18, 22.5, 4.5, 'hipped'))
    p.append(roof(s.ring([(-8.6, -13.4), (13.1, -12.1), (13.4, 0), (-8.4, 0)]), 18, 22.5, 4.5, 'gabled', 20.9))
    # The lantern across the ridge, partly glazed.
    p.append(part(box(-2.5, 8.4, -1.6, 5.5), 18, 22.8))
    p.append(roof(box(-2.8, 8.7, -1.9, 5.8), 22.8, 24.5, 1.7, 'hipped'))
    # The balcony on the lake front, and the small wing at the garden side.
    p.append(part(box(-4.4, 7.2, 11.3, 12.6), 6.8, 7.1))
    p.append(part(box(-4.4, 7.2, 12.5, 12.6), 7.1, 8.1))
    p.append(part(s.ring([(-17, -13.9), (-7.9, -12.9), (-7.9, -9.4), (-17, -10.3)]), 0, 14.1))

    # Its mark: the lantern and the low roof over rows of shuttered windows.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '##.......##',
            '###########',
            '#.##.#.##.#']
    # From the lake side, looking north-west, with the south side in view.
    o = [(-17, -13.9), walls[0]] + walls[1:] + [(-7.8, -9.4), (-17, -10.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 308, 'g': mark}

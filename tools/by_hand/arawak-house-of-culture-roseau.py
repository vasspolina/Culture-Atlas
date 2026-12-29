"""Arawak House of Culture, Roseau: a plain concrete theatre with a shallow gable end to Kennedy Avenue.

The outline (34.8 by 18.8 m) is OpenStreetMap's. Heights are scaled from a square-on photograph of the front against that
width, good to about 1 m: eaves 11.1 m, ridge 12.4 m, canopy at 2.9 m. The fins, the box over the name and the canopy
are placed from the same photograph; the buttressed south-west side is from a press photograph of March 2024. The canopy
is drawn as it was before it lost its covering. The back, hidden between buildings, is an estimate.

`along` runs south-east to the street front, `out` south-west.
"""


def draw(h):
    s = h.site(131.1, 15.3008835, -61.3863272)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    box(-17.4, 17.4, -9.2, 9.0, 0, 11.1)
    box(-17.6, 18.2, -9.8, 9.6, 11.1, 12.4, 1.2, 'gabled')
    # Fins across the top of the front, the box in the middle, the canopy.
    for o in (-8.6, -7.6, -6.6, -5.6, -4.5, 3.0, 4.1, 5.2, 6.3, 7.4, 8.4):
        box(17.4, 17.9, o - 0.12, o + 0.12, 6.6, 11.1)
    box(17.4, 18.6, -4.4, 2.6, 6.4, 10.2)
    box(17.4, 19.3, -6.9, 5.1, 2.9, 3.6)
    # Buttresses down the south-west side.
    for a in (-17.0, -11.2, -5.4, 0.4, 6.2, 12.0):
        box(a, a + 0.5, 9.0, 9.4, 0, 11.1)
    mark = ['....###....',
            '###########',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#######.#',
            '###########',
            '#.#######.#',
            '###########',
            '.#########.',
            '###.#.#.###',
            '###.#.#.###']
    # From Kennedy Avenue, a little to the left as in the press photograph.
    return {'o': [s.box(-17.4, 17.4, -9.4, 9.4)], 'p': p, 'v': 335, 'g': mark}

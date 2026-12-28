"""Tibetan Art Centre, Auvaistentie 400, Alastaro: a long yellow boarded house on a stone base, one tall storey, its middle a little deeper
than its two ends, under three hipped sheet-metal roofs; three doors with steps and small canopies face the yard.

Measured: every roof height and edge, from the National Land Survey's open laser scan of 2021, above the yard (74.0 m above sea): eaves
5.3 m, ridge of the middle 10.7, of the ends 9.6. The plan is laid out from the roof edges in that scan, because OpenStreetMap's outline,
right in length, is 2 to 3 m too deep. Which side is the yard front is settled by the chimney, which the scan and the photographs both show.
Estimated: walls half a metre inside the eaves; the doors, steps and canopies, from two photographs of the yard front (the middle canopy's
height and place agree with the scan). No photograph of the garden side was found, so it is drawn plain.
Left out: chimney, the small gabled roof vents, the outbuilding.

`along` runs north-east with the house (bearing 56), `out` south-east, away from the yard.
"""
B = 56


def draw(h):
    s = h.site(B, 60.897935, 22.856982)
    p = []

    def house(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0 + .5, a1 - .5, o0 + .5, o1 - .5), 0, 5.2))
        p.append(h.part(s.box(a0, a1, o0, o1), 5.2, top, round(top - 5.4, 2), 'hipped'))
    house(-19.1, 4, -6.2, 5.8, 9.6)
    house(-4.5, 17.3, -6.2, 5.7, 9.6)
    house(-10.3, 9.6, -7.3, 7, 10.7)
    # doors to the yard: landing, steps, canopy
    for a in (-8.6, -1.8, 8):
        p.append(h.part(s.box(a - 1, a + 1, -8.2, -6.8), 0, 1))
        for i in range(3):
            p.append(h.part(s.box(a - .8, a + .8, -8.6 - i * .35, -8.2 - i * .35), 0, .75 - i * .25))
        p.append(h.part(s.box(a - 1.1, a + 1.1, -7.9, -6.8), 3.4, 3.8, .3, 'skillion'))
        p[-1][5] = round((B + 270) % 360, 1)
    o = [(-18.6, -5.7), (-9.8, -5.7), (-9.8, -6.8), (9.1, -6.8), (9.1, -5.7), (16.8, -5.7), (16.8, 5.2), (9.1, 5.2), (9.1, 6.5), (-9.8, 6.5),
         (-9.8, 5.3), (-18.6, 5.3)]
    return {'o': [s.ring(o)], 'p': p, 'v': 128,
            'g': ['...#####...',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}

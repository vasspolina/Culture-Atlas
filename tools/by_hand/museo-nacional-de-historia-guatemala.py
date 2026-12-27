"""Museo Nacional de Historia, 9a Calle 9-70, zona 1, Guatemala City: built 1894-96 for the property registry.

A free-standing block of two tall storeys over a half-basement on a street corner, long front to the north, with a
stone portal and a balcony in the middle under a carved crest, a heavy cornice, and a red metal roof that hips up in
two steps to an oval iron-and-glass lantern over the central hall.

Sources: OpenStreetMap way 642059329 (the plan, 36 by 21 m), Esri World Imagery (the roof's two steps and the lantern,
measured there), two Flickr photographs of the front from both ends and one of the hall, and the ministry's photograph
from the corner of 10a Avenida. Dates from Prensa Libre. Heights are estimated against the portal and the people on the
pavement: cornice 11 m. The rise of the roof, not seen from the street, is a guess.

`along` runs along the front from its west corner to its east corner (bearing 99), `out` is into the block, southwards.
"""


def draw(h):
    s = h.site(99.3, 14.639646 + 13.8 / 111200, -90.509927 - 16.2 / 107700)
    part = h.part
    L, D = 35.9, 21.9
    p = []
    p.append(part(s.box(0, L, 0, D), 0, 10.4))
    # The belt between the storeys, and the cornice.
    p.append(part(s.box(-0.25, L + 0.25, -0.25, D + 0.25), 5.7, 6.1))
    p.append(part(s.box(-0.5, L + 0.5, -0.5, D + 0.5), 10.4, 11.0))
    # The portal, the balcony and the raised centre of the parapet.
    m = L / 2
    p.append(part(s.box(m - 2.4, m + 2.4, -0.7, 0), 0, 6.1))
    p.append(part(s.box(m - 2.8, m + 2.8, -1.3, 0), 6.1, 7.1))
    p.append(part(s.box(m - 3.2, m + 3.2, -0.6, 0.6), 11.0, 11.6))
    # The roof: the outer hips, the higher roof over the hall, the lantern.
    p.append(part(s.box(0.6, L - 0.6, 0.6, D - 0.6), 11.0, 13.4, 2.4, 'hipped'))
    p.append(part(s.box(6.6, L - 7.8, 4.6, D - 3.2), 11.0, 14.6, 2.0, 'hipped'))
    from math import cos, pi, sin
    ca, co = 18.6, 11.6
    oval = [(ca + (1.9 if cos(t) > 0 else -1.9) + 1.7 * cos(t), co + 1.7 * sin(t)) for t in [2 * pi * (i + 0.5) / 20 for i in range(20)]]
    p.append(part(s.ring(oval), 13.4, 15.6, 0.8, 'dome'))
    return {
        'o': [s.box(0, L, 0, D)],
        'p': p,
        'v': 205,
        'g': [
            '....###....',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
        ],
    }

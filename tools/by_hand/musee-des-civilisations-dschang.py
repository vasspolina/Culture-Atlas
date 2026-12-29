"""Musee des Civilisations, Dschang, by the municipal lake.

Two square halls with tall four-sided roofs, after the houses of the Bamileke chiefdoms, joined by a lower link. Each hall has a
round painted drum at every corner and deep white eaves. (Opened 20 November 2010: a study in the St Petersburg museology journal.)

Measured: the outline from OpenStreetMap (way 225556456), 40.4 by 16.6 m; the halls' and link's widths from Esri's aerial view.
Estimated from photographs, by a man at the door: eaves 8 m, tips 14.2 m, the link's ridge 11 m, drums 4.2 m across.
Seen: the lake side from left and right, the east end, the aerial view. Not seen: the back, drawn like the front.

`along` runs east down the lake front and `out` runs south to the lake (bearing 90); the origin is the pin.
"""


def draw(h):
    s = h.site(90)
    part, box = h.part, s.box
    N, S = -9.2, 6.7
    p = []
    for a0, a1 in ((-19.9, -2.7), (3.0, 19.8)):
        # Walls set back between the drums, the white eaves, the roof and its finial.
        p.append(part(box(a0 + 1.9, a1 - 1.9, N + 1.9, S - 1.9), 0, 7.6))
        for a in (a0 + 2.1, a1 - 2.1):
            for o in (N + 2.1, S - 2.1):
                p.append(part(s.circle(a, o, 2.1, 20), 0, 7.6))
        p.append(part(box(a0 - 1.1, a1 + 1.1, N - 1.1, S + 1.1), 7.6, 8.3))
        p.append(part(box(a0 - 1.1, a1 + 1.1, N - 1.1, S + 1.1), 8.3, 14.2, 5.9, 'pyramidal'))
        p.append(part(s.circle((a0 + a1) / 2, (N + S) / 2, 0.15, 6), 13.9, 15.0))
        # The round sun set in the wall of each side, standing slightly proud.
        m = (a0 + a1) / 2
        p.append(part(box(m - 1.6, m + 1.6, S - 1.9, S - 1.6), 2.6, 5.8))
        p.append(part(box(m - 1.6, m + 1.6, N + 1.6, N + 1.9), 2.6, 5.8))
    # The link.
    p.append(part(box(-4.7, 5, N + 2.4, S - 2.2), 0, 7.6))
    p.append(part(box(-3.6, 3.9, N + 1.0, S - 0.8), 7.6, 8.3))
    p.append(part(box(-7.5, 7.7, N + 1.0, S - 0.8), 8.3, 11.0, 2.7, 'gabled'))
    # The round terrace before the east hall's door.
    p.append(part(s.arc(11.4, S - 1.9, 0.1, 11.5, 0, 180), 0, 0.5))
    outline = box(-20.3, 20.2, -9.6, 7.0)
    # Its mark: the two pointed roofs, the link, the drums.
    mark = ['..#.....#..',
            '.###...###.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#']
    # From across the lake, to the left of the front: the camera looks north-north-east.
    return {'o': [outline], 'p': p, 'v': 24, 'g': mark}

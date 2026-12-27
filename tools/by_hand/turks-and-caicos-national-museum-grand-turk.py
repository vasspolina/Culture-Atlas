"""Turks and Caicos National Museum, Front Street, Cockburn Town, Grand Turk.

Measured: the plan, 14.8 x 13.9 m, and its place from OpenStreetMap's outline. From photographs (Flickr, from the street on
the south-west and from the north-west): two storeys of white wall, a verandah on posts on both floors along the street,
its roof falling forward from the wall, hipped roofs side by side behind it with their ridges running back from the
street, and a one-storey wing at the north end, set back. Estimated: every height (from the doors and shutters), where the
hipped roofs divide, and the wing's size; the back was not seen.
`along` runs north with the street front from its south corner, `out` runs east, away from the street; the front is out = 0.
"""


def draw(h):
    k = h.site(0).k
    s = h.site(349.3, h.pin[0] - 8.6 / 111320, h.pin[1] - 5.4 / k)
    part = h.part
    west = 259.3
    L, B, W = 11.8, 13.9, 2.1        # length of the two-storey house, its back, its street wall
    p = [part(s.box(0, L, W, B), 0, 5.8)]
    for a0, a1, rise in ((0, 5.4, 2.6), (5.4, 9.6, 2.1), (9.6, L, 1.2)):
        p.append([[s.box(a0, a1, W, B)], 5.8, round(5.8 + rise, 2), rise, 'hipped', 349.3, 0])
    # The verandah: floor, rail, posts and the roof falling toward the street.
    p.append(part(s.box(0, L, 0, W), 0, 0.25))
    p.append(part(s.box(0, L, 0, W), 2.7, 3.0))
    p.append(part(s.box(0, L, 0, 0.1), 3.0, 3.9))
    p.append(part(s.box(0, 0.1, 0, W), 3.0, 3.9))
    p.append(part(s.box(L - 0.1, L, 0, W), 3.0, 3.9))
    p.append([[s.box(-0.1, L + 0.1, -0.3, W)], 5.0, 5.9, 0.75, 'skillion', west, 0])
    for i in range(8):
        a = 0.1 + i * (L - 0.2) / 7
        p.append(part(s.box(a - .1, a + .1, 0, 0.2), 0.25, 2.7))
        p.append(part(s.box(a - .08, a + .08, 0, 0.18), 3.0, 5.0))
    # The low wing at the north end.
    p.append([[s.box(L, 14.8, 5.0, B)], 0, 4.4, 1.2, 'hipped', None, 0])
    o = s.ring([(0, 0), (L, 0), (L, 5.0), (14.8, 5.0), (14.8, B), (0, B)])
    mark = ['...#....#..',
            '..###..###.',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 48, 'g': mark}

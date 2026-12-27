"""Seychelles National Museum of History, State House Avenue, Victoria: the bank and court house of 1885.

Built for the New Oriental Bank, later the Treasury and the Supreme Court, the museum since 2018 (the panel in the
museum). From eleven photographs on Flickr of the front, both sides and the back corner; no aerial view was open. Two
steep gables face the clock tower with a lower middle between them behind a balustrade; a hipped range runs across the
back; a two-storey iron veranda goes round the east, south and west sides; a long dormer stands on the east slope.
The front line, its width with the verandas (29 m) and the bearing are OpenStreetMap's. Its outline runs 40 m back and
tapers, but the photographs show the house end in a free veranda corner on a lawn, so it is drawn about 18 m deep
(an estimate from the perspective of two photographs). No height is published: eaves 7.6 m, the gables 12.8 m and
the range behind 11.6 m are scaled from doors and storeys.
`along` runs east with the front, `out` runs south, away from it; the front is at out = -10.7.
"""


def draw(h):
    s = h.site(87.3)
    part, box = h.part, s.box
    F, R = -10.7, 3.5             # the front and back walls
    W, V = 11.0, 14.4             # half the house, half with the verandas
    EAVE, RIDGE = 7.6, 12.8

    def slope(a0, a1, o0, o1, base, top, down):
        q = part(box(a0, a1, o0, o1), base, top, top - base, 'skillion')
        q[5] = round(down % 360, 1)
        return q

    p = [part(box(-W, -2.7, F, R), 0, EAVE), part(box(2.7, W, F, R), 0, EAVE), part(box(-2.7, 2.7, F + 0.5, R), 0, 8.0)]
    # The roofs: two gables to the front, a lower hipped range behind.
    for d in (-1, 1):
        mid = d * 6.85
        p.append(slope(mid, mid + 4.55, F - 0.5, -0.5, EAVE, RIDGE, 87.3))
        p.append(slope(mid - 4.55, mid, F - 0.5, -0.5, EAVE, RIDGE, 267.3))
    p.append(part(box(-W - 0.4, W + 0.4, -4.9, R + 0.4), EAVE, 11.6, 11.6 - EAVE, 'hipped'))
    # Between the gables: the balustrade, and the attic wall behind the small terrace.
    p.append(part(box(-2.7, 2.7, F + 0.5, F + 0.8), 8.0, 8.8))
    p.append(part(box(-2.7, 2.7, F + 4.0, -1.0), 8.0, 10.2))
    # The long dormer on the east slope.
    p.append(part(box(8.2, 11.0, F + 2.6, F + 8.6), 8.4, 10.7))
    # The canopy over the door.
    p.append(part(box(-3.1, 3.1, F - 1.7, F + 0.5), 3.5, 4.7, 1.0, 'hipped'))
    for a in (-2.7, 2.7):
        p.append(part(box(a - 0.12, a + 0.12, F - 1.4, F - 1.16), 0, 3.5))
    # The veranda round three sides: paving, upper floor, railing, roof, and its iron posts.
    B = R + 3.4
    def around(inner_w, inner_b, base, top):
        return part(s.ring([(-V, F + 0.6), (-inner_w, F + 0.6), (-inner_w, inner_b), (inner_w, inner_b), (inner_w, F + 0.6),
                            (V, F + 0.6), (V, B), (-V, B)]), base, top)
    p += [around(W, R, 0, 0.25), around(W, R, 3.85, 4.15), around(V - 0.1, B - 0.1, 4.15, 5.1)]
    p.append(slope(W, V + 0.3, F + 0.4, B + 0.3, 6.9, 7.6, 87.3))
    p.append(slope(-V - 0.3, -W, F + 0.4, B + 0.3, 6.9, 7.6, 267.3))
    p.append(slope(-W, W, R, B + 0.3, 6.9, 7.6, 177.3))
    posts = [(d * (V - 0.12), F + 0.75 + (B - F - 0.9) * i / 5) for d in (-1, 1) for i in range(6)]
    posts += [(-V + 0.12 + (2 * V - 0.24) * i / 8, B - 0.12) for i in range(1, 8)]
    for a, o in posts:
        p.append(part(box(a - 0.1, a + 0.1, o - 0.1, o + 0.1), 0.25, 6.95))
    o = s.ring([(-V, F + 0.6), (-W, F + 0.6), (-W, F), (W, F), (W, F + 0.6), (V, F + 0.6), (V, B), (-V, B)])
    # Its mark: the two gables and the lower middle.
    mark = ['..#.....#..',
            '.###...###.',
            '.###...###.',
            '#####.#####',
            '###########',
            '##.#.#.#.##',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from the clock tower: the camera looks south.
    return {'o': [o], 'p': p, 'v': 177, 'g': mark}

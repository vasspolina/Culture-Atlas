"""Blue Penny Museum, Le Caudan Waterfront, Port Louis: the former offices of the docks company, a square house with a dark
stone ground floor, a verandah round the upper floor, and a steep slate roof cut off flat, with a big glazed gable on the
west and a small dormer on each other side.

Sources: OpenStreetMap way 382270905 (the 25.2 x 24.1 m outline, which is the edge of the verandah roof); Esri World
Imagery for the roof (steep part about 14 m square, flat top about 6.2 m); photographs of the front square on
(thrillophilia.com) and from the north-west (momaa.org).

Measured: the outline and the roof in plan. Scaled from the square-on photograph, with the outline's width: balcony floor
4.3 m, verandah eave 8.2 m, piers on the parapet 10.4 m, roof top 13.0 m; about half a metre either way. Estimated: the
walls' setback under the verandah on the sides not seen, the spacing of the thin posts.

`along` runs 107.6 degrees, roughly from west to east; `out` runs 197.6 degrees, towards the water. Origin: the middle.
"""


def draw(h):
    s = h.site(107.6, -20.160944, 57.497456)
    part, box = h.part, s.box
    p = []
    A, O = 12.6, 12.05                      # the verandah roof's edge
    # each side as a turn of the plan: (function from (across, outwards) to (along, out), its bearing, half its length)
    sides = [(lambda c, d: (c, d), 197.6), (lambda c, d: (-c, -d), 17.6),
             (lambda c, d: (d, -c), 107.6), (lambda c, d: (-d, c), 287.6)]

    def lean(pts, base, top, rise, way):
        q = part(s.ring(pts), base, top, rise, 'skillion')
        q[5] = way % 360
        p.append(q)

    p.append(part(box(-9.3, 9.3, -8.8, 8.8), 0, 9.2))
    p.append(part(box(-11.2, 11.2, -10.7, 10.7), 4.0, 4.35))
    p.append(part(box(-3.1, 3.1, -3.1, 3.1), 9.2, 13.0))
    p.append(part(box(-3.4, 3.4, -3.4, 3.4), 12.9, 13.15))
    for i, (f, way) in enumerate(sides):
        ns = i < 2
        w, d = (9.3, 8.8) if ns else (8.8, 9.3)        # half the wall's length, its distance from the middle
        bw, bd = w + 1.9, d + 1.9                      # the balcony
        ew, ed = (A, O) if ns else (O, A)              # the eave
        r = lambda c0, c1, d0, d1: [f(c0, d0), f(c1, d0), f(c1, d1), f(c0, d1)]
        # verandah: rail, thin posts, sloping roof
        p.append(part(s.ring(r(-bw, bw, bd - .1, bd)), 4.35, 5.3))
        for k in range(5):
            c = -bw + .15 + (2 * bw - .3) * k / 5
            p.append(part(s.ring(r(c - .09, c + .09, bd - .2, bd - .02)), 5.3, 8.15))
        lean([f(-w, d), f(w, d), f(ew, ed), f(-ew, ed)], 8.1, 9.3, 1.0, way)
        # the parapet over the wall and its piers
        p.append(part(s.ring(r(-w, w, d - .15, d)), 9.2, 9.7))
        for k in range(4):
            c = -w + .25 + (2 * w - .5) * k / 4
            p.append(part(s.ring(r(c - .22, c + .22, d - .42, d + .02)), 9.2, 10.4))
        # the steep roof and the dormer in it
        lean([f(-7.1, 7.1), f(7.1, 7.1), f(3.1, 3.1), f(-3.1, 3.1)], 9.2, 13.0, 3.8, way)
        half, face, eave, top = (3.2, 8.7, 9.5, 12.6) if i == 3 else (1.0, 6.6, 10.4, 12.2)
        for sgn in (-1, 1):
            side = f(sgn, 0)
            turn = {(0, 1): 197.6, (0, -1): 17.6, (1, 0): 107.6, (-1, 0): 287.6}[side]
            lean([f(0, 3.2), f(0, face), f(sgn * half, face), f(sgn * half, 3.2)], 9.2, top, top - eave, turn)
    return {
        'o': [box(-A, A, -O, O)],
        'p': p,
        'v': 135,
        'g': ['...#####...',
              '..###.###..',
              '..##...##..',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '.#########.',
              '.##.###.##.',
              '.##.###.##.'],
    }

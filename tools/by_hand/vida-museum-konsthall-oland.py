"""VIDA Museum & Konsthall, Halltorp, Oland (2001): white flat-roofed halls side by side on a slope above the Kalmar strait, each with a wall of glass
to the west, carried on posts where the ground falls away.

North to south: the long hall with the glazed stair sloping down to a lower pavilion and its roof terrace; a small pavilion; a hall; the tall hall set
back behind the open deck, with the broad steps; the south hall.

Plan: Esri's aerial at zoom 18, allowing for the lean of the roofs; OpenStreetMap (way 620293288) gives only a rough outline, and does not show the
steps back between the halls. The aerial's own angles are about 5 degrees out of square, so the bearing is good to about 2 degrees.
Heights: no open survey reaches Oland. Scaled on a nearly square-on photograph from the west against the 11.4 m front of the middle hall, and checked on
a second: floors and deck about 2.9 m over the lawn, hall roofs 8.6, tall hall 9.8, small pavilion 7.3; each to about half a metre.
0 is the lawn under the west fronts. The ground rises to the east, where the halls stand on it, and falls about 2 m more to the lower pavilion, which is
drawn from 0 as well. How far back the open space under the floors goes is a guess. Left out: railings, the steel canopy on the terrace, roof lights but one.

`along` runs from the sea fronts back to the road (bearing 113), `out` to the south-south-west, from the middle of the north part.
"""


def draw(h):
    b = 113
    s = h.site(b, 56.80203, 16.58912)
    P, box = h.part, s.box
    p = []

    def slope(ring, base, top, r, faces, shape='skillion'):
        q = P(ring, base, top, r, shape)
        q[5] = round(faces % 360, 1)
        p.append(q)

    def hall(a0, a1, o0, o1, top, back):
        """A box on a slab, on posts in front of `back` and on the ground behind it."""
        p.append(P(box(a0, a1, o0, o1), 2.4, top))
        p.append(P(box(back, a1, o0 + .3, o1 - .3), 0, 2.4))
        a = a0 + .3
        while a < back - 3:
            for o in (o0 + .3, o1 - .3):
                p.append(P(box(a - .25, a + .25, o - .25, o + .25), 0, 2.4))
            a += 6

    hall(-3, 26.5, 24, 35.7, 8.6, 10)            # south hall
    hall(-3, 26.5, -8, 3.4, 8.6, 10)             # middle hall
    hall(-3, 8.5, -19, -9.7, 7.3, 5)             # small pavilion
    p.append(P(box(0, 8.5, -9.7, -8), 2.4, 7.3))
    p.append(P(box(7.5, 28.5, 3.4, 23.4), 0, 9.8))                 # tall hall
    p.append(P(box(-3, 7.5, 3.4, 24), 2.4, 2.9))                   # deck
    p.append(P(box(-2.9, -2.4, 11.2, 11.7), 0, 2.4))
    slope(box(-9, -3, 12, 19), 0, 2.9, 2.8, b + 180)               # broad steps
    p.append(P(box(15.5, 26, -22, -8), 0, 7.3))                    # link
    p.append(P(box(-13, 27, -34, -22), 2.4, 8.6))                  # north hall
    p.append(P(box(3, 27, -33.7, -22.3), 0, 2.4))
    for a in (-7, -2):
        for o in (-33.7, -22.3):
            p.append(P(box(a - .25, a + .25, o - .25, o + .25), 0, 2.4))
    slope(box(-2, 9, -29.5, -26.7), 8.6, 9.8, 1.2, b + 90, 'gabled')     # its roof light
    p.append(P(box(-36, -13, -33.4, -21), 0, 2.9))                 # lower pavilion
    p.append(P(box(-36, -13, -33.7, -33.4), 0, 5.0))               # its north wall
    slope(box(-19, -13, -30, -25), 2.9, 8.2, 5.2, b + 180)         # glazed stair

    o = s.ring([(-36, -33.7), (-13, -33.7), (-13, -34), (27, -34), (27, -22), (26, -22), (26, -8), (26.5, -8), (26.5, 3.4), (28.5, 3.4), (28.5, 23.4),
                (26.5, 23.4), (26.5, 35.7), (-3, 35.7), (-3, 19), (-9, 19), (-9, 12), (-3, 12), (-3, -8), (0, -8), (0, -9.7), (-3, -9.7), (-3, -19),
                (8.5, -19), (8.5, -8), (15.5, -8), (15.5, -22), (-13, -22), (-13, -21), (-36, -21)])
    g = ['...........',
         '......####.',
         '###.#######',
         '#.#.#..#..#',
         '#.###..#..#',
         '#.#.#..#..#',
         '###########',
         '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 95, 'g': g}

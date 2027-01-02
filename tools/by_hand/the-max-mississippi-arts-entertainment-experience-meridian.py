"""Mississippi Arts + Entertainment Experience (The MAX), 2155 Front Street, Meridian, Mississippi.

Opened in 2018, by LPK Architects (the architects' project page). One great flat roof over everything: it runs out over
the entrance side as a canopy and over the courtyard behind, and folds down as a metal-clad wall on the side of the road
bridge, clear of the brick below. Under it stand a brick block and a tall glazed porch at the entrance, a curved low wall
with water, and two lower brick wings that reach out on either side of the courtyard. A glazed drum with a tilted disc
for a roof, over the round hall of fame, rises through the roof.

No laser survey shows the finished building (the open one is of 2013). Heights were solved from photographs, above the
pavement at the entrance. Roof: 13.6 m, the middle of 13.0 from three aerial pictures, scaled by how far this roof and
the neighbour's surveyed 12.3 m roof lean and cast shadow in each, and 14.2 from a raised photograph of the entrance
corner. From that photograph: soffit 12.0, underside of the metal wall 3.2, glazed porch 9, water wall 5, wing on the
street 7; from the aerials: wing on the railway side 7.5; the disc 16 at its low edge, 20 at its high one. All to about
half a metre. Plan from the same aerials, corrected for lean; OpenStreetMap's outline is traced from a leaning roof and
lies about 5 m too far north-east. Estimated: where the glass walls of the hall stand under the roof, the two columns in
the courtyard, and the underside of the metal wall on the railway side.

`along` runs south-west (bearing 233.8) with the entrance front, `out` runs north-west towards the street.
"""


def draw(h):
    s = h.site(233.8, 32.3627, -88.6983)
    P = []

    def box(a0, a1, o0, o1, lo, hi):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi))

    L, R, B, F, H, S = -40.8, 23.6, -20.8, 32.5, 13.6, 12.0     # the roof's four sides, its top, its underside
    # the roof, the wall it folds into, the closed upper floor along the railway
    box(L, R, B, F, S, H)
    box(22.4, R, B, F, 3.2, S)
    box(L, 22.4, B, -4.4, 7.5, S)
    box(18.0, 22.4, B, 26.0, 3.2, S)
    # below it: the main block, the brick block at the entrance, the glazed porch
    box(-25.0, 20.8, B + 1.2, 19.0, 0, S)
    box(12.0, 20.5, 19.0, 22.0, 0, S)
    box(14.3, 20.5, 22.0, 30.2, 0, S)
    box(6.3, 12.0, 19.0, 30.3, 0, 9.0)
    # the two wings
    box(-62.4, -25.0, -12.1, 1.4, 0, 7.5)
    box(-50.4, -8.5, 22.6, 33.0, 0, 7.0)
    box(-25.0, -8.5, 19.0, 22.6, 0, 7.0)
    # the low part with the curved water wall
    P.append(h.part(s.ring([(-8.5, 32.0), (-6.5, 31.8), (-4.2, 30.9), (-1.8, 29.9), (.6, 29.1), (3.2, 28.6), (6.3, 28.5), (6.3, 19.0), (-8.5, 19.0)]),
                    0, 5.0))
    # the columns in the courtyard
    for o in (3.2, 20.8):
        P.append(h.part(s.circle(-38.0, o, .6, 16), 0, S))
    # the drum and its tilted disc, in slices so that the disc stays thin
    c, r, n = (-10.7, 10.0), 7.1, 10

    def z(a):
        return 19.9 - (a - c[0] + r) * (3.9 / (2 * r))

    def slices(rad, m):
        for i in range(m):
            a0, a1 = -rad + 2 * rad * i / m, -rad + 2 * rad * (i + 1) / m
            t = [a0 + (a1 - a0) * j / 4 for j in range(5)]
            w = [max(.05, rad * rad - q * q) ** .5 for q in t]
            yield c[0] + a0, c[0] + a1, [(c[0] + q, c[1] - v) for q, v in zip(t, w)] + [(c[0] + q, c[1] + v) for q, v in reversed(list(zip(t, w)))]

    for a0, a1, ring in slices(6.2, 6):
        P.append(h.part(s.ring(ring), H, round(z(a1) - .5, 2)))
    for a0, a1, ring in slices(r, n):
        q = s.slope(((a1, 0), (a1, 1)), ((a0, 0), (a0, 1)), round(z(a1), 2), round(z(a0), 2))
        q[0], q[1] = [s.ring(ring)], round(z(a1) - .5, 2)
        P.append(q)

    o = [s.ring([(L, B), (R, B), (R, F), (L, F), (L, 33.0), (-50.4, 33.0), (-50.4, 22.6), (L, 22.6), (L, 1.4), (-62.4, 1.4), (-62.4, -12.1),
                 (L, -12.1)])]
    return {'o': o, 'p': P, 'v': 115,
            'g': ['...####....', '....####...', '.....##....', '###########', '###########', '....#...#.#', '###.#.##..#', '#####.##..#',
                  '#####.##...', '#####.##...']}

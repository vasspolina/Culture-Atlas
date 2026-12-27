"""Taiz National Museum: the Imam Palace (Al-Urdhi), a brick tower house on a stone base with white plaster bands, a wooden
bay on each main face and a higher stair block at its south-east corner.

Only the Imam Palace is drawn. The Al-Badr Palace of the same museum, about 30 m to the north, had lost part of its rooms
and floors in the photographs seen (ALIPH, whose grant is for rebuilding it), so it is left out, as are the one-storey
rooms round the yards.

Sources: Esri World Imagery, several dates (the plan: 15.2 x 13.4 m, the stair block 7.2 m wide standing 5.8 m out on the
south); one photograph from the north-east after the repairs of 2019 (World Monuments Fund, in The Art Newspaper).

Measured: the plan, within about a metre. Scaled from the photograph with the plan's two sides: 16 m to the top of the
parapet, the bands at 3.6, 7.0 and 11.0 m, the bays' places. Estimated: the stair block's 17.7 m, and the south and west
sides, seen only from above.

`along` runs 76.5 degrees, along the north face from west to east; `out` runs 166.5 degrees. Origin: the north-west corner.
"""


def draw(h):
    s = h.site(76.5, 13.573396, 44.023863)
    part, box = h.part, s.box
    W, D, H = 15.2, 13.4, 16.0
    t0, t1, u0, u1 = 8.0, 15.2, 10.2, 19.2          # the stair block
    p = [
        part(box(-.15, W + .15, -.15, D + .15), 0, 3.6),
        part(box(0, W, 0, D), 3.6, 14.7),
        part(box(t0, t1, u0, u1), 0, 17.0),
    ]
    for z in (3.6, 7.0, 11.0):                      # the white bands under each row of windows
        p.append(part(box(-.12, W + .12, -.12, D + .12), z, z + .5))
    for z in (5.4, 8.9, 12.9):                      # the thin shelters over the windows
        p.append(part(box(-.4, W + .4, -.4, D - 2), z, z + .12))
    # parapets round the main roof and the stair block
    for a0, a1, o0, o1 in ((0, W, 0, .35), (0, .35, 0, D), (W - .35, W, 0, u0), (0, t0, D - .35, D)):
        p.append(part(box(a0, a1, o0, o1), 14.7, H))
    for a0, a1, o0, o1 in ((t0, t1, u0, u0 + .35), (t0, t1, u1 - .35, u1), (t0, t0 + .35, u0, u1), (t1 - .35, t1, u0, u1)):
        p.append(part(box(a0, a1, o0, o1), 17.0, 17.7))
    # the wooden bays: brackets, box, little roof
    n = W - 7.2
    for a0, a1, o0, o1 in ((n - 1.1, n + 1.1, -1.2, 0), (W, W + 1.2, 7.1, 9.3)):
        p.append(part(box(a0, a1, o0, o1), 11.0, 13.2))
        g = .25
        p.append(part(box(a0 - g * (o0 < 0), a1 + g, o0 - g, o1 + g * (o0 > 0)), 13.2, 13.5))
        if o0 < 0:
            p.append(part(box(a0 + .3, a1 - .3, -.6, 0), 10.2, 11.0))
        else:
            p.append(part(box(W, W + .6, o0 + .3, o1 - .3), 10.2, 11.0))
    return {
        'o': [s.ring([(0, 0), (W, 0), (W, u1), (t0, u1), (t0, D), (0, D)])],
        'p': p,
        'v': 211,
        'g': ['##.........',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.###.#.#',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '###########',
              '####...####',
              '####...####'],
    }

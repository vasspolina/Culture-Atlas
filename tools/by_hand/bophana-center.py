"""Bophana Audiovisual Resource Center, 64 Street 200, Phnom Penh: a white modernist house of the 1960s, restored in 2006.

Three storeys between its neighbours, with deep balconies behind thin white posts on the street, a plain band above
them and an open concrete grid over the roof terrace. A narrow light well runs in from the back.

Measured: the footprint, 17 by 23 m (OpenStreetMap, way 1267855430), and the place of the light well and of the white
roof on the terrace (Esri satellite images of several years). Estimated: the heights, from one photograph of the
street front (Wikimedia Commons), scaled on the spacing of its posts, at 3.6 m a floor. Trees hide the ground floor
and the west end of the front in it, so both are drawn like the rest. The back was seen only from above.

`along` runs with the street, roughly east; `out` runs south, away from it, both from the record's pin.
"""

def draw(h):
    s = h.site(81)
    W, E, N, S = -11.2, 6.1, -2.4, 20.2
    F = 3.6
    p = [
        h.part(s.box(W, E, N + 1.6, 7), 0, 3 * F),               # the front range, behind the balconies
        h.part(s.box(W, -4.2, 7, S), 0, 3 * F),                  # the two arms beside the light well
        h.part(s.box(-1, E, 7, S), 0, 3 * F),
        h.part(s.box(-4.2, -1, S - 1, S), 0, 3 * F),
        h.part(s.box(W, W + .3, N, N + 1.6), 0, 3 * F),          # the ends of the balconies
        h.part(s.box(E - .3, E, N, N + 1.6), 0, 3 * F),
        h.part(s.box(W, E, N, N + 1.6), 3 * F - .2, 3 * F + 1.3),    # the band over them
        h.part(s.box(W, W + .2, N + 1.6, S), 3 * F, 3 * F + .9),
        h.part(s.box(E - .2, E, N + 1.6, S), 3 * F, 3 * F + .9),
        h.part(s.box(W, E, S - .2, S), 3 * F, 3 * F + .9),
    ]
    for f in (1, 2):                                             # balcony floors with their fronts
        p.append(h.part(s.box(W, E, N + .1, N + 1.6), f * F - .2, f * F + .1))
        p.append(h.part(s.box(W, E, N + .1, N + .25), f * F + .1, f * F + .7))
    for i in range(1, 12):                                       # the thin posts
        a = W + (E - W) * i / 12
        p.append(h.part(s.box(a - .08, a + .08, N, N + .2), 0, 3 * F))
    # the open grid over the terrace
    z = 3 * F + 3.4
    for i in range(5):
        a = W + .2 + (E - W - .4) * i / 4
        p.append(h.part(s.box(a - .12, a + .12, N + .3, N + .55), 3 * F + 1.3, z))
        p.append(h.part(s.box(a - .12, a + .12, N + 4.2, N + 4.45), 3 * F, z))
    for i in range(4):
        c = N + .3 + 1.35 * i
        p.append(h.part(s.box(W, E, c, c + .15), z, z + .3))
    for i in range(13):
        a = W + (E - W - .15) * i / 12
        p.append(h.part(s.box(a, a + .15, N + .3, N + 4.5), z, z + .3))
    # the white roof on the terrace
    p.append(h.part(s.box(W + .8, -2.4, N + 4.8, 9), 3 * F + 2.9, 3 * F + 3.1))
    for a in (W + 1, -2.6):
        for c in (N + 5, 8.8):
            p.append(h.part(s.box(a - .1, a + .1, c - .1, c + .1), 3 * F, 3 * F + 2.9))
    return {'o': [s.box(W, E, N, S)], 'p': p, 'v': 171, 'g': [
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}

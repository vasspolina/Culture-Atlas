"""Prilep Icon Gallery: the first girls' school of the town, a long white building of one storey beside the Old Church, under a
hipped tile roof, with an arched porch in the middle of the front and a small tiled canopy over a second door.

Dates differ: the museum's page gives 1881/82, a local paper 1894; it has been the icon gallery since 2002 (museum's page).
Measured: the outline from OpenStreetMap (way 816604528, 34.1 by 7.7 m), checked on Esri's aerial.
Solved from three photographs together with that plan (two of today, one old, all from the south-west): the place of the porch, the
eaves 4.6 m and the ridge 6.7 m above the garden at the foot of the wall. The old picture shows the wall about 1.7 m taller at that
end, before the garden was filled up against it.
Estimated: how far the porch stands out (2 m), its roof, the canopy's depth. The back is known from above only.
`along` runs from the south-west end to the north-east end, `out` to the garden, south-south-east.
"""


def draw(h):
    s = h.site(62.5, 41.343918, 21.558675)
    part = h.part
    A, B, W = 17.05, 3.85, 4.6
    p = [part(s.box(-A, A, -B, B), 0, W), part(s.box(-A - 0.4, A + 0.4, -B - 0.4, B + 0.4), W, 6.7, 2.0, 'hipped')]
    # The porch: a flat lintel on four piers, two at the front corners and two between, under its own small roof.
    a0, a1, f = -2.1, 3.1, B + 2.0
    p.append(part(s.box(a0, a1, B, f), 3.4, W))
    for a in (a0, a0 + 1.6, a1 - 2.0, a1 - 0.4):
        p.append(part(s.box(a, a + 0.4, f - 0.4, f), 0, 3.4))
    g = part(s.box(a0 - 0.3, a1 + 0.3, 1.0, f + 0.3), W, 5.8, 1.1, 'hipped')
    p.append(g)
    # The canopy over the second door.
    c = part(s.box(-12.8, -10.4, B, B + 1.5), 2.9, 3.9, 0.8, 'gabled')
    c[5] = 62.5
    p.append(c)
    for a in (-12.6, -10.75):
        p.append(part(s.box(a, a + 0.15, B + 1.2, B + 1.35), 0, 2.9))
    ring = s.ring([(-A, -B), (A, -B), (A, B), (a1, B), (a1, f), (a0, f), (a0, B), (-A, B)])
    mark = ['.#########.',
            '###########',
            '....###....',
            '...#####...',
            '###########',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    # From the south, over the garden: the front and the south-west end, as in the photographs.
    return {'o': [ring], 'p': p, 'v': 10, 'g': mark}

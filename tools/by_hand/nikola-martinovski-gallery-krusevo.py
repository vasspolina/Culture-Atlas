"""Nikola Martinoski Memorial House, Krusevo: a town house of three storeys, stone below and white timber-framed above.

The two upper storeys step out over the stone base. In the middle of the front the wall falls back behind open balconies on both
floors, with the door below, and a gable rises over them from the hipped roof of stone slabs.

Measured: the house and its direction from OpenStreetMap (way 217467174, 15.7 by 11.7 m), checked on Esri's aerial, where the roof is
about 14.5 m long and lies 1 m further east: the walls are drawn 14.8 m long, between the two.
Solved from three photographs together with that length (the front from the garden below, the front close up, the front and west side):
stone base 3.6 m, second floor 6.6 m, eaves 9.7 m, gable 10.9 m; the entrance door then comes out 2.3 m high.
Estimated: the ridge of the main roof (11.7 m, hidden from the street), the depth of the balconies, the plain back.
`along` runs from the west end of the front to the east end, `out` to the garden, south-south-west.
"""


def draw(h):
    s = h.site(110, 41.368938, 21.252325)
    part = h.part
    A, B, M, J = 7.4, 5.8, 2.4, 0.3
    z1, z2, z3 = 3.6, 6.6, 9.7
    f0, f1, f2 = B - 2 * J, B - J, B
    p = [part(s.ring([(-A, -B), (A, -B), (A, f0), (M, f0), (M, f0 - 0.9), (-M, f0 - 0.9), (-M, f0), (-A, f0)]), 0, z1)]
    for w, f, a, b in ((-A, f1, z1, z2), (-A - 0.3, f2, z2, z3)):
        p.append(part(s.ring([(w, -B), (A, -B), (A, f), (M, f), (M, f - 1.6), (-M, f - 1.6), (-M, f), (w, f)]), a, b))
        p.append(part(s.box(-M, M, f - 1.6, f + 0.3), a, a + 0.3))     # the balcony floor
    e = 0.7
    p.append(part(s.box(-A - 0.3 - e, A + e, -B - e, B + e), z3, z3 + 2.0, 1.85, 'hipped'))
    g = part(s.box(-M - 0.6, M + 0.6, 0.5, B + e), z3, z3 + 1.2, 1.2, 'gabled')
    g[5] = 110
    p.append(g)
    ring = s.ring([(-A, -B), (A, -B), (A, f0), (-A, f0)])
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########',
            '#####.#####',
            '#####.#####']
    # From the south, over the garden, a little from the west.
    return {'o': [ring], 'p': p, 'v': 35, 'g': mark}

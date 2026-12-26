"""Von der Heydt-Museum, Wuppertal: the old town hall of Elberfeld (planned by Johann Peter Cremer in 1827, built 1829 to
1842), a three-storey block of round arches between Turmhof, Wall and Schwanenstrasse.

Measured: plan from OpenStreetMap; heights from the 1 m surface model of North Rhine-Westphalia (Geobasis NRW), above the
street at the south-west corner (143 m above sea level): eaves about 19 m, ridge 22 m all round, five rows of roof lights
over the middle 21 m. Estimated from photographs on the museum's site and the Bergisches Land nature park's: the depth of
the cornice, the balcony over the entrance and its steps. Left out: the glass canopy of the bus stop along the west side.
`along` runs east, `out` south to Turmhof, where the entrance is; the origin is the pin.
"""


def draw(h):
    s = h.site(90, 51.2574373, 7.1466389)
    p = []

    def r(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))
    plan = [(-21.8, -15.9), (-22.3, 15.9), (-23.4, 15.9), (-22.0, 35.5), (1.2, 32.5), (25.8, 29.1), (19.8, -17.0), (17.0, -19.3), (0.9, -17.6)]
    out = [(-22.5, -16.6), (-24.1, 15.6), (-22.7, 36.3), (1.3, 33.2), (26.6, 29.7), (20.4, -17.4), (17.2, -20.0), (0.9, -18.3)]
    r(plan, 0, 18.4)
    # The lines between the storeys, thin and barely proud of the wall, and the deep cornice.
    mid = [(-22.1, -16.2), (-23.7, 15.7), (-22.3, 35.8), (1.2, 32.8), (26.1, 29.4), (20.1, -17.2), (17.1, -19.6), (0.9, -17.9)]
    r(mid, 6.3, 6.8)
    r(mid, 12.8, 13.3)
    r(out, 18.4, 19.2)
    # Four roofs round the block.
    r([(-21.8, -15.9), (-9.8, -16.8), (-10.6, 33.9), (-22.0, 35.3)], 19.2, 22.2, 3, 'gabled')
    r([(-22.0, 35.3), (25.6, 29.0), (24.1, 17.3), (-23.0, 23.6)], 19.2, 22.2, 3, 'gabled')
    r([(25.6, 29.0), (19.7, -17.0), (8.4, -15.5), (14.0, 30.5)], 19.2, 22.2, 3, 'gabled')
    r([(-21.7, -15.8), (17.0, -19.1), (19.6, -17), (20.6, -8.2), (-21.7, -4.6)], 19.2, 22.0, 2.8, 'gabled')
    # The rows of roof lights over the halls in the middle, the glass pavilion on the roof terrace, the plant room.
    for i in range(5):
        o, a = -1.0 + 4.15 * i, -7.8 + .5 * i
        r([(a, o + 1.3), (a + 18.2, o - 1.1), (a + 18.7, o + 2.4), (a + .3, o + 4.8)], 19.2, 21.3, 1.9, 'gabled')
    p.append(h.part(s.circle(-6.8, -5.2, 4.1, 8), 19.2, 21.8, 1.6, 'pyramidal'))
    r([(-12.8, 18.5), (-8.8, 18.1), (-8.3, 22.6), (-12.3, 23.1)], 19.2, 22.4)
    # The entrance on Turmhof: steps, and the long balcony on brackets.
    r([(-6.0, 33.4), (9.6, 31.4), (9.95, 34.1), (-5.65, 36.1)], 0, 0.9)
    r([(-4.6, 33.2), (8.4, 31.5), (8.65, 33.4), (-4.35, 35.1)], 6.2, 6.8)
    r([(-4.4, 34.8), (8.6, 33.1), (8.65, 33.4), (-4.35, 35.1)], 6.8, 7.9)
    # Its mark: the front with its three rows of arches, wide below and narrow above, under the cornice.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#']
    # Seen over the corner of Wall and Turmhof.
    return {'o': [s.ring(plan)], 'p': p, 'v': 30, 'g': mark}

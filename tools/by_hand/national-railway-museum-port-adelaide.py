"""National Railway Museum, Port Adelaide, on the ground of the former Port Dock station.

The main shed is three long roofs side by side behind one wide front gable with a raised monitor on its ridge; east of
it is the station's goods shed of 1878, south of it the narrower shed of the big exhibits, set at a slight angle, and
the workshop on Lipson Street. The small hipped house by the street is the shop and the entrance.

Measured: all outlines from OpenStreetMap, checked on a satellite picture; the ridges and the monitor from that picture;
which building is which from the museum site map of 2021 on Wikimedia Commons.
Estimated: every height. The engines and carriages seen under the roofs (about 4 m) and the photograph of the front gable
give the scale: eaves about 5 m, ridges about 8 to 9 m. Rolling stock and the station platform are left out.

`along` runs down the sheds, from the entrance end to the south-south-east; `out` runs towards Lipson Street.
"""


def draw(h):
    s = h.site(149, -34.8459, 138.5088)
    p = []

    def gable(a0, a1, o0, o1, eave, top, shape='gabled', across=0):
        q = h.part(s.box(a0, a1, o0, o1), 0, top, round(top - eave, 2), shape)
        q[6] = across
        p.append(q)

    def lean(ring, low, high, down, base=0):
        q = h.part(s.ring(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = down % 360
        p.append(q)

    # main shed: the wide front gable, its monitor, three long roofs
    F = -72.4
    lean([(-85.9, -15.5), (F, -15.5), (F, 1.5), (-85.9, 1.5)], 3.0, 8.8, 149 - 90)
    lean([(-85.9, 1.5), (F, 1.5), (F, 17.3), (-85.9, 17.3)], 3.0, 8.8, 149 + 90)
    p.append(h.part(s.box(-82.0, -53.5, 0.3, 3.2), 7.6, 10.0, 0.6, 'gabled'))
    gable(-77.7, 8.0, -23.8, -6.8, 5.0, 8.4)
    gable(F, 8.0, -6.8, 10.0, 5.0, 8.4)
    gable(F, 8.0, 10.0, 27.1, 5.0, 8.4)
    lean([(-65.6, 27.1), (-49.3, 27.1), (-49.3, 34.1), (-65.6, 34.1)], 2.6, 5.0, 149 + 90)
    # goods shed, and the lower length at its north end
    gable(-14.3, 107.2, -40.7, -24.0, 5.2, 9.0)
    lean([(-34.8, -41.5), (-14.3, -41.5), (-14.3, -34.1), (-34.8, -34.1)], 3.4, 4.6, 149 - 90)
    # the shed of the big exhibits
    ring = [(63.0, -3.1), (134.6, -10.0), (136.0, 4.2), (64.1, 10.8)]
    p.append(h.part(s.ring(ring), 0, 8.0, 3.0, 'gabled'))
    lean([(86.3, -12.4), (134.1, -16.8), (134.7, -10.0), (86.9, -5.4)], 3.6, 5.0, 149 - 90 - 5)
    # the open roof beside it, on posts
    p.append(h.part(s.ring([(56.0, -9.8), (86.3, -12.4), (86.7, -8.4), (56.4, -5.6)]), 3.6, 4.0))
    for f in (0.02, 0.34, 0.66, 0.98):
        for o in (-9.4, -6.2):
            a = 56.3 + 30 * f
            p.append(h.part(s.box(a - .2, a + .2, o - 2.6 * f - .2, o - 2.6 * f + .2), 0, 3.6))
    # workshop
    gable(25.3, 40.9, 23.5, 56.7, 4.6, 7.2)
    # the shop and entrance house, and the small platform building by the front gable
    p.append(h.part(s.box(-97.5, -89.0, 36.6, 49.0), 0, 5.0, 2.0, 'hipped'))
    gable(-90.0, -87.0, -13.2, -5.0, 2.8, 4.2)

    o = [s.ring([(-85.9, -15.5), (-77.7, -15.5), (-77.7, -23.8), (8, -23.8), (8, 27.1), (-49.3, 27.1), (-49.3, 34.1),
                 (-65.6, 34.1), (-65.6, 27.1), (-72.4, 27.1), (-72.4, 17.3), (-85.9, 17.3)]),
         s.box(-14.3, 107.2, -40.7, -24.0), s.ring(ring), s.box(25.3, 40.9, 23.5, 56.7), s.box(-97.5, -89.0, 36.6, 49.0)]
    g = ['....###....',
         '....#.#....',
         '...##.##...',
         '..##...##..',
         '.##.....##.',
         '##.......##',
         '#..##.##..#',
         '#..##.##..#',
         '#..##.##..#']
    return {'o': o, 'p': p, 'v': 105, 'g': g}

"""Ca' Pesaro, Venice: the Pesaro family's palace on the Grand Canal, now the gallery of modern art, with the Museum of Oriental Art on its top floor.
A deep block with a stone front of three storeys and two water gates, a long wing down the side canal, and a court behind closed by a lower range and
a terrace.

Measured: the plan, from the Veneto region's building outlines (1:5,000), which fit its 2024 aerial; ridges, the raised roof lights, the terrace and the
court from the same aerial.
Scaled from two photographs taken nearly square to the canal front, by its mapped 28.3 m, counted from the water: cornice 24.5, balcony 8.7,
water gates 6.3. The two agree to 0.1 m between balcony and cornice. No surveyed height is open for Venice; good to about 1 m.
Estimated: the rear range's eaves (17, from a photograph of the court by the balcony's level), the ridges (29.3, 27 and 19), the depth of the water gates.
Left out: dormers and chimneys, the small stair tower and roof turret by the court, the well-head, balustrades, columns and carving.

Frame: `along` runs with the canal front (bearing 125), `out` away from the canal (215). Heights are above the canal.
"""


def draw(h):
    s = h.site(125, 45.441, 12.3315)
    b, r, part = s.box, s.ring, h.part
    E = 24.5

    def f(a, d=0):                                      # a point on the canal front, d metres behind it
        return (a, -31.1 + (a + 8.4) * .0816 + d)

    def lean(ring, low, high, falls):
        q = part(ring, low, high, high - low, 'skillion')
        q[5] = falls
        return q
    gates = [f(-8.4), f(1.5), f(1.5, 3), f(3.7, 3), f(3.7), f(7.6), f(7.6, 3), f(9.8, 3), f(9.8), f(19.8), (19.1, -17.9), (-8.7, -20.3)]
    ps = [
        part(r(gates), 0, 6.3),                                                 # main block in three lengths, the first over its two water gates
        part(r([f(-8.4), f(19.8), (19.1, -17.9), (-8.7, -20.3)]), 6.3, E),
        part(r([(-8.7, -20.3), (19.1, -17.9), (17.5, -2.2), (-10.1, -4.6)]), 0, E),
        part(r([(-10.1, -4.6), (17.5, -2.2), (17.6, 3.4), (18, 12.1), (-10.9, 9.7)]), 0, E),
        part(r([f(-9.2, -.8), f(20.6, -.8), f(20.6, .6), f(-9.2, .6)]), 8, 8.7),        # balcony
        part(r([f(-9.1, -.7), f(20.5, -.7), f(20.5, .6), f(-9.1, .6)]), 23.8, E),            # cornice
        part(r([f(-8.8, -.4), f(20.2, -.4), (18, 11.8), (-11.2, 9.6)]), E, 29.3, 29.3 - E, 'hipped'),
        part(b(-3, 7.6, -16.6, -12.6), 28, 29.8, .5, 'gabled'),                 # raised roof light across the ridge
        part(r([(9.3, 11.5), (18, 12.1), (18.9, 32.4), (8.3, 33), (8.2, 26.8)]), 0, E),                 # wing on the side canal
        lean(r([(11.6, 11.7), (18.6, 12.1), (19.5, 32.4), (11.6, 32.8)]), E, 27, 125),
        lean(r([(9.2, 11.5), (11.6, 11.7), (11.6, 32.8), (8.1, 33)]), E, 27, 305),
        part(r([(-10.3, 23.4), (-6.8, 23.6), (-6.7, 25.5), (8.2, 26.8), (8.3, 33), (2.2, 32.6), (2, 35.2), (-11.1, 34.7)]), 0, 17),       # rear range
        part(r([(-10.7, 25.4), (8.2, 26.8), (8.3, 32.8), (-11.1, 34.7)]), 17, 19, 2, 'hipped'),
        part(r([(-7.3, 10), (-5.8, 10.1), (-6.8, 23.6), (-10.3, 23.4), (-8.2, 19.7)]), 0, 8.7),         # terrace beside the court
    ]
    o = [r([f(-8.4), f(19.8), (19.1, -17.9), (17.5, -2.2), (17.6, 3.4), (18.9, 32.4), (8.3, 33), (2.2, 32.6), (2, 35.2), (-11.1, 34.7),
            (-10.3, 23.4), (-8.2, 19.7), (-7.3, 10.2), (-10.9, 9.7), (-10.8, 6.8), (-8.5, -24.1)]),
         r([(-6.7, 25.5), (8.2, 26.8), (9.3, 11.5), (-5.8, 10.3)])]
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####.#.####',
            '####.#.####']
    return {'o': o, 'p': ps, 'v': 245, 'g': mark}

"""Weserburg Museum für moderne Kunst, Teerhof 20, Bremen: four brick warehouses side by side on the tip of the Teerhof island, their gables to the
Weser, and a lower head building at the street end with a gateway tower and a small court behind it. Built in 1897 as the Hagensburg (Johann Rippe),
rebuilt by 1949 after the war, a museum since 1991 (weserburg.de). The whole house is drawn; the GAK gallery inside is the museum's own subtenant.

Measured: plan, ridges, valleys and eaves from the open building model of Germany (LoD2), whose heights start at the foot of the quay wall; no open
surface model of Bremen could be read to check them.
Worked out from photographs: street level at the gateway, 7.0 m above that foot (from the known eaves and tower heights in a view of the front), and
the gateway, 3.4 m high.
Left out: the quay wall below street level, windows, skylights, the white grid on two of the warehouses, the small steps on top of two gables.
The Teerhof lies about 2 m lower at the far end; the walls there are drawn from the street level at the gateway.

`along` runs down the island from the gateway (bearing 125), `out` runs away from the Weser.
"""


def draw(h):
    B, G = 125, 7.0
    s = h.site(B, 53.07667, 8.79862)
    P = []

    def wall(ring, base, top):
        P.append(h.part(s.ring(ring), base, round(top - G, 2)))

    def slope(ring, low, high, falls):
        q = h.part(s.ring(ring), round(low - G, 2), round(high - G, 2), round(high - low, 2), 'skillion')
        q[5] = round((B + falls) % 360, 1)
        P.append(q)

    # Lines across the island, from the Weser side to the far side: walls and valleys (w), ridges (r).
    w = [((8.9, -14.7), (4.3, 8.8)), ((21.4, -14.6), (15.8, 15.8)), ((34.4, -14.4), (28.2, 19)), ((46.7, -14.2), (39.3, 22.1)), ((60.2, -13.8), (50.9, 25.2))]
    r = [((15.4, -14.7), (10.4, 12.6)), ((28, -14.5), (22.1, 17.4)), ((40.6, -14.3), (33.6, 20.5)), ((53.2, -14), (45.2, 23.7))]
    top = [29.1, 29.1, 28, 28]
    for i in range(4):
        (a, b), (c, d), (e, f) = w[i], w[i + 1], r[i]
        wall([a, c, (54.8, 10.8), d, b] if i == 3 else [a, c, d, b], 0, 21.6)
        t = 11.5 if i > 1 else 10.4
        slope([a, e, f, b], 21.6, top[i], 180 + t)
        slope([e, c, d, f], 21.6, top[i], t)
    # The two gables that face down the island.
    wall([(48.6, 9.4), (60.8, 11.9), (58.8, 19.6), (46.8, 16.6)], 0, 21.6)
    wall([(46.8, 16.6), (58.8, 19.6), (56.8, 26.9), (45.2, 23.7)], 0, 21.6)
    slope([(49.1, 13.5), (54.3, 10.5), (60.8, 11.9), (59.7, 15.9)], 21.6, 26.2, 283)
    slope([(49.1, 13.5), (59.7, 15.9), (58.8, 19.6), (52.6, 18.2)], 21.6, 26.2, 103)
    slope([(47.6, 20.9), (52.6, 18.2), (58.8, 19.6), (57.8, 23.5)], 21.6, 26.2, 284)
    slope([(47.6, 20.9), (57.8, 23.5), (56.8, 26.9), (50.8, 25.2)], 21.6, 26.2, 104)
    # Cross roofs between the ridges, the lift housings, the glazed roof beside them.
    slope([(26.1, 2.7), (31.7, .5), (36.4, 4.7)], 21.6, 27.6, 281)
    slope([(26.1, 2.7), (36.4, 4.7), (30.5, 6.9)], 21.6, 27.6, 101)
    slope([(36.4, 13), (41.2, 10.5), (45.1, 15.7)], 21.6, 26.4, 287)
    slope([(36.4, 13), (45.1, 15.7), (39.4, 17.9)], 21.6, 26.4, 107)
    wall([(40.1, -2.1), (45.2, -1.1), (44.6, 2), (39.4, 1)], 14, 29.6)
    wall([(17.4, 7.1), (21.5, 8), (20.9, 11.7), (16.7, 10.7)], 14, 29.1)
    wall([(18.3, 2.6), (22.4, 3.5), (21.5, 8), (17.4, 7.1)], 14, 26.6)
    # Head building: a wing on each side of the court, hipped to the street.
    wall([(-5.3, -16.2), (8.9, -14.7), (7.2, -5.8), (-6.3, -7)], 0, 14.7)
    slope([(-5.3, -16.2), (8.9, -14.7), (7.9, -10), (-2.2, -11)], 14.7, 19.3, 276)
    slope([(-2.2, -11), (7.9, -10), (7.2, -5.8), (-6.3, -7)], 14.7, 19.3, 96)
    slope([(-5.3, -16.2), (-2.2, -11), (-6.3, -7)], 14.7, 19.3, 186)
    wall([(-6.8, -1.4), (5.9, .1), (4.3, 8.8), (-7.6, 7)], 0, 15)
    slope([(-3.8, 2.8), (5.2, 3.7), (4.3, 8.8), (-7.6, 7)], 15, 19.3, 98)
    slope([(-6.8, -1.4), (5.9, .1), (5.2, 3.7), (-3.8, 2.8)], 15, 19.3, 276)
    slope([(-6.8, -1.4), (-3.8, 2.8), (-7.6, 7)], 15, 19.3, 187)
    # Gateway tower over the passage to the court.
    wall([(-6.4, -7), (-1.6, -6.5), (-2.1, -1), (-6.9, -1.4)], 3.4, 20.6)
    slope([(-6.4, -7), (-1.6, -6.5), (-1.9, -3.8), (-6.7, -4.2)], 20.6, 23, 275)
    slope([(-6.7, -4.2), (-1.9, -3.8), (-2.1, -1), (-6.9, -1.4)], 20.6, 23, 95)
    o = s.ring([(-5.3, -16.2), (8.9, -14.7), (60.2, -13.8), (54.8, 10.8), (60.8, 11.9), (56.8, 26.9), (45.2, 23.7), (15.8, 15.8), (4.3, 8.8), (-7.6, 7)])
    return {'o': [o], 'p': P,
            'v': 170,       # from the Weser bridge: the gables and the gateway end
            'g': ['...#..#....',
                  '..###.##.#.',
                  '.##########',
                  '.##########',
                  '.#.#.#.#.##',
                  '###########',
                  '###.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}

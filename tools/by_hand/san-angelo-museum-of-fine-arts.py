"""San Angelo Museum of Fine Arts, Texas: a stone hall under a saddle of a roof, vaulted across and dipping in the middle, with a round
stone base and a scalloped terrace on columns toward the Concho River, and a long low wing behind.

Measured: plan and heights come from the open USGS laser survey of 2018 (USGS_LPC_TX_West_Central_B9_2018), read in this frame: crown
of the roof 16.5 m at the river end, 16 m in the dip, 20.7 m at the south end; walls 11 to 15 m; terrace 8.6 m; wing 9.4 m. Heights
are above the pavement at the east door and the river plaza, which lie at one level; the ground rises about 2.5 m toward the south,
so the wing shows less of its height there than it does here. OpenStreetMap's outline is a plain rectangle about 2.5 m too far
west, without the terrace; it is not used. Estimated from photographs: the top of the stone base (4.8 m), the underside of the
terrace (7.2 m), how far the glass stands back under it, and the columns' places.

`along` runs east, `out` runs south (away from the river); zero is the record's pin of December 2026, 25 m west of the hall.
"""
import math


def draw(h):
    s = h.site(90, 31.457, -100.433)
    p = []
    add = lambda ring, base, top, roof=0, shape='': p.append(h.part(ring, base, top, roof, shape))
    W, E = 17, 35
    # the hall, in slices from the river end to the south end: (from, to, eaves, crown)
    cuts = [(-23.6, -19, 10.7, 16.5), (-19, -14.5, 10.6, 16.1), (-14.5, -10, 10.5, 16), (-10, -5.5, 10.6, 16.1), (-5.5, -1, 11, 16.6),
            (-1, 3.5, 11.6, 17.2), (3.5, 8, 12.5, 18.1), (8, 12.5, 13.6, 19.2), (12.5, 17.6, 15.2, 20.6)]
    for a, b, eave, crown in cuts:
        add(s.box(W, E, a, b), 0, crown, round(crown - eave, 1), 'round')
        p[-1][6] = 1    # the vault's crown runs north to south
    # the wing
    add(s.box(17.3, 34.8, 17.6, 53.2), 0, 9.4)
    # the river end: stone base, glass set back, terrace over both
    add(s.ring([(34.7, -41.6), (31, -40), (26, -38.3), (21.5, -35.5), (17.5, -31), (15, -26), (14.2, -21), (14, -15), (14, -3), (17, -3),
                (17, -23.6), (34.7, -23.6)]), 0, 4.8)
    add(s.ring([(34.7, -39.5), (31, -38), (26, -36.2), (22.5, -33.5), (19, -29.5), (17, -25), (17, -23.6), (34.7, -23.6)]), 4.8, 7.2)
    deck = [(34.7, -43.8), (32.4, -43.2), (30.8, -41.4), (28, -40.6), (25, -41.4), (22, -40.9), (19.8, -38.8), (18.4, -35.8), (17, -33.2),
            (14.6, -32.4), (12.9, -30.4), (12.2, -27.5), (12.4, -24.5), (13.2, -21.8), (12, -20), (11.2, -17.8), (11.2, -15.4), (12, -13),
            (10.6, -11.6), (9.7, -9.5), (9.7, -7), (10.6, -4.8), (12.4, -2.8), (14.6, -1), (17, -0.4)]
    add(s.ring(deck + [(17, -23.6), (34.7, -23.6)]), 7.2, 8.6)
    for x, y in ((13, -10.4), (13.4, -5)):
        add(s.circle(x, y, 0.45, 12), 0, 7.2)
    # the fan of steps up to the river door
    for r, z in ((6.4, 0.8), (5, 1.8), (3.6, 2.8), (2.2, 3.8)):
        ring = [(14 - r * math.sin(math.pi * i / 12), -9.5 - r * math.cos(math.pi * i / 12)) for i in range(13)]
        add(s.ring(ring), 0, z)
    # east side: the round balcony over the street door, and two low outbuildings against the wing
    add(s.ring([(35 + 3 * math.sin(math.pi * i / 12), -9.2 - 4.2 * math.cos(math.pi * i / 12)) for i in range(13)]), 3.4, 4.4)
    add(s.box(36.4, 41.6, 19, 25.6), 0, 4.9)
    add(s.box(34.8, 41.6, 31.4, 38.6), 0, 5.8)
    add(s.box(36.8, 41.6, 38.6, 44.4), 0, 5.8)
    o = s.ring(deck[:-1] + [(17, -0.4), (17, 17.6), (17.3, 17.6), (17.3, 53.2), (34.8, 53.2), (34.8, 38.6), (36.8, 38.6), (36.8, 44.4),
                            (41.6, 44.4), (41.6, 31.4), (34.8, 31.4), (34.8, 17.6), (35, 17.6), (35, -23.6), (34.7, -23.6)])
    return {'o': [o], 'p': p, 'v': 165, 'g': [
        '...###.....',
        '..#####....',
        '..######...',
        '..#########',
        '###########',
        '#.#.#.#.#..',
        '#########..',
        '#########..',
        '#########..']}

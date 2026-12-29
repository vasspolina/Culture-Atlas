"""Grohmann Museum, 1000 North Broadway, Milwaukee: a three-storey block with a roof garden and, on the corner of Broadway and
State Street, a round glass entrance tower under a tapering metal dome.

The block was built in 1924 as a car dealership and opened as the museum in 2007 (Milwaukee School of Engineering); the
conversion with the corner tower is by Uihlein-Wilson (Urban Milwaukee, 2007).

Measured, from the open laser survey of 2017 (USGS 3DEP, WI_SEWRPC_2017), above the walk at the corner (187.3 m above sea):
roof garden 14.6 m, wall top 15.3, tower cornice 15.7, foot of the open-work dome 21.3, its top 25.2, the rooftop room behind
the tower falling from 20.1 to about 17, the stair house 18.6 at the eaves and 20.2 at its point. The plan is OpenStreetMap
way 180595016 and its parts, which survey and aerial confirm to about 0.6 m. The ground east of the building is 3 m higher.
Simplified: the tapering stage of the tower is stepped; the wall top is the same all round three sides.
Left out: the bronze figures, flag, planting, pergola and mural screen on the roof, piers and windows.

`along` runs east along State Street (bearing 86.2), `out` south towards it.
"""
import math

B = 86.2


def draw(h):
    s = h.site(B, 43.043806, -87.907944)
    p = []
    add = lambda ring, top, base=0, roof=0, shape='': p.append(h.part(ring, base, top, roof, shape))
    W, E, N, S = -19.8, 18.0, -16.8, 13.2
    ca, co = -15.5, 9.5
    # the block and the top of its street walls
    add(s.ring([(W, N), (E, N), (E, S), (-11.5, S), (W, 5.5)]), 14.6)
    add(s.box(W, W + .5, N, 5.5), 15.3, 14.6)
    add(s.box(-11.5, E, S - .5, S), 15.3, 14.6)
    add(s.box(E - .5, E, -8.6, S - .5), 15.3, 14.6)
    # stair house
    add(s.box(9.6, 17.1, -17.3, -8.6), 20.2, 14.6, 1.6, 'pyramidal')
    # corner tower: glass drum, cornice, tapering stage, open-work dome
    add(s.circle(ca, co, 5.5), 15.2)
    add(s.circle(ca, co, 5.9), 15.8, 15.2)
    n = 6
    for i in range(n):
        add(s.circle(ca, co, 5.5 - 1.9 * ((i + .5) / n) ** 1.2), 15.8 + 5.5 * (i + 1) / n, 15.8 + 5.5 * i / n)
    add(s.circle(ca, co, 3.4), 25.2, 21.3, 3.9, 'dome')
    # rooftop room behind the tower, its roof falling away from it
    for a, b in [((-18.4, .3), (-13.9, .3)), ((-13.7, -1.2), (-10, .2)), ((-10, .2), (-7.6, 1.9)), ((-7.6, 1.9), (-5.9, 4.7)),
                 ((-5.9, 4.7), (-5.3, 6.9)), ((-6.9, 7.3), (-6.9, 11.9))]:
        def near(q, r=3.7):
            d = math.hypot(q[0] - ca, q[1] - co)
            return (ca + (q[0] - ca) * r / d, co + (q[1] - co) * r / d)
        ma, mo = (a[0] + b[0]) / 2 - ca, (a[1] + b[1]) / 2 - co
        low = round(20.1 - .42 * (math.hypot(ma, mo) - 3.7), 2)
        q = h.part(s.ring([a, b, near(b), near(a)]), 14.6, 20.1, round(20.1 - low, 2), 'skillion')
        # downhill, square to the outer edge
        ea, eo = b[0] - a[0], b[1] - a[1]
        da, do = (eo, -ea) if eo * ma - ea * mo > 0 else (-eo, ea)
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)
    arc = [(ca + 5.5 * math.cos(math.radians(t)), co + 5.5 * math.sin(math.radians(t))) for t in range(45, 226, 15)]
    o = [(W, N), (E, N), (E, S)] + arc
    return {'o': [s.ring(o)], 'p': p, 'v': 41, 'g': [
        '.....#.....',
        '....###....',
        '...#.#.#...',
        '...#####...',
        '..#######..',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '###########',
        '###.#.#.###']}

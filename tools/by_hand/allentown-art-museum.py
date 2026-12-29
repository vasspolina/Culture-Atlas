"""Allentown Art Museum, 31 North 5th Street, Allentown, Pennsylvania.

A former Presbyterian church of tan brick with a columned porch and pediment on the corner of Court Street, and beside it a
modern museum wing whose long glazed front follows North 5th Street. Behind the church a lower gallery block runs back
along Court Street; behind the glazed wing the roof steps down to one storey.

Sources: the 2019 laser survey of north-central Pennsylvania (USGS 3DEP): every height and wall line, above the street at
the church steps (101.7 m above sea; the street falls 1.5 m to the north end, and the ground behind lies 2 to 3 m lower).
OpenStreetMap way 440111259 has the same width and lies 1.7 m north, so the drawing is moved to it; the survey shows the
rear walls 2.5 m deeper than the map does. Esri aerial. Photographs of both street fronts after the rebuilding of the glazed
wing (museum's own site, VSBA, Lehigh Valley Live, Discover Lehigh Valley, Tourist Landmarks).
The church was built in 1901 (VSBA's project page), taken over by the museum in 1959 and enlarged by Edgar Tafel in 1975; the
glazed front is by Venturi, Scott Brown and Associates, reopened in October 2011 (Wikipedia; artfixdaily.com).
Measured: church ridge 14.7, eaves 10, pediment 12.1, side gable 12.2; glazed wing 9.1, rising by a sloping roof to 12.5;
flat roofs behind 9.9 and 5.6; Court Street block 9.9 and 5.7.
Estimated: the porch's columns, depth (3 m), opening (7.8) and steps (0.9), scaled from the photographs against the pediment.
Left out: roof machinery, wall decoration, windows.

`along` runs south with North 5th Street (bearing 160.5); `out` runs toward the street (west); the rear is negative.
"""


def draw(h):
    B, DA, DO = 160.5, -1.7, .6
    s = h.site(B, 40.6043, -75.468)
    p = []

    def ring(pts):
        return s.ring([(a + DA, o + DO) for a, o in pts])

    def rect(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(rect(a0, a1, o0, o1), base, top))

    def roof(r, eave, top, shape, turn, base=None):
        q = h.part(r, eave if base is None else base, top, round(top - eave, 2), shape)
        q[5] = (B + turn) % 360
        p.append(q)

    # one-storey galleries at the back, stair head, middle strip
    box(-23, 6.5, -25.3, -5.5, 5.6)
    box(-23, -19.7, -15, -5.5, 9.9)
    box(-23, 6.5, -5.5, 2.6, 9.9)
    # glazed wing on the street: high strip, sloping roof, flat front with a cut corner
    box(-23, 6.5, 2.6, 10.4, 12.5)
    roof(rect(-23, 6.5, 10.4, 14.6), 9.8, 12.3, 'skillion', 90, 0)
    front = [(-23.2, 18.7), (-18.4, 20.8), (6.5, 20.8)]
    p.append(h.part(ring([(6.5, 14.6), (-23.2, 14.6)] + front), 0, 9.1))
    # Court Street block behind the church
    box(6.5, 21.8, -49.3, -9.3, 5.7)
    box(10.6, 21.8, -39.5, -13.2, 9.9, 5.7)
    # church: body, front with its open porch, roof
    W, E, N, S, R, C = 6.5, 22.7, -9.3, 20.9, 14.6, 18
    P0, P1 = R - 4.4, R + 4.4
    box(W, E, N, C, 10)
    box(W, P0, C, S, 10)
    box(P1, E, C, S, 10)
    box(P0, P1, C, S + .3, 10.2, 7.8)
    box(P0, P1, C, S + 1.1, .9)
    for d in (-3.8, -1.27, 1.27, 3.8):
        p.append(h.part(s.circle(R + d + DA, S - .5 + DO, .5, 12), .9, 7.8))
    roof(ring([(W, N), (R, N), (R, 13.3), (W, S)]), 10, 14.7, 'skillion', 180)
    roof(ring([(R, N), (E, N), (E, S), (R, 13.3)]), 10, 14.7, 'skillion', 0)
    roof(ring([(W, S), (R, 13.3), (E, S)]), 10, 14.7, 'skillion', 90)
    roof(rect(P0, P1, 15.5, S + .3), 10.2, 12.1, 'gabled', 0)
    roof(rect(18.5, E + .2, 2.2, 8.4), 10.6, 12.2, 'gabled', 90, 10)
    o = [(-23, -25.3), (6.5, -25.3), (6.5, -49.3), (21.8, -49.3), (21.8, N), (E, N), (E, S), (6.5, S)] + front[::-1]
    return {'o': [ring(o)], 'p': p, 'v': 35, 'g': [
        '.......#...',
        '......###..',
        '.....#####.',
        '....#######',
        '#####.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}

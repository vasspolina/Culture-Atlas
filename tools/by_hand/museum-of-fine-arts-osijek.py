"""The Museum of Fine Arts in Osijek, Europska avenija 9: the villa of Dragutin and Adela Neumann (Josip Vancaš, 1895), a two-storey stuccoed house on a
high plinth under a hipped roof, with a projecting middle bay to the avenue, a pedimented entrance bay on its west side, and an east wing turned with
the plot that meets the next building.

Plan: the state's aerial of 2022-23 (geoportal.dgu.hr), its eaves brought back to their feet by the lean read from the visible south wall (4 m north,
1.4 m west). OpenStreetMap's outline (way 76087279) has the same shape but lies about 5 m too far north-west. Heights: no open survey reaches Osijek.
They are solved from four photographs of the front and the west side together, over the aerial's plan: eaves 10.8 m (10.2 to 11.3 one by one), ridge about
14.9, both good to about half a metre. The wing's eaves stand level with the main ones in the front photograph; its ridge (13.7 m) follows from the same
pitch, and the metal roof in the angle behind, seen only from above, is set level with the eaves: both are estimates. Left out: the chimneys,
the fence, the ornament and the new building planned beside it.

`along` runs east along the avenue front (bearing 105), `out` to the south, into the plot; both from the point given.
"""
import math

B, E, R = 105, 10.8, 14.9


def draw(h):
    s = h.site(B, 45.560435, 18.683815)
    P, box = h.part, s.box
    wing = [(1.4, .2), (12.9, -3.6), (17.8, 11.3), (6.2, 15.2)]
    back = [(.5, -2), (7.9, -2), (12.4, -3.1), (6, 6), (3.2, 5.9), (.5, 5.9)]
    p = [
        P(box(-12.3, .5, -9.6, 5.9), 0, E),
        P(box(.5, 7.9, -9.6, -1.9), 0, E),
        P(box(-6.3, 1.6, -10.6, -9.6), 0, E),               # the middle bay
        P(box(-13.6, -12.3, -4.1, .4), 0, E),               # the entrance bay
        P(s.ring([(2, .5), (12.4, -3.1), (17.3, 11.4), (6.6, 15)]), 0, E),
        P(s.ring(back), 0, E),
    ]

    def plane(ring, low, high, turn):
        """A roof slope falling towards `turn` degrees from `along` (90 = out)."""
        q = P(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = (B + turn) % 360
        p.append(q)

    m, w, e = -1.9, -5, .5                                  # the ridge and its two ends
    plane([(-12.9, -10.2), (8.5, -10.2), (e, m), (w, m)], E, R, 270)
    plane([(-12.9, -10.2), (w, m), (-12.9, 6.5)], E, R, 180)
    plane([(-12.9, 6.5), (w, m), (e, m), (1.1, m), (1.1, 6.5)], E, R, 90)
    plane([(8.5, -10.2), (8.5, m), (e, m)], E, R, 0)
    plane([(-6.9, -11.2), (2.2, -11.2), (2.2, -10.2), (-6.9, -10.2)], E, E + .5, 270)
    p.append(P(box(-14.2, -7.8, -4.7, 1), E, E + 1.4, 1.4, 'gabled'))
    # the wing: gabled at the next building, hipped to the north
    (a, b), (c, d), (g, i), (j, k) = wing
    ux, uy = (g - c) / math.hypot(g - c, i - d), (i - d) / math.hypot(g - c, i - d)
    n0, s0 = ((a + c) / 2, (b + d) / 2), ((g + j) / 2, (i + k) / 2)
    r0 = (n0[0] + ux * 5, n0[1] + uy * 5)
    t = math.degrees(math.atan2(uy, ux))
    plane([(a, b), (c, d), r0], E, 13.7, t + 180)
    plane([(c, d), (g, i), s0, r0], E, 13.7, t - 90)
    plane([(a, b), r0, s0, (j, k)], E, 13.7, t + 90)
    o = s.ring([(-12.3, -9.6), (-6.3, -9.6), (-6.3, -10.6), (1.6, -10.6), (1.6, -9.6), (7.9, -9.6), (7.9, -2), (12.4, -3.1), (17.3, 11.4),
                (6.6, 15), (3.6, 5.9), (-12.3, 5.9), (-12.3, .4), (-13.6, .4), (-13.6, -4.1), (-12.3, -4.1)])
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 170, 'g': mark}

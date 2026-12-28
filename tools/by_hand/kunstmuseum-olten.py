"""Kunstmuseum Olten, Kirchgasse 8: a plastered town house in a row, with an open pillared ground floor to the street, three storeys of
shuttered windows, a balcony along the top one, and a tiled roof with three wide dormers. A move next door, to
Kirchgasse 10, is planned; that house is not drawn.

Measured: all roof heights and the front and back edges, from swisstopo's lidar surface (2023) less its terrain model, above the paving at
the front (400.3 m above sea): eaves 12.9 m, ridge 18.7, front dormers 15.9 with ridges at 17.2, flat back dormers 15.7, stair tower
at the back 15.5, low back building 3.6. The slanting party walls follow the OpenStreetMap outline, which agrees with the aerial.
Estimated: the dormers' widths, from the aerial and photographs; the balcony's depth. Left out: chimneys, roof windows.

`along` runs east-north-east with the street front (bearing 71.7), `out` south-south-east, towards the Kirchgasse.
"""
B = 71.7


def draw(h):
    s = h.site(B, 47.35, 7.90167)
    p = []

    def left(o):
        return -11.4 + (5.6 - o) * .173

    def right(o):
        return 6.9 + (5.6 - o) * .16

    def strip(o0, o1):
        """The width of the house between two lines square to the party walls' street."""
        return [(left(o0), o0), (right(o0), o0), (right(o1), o1), (left(o1), o1)]

    def plane(ring, low, high, turn, base=None):
        """A roof slope falling towards `turn` degrees from `along` (90 = out)."""
        q = h.part(s.ring(ring), low if base is None else base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + turn) % 360, 1)
        p.append(q)

    p.append(h.part(s.ring(strip(-7.9, 5.5)), 0, 12.9))
    plane(strip(-.9, 5.5), 12.9, 18.7, 90)
    plane(strip(-7.9, -.9), 13, 18.7, 270)
    p.append(h.part(s.box(-11, 6.6, 5.5, 6.2), 9.8, 10.1))
    # front dormers with hipped roofs
    for a in (-6.7, -1.8, 3.1):
        p.append(h.part(s.box(a - 2.2, a + 2.2, 2.2, 4.8), 12.9, 15.9))
        plane([(a - 2.2, 4.8), (a + 2.2, 4.8), (a, 3)], 15.9, 17.2, 90)
        plane([(a - 2.2, 4.8), (a, 3), (a, .8), (a - 2.2, 2.2)], 15.9, 17.2, 180)
        plane([(a + 2.2, 4.8), (a, 3), (a, .8), (a + 2.2, 2.2)], 15.9, 17.2, 0)
    # back: two flat dormers, stair tower, low building
    p.append(h.part(s.box(-7.6, -4.7, -6.6, -4.6), 13, 15.7))
    p.append(h.part(s.box(-.5, 8.4, -6.3, -4.6), 13, 15.7))
    p.append(h.part(s.ring([(7.1, -11.6), (9.6, -11.2), (9, -7.6), (7.1, -7.6)]), 0, 15.5))
    low = [(-2.1, -17.4), (1.8, -17.4), (1.5, -12.8), (7.1, -11.7), (7.1, -7.9), (-2.1, -7.9)]
    p.append(h.part(s.ring(low), 0, 3.6))
    o = [(left(5.5), 5.5), (right(5.5), 5.5), (9.6, -11.2)] + [(7.1, -11.7), (1.5, -12.8), (1.8, -17.4), (-2.1, -17.4), (-2.1, -7.9), (left(-7.9), -7.9)]
    return {'o': [s.ring(o)], 'p': p, 'v': 352,
            'g': ['...........',
                  '.###.###.##',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}

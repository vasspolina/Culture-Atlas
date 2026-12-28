"""Castello di Masnago, Via Cola di Rienzo 42, Varese: a battlemented stone tower with plain two-storey ranges round a small court, the entrance arch in
the north front.

Plan and heights: Lombardy's town map, measured at the eaves: main ranges 12.1 m, link beside the tower 11.2, east range 11.1, tower 15.4 to the foot of
its battlements. Two photographs, through cameras fitted to that plan, agree for the link (11.2 and 11.1) and give the battlements' tips as 16.1 and
17.7, drawn at 16.9; they put the north front about 1 m lower than the map.
Ridge lines and hips from the aerials of 2018 and 2021, which lean opposite ways. Estimated: the slope of the roofs, so the ridges (14 to 15 m), and the
roof of the east range, simplified. Battlements are evenly spaced. Not drawn: the entrance passage, chimneys, dormers.

`along` runs east (4 degrees south of it) with the entrance front, `out` south.
"""
import math

B = 94


def draw(h):
    s = h.site(B, 45.828861, 8.802314)
    part = h.part
    p = []

    def plane(ring, low, rise, a, o):
        """A roof slope standing on `low`, falling towards (a, o)."""
        q = part(s.ring(ring), low, round(low + rise, 2), rise, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    def wall(ring, top, base=0):
        p.append(part(s.ring(ring), base, top))
    E, R = 12.1, 2.7
    # west and north ranges
    wall([(-10.2, -17.3), (4.4, -17.7), (4.5, -9.5), (2.1, -9.5), (2.2, 5), (-10.6, 5)], E)
    plane([(-11, -18.1), (5, -18.5), (5, -12.8), (-4, -11.8)], E, R, 0, -1)
    plane([(5, -12.8), (5, -8.7), (2.8, -8.7), (-4, -11.8)], E, R, 0, 1)
    plane([(-11, -18.1), (-4, -11.8), (-3.6, 8.5), (-11.5, 13.2)], E, R, -1, 0)
    plane([(-4, -11.8), (2.9, -8.7), (3, 5), (-3.6, 8.5)], E, R, 1, 0)
    # south range
    wall([(-10.7, 12.4), (-10.6, 5), (14.4, 4.3), (14.5, 6.3), (22.2, 5.1), (24.1, 12.1)], E)
    plane([(-11.5, 13.2), (24.9, 12.9), (19, 8.5), (-3.6, 8.5)], E, R, 0, 1)
    plane([(24.9, 12.9), (22.9, 4.3), (19, 8.5)], E, R, 1, -.2)
    plane([(3, 4.2), (22.9, 4.3), (19, 8.5), (-3.6, 8.5)], E, R, 0, -1)
    # link, then the tower with its wider brick head
    q = part(s.ring([(4, -16.1), (7.4, -15.9), (6.7, -9.5), (4, -9.5)]), 0, 12, .8, 'skillion')
    q[5] = B - 90
    p.append(q)
    T = [(7.5, -15.9), (14.1, -15), (13.4, -8.7), (6.8, -9.5)]
    x, y = sum(a for a, o in T) / 4, sum(o for a, o in T) / 4
    H = [(x + (a - x) * 1.13, y + (o - y) * 1.13) for a, o in T]
    wall(T, 12.9)
    wall(H, 15.4, 12.9)
    for i in range(4):
        (a0, o0), (a1, o1) = H[i], H[(i + 1) % 4]
        d = math.hypot(a1 - a0, o1 - o0)
        u, v = ((a1 - a0) / d, (o1 - o0) / d), (-(o1 - o0) / d, (a1 - a0) / d)      # v points inwards
        for j in range(6):
            m = d * j / 6
            c = [(m, 0), (m + .75, 0), (m + .75, .45), (m, .45)]
            wall([(a0 + u[0] * e + v[0] * f, o0 + u[1] * e + v[1] * f) for e, f in c], 16.9, 15.4)
    # east range
    F = 11.1
    wall([(14.1, -15), (13.4, -8.6), (13.6, 4), (14.5, 4.2), (14.5, 6.2), (21.9, 5), (27.2, 3.6), (32.8, .4), (33.9, -13.3)], F)
    plane([(14.1, -15.6), (34.7, -13.9), (25, -5), (14, -5.8)], F, 3.3, .08, -1)
    plane([(34.7, -13.9), (33.5, .8), (25, -5)], F, 3.3, 1, .1)
    plane([(33.5, .8), (27.6, 4.3), (22, 5.7), (19.5, -3), (25, -5)], F, 3.3, .3, 1)
    plane([(13, -5.8), (13, 5), (22, 5.7), (19.5, -3), (25, -5)], F, 3.3, -1, 0)
    o = [(-10.2, -17.3), (4.4, -17.7), (4.6, -16.1), (7.5, -15.9), (14.1, -15), (33.9, -13.3), (32.8, .4), (27.2, 3.6), (21.9, 5), (24.1, 12.1), (-10.7, 12.4)]
    return {'o': [s.ring(o), s.ring([(2.1, -9.5), (13.4, -8.6), (13.6, 4.3), (2.2, 5)])], 'p': p, 'v': 200,
            'g': ['#.#.#......',
                  '#####......',
                  '#####......',
                  '.###.......',
                  '.##########',
                  '.##########',
                  '.###.##.#.#',
                  '.##########',
                  '.####..##.#',
                  '.####..####']}

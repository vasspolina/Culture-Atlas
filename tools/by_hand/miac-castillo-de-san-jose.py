"""MIAC, Castillo de San Jose, Arrecife, Lanzarote: a small fort of 1776-1779, museum since 1976.

A D of thick, slightly leaning stone walls: straight towards the land, round towards the sea, a heavy parapet with gun openings and a
turret on each landward corner. Below it, on the sea side, Cesar Manrique's flat-roofed restaurant follows the rock, its front all glass.
Plan: the national cadastre's two building parts (fort, restaurant), checked on the Canary Islands' state orthophoto.
Heights: worked out from two photographs from the north-west, whose fitted cameras agree within 0.1 m: over the door sill, parapet 6.2 m,
turrets 7.9 m; restaurant roof 2.4 m under the sill. Estimated: the restaurant's storey of 2.9 m, scaled from a view over the water.
The rock falls to the sea: ground here is the restaurant's floor, so the fort's door, 5.3 m up, is in truth level with the forecourt.
Left out: the bell posts on the roof, the forecourt walls and moat, the garden on the restaurant roof.
`along` runs east, `out` runs south, from the pin the drawing was measured from.
"""


def draw(h):
    s = h.site(90, 28.970941666, -13.533244444)
    p = []
    fort = [(-15.2, -4.9), (11.6, -18.7), (13.6, -15.2), (16.3, -9.9), (17.3, -6.8), (17.4, -4.2), (16.3, .3), (13.1, 4.6), (9.8, 7.3),
            (5.9, 9.2), (1.6, 10), (-2.9, 10), (-7, 8.2), (-10.9, 3)]

    def inset(d):
        """The fort's ring drawn in by d metres."""
        r, n = [], len(fort)
        for i in range(n):
            (ax, ay), (bx, by), (cx, cy) = fort[i - 1], fort[i], fort[(i + 1) % n]
            u, w = ((ax - bx), (ay - by)), ((cx - bx), (cy - by))
            lu, lw = (u[0] ** 2 + u[1] ** 2) ** .5, (w[0] ** 2 + w[1] ** 2) ** .5
            u, w = (u[0] / lu, u[1] / lu), (w[0] / lw, w[1] / lw)
            k = d / abs(u[0] * w[1] - u[1] * w[0])
            r.append((bx + (u[0] + w[0]) * k, by + (u[1] + w[1]) * k))
        return r

    # The leaning walls in three lifts, then the roof terrace inside the parapet
    for d, base, top in ((0, 0, 4), (.25, 4, 7.4), (.5, 7.4, 10.2)):
        p.append(h.part(s.ring(inset(d)), base, top))
    a, b = inset(.3), inset(2.1)
    gap = .55
    n = len(a)

    def wall(i, t0, t1):
        j = (i + 1) % n
        at = lambda q, t: (q[i][0] + (q[j][0] - q[i][0]) * t, q[i][1] + (q[j][1] - q[i][1]) * t)
        p.append(h.part(s.ring([at(a, t0), at(a, t1), at(b, t1), at(b, t0)]), 10.2, 11.5))

    # Landward parapet with three gun openings, then the round one, open at every second corner
    for t0, t1 in ((0, .2), (.225, .47), (.495, .73), (.755, 1)):
        wall(0, t0, t1)
    for i in range(1, n):
        j = (i + 1) % n
        g = gap / ((a[j][0] - a[i][0]) ** 2 + (a[j][1] - a[i][1]) ** 2) ** .5
        wall(i, g if i in (3, 5, 7, 9, 11, 13) else 0, 1)
    # The two landward turrets
    for x, y in ((-14.7, -4.7), (11.2, -18.1)):
        p.append(h.part(s.circle(x, y, .95, 8), 9.6, 12.6))
        p.append(h.part(s.circle(x, y, 1.05, 8), 12.6, 13.3, .7, 'cone'))

    # The restaurant under its planted roof, round the foot of the fort
    low = [(16.9, -8.2), (21.7, -9.1), (24, -8.1), (24.8, -6.3), (24.6, -3.4), (26, -2), (26.9, 2), (26.7, 4.5), (25.9, 6.4), (23.6, 5.3),
           (22.4, 6.9), (21.4, 11.3), (21.7, 15.1), (20.9, 18.6), (18.7, 20.8), (15.7, 22.6), (12.1, 22.8), (8.8, 21.7), (-1.4, 25.9),
           (-2.1, 23.6), (-4.5, 23.7), (-5.5, 19.9), (-21.3, 20.1), (-22.1, 5.5), (-23.6, -7.4), (-18, -10.2), (-15.2, -4.9), (-10.9, 3),
           (-7, 8.2), (-2.9, 10), (1.6, 10), (5.9, 9.2), (9.8, 7.3), (13.1, 4.6), (16.3, .3), (17.4, -4.2), (17.3, -6.8)]
    p.append(h.part(s.ring(low), 0, 2.9))

    out = low[:26] + [(-15.2, -4.9), (11.6, -18.7), (13.6, -15.2), (16.3, -9.9)]
    # The landward wall: a turret at each corner, the parapet with its gaps, the tall door.
    mark = ['#.........#',
            '#.........#',
            '###.###.###',
            '###########',
            '###########',
            '#####.#####',
            '#####.#####',
            '###########']
    return {'o': [s.ring(out)], 'p': p, 'v': 330, 'g': mark}

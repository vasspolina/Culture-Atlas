"""Altes Kaufhaus, Rathausplatz 9, Landau in der Pfalz: the old merchants' hall that the city's company runs as its stage,
one tall block under a steep roof between two stepped gables, with a double flight of steps up to the door on the square.

Sources: Rhineland-Palatinate's LoD2 building model (DERPLP180000rWKs) for walls, eaves and ridge; the state's 20 cm
aerial for the dormers and steps; OpenStreetMap way 75712833 (name and number 9), which lies about 1 m east of the state's
model at the front; photographs in the record's folder (sources.txt) of both gables and both long sides.

Measured, metres above the square: ridge 20.1, eaves 13.3. Read from photographs against those and the 13 m width of the
front: the gables (five steps of 1.5 m a side, corner piers 15.0, top 22.6), the dormers (five a side, 15.9) and the outside
steps (landing 4.3, side landings 2.4).

Left out: the bell frame with its two figures on the front gable, the clock, the balcony, balustrades, murals and arched
frieze, and the long shop wing that leans on the west side, a separate building.

`along` runs east (bearing 85.4) along the front; `out` runs south, towards the Rathausplatz.
"""
import math


def plane(h, s, pts, f):
    """A roof plane over a piece of ground, walls down to the ground: height = f[0] * along + f[1] * out + f[2]."""
    z = [f[0] * a + f[1] * o + f[2] for a, o in pts]
    q = h.part(s.ring(pts), 0, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
    east, north = -f[0] * s.u[0] - f[1] * s.v[0], -f[0] * s.u[1] - f[1] * s.v[1]
    q[5] = round(math.degrees(math.atan2(east, north)) % 360, 1)      # the bearing it falls towards
    return q


def draw(h):
    s = h.site(85.4, 49.19893, 8.11265)
    W, E, N, S, mid = -8.65, 4.3, -16.7, 14.4, -2.17
    k = (20.1 - 13.3) / (E - mid)
    parts = [
        plane(h, s, [(W, N), (mid, N), (mid, S), (W, S)], (k, 0, 20.1 - k * mid)),
        plane(h, s, [(mid, N), (E, N), (E, S), (mid, S)], (-k, 0, 20.1 + k * mid)),
    ]
    for o0, o1 in ((S - .5, S + .1), (N - .1, N + .5)):                 # the stepped gables
        for i in range(6):
            half = 6.6 - i
            parts.append(h.part(s.box(mid - half, mid + half, o0, o1), 0, round(15 + 1.52 * i, 2)))
    for o in (9.1, 3.9, -1.3, -6.5, -11.6):                             # dormers over both eaves
        for a0, a1 in ((W, W + 3), (E - 3, E)):
            for edge in (o - .9, o + .9):
                q = s.slope([(a0, edge), (a1, edge)], [(a0, o), (a1, o)], 15.0, 15.9)
                q[1] = 13
                parts.append(q)
    parts.append(h.part(s.box(mid - 1.7, mid + 1.7, S, S + 2.1), 0, 4.3))      # the landing at the door
    for side in (-1, 1):
        def at(d, o, side=side):
            return (mid + side * d, S + o)
        for (d0, z0), (d1, z1), o0, o1 in (((5.2, 2.4), (1.7, 4.3), 0, 2.1), ((1.6, .15), (5.2, 2.4), 2.1, 4.2)):
            q = s.slope([at(d0, o0), at(d0, o1)], [at(d1, o0), at(d1, o1)], z0, z1)
            q[1] = 0
            parts.append(q)
        parts.append(h.part(s.ring([at(5.2, 0), at(7, 0), at(7, 4.2), at(5.2, 4.2)]), 0, 2.4))
    return {'o': [s.box(W, E, N, S)], 'p': parts, 'v': 335,
            'g': ['.....#.....', '....###....', '...##.##...', '..#######..', '.#########.', '###########', '###.#.#.###', '#####.#####', '###.###.###', '##.#####.##', '###########']}

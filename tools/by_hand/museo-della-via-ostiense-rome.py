"""Museo della Via Ostiense, inside Porta San Paolo, a gate of the Aurelian Walls in Rome (3rd century; battlements and windows added by Honorius in
401-403): two round-fronted towers with a wall and one arch between them, a small court behind, and an inner gate with two arches.

Measured: the plan, OpenStreetMap relation 13475201, laid over the Lazio region's aerials of 2014, 2017 and 2020.
Worked out from photographs with that plan as the scale: tower tops 20 m (good to about 1.5 m; OpenStreetMap says 19, and no measured height was found),
wall between them 13.5, its arch 3.9 wide and 4.9 high, inner gate 10 with a room rising to 12, its two arches 3.9 wide.
Estimated: the slope of the roof over the west side of the court, the number of merlons. Left out: the stubs of the city wall on both sides.

Frame: h.site(110, 41.87667, 12.48145): `along` runs east-south-east with the front, `out` faces the square (south-south-west).
"""
from math import atan2, cos, degrees, pi, radians, sin


def draw(h):
    B = 110
    s = h.site(B, 41.87667, 12.48145)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = h.part(s.ring([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + degrees(atan2(ny, nx))) % 360
        return q

    def tower(a, w, foot):
        """Round to the square, flat to the court."""
        u = lambda q, back, n=14: [(a - q, back)] + [(a + q * cos(pi - i * pi / n), 2.9 + q * sin(pi - i * pi / n)) for i in range(n + 1)] + [(a + q, back)]
        p = [r(u(w, -2.7), 0, foot), r(u(w - .35, -2.6), foot, 12.8), r(u(w - .6, -2.5), 12.8, 19.1)]
        q = w - .6
        for i in range(9):                                                                # merlons
            t0, t1 = radians(180 - i * 21.2), radians(180 - i * 21.2 - 10.5)
            p.append(r([(a + k * cos(t), 2.9 + k * sin(t)) for k, t in ((q, t0), (q, t1), (q - .6, t1), (q - .6, t0))], 19.1, 20))
        for i in range(4):
            x = a - q + i * (2 * q - 1.2) / 3
            p.append(b(x, x + 1.2, -2.5, -1.9, 19.1, 20))
        for x in (a - q, a + q - .6):
            p.append(b(x, x + .6, -.3, .9, 19.1, 20))
        return p

    p = tower(-12.3, 4.0, 8) + tower(11.5, 4.4, 6.5)
    # the wall between the towers, with its arch
    p += [b(-8.8, -2.5, -2.5, 2.6, 0, 7.7), b(1.4, 7.6, -2.1, 3, 0, 7.7), b(-2.5, 1.4, -2.4, 2.8, 4.9, 7.7),
          b(-8.8, 7.6, -2.3, 2.3, 7.7, 13.3), b(-8.8, -6.2, -2.3, 2.3, 13.3, 15.5), b(5, 7.6, -2.3, 2.3, 13.3, 15.6)]
    p += [b(-5.4 + i * 1.66, -4.5 + i * 1.66, 1.7, 2.3, 13.3, 14.2) for i in range(6)]
    # east side of the court: one thick wall, bending in to the inner gate
    p += [r([(11.6, -2.6), (11.9, -7.6), (11.7, -10.8), (11, -12.8), (9.6, -14.8), (9.6, -13.6), (10.2, -12.4), (10.8, -10.4), (11, -8), (10.6, -2.4)], 0, 10)]
    # inner gate with two arches; the room over the western one stands higher
    p += [b(6.2, 9.6, -17, -13.8, 0, 10), b(-.4, 2.3, -17.4, -13.8, 0, 10), b(2.3, 6.2, -17.2, -13.8, 5.5, 10), b(-4.3, -.4, -17.6, -13.5, 5.5, 10),
          r([(-7.1, -17.9), (-4.3, -17.7), (-4.3, -13.5), (-6.9, -13.5)], 0, 10),
          r([(-6.6, -17.8), (.3, -17.4), (.3, -13.4), (-6.6, -13.4)], 10, 11.6), b(-6.6, .3, -17.5, -13.4, 11.6, 12.1, .5, 'skillion')]
    p[-1][5] = (B + 270 + 180) % 360
    p += [b(1.6 + i * 1.65, 2.5 + i * 1.65, -17.2, -16.6, 10, 10.8) for i in range(5)]
    # rooms on the west side of the court, under a lean-to roof
    p += [r([(-7, -15.3), (-8.6, -15.3), (-10.2, -12.4), (-12.6, -2.6), (-9.3, -2.6), (-8.4, -6.2), (-3.4, -6.7), (-4.2, -13.5), (-7, -13.5)], 0, 7.8),
          face((-7.6, -15.3, 10), (-10.2, -12.4, 10), (-11.7, -6.2, 10), (-3.4, -6.7, 7.8), (-4.2, -13.5, 7.8)),
          r([(-11.7, -6.2), (-12.6, -2.6), (-9.3, -2.6), (-8.4, -6.2)], 7.8, 9.5)]
    front = lambda a, w: [(a + w * cos(pi - i * pi / 10), 2.9 + w * sin(pi - i * pi / 10)) for i in range(11)]
    return {
        'o': [s.ring([(-16.3, -2.7)] + front(-12.3, 4) + [(-8.3, 2.6), (7.1, 3)] + front(11.5, 4.4) + [(15.9, -2.7), (11.6, -2.6), (11.9, -7.6),
                      (11.7, -10.8), (11, -12.8), (9.6, -14.8), (9.6, -17), (-7.1, -17.9), (-7.5, -15.3), (-8.6, -15.3), (-10.2, -12.4), (-12.6, -2.7)])],
        'p': p,
        'v': 20,
        'g': ['#.#.....#.#',
              '###.....###',
              '#.#.....#.#',
              '####.#.####',
              '###########',
              '###.#.#.###',
              '###########',
              '####...####',
              '####...####',
              '####...####'],
    }

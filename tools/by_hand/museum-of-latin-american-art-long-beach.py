"""Museum of Latin American Art (MOLAA), 628 Alamitos Avenue, Long Beach.

A long hall under a low arched roof, a two-storey block in front of it, and across both a tall slanting wall that runs as
an open beam from a post in the pool, past a round tower, to the entrance, where it closes the triangular lobby. A
separate portal stands over the pool on the street side; the free-standing screen wall under it is left out.

Plan: OpenStreetMap relation 6567418, named for the museum; the laser survey agrees within half a metre. Measured above
the pavement at the entrance (13.1 m above sea) in the open USGS laser survey of 2023: slanting wall 13.8 m, tower 12.1 m
with its roof at 10.2, portal 8.7, front block 7.7 with an 8.6 m parapet, lobby 8.2 with a 9.9 m parapet,
hall 4.7 m at the sides to 7.7 m in the middle, falling at its east end.
Read from photographs: the depth of the two beams (2.2 m), the posts, the entrance opening (3.8 m high). Estimated: how
far its glass stands back (3 m). The small square holes along the top of the wall are left out, and so is the brown-roofed
building that touches the hall on the east, another parcel, which OpenStreetMap does not name.

`along` runs east (bearing 90), `out` runs south, towards the car park.
"""
import math

B = 90


def draw(h):
    s = h.site(B, 33.774580, -118.17966)
    P = []

    def box(a0, a1, o0, o1, lo, hi):
        P.append(h.part(s.box(a0, a1, o0, o1), lo, hi))

    def face(pts, at, ga, go, z0, base):
        """A roof plane: z0 at the point `at`, rising ga a metre along and go a metre out."""
        z = [z0 + ga * (a - at[0]) + go * (o - at[1]) for a, o in pts]
        lo, hi = round(min(z), 2), round(max(z), 2)
        q = h.part(s.ring(pts), min(base, lo), hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(-go, -ga))) % 360, 1)
        P.append(q)

    N, S, W, E = -14.0, 13.5, -20.1, 39.7
    # the hall: an arched roof in flat strips, cut at the east end by a sloping face
    G = .43

    def cut(z):
        return min(E, 34.2 + (7.7 - z) / G)

    box(W, E, N, S, 0, 4.7)
    arch = [(0, 7.7), (3.2, 7.45), (6.2, 6.9), (9.2, 6.15), (11.6, 5.34), (S, 4.7)]
    for sign, last in ((1, S), (-1, -N)):
        for (o0, z0), (o1, z1) in zip(arch, arch[1:]):
            o1 = last if o1 == S else o1
            face([(W, sign * o0), (cut(z0), sign * o0), (cut(z1), sign * o1), (W, sign * o1)], (W, sign * o0),
                 0, sign * (z1 - z0) / (o1 - o0), z0, 4.7)
            end = [(cut(z0), sign * o0), (E, sign * o0), (E, sign * o1), (cut(z1), sign * o1)]
            if cut(z0) < E - .1:
                face(end if cut(z1) < E - .1 else end[:3], (34.2, 0), -G, 0, 7.7, 4.7)

    # the front block and its parapet
    a0, a1, t = -37.3, W, .45
    box(a0, a1, N, S, 0, 7.7)
    for b in ((a0, a1, N, N + t), (a0, a1, S - t, S), (a0, a0 + t, N + t, S - t), (a1 - t, a1, N + t, S - t)):
        box(*b, 7.7, 8.6)

    # the slanting wall: x metres from its start, y across
    d = math.atan2(25.0, 35.5)
    c, n = math.cos(d), math.sin(d)

    def w(x, y):
        return (-45.4 + x * c - y * n, -4.3 + x * n + y * c)

    def wall(x0, x1, lo, hi, y0=-.95, y1=.95):
        P.append(h.part(s.ring([w(x0, y0), w(x1, y0), w(x1, y1), w(x0, y1)]), lo, hi))

    L, D = 49.3, 30.6                           # the whole length; where the wall comes down to the ground
    wall(0, 2.3, 0, 11.6)                       # post
    wall(0, D, 11.6, 13.8)                      # beam
    wall(D, L, 3.8, 13.8)                       # over the entrance
    wall(D, D + 4.2, 0, 3.8)
    wall(L - 2.0, L, 0, 3.8)
    # the lobby behind it
    k, m = w(L - .5, -.95), w(D, -.95)
    back = 14.0
    P.append(h.part(s.ring([(-18.6, back - .5), (-1.9, back - .5), k, m]), 3.8, 8.2))
    r0, r1 = w(D + 4.2, -3.9), w(L - 2.0, -3.9)
    P.append(h.part(s.ring([(-14.2, back - .5), (-1.9, back - .5), (-3.6, 20.2), r1, r0]), 0, 3.8))
    P.append(h.part(s.ring([(-16.6, back), (-1.9, back), (-1.9, back + .5), (-16.0, back + .5)]), 8.2, 9.9))
    P.append(h.part(s.ring([(-1.9, back), k, (k[0] - .6, k[1] - .4), (-2.5, back)]), 8.2, 9.9))

    # the round tower
    P.append(h.part(s.circle(-41.0, .1, 3.7), 0, 10.2))
    P.append(h.part(s.arc(-41.0, .1, 3.7, 4.1, 0, 360, 36), 0, 12.1))

    # the portal over the pool
    p0, p1 = -46.9, -44.8
    box(p0, p1, -12.9, -10.6, 0, 6.5)
    box(p0, p1, 9.7, 12.0, 0, 6.5)
    box(p0, p1, -12.9, 12.0, 6.5, 8.7)

    o = [s.ring([(a0, N), (E, N), (E, S), (-1.9, S), w(L, -.95), w(L, .95), w(D, .95), (W, S), (a0, S)]),
         s.box(p0, p1, -12.9, 12.0), s.circle(-41.0, .1, 4.1)]
    return {'o': o, 'p': P, 'v': 50,
            'g': ['.##########', '.#........#', '.#.###....#', '##.###.####', '.#.###.#..#', '.#.###.####',
                  '.#.###.#..#', '.#.###.####']}

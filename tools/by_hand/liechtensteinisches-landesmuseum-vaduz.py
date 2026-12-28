"""Liechtenstein National Museum, Städtle 43, Vaduz: the former tavern and government house with its steep half-hipped roof, the Verweserhaus with its
corner stair tower, a lower link between them, and behind both a rubble-stone wing cut into the castle hill (Brunhart Brunner Kranz, 2003).

Measured: every wall line, eaves and ridge height, from swisstopo's open 0.5 m lidar surface of 2024, counted from the street in front (457.9 m above the
sea): old house eaves 11.6, ridge 19.6; Verweserhaus eaves 12.9, ridge 18.8; link 13.7; stone wing 12 and 13.6; its upper wall 15.7.
From the architects' drawings and photographs: which walls belong to the new wing and how long it is; the stair tower's eaves, 14.4, and tip, 19.7
(the lidar catches 18.5). Outline of the wing's back, inside the hill: OpenStreetMap. The hill is not drawn, so the wing stands free here.
Left out: chimneys, the old house's small dormers, front steps and terrace walls.

`along` runs east, from the street to the hill; `out` south.
"""
import math


def draw(h):
    s = h.site(90, 47.1381834, 9.5227379)
    r, b, part = s.ring, s.box, h.part

    def plane(ring, base, low, high):
        """A roof slope on walls: its eaves run between the ring's first two corners, at `low`."""
        (a0, o0), (a1, o1) = ring[0], ring[1]
        x, y = o1 - o0, a0 - a1
        ca, co = sum(q[0] for q in ring) / len(ring), sum(q[1] for q in ring) / len(ring)
        if (ca - a0) * x + (co - o0) * y > 0:
            x, y = -x, -y
        q = part(r(ring), base, high, round(high - low, 2), 'skillion')
        q[5] = round((90 + math.degrees(math.atan2(y, x))) % 360, 1)
        return q

    def on(p, q, t):
        return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

    # old house
    E, R, F = 11.6, 19.6, .62
    p = [part(r([(-11.7, -8.5), (12.6, -6.2), (11.2, 10.2), (-13.9, 8.3)]), 0, E)]
    NW, NE, SE, SW = (-11.9, -9), (12.8, -6.7), (11.4, 10.8), (-14.1, 8.9)
    VW, VE = (-13, .2), (12.1, 2.2)                      # where the ridge would meet the gables
    RW, RE = (-10.2, .4), (10.3, 2.05)
    nw, sw, ne, se = on(NW, VW, F), on(SW, VW, F), on(NE, VE, F), on(SE, VE, F)
    Z = round(E + (R - E) * F, 2)
    p += [plane([NW, NE, ne, RE, RW, nw], E, E, R), plane([SE, SW, sw, RW, RE, se], E, E, R), plane([nw, sw, RW], E, Z, R), plane([ne, se, RE], E, Z, R)]
    # Verweserhaus
    e = 12.9
    p.append(part(r([(-15.6, 13.1), (-.1, 12.8), (.5, 27.6), (-14.9, 27.8)]), 0, e))
    A, B, C, D, r1, r2 = (-16.2, 12.5), (.4, 12.2), (1.1, 28.2), (-15.4, 28.4), (-10.4, 20.6), (-4.4, 20.4)
    p += [plane([A, B, r2, r1], e, e, 18.8), plane([B, C, r2], e, e, 18.8), plane([C, D, r1, r2], e, e, 18.8), plane([D, A, r1], e, e, 18.8)]
    p += [part(b(0, 2, 17.8, 22.3), 0, 12), plane([(2.5, 17.4), (2.5, 22.7), (0, 22.7), (0, 17.4)], 12, 12, 14.2),       # projection towards the hill
          part(b(-15.3, -11, 18.8, 21.9), e, 17.1, 1.5, 'hipped'),                                                     # dormer over the street front
          part(s.circle(-5.6, 28.6, 2.5, 8), 0, 14.4), part(s.circle(-5.6, 28.6, 2.9, 8), 14.4, 19.7, 5.3, 'cone')]
    # link
    p += [part(b(-8.2, .8, 8, 13.5), 0, 11.8), plane([(-8.6, 13.8), (-8.6, 7.5), (-3.9, 7.5), (-3.9, 15)], 11.8, 11.8, 13.7), plane([(1.1, 7.5), (1.1, 13.8), (-3.9, 15), (-3.9, 7.5)], 11.8, 11.8, 13.7)]
    # wing in the hill, and the wall above it
    wing = [(15, -19.2), (12.9, -6.5), (13.3, 2), (11.9, 42.3), (23.6, 43.4), (25, 19.8), (17.9, 19.4), (20.6, -18.8)]
    p += [part(r([(15, -19.2), (12.9, -5), (19.6, -5), (20.6, -18.8)]), 0, 12), part(r([(12.9, -5), (13.3, 2), (11.9, 42.3), (23.6, 43.4), (25, 19.8), (17.9, 19.4), (19.6, -5)]), 0, 13.6),
          part(r([(17.6, -14), (15.2, 21.4), (23, 21.8), (23, 21), (16, 20.7), (18.3, -14)]), 12, 15.7)]
    o = [(-11.7, -8.5), (12.6, -6.2), (11.2, 10.2), (.8, 9.4), (.8, 12.8), (-.1, 12.8), (0, 17.8), (2, 17.8), (2, 22.3), (.3, 22.3), (.5, 27.6), (-3.3, 27.7), (-3.3, 29.6), (-4.6, 31), (-6.6, 31), (-7.9, 29.6),
         (-7.9, 27.8), (-14.9, 27.8), (-15.6, 13.1), (-8.2, 13), (-8.2, 8.7), (-13.9, 8.3)]
    return {'o': [r(o), r(wing)], 'p': p, 'v': 125,
            'g': ['....#......',
                  '...###.....',
                  '..#####....',
                  '.#######...',
                  '#########..',
                  '#.#.#.#.#..',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}

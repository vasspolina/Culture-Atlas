"""Städtische Galerie im Schlosspark Strünkede, Herne, Karl-Brandt-Weg 2: the brick villa with half-timbered gables that the von
Forell family built in the castle park (topping-out 1898), used by the city for exhibitions since 1978 (herne.de, Emschertal-Museum).

Measured: North Rhine-Westphalia's open surface model (0.5 m), 20 cm aerial and LoD2 building model. Heights are above the ground at
the entrance: eaves 8.7 to 8.9 m, ridges 13 m, entrance gable 11.3 m with eaves at 7.3 m, flat corner 8.5 m, bay 6.1 m.
Photographs seen: entrance side, west side, flat corner, pond side, an oblique aerial. Estimated from them: the two dormers, the
porch, the steps, the veranda (4.8 m) and the timber deck beside it (1.4 m). Trees hide part of the north side from above.
Left out: chimneys, balustrades, lifts and railings.

Frame: h.site(330) at the record's pin, which stands on the building: `along` runs north-north-west towards the entrance side,
`out` runs east-north-east.
"""
import math


def draw(h):
    A = 330
    s = h.site(A)
    b, r = s.box, s.ring

    def slope(ring, base, p, q, t):        # a part whose roof is the plane through three points (along, out, height)
        ux, uy, uz, vx, vy, vz = q[0] - p[0], q[1] - p[1], q[2] - p[2], t[0] - p[0], t[1] - p[1], t[2] - p[2]
        d = ux * vy - uy * vx
        gx, gy = (uz * vy - uy * vz) / d, (ux * vz - uz * vx) / d
        z = [p[2] + gx * (a - p[0]) + gy * (o - p[1]) for a, o in ring]
        m = h.part(r(ring), base, round(max(z), 2), round(max(z) - min(z), 2), 'skillion')
        m[5] = round((A + math.degrees(math.atan2(-gy, -gx))) % 360, 1)
        return m

    def gable(a0, a1, o0, o1, base, top, roof, ridge):      # ridge: 'along' or 'out'
        m = h.part(b(a0, a1, o0, o1), base, top, roof, 'gabled')
        m[5] = (A + 90) % 360 if ridge == 'along' else A
        return m
    N, S = (-1.2, -2), (-1.2, 1)                            # the tops where the slopes meet, 12.9 m
    E = 8.7
    P = [h.part(b(-8.6, 1.7, -7.6, 9), 0, E),               # walls
         h.part(b(-9.5, -8.6, -2.7, 2.3), 0, 8.9),
         h.part(b(-4.2, 1.7, 9, 10.2), 0, 8.9),
         h.part(b(-2.1, 3.1, -8.3, -5), 0, 8.5),
         h.part(b(1.7, 6.6, -7.5, -4.9), 0, 8.5),           # flat corner
         h.part(b(1.7, 7, -5.1, -.5), 0, 7.3),              # entrance gable
         gable(-1, 7.6, -5.5, 0, 7.1, 11.3, 4, 'along'),
         slope([(-9.2, -8.2), (-9.2, 9.5), S, N], 8.5, (-9.2, 0, E), (-9.2, 9, E), (*S, 12.9)),
         slope([(-9.2, 9.5), (-1.2, 9.5), S], 8.5, (-9.2, 9.5, E), (0, 9.5, E), (*S, 12.9)),
         slope([(-9.2, -8.2), (1.6, -8.2), N], 8.5, (-9.2, -8.2, E), (0, -8.2, E), (*N, 12.9)),
         gable(-4.7, 2.3, -2.5, 10.8, 8.7, 13, 4.1, 'out'),
         gable(-10.1, -1, -3.3, 2.7, 8.7, 13, 4.1, 'along'),
         gable(-2.4, 1.4, -8.8, -2, 8.5, 11.4, 2.7, 'out'),
         gable(-.6, 1.6, .4, 2, 8.9, 11.2, .9, 'along'),    # dormers
         gable(-.6, 1.6, 5.4, 7, 8.9, 11.2, .9, 'along'),
         h.part(r([(1.7, 2), (4, 2), (4, 3.9), (2.9, 5.1), (1.7, 5.1)]), 0, 6.1),       # bay
         h.part(b(1.7, 4, -.5, 2), 4.2, 6.1),               # balcony over the door
         h.part(b(-2.7, .6, 10.2, 11.4), 0, 6),             # bay towards the pond
         h.part(b(-8.6, -2.7, 9, 10.7), 0, 4.8),            # veranda
         h.part(b(-12.6, -8.6, 4, 10.7), 0, 1.4)]           # timber deck
    P += [h.part(b(1.7, 3.6 + .5 * i, -.4, 2), 0, 1.3 - .32 * i) for i in range(4)]     # steps
    return {
        'o': [r([(-8.6, -7.6), (-2.1, -7.6), (-2.1, -8.3), (3.1, -8.3), (3.1, -7.5), (6.6, -7.5), (6.6, -5.1), (7, -5.1), (7, -.5), (5.1, -.4),
                 (5.1, 2), (4, 2), (4, 3.9), (2.9, 5.1), (1.7, 5.1), (1.7, 10.2), (.6, 10.2), (.6, 11.4), (-2.7, 11.4), (-2.7, 10.7), (-12.6, 10.7),
                 (-12.6, 4), (-8.6, 4), (-8.6, 2.3), (-9.5, 2.3), (-9.5, -2.7), (-8.6, -2.7)])],
        'p': P,
        'v': 180,
        'g': ['.......#...',
              '.#####.##..',
              '.#######.#.',
              '###.###.#.#',
              '.######.#.#',
              '.#.########',
              '.#######.#.',
              '.#.##.##.#.',
              '.#.##.##.#.',
              '.##########'],
    }

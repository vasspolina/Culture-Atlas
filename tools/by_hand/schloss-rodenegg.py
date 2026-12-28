"""Schloss Rodenegg, Schlossweg 1, Rodeneck: a castle strung out along a cliff. From the bridge at the north a gate and a five-sided bastion, a long
service house, a curtain wall, a second gate with a round tower, then the palace round a narrow triangular court, its south corner a round stair tower.

Measured: the plan from the province's building outlines, checked on its aerial of 2023; every eaves and ridge height from its 0.5 m lidar surface.
Heights count from the bridge to the outer gate, 866.2 m above the sea: palace eaves 25.5, ridges 30.7, round tower 26, north-west range 23.9, bastion 16.8,
service house 9.6, curtain wall 9.5. The palace stands on rock, drawn as one plain step at the measured level of the foot of its walls (9);
the court lies at 10.5. The cliff itself falls away far below the bridge and is not drawn.
Estimated: the tip of the south tower's cone and the outer ward's walls, 9.5, set to one height. Left out: chimneys, dormers, bridge, garden and its walls.

`along` runs east, `out` south.
"""
import math

G = 1.5          # the bridge, above the level the heights below were read from


def draw(h):
    s = h.site(90, 46.77336, 11.687345)
    r = s.ring

    def part(ring, base, top, roof=0, shape=''):
        return h.part(ring, round(max(0, base - G), 2), round(top - G, 2), roof, shape)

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

    def wall(pts, t, top):
        """A wall of thickness t along the points, its outer face on them, the thickness to their right."""
        n = []
        for i in range(len(pts)):
            a, c = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            d = math.hypot(c[0] - a[0], c[1] - a[1])
            n.append((pts[i][0] - (c[1] - a[1]) / d * t, pts[i][1] + (c[0] - a[0]) / d * t))
        return part(r(pts + n[::-1]), 0, top)

    p = []
    # rock under the palace, and the court
    rock = [(-14, 22), (-31, 20.5), (-40, 26.5), (-50.5, 35.5), (-52, 46), (-48, 56), (-36, 64), (-26, 71.5), (-18.5, 71), (-9, 57), (-2.5, 48), (-1.5, 29), (-6, 24)]
    p += [part(r(rock), 0, 10.5), part(r([(-9.1, 8.5), (-6, 11), (-12.3, 25.9), (-22.5, 45.6), (-28.3, 53), (-41.7, 42.7), (-40.3, 40.8), (-25.1, 29.8), (-28.1, 25.2)]), 0, 12)]
    # palace: two ranges meeting at the south
    E, R = 27, 32.2
    p.append(part(r([(-12.3, 25.9), (-4.5, 29.6), (-6.2, 40), (-9, 47), (-20.5, 66.9), (-24.2, 66.7), (-44.7, 53.4), (-46.2, 45.9), (-41.2, 42.7), (-28.3, 53), (-22.5, 45.6)]), 0, E))
    N1, N2, E1, E2, S, S2 = (-12.7, 25.4), (-4, 29.1), (-5.6, 40.2), (-8.3, 47), (-19.9, 67.3), (-24.5, 67.3)
    W1, W2, W3, C1, C2 = (-45.4, 53.8), (-47, 45.4), (-41.2, 42), (-28.3, 52.4), (-22.8, 45)
    Ra, Rb, Rc, Rd = (-12.3, 36.5), (-13.6, 41.5), (-25, 59.8), (-41.5, 49)
    p += [plane(q, E, E, R) for q in ([N1, N2, Ra], [N2, E1, Rb, Ra], [E1, S, Rc, Rb, E2][:4], [S, S2, Rc], [S2, W1, Rd, Rc], [W1, W2, Rd], [W2, W3, Rd], [W3, C1, Rc, Rd], [C1, C2, Rb, Rc], [C2, N1, Ra, Rb])]
    p += [part(s.circle(-22.6, 67.8, 3.1, 16), 0, 27.9), part(s.circle(-22.6, 67.8, 3.5, 16), 27.9, 30.8, 2.9, 'cone')]
    p += [part(r([(-34.2, 59.8), (-31.7, 61.5), (-32.8, 63.4), (-35.3, 61.7)]), 0, 19.8),                   # shaft on the garden front
          part(r([(-35.2, 47.5), (-33, 44.8), (-30.4, 46.8), (-32.6, 49.5)]), 0, 21.4),                       # stair turret in the court
          part(r([(-6, 34), (-3.6, 34.5), (-3.2, 49.5), (-8, 50), (-9.5, 47), (-6.2, 40)]), 0, 19)]           # bastion on the cliff side
    # north-west range and the piece that joins it to the palace
    K1, K2 = (-28, 25.9), (-42.2, 37.2)
    p += [part(r([(-46.4, 35.9), (-40.3, 40.8), (-41.7, 42.7), (-46.2, 45.9), (-46, 42.7), (-50.6, 39.8)]), 0, 25.3),
          plane([(-47, 35.6), (-51, 39.8), (-43.7, 42.7), (-41.7, 39.4)], 25.3, 25.3, 27),
          part(r([(-29.4, 23.2), (-37.6, 28.3), (-46.4, 35.9), (-40.3, 40.8), (-25.1, 29.8), (-28.1, 25.2)]), 0, 20.8),
          plane([(-29.9, 22.4), (-47, 35.4), K2, K1], 20.8, 22.2, 25.4), plane([(-39.6, 41.3), (-24.4, 30.4), K1, K2], 20.8, 20.8, 25.4)]
    p.append(part(r([(-9.1, 8.5), (-11.7, 6.4), (-29.4, 23.2), (-28.1, 25.2)]), 0, 19.3))                     # wall walk on the north-west
    # lower range on the cliff
    L1, L2 = (-3.3, 12), (-8.8, 27.8)
    p += [part(r([(-6, 11), (-12.3, 25.9), (-4.5, 29.6), (.1, 14.7)]), 0, 21.7),
          plane([(-6.8, 10.8), (-13, 25.6), L2, L1], 21.7, 21.7, 24.2), plane([(-3.9, 29.8), (.8, 14.7), L1, L2], 21.7, 21.7, 24.2)]
    # second gate: round tower, main block, lower block before it
    k = [(11.6, 1.1), (.3, 15.2), (-6.4, 11.3), (-12.3, 6.3), (-6.4, .8), (-.3, -8.8), (6.9, -5.4)]
    p.append(part(r([(11, 1.1), (.1, 14.7), (-6, 11), (-11.7, 6.4), (-6.1, 1.5), (-.1, -8.5), (6.5, -4.8)]), 0, 21))
    p += [plane([k[i], k[(i + 1) % 7], (0, 3.9)], 21, 21, 25.7) for i in range(7)]
    p += [part(s.circle(-4.1, -4.8, 5.3, 24), 0, 21.2), part(s.circle(-4.1, -4.8, 5.8, 24), 21.2, 27.5, 6.3, 'cone')]
    p += [part(r([(-.1, -8.5), (11.6, -15.2), (17.3, -2.9), (11, 1.1), (6.5, -4.8)]), 0, 14.6),
          plane([(-.4, -9.1), (11.8, -15.9), (9.6, -5.8), (6.5, -4.8)], 14.6, 14.8, 18.2), plane([(11.8, -15.9), (18, -2.7), (9.6, -5.8)], 14.6, 14.6, 18.2),
          plane([(18, -2.7), (11.2, 1.6), (6.5, -4.8), (9.6, -5.8)], 14.6, 14.6, 18.2)]
    # curtain wall
    p.append(wall([(11.8, -15.6), (15.5, -17.3), (19.4, -20.8), (21.2, -25), (21.3, -32.4), (23.8, -38.5), (25.3, -43.6), (28.4, -45.4)], 1.4, 11))
    # outer gate and bastion
    p += [part(r([(28.4, -44.4), (31.8, -48.2), (30.9, -49.5), (35.2, -54), (39.4, -52.3), (36.4, -42.4)]), 0, 11.1), plane([(28, -43.8), (36.4, -41.9), (39.4, -52.6), (35.2, -54.6), (30.3, -49.5)], 11.1, 11.1, 14.4)]
    f = [((36.2, -43), (39.1, -52.8), 14.5), ((39.1, -52.8), (41.3, -60.2), 14), ((41.3, -60.2), (49.7, -60.6), 13.2), ((49.7, -60.6), (53.7, -51.2), 14), ((53.7, -51.2), (55.1, -39.5), 14.6), ((55.1, -39.5), (36.2, -43), 15)]
    p.append(part(r([(36.4, -43.4), (39.5, -52.7), (41.6, -59.5), (49.3, -60), (53.1, -51), (54.4, -40.1)]), 0, 13.2))
    p += [plane([a, c, (46.3, -49.3)], 13.2, z, 18.3) for a, c, z in f]
    # service house
    M1, M2 = (48.4, -36.8), (44.8, -16.3)
    p += [part(r([(54.6, -34.9), (42.6, -37.2), (39, -18.1), (51.2, -15.7)]), 0, 7.6), plane([(41.8, -38), (38, -17.6), M2, M1], 7.6, 7.8, 11), plane([(51.7, -15), (55.3, -35.4), M1, M2], 7.6, 7.6, 11)]
    # outer ward on the west
    p.append(wall([(-48, 51.8), (-54, 52.2), (-63.5, 48.8), (-65, 35.8), (-56.5, 31.4)], 1.7, 11))
    o1 = [(28.4, -44.4), (31.8, -48.2), (30.9, -49.5), (35.2, -54), (39.5, -52.7), (41.6, -59.5), (49.3, -60), (53.1, -51), (54.4, -40.1), (36.4, -42.4)]
    o2 = [(54.6, -34.9), (42.6, -37.2), (39, -18.1), (51.2, -15.7)]
    o3 = [(11.6, -15.2), (17.3, -2.9), (11, 1.1), (.1, 14.7), (-4.5, 29.6), (-6, 40), (-9, 47), (-20, 66.9), (-20.5, 69.8), (-24.7, 69.8), (-25.3, 67.4), (-44.7, 53.4), (-46.2, 45.9), (-50.6, 39.8), (-46.4, 35.9),
          (-37.6, 28.3), (-29.4, 23.2), (-11.7, 6.4), (-7.5, .5), (-9.4, -4), (-8, -8.4), (-3.6, -10.1), (-.1, -8.5)]
    return {'o': [r(o1), r(o2), r(o3)], 'p': p, 'v': 22,
            'g': ['...........',
                  '.....#.....',
                  '.########..',
                  '#########.#',
                  '###########',
                  '#.#.#.#.###',
                  '#########.#',
                  '#.#.#.#.###',
                  '###########',
                  '.##########',
                  '..#######..']}

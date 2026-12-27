"""Musée du Panthéon National Haïtien (MUPANAH), Champ de Mars, Port-au-Prince. Opened in April 1983 (Wikipedia).

A museum mostly below the ground: what stands above it is a round basin of water, a tall pale cone in the middle that
lights the hall below, seven smaller cones covered in blue tile round its southern half, and a sunk entrance with stairs
on both sides of it on the north.
Measured: the ring (OpenStreetMap maps the basin; its radius of 20 m and its centre are used), and the inner rings, the
cones, the footbridge and the entrance from Esri World Imagery. From photographs (Flickr, of the basin and of the
entrance): the shape of the cones, their proportions, the rims, the entrance frame.
Estimated: the heights, from the cones' proportions and the steps and people at the entrance; how high the basin stands.
The pin is about 40 m north of the ring. `along` runs from the ring's centre to the entrance (bearing 342), `out` to its right.
"""
import math


def draw(h):
    s = h.site(342, 18.542908, -72.337123)
    part, box = h.part, s.box
    W = 2.4                                        # the water above the ground
    p = [part(s.circle(0, 0, 20.1, 48), 0, W),
         part(s.arc(0, 0, 19.2, 21.4, 9, 351, 48), 0, W + .6),                 # outer rim
         part(s.arc(0, 0, 10.3, 10.8, 16, 344, 40), W, W + .5),                # edge of the inner walk
         part(s.circle(0, 0, 10.3, 40), W, W + .3),
         part(s.arc(0, 0, 7.4, 8.2, 0, 360, 36), W, W + .9),
         part(s.arc(0, 0, 5.7, 6.4, 0, 360, 36), W, W + 1.2)]
    def cone(a, o, r0, r1, z, H, n):
        for i in range(n):
            f = i / (n - 1)
            r = r1 + (r0 - r1) * (1 - f) ** 1.5    # splayed at the foot
            p.append(part(s.circle(a, o, r, 20), round(z + H * i / n, 2), round(z + H * (i + 1) / n, 2)))
    cone(0, 0, 4.7, 1.6, W + .3, 6.6, 9)
    b = math.radians(342)
    for e, n in ((14.5, 1.7), (12.6, -4.6), (8.8, -9.1), (3.2, -12), (-3.3, -12.4), (-8.5, -10.4), (-13.3, -6.5)):
        cone(e * math.sin(b) + n * math.cos(b), e * math.cos(b) - n * math.sin(b), 2.2, 1, W, 3.2, 5)
    # The footbridge over the water, with its low walls.
    p.append(part(box(10, 21, -2.6, 2.6), W, W + .3))
    for o in (-3.1, 2.6):
        p.append(part(box(10.4, 20.4, o, o + .5), W, W + .6))
    # The entrance: a frame between two sloping walls, stairs up on both sides.
    p.append(part(box(20.5, 24, -5.2, 5.2), 0, W + .2))
    for sg in (-1, 1):
        side = lambda a0, a1, o0, o1: box(a0, a1, min(sg * o0, sg * o1), max(sg * o0, sg * o1))
        for i in range(6):
            p.append(part(side(24 + i * 1.3, 25.3 + i * 1.3, 2.9, 5.4), 0, W + .2 - .4 * (i + .5)))
        for i in range(5):
            p.append(part(side(24 + i * 1.7, 25.7 + i * 1.7, 2.3, 3), 0, W + 1 - .5 * i))
    p.append(part(box(24, 25.2, -2.4, 2.4), 2.4, W + 1))
    o = s.ring([(20 * math.cos(math.radians(t)) * 1.07, 20 * math.sin(math.radians(t)) * 1.07) for t in range(15, 346, 10)]
               + [(24, -5.4), (32.5, -5.4), (32.5, 5.4), (24, 5.4)])
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '.#..###..#.',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.........#',
            '###########']
    return {'o': [o], 'p': p, 'v': 162, 'g': mark}

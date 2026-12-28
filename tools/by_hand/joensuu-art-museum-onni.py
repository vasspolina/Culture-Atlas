"""Joensuu Art Museum Onni, Kirkkokatu 23: the former lyceum, neo-Renaissance brick and plaster, two tall storeys under a mansard roof, with a
raised middle block and a clock gable on the street, and two shallow wings behind.

Measured: every roof height and edge, from the National Land Survey of Finland's open laser scan (2020), above the pavement on Kirkkokatu (81.4 m
above sea): eaves 12.7 m, top of the steep lower roof 15.3, ridge 19.6, parapet of the middle block 14.4, its roof 18.3, clock gable 18.5, ridges
of the rear wings 17.3. OpenStreetMap's outline has the middle block about 3 m too far north, so the plan is the scan's.
Estimated: the walls stand half a metre inside the measured eaves; the pitch of the clock gable. Left out: chimneys, dormer windows, the steps at
the south door. The use as a lyceum is from the museum's page; the page read names no architect or year.

`along` runs north-north-east with the street front (bearing 23.1), `out` east-south-east, to the street.
"""
import math

B = 23.1


def draw(h):
    s = h.site(B, 62.60138889, 29.75833333)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(pts, base, low, high, turn):
        """A roof slope over `pts`, falling towards `turn` degrees from `along` (90 = out)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + turn) % 360, 1)
        p.append(q)

    def ring(d):
        """The outline of the main block and its rear wings, drawn in by d from the eaves."""
        return [(-24.7 + d, 18.9 - d), (16.3 - d, 18.9 - d), (16.3 - d, -7.8 + d), (5.8 + d, -7.8 + d), (5.8 + d, -4.9 + d),
                (-14.3 - d, -4.9 + d), (-14.3 - d, -7.8 + d), (-24.7 + d, -7.8 + d)]

    # walls, eaves cornice, the steep lower roof
    p.append(h.part(s.ring(ring(.5)), 0, 12.2))
    p.append(h.part(s.ring(ring(0)), 12.2, 12.7))
    r0, r1 = ring(.4), ring(1.4)
    for i in range(len(r0)):
        k = (i + 1) % len(r0)
        a, b = r0[i], r0[k]
        turn = round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))) + 90      # the outward side of this wall
        slope([a, b, r1[k], r1[i]], 12.7, 12.7, 15.3, turn)
    p.append(h.part(s.ring(r1), 12.7, 15.3))
    # the upper roof: street, garden, two ends, and the wings behind
    a0, a1, o0, o1 = -23.3, 14.9, -3.5, 17.5
    c0, c1, m = -14.8, 7.1, 6.9
    slope([(a0, o1), (a1, o1), (c1, m), (c0, m)], 15.3, 15.3, 19.6, 90)
    slope([(a0, o0), (a1, o0), (c1, m), (c0, m)], 15.3, 15.3, 19.6, 270)
    slope([(a0, o0), (a0, o1), (c0, m)], 15.3, 15.3, 19.6, 180)
    slope([(a1, o0), (a1, o1), (c1, m)], 15.3, 15.3, 19.6, 0)
    for b0, b1 in ((-23.3, -15.7), (7.2, 14.9)):
        q = h.part(s.box(b0, b1, -6.4, 5), 15.3, 17.3, 2, 'hipped')
        q[5] = B
        p.append(q)
    # the raised middle block on the street, its roof, and the clock gable with the small roof behind it
    flat(-14.8, 5.8, 18.4, 22.9, 0, 13.8)
    flat(-15.3, 6.3, 18.4, 23.3, 13.8, 14.4)
    slope([(-14, 21.5), (5, 21.5), (-4.5, 10)], 12.7, 15.1, 18.3, 90)
    for q in (h.part(s.box(-6.3, -2.7, 12.5, 22), 14.4, 18, 1.3, 'gabled'), h.part(s.box(-6.2, -2.8, 22, 22.9), 14.4, 18.5, 1.1, 'gabled')):
        q[5] = B
        p.append(q)
    w = ring(.5)
    o = [w[0], (-14.8, 18.4), (-14.8, 22.9), (5.8, 22.9), (5.8, 18.4)] + w[1:]
    return {'o': [s.ring(o)], 'p': p, 'v': 283,
            'g': ['.....#.....',
                  '....###....',
                  '..#######..',
                  '.#########.',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########']}

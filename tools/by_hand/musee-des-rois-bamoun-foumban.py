"""Musee des Rois Bamoun, Foumban: a spider, the body of the museum on eight bent legs, inside the ring of a two-headed snake.

Opened 13 April 2024 (globalvoices.org, africanews.com); Cameroon Tribune (2017) names Issofou Mbouombouo as architect and gives
the snake two storeys and the spider four. Plan from OpenStreetMap, which maps the ring, the courts, the spider's body, its eyes
and each leg; the Esri satellite view shows the same ring, 43 m across, and the two heads. The shape is from a drone photograph
(africanews) and one from the forecourt (Global Voices). Heights are estimates: OpenStreetMap's 15 m for the body and 18 m for
the eyes, checked against people and the ring in those photographs, which put the body at about 16.5 m, the knees at 17.5 m
and the snake at 6 m. The hall under the spider's head and the links to the ring are only partly visible. Coordinates are
metres east and north of the pin.
"""
import math


def draw(h):
    s = h.site(0, 5.7324717, 10.9013186)
    ring = lambda q: s.ring([(n, e) for e, n in q])     # along = north, out = east
    p = []

    def add(r, base, top, roof=0, shape=''):
        p.append(h.part(r, base, top, roof, shape))

    # The snake: its pale belly as the wall, the back swelling over it.
    ce, cn = -3.8, 0.5
    for r0, r1, z0, z1 in ((16.7, 21.2, 0, 3.6), (16.3, 21.8, 3.6, 5.3), (17.4, 20.6, 5.3, 6.2)):
        for a in (0, 180):
            add(s.arc(cn, ce, r0, r1, a, a + 180, 24), z0, z1)
    # The necks and the two open mouths, facing the forecourt.
    neck_n = [(15.5, 9.5), (17.5, 4.5), (23.7, 5.0), (25.5, 10.9), (21.8, 9.4)]
    neck_s = [(14.5, -11.5), (17.5, -4.5), (20.5, -4.8), (25.0, -7.0), (24.0, -12.0), (18.2, -9.0)]
    add(ring(neck_n), 0, 5.2)
    add(ring(neck_s), 0, 5.2)
    head_n = [(24.0, 5.1), (30.4, 5.2), (33.6, 6.6), (33.4, 9.3), (31.2, 11.1), (28.1, 12.2), (25.0, 11.4)]
    head_s = [(24.1, -7.1), (28.4, -5.9), (30.6, -6.7), (33.3, -8.5), (32.8, -11.8), (30.0, -13.0), (26.8, -12.8), (24.0, -12.0)]
    for q in (head_n, head_s):
        me, mn = sum(e for e, _ in q) / len(q), sum(n for _, n in q) / len(q)
        in_ = lambda f, de=0: ring([(me + de + (e - me) * f, mn + (n - mn) * f) for e, n in q])
        add(in_(1.0), 0, 0.9)                       # lower jaw
        add(in_(0.62, -2.2), 0.9, 3.4)              # the back of the mouth
        add(in_(1.0), 3.4, 4.6)                     # upper jaw
        add(in_(0.78, -0.6), 4.6, 5.8)              # brow
    # The brick gate between the necks, and the arch on two pillars before it.
    add(ring([(17.0, -4.4), (20.2, -4.4), (20.2, 3.8), (17.0, 3.8)]), 0, 5.0)
    for n in (-2.9, 2.3):
        add(ring([(23.4, n - 0.6), (24.6, n - 0.6), (24.6, n + 0.6), (23.4, n + 0.6)]), 0, 3.2)
    for n0, n1, z0, z1 in ((-3.3, -2.2, 3.2, 4.4), (-2.2, 1.6, 4.4, 5.0), (1.6, 2.7, 3.2, 4.4)):
        add(ring([(23.7, n0), (24.3, n0), (24.3, n1), (23.7, n1)]), z0, z1)
    # The rose-coloured building under the spider, and its links to the ring across the courts.
    body = [(-15.2, 7.4), (-10.5, 9.0), (-6.2, 9.4), (-2.3, 9.3), (1.7, 7.4), (4.4, 4.8), (6.0, 1.6), (6.1, -1.2), (5.0, -4.2), (1.7, -7.2),
            (-2.9, -9.0), (-6.3, -9.2), (-13.0, -7.7), (-16.8, -5.6), (-19.7, -1.8), (-20.0, 1.8), (-17.7, 5.1)]
    be, bn = -6.5, 0.1
    oval = lambda f: ring([(be + (e - be) * f, bn + (n - bn) * f) for e, n in body])
    add(oval(0.94), 0, 8.6)
    for q in ([(-10.5, -8.3), (-15.0, -6.7), (-17.2, -9.1), (-11.6, -13.0)], [(-15.2, 7.4), (-10.5, 9.0), (-12.7, 13.7), (-17.7, 10.1)],
              [(3.0, -7.5), (4.4, 6.0), (7.5, 10.1), (12.6, 6.0), (12.6, -6.0), (5.4, -12.5)]):
        add(ring(q), 0, 7.4)
    # The spider's body: a dark bowl swelling from the walls, with a low domed back.
    for f, z0, z1 in ((0.9, 8.6, 9.8), (1.0, 9.8, 12.6), (0.95, 12.6, 14.0), (0.8, 14.0, 15.2), (0.55, 15.2, 16.2), (0.2, 16.2, 17.0)):
        add(oval(f), z0, z1)
    # The two great eyes.
    for n in (0.9, -2.9):
        add(s.circle(n, 7.0, 1.9, 14), 8.6, 16.0, 1.8, 'dome')
    # Eight legs, each up from the body to a knee and down to the snake's back. From the body end to the foot.
    legs = [((-0.5, -5.0), (6.8, -15.6)), ((-4.5, -5.9), (-1.5, -19.0)), ((-9.5, -5.4), (-11.4, -17.6)), ((-12.4, -4.5), (-19.0, -13.6)),
            ((-0.3, 5.6), (7.4, 13.1)), ((-3.7, 6.4), (-1.4, 17.8)), ((-11.5, 4.8), (-18.6, 12.8)), ((-7.3, 6.3), (-13.1, 16.8))]
    for (e0, n0), (e1, n1) in legs:
        L = math.hypot(e1 - e0, n1 - n0)
        ue, un = (e1 - e0) / L, (n1 - n0) / L
        for t0, t1, z0, z1 in ((0.1, 0.36, 13.2, 14.9), (0.36, 0.6, 14.8, 17.5), (0.6, 0.8, 11.0, 15.9), (0.8, 1.0, 5.2, 11.4)):
            w = 0.45
            c = [(e0 + ue * L * t - un * w * k, n0 + un * L * t + ue * w * k) for t, k in ((t0, 1), (t1, 1), (t1, -1), (t0, -1))]
            add(ring(c), z0, z1)
    outline = [(-23.8, 9.3), (-25.5, 2.2), (-24.8, -5.1), (-21.8, -11.6), (-16.9, -16.8), (-10.5, -20.1), (-3.4, -21.3), (3.9, -20.7),
               (10.2, -17.4), (14.9, -12.4), (18.2, -8.7), (22.1, -11.3), (26.8, -12.6), (32.3, -12.6), (33.3, -8.5), (28.4, -5.9),
               (22.5, -6.5), (20.4, -4.6), (20.0, 2.0), (21.0, 3.9), (23.7, 5.1), (30.4, 5.2), (33.6, 6.6), (33.4, 9.3), (28.1, 12.2),
               (25.3, 10.9), (17.6, 5.7), (15.7, 12.4), (12.7, 15.5), (6.9, 20.0), (0.0, 22.4), (-7.3, 22.4), (-14.2, 20.0), (-19.9, 15.5)]
    # Its mark: the spider's bent legs and body, over the snake's ring with a head at each end.
    mark = ['.#.......#.',
            '#.#.###.#.#',
            '#..#####..#',
            '#.##.#.##.#',
            '#..#####..#',
            '...........',
            '.#########.',
            '###########',
            '##.#...#.##',
            '..##...##..',
            '###.....###']
    # From the forecourt, between the two heads.
    return {'o': [ring(outline)], 'p': p, 'v': 272, 'g': mark}

"""Victoria Gallery & Museum: the Victoria Building of the University of Liverpool, Brownlow Hill and Ashton Street.

Red brick and terracotta by Alfred Waterhouse, opened 1892, a public gallery since 2008 (the museum's own pages).
Measured: the plan from OpenStreetMap (way 264213447) and every roof, ridge and tower from the Environment Agency's open
1 m lidar (first return), shifted 2.5 m west and 1.5 m north onto the map; heights are above Brownlow Hill at the clock
tower (49.55 m above sea). The gabled end on Ashton Street stands some 3 m further north than the map's line.
Seen in photographs: both street fronts, an aerial view from the south-east, and the side to the quadrangle.
Estimated: the spire on the corner turret (29.5 m, from one photograph; the lidar caught it at 26.6 m).
Left out: the small flèche on the west roof, chimneys, parapet gables and finials.
`along` runs at 84 degrees (towards Ashton Street), `out` at 174 degrees (Brownlow Hill).
"""


def draw(h):
    s = h.site(84, 53.40615, -2.9667)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def ridge(a0, a1, o0, o1, eave, top, way, base=0, k='gabled'):
        q = B(a0, a1, o0, o1, base, top, round(top - eave, 2), k)
        q[5] = 174 if way == 'a' else 84     # the way the roof falls, square to a ridge that runs along ('a') or out ('o')
        return q
    o = [(-37.6, -3.6), (-37.6, 7.8), (29.5, 7.6), (32.4, 5.6), (33.6, 2), (33.8, -18), (14.4, -18), (14.4, -11.4), (11.6, -9.4), (-34.1, -8.8),
         (-34.1, -6.6), (-37.6, -6.4)]
    p = [
        # the west range: steep main roof, gabled dormers to the quadrangle, lower gables to Brownlow Hill
        ridge(-34, 0, -8.8, 2.2, 16.6, 22.2, 'a'),
        B(-31.5, 0, 2.2, 7.8, 0, 13.6),
        ridge(-27.1, -22.3, 0.5, 7.8, 13.6, 16.9, 'o'),
        ridge(-17.4, -12.8, 0.5, 7.8, 13.6, 17.0, 'o'),
        ridge(-8.6, -4.0, 0.5, 7.8, 13.6, 17.1, 'o'),
        ridge(-37.0, -31.0, -1, 7.8, 16.6, 19.7, 'o'),
        B(-37.6, -34, -6.4, 4, 0, 14.5),
        ridge(-32.6, -29.8, -8.9, -4, 16.6, 19.4, 'o', 12),
        ridge(-22.7, -19.7, -8.9, -4, 16.6, 19.9, 'o', 12),
        ridge(-13.5, -10.5, -8.9, -4, 16.6, 20.0, 'o', 12),
        ridge(-3.0, 0.0, -8.9, -4, 16.6, 20.0, 'o', 12),
        ridge(0.6, 7.6, -10.4, 0.5, 17.6, 21.1, 'o'),
        # the high cross range beside the clock tower
        ridge(7.6, 14.6, -8.6, 7.4, 19.0, 24.0, 'o'),
        # the corner block, its walls following the curve of the streets
        P(s.ring([(14.6, -11.4), (30.4, -11.4), (30.4, 4.4), (28.6, 6.0), (24.5, 6.9), (14.6, 7.4)]), 0, 18.9),
        ridge(15.2, 29.8, -11.2, 6.0, 18.9, 21.4, 'o', 18.9, 'hipped'),
        B(30.4, 33.7, -11.4, 1.6, 0, 13.4),
        ridge(14.4, 33.7, -18, -11.4, 18.7, 22.6, 'a'),
        # corner turret
        P(s.circle(30.3, 4.5, 2.5, 8), 0, 23.0),
        P(s.circle(30.3, 4.5, 2.5, 8), 23.0, 29.5, 6.5, 'cone'),
        # clock tower with its four corner turrets and spire
        B(0, 7.2, 0.4, 7.8, 0, 33.5),
        P(s.box(0.9, 6.3, 1.3, 6.9), 33.5, 48.3, 14.8, 'pyramidal'),
    ]
    for a, q in ((0.4, 0.8), (6.8, 0.8), (6.8, 7.4), (0.4, 7.4)):
        p.append(P(s.circle(a, q, 0.75, 8), 0, 34.4))
        p.append(P(s.circle(a, q, 0.75, 8), 34.4, 37.2, 2.8, 'cone'))
    return {'o': [s.ring(o)], 'p': p, 'v': 325,
            'g': ['..#........',
                  '..#........',
                  '.###....#..',
                  '.###....#..',
                  '.#.#...###.',
                  '.###.#.###.',
                  '.#########.',
                  '####.#.#.##',
                  '###########',
                  '##.#.#.#.##',
                  '##.#.#.#.##']}

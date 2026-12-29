"""Mondriaanhuis, Kortegracht 11, Amersfoort: Piet Mondriaan's birthplace, a long one-storey plastered front with a steep
tiled roof and four dormers on the canal, and behind it the later museum halls with flat roofs.

Sources: the national building register (building 0307100000313312: outline), 3DBAG (roof planes measured from the air,
2023), the AHN lidar surface and the national aerial (PDOK); photographs of the canal front (rijksmonumenten.nl, and
image-search copies of pictures on imusea.nl, wilmatakesabreak.nl, go-eat-do.com and others).
Measured: the outline and all roofs: the front's eaves at 5.9 m, its tiled slope up to 8.9 m, the hall behind at 9.7 m, the
glass slope down to 5.6 m, the terrace at 4.4 m; the four dormers' places and tops (7.9 m). Estimated: the dormers'
depth, and the foot of the glass strip along the back. The back was seen from the air only.
`along` runs from the back toward the canal (bearing 39); `out` runs along the canal to the right, south-east.
"""


def draw(h):
    s = h.site(39, 52.15475, 5.39037)
    part = h.part
    p = []

    def flat(ring, top):
        p.append(part(s.ring(ring), 0, top))

    def slope(ring, low, high, falls):
        q = part(s.ring(ring), 0, high, round(high - low, 2), 'skillion')
        q[5] = falls
        p.append(q)
    # the old front: the tiled slope toward the canal, a flat roof behind its top
    slope([(1.3, -11.9), (2.8, -11.6), (3.1, 0.4), (3.0, 11.5), (1.3, 11.2)], 5.9, 8.9, 39)
    flat([(1.3, 2.8), (1.3, -11.9), (-3.2, -12.8), (-5.8, -0.7), (-6.4, -0.8), (-7.1, 2.9), (-4.4, 3.7), (-4.0, 1.3)], 8.9)
    flat([(1.3, 2.8), (-4.0, 1.3), (-4.4, 3.7), (-4.8, 9.7), (-4.5, 9.7), (-0.3, 10.9), (1.3, 11.2)], 8.3)
    for o0, o1 in ((-9.5, -8.0), (-2.7, -1.2), (4.7, 6.0), (8.1, 9.5)):
        p.append(part(s.box(1.6, 2.95, o0, o1), 5.9, 7.9))
    # the museum hall, its glass slope to the garden and the glass strip along the back
    flat([(-18.4, -15.7), (-20.5, -4.4), (-6.3, -0.8), (-5.8, -0.7), (-3.2, -12.8)], 9.7)
    slope([(-6.3, -0.8), (-20.5, -4.4), (-21.5, -0.9), (-10.8, 1.9), (-7.1, 2.9)], 5.6, 9.7, 143)
    slope([(-18.4, -15.7), (-19.6, -15.9), (-21.7, -4.7), (-20.5, -4.4)], 7.0, 9.7, 230)
    flat([(-22.4, -6.0), (-20.9, -5.6), (-21.0, -3.9), (-22.8, -4.2)], 3.7)
    # the terrace over the garden room
    flat([(-7.1, 2.9), (-10.8, 1.9), (-11.7, 5.3), (-11.9, 5.6), (-10.9, 9.7), (-4.9, 10.0), (-4.8, 9.7), (-4.4, 3.7)], 4.4)
    o = [(3.0, 11.5), (3.1, 0.4), (2.8, -11.6), (-19.6, -15.9), (-20.9, -5.6), (-22.4, -6.0), (-22.8, -4.2), (-21.0, -3.9), (-21.5, -0.9),
         (-10.8, 1.9), (-11.9, 5.6), (-10.9, 9.7), (-4.9, 10.0), (-4.5, 9.7), (-0.3, 10.9)]
    mark = ['.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring(o)], 'p': p, 'v': 205, 'g': mark}

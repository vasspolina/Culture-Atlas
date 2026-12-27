"""Nelum Pokuna Mahinda Rajapaksa Theatre, Ananda Coomaraswamy Mawatha, Colombo (built by Yanjian Group, opened 2011).

A bowl of eight petals in glass and red slats, wider at each storey, with a stage house and a roof terrace standing inside
its open rim. The eight nodes where the petals meet and the tips between them follow Esri World Imagery and
OpenStreetMap's outline (way 232724407), which agree to about 3 m; the stage house, terrace and entrance canopy (way
1030984454) are placed from the same. 28 m is a published height (lakpura.com), taken here to the rim.
Scaled from photographs (Wikimedia Commons from the road; Love Sri Lanka from behind; Time Out from the air): the lean of
the bowl, the canopy at 9 m, the terrace at 22, the stage house at 27.5, the brick back at 11, the steps at 3. Those
are good to about 2 m.

`along` runs north, `out` runs east, from the middle of the bowl.
"""
import math


def draw(h):
    s = h.site(0, 6.910739, 79.863171)
    part, p = h.part, []

    def pt(r, deg):
        t = math.radians(deg)
        return (r * math.cos(t), r * math.sin(t))

    def petal(i, k, n=8):
        """The outer edge of petal i at scale k: a flat arc between two nodes 44 m out, its tip 49 m out."""
        (x0, y0), (x1, y1) = pt(44 * k, -13.5 + 45 * i), pt(44 * k, 31.5 + 45 * i)
        half, sag = math.hypot(x1 - x0, y1 - y0) / 2, 8.3 * k
        r = (half * half + sag * sag) / (2 * sag)
        m = 9 + 45 * i
        c = pt(49 * k - r, m)
        w = math.degrees(math.asin(half / r))
        return [(c[0] + pt(r, m - w + 2 * w * j / n)[0], c[1] + pt(r, m - w + 2 * w * j / n)[1]) for j in range(n + 1)]

    def bowl(k):
        return s.ring([q for i in range(8) for q in petal(i, k)[:-1]])

    # The body: slatted storeys, each a little wider than the one below.
    for k, z0, z1 in ((.82, 0, 3), (.85, 3, 6.4), (.885, 6.4, 9.8), (.915, 9.8, 13.2), (.94, 13.2, 16.6), (.96, 16.6, 20)):
        p.append(part(bowl(k), z0, z1))
    # The open rim: a thin glass wall round each petal, two more steps out.
    for k, z0, z1 in ((.98, 20, 24), (1, 24, 28)):
        for i in range(8):
            p.append(part(s.ring(petal(i, k) + petal(i, k - .025)[::-1]), z0, z1))
    # Inside it: the roof terrace with its round stage, and the stage house on the south-west.
    p.append(part(s.circle(-1, 0, 28, 40), 20, 22))
    p.append(part(s.arc(-4, -1, 15.5, 17.5, -40, 145), 22, 23.6))
    p.append(part(s.ring([(-12, -35), (-35, -20), (-20, -2), (3, -17)]), 20, 27.5))
    # The brick back of the stage, following the curve, and the glazed lean-to at its foot.
    p.append(part(s.arc(0, 0, 30, 43, 180, 272), 0, 11))
    p.append(part(s.arc(0, 0, 43, 47, 186, 250), 0, 3.4))
    # The entrance: a fan of steps between the ponds, and the canopy that reaches out over them.
    for r, z in ((66, .8), (62, 1.6), (58, 2.3), (54, 3)):
        p.append(part(s.arc(0, 0, 38, r, 31, 77), 0, z))
    p.append(part(s.arc(0, 0, 39, 56.5, 33, 77), 8.4, 9.4))
    for d in (40, 50, 60, 70):
        p.append(part(s.circle(*pt(46, d), .6, 6), 3, 8.4))
    # The smaller canopy on the south-east.
    p.append(part(s.arc(0, 0, 40, 54, 118, 134), 6, 6.8))

    # A lotus from the front: the wide rim, its open lattice, the slatted bowl drawn in towards the canopy and steps.
    mark = ['.###.#.###.',
            '#...#.#...#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '...........',
            '.#########.',
            '..#.....#..',
            '..#######..']
    return {'o': [bowl(1), s.arc(0, 0, 38, 66, 31, 77)], 'p': p, 'v': 235, 'g': mark}

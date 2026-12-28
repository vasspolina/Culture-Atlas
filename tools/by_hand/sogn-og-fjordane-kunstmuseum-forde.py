"""Sogn og Fjordane Kunstmuseum, Storehagen 1A, Forde: the art museum by C.F. Moller Architects, built 2006 to 2012 (the
architects' page): one crystal of white glass, folded in plan, whose roof rises to a point at the north-west corner.

The roof is one tilted plane with a fold down to a sunken terrace on the south-west. The ground floor is glass along
the west front, set in under the folded facade; a lift and stair box stands on the roof.

Sources: the architects' photographs, plans and elevation (their page; ArchDaily), the national 1 m lidar, OpenStreetMap's
outline. Measured: north-west corner 16.6 m, north-east corner 13.5, south side 16.6, terrace 12.8, its edge about 13.2, roof box 17.6.
Estimated: the glass ground floor's height (3.4 m) and depth. Left out: the lines of light and the joints in the facade.

Frame: h.site(90) at 61.45203, 5.856811: `along` runs east, `out` south, in metres.
"""


def draw(h):
    s = h.site(90, 61.4520299, 5.8568114)
    P, x, r = h.part, s.box, s.ring

    def slope(pts, top, fall, down):
        q = P(r(pts), 3.4, top, fall, 'skillion')
        q[5] = down
        return q
    nw, ne, e, se, sw, w = (-22.4, -3.5), (4.2, -2.2), (5, 4), (3, 27.4), (-23.8, 26.3), (-26.1, 14.8)
    fold, wt, st, em = (-7, 16.5), (-24.3, 6.2), (-6.6, 27), (4.1, 15)
    p = [
        P(r([nw, ne, e, se, sw, w, (-23.2, 12.6)]), 0, 3.4),
        slope([nw, ne, e, em, fold], 16.6, 3.1, 51),
        slope([fold, em, se], 16.6, 1.4, 51),
        P(r([fold, se, st]), 3.4, 16.6),
        slope([nw, fold, wt], 16.6, 3.6, 232),
        P(r([wt, fold, st, sw, w]), 3.4, 12.8),
        P(r([wt, w, sw, st, (-6.6, 26.6), (-23.5, 25.9), (-25.7, 14.8), (-23.9, 6.4)]), 12.8, 13.3),
        P(x(-3.5, 2.7, 12.5, 19.3), 14, 17.6),
    ]
    return {'o': [r([nw, ne, e, se, sw, w])], 'p': p, 'v': 128, 'g': [
        '....##.....',
        '...####....',
        '..#.##.##..',
        '.##.#.#.##.',
        '###.#.##.##',
        '##.##.###.#',
        '##.##.####.',
        '#.###.###.#',
        '#.###.##.##',
        '#####.....#',
        '#####.....#']}

"""Museum Yamato Bunkakan, Nara, by Isoya Yoshida (1960; renewed 2010): a long white hall with a lattice-tiled base, a square gallery behind.

The front hall faces a gravel court; a short link leads to the gallery, whose roof rises to a small open court planted with bamboo.
Architect and years from BELCA's prize sheet (22nd prize). From frontal photographs (the museum's site), views of the approach
(museum.or.jp) and two aerial pictures, from which the plan is taken: OpenStreetMap's outline lies up to 3 m off them. Estimated
from the front photograph, with the roof's 57 m as scale: roof 9 m, canopy 4.2 m. The gallery and the link are known only from the
air and from inside: 6 m at the eaves, 8.4 m at the court and 5 m are guesses; the ground, which falls to the pond, is drawn flat.
`along` runs 36.1 degrees (north-east), `out` runs south-east, from the gravel court to the pond.
"""


def draw(h):
    s = h.site(36.1, 34.6955, 135.75655)

    def slope(pts, falls):
        return [[s.ring(pts)], 5.7, 8.4, 2.4, 'skillion', falls, 0]

    w, e, n, f = -16, 13, 4, 34.2                     # the gallery's eaves
    a, b, c, d = -6.6, .4, 15.8, 22.4                 # its court
    p = [
        # The front hall, its roof slab, the canopy over the door and the lower wall on either side of it.
        h.part(s.box(-28.3, 22.3, -20, -8), 0, 8.3),
        h.part(s.box(-31.5, 25.5, -22.7, -6.5), 8.3, 9),
        h.part(s.box(-31, 2.5, -22.6, -20), 3.8, 4.2),
        h.part(s.box(-28.3, -6.8, -20.5, -20), 0, 3.8),
        h.part(s.box(0, 22.3, -20.5, -20), 0, 4.2),
        # The link.
        h.part(s.box(-7.5, 3.5, -8, 5.5), 0, 5),
        # The gallery around its court.
        h.part(s.box(w + 1.6, a, n + 1.6, f - 1.6), 0, 5.8),
        h.part(s.box(b, e - 1.6, n + 1.6, f - 1.6), 0, 5.8),
        h.part(s.box(a, b, n + 1.6, c), 0, 5.8),
        h.part(s.box(a, b, d, f - 1.6), 0, 5.8),
        slope([(w, n), (e, n), (b, c), (a, c)], 306.1),
        slope([(w, f), (e, f), (b, d), (a, d)], 126.1),
        slope([(w, n), (w, f), (a, d), (a, c)], 216.1),
        slope([(e, n), (e, f), (b, d), (b, c)], 36.1),
    ]
    o = [(-31.5, -22.7), (25.5, -22.7), (25.5, -6.5), (3.5, -6.5), (3.5, n), (e, n), (e, f), (w, f), (w, n), (-7.5, n), (-7.5, -6.5), (-31.5, -6.5)]
    mark = ['###########',
            '.#########.',
            '.####.#.##.',
            '.#########.',
            '....#######',
            '.#.#...#.#.',
            '.##.#.#.##.',
            '.#.#...#.#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 140, 'g': mark}

"""Musee Ernest Cognacq, 13 avenue Victor Bouthillier, Saint-Martin-de-Re: the Hotel de Clerjotte, a mansion of the late 15th century, and a
contemporary wing beside it; the museum moved in in 1969 (iledere.com, lonelyplanet.fr).

A steep slate house between a paved court and a garden, with an eight-sided stair tower under a pointed slate roof, a small square-topped
stair tower at the other end, an open gallery and an arcade down the two sides of the court, a many-sided corner tower on the street and a
court wall. The new wing is one long quarter-vault of glass and metal that curves down to the side street.
Plan: OpenStreetMap's outlines (the cadastre), confirmed by the IGN aerial. Measured (IGN LiDAR HD, surface less terrain): house 8 m at the
eaves and 14.6 m at the ridge, west stair tower 12.3 m, west block 9.8 m, corner tower 10 m, gallery 7.4 m, arcade 6 m, garden pavilions
6.9 m and 4.2 m, the vault 5.4 m at its high side. The lidar has a gap at the pointed tower: its height (18 m, eaves 12.3 m) is estimated
from photographs, and so is the court wall (2.7 m).
Left out: the houses west of the gallery on the street.
`along` runs east (bearing 87), `out` south, from the street to the garden, from 46.2052 N, 1.3652 W.
"""


def draw(h):
    s = h.site(87, 46.2052, -1.3652)
    b, r = s.box, s.ring
    lean = lambda pts, top, roof, d: h.part(r(pts), 0, top, roof, 'skillion')[:5] + [d, 0]
    # The vault: strips between lines that run the length of the wing, falling to the east.
    line = lambda f: ((11.3 + 7.5 * f, -28.9), (9 + 7.8 * f, 46.8))
    def strip(f0, f1, hi, lo):
        a, c = line(f0), line(f1)
        return lean([a[0], c[0], c[1], a[1]], hi, hi - lo, 87)
    corner = [(4, -32.8), (4.6, -34), (6.5, -35), (9.1, -34.4), (10.5, -32.5), (10.8, -29.8), (8.6, -28.4), (5, -29.2), (3.7, -31.2)]
    p = [h.part(b(-10.6, 5.7, -13.8, -5.2), 0, 14.6, 6.6, 'gabled'),                             # the house
         h.part(s.circle(8, -15.6, 2.9, 8), 0, 12.3),                                              # stair tower
         h.part(s.circle(8, -15.6, 3.1, 8), 12.3, 18, 5.7, 'cone'),
         h.part(b(-16.4, -10.6, -17, -5.8), 0, 9.8, 1.6, 'hipped'),                                # west block
         h.part(s.circle(-12.2, -17.3, 2.1, 6), 0, 12.3, .9, 'cone'),
         lean([(-14.1, -33.1), (-10.6, -33.1), (-10.5, -18), (-14.1, -18)], 7.4, 1.9, 87),           # gallery
         h.part(r(corner), 0, 10, .8, 'cone'),
         lean([(8, -28.7), (11.2, -28.7), (11.2, -17.5), (8, -17.5)], 6.1, .8, 267),                 # arcade
         h.part(r([(5.7, -12.6), (11.2, -13.1), (10, -6.1), (5.7, -6.1)]), 0, 3.2),
         h.part(b(-22.7, -11.7, -6, 7.6), 0, 6.9, 1.7, 'hipped'),                                  # garden pavilions
         h.part(b(3.9, 9.9, -6.1, 7.4), 0, 4.2, .7, 'gabled'),
         h.part(b(-10.6, 4, -33.2, -32.7), 0, 2.7),
         strip(0, .3, 5.4, 5.1), strip(.3, .6, 5.1, 4.1), strip(.6, .85, 4.1, 2.3), strip(.85, 1, 2.3, .1)]
    # From the street: the arc of the glass wing, the pointed tower, the corner tower, the gallery.
    mark = ['...#.......',
            '...#.......',
            '..###......',
            '..###.###..',
            '.###.#####.',
            '..########.',
            '..###.#.##.',
            '..####.####',
            '.#########.',
            '#.####.####',
            '#.#########']
    o = [(-22.8, -6), (-16.4, -6), (-16.4, -18.8), (-14.1, -18.8), (-14.1, -33.1), (4, -33.2), (6.5, -35), (9.1, -34.4), (11, -32.3), (11.3, -28.9),
         (18.8, -28.8), (18.9, -5.2), (16.8, 46.8), (9, 46.8), (10.1, 7.7), (3.9, 7.4), (3.9, -5.1), (-11.8, -5.3), (-11.7, 7.6), (-22.5, 7.7)]
    return {'o': [r(o)], 'p': p, 'v': 210, 'g': mark}

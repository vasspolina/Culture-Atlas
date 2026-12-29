"""Buchheim Museum der Phantasie, in a park above Lake Starnberg: Behnisch Architekten, 2001, extended by the same office with an
exhibition hall, workshops and a larger cafe, opened on 4 December 2026 (buchheimmuseum.de, behnisch.com, zueblin.de).

A long glazed spine runs down the slope to the lake and out on a footbridge high above the shore. Flat white roofs lie over it like
loose sheets, each wider than the walls below: two halls on the north, the entrance wing on the west, a tall timber box on the
middle, a lower timber house near the lake, a round cafe on the meadow. The extension fills the north-east corner: a lower storey
with a green roof and, set back on it, the new hall with a terrace on its roof, level with the footbridge.

Measured: roof outlines and heights of the building of 2001 (Bavaria's open 20 cm aerial and surface model): halls and spine 10.9 m,
timber box 21.2, house by the lake 13.9, cafe 7.2, footbridge 7.4 and 97 m from the middle. OpenStreetMap's outline lies about
2.5 m too far west and has no extension. The extension, the cafe's new outer roof, the walls under the roofs and the columns
come from the architects' plans, fitted to the measured roofs to within 0.7 m; no photograph of the finished
extension was found. Estimated: its heights (3.3 and 7.0 m, from the storey levels), all slab depths, the timber box's walls.
Heights are above the ground at the lake end. The meadow and cafe really lie 3.3 m higher, the entrance on the west 7, and the
lake 6 m lower. Left out: the earth-covered carport on the north-west, rails, stairs, sun slats, roof plant.

`along` runs east-north-east (bearing 62.9) down to the lake, `out` runs south-south-east to the meadow.
"""


def draw(h):
    s = h.site(62.9, 47.8727, 11.2885)
    b, r, part = s.box, s.ring, h.part
    R = 10.9    # the wide roof over halls, spine and entrance wing
    wide = [(-36.2, -32.1), (15.3, -32.1), (15.3, -23.3), (38.8, -23.3), (38.8, -6.8), (62.2, -6.8), (62.2, 1.3), (45.8, 1.3), (45.8, 11.8),
            (31.7, 11.8), (31.7, 1.6), (-13.4, 1.6), (-13.4, 7.2), (-47.5, 7.2), (-47.5, -9.1), (-36.2, -9.1)]
    # Walls: west hall, east hall, spine, entrance wing; the wide roof on them.
    p = [part(b(-35.4, 6.7, -31.3, -4.8), 0, 10.1),
         part(b(6.7, 35.2, -22.5, -4.8), 0, 10.1),
         part(b(-14.5, 41.8, -4.8, 1.0), 0, 10.1),
         part(b(-45.5, -14.5, -8.2, 5.2), 0, 10.1),
         part(r(wide), 10.1, R)]
    # The skylights over the two halls.
    p += [part(b(-34.1, -20.8, o, o + 3.6), R, R + .5) for o in (-29.6, -24.9, -20.3, -15.8, -11.3)]
    p += [part(b(a, a + 3.8, -21.0, -12.4 if a < 8 else -6.8), R, R + .5) for a in (7.6, 12.1, 16.6, 21.2, 25.7, 30.3)]
    # The timber box: walls, roof, balconies on the south-west corner, towards the lake and along the north.
    p += [part(b(-19.5, -1.0, -14.0, -1.2), R, 20.5),
          part(b(-20.5, 2.0, -15.0, 0), 20.5, 21.2),
          part(b(-22.0, -14.0, -5.2, .8), 17.0, 17.9),
          part(b(-1.0, 11.8, -12.3, -8.7), 17.2, 18.1),
          part(b(-19.5, -3.0, -16.8, -14.0), 18.2, 19.1)]
    # The house by the lake: lower storey, deck, middle storey, top storey, roof.
    p += [part(b(22.4, 41.8, 1.0, 8.0), 0, 6.2),
          part(b(19.8, 48.6, -4.8, 9.0), 6.2, 7.1),
          part(b(22.2, 41.8, 1.0, 5.4), 7.1, 10.1),
          part(b(22.2, 41.8, -4.0, 5.4), R, 13.2),
          part(b(19.6, 45.1, -5.1, 6.7), 13.2, 13.9)]
    # The footbridge on its pairs of columns.
    p.append(part(b(45.0, 97.3, -5.2, -.4), 6.2, 7.4))
    p += [part(s.circle(a, o, .4, 8), 0, 6.2) for a in (50.7, 59.3, 72.0, 84.0) for o in (-4.2, -1.6)]
    # The cafe: the round room and the lower roof laid around it.
    p += [part(s.circle(1.2, 4.8, 9.7), 0, 7.2),
          part(s.arc(.5, 5.5, 9.0, 12.1, -18, 198, 30), 6.1, 6.8)]
    # The extension: lower storey and its roof, the hall, its roof terrace, the bridge to the spine.
    p += [part(r([(15.5, -32.1), (49.6, -32.1), (49.6, -15.2), (45.6, -15.2), (45.6, -6.8), (35.2, -6.8), (35.2, -22.5), (15.5, -22.5)]), 0, 2.5),
          part(r([(17.5, -34.6), (30.0, -34.6), (30.0, -33.4), (50.9, -33.4), (50.9, -14.1), (46.8, -14.1), (46.8, -6.8), (35.2, -6.8), (35.2, -22.5),
                  (17.5, -22.5)]), 2.5, 3.3),
          part(r([(19.8, -32.1), (44.9, -32.1), (44.9, -18.2), (35.2, -18.2), (35.2, -22.5), (19.8, -22.5)]), 3.3, 6.2),
          part(r([(17.2, -32.2), (47.4, -32.2), (47.4, -16.3), (38.4, -16.3), (38.4, -6.8), (35.2, -6.8), (35.2, -24.7), (17.2, -24.7)]), 6.2, 7.0)]
    o = [r([(-47.5, -9.1), (-36.2, -9.1), (-36.2, -32.1), (17.5, -32.1), (17.5, -34.6), (30.0, -34.6), (30.0, -33.4), (50.9, -33.4), (50.9, -14.1),
            (46.8, -14.1), (46.8, -6.8), (62.2, -6.8), (62.2, -5.2), (97.3, -5.2), (97.3, -.4), (62.2, -.4), (62.2, 1.3), (48.6, 1.3), (48.6, 9.0),
            (45.8, 9.0), (45.8, 11.8), (31.7, 11.8), (31.7, 9.0), (19.8, 9.0), (19.8, 1.6), (12.0, 1.6), (12.6, 5.5), (11.0, 11.5), (6.6, 16.0), (.5, 17.6),
            (-5.6, 16.0), (-10.0, 11.5), (-11.6, 5.5), (-11.0, 1.6), (-13.4, 1.6), (-13.4, 7.2), (-47.5, 7.2)])]
    # Its mark: the timber box, the roofs lying over the slope, the footbridge on its columns.
    mark = ['.######....',
            '..####.....',
            '..####.....',
            '..####.###.',
            '#########..',
            '.#.#.#.##..',
            '###########',
            '.#.#.##.#.#',
            '.######.#.#',
            '........#.#',
            '........#.#']
    # From the meadow on the south-east: the stacked roofs, the cafe, the bridge going out to the lake.
    return {'o': o, 'p': p, 'v': 318, 'g': mark}

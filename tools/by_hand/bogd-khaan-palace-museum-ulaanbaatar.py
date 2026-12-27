"""Bogd Khaan Palace Museum, Ulaanbaatar: the walled temples and gates of the Winter Palace, and the house beside them.

From the south, on one axis: an open timber archway, the great gate with its tiers of green roofs, a gate hall with a
small pavilion on its roof, a grey hall with a tower over the middle, and a two-storey library with a lantern on top.
Long low halls close the sides of the two courts. East of the axis stands the two-storey white house with a hipped
roof, with the museum shop's low wing south of it.

Measured: the footprints and the walls (OpenStreetMap; the gate hall and one pavilion from an Esri satellite image).
Estimated: every height, scaled from photographs of each front (Flickr, seen from the south) on the mapped width of
that building. The house was seen only behind the wall and from above, so its heights are the least certain; the
long side halls were seen only from above and in part. Of the outer wall only the south front is
drawn. The gers, sheds and new store in the grounds are left out.

`along` runs with the fronts, roughly east; `out` runs south, toward the visitor, both from the record's pin.
"""

def draw(h):
    s = h.site(79.5)
    p, o = [], []

    def box(a, w, c, d, base, top, roof=0, shape=''):
        """A block w wide and d deep, centred on (a, c)."""
        p.append(h.part(s.box(a - w / 2, a + w / 2, c - d / 2, c + d / 2), base, top, roof, shape))

    def foot(a, w, c, d):
        o.append(s.box(a - w / 2, a + w / 2, c - d / 2, c + d / 2))

    X = -49.6     # the axis of the temples

    # the open archway: four posts, a high roof between two lower ones
    foot(-51.2, 14.9, 58.1, 6.9)
    for a in (-5, -2.3, 2.3, 5):
        box(-51.2 + a, .7, 58.1, 2.2, 0, 3.7 if abs(a) > 3 else 5)
    for a in (-4.8, 4.8):
        box(-51.2 + a, 5.4, 58.1, 5, 3.5, 5.1, 1.2, 'hipped')
    box(-51.2, 8.6, 58.1, 6, 4.9, 6.9, 1.4, 'hipped')

    # the great gate: three doorways, two tiers of roof at the sides, three in the middle
    foot(-51.7, 21.3, 33.9, 6.6)
    box(-51.7, 17.5, 33.9, 3.4, 0, 4)
    for a in (-6.8, 6.8):
        box(-51.7 + a, 7.7, 33.9, 6.4, 3.9, 5.2, 1.1, 'hipped')
        box(-51.7 + a * .9, 5, 33.9, 3.2, 5.0, 5.7)
        box(-51.7 + a * .9, 6.6, 33.9, 5, 5.6, 7, 1.2, 'hipped')
    box(-51.7, 6, 33.9, 3.6, 4, 9)
    box(-51.7, 9.7, 33.9, 6.8, 5.8, 7, 1, 'hipped')
    box(-51.7, 8.9, 33.9, 5.8, 7.3, 8.4, .9, 'hipped')
    box(-51.7, 7.7, 33.9, 4.8, 8.7, 10, 1.1, 'hipped')

    # the gate hall: a verandah, a terrace on its roof, a small pavilion on that
    foot(-49.5, 17, 21.3, 10)
    box(-49.5, 13.6, 21.3, 6.6, 0, 3.6)
    for a in (-7.6, -4.6, -1.6, 1.6, 4.6, 7.6):
        for c in (-4.2, 4.2):
            box(-49.5 + a, .35, 21.3 + c, .35, 0, 3.6)
    box(-49.5, 17, 21.3, 10, 3.5, 5, 1.4, 'mansard')
    box(-49.5, 5, 21.3, 3.8, 5, 7)
    box(-49.5, 7.4, 21.3, 6, 6.8, 8.9, 1.9, 'hipped')

    # the grey hall with the tower
    foot(-48.2, 23.2, -20.9, 10.6)
    box(-48.2, 20.6, -20.9, 7.6, 0, 3.6)
    box(-48.2, 23.2, -20.9, 10.6, 3.5, 5.8, 2.2, 'hipped')
    for a in (-4.4, -1.5, 1.5, 4.4):
        box(-48.2 + a, .35, -13.4, .35, 0, 3.4)
    box(-48.2, 10, -14.7, 4.4, 3.3, 4.9, 1.4, 'hipped')
    box(-48.2, 4.4, -20.9, 4.4, 5, 8.1)
    box(-48.2, 7.4, -20.9, 7, 7.9, 9.5, 1.5, 'hipped')

    # the library: two storeys in the middle, one at the sides, a lantern on the ridge
    foot(-48.6, 29, -59.8, 10.8)
    for a in (-10.8, 10.8):
        box(-48.6 + a, 6.8, -59.8, 7.6, 0, 3.1)
        box(-48.6 + a, 7.6, -59.8, 10, 3, 5, 1.9, 'gabled')
    box(-48.6, 13.4, -59.8, 7.4, 0, 6.2)
    box(-48.6, 15.4, -59.8, 10.8, 3, 3.9, .8, 'mansard')
    for a in (-6.6, -3.9, -1.4, 1.4, 3.9, 6.6):
        box(-48.6 + a, .35, -55.6, .35, 0, 6.1)
    box(-48.6, 15.6, -59.8, 10.4, 6, 7.9, 1.8, 'hipped')
    box(-48.6, 1.8, -59.8, 1.8, 7.4, 9.1)
    box(-48.6, 3.2, -59.8, 3.2, 9, 10, .9, 'hipped')

    # the halls along the sides of the two courts, and the small pavilions
    for a, w, c, d in ((-30.5, 7, -5, 13.5), (-66.6, 7.1, -4.4, 11.7), (-30.5, 6.5, -41.7, 20.3), (-67, 6.7, -41.4, 19.7)):
        foot(a, w, c, d)
        box(a, w - 1.2, c, d - 1.2, 0, 3.1)
        box(a, w, c, d, 3, 4.8, 1.7, 'gabled')
    for a, w, c, d in ((-26.2, 5.2, 53.3, 6.7), (-75.3, 5.1, 52.7, 6.7), (-17.5, 5, -39.4, 12)):
        foot(a, w, c, d)
        box(a, w - 1.4, c, d - 1.4, 0, 2.9)
        box(a, w, c, d, 2.8, 4.6, 1.7, 'hipped')

    # the white house, and the shop
    foot(-3.3, 13.2, -3.1, 31.3)
    box(-3.3, 13.2, -3.1, 31.3, 0, 10, 2.8, 'hipped')
    foot(-.7, 8.7, 22.4, 19.4)
    box(-.7, 8.7, 22.4, 19.4, 0, 5, 1.6, 'gabled')

    # the walls round the courts
    def wall(*pts):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
            e, f = -(y1 - y0) / n * .25, (x1 - x0) / n * .25
            t = h.site(0)     # these are east and north of the pin
            p.append(h.part(t.ring([(y0 + f, x0 + e), (y1 + f, x1 + e), (y1 - f, x1 - e), (y0 - f, x0 - e)]), 0, 2.5))
    wall((-53, -31.4), (-65, -33.7), (-68.7, -14.2))
    wall((-36.6, -28.3), (-22.6, -25.6), (-26.3, -6.5))
    wall((-28.5, 5.5), (-32.5, 26.3))
    wall((-70.9, -2.7), (-74.9, 18.2))
    wall((-72.9, 8), (-62.7, 10))
    wall((-39.7, 13.8), (-30.5, 15.6))
    wall((-36.3, 46.1), (-41.5, 73.4), (-83.9, 65.4), (-78.6, 37.7))
    wall((-55, -44.3), (-96.8, -52.4))
    wall((-34.2, -40.5), (-3.7, -34.3), (1.1, -32.6))
    return {'o': o, 'p': p, 'v': 349.5, 'g': [
        '....###....',
        '...#####...',
        '....###....',
        '..#######..',
        '.#.#####.#.',
        '###########',
        '.#..###..#.',
        '.#.#...#.#.',
        '.#.#...#.#.',
        '.#.#...#.#.']}

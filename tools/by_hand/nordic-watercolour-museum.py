"""Nordic Watercolour Museum (Nordiska Akvarellmuseet), Skärhamn, by Niels Bruun and Henrik Corfitsen, opened in 2000.

One long red timber house on the edge of the sound, along the quay, under a single zinc roof that is steep and short on
the land side and long and shallow towards the water. At the south end the roof runs out on thin posts over the glazed
restaurant; at the north end the water side of the house stands a little further out than the land side.

Plan: OpenStreetMap's outline (104.5 x 19.7 m), whose size agrees with a satellite picture. No open height survey was
found. Heights are measured in three photographs whose cameras were solved from the plan, one of them taken from the
hill behind and showing both ends (land-side eaves 7.4, ridge 9.9, water-side eaves 6.8 m); the two from the ground
gave up to a metre more at the ridge (10.3 and 10.7), so eaves 7.6, ridge 10.0 and 6.6 are used, above the quay.
The length of the restaurant's recess (16 m), its depth and the canopy over the entrance are read off photographs and
good to about 1.5 m. Left out: the five artists' studios across the water, the deck, the roof vents and the flue.

`along` runs north-north-east from the south end, `out` from the water side towards the land.
"""


def draw(h):
    b = 17.43
    s = h.site(b, 57.987681, 11.5395)
    part, box = h.part, s.box
    low, ridge, eave, top_at, wide = 6.6, 10.0, 7.6, 16.7, 19.7
    z = lambda o: round(low + (ridge - low) * o / top_at, 2)     # the long slope's height
    p = []

    def slope(a0, a1, o0, o1, base, lo, hi, down):
        q = part(box(a0, a1, o0, o1), base, hi, round(hi - lo, 2), 'skillion')
        q[5] = down
        p.append(q)

    water, land = b + 270, b + 90
    # The house: the long slope to the water, the short one to the land.
    slope(16, 101.6, 0, top_at, 0, low, ridge, water)
    slope(1.9, 16, 3, top_at, 0, z(3), ridge, water)
    slope(1.9, 101.6, top_at, wide, 0, eave, ridge, land)
    slope(101.6, 104.5, 0, 15.2, 0, low, z(15.2), water)
    # The roof running out over the restaurant's terrace, and its posts.
    slope(0, 16, 0, 3, low - .5, low, z(3), water)
    for k in range(4):
        o0, o1 = 3 + 2.85 * k, 3 + 2.85 * (k + 1)
        slope(0, 1.9, o0, o1, round(z(o0) - .5, 2), z(o0), z(o1), water)
    for a, o in ((.3, .3), (8, .3), (15.7, .3), (.3, 7), (.3, 13.4)):
        p.append(part(box(a - .15, a + .15, o - .15, o + .15), 0, round(z(o) - .5, 2)))
    # The canopy over the entrance on the land side.
    p.append(part(box(12, 28, wide, 23.2), 3.1, 3.5))
    outer = s.ring([(0, 0), (104.5, 0), (104.5, 15.2), (101.6, 15.2), (101.6, wide), (1.9, wide), (1.9, 14.4), (0, 14.4)])
    # Its mark: the south end, the roof rising from the thin posts to the ridge, then falling to the land.
    mark = ['........#..',
            '......####.',
            '....#######',
            '..#########',
            '######.####',
            '#..#.#.####',
            '#..#.#.####',
            '#..#.#.####',
            '###########']
    # From the shore to the south-east, looking north-west.
    return {'o': [outer], 'p': p, 'v': 335, 'g': mark}

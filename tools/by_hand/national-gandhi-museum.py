"""National Gandhi Museum, Rajghat, New Delhi (opened here in 1961): a red two-storey building with flat roofs that
bends twice round its garden, with a stone portal in the middle of its long north-east front.

The plan is traced from the Esri aerial, roofs, light shafts and porches, and set back to the ground by the lean of the
walls in it; OpenStreetMap's outline has the same shape within 2 to 3 m. The front is from photographs of the portal
(mkgandhi.org), of the forecourt along the front (Flickr) and of the view from the gate. No height is published: a man in
the doorway gives the portal, 6 m wide and 5.5 m high, and the wall above it, about 8 m. The heights of the west block,
the hall to the south-west and the light shafts are estimates from their shadows and visible walls. The garden side is
known only from above.
Points are metres east and north of 28.6389083, 77.2459111, read off the aerial.
"""
import math


def draw(h):
    lat, lon = 28.6389083, 77.2459111
    k = math.cos(math.radians(lat)) * 111320
    p = []

    def g(x, y):
        """A point of the aerial (17.54 pixels to the metre), brought down from the roof to the ground."""
        return (x - 694.7) / 17.54 + 1.8, (463 - y) / 17.54 - 2.6

    def ring(pts):
        r = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in (g(*q) for q in pts)]
        return r + r[:1]

    def add(pts, base, top):
        p.append(h.part(ring(pts), base, top))

    def slab(x, y, along, across, base, top, tilt=50.0):
        """A box on the long front's bearing (tilt: its fall on the page), or square to the page with tilt 0."""
        c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        w, d = along * 17.54 / 2, across * 17.54 / 2
        add([(x + a * c - b * s, y + a * s + b * c) for a, b in ((-w, -d), (w, -d), (w, d), (-w, d))], base, top)

    west = [(95, 283), (262, 288), (262, 375), (95, 370)]
    main = [(235, 128), (575, 155), (628, 180), (1045, 655), (1066, 680), (1066, 1040), (975, 1040), (975, 997), (830, 997),
            (830, 890), (722, 885), (712, 705), (690, 668), (610, 706), (530, 620), (555, 530), (600, 470), (485, 330),
            (455, 295), (360, 290), (275, 290), (278, 222), (235, 220)]
    hall = [(530, 618), (433, 710), (530, 802), (688, 668), (640, 600)]
    # The three galleries in one bent range, the hall to the south-west, the low west block and the link to it.
    add(main, 0, 8.0)
    add(hall, 0, 8.5)
    add(west, 0, 6.0)
    add([(262, 290), (362, 290), (362, 368), (262, 368)], 0, 5.0)
    # The projecting band and parapet along the front and the east end.
    add([(628, 176), (640, 166), (1056, 640), (1045, 655)], 6.9, 8.4)
    add([(235, 128), (575, 155), (575, 167), (235, 140)], 8.0, 8.5)
    add([(1054, 680), (1066, 680), (1066, 1040), (1054, 1040)], 8.0, 8.5)
    # The entrance portal: two stone piers and the slab over them; behind it the recessed door.
    slab(856.5, 396, 2.0, 2.7, 0, 5.0)
    slab(903.5, 452, 2.0, 2.7, 0, 5.0)
    slab(880, 424, 6.4, 2.9, 5.0, 5.6)
    slab(873, 430, 2.4, 0.5, 0, 5.0)
    # The two smaller porches at the ends of the front.
    slab(655, 166, 5.4, 3.2, 0, 5.2)
    slab(1075, 667, 4.2, 4.2, 0, 6.5)
    # The glazed roofs over the two inner courts.
    add([(490, 330), (530, 302), (602, 388), (572, 420)], 8.0, 8.5)
    add([(783, 655), (815, 630), (885, 712), (880, 755)], 8.0, 8.5)
    # Light shafts on the roof.
    for x, y in ((620, 278), (685, 347), (878, 560), (932, 627)):
        slab(x, y, 2.0, 3.2, 8.0, 8.9)
    for x, y in ((297, 180), (437, 183)):
        slab(x, y, 1.7, 3.2, 8.0, 8.9, 5.0)
    for x, y in ((1018, 828), (1018, 975)):
        slab(x, y, 3.4, 1.7, 8.0, 8.9, 0.0)
    outline = [(95, 283), (262, 288), (278, 222), (235, 220), (235, 128), (575, 155), (628, 180), (1045, 655), (1066, 680),
               (1066, 1040), (975, 1040), (975, 997), (830, 997), (830, 890), (722, 885), (712, 705), (690, 668), (530, 802),
               (433, 710), (530, 618), (555, 530), (600, 470), (455, 295), (362, 290), (362, 368), (95, 372)]
    return {
        'o': [ring(outline)],
        'p': p,
        'v': 235,
        'g': ['###########',
              '#.#.###.#.#',
              '###########',
              '...........',
              '.#########.',
              '.###...###.',
              '.##..#..##.',
              '.##.###.##.',
              '.##.###.##.',
              '.##.###.##.',
              '###########'],
    }

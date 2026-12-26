"""Korea National Maritime Museum, Yeongdo, Busan (Junglim Architecture, 2012).

One great hull shaped like a drop of water: a small foot on a raised plaza, walls that lean out on every side, and a white
rim round a sunken roof court. A long glass wing runs from its narrow end to the north, and an arcaded base carries the plaza.
Sources: OpenStreetMap's outline and its wing, the Esri aerial (the rim's true shape, the oval court, the plant and drums on
the roof, the plaza's edge and stair), and photographs from the south-west, the quay and the air (junglim.com/en/?p=2241;
Wikipedia, "National Maritime Museum in Busan, South Korea.jpg"). Measured: the plan of rim, wing and court;
the rim is set midway between the aerial, which leans, and OpenStreetMap's outline, 6 m apart from each. No height was found
published: they are estimated by proportion to the rim's length, counted from the quay: plaza 5 m, rim 29 to 33 m, plant
35.5 m, wing 15 m. The foot is estimated the same way from the photograph of the south-west side.
`along` runs south-south-east with the hull's long axis, `out` west-south-west to the entrance side, from the pin.
"""


def draw(h):
    s = h.site(150.7, 35.0787, 129.08)
    part = h.part
    p = []

    def en(e, n):
        """A point given in metres east and north of the pin, read off the aerial."""
        return s.of([s.lon + e / s.k, s.lat + n / 111320])

    # The plaza the hull stands on, open as an arcade to the quay, and the wide stair that climbs to it from the street.
    p.append(part(s.ring([en(*q) for q in ((-12, 89), (8, 89), (49, 20), (84, -52), (-2, -100), (-34, -80), (-44, -40), (-38, 12), (-22, 52))]), 0, 5.0))
    for k in range(5):
        x, y = -36.5 - 4.3 * k, -70 - 3.2 * k
        p.append(part(s.ring([en(x - 3, y + 16), en(x + 3, y + 16), en(x + 9, y - 14), en(x + 3, y - 14)]), 0, 4.2 - 0.8 * k))
    # The hull: the rim's outline drawn in toward the foot, in twelve slices.
    rim = [en(e + 6, n + 5) for e, n in ((-28.5, 20), (-24, 25), (4, 37.5), (11, 38.3), (19, 35), (27, 28), (34, 18), (63, -36), (65, -45), (63, -54), (57, -62),
                                          (46, -70.5), (4, -89.5), (-3, -90), (-9, -85), (-12, -78), (-26, -44), (-30.5, -15), (-30.5, 10))]
    ra, rb = min(a for a, o in rim), max(a for a, o in rim)
    rc, rd = min(o for a, o in rim), max(o for a, o in rim)

    def slice_(t):
        a0, a1, o0, o1 = ra + 33 * (1 - t), rb - 19 * (1 - t), rc + 20 * (1 - t), rd - 20 * (1 - t)
        return [(a0 + (a - ra) / (rb - ra) * (a1 - a0), o0 + (o - rc) / (rd - rc) * (o1 - o0)) for a, o in rim]
    n = 12
    for k in range(n):
        p.append(part(s.ring(slice_((k + 0.5) / n)), 5.0 + 24.0 * k / n, 5.0 + 24.0 * (k + 1) / n))
    # The white rim round the sunken court.
    p.append(part(s.ring(slice_(1.0)), 29.0, 30.0))
    ca, co = en(17.5, -22)
    band = part(s.ring(slice_(1.0)), 30.0, 33.0)
    band[0].append(s.ring([(ca + 36 * c, co + 29 * d) for c, d in ((1, 0), (.924, .383), (.707, .707), (.383, .924), (0, 1), (-.383, .924), (-.707, .707), (-.924, .383),
                                                                   (-1, 0), (-.924, -.383), (-.707, -.707), (-.383, -.924), (0, -1), (.383, -.924), (.707, -.707), (.924, -.383))]))
    p.append(band)
    # On the roof: the plant in its frame, two drums, the raised lights at the south corner.
    a, o = en(3, -42)
    p.append(part(s.box(a - 8, a + 8, o - 6, o + 6), 30.0, 35.5))
    for q in ((28, -8), (32, -34)):
        a, o = en(*q)
        p.append(part(s.circle(a, o, 4.8, 18), 30.0, 34.0))
    a, o = en(7, -63)
    p.append(part(s.box(a - 5, a + 5, o - 8, o + 8), 33.0, 34.2))
    # The wing to the north: glass over the arcade, with a raised end, meeting the hull.
    p.append(part(s.ring([(-79.7, -34.7), (-77.8, -46.7), (-8, -35.4), (-10, -23.4)]), 5.0, 15.0))
    p.append(part(s.ring([(-78, -35.6), (-76.4, -45.4), (-62, -43.1), (-63.6, -33.3)]), 15.0, 18.0))
    # The hull from the south-west: plant on the roof, the wide rim, the walls leaning in, the great window.
    mark = ['....###....',
            '###########',
            '###########',
            '.#########.',
            '..###...#..',
            '...#...#...',
            '...#...#...',
            '###########']
    return {'o': [s.ring(rim)], 'p': p, 'v': 61, 'g': mark}

"""Musée des Confluences, 86 quai Perrache, Lyon (Coop Himmelb(l)au; competition 2001, built 2006-2014, opened 20 Dec 2014).

The building at the southern tip of the Presqu'île between the Rhône (east) and the Saône: a concrete base, the
"Crystal", a glass entrance hall that rises from the town side in the north, and the "Cloud", the steel-clad
exhibition body raised on pillars over the southern half. Under the Cloud, the "gravity well" funnel comes down to the base.
Sources: the architects' project page and French Wikipedia (190 m long, 90 m wide, 41 m high, published); press texts
giving the Crystal's glass as 33 m high; Wikimedia Commons photographs from the Rhône ("The Musée des Confluences from
the Rhône, 2025.jpg"), from the confluence garden ("Lyon - Musée des Confluences (49525806051).jpg", "September 2017,
Lyon, France (37799287591).jpg", the ONLYLYON-sign view) and from the Saône; Esri World Imagery from above. The ground
outline is OpenStreetMap's (way 440270631, the museum, from the cadastre), and the enclosed ground floor is the
cadastre's building (way 98117664). The roof plan of the Cloud, the western prow and the place of the funnel come from
the aerial view. Its heights are estimated by scaling the photographs to the published 41 m: underside about 10 to 13 m,
roof about 31 m, a fin to 41 m and a second peak to about 37 m. The Crystal's top falls from about 34 m at the Cloud to
about 9 m at its northern point.
Positions are metres from the pin: `along` runs north (the Rhône front bears about 7 to 27 degrees), `out` runs east.
"""


def clip(poly, lo, hi):
    """The piece of a polygon (along, out) whose along lies between lo and hi."""
    def cut(pts, keep, edge):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            ia, ib = keep(a), keep(b)
            if ia != ib:
                t = (edge - a[0]) / (b[0] - a[0])
                out.append((edge, a[1] + t * (b[1] - a[1])))
            if ib:
                out.append(b)
        return out
    pts = cut(poly, lambda p: p[0] >= lo, lo)
    return cut(pts, lambda p: p[0] <= hi, hi) if pts else []


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(en):        # (east, north) pairs to a ring
        return s.ring([(n, e) for e, n in en])

    p = []
    # The enclosed ground floor and base under the Cloud and the Crystal, as the cadastre draws it.
    base = [(36.0, 64.5), (32.3, 24.6), (31.9, 9.9), (30.1, 9.2), (27.6, -16.6), (19.2, -78.1), (16.5, -78.9), (11.7, -63.1),
            (10.4, -55.4), (-12.8, -45.2), (-23.7, -69.3), (-33.3, -65.1), (-39.2, -78.0), (-56.9, -69.2), (-60.9, -67.4),
            (-45.9, -35.6), (-40.2, -26.3), (-35.5, -20.3), (-30.0, -14.5), (-30.3, -11.3), (-33.5, -9.7), (-22.2, 14.4),
            (-17.4, 16.3), (-10.1, 26.7), (-4.0, 34.2), (-5.6, 35.9), (12.8, 73.9), (23.9, 69.1), (29.7, 66.9)]
    p.append(part(ring(base), 0, 6.0))
    # The Cloud's roof plan, from above: square to the south, a sharp prow to the west, meeting the Crystal near the pin.
    cloud = [(-64, -85), (9, -85), (14, -58), (14, -12), (6, 6), (-12, 14), (-30, 4), (-63, -27), (-66, -56)]
    inner = [(-52, -74), (0, -74), (4, -55), (4, -14), (-2, -2), (-14, 3), (-28, -8), (-50, -28), (-54, -55)]
    p.append(part(ring(inner), 10.0, 13.0))           # the belly
    p.append(part(ring(cloud), 13.0, 27.0))           # the body
    p.append(part(ring(inner), 27.0, 31.0))           # the roof, set in from the sloping edges
    # The western prow, thinner than the body, the underside rising towards its point.
    p.append(part(ring([(-63, -27), (-48, -18), (-40, -32), (-52, -44)]), 17.0, 25.0))
    # The two peaks: the fin over the eastern half (41 m) and a lower one near the Crystal.
    p.append(part(ring([(-18, -46), (8, -44), (8, -16), (-16, -18)]), 29.0, 41.0, 12.0, 'pyramidal'))
    p.append(part(ring([(-36, -16), (-8, -14), (-6, 8), (-30, 4)]), 29.0, 37.0, 8.0, 'pyramidal'))
    # The gravity well: a funnel that narrows from the belly down to the base.
    for radius, lo, hi in ((5.0, 6.0, 8.0), (8.0, 8.0, 10.0), (12.0, 10.0, 12.0)):
        p.append(part(s.circle(-58, -15, radius, 24), lo, hi))
    # Concrete pillars under the southern overhang.
    for e, n in ((-52, -72), (-38, -76), (-2, -74), (6, -66)):
        p.append(part(ring([(e - 1.5, n - 1.5), (e + 1.5, n - 1.5), (e + 1.5, n + 1.5), (e - 1.5, n + 1.5)]), 0, 13.0))
    # The Crystal: a glass wedge to the north, its top falling in steps from the Cloud to the northern point.
    crystal = [(n, e) for e, n in [(-24, 6), (-22.2, 14.4), (-17.4, 16.3), (-10.1, 26.7), (-4.0, 34.2), (-5.6, 35.9), (12.8, 73.9),
                                   (23.9, 69.1), (29.7, 66.9), (36.0, 64.5), (32.3, 24.6), (31.9, 9.9), (30.1, 9.2), (28.5, -6), (8, -8)]]
    steps = [(-8, 6, 34.0), (6, 16, 31.0), (16, 26, 27.0), (26, 36, 23.0), (36, 46, 19.0), (46, 56, 15.5), (56, 66, 12.0), (66, 75, 9.0)]
    for lo, hi, top in steps:
        piece = clip(crystal, lo, hi)
        if len(piece) >= 3:
            p.append(part(s.ring(piece), 0, top))
    # The ground: OpenStreetMap's museum outline (base, Crystal and the open-sided overhangs of the Cloud).
    o = [(-60.9, -67.4), (-56.9, -69.2), (-60.6, -79.0), (-63.1, -85.6), (-56.0, -85.1), (-51.0, -84.8), (-17.9, -79.9),
         (-13.7, -70.7), (9.0, -78.3), (16.5, -78.9), (19.2, -78.1), (27.6, -16.6), (30.1, 9.2), (31.9, 9.9), (32.3, 24.6),
         (36.0, 64.5), (29.7, 66.9), (23.9, 69.1), (12.8, 73.9), (-5.6, 35.9), (-22.2, 14.4), (-33.5, -9.7), (-37.0, -11.7),
         (-44.7, -16.1), (-49.9, -19.1), (-47.3, -21.1), (-43.8, -23.6), (-40.2, -26.3), (-45.9, -35.6)]
    # Its mark: the view from the Rhône, the Cloud with its fin on pillars, the Crystal sloping away to the right.
    mark = ['...#.......',
            '..###......',
            '#########..',
            '##########.',
            '.##########',
            '..#..######',
            '###########']
    # Seen from the south-east, from the confluence garden and the Rhône: the camera looks north-west.
    return {'o': [ring(o)], 'p': p, 'v': 315, 'g': mark}

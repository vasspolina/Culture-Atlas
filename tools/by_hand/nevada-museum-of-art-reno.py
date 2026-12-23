"""Nevada Museum of Art, 160 West Liberty Street, Reno (Will Bruder, 2003; Charles and Stacie Mathewson Education and
Research Center, Will Bruder, opened August 2025).

Sources: Esri World Imagery of the block (the expansion is shown finished, with its solar roof), which gave every
position: the streets line up with OpenStreetMap's Hill Street and California Avenue, but OpenStreetMap's own footprint
for the museum (way 369728721) sits several metres too far north and east and has no expansion, so it is not used.
Photographs: the curved west wall on Hill Street (Wikimedia Commons, "Exterior 5 med.jpg") and the north entrance on
Liberty Street, a stepped black block over a glazed ground floor (aeworldmap.com). Published: four storeys, a 68 ft
(20.7 m) high, 250 ft long torqued west wall (e-architect), a rooftop terrace and Sky Room on the fourth floor; the
expansion adds about 50,000 sq ft and a rooftop garden and takes the rest of the block south to California Avenue.
Estimated: the north block's 22 m and its 4.5 m glazed ground floor, the 17 m terrace level in the middle, the atrium skylight, the low service wing on
the east, and the expansion's 16 m solar roof and 10 m terrace.

The frame is plain east/north metres from the pin: P(e, n). The 2003 building runs 77 m north to south along Hill
Street, narrow at Liberty Street (north) and widening to the south; the expansion stands south of it.
"""


def draw(h):
    s = h.site(0)                      # along = north, out = east
    part = h.part

    def P(e, n):
        return (n, e)

    def ring(pts):
        return s.ring([P(e, n) for e, n in pts])

    def clip(poly, n0, n1):
        """The part of a polygon (e, n) between two norths."""
        def cut(pts, keep, y):
            out = []
            for i in range(len(pts)):
                a, b = pts[i], pts[(i + 1) % len(pts)]
                ia, ib = keep(a[1]), keep(b[1])
                if ia:
                    out.append(a)
                if ia != ib:
                    t = (y - a[1]) / (b[1] - a[1])
                    out.append((a[0] + t * (b[0] - a[0]), y))
            return out
        q = cut(poly, lambda n: n >= n0, n0)
        return cut(q, lambda n: n <= n1, n1)

    # The 2003 building as the roof shows it from above: the curved west wall on Hill Street, the diagonal east side.
    main = [(-19.0, 33.6), (-5.5, 35.9), (2.5, 10.0), (9.0, -11.4), (18.3, -36.0), (18.3, -37.0), (0.0, -41.4),
            (-4.8, -35.0), (-9.5, -26.0), (-14.8, -16.0), (-17.8, -3.7), (-19.0, 4.0), (-19.4, 11.7), (-19.3, 23.0)]
    p = []
    # South galleries: the full height of the torqued wall.
    p.append(part(ring(clip(main, -41.5, -15.0)), 0, 20.7))
    # The middle, under the roof terrace, and the atrium's skylit stair rising through it.
    p.append(part(ring(clip(main, -15.0, 10.0)), 0, 17.0))
    p.append(part(ring([(-6, -12), (2, -12), (3, 2), (-5, 2)]), 17.0, 20.5))
    # The north block over the entrance on Liberty Street, with its stepped lower shoulder on the east.
    # It overhangs a glazed ground floor set back from the street, and a glass box juts from its west corner.
    p.append(part(ring(clip(main, 10.0, 36.0)), 4.5, 22.0))
    p.append(part(ring(clip(main, 10.0, 32.5)), 0, 4.5))
    p.append(part(ring([(-18.0, 33.0), (-12.5, 34.0), (-12.0, 37.0), (-17.6, 36.2)]), 14.0, 18.0))
    p.append(part(ring([(-12, 10), (2.5, 10), (-2.0, 25), (-12, 25)]), 22.0, 23.5))
    # A low service wing on the east side, between the galleries and the office tower.
    p.append(part(ring([(10, -15), (22, -16), (28, -28), (30, -38), (18.3, -37), (18.3, -36)]), 0, 8.0))
    # The 2025 expansion: the solar-roofed block on the east, the terrace with a curved edge on the west.
    hi = [(12, -40.6), (30, -38), (33, -41), (42, -70), (20.6, -70), (20.6, -60.6), (12, -45)]
    p.append(part(ring(hi), 0, 16.0))
    terrace = [(0, -41.4), (12, -40.6), (12, -45), (20.6, -60.6), (20.6, -63.7), (14, -62.5), (9, -61.5), (6, -60),
               (3.5, -57), (1.8, -53), (0.8, -47)]
    p.append(part(ring(terrace), 0, 10.0))
    # The long low wall along Hill Street at the expansion's west side.
    p.append(part(ring([(-12, -46), (-9, -46), (-3, -70), (-6, -70)]), 0, 4.0))

    o = [ring(main), ring(hi), ring(terrace)]
    mark = ['..######...',
            '..#######..',
            '.########..',
            '.#######.##',
            '.#######.##',
            '.#########.',
            '.#########.',
            '.#########.',
            '.##.......#',
            '.##.......#']
    # Seen from the corner of Liberty and Hill Streets: the entrance block and the curved wall running south.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}

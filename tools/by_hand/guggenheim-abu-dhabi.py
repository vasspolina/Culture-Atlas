"""Guggenheim Abu Dhabi, Saadiyat Cultural District (Frank Gehry, designed from 2006, built 2011 and 2021 to 2026,
opened 11 December 2026).

A cluster of sandstone gallery boxes round a covered atrium, with ten cones among them: big lying cones whose mouths
open at the ground on the edges of the site and narrow as they rise into the middle, dark drums at the core, and the
onyx-and-glass cone on top. Sources: the drone view from the south-southwest and the views across the basin and at
the entrance published by the Department of Culture and Tourism (designboom, December 2026); Esri World Imagery,
taken during construction, for the plan; Bing imagery of the pile field for where the building meets the ground.
Published: the tallest point, 88 m (the Department and Visit Abu Dhabi); ten cones; 28 galleries on up to five levels.
Estimated: everything else. Heights come from the drone view, measured against the sea horizon (the camera's own
height) and scaled so the onyx cone reaches 88 m: the tallest box about 80 m, the dark drums 58 and 75 m, the
front-left box 54 m, the cones' narrow ends 35 to 60 m, the other boxes 13 to 45 m. The Esri image is taken well off
the vertical, so roofs lie south-west of their footprints by about 0.6 m for each metre of height (measured on the
sign pylon). Each part below has been moved back by that amount. Positions of the tall parts are good to roughly
15 m. OpenStreetMap's outline was traced on that image and is kept as the ground the building covers. The sign
pylon by the entrance (a separate way in OpenStreetMap) is drawn with it. `along` runs east of the pin, `out` runs
south; the numbers below are given as (east, north) of the pin, in metres.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, n0, e1, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def gallery(e0, n0, e1, n1):
        # The roofs measured on the image include a strip of wall; the box itself is about 0.82 of it each way.
        ce, cn, f = (e0 + e1) / 2, (n0 + n1) / 2, 0.41
        return box(ce - (e1 - e0) * f, cn - (n1 - n0) * f, ce + (e1 - e0) * f, cn + (n1 - n0) * f)

    def circle(e, n, r, k=20):
        return s.circle(e, -n, r, k)

    p = []

    def cone(mouth, narrow, w0, h0, w1, top1, k, tiers=2):
        """A lying cone: its mouth (w0 wide, h0 high) stands on the ground and it narrows to w1 as it rises to top1."""
        (me, mn), (ne, nn) = mouth, narrow
        de, dn = ne - me, nn - mn
        length = (de * de + dn * dn) ** 0.5
        ue, un = de / length, dn / length        # along the axis
        qe, qn = un, -ue                         # across it
        for i in range(k):
            t0, t1 = i / k, (i + 1) / k
            tm = (t0 + t1) / 2
            top = h0 + (top1 - h0) * tm                # the crown rises from the mouth to the narrow end
            depth = h0 + (w1 - h0) * tm                # the cone's own thickness there; below it, the cluster
            tiers_here = ((0.95, 0, top - 0.3 * depth), (0.6, top - 0.3 * depth, top)) if tiers == 2 else ((0.85, 0, top),)
            for f, z0, z1 in tiers_here:
                pts = []
                for t, side in ((t0, 1), (t1, 1), (t1, -1), (t0, -1)):
                    w = (w0 + (w1 - w0) * t) * f / 2 * side
                    pts.append((me + de * t + qe * w, mn + dn * t + qn * w))
                p.append(part(ring(pts), round(z0, 1), round(z1, 1)))

    # The low ground: the stepped podium in the southwest corner and the long low wing east of the north-east cone.
    p.append(part(box(-129, -105, -77, -147), 0, 13))
    p.append(part(box(54, 149, 85, 114), 0, 15))
    p.append(part(ring([(46, 106), (87, 96), (90, 28), (38, 41)]), 0, 12))
    # The gallery boxes, from the north round to the south-west.
    p.append(part(gallery(2, 80, 27, 59), 0, 80))           # the tallest box, behind the core
    p.append(part(gallery(-82, 46, -60, 20), 0, 30))
    p.append(part(gallery(-34, 28, -7, 2), 0, 42))
    p.append(part(gallery(-55, -17, -26, -47), 0, 45))
    p.append(part(gallery(-6, -24, 21, -47), 0, 40))
    p.append(part(gallery(39, 5, 64, -15), 0, 72))          # the tall box on the right of the drone view
    p.append(part(gallery(64, -28, 91, -52), 0, 45))
    p.append(part(gallery(39, -94, 83, -132), 0, 28))
    p.append(part(gallery(-66, -56, -44, -80), 0, 54))      # the tall box at the front left
    p.append(part(gallery(-108, -104, -73, -134), 0, 25))   # the block it stands behind
    p.append(part(gallery(-43, -133, -2, -155), 0, 22))      # the low wall with the cut-out, beside the south cone
    # The glazed atrium roof, sloping up to the drums.
    p.append(part(box(24, 46, 73, 6), 0, 30, 8, 'skillion'))
    # The core: the dark helmet, the tall dark drum and the onyx cone on top of it, to 88 m.
    p.append(part(circle(4, 11, 15), 0, 58, 10, 'dome'))
    p.append(part(circle(8, 44, 16), 0, 75))
    p.append(part(circle(17, 25, 7.5, 16), 50, 80))
    p.append(part(circle(17, 25, 6.0, 16), 80, 88))
    # Three smaller cones high on the cluster: two on the west side, one over the south-east.
    p.append(part(circle(-65, -17, 9, 16), 40, 70))
    p.append(part(circle(-46, -25, 8, 16), 45, 68))
    p.append(part(circle(32, -80, 10, 16), 30, 55))
    # The six lying cones: north-east, south-east (the entrance), south, west, east, and the one over the south-east boxes.
    cone((49, 134), (13, 12), 40, 30, 20, 50, 4)
    cone((26, -190), (-6, -68), 40, 30, 20, 60, 4)
    cone((-69, -173), (-45, -104), 34, 26, 16, 48, 3)
    cone((-145, -65), (-46, -92), 36, 26, 18, 50, 3)
    cone((106, -67), (73, -58), 24, 18, 14, 35, 3, 1)
    cone((53, -94), (34, -36), 26, 20, 14, 45, 3, 1)
    # The sign pylon by the entrance.
    pylon = box(74, -148, 98, -176)
    p.append(part(pylon, 0, 20))
    p.append(part(box(76, -150, 96, -174), 20, 33))
    # The ground the building covers, as OpenStreetMap outlines it (way 363048787), in metres east and north of the pin.
    outline = [(-145.9, -37.5), (-155.7, -92.0), (-92.2, -95.2), (-120.4, -115.6), (-101.7, -141.6), (-98.6, -139.3),
               (-96.0, -142.2), (-73.4, -126.3), (-81.8, -146.2), (-50.0, -160.1), (-46.8, -128.0), (-16.1, -126.1),
               (-8.7, -120.3), (-3.6, -110.9), (26.5, -106.8), (32.5, -96.0), (40.4, -101.6), (34.4, -112.3), (69.7, -130.7),
               (83.5, -104.6), (71.4, -98.7), (79.8, -83.9), (71.1, -79.6), (80.9, -61.7), (82.5, -20.5), (77.1, 15.9),
               (74.3, 23.5), (58.0, 14.0), (44.3, 31.2), (29.8, 38.7), (51.8, 82.6), (73.0, 115.4), (26.0, 157.1),
               (14.6, 112.2), (6.2, 81.9), (-20.8, 89.5), (-33.7, 34.7), (-51.1, 42.5), (-71.0, 60.2), (-90.5, 38.7),
               (-69.1, 22.3), (-81.8, 1.9), (-76.9, -1.9), (-98.4, -21.0), (-83.1, -36.2), (-98.4, -42.7), (-102.8, -61.2)]
    # The cone mouths that reach past it on the south and east.
    mouths = [ring([(8, -175), (44, -175), (44, -205), (8, -205)]), ring([(98, -55), (112, -55), (112, -80), (98, -80)])]
    # From the south-southwest, as in the drone view: the cones' mouths, the boxes and the onyx cone over the core.
    mark = ['.....#.....',
            '....##.#...',
            '..#.###.#..',
            '.##.####.#.',
            '.###.####..',
            '####.#####.',
            '#####.####.',
            '###.#.###.#',
            '###########']
    return {'o': [ring(outline)] + mouths + [pylon], 'p': p, 'v': 20, 'g': mark}

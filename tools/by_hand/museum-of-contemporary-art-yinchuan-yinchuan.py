"""Museum of Contemporary Art Yinchuan (MOCA Yinchuan), Hele Road, Xingqing District (waa, we architech anonymous; 2012-15).

The record's pin (38.583, 106.389) lies some 24 km north of the building, which stands on the west bank of the Yellow
River south-east of the city, beside the Huaxia Hetu art town, at about 38.3659, 106.3637. OpenStreetMap does not map
it. The footprint is traced from Esri World Imagery (zoom 18, about 0.47 m a pixel): a three-armed fan of white layered
concrete, a long arm to the north-west (its blunt tip is the tall flat-faced block), an arm to the east and a wide arm
to the south, meeting where the atrium fills the "fracture" between the two halves. Photographs seen: Wikimedia Commons
"MOCA front view.jpg" (the flat tall face with its carved crease) and "银川当代美术馆.jpg" (the long west side across the
lake: tall at both ends, dipping in the middle, bands of white strata over dark glazing).
Published: 13,188 m2 net, 15,006 m2 gross; a basement of two galleries, an entrance level with the atrium, a second-level
deck and two third-level galleries. Not published, estimated from the photographs and from shadows in the aerial view:
the high blocks at about 18 m, the dip of the north-west arm at about 12 m, the lowest band of strata at about 7 m.
`along` runs east, `out` runs south, from the middle of the building; positions are the aerial view's pixels, 0.234 m each.
"""


def draw(h):
    s = h.site(90, 38.36587, 106.363685)
    part = h.part
    m = 0.2341

    def P(pts):
        return [((x - 480) * m, (y - 400) * m) for x, y in pts]

    def inset(pts, d):
        # Move every edge of a clockwise-on-screen ring inward by d metres, meeting at mitres.
        n = len(pts)
        lines = []
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            nx, ny = -(y1 - y0) / L, (x1 - x0) / L       # inward normal for this winding (along east, out south)
            lines.append(((x0 + nx * d, y0 + ny * d), (x1 - x0, y1 - y0)))
        out = []
        for i in range(n):
            (p, r), (q, t) = lines[i - 1], lines[i]
            den = r[0] * t[1] - r[1] * t[0]
            if abs(den) < 1e-9:
                out.append(q); continue
            u = ((q[0] - p[0]) * t[1] - (q[1] - p[1]) * t[0]) / den
            out.append((p[0] + r[0] * u, p[1] + r[1] * u))
        return out

    # The three arms as the aerial view shows them (screen pixels, x east, y south).
    nw = P([(262, 165), (300, 152), (395, 158), (440, 262), (470, 360), (440, 400), (330, 395), (290, 330), (262, 250)])
    east = P([(440, 262), (620, 265), (700, 360), (702, 460), (530, 470), (450, 420)])
    south = P([(330, 395), (470, 400), (530, 470), (530, 610), (450, 635), (360, 610)])
    p = []
    # The lowest band of strata under the whole fan.
    for arm in (nw, east, south):
        p.append(part(s.ring(arm), 0, 7.0))
    # The north-west arm: the tall flat-faced block at its tip, the middle dipping, rising again to the atrium.
    p.append(part(s.ring(inset(P([(262, 165), (300, 152), (395, 158), (420, 215), (420, 235), (264, 235)]), 0.8)), 7.0, 18.0))
    p.append(part(s.ring(inset(P([(264, 235), (420, 235), (450, 300), (300, 300), (275, 270)]), 2.0)), 7.0, 12.0))
    p.append(part(s.ring(inset(P([(300, 300), (450, 300), (470, 360), (440, 400), (330, 395)]), 1.5)), 7.0, 14.5))
    # The east arm: the glazed lower band on its north side, the high block to the plaza.
    p.append(part(s.ring(inset(P([(440, 262), (620, 265), (650, 300), (470, 330)]), 1.0)), 7.0, 10.0))
    p.append(part(s.ring(inset(P([(470, 330), (650, 300), (700, 360), (702, 460), (530, 470), (450, 420)]), 1.5)), 7.0, 15.0))
    p.append(part(s.ring(inset(P([(520, 345), (655, 330), (700, 375), (700, 455), (540, 462)]), 2.5)), 15.0, 18.0))
    # The south arm, tallest at its end over the lake.
    p.append(part(s.ring(inset(P([(330, 395), (470, 400), (530, 470), (530, 610), (450, 635), (360, 610)]), 1.5)), 7.0, 15.0))
    p.append(part(s.ring(inset(P([(370, 480), (520, 480), (528, 608), (450, 630), (365, 605)]), 3.0)), 15.0, 18.0))
    # Strata: a thin projecting band where the high blocks rise from the lowest band.
    for arm in (nw, east, south):
        p.append(part(s.ring(inset(arm, -0.6)), 6.4, 7.0))
    o = [s.ring(P([(262, 165), (300, 152), (395, 158), (440, 262), (620, 265), (700, 360), (702, 460), (530, 470), (530, 610),
                   (450, 635), (360, 610), (330, 395), (290, 330), (262, 250)]))]
    mark = ['...........',
            '.####......',
            '.#####.....',
            '..#####....',
            '...######..',
            '....#######',
            '...########',
            '...####....',
            '...####....',
            '...####....',
            '...###.....']
    # Seen from the west across the lake, as in the photographs: tall at both ends, dipping in the middle.
    return {'o': o, 'p': p, 'v': 90, 'g': mark}

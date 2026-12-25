"""Guggenheim Abu Dhabi, Saadiyat Cultural District (Frank Gehry, designed from 2006, built 2011 and 2021 to 2026,
opened 11 December 2026).

Sandstone gallery boxes in a ring round a covered atrium, three dark metal drums on the south-west, curved steel sails
over the boxes, and ten cones: six long ones that lie from an open mouth on the ground to a narrow end up in the
cluster, two that stand on the north-west side, a small one on the east, and the leaning onyx-and-glass cone at the
top. Redrawn in December 2026 from photographs of the finished building published by the Department of Culture and
Tourism (ArchDaily and designboom, December 2026): the drone views from the west-north-west and the south-south-west,
and the views across the basin and at the entrance.

Measured: the camera positions of the two drone views were solved together with Esri World Imagery (taken during
construction, well off the vertical: roofs lie 0.37 m south-west for each metre of height), and corners seen in two or
three of them placed in metres. They agree to about 1 to 3 m, and put the top of the onyx cone at about 86 m above the
ground; 88 m is the published height (the Department and Visit Abu Dhabi) and is what is drawn. So measured are the
boxes at 83, 75, 57, 50, 47, 42 and 36 m, the glass-walled box by the entrance at 31 m, the sign pylon, the drums, the
cones' mouths and most of their narrow ends, the walled court and the podium on the south-west.
Estimated, because no photograph shows them: the box in the middle of the east side (48 m), the narrow ends of the two
cones on the east and the south-east, the tenth cone, the atrium roof and the low wing on the east side.
Simplified: the mesh cones are stepped and solid behind their mouths, the sails are flat slabs in steps, and the boxes
that overhang the plaza go straight down. Points are (east, north) of the pin, in metres.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    p = []

    def add(pts, base, top, fall=None, roof=0):
        q = part(ring(pts), round(base, 1), round(top, 1), roof, 'skillion' if roof else '')
        if roof:
            q[5] = fall
        p.append(q)

    def circle(e, n, r, k=20):
        return s.circle(e, -n, r, k)

    def lying(mouth, w0, h0, tip, w1, top1, k, mid=None):
        """A lying cone: its mouth (w0 wide, h0 high) stands on the ground, its narrow end (w1 across) reaches top1.
        The first piece is a hollow arch; mid is the height of the crown halfway, where it was measured."""
        (me, mn), (te, tn) = mouth, tip
        length = ((te - me) ** 2 + (tn - mn) ** 2) ** 0.5
        ue, un = (te - me) / length, (tn - mn) / length

        def slab(t0, t1, a, b, z0, z1):
            """Between t0 and t1 along the cone, from a to b across it (shares of its half width)."""
            pts = []
            for t, x in ((t0, a), (t1, a), (t1, b), (t0, b)):
                w = (w0 + (w1 - w0) * t) / 2 * x
                pts.append((me + (te - me) * t + un * w, mn + (tn - mn) * t - ue * w))
            add(pts, max(0, z0), z1)

        for i in range(k):
            t0, t1 = i / k, (i + 1) / k
            t = (t0 + t1) / 2
            crown = h0 + (top1 - h0) * t if mid is None else (
                h0 + (mid - h0) * 2 * t if t < 0.5 else mid + (top1 - mid) * (2 * t - 1))
            deep = h0 + (w1 - h0) * t         # the cone's own thickness here
            low = crown - deep
            if i == 0:
                for a, b in ((-1, -0.88), (0.88, 1)):
                    slab(t0, t1, a, b, 0, low + deep * 0.55)
                for a, b in ((-0.95, -0.55), (0.55, 0.95)):
                    slab(t0, t1, a, b, low + deep * 0.55, low + deep * 0.86)
                slab(t0, t1, -0.6, 0.6, low + deep * 0.86, crown)
            else:
                # Near the ground the mesh comes down as an arch; farther up it is a round tube in the air.
                slab(t0, t1, -1, 1, low + deep * 0.15 if low > 3 else 0, low + deep * 0.6)
                slab(t0, t1, -0.8, 0.8, low + deep * 0.6, low + deep * 0.86)
                slab(t0, t1, -0.45, 0.45, low + deep * 0.86, crown)

    def standing(foot, r0, z0, tip, r1, z1, k):
        """A cone standing up, leaning from its wide foot to its narrow top, in k round steps."""
        for i in range(k):
            t = (i + 0.5) / k
            p.append(part(circle(foot[0] + (tip[0] - foot[0]) * t, foot[1] + (tip[1] - foot[1]) * t, round(r0 + (r1 - r0) * t, 1)),
                          round(z0 + (z1 - z0) * i / k, 1), round(z0 + (z1 - z0) * (i + 1) / k, 1)))

    def sail(high0, high1, low1, low0, k=4, thick=3.0):
        """A metal sail: a sheet from its high edge down to its low edge, each corner (east, north, height)."""
        def mix(a, b, t):
            return [x + (y - x) * t for x, y in zip(a, b)]
        for i in range(k):
            a, b = mix(high0, low0, i / k), mix(high1, low1, i / k)
            c, d = mix(high1, low1, (i + 1) / k), mix(high0, low0, (i + 1) / k)
            z = (a[2] + b[2]) / 2
            z1 = (c[2] + d[2]) / 2
            add([a[:2], b[:2], c[:2], d[:2]], max(0, z1 - thick), z)

    # The gallery boxes, clockwise from the north-west.
    add([(-30, 71.6), (-28, 51), (-10, 52), (-12, 72.7)], 0, 47)                       # the north box
    add([(-28, 84), (0, 76), (-5, 54), (-28, 60)], 0, 16)                                # and its podium
    add([(-78, 47.5), (-90, 32), (-75.5, 18), (-63, 33)], 0, 36)                       # the north-west box
    add([(-42, 25), (-21, 13), (-27, -2), (-49.5, 11)], 0, 57)
    add([(-46, -6), (-57, -28.5), (-38, -40), (-26, -18.5)], 0, 83)                    # the tallest box
    add([(-15, -33), (-1, -41), (17.5, -40), (21, -30.5), (-6, -16)], 0, 75)
    add([(18, -1.5), (39.5, -13), (32, -27), (12, -14)], 0, 48)
    add([(49, -33.5), (70, -29.5), (70.5, -53), (61, -52.5), (49, -47)], 0, 42)        # the east box
    add([(32.5, -120), (46.5, -93), (78, -112.5), (65, -138)], 0, 31.5)                # the glass-walled box
    add([(-85, -100.5), (-97, -117.5), (-80, -127), (-71, -109.5)], 17.5, 50)          # the box on the south-west podium
    add([(-92, -98), (-115, -114.5), (-98, -139.5), (-75, -122)], 0, 17.5)
    add([(-114, -114), (-131, -127), (-108, -166), (-90, -152), (-98, -139.5)], 0, 8.3)
    # The low wing on the east side, and the glass roof over the atrium.
    add([(46, 106), (87, 96), (90, 28), (52, 36)], 0, 12)
    add([(11, 18), (31, 43), (66, 14.5), (45, -9)], 0, 30, 45, 8)
    # The dark drums: the lower one with its skirt, the tall one behind it, and the rounded one that hangs over the south.
    drum = [(-76, -54), (-66, -57), (-58, -78), (-64.5, -82), (-77.5, -75), (-81, -67)]
    add([(-79, -51), (-66, -54), (-56, -78), (-64, -85), (-81, -78), (-85, -67)], 0, 25)
    add(drum, 25, 51)
    add([(-45, -65), (-35.5, -72), (-28.5, -83), (-30.5, -93.5), (-40.5, -96), (-51.5, -89), (-54, -77)], 0, 70)
    belly = [(-52, -97), (-37, -96), (-22, -103), (-17, -111), (-20, -116), (-35, -118), (-49, -113)]
    add(belly, 18, 38)
    add([(-51, -98), (-38, -97), (-26, -103), (-23, -110), (-26, -113), (-36, -115), (-48, -111)], 38, 48)
    add([(-50, -99), (-41, -98), (-32, -103), (-31, -108), (-37, -112), (-47, -109)], 48, 55)
    # The walled court beside the south cone.
    for wall in ([(-52.5, -157.5), (-8.5, -157.5), (-8.5, -156), (-52.5, -156)], [(-52.5, -156), (-51, -156), (-51, -140), (-52.5, -140)],
                 [(-10, -156), (-8.5, -156), (-14, -136), (-15.5, -136)]):
        add(wall, 0, 17)
    # The cones that lie: north, entrance (south-east), south, west, east, and the one over the south-east boxes.
    lying((47, 132), 50, 28, (0, 8), 11, 38, 6)
    lying((33.5, -171), 48, 19.5, (-20, -65.5), 10, 61, 7, 41.5)
    lying((-74.5, -165), 33, 10, (-58, -105), 11, 44, 5, 25.5)
    lying((-130, -76), 34, 16, (-63.5, -93.5), 10, 55, 5, 34)
    lying((103, -64.5), 29, 14, (63.5, -62.5), 8, 38, 3)
    lying((57, -88), 25, 15, (29, -39), 10, 52, 4)
    lying((73, -22), 19, 14, (41, -38), 8, 38, 3)                                      # the tenth, half hidden on the east
    # The two that stand, on the north-west, and the onyx cone.
    standing((-55, -3), 15.5, 5, (-65.5, 5.3), 5.5, 77, 6)
    standing((-27, 39), 12, 12, (-15, 19.5), 5, 58, 5)
    standing((-24, -33), 8.5, 50, (-33.5, -50.5), 5.6, 88, 5)
    # The sails: over the plaza on the north-west (three), and over the south-east side (two).
    sail((-46, 34, 42), (-57, 33, 42), (-65, 55.5, 7), (-52.5, 56.5, 4))
    sail((-87, -6.5, 50), (-82, -34, 53), (-103, -36, 31), (-96, -14, 19))
    sail((-74, -20, 68), (-57.5, -43, 56), (-76, -46, 37), (-86, -30, 43))
    sail((18, -50.5, 68), (32, -57, 58), (8, -82, 49), (-7, -72.5, 58), 3)
    sail((3, -105, 49), (25, -73, 57), (38.5, -82, 36), (18, -115, 38), 3)
    # The pavilion before the entrance and the sign pylon, which leans in towards its top.
    add([(26.5, -200.5), (35.5, -224), (49, -221), (40.5, -197)], 0, 8)
    add([(68, -147), (97, -150), (94, -171.5), (64, -176)], 0, 11)
    add([(69, -149), (92, -152), (90, -173), (65.5, -174)], 11, 22)
    add([(70, -151), (87.5, -154), (84, -175), (66.5, -171.5)], 22, 31.5)
    outline = [(-131, -127), (-108, -166), (-90, -163), (-58, -167.5), (-8.5, -157.5), (12, -181.5), (55, -160), (65, -138), (78, -112.5),
               (103, -79), (103, -50), (82, -14), (90, 28), (87, 96), (71, 110), (25, 154), (-12, 73), (-30, 71.6), (-78, 47.5), (-90, 32),
               (-104, -36), (-125, -59), (-135, -93)]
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
    return {'o': [ring(outline), ring([(68, -147), (97, -150), (94, -171.5), (64, -176)])], 'p': p, 'v': 20, 'g': mark}

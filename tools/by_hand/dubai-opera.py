"""Dubai Opera, Sheikh Mohammed bin Rashid Boulevard, Downtown Dubai (Janus Rostock of Atkins, 2013-2016; facade and
roof engineering Werner Sobek).

A hull in the shape of a dhow: one glass-walled volume under a broad canopy roof whose edge sweeps up from a low stern
in the west to the bow in the east, which rises to a point over Burj Lake and the Dubai Fountain. Sources: the
building's Wikipedia article (dhow form, opened 31 August 2016), Werner Sobek's project page and OpenStreetMap
(total height 44 m, published), press reports that the glass bow looks out at the fountain, and two photographs on
Wikipedia ("DubaiOpera.jpg", the bow and north side; "The_Dubai_Opera.jpg", the south side at night). The footprint is
OpenStreetMap's outline (way 475848632), about 132 m by 79 m, which fits the photographs: pointed in the east, blunt
in the west. The stern height (about 20 m) and the curve of the roof edge between stern and bow are estimated from
the photographs against people at the doors; the inward lean of the glass at the foot is estimated too.
`along` runs from the stern (west) to the bow (east-southeast), bearing 100; `out` runs square to it, to the south.
"""


def clip(poly, a0, a1):
    """The piece of a polygon (along, out points) between two values of along."""
    def cut(pts, keep, x):
        res = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            pin, qin = keep(p[0]), keep(q[0])
            if pin != qin:
                f = (x - q[0]) / (p[0] - q[0])
                res.append((x, q[1] + f * (p[1] - q[1])))
            if pin:
                res.append(p)
        return res
    pts = cut(poly, lambda a: a >= a0, a0)
    return cut(pts, lambda a: a <= a1, a1) if pts else []


def draw(h):
    s = h.site(100, 25.19566, 55.27197)
    part = h.part
    # OpenStreetMap's outline, in along/out from the pin.
    hull = [(49.8, -16.0), (39.7, -21.2), (29.2, -25.8), (18.5, -29.6), (7.5, -32.6), (-3.6, -34.9), (-14.9, -36.3),
            (-26.3, -37.0), (-37.6, -36.9), (-55.4, -34.3), (-58.5, -25.8), (-60.9, -17.1), (-62.1, -8.1), (-63.3, 0.8),
            (-63.3, 9.8), (-62.6, 18.8), (-61.1, 27.7), (-57.7, 29.6), (-51.2, 33.1), (-43.2, 36.3), (-35.0, 38.7),
            (-26.6, 40.5), (-18.0, 41.5), (-9.4, 41.9), (-0.9, 41.4), (7.7, 40.3), (17.6, 37.8), (27.4, 34.7),
            (37.0, 30.9), (46.2, 26.4), (55.2, 21.2), (65.6, 12.8), (67.8, 9.3), (68.8, 5.3), (68.7, 1.2), (67.5, -2.7),
            (65.3, -6.1), (62.2, -8.7)]
    a_min, a_max = -63.3, 68.8
    ca = sum(a for a, o in hull) / len(hull)
    co = sum(o for a, o in hull) / len(hull)
    p = []
    # The foot: the glass leans outward, so the ground floor stands a little inside the roof's outline.
    foot = [(ca + (a - ca) * 0.93, co + (o - co) * 0.9) for a, o in hull]
    p.append(part(s.ring(foot), 0, 9.0))

    # The hull above it, in slices along its length, each as high as the roof edge there: about 20 m at the stern,
    # rising ever more steeply to about 42 m at the bow.
    def roof(a):
        t = (a - a_min) / (a_max - a_min)
        return 20.0 + 22.0 * t ** 2.4
    edges = [a_min, -48, -34, -20, -8, 4, 14, 23, 31, 38, 44, 50, 55, 60, 64, a_max]
    for a0, a1 in zip(edges, edges[1:]):
        piece = clip(hull, a0, a1)
        if len(piece) >= 3:
            p.append(part(s.ring(piece), 9.0, round(roof((a0 + a1) / 2), 1)))
    # The prow: the roof's point over the bow, with the short spar that stands on it, to the published 44 m.
    tip = clip(hull, 62, a_max)
    p.append(part(s.ring([(ca + (a - ca) * 1.0, o * 0.6) for a, o in tip]), 41.0, 42.8))
    p.append(part(s.box(64.5, 67.5, -1.0, 1.0), 42.8, 44.0))
    o = s.ring(hull)
    # Its mark: the hull seen from the side, the bow high at the left, the canopy sweeping down to the stern.
    mark = ['#..........',
            '##.........',
            '.###.......',
            '.#####.....',
            '.########..',
            '..#########',
            '..#########',
            '..#########',
            '...########']
    # Seen from the lake and the fountain, as in the best-known views: the camera looks west-southwest at the bow.
    return {'o': [o], 'p': p, 'v': 240, 'g': mark}

"""Museo Jumex, Boulevard Miguel de Cervantes Saavedra 303, Nuevo Polanco (David Chipperfield Architects, opened 2013).

A travertine box on fourteen round columns over a raised plaza, on the triangular plot between the boulevard and the old
Cuernavaca railway. Each storey steps out a little beyond the one below, and the top gallery carries a sawtooth roof
whose glazed slopes face west, so the teeth show in profile on the south (boulevard) and north faces and the west face,
toward the plaza and the Museo Soumaya, ends in a single glazed slope.
Sources: Chipperfield's project page (four storeys, 14 columns, raised plinth, triangular site, about 4,000 m², west
facing roof lights); Architectural Record (sawtooth peak about 30 ft, 9 m, above the top gallery floor); Icon (each
level corbelled out over the one below); OpenStreetMap, where way 885052520 (building=museum, architect David
Chipperfield, roof:shape sawtooth) outlines the roof and way 251841831 (the museum, Wikidata Q5142722) the plot;
Esri satellite imagery (the roof, four bays of skylights running parallel to the east and west faces); and Wikimedia
Commons photographs: "DJI 0040-HDR cropped.jpg" (drone view of the west face from over the plaza), "Museo Júmex
front.jpg" (the west and south faces from the south-west, the four teeth), "Vista del museo Jumex.jpg" (the plaza
stair and the columns).
Plan: OpenStreetMap's roof outline matches the imagery, so the top storey takes it: a trapezoid whose west face (20 m)
and east face (39.5 m) are parallel, about 37 m apart. Published: storey count, column count, peak about 9 m over the
top floor. Estimated from the photographs, scaled by the 20 m west face: plinth 1.2 m; ground floor 3.4 m; first
floor 8.8 m with the west loggia in its upper half; second floor 6 m; top floor walls to 28 m; teeth 3.2 m more, to
31.2 m; the storeys stepping out about 1 m each; the glazed ground floor set back about 4 m. The four teeth (one per
roof bay) are counted from the south-west photograph and the imagery.
The record's pin lies some 710 m east of the museum; the model stands where the building is, at about 19.44046,
-99.20361.
Frame: `along` runs up the west face from its south corner to its north (bearing 347); `out` runs east into the
building (bearing 77); the west face is at out = 0.25, the east face at out = 37.15.
"""

ROOF = [(1.0, 0.2), (21.3, 0.3), (31.5, 37.0), (-8.0, 37.3)]     # the top storey, from OpenStreetMap (along, out)
PLOT = [(-13.4, 37.3), (-8.0, 37.3), (31.5, 37.0), (37.9, 36.9), (19.0, -24.7), (4.2, -24.7)]
FALL = 257                   # the bearing the glazed roof slopes fall toward (west)


def inset(poly, d):
    """The convex polygon moved in by d metres on every side."""
    n = len(poly)
    lines = []
    for i in range(n):
        (a0, o0), (a1, o1) = poly[i], poly[(i + 1) % n]
        la, lo = a1 - a0, o1 - o0
        L = (la * la + lo * lo) ** 0.5
        # inward normal: the polygon runs along -> out -> back, so inside is to the left of each edge in (along, out)
        na, no = -lo / L, la / L
        cx, cy = sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n
        if (cx - a0) * na + (cy - o0) * no < 0:
            na, no = -na, -no
        lines.append(((a0 + na * d, o0 + no * d), (la, lo)))
    out = []
    for i in range(n):
        (p, u), (q, w) = lines[i - 1], lines[i]
        den = u[0] * w[1] - u[1] * w[0]
        t = ((q[0] - p[0]) * w[1] - (q[1] - p[1]) * w[0]) / den
        out.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return out


def clip_out(poly, lo, hi):
    """The part of a convex polygon between two values of out."""
    def cut(pts, keep, val):
        res = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            ia, ib = keep(a[1]), keep(b[1])
            if ia:
                res.append(a)
            if ia != ib:
                t = (val - a[1]) / (b[1] - a[1])
                res.append((a[0] + (b[0] - a[0]) * t, val))
        return res
    return cut(cut(poly, lambda o: o >= lo, lo), lambda o: o <= hi, hi)


def draw(h):
    s = h.site(347, 19.44032, -99.20376)
    part = h.part
    P = 1.2                        # the plinth
    p = []
    # The raised plaza the museum stands on, over the whole plot.
    p.append(part(s.ring(PLOT), 0, P))
    # The glazed ground floor, set well back under the first floor.
    p.append(part(s.ring(inset(ROOF, 4.2)), P, P + 3.4))
    # The fourteen columns, round, on a line just inside the first floor's edge.
    ring = inset(ROOF, 3.0)
    edges = [(ring[i], ring[(i + 1) % 4]) for i in range(4)]
    lens = [((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 for a, b in edges]
    step = sum(lens) / 14
    for k in range(14):
        d = (k + 0.5) * step
        for (a, b), L in zip(edges, lens):
            if d <= L:
                t = d / L
                p.append(part(s.circle(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0.75, 12), P, P + 3.4))
                break
            d -= L
    # The first floor: solid below, and in its upper half the loggia cut into the middle of the west face.
    f1 = inset(ROOF, 2.0)
    z0, z1, z2 = P + 3.4, P + 7.4, P + 12.2
    p.append(part(s.ring(f1), z0, z1))
    sw, nw, ne, se = f1
    w0, w1 = 6.0, 16.5             # the loggia's ends along the west face
    depth = 4.5
    oo = sw[1] + depth
    p.append(part(s.ring([sw, (w0, sw[1]), (w0, oo), (w1, oo), (w1, nw[1]), nw, ne, se]), z1, z2))
    # The second floor, a step out.
    p.append(part(s.ring(inset(ROOF, 1.0)), z2, P + 18.2))
    # The top gallery, out to the roof line, in four bays, one per tooth of the sawtooth: each wall rises to the foot of
    # a slope glazed to the west (the eave), and the slope rises east to a peak with a sheer drop behind it.
    eave = P + 26.8
    w_out, e_out = 0.25, 37.15
    bay = (e_out - w_out) / 4
    for i in range(4):
        r = clip_out(ROOF, w_out + i * bay, w_out + (i + 1) * bay)
        p.append([[s.ring(r)], P + 18.2, eave + 3.2, 3.2, 'skillion', FALL, 0])
    # Its mark: the south face from the boulevard, the four teeth over the stepped storeys and the columns.
    mark = ['..#..#..#.#',
            '.##.##.####',
            '###########',
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '.##.....##.',
            '.#########.',
            '..#..#..#..',
            '###########']
    # Seen from the plaza to the south-west, as in the photographs: the west face and the teeth along the south face.
    return {'o': [s.ring(PLOT)], 'p': p, 'v': 55, 'g': mark}

"""Flutgraben, Am Flutgraben 3, 12435 Berlin-Alt-Treptow: the former workshop building on the east bank of the
Flutgraben where it opens into the Spree, a brick building in an expressionist manner (architect and date not found;
the Landesdenkmalamt calls it a former workshop building and the only East Berlin border house that survived the
expansion of the border works). Its canal facade was the border with West Berlin; roof catwalks for the guards were
added in 1988. Studio house of Flutgraben e.V. (as Kunstfabrik am Flutgraben) since 1997.

What stands there, from the Esri satellite view and the OpenStreetMap outline (way 150809955, building=industrial,
which matches the roofs on the satellite view and holds the Flutgraben e.V. node and the pin): one block that fills a
triangle between the canal, the street Am Flutgraben and the yard of the Arena.
- The head at the west end, by the street: four storeys under a flat roof, its south-west corner rounded, with the
  tall stair window on the canal side (Commons photographs from the water and from the street, 2011 and later).
- The long wing along the canal and the Spree, about 130 m on a gently curving line: three tall storeys of industrial
  windows, the middle one a recessed loggia, under a sloping attic band with the catwalk railings on top. Its east part
  carries a hipped roof (satellite view).
- Behind the wing, filling the rest of the triangle, a single-storey north-light shed hall of thirteen bays running
  parallel to the street (now used by the Arena Club), with a stair or lift head on the wing's back wall and two steel
  chimneys in the yard side of the hall (both seen on the satellite view; the chimneys also in a 1989 photograph).

Published: the canal facade about 150 m long (Landesdenkmalamt, measured round the bend into the Spree) and the flat
roof 20 m high (Landesdenkmalamt); about 3,800 m2 of rooms (visitBerlin). Estimated: the head at 20 m; the wing's
facade at 15.5 m and its attic at 18 m, from their proportion to the head in the photograph from the water (the wing
stands at about four fifths of the head at its cornice and nine tenths at its attic); the hipped roof 15.5 to 19.5 m;
the shed hall's bays 6.5 m wide (counted on the satellite view), 5.5 m at the valleys and 9 m at the ridges; the
stair head 20 m; the chimneys 28 m. Positions from the OSM ring and the satellite view, which agree to about a metre.

Frames: `en` takes metres east and north of the pin. The shed bays are laid out in a frame whose `along` runs with the
street front (bearing 114.7) and whose `out` runs south-west, square to it; the street front is out = 6.
"""

import math

# OpenStreetMap way 150809955, the whole block: [lon, lat].
RING = [[13.4527638, 52.4967742], [13.4514086, 52.4971576], [13.4514024, 52.4971593], [13.4513711, 52.4971803],
        [13.4512937, 52.4972606], [13.4512825, 52.4972723], [13.4515086, 52.4973537], [13.4517188, 52.4974025],
        [13.4519906, 52.4974597], [13.4522633, 52.4975102], [13.4526434, 52.4975744], [13.4527076, 52.4975795],
        [13.4533558, 52.497526], [13.4532365, 52.4973669], [13.4531158, 52.4972073], [13.4530926, 52.4972134],
        [13.4527638, 52.4967742]]

HEAD_H = 20.0           # the head's flat roof (published: 20 m)
WING_H = 15.5           # the wing's cornice
ATTIC_H = 18.0          # the top of the wing's attic band, with the catwalks
ATTIC_IN = 2.5          # how far the attic band slopes back from the canal face
HALL_LOW, HALL_HIGH = 5.5, 9.0
BAY = 6.5
SHED = 114.7            # bearing of the street front and of the shed bays


def clip(poly, keep):
    """Sutherland-Hodgman: the part of a polygon (list of (x, y)) where keep(p) >= 0 (keep is linear)."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        fa, fb = keep(a), keep(b)
        if fa >= 0:
            out.append(a)
        if (fa >= 0) != (fb >= 0):
            t = fa / (fa - fb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def offset(line, d):
    """A polyline moved d metres to its right (mitred corners)."""
    segs = []
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L
        segs.append(((x0 + nx * d, y0 + ny * d), (x1 + nx * d, y1 + ny * d)))
    pts = [segs[0][0]]
    for (p0, p1), (q0, q1) in zip(segs, segs[1:]):
        dx1, dy1 = p1[0] - p0[0], p1[1] - p0[1]
        dx2, dy2 = q1[0] - q0[0], q1[1] - q0[1]
        den = dx1 * dy2 - dy1 * dx2
        if abs(den) < 1e-9:
            pts.append(p1)
            continue
        t = ((q0[0] - p0[0]) * dy2 - (q0[1] - p0[1]) * dx2) / den
        pts.append((p0[0] + dx1 * t, p0[1] + dy1 * t))
    pts.append(segs[-1][1])
    return pts


def line_keep(p, q, side=1):
    """A linear test, >= 0 on the left of p->q (side=1) or on its right (side=-1)."""
    return lambda r: side * ((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]))


def draw(h):
    s0 = h.site(0)                       # along = north, out = east

    def en(lonlat):
        n, e = s0.of(lonlat)
        return (e, n)

    def ring(pts):
        return s0.ring([(n, e) for e, n in pts])

    part = h.part
    p = []
    R = [en(q) for q in RING[:-1]]
    A, B, C, D, E, F = R[0], R[1], R[2], R[3], R[4], R[5]
    CANAL = R[5:13]                      # F (the head's north-west corner) along the water to the north-east corner
    G = R[6]                             # where the head's canal face ends and the wing begins
    M = R[12]
    EAST = [R[12], R[13], R[14], R[15]]  # down the yard side to the street

    # The head's back wall, from the satellite view: from the canal (G) in to the hall, then out to the street.
    HB1, HB2 = (2.7, 7.2), (-2.3, -5.5)
    # The wing's back wall, where the shed hall's bays begin (satellite view), to the yard side.
    BACK = [(115.1, 31.7), (102.7, 31.7), (74.5, 26.3), (40.0, 18.1), HB1]

    # The head: four storeys, flat roof, rounded corner to the street.
    head = [B, C, D, E, F, G, HB1, HB2]
    p.append(part(ring(head), 0, HEAD_H))

    # The wing along the canal: the body to the cornice.
    wing_line = [G] + CANAL[2:]          # G .. M
    wing = wing_line + BACK
    p.append(part(ring(wing), 0, WING_H))
    # The attic band sloping back from the canal face, one piece per stretch of the curving facade.
    inner = offset(wing_line, ATTIC_IN)
    ends = (line_keep(G, HB1, 1), line_keep(M, BACK[0], -1))     # keep inside the head's back wall and the east end

    def trim(poly):
        return clip(clip(poly, ends[0]), ends[1])
    for (a0, a1), (b0, b1) in zip(zip(wing_line, wing_line[1:]), zip(inner, inner[1:])):
        face = math.degrees(math.atan2(a1[0] - a0[0], a1[1] - a0[1]))   # bearing of the stretch
        p.append([[ring(trim([a0, a1, b1, b0]))], WING_H, ATTIC_H, ATTIC_H - WING_H, 'skillion',
                  round((face - 90) % 360, 1), 0])
    # Behind it the attic itself, up to 18 m, as far east as the hipped roof; the hipped roof over the east part; the
    # far east end, with its light well, at the cornice.
    core = trim(inner + BACK[1:])
    west = clip(core, lambda r: 71.0 - r[0])
    p.append(part(ring(west), WING_H, ATTIC_H))
    hip = clip(clip(core, lambda r: r[0] - 71.0), lambda r: 104.5 - r[0])
    hip = clip(hip, line_keep((72.7, 28.5), (102.7, 31.7)))
    p.append(part(ring(hip), WING_H, 19.5, 4.0, 'hipped'))

    # A stair or lift head on the wing's back wall (satellite view: it casts a shadow onto the wing roof).
    p.append(part(ring([(42.7, 21.7), (49.1, 22.2), (49.5, 15.4), (43.2, 14.9)]), 0, 20.0))

    # The shed hall behind: the rest of the block, cut into north-light bays parallel to the street, each falling to
    # the south-west with its glazing facing north-east.
    hall = [HB2, A] + EAST[::-1][:-1] + BACK
    b = math.radians(SHED)

    def ao(pt):
        return (pt[0] * math.sin(b) + pt[1] * math.cos(b), pt[0] * math.cos(b) - pt[1] * math.sin(b))

    def back(q):
        a, o = q
        return (a * math.sin(b) + o * math.cos(b), a * math.cos(b) - o * math.sin(b))

    hall_ao = [ao(q) for q in hall]
    front = (ao(A)[1] + ao(B)[1]) / 2   # the street front, about out = 6
    for i in range(14):
        o_hi, o_lo = front - BAY * i, front - BAY * (i + 1)
        strip = clip(clip(hall_ao, lambda r: o_hi - r[1]), lambda r: r[1] - o_lo)
        if len(strip) < 3:
            continue
        pts = [back(q) for q in strip]
        area = 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))
        if area < 4:
            continue
        p.append([[ring(pts)], 0, HALL_HIGH, HALL_HIGH - HALL_LOW, 'skillion', round((SHED + 90) % 360, 1), 0])

    # The two steel chimneys (satellite view; the 1989 photograph shows a pair).
    for c in ((98.2, 21.7), (98.6, 14.9)):
        n, e = c[1], c[0]
        p.append(part(s0.circle(n, e, 0.9, 12), 0, 28.0))

    # Its mark: the canal view, the tall head with its rounded corner and the long wing of loggias receding.
    mark = ['.......###.',
            '.......####',
            '###########',
            '#.#.#.#.###',
            '#######.#.#',
            '#.#.#.#.###',
            '#######.#.#',
            '###########']
    # Looking south-east from the Kreuzberg bank, at the head's canal and west faces and down the wing.
    return {'o': [RING], 'p': p, 'v': 125, 'g': mark}
